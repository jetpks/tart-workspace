# I106: grep-idiomatic-async

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I106 grounds — grep-idiomatic-async

## The law being implemented (owner ruling 2026-11-21, PR-#28 review)

Async/Fibers are the project's concurrency model, essentially exclusively.
Mutexes are defensible ONLY with a named, specific reentrancy concern.
**ConditionVariables and Threads are NOT viable strategies in product code
(`lib/`).** Tools must be idiomatic Ruby — stdlib/eco idioms, not hand-rolled
process-management machinery. minitest's own parallel executor is framework
machinery, exempt. The ruling RETROACTIVELY rules I102's grep port (the
watchdog/reader threads) not viable as shipped; PR #28 (`project/test-infra-trilogy`)
absorbs the corrections and the owner re-reviews. This entry is the grep half;
ENTRY 6 (`fiber-concurrency-migration`) sweeps the rest of the tree.

## Base state (verified this session)

- `repos/tart` @ **`438d70f`** = "Merge lane/I104-gate-velocity-core" on
  **`project/test-infra-trilogy`** (renamed from `project/schema-seam-parity`
  2026-11-21; **PR #28 open, owner reviewing — this entry is on its critical
  path**). Porcelain empty apart from untracked `t104cache/`/`t105cache/`
  (covered by the standing `^t[0-9]` exemption).
- Plan `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` rev10
  (`6c545db`) + `29afc13` (the socketry-clone grounds addendum). ENTRY 5 of 10.
- I105 `resize-reweave` sits PARKED-FROZEN (verdict pending, zero lanes
  provisioned) — owner confirmed 2026-11-21 it has no interaction with this
  entry; `architect new` proceeded clean.
- Machine contended all session (load 4+); every number below is an
  under-load measurement. Gates are seat-independent since I104 (the
  require-time `TART_*` scrub is in the base tree; the measurement prefix
  below remains the belt-and-braces form).
- **The async family is cloned locally** (owner-provided): the grounding
  surface for every idiom cite below is
  `~/architect/src/github.com/socketry/` — `async` @ 2.46.0 (**identical to
  tart's `Gemfile.lock`**), `io-event`, `async-process`, the extended family.
  `tart.gemspec:29` declares `async ~> 2.46` — the dependency already ships;
  **nothing is added**.

## What ships today (the machinery being replaced)

`lib/tart/tools/grep.rb` (310 lines at base) — the I102 port:

- `run_rg` (grep.rb:101-186): `Process.spawn(…, out: out_wr, err: err_wr,
  in: :close, pgroup: true, chdir: @cwd)` — then TWO threads: an err-drainer
  (`err_t = Thread.new { stderr << err_rd.read }`, :131) and a watchdog
  (`watchdog = Thread.new`, :137) that `sleep(timeout)`s, TERMs the group,
  `sleep(KILL_GRACE_SECONDS)`s, probes `Process.kill(0, -pid)`, KILLs, and
  closes the write-end copies.
- `reap_rg` (grep.rb:207-220): a WNOHANG poll loop every `sleep 0.05` bounded
  by `REAP_BUDGET_SECONDS = 5`, then `Process.detach(pid)` fallback.
- The ensure path (:161-181): watchdog kill/join choreography, a TERM,
  bounded reap, `err_t.join(5) || err_t.kill`.
- Census at base (word-boundary, case-sensitive): **3 `Thread` lines**
  (:108 comment, :131, :137), **4 `sleep` lines** (:138, :141, :214 —
  plus `sleep 0.05` at :214's poll), **3 `WNOHANG`**, **3 `detach`**
  (incl. `Process.detach` :216), 0 `Mutex`, 0 `ConditionVariable`,
  0 `Queue`. Lib-wide `\b(Thread|Mutex|ConditionVariable)\b` = **69 lines**
  (grep.rb carries 3 of them; the other 66 are ENTRY 6's scope, untouched here).

Behavior contract that SURVIVES the rework verbatim (I102's frozen law,
mechanism superseded):

- Constants as-shipped: `DEFAULT_TIMEOUT_SECONDS = 120`,
  `KILL_GRACE_SECONDS = 2`, `REAP_BUDGET_SECONDS = 5` — "120/2/5".
- `TOOL_TIMEOUT_S` parse law (grep.rb:198-203): read at call time; a
  positive-integer string wins; absent/non-numeric/non-positive → 120.
- The teaching refusal, EXACT bytes (grep.rb:222-226):
  `"TOOL_TIMEOUT: grep exceeded #{timeout}s and was killed (pattern=#{pattern} path=#{search_path} glob=#{glob || '-'}). Narrow the search: a smaller path, a tighter glob, or a more specific pattern."`
  — raised as `ToolTimeout`, rendered VERBATIM by SafeExecute's arm
  (`safe_execute.rb:250-252`: `rescue ToolTimeout => e; {error: e.message}`,
  byte-identical, untouched this entry).
- The exit-status pedagogy (grep.rb:96-99): `run_rg` returns
  `[matches, match_limit_reached, exitstatus-or-0]`; execute raises
  `ArgumentError, "ripgrep exited with code #{exit_ok}" unless exit_ok` —
  the recorded I102 WART (`exit_ok` is the exit status; 0 is truthy in
  Ruby, so the raise fires only on nil status; exit-non-zero+no-matches
  maps to "No matches found"). **Preserved as-is, wart included** — an
  owner-routed residual, not this entry's to fix.
- `Fast::Completions::Cancellation.check` before and after `run_rg`
  (grep.rb:84, :96).
- Limit-hit: TERM at the match limit, `killed_due_to_limit → exit 0`
  (grep.rb:152-157, :184) — results return with the limit notice.

## The call seats (where Grep#execute actually runs)

1. **The live path — ON the reactor**: `agent/chat.rb:252`
   `parent.async { execute_tool_call(tool_call) }` — every tool call is a
   child task of the TURN task; inside `execute`, `Async::Task.current?` is
   non-nil and `Fiber.scheduler` is the kernel reactor.
2. **The test seat — a bare minitest thread**: `Tools::Grep.new(cwd:).execute`
   called directly (`test/grep_deadline_test.rb`, `test/tools_test.rb`) — no
   scheduler, no task.
3. **The subagents in-process drive — a bare thread** (bash.rb:264-268's
   recorded posture: "no task subtree on its bare thread").

A viable implementation must be correct from ALL THREE seats with zero
threads of its own.

## The async-native idioms (grounded in the clones, file:line)

- **`Kernel#Sync`** (`async/lib/kernel/sync.rb`, shipped since v1, in 2.46):
  "Run the given block of code synchronously, but within a reactor if not
  already in one" — THREE branches: on a task → `yield task` (INLINE, zero
  ceremony); scheduler-but-no-task → `Async::Task.run(scheduler, &block).wait`;
  bare thread → `Fiber.blocking { reactor = Async::Reactor.new; reactor.run
  { … }.wait }` — a fresh reactor ON THE CURRENT THREAD, no thread ever
  spawned. This is the one-gateway answer to the three-seat problem.
- **`Async::Task#with_timeout`** (`async/lib/async/task.rb:153-155`) →
  **`Async::Scheduler#with_timeout`** (`async/lib/async/scheduler.rb:661-678`):
  `timer = @timers.after(duration) { fiber.raise(exception, message) }`,
  cancelled in an ensure. THE fiber-timer deadline — raises into the blocked
  fiber at its interruption point; default exception `Async::TimeoutError`
  (`async/lib/async/error.rb:9`, `< StandardError`).
- **`Async::Scheduler#process_wait`** (`async/lib/async/scheduler.rb:421-435`):
  the Fiber::Scheduler hook behind `Process.waitpid2` on a fiber — parks the
  fiber in the selector, retries only io-event's `false` (interrupted) signal,
  never spins. On this machine's backend the wait is **kqueue `EVFILT_PROC` +
  `NOTE_EXIT`** — `io-event/ext/io/event/selector/kqueue.c:229, :431-473`
  (evented child-exit, zero polling). In-tree precedent: bash.rb's I50 reaper
  task ("the scheduler's process_wait is evented (async 2.46 scheduler.rb)").
- **`Async::Task.current.async { … }`** — a child task (a fiber) for the
  concurrent stderr drain; `#wait` is the sync primitive (no Queue needed).
- **`Async::Cancel < Exception`** (`async/lib/async/cancel.rb:8`) — NOT
  StandardError: it unwinds through SafeExecute's `rescue StandardError`
  un-swallowed; the rework must meet it with group-kill hygiene (bash.rb's
  `rescue Fast::Completions::CancelledError, Async::Cancel` contract) and
  re-raise.
- **Ruled OUT — threads in disguise** (the law applies to the mechanism, not
  just the spelling): `Async::Process::Child` spawns `Thread.new` for the
  wait (`async-process/lib/async/process/child.rb:18-21` — its own README
  admits it); `Process.detach` reaps via a background Ruby thread; Open3's
  `popen*` family hands back a wait_thr — a Thread. The sanctioned process
  shape is exactly the entry letter's: **`Process.spawn` (its options —
  `pgroup:` included — are spawn data, not machinery) + `IO.pipe` + the
  reactor's evented waits.**

## The frozen observable surfaces (tests)

- `test/grep_deadline_test.rb` — 7 pins, the deadline family: (g1) deadline
  fires → EXACT envelope bytes + `elapsed < 11` + the stuck rg's whole group
  gone (`pgrep` empty); (g1b) TERM-IGNORING rg also dies (the time-based
  escalation regression pin) + group gone; (g1c) absent glob renders `-`;
  (g2) `TOOL_TIMEOUT_S=2` fires ~2 s (`elapsed >= 1.8`, `< 12`); (g2b)
  non-numeric junk → default, normal grep completes; (g2c) zero/negative →
  default; (g3) normal greps byte-identical ("apple.txt:1: one" / "No
  matches found"). The fake-rg heredoc's `sleep 300` is the wedge shape
  itself — I103's declared C2 survivor row (the census counts it; it stays).
- Neighbor grep exercisers, sha-pinned UNEDITED this entry:
  `test/tools_test.rb` `d2bcfe9b…` (normal-path greps :62-87: relative
  paths, ignore-case/literal, context blocks, no-match, 500-char truncation
  notice; validation wrappers :208-209), `test/schema_seam_test.rb`
  `9b610fc0…` (:163 case-sensitivity), `test/null_compaction_test.rb`
  `c6672e1b…`, `test/safe_execute_binding_test.rb` `9cd2569c…`,
  `test/strict_sampling_test.rb` `3a9f7e7d…`.
- `lib/tart/tools/safe_execute.rb` `1bbeba35…` — the `ToolTimeout` class +
  verbatim arm + the whole SafeExecute belt: BYTE-IDENTICAL (sha-pinned).
- Wire/session goldens are response-body-side (grep never moves the wire):
  the I104 wire battery literals hold at base — BODY
  `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`,
  NBODY 1, parameters digest `d4cc39c6…7b30`, SESSION_GOLDEN_OK — all
  re-proven cold THIS session under the private-tmux-server prefix.

## Spec-time measurements (all cold, this session, at base `438d70f`, under load)

- Parallel suite (`rake test:par`, 8 workers, measurement prefix):
  **`PARALLEL_OK runs=1654 assertions=11943 failures=0 errors=0 skips=5
  wall=41.9s`** + `COVERAGE_OK runs=1654 enum=1654`. (1654 = 1650 + I104's
  4 scrub pins; exactly 5 skips is the known 5S — a 6th skip is a finding.)
- Serial at base is NOT re-measured (I104's battery proved serial/parallel
  equivalence at this runner; the delivered arm runs both legs itself —
  the `serial-parity` gate).
- `test/grep_deadline_test.rb` standalone: **7 runs / 22 assertions / 0F /
  0E / 0S, wall 13.2 s** (the deadline pins' real waits dominate).
- Wedge probe (the I102 defects-gate shape, re-run cold at base, both TERM
  modes, `TOOL_TIMEOUT_S=1`, direct `execute` from a bare subprocess):
  honor-TERM and ignore-TERM BOTH → `WEDGE_RETURNED`, envelope
  `TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=hello path=…`,
  `WEDGE_GROUP_CLEAN=yes`, `WEDGE_ELAPSED=3.0` (the thread watchdog's fixed
  cadence: 1 s deadline + 2 s grace — the fiber rework should return FASTER
  on honor-TERM; only the bound is frozen).
- Wire battery cold at base (private tmux server): rig ec=0, all digests
  exact, SESSION_GOLDEN_OK, wall 5.7 s.
- The measurement prefix (exact, carried from I104): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')` then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` (serial: `rake test`;
  single files: `bundle exec ruby -Itest test/<file>`). NEVER `-W0`.

## Conventions carried (I104's frozen laws + the standing belt)

Parallel-first suite measurement with the prefix; serial `rake test` stays
canonical wherever a frozen golden pins it; declared per-gate timeouts and
wall budgets; absent-arm legs run COLD (this battery's absent legs are 42 s
and 10 s — under the cache law's 300 s bar, caching would cost more than it
saves; DECLARED, not defaulted); rig-bearing gates carry the
`TMUX_TMPDIR=$(mktemp -d …)` private-server prefix + `tmux -S … kill-server`
teardown; lane scope globs SUFFIX-TOLERANT (`lane/*grep-idiomatic-async*`);
small run-count greps anchored `^ *N runs, `; assertion counts NEVER pinned;
64-char shas diff-checked, never re-typed; /bin/sh, no `set -e`; mktemp-only
gate scratch (`/tmp/t106*` this era; repo-cwd scratch under gitignored
`tmp/`); two-arm `<ID>_OK arm=absent|delivered` sentinels; the standing
`Gemfile.lock` self-heal tolerated in scope's `*)` arm (restored, never
committed); builders never commit.

## Open questions (for the judge)

1. **OQ1** — ratify the style letter (Specification §The style letter): Sync
   gateway, spawn+pipe+evented waits, `with_timeout` timers, child-task
   stderr drain, no sync primitives. This is the "reads as idiomatic Ruby to
   the owner" bar made checkable.
2. **OQ2** — ratify the thread-in-disguise doctrine's three bans in grep.rb:
   `Async::Process::Child`, `Process.detach`, Open3's wait_thr (and with
   them the census literals `detach`/`WNOHANG`/`sleep` = 0).
3. **OQ3** — ratify the one declared mechanism normalization: the limit-hit
   kill becomes a TERM to the whole GROUP (today: positive-pid TERM). rg is
   single-process; the observable (limit results returned, notice bytes) is
   identical; the group form is the deadline path's own shape.
4. **OQ4** — ratify the serial-economy shape: `serial-parity` runs serial at
   the DELIVERED arm only (base-arm equivalence is I104's standing proof at
   this runner; base is frozen and its grep.rb is the absent arm of the
   wedge/units gates instead).

## Specification

# I106 specification — grep-idiomatic-async

## Objective

Reimplement `lib/tart/tools/grep.rb` as idiomatic, async/fiber-native Ruby
under the owner's concurrency law (2026-11-21, PR-#28 review): **zero
Threads, zero Mutex, zero ConditionVariable, zero hand-rolled watchdog/reap
machinery** — `Kernel#Sync` as the one gateway, `Process.spawn` + `IO.pipe`
as the process shape, the reactor's evented waits (pipe reads and
`Process.waitpid2` through `Async::Scheduler#process_wait`), the deadline as
a scheduler fiber timer (`with_timeout`), and TERM→KILL escalation via
timers. The BEHAVIOR contract is preserved byte-for-byte: `TOOL_TIMEOUT_S`
(120/2/5 as-shipped), the verbatim `ToolTimeout` teaching refusal, the
exit-status pedagogy (wart included), and every frozen grep test's
observable outcome. PR #28 is blocked on this rework — owner-urgent.

## The deliverable — grep.rb, async-native (ONE production file)

`Grep#run_rg` is rebuilt around these frozen shapes; everything else in the
file (schema, validation, formatting, path helpers, `rg_binary`,
`stat_directory?`, `format_*`, `safe_parse`, `tool_timeout_seconds` and its
parse law) keeps its current behavior (re-location allowed only where the
style letter demands it; assertions of behavior live in the unedited
neighbor tests):

1. **Gateway**: the spawn/stream/wait/deadline body runs inside
   `Sync { … }` — the live tool task yields inline; the bare-thread seats
   (minitest, the subagents in-process drive) get a fresh reactor on their
   own thread. `execute`'s signature, the cancellation checkpoints, and the
   rescue ladder's ORDER are unchanged (`CancelledError` re-raise first,
   `ToolTimeout` arm, `ArgumentError` byte-exact, the I94 class+site arm —
   all in the BYTE-FROZEN safe_execute.rb; grep.rb only raises INTO them).
2. **Spawn**: `Process.spawn(rg_path, *args, out: out_wr, err: err_wr,
   in: :close, pgroup: true, chdir: @cwd)` — the parent's write-ends close
   immediately after spawn (EOF semantics preserved).
3. **Streaming**: stdout consumed line-by-line off the out pipe
   (`each_line`/`readpartial` under the scheduler — evented reads, no poll
   quantum, no 0.1 s waits); the match-limit break and `safe_parse` per line
   keep today's semantics; at the limit a TERM goes to the whole GROUP
   (OQ3), then the shared reap path runs.
4. **Stderr**: drained CONCURRENTLY by a reactor CHILD TASK
   (`Async::Task.current.async { … }` — a fiber), joined with `#wait` after
   the reap (EOF is guaranteed once every group write-end is closed: ours at
   spawn, the child's at death). No thread, no Queue, no join-or-kill
   choreography.
5. **Deadline**: `with_timeout(timeout, Async::TimeoutError)` wraps the
   stream+exit wait. On expiry: TERM the group; wait-for-death under
   `with_timeout(KILL_GRACE_SECONDS)`; on grace expiry KILL the group; the
   final reap is ONE evented `waitpid2` bounded by
   `with_timeout(REAP_BUDGET_SECONDS)` (a never-reached safety net after
   SIGKILL — on net expiry the ToolTimeout refusal still returns; the
   same posture bash.rb's capped reap takes). Then raise `ToolTimeout`
   with the EXACT teaching bytes. `Errno::ECHILD`/`ESRCH` tolerated at
   every kill/wait (races between death and signal are normal).
6. **Exit**: natural EOF → ONE evented `waitpid2` for the status; the
   return triple `[matches, match_limit_reached, exitstatus-or-0]` and the
   execute-level mapping (the `unless exit_ok` wart included) are unchanged.
7. **Cancellation hygiene**: `rescue Fast::Completions::CancelledError,
   Async::Cancel` inside the Sync body → KILL the group, bounded evented
   reap, stop the drain task, re-raise (bash.rb's contract; `Async::Cancel
   < Exception` — never swallowed by the belt).
8. **Constants**: `DEFAULT_TIMEOUT_SECONDS = 120`, `KILL_GRACE_SECONDS = 2`,
   `REAP_BUDGET_SECONDS = 5` — same names, same values, same observable
   roles (deadline default / TERM→KILL grace / final-reap bound).
9. **ensure**: pipes closed, the drain task settled — no watcher retire/
   join/kill choreography exists to port (that machinery dies with the
   threads).

## The style letter (frozen — the "reads as idiomatic Ruby" bar)

The file reads like socketry code, not like a portable watchdog:

- One `Sync` gateway at the top of the process body; no seat-detection
  beyond what Sync itself does. No `Thread`, `Mutex`, `ConditionVariable`,
  `Queue`, `WNOHANG`, `Process.detach`, or `sleep` ANYWHERE in the file —
  including comments (the capitalized class tokens are census-enforced;
  the lowercase vocabulary is avoided by this letter).
- Every wait is a parked fiber: pipe reads and `waitpid2` only; every bound
  is a `with_timeout` timer. There is no poll loop, no sleep quantum, no
  join budget, no liveness probe — the grace TIMER replaces the probe
  (wait-for-death bounded, KILL on expiry is strictly stronger than
  probe-then-KILL).
- Concurrency is expressed as reactor tasks (`Task.current.async`) and
  joined with `#wait` — the ecosystem's own vocabulary, no hand-rolled
  notification.
- Comments cite behavior and the law (I106, the owner ruling), never
  narrate mechanics that the code already says. Constants keep their
  I102-era doc lines where still true.

## The tests — re-authored, intent frozen (ONE test file)

`test/grep_deadline_test.rb` may be re-authored idiomatically; the eight
frozen intents (assertions' INTENT frozen; names may clarify):

| # | frozen intent (from base) | assertion shape |
|---|---|---|
| 1 | deadline fires, teaching envelope returned | EXACT full message bytes; `elapsed < 11`; `pgrep` for the fake rg EMPTY |
| 2 | TERM-ignoring rg dies too (time-based escalation) | envelope includes `grep exceeded 1s`; `elapsed < 11`; group empty |
| 3 | absent glob renders `-` | envelope includes `(pattern=x path=… glob=-).` |
| 4 | `TOOL_TIMEOUT_S=2` configures the deadline | envelope `exceeded 2s`; `elapsed >= 1.8 && < 12` |
| 5 | non-numeric junk → default, grep completes | `"apple.txt:1: one"` |
| 6 | zero/negative → default | both complete normally |
| 7 | normal greps unaffected | match + `"No matches found"` |
| 8 | NEW — the deadline fires from INSIDE a reactor task (the live-path seat) | run under `Sync` + a child task (`Task.current.async … .wait`); same envelope bytes; group empty |

Timing bounds are DECLARED timing letters (the tests MEAN to time the
deadline — I103's law); they stay load-tolerant (`< 11`, `>= 1.8`, `< 12`)
and are not narrowed. The fake-rg heredoc (`trap`/`sleep 300`) keeps its
shape (the C2 survivor row). Setup/teardown keep the PATH/TOOL_TIMEOUT_S
save-restore. **Delivered membership: exactly 8 pins → suite 1654 → 1655.**

## The CHANGELOG note

One new bullet in the existing `## Unreleased` section (upstream voice, the
file's established style): grep's process management is now async/fiber
native per the concurrency law — `Sync` + evented waits + fiber timers, no
threads; behavior unchanged (deadline, `TOOL_TIMEOUT_S`, the teaching
refusal). No version bump.

## Boundaries

- **Touch set EXACTLY**: `lib/tart/tools/grep.rb`,
  `test/grep_deadline_test.rb`, `CHANGELOG.md`. Nothing else — the lane
  scope gate enforces it (suffix-tolerant lane glob; `*)` arm tolerates only
  the standing `Gemfile.lock` self-heal).
- **Byte-frozen (sha-pinned, stays-intact)**: `lib/tart/tools/safe_execute.rb`
  (`1bbeba35…` — the ToolTimeout arm), `lib/tart/tools/bash.rb` (`4b6741e4…`
  — its threads are ENTRY 6's sweep, not this entry's), the five neighbor
  grep-exerciser test files (Grounds §frozen observable surfaces),
  `lib/tart/schemas/tools.rb`, `lib/tart/tools/registry.rb`, `Gemfile`,
  `Gemfile.lock`, `tart.gemspec` (no dependency change of any kind — async
  ~> 2.46 already declared).
- Wire/session goldens untouched (response-body-side); the wire gate re-proves
  the I104 literals unchanged.
- No new env keys; no schema changes (the parameters digest `d4cc39c6…` is
  a gate literal); no new files; no rig changes.
- The I103 seam/census surfaces are out of scope: this entry does not touch
  `test/test_helper.rb`, the belt vocabulary, or any state-signal seam.

## The gate battery (7 gates, era `t106`; budgets declared; absent legs run cold — DECLARED under the I104 cache law's own bar)

1. `suite-par` (AC4, timeout 300) — two-arm parallel suite. Absent arm: the
   BASE checkout (absolute path; 41.9 s measured). Delivered arm: the gate's
   own tree. Each: `PARALLEL_OK` + `COVERAGE_OK`, runs `1654|1655`, 0F/0E,
   exactly 5 skips.
2. `serial-parity` (AC4, timeout 600) — delivered-only: parallel then serial
   on the same tree; IDENTICAL runs/F/E/S between the legs (runs
   `1654|1655` accepted; the base-arm equivalence is I104's standing proof —
   OQ4).
3. `grep-units` (AC2/AC3, timeout 300) — delivered-only: the re-authored
   file standalone, EXACTLY 8 runs / 0F / 0E / 0S + the new on-task pin
   present by name (`test_deadline_fires_inside_a_reactor_task`).
   Declared-RED at base.
4. `wedge-cold` (AC3, timeout 300) — two-arm wedge probe (the I102 shape):
   both TERM modes, `TOOL_TIMEOUT_S=1`, direct execute; each arm prints
   `WEDGE_RETURNED`, the envelope prefix `TOOL_TIMEOUT: grep exceeded 1s
   and was killed (pattern=hello`, `WEDGE_GROUP_CLEAN=yes`,
   `WEDGE_ELAPSED < 11`.
5. `census` (AC1, timeout 120) — the machine census (AC1's literals,
   verbatim) + the positive shape markers (`Sync` and `with_timeout`
   present in grep.rb). Delivered-conformance: RED at base for exactly the
   rework's absence (declared).
6. `wire-golden` (AC5, timeout 600) — the I104 wire battery verbatim,
   re-era'd (private tmux server + teardown; BODY/TOOLS/NBODY/params/
   SESSION_GOLDEN_OK literals).
7. `scope` (AC6, timeout 120) — lane-branch porcelain confined to the touch
   set (suffix-tolerant glob); the 12-file stays-intact sha table at both
   arms; the CHANGELOG bullet present.

Rehearsal expectation (frozen before the freeze): `grep-units` and `census`
RED at base for exactly their declared reasons (the 8th pin absent; the
rework absent); every other gate GREEN with its absent arm RUNNING the
truth it guards. 5 GREEN / 2 RED / 0 BROKEN / 0 EMPTY is the healthy
pre-freeze verdict.

## Output format (the Builder Report carries)

The diffstat vs base `438d70f`; the re-authored test file's standalone
output (`8 runs, 0 failures, 0 errors, 0 skips`); the delivered full-suite
parallel tail + the serial-parity legs' tails; both wedge arms' probe
outputs; the census command outputs (both tokens-zero and the 66 total);
the wire battery's digest block; the stays-intact sha table; the CHANGELOG
diff; any deviation itemized-and-defended (never silent).

## Lane plan

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/tools/grep.rb
    - test/grep_deadline_test.rb
    - CHANGELOG.md
```

Effort MEDIUM. Integration goes `--into project/test-infra-trilogy` (the
I98–I104 convention on the checked-out PR-#28 branch). Builders never
commit; the judge's `git -C <worktree> log <repo-base>..` is the proof.

## Acceptance Criteria

<!-- PROOF. Write the prose conditions of correctness (AC1, AC2, …) that the
architect judges against. Calibrate precision to the property (SKILL.md §4): a
property criterion is bounded from the defect's side only — freeze a floor, not
an equality; exactness is for criteria whose number is itself the deliverable.
A presence-grep gate on prose is a tripwire, never the proof — its criterion
should say which. Runnable checks live in the fenced ```gates block below
(parsed at freeze time — absent or empty is allowed; malformed fails freeze).
Pre-freeze check — snapshot: no count/name-set/byte-identity frozen at merely
today's value; control: every baseline actually run this session; mechanism: no
*how* where the *what* is the requirement; interface: every CLI surface the
Specification names (verb, flag spelling, subcommand) executed once before it
freezes; dry-run:
`architect rehearse grep-idiomatic-async` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze grep-idiomatic-async` needs a fresh rehearsal stamp — editing gates
stales it; `--skip-rehearse REASON` records the skip. The stamp records that you
looked, never that gates passed. Freeze commits this file and records its SHA as
freeze_sha. Read-only afterward — any change to Grounds/Specification/Acceptance
Criteria = automatic iteration FAIL. -->

> Gate-pass is necessary, not sufficient: the architect also reads the diff against the
> cited **BRIEF §sections** intent and the §1 cardinal invariant before the verdict.

**AC1.** ...

```gates
# Each gate backs one prose AC above. Remove the comment markers to activate.
# `cmd` paths resolve against the REPO TREE; `cwd` is relative to the SPACE
# ROOT. The judge-time remap is asymmetric: a `cwd` under repos/<repo> is
# remapped into the lane worktree, one outside it passes through unchanged.
# End a multi-step `cmd` with `echo SENTINEL` + `stdout_match`: /bin/sh (the
# gate runner's shell) has no `set -e`, so an early branch can exit 0 — the
# sentinel proves the command reached its end.
# Draft, then run `architect rehearse grep-idiomatic-async` — before the freeze, while
# a bad gate still costs nothing.
# - id: suite-green        # unique slug within the iteration (required)
#   ac: AC1                # which prose AC this gate backs (required)
#   cwd: repos/my-repo     # run dir, space-root-relative (optional)
#   cmd: |-                # block style by default — a plain scalar breaks on `: `
#     bundle exec rake test && echo SUITE_OK
#   expect:                # at least one of: exit_code, stdout_match, threshold
#     exit_code: 0
#     stdout_match: SUITE_OK
```

## Builder Prompt

<!-- The exact lane-prompt(s) dispatched, recorded as provenance. One ###
subsection per lane. A copy is written to build/I106-grep-idiomatic-async-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section grep-idiomatic-async prompt --append --lane <lane> --from build/I106-grep-idiomatic-async-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I106-grep-idiomatic-async-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence grep-idiomatic-async --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section grep-idiomatic-async verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify grep-idiomatic-async`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
