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

# I106 acceptance criteria — grep-idiomatic-async

> Rehearsal expectation (recorded before the freeze): `grep-units` and
> `census` are DELIVERED-CONFORMANCE gates and red at the base tree for
> exactly their declared reasons (the 8th on-task pin absent from
> `test/grep_deadline_test.rb`; the async rework absent from grep.rb — its
> forbidden-token census still counts the shipped threads). Every other
> gate is GREEN at base with its absent arm RUNNING the truth it guards:
> `suite-par`'s absent arm runs the base parallel suite (1654/0/0/5),
> `wedge-cold`'s absent arm runs the wedge probe against the SHIPPED
> watchdog and passes (the behavior contract is what both arms must hold),
> `wire-golden`/`scope`/`serial-parity` run their base forms clean.
> **5 GREEN / 2 RED / 0 BROKEN / 0 EMPTY is the healthy pre-freeze
> verdict.** Assertion counts are never pinned; runs/F/E/S are.

**AC1 — grep.rb is async-native under the law (machine-checked census).**
`lib/tart/tools/grep.rb` contains ZERO occurrences (word-boundary,
case-sensitive, comments included) of `Thread`, `Mutex`,
`ConditionVariable`, `Queue`, `WNOHANG`, `Process.detach`, and `sleep`; it
DOES use the `Sync` gateway and `with_timeout` timers (positive shape
markers present); the lib-wide `\b(Thread|Mutex|ConditionVariable)\b` line
total is EXACTLY 66 (base 69 minus grep.rb's 3 — no other lib file moves;
the remaining 66 are ENTRY 6's recorded scope, untouched here). PROOF:
`census` gate.

**AC2 — the behavior contract is byte-preserved.** The `TOOL_TIMEOUT_S`
parse law (positive integer at call time; absent/non-numeric/non-positive →
`DEFAULT_TIMEOUT_SECONDS = 120`) with `KILL_GRACE_SECONDS = 2` and
`REAP_BUDGET_SECONDS = 5` in their shipped roles; the timed-out call raises
`ToolTimeout` whose message is EXACTLY the frozen teaching bytes (absent
glob renders `-`); `safe_execute.rb`'s ToolTimeout arm renders it verbatim
from the BYTE-IDENTICAL file (sha `1bbeba35…`); the exit-status mapping
(the `unless exit_ok` wart included) and the limit-hit results are
unchanged; normal greps return byte-identical results through the UNEDITED
neighbor tests (`tools_test.rb` `d2bcfe9b…`, `schema_seam_test.rb`
`9b610fc0…`, `null_compaction_test.rb` `c6672e1b…`,
`safe_execute_binding_test.rb` `9cd2569c…`, `strict_sampling_test.rb`
`3a9f7e7d…`). PROOF: `grep-units` + `scope` (sha table) + the suite gates.

**AC3 — the wedge scenario is proven cold at BOTH arms, from BOTH seats.**
A stuck rg (TERM-honoring AND TERM-ignoring), `TOOL_TIMEOUT_S=1`, direct
`execute` from a bare subprocess: the call RETURNS (`WEDGE_RETURNED`) with
the envelope prefix `TOOL_TIMEOUT: grep exceeded 1s and was killed
(pattern=hello`, the whole process group is GONE (`WEDGE_GROUP_CLEAN=yes`),
and the elapsed bound holds (`< 11 s`) — at the base tree (the shipped
watchdog, ~3.0 s) AND the delivered tree (the fiber rework). The re-authored
test file carries exactly the 8 frozen intents standalone (`8 runs / 0F /
0E / 0S`), including the NEW on-reactor-task deadline pin
(`test_deadline_fires_inside_a_reactor_task` — the live-path seat, same
envelope bytes). PROOF: `wedge-cold` + `grep-units`.

**AC4 — no regression anywhere; parallel-first with serial equivalence.**
The delivered parallel suite is green (`PARALLEL_OK` + `COVERAGE_OK`,
runs 1654→1655 EXACTLY +1 = the declared on-task pin, 0 failures, 0 errors,
exactly 5 skips — a 6th skip is a finding); the delivered tree's serial and
parallel legs report IDENTICAL runs/F/E/S (the serial literal stays the
canonical `rake test`); the base tree's parallel suite is green under the
same gate (absent arm, cold). PROOF: `suite-par` + `serial-parity`.

**AC5 — wire/session goldens byte-held (response-body-side).** Under the
private-tmux-server prefix: rig s1 ec=0; BODY
`25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`; NBODY
1; TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`;
the declared parameters digest
`d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`;
SESSION_GOLDEN_OK. Every literal unchanged from I104's freeze. PROOF:
`wire-golden`.

**AC6 — scope, stays-intact, CHANGELOG.** The lane branch's porcelain is
confined to EXACTLY `lib/tart/tools/grep.rb`, `test/grep_deadline_test.rb`,
`CHANGELOG.md` (suffix-tolerant lane glob; the `*)` arm tolerates only the
standing `Gemfile.lock` self-heal + `^t[0-9]` scratch); the 12-file
stays-intact sha table holds at both arms (safe_execute, bash.rb, the five
neighbor test files, schemas/tools.rb, registry.rb, Gemfile, Gemfile.lock,
tart.gemspec); `CHANGELOG.md`'s `## Unreleased` gains the async-rework
bullet in the file's voice. PROOF: `scope`.

```gates
- id: suite-par
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # Two-arm parallel suite, both legs cold (economy declared: 42 s legs
    # sit under the I104 cache law's own 300 s bar). Absent arm = the BASE
    # checkout (absolute path; at judge time the gate cwd is the lane
    # worktree, the base checkout stays pristine). Delivered arm = this
    # tree. The measurement prefix is inlined in EVERY leg (a shell
    # function cannot be a command prefix — the I104 lesson).
    BASE=/Users/eric/architect/spaces/20261009-pi-port/repos/tart
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(cd "$BASE" && env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
    pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'absent: %s\n' "$pok"
    [ -n "$pok" ] || { echo "FAIL suite-par: absent PARALLEL_OK absent"; exit 1; }
    printf '%s\n' "$pok" | grep -qE 'runs=(1654|1655) ' || { echo "FAIL suite-par: absent runs drift"; exit 1; }
    printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL suite-par: absent F/E/S"; exit 1; }
    aruns=$(printf '%s\n' "$pok" | sed -n 's/.*runs=\([0-9]*\).*/\1/p')
    printf '%s\n' "$out" | grep -E '^COVERAGE_OK ' | tail -1 | grep -q "runs=$aruns enum=$aruns" || { echo "FAIL suite-par: absent COVERAGE_OK"; exit 1; }
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
    pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'delivered: %s\n' "$pok"
    [ -n "$pok" ] || { echo "FAIL suite-par: delivered PARALLEL_OK absent"; exit 1; }
    printf '%s\n' "$pok" | grep -qE 'runs=(1654|1655) ' || { echo "FAIL suite-par: delivered runs drift"; exit 1; }
    printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL suite-par: delivered F/E/S"; exit 1; }
    druns=$(printf '%s\n' "$pok" | sed -n 's/.*runs=\([0-9]*\).*/\1/p')
    printf '%s\n' "$out" | grep -E '^COVERAGE_OK ' | tail -1 | grep -q "runs=$druns enum=$druns" || { echo "FAIL suite-par: delivered COVERAGE_OK"; exit 1; }
    echo "SUITE_PAR_OK arm=absent runs=$aruns arm=delivered runs=$druns"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: serial-parity
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Delivered-only (OQ4): parallel then serial on THIS tree; identical
    # runs/F/E/S. Serial rake test stays the canonical literal. Base-arm
    # equivalence is I104's standing proof at this runner.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    pout=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
    pok=$(printf '%s\n' "$pout" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'par: %s\n' "$pok"
    [ -n "$pok" ] || { echo "FAIL serial-parity: PARALLEL_OK absent"; exit 1; }
    printf '%s\n' "$pok" | grep -qE 'runs=(1654|1655) ' || { echo "FAIL serial-parity: par runs drift"; exit 1; }
    printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL serial-parity: par F/E/S"; exit 1; }
    pruns=$(printf '%s\n' "$pok" | sed -n 's/.*runs=\([0-9]*\).*/\1/p')
    sout=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test 2>&1)
    summ=$(printf '%s\n' "$sout" | grep -E '^ *[0-9]+ runs, ' | tail -1)
    printf 'ser: %s\n' "$summ"
    [ -n "$summ" ] || { echo "FAIL serial-parity: serial summary absent"; exit 1; }
    printf '%s\n' "$summ" | grep -q ' 0 failures, 0 errors, 5 skips' || { echo "FAIL serial-parity: serial F/E/S"; exit 1; }
    sruns=$(printf '%s\n' "$summ" | sed -n 's/^ *\([0-9]*\) runs,.*/\1/p')
    [ "$pruns" = "$sruns" ] || { echo "FAIL serial-parity: runs differ par=$pruns ser=$sruns"; exit 1; }
    echo "SERIAL_PARITY_OK par=$pruns ser=$sruns"
  expect:
    exit_code: 0
    stdout_match: SERIAL_PARITY_OK
- id: grep-units
  ac: AC2
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # DELIVERED-ONLY (declared-RED at base): the re-authored deadline file
    # standalone — exactly the 8 frozen intents (7 carried + the NEW
    # on-reactor-task pin, present by name), 0F/0E/0S. The file's real
    # deadline waits dominate (~13 s at base for 7).
    if ! grep -q 'test_deadline_fires_inside_a_reactor_task' test/grep_deadline_test.rb 2>/dev/null; then
      echo "FAIL grep-units: the on-task pin (test_deadline_fires_inside_a_reactor_task) absent (declared-new)"
      exit 1
    fi
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/grep_deadline_test.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL grep-units: pins ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -qE '^ *8 runs, ' || { echo "FAIL grep-units: runs drift (want exactly 8)"; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL grep-units: F/E/S"; exit 1; }
    echo "GREP_UNITS_OK pins=8"
  expect:
    exit_code: 0
    stdout_match: GREP_UNITS_OK
- id: wedge-cold
  ac: AC3
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # Two-arm wedge probe (the I102 defects-gate shape), both TERM modes,
    # TOOL_TIMEOUT_S=1, direct execute from a bare subprocess. Both arms
    # must return the envelope, clean the group, and stay bounded — the
    # ABSENT arm runs the shipped watchdog and passes (~3.0 s), the
    # delivered arm runs the fiber rework.
    S=$(mktemp -d /tmp/t106w.XXXXXX)
    cat > "$S/wedge.rb" <<'RUBY'
    require "tart"
    require "tmpdir"
    require "fileutils"
    honor = ARGV[0] == "true"
    Dir.mktmpdir("t106wedge-") do |dir|
      File.write(File.join(dir, "apple.txt"), "one\n")
      bin = File.join(dir, "bin"); FileUtils.mkdir_p(bin)
      fake = File.join(bin, "rg")
      trap_line = honor ? "trap 'exit 0' TERM" : "trap '' TERM"
      File.write(fake, <<~SH)
        #!/bin/bash
        #{trap_line}
        sleep 300
      SH
      File.chmod(0o755, fake)
      ENV["PATH"] = "#{bin}:#{ENV['PATH']}"
      t0 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
      r = Tart::Tools::Grep.new(cwd: dir).execute(pattern: "hello", path: dir, glob: "*.json")
      dt = Process.clock_gettime(Process::CLOCK_MONOTONIC) - t0
      leftovers = `pgrep -f "#{bin}/rg" 2>/dev/null`.strip
      puts "WEDGE_RETURNED"
      puts "WEDGE_ENVELOPE=#{r.inspect[0, 100]}"
      puts "WEDGE_ELAPSED=#{dt.round(1)}"
      puts "WEDGE_GROUP_CLEAN=#{leftovers.empty? ? 'yes' : "no:#{leftovers}"}"
    end
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    BASE=/Users/eric/architect/spaces/20261009-pi-port/repos/tart
    for arm in absent delivered; do
      if [ "$arm" = absent ]; then WD="$BASE"; else WD="$PWD"; fi
      for h in true false; do
        out=$(cd "$WD" && env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color TOOL_TIMEOUT_S=1 bundle exec ruby -Ilib "$S/wedge.rb" $h 2>&1)
        printf '%s/%s:\n%s\n' "$arm" "$h" "$(printf '%s\n' "$out" | grep '^WEDGE_')"
        printf '%s\n' "$out" | grep -q '^WEDGE_RETURNED$' || { echo "FAIL wedge-cold: $arm/$h did not return"; exit 1; }
        printf '%s\n' "$out" | grep -Fq 'TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=hello' || { echo "FAIL wedge-cold: $arm/$h envelope bytes"; exit 1; }
        printf '%s\n' "$out" | grep -q '^WEDGE_GROUP_CLEAN=yes$' || { echo "FAIL wedge-cold: $arm/$h group survived"; exit 1; }
        e=$(printf '%s\n' "$out" | sed -n 's/^WEDGE_ELAPSED=\([0-9]*\).*/\1/p')
        [ -n "$e" ] && [ "$e" -lt 11 ] || { echo "FAIL wedge-cold: $arm/$h elapsed=$e unbounded"; exit 1; }
      done
    done
    rm -rf "$S"
    echo "WEDGE_COLD_OK arms=absent,delivered modes=honor,ignore"
  expect:
    exit_code: 0
    stdout_match: WEDGE_COLD_OK
- id: census
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # Delivered-conformance (declared-RED at base: grep.rb still ships the
    # I102 threads). The forbidden-token census is word-boundary,
    # case-sensitive, comments included; the positive markers pin the
    # frozen shape (Sync gateway + with_timeout timers); the lib-wide
    # total freezes exactly 66 (base 69 minus grep.rb's 3 — nothing else
    # moves; the remaining 66 are ENTRY 6's scope).
    n=$(grep -cE '\b(Thread|Mutex|ConditionVariable|Queue|WNOHANG)\b|Process\.detach|\bsleep\b' lib/tart/tools/grep.rb || true)
    if [ "$n" != "0" ]; then
      echo "FAIL census: grep.rb forbidden tokens ($n lines):"
      grep -nE '\b(Thread|Mutex|ConditionVariable|Queue|WNOHANG)\b|Process\.detach|\bsleep\b' lib/tart/tools/grep.rb
      exit 1
    fi
    grep -q 'Sync' lib/tart/tools/grep.rb || { echo "FAIL census: Sync gateway marker absent"; exit 1; }
    grep -q 'with_timeout' lib/tart/tools/grep.rb || { echo "FAIL census: with_timeout marker absent"; exit 1; }
    t=$(grep -rnE '\b(Thread|Mutex|ConditionVariable)\b' lib/ | wc -l | tr -d ' ')
    [ "$t" = "66" ] || { echo "FAIL census: lib-wide total=$t (want exactly 66)"; exit 1; }
    echo "CENSUS_OK grep_rb=0 lib=66"
  expect:
    exit_code: 0
    stdout_match: CENSUS_OK
- id: wire-golden
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # The carried I104 wire literals, re-era'd (t106), private-tmux-server
    # prefix + teardown (the standing rig form). Response-body-side: grep
    # never moves the wire. Pre-verified cold at base this session (5.7 s).
    TM=$(mktemp -d /tmp/t106tm.XXXXXX)
    rm -rf tmp/t106-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t106-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t106-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t106-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t106-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t106sg.XXXXXX)
    cat > "$S/sg.rb" <<'RUBY'
    require "tart"
    require "tmpdir"
    require "json"
    require "digest"
    FakeMsg = Struct.new(:role, :attrs) do def to_h = attrs end
    VOLATILE = %w[id parentId timestamp parentSession cwd firstKeptEntryId].freeze
    normalize = lambda do |obj|
      case obj
      when Hash then obj.each_with_object({}) { |(k, v), h| h[k] = VOLATILE.include?(k) && !v.nil? ? "<#{k}>" : normalize.call(v) }
      when Array then obj.map { |v| normalize.call(v) }
      else obj
      end
    end
    digest_lines = lambda { |path| Digest::SHA256.hexdigest(File.readlines(path).map { |l| JSON.generate(normalize.call(JSON.parse(l))) }.join("\n")) }
    out = {}
    Dir.mktmpdir do |dir|
      root = File.join(dir, "agent")
      plain = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
      plain.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
      plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
      plain.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
      plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
      rec = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
      rec.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
      rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
      rec.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
      rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
      rec.append_bash_execution(Tart::Agent::Session.bash_execution_message(command: "echo hi", output: "hi", exit_code: 0, cancelled: false, truncated: false, full_output_path: nil))
      rec.append_compaction(summary: "Earlier turns summarized.", first_kept_entry_id: nil, tokens_before: 15, details: "auto")
      forked = Tart::Agent::Session::Recorder.new(cwd: dir, root: root, parent_session: rec.path)
      forked.append_message(FakeMsg.new(:user, {role: "user", content: "after the fork"}))
      out[:plain] = digest_lines.call(plain.path)
      out[:plain_context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(plain.path)))
      out[:plain_roles] = Tart::Agent::Session.context_messages(plain.path).map { |m| m[:role] }.inspect
      out[:primary] = digest_lines.call(rec.path)
      out[:forked] = digest_lines.call(forked.path)
      out[:context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(rec.path)))
      out[:fork_roles] = Tart::Agent::Session.context_messages(forked.path).map { |m| m[:role] }.inspect
    end
    want = {plain: "928183de7736e9ad59237d6eb4bf7eb0215f8933ac1e1c2c4d8cb0e61ca38728", plain_context: "d3c1574f049f9688309656a21d42100e32b0203025f77f8afbed70819cb228ee", plain_roles: "[:user, :assistant, :tool, :assistant]", primary: "cb29e42e1ba9ecc29e28ce3d833e68fbd8f17ddfa2700b02b1b6bd98b24baa29", forked: "3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d", context: "f75f99b4516b3e69f41d847bb5266d7cac897e3fd320190f588d83e26497a029", fork_roles: "[:user, :user]"}
    bad = want.keys.select { |k| out[k] != want[k] }
    abort "session bytes moved: #{bad.inspect}" unless bad.empty?
    puts "SESSION_GOLDEN_OK"
    RUBY
    sgout=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/sg.rb" 2>&1); sgec=$?
    printf '%s\n' "$sgout" | tail -1
    rm -rf "$S"
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q SESSION_GOLDEN_OK || { echo "FAIL wire-golden: session-golden sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK private_tmux_server=1"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # GREEN at the base tree (the *) arm: the 12-file stays-intact sha
    # table holds (the rework must not touch a single frozen neighbor) and
    # porcelain carries only the standing Gemfile.lock self-heal class +
    # the ^t[0-9] scratch exemption. Lane arm: every porcelain path inside
    # the 3-path frozen touch set (glob SUFFIX-TOLERANT, the I96 lesson) +
    # the CHANGELOG Unreleased bullet naming the async/fiber rework.
    S=$(mktemp -d /tmp/t106sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    1bbeba35c863f882b49db28957a624a7bc2efbca2c846c9f9599fe0ada2869cd  lib/tart/tools/safe_execute.rb
    4b6741e42d33c2375806c7be5f539795601afbb79835e57a006b3987da91ddc4  lib/tart/tools/bash.rb
    9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47  lib/tart/schemas/tools.rb
    68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8  lib/tart/tools/registry.rb
    edc2e9484e7d769cc109d78d0ebc8e9923c335152c2fe40fc8085c49bd89d86d  Gemfile
    00c1bae4b0ff1eb75bb48c26e9a4f9400f42e7960a43a7a6aabbdbc650e00bfd  Gemfile.lock
    d6e1dc9218497f9eb5891d4ae73e234e44b02f6bfd1c7c0825d76711bf8f6bd7  tart.gemspec
    d2bcfe9b3267d0e267c8427c1ad0a7a5ab01441713433cffe4df539234af15bc  test/tools_test.rb
    9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383  test/schema_seam_test.rb
    c6672e1b7f0c729b6ac00ebd39a1d9ebd258a178668f5d4795d75880677fd71b  test/null_compaction_test.rb
    9cd2569cd72f8ca6d6d3587758521ba83a036a02730eec522ed0bc99da3b992f  test/safe_execute_binding_test.rb
    3a9f7e7dd524b960bdf316f8a0777682569f29683e116c23d4709569efd156aa  test/strict_sampling_test.rb
    EOF
    shasum -a 256 lib/tart/tools/safe_execute.rb lib/tart/tools/bash.rb lib/tart/schemas/tools.rb lib/tart/tools/registry.rb Gemfile Gemfile.lock tart.gemspec test/tools_test.rb test/schema_seam_test.rb test/null_compaction_test.rb test/safe_execute_binding_test.rb test/strict_sampling_test.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*grep-idiomatic-async*)
        allow='^(lib/tart/tools/grep\.rb|test/grep_deadline_test\.rb|CHANGELOG\.md)$'
        unrel=$(sed -n '/^## Unreleased/,/^## [0-9]/p' CHANGELOG.md)
        printf '%s\n' "$unrel" | grep -qi 'grep' || { echo "FAIL scope: no Unreleased grep bullet"; exit 1; }
        printf '%s\n' "$unrel" | grep -qiE 'async|fiber' || { echo "FAIL scope: Unreleased does not name the async/fiber rework"; exit 1; }
        ;;
      *)
        allow='^(Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

## Builder Prompt

### core

# I106 `grep-idiomatic-async` — lane `core`, repo tart

You are lane `core` of iteration I106 (arch file
`architecture/I106-grep-idiomatic-async.md`, freeze
`3c0e4f9552d3052ef19cffbcd0c85a0c2d8a9bbe`). Base = the integrated tip
`438d70f` on `project/test-infra-trilogy` (PR #28's branch — this rework is
on its critical path; owner-urgent). Work in the provisioned lane worktree;
**BUILDERS NEVER COMMIT** — leave everything in the working tree.

## Your touch set (EXACTLY these three paths — nothing else)

- `lib/tart/tools/grep.rb` — the async/fiber-native rework
- `test/grep_deadline_test.rb` — re-authored, 8 pins
- `CHANGELOG.md` — one new `## Unreleased` bullet

The scope gate confines your branch's porcelain to exactly these (plus the
standing tolerated `Gemfile.lock` self-heal, which you restore, never keep).

## Hazards and laws (read twice)

1. **The concurrency law (owner, 2026-11-21, PR-#28 review)**: Threads and
   ConditionVariables are NOT viable in product code; grep.rb must contain
   ZERO `Thread`, `Mutex`, `ConditionVariable`, `Queue`, `WNOHANG`,
   `Process.detach`, and `sleep` — word-boundary, case-sensitive, INCLUDING
   COMMENTS (the census gate greps the file; lowercase prose is tolerated,
   the capitalized tokens are not). `Process.detach` and Open3's wait_thr
   are threads in disguise; `Async::Process::Child` spawns a Ruby thread —
   all banned. A `Process.spawn` OPTION (e.g. `pgroup: true`) is data, not
   machinery — legal.
2. **`lib/tart/tools/safe_execute.rb` is BYTE-FROZEN** (sha-pinned
   `1bbeba35…`): the `ToolTimeout` class + verbatim arm stay untouched.
   Same for `bash.rb` (its threads are ENTRY 6's sweep, not yours), the
   schemas/registry/Gemfile/gemspec, and the five neighbor grep-exerciser
   test files. `async ~> 2.46` is already a declared dependency — add
   NOTHING.
3. **Behavior is byte-preserved**: `TOOL_TIMEOUT_S` parse law, the 120/2/5
   constants, the exact teaching-refusal bytes, the exit-status mapping
   (the `unless exit_ok` wart is owner-routed, keep it), limit-hit results,
   normal-path bytes through the UNEDITED neighbor tests.
4. **Ground the idioms in the real source, owner-provided clones**:
   `~/architect/src/github.com/socketry/async` (@ 2.46.0 — matches tart's
   lock): `lib/kernel/sync.rb` (Kernel#Sync — the one gateway, all three
   call seats), `lib/async/task.rb:153` + `lib/async/scheduler.rb:661`
   (with_timeout — the fiber-timer deadline), `scheduler.rb:421` +
   `io-event/ext/io/event/selector/kqueue.c:431` (evented process_wait),
   `lib/async/error.rb:9` (Async::TimeoutError < StandardError),
   `lib/async/cancel.rb:8` (Async::Cancel < Exception — meet it with
   group-kill hygiene and re-raise; never let the StandardError belt see
   it as anything but propagation).
5. **Machine is contended (load 4+ normal)**: timing bounds in the tests
   are declared letters — keep them as frozen (`< 11`, `>= 1.8`, `< 12`),
   never narrow them. The suite is seat-scrubbed at require time, but run
   every suite-bearing command under the measurement prefix below anyway.

## The measurement prefix (every suite-bearing command, inlined — a shell
## function cannot be a command prefix)

    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par   # parallel suite (~42 s)
    env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test        # serial (~4-5 min)
    env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/grep_deadline_test.rb   # standalone

Never `-W0`. Expect at base: parallel `PARALLEL_OK runs=1654 failures=0
errors=0 skips=5`; delivered: exactly 1655 (+1 = your on-task pin).

## The frozen Specification (verbatim from the arch file)

# I106 specification — grep-idiomatic-async

### Objective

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

### The deliverable — grep.rb, async-native (ONE production file)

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

### The style letter (frozen — the "reads as idiomatic Ruby" bar)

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

### The tests — re-authored, intent frozen (ONE test file)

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

### The CHANGELOG note

One new bullet in the existing `## Unreleased` section (upstream voice, the
file's established style): grep's process management is now async/fiber
native per the concurrency law — `Sync` + evented waits + fiber timers, no
threads; behavior unchanged (deadline, `TOOL_TIMEOUT_S`, the teaching
refusal). No version bump.

### Boundaries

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

### The gate battery (7 gates, era `t106`; budgets declared; absent legs run cold — DECLARED under the I104 cache law's own bar)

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

### Output format (the Builder Report carries)

The diffstat vs base `438d70f`; the re-authored test file's standalone
output (`8 runs, 0 failures, 0 errors, 0 skips`); the delivered full-suite
parallel tail + the serial-parity legs' tails; both wedge arms' probe
outputs; the census command outputs (both tokens-zero and the 66 total);
the wire battery's digest block; the stays-intact sha table; the CHANGELOG
diff; any deviation itemized-and-defended (never silent).

### Lane plan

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

## The Builder Report (raw facts, in your scratch report file)

The diffstat vs base `438d70f`; the re-authored file's standalone output
(`8 runs, 0 failures, 0 errors, 0 skips`); the delivered parallel tail +
both serial-parity legs; the census outputs (tokens-zero + lib=66); the
wire battery digest block if you ran it; the CHANGELOG diff; every
deviation itemized-and-defended — never silent.

## Builder Report

### core

# I106 `grep-idiomatic-async` — lane `core` builder report (raw results)

Builder: relaunched lane `core` session (predecessor died at ~34 s, infra fault, wrote nothing).
Worktree: `build/I106-grep-idiomatic-async-core/wt` @ `lane/I106-grep-idiomatic-async-core`, base `438d70f`. Builders never commit — everything is left in the working tree.

## 0. Relaunch audit (inherited state)

- `git status --porcelain` at session start: **EMPTY** (clean at `438d70f`). The predecessor died before writing any file; nothing to revert, nothing kept.
- `git log --oneline -3`: `438d70f Merge lane/I104-gate-velocity-core` / `796b162 lane core: integrate` / `29a0e01 Merge lane/I103-test-determinism-core`.
- All 12 scope-gate frozen shas verified intact BEFORE any edit (table in §6).
- Porcelain at session end: exactly `M CHANGELOG.md`, `M lib/tart/tools/grep.rb`, `M test/grep_deadline_test.rb`. No `Gemfile.lock` self-heal fired all session (checked repeatedly around every `bundle exec`).
- No `git` write commands were run at any time.

## 1. Diffstat vs base `438d70f`

```
 CHANGELOG.md               |   2 +
 lib/tart/tools/grep.rb     | 189 ++++++++++++++++++++++++---------------------
 test/grep_deadline_test.rb |  38 +++++++--
 3 files changed, 137 insertions(+), 93 deletions(-)
```

grep.rb: 310 → 324 lines. Touch set is exactly the three declared paths; nothing else moved.

## 2. The rework (what grep.rb now is)

- One `Sync` gateway wrapping spawn/stream/wait/deadline (socketry `kernel/sync.rb` three-branch semantics — inline task, scheduler task, fresh reactor via `Fiber.blocking` on bare fibers).
- `Process.spawn(rg_path, *args, out: out_wr, err: err_wr, in: :close, pgroup: true, chdir: @cwd)`; parent write-ends closed immediately after spawn.
- Stderr drain = `Async::Task.current.async { stderr << err_rd.read }` (a fiber), joined with `#wait`.
- Deadline = `Async::Task.current.with_timeout(timeout, Async::TimeoutError)` around stream+exit wait (socketry `task.rb:153` → `scheduler.rb:661`).
- TERM→KILL escalation time-based, no liveness probe: `expire_group` = TERM → `bounded_wait(KILL_GRACE_SECONDS)` → KILL on expiry → `bounded_wait(REAP_BUDGET_SECONDS)`; every wait is ONE evented `Process.waitpid2` under a `with_timeout` timer (`EscalationExpiry`, a private exception class, disambiguates nested timers); `Errno::ECHILD/ESRCH/EPERM` tolerated at every kill/wait; negative-pid group signal with bare-pid fallback (bash.rb's idiom).
- Limit-hit: TERM to the whole GROUP (OQ3 normalization), then the shared reap path.
- Cancellation: `rescue Fast::Completions::CancelledError, Async::Cancel` → KILL the group → re-raise (`Async::Cancel < Exception` rides through the StandardError belt un-swallowed).
- ensure on EVERY unwind: `status ||= expire_group(pid)`; `drain.wait`; pipe closes. (Why: see D2 — a body exception escaping `Sync` with a parked child task permanently wedges the fresh reactor.)
- Constants unchanged: `DEFAULT_TIMEOUT_SECONDS = 120`, `KILL_GRACE_SECONDS = 2`, `REAP_BUDGET_SECONDS = 5`; `TOOL_TIMEOUT_S` parse law verbatim; `timeout_message` bytes verbatim; execute's signature, cancellation checkpoints, rescue ladder, and the `unless exit_ok` wart untouched; safe_execute.rb byte-frozen.

## 3. Gate battery (era `t106`, extracted gate bodies at `/tmp/t106/gates/*.sh`, measurement prefix inlined per leg)

| # | gate | result | raw sentinel(s) |
|---|------|--------|-----------------|
| 1 | suite-par | **GREEN** | `SUITE_PAR_OK arm=absent runs=1654 arm=delivered runs=1655` |
| 2 | serial-parity | **GREEN** | `SERIAL_PARITY_OK par=1655 ser=1655` |
| 3 | grep-units | **GREEN** | `GREP_UNITS_OK pins=8` |
| 4 | wedge-cold | **GREEN** | `WEDGE_COLD_OK arms=absent,delivered modes=honor,ignore` |
| 5 | census | **GREEN** | `CENSUS_OK grep_rb=0 lib=66` |
| 6 | wire-golden | **RED at the lane worktree — gate-literal defect, proven NOT the rework** (full proof in §5; passes at `repos/tart`) | `FAIL wire-golden: message-body bytes moved` |
| 7 | scope | **GREEN** | `SCOPE_OK branch=lane/I106-grep-idiomatic-async-core` |

6 GREEN / 1 RED (external, proven) / 0 BROKEN / 0 EMPTY.

### 3a. suite-par (both arms, cold)

```
absent:    PARALLEL_OK runs=1654 assertions=11948 failures=0 errors=0 skips=5 workers=8 wall=44.8s
delivered: PARALLEL_OK runs=1655 assertions=11948 failures=0 errors=0 skips=5 workers=8 wall=43.5s
```

Delivered = 1655 = 1654 + exactly 1 (the new on-task pin). COVERAGE_OK legs passed inside the gate (it exits non-zero on any coverage mismatch). Assertions varied across the session's three parallel/serial runs (11948, 11948, 11954) — never pinned, per standing law.

### 3b. serial-parity (delivered-only, par then serial, same tree)

```
par: PARALLEL_OK runs=1655 assertions=11954 failures=0 errors=0 skips=5 workers=8 wall=42.9s
ser: 1655 runs, 11954 assertions, 0 failures, 0 errors, 5 skips
```

Identical runs/F/E/S between legs.

### 3c. grep-units (standalone, delivered tree; run twice, second time as the final state)

```
8 runs, 26 assertions, 0 failures, 0 errors, 0 skips     (wall 8.13 s)
Finished in 8.126120s, 0.9845 runs/s, 3.1996 assertions/s.
```

Exactly 8 runs (7 frozen intents + `test_deadline_fires_inside_a_reactor_task`, present by name), 0F/0E/0S.

### 3d. wedge-cold (both TERM modes, `TOOL_TIMEOUT_S=1`, direct execute, bare subprocess)

```
absent/true:    WEDGE_RETURNED / WEDGE_ELAPSED=3.0 / WEDGE_GROUP_CLEAN=yes
absent/false:   WEDGE_RETURNED / WEDGE_ELAPSED=3.0 / WEDGE_GROUP_CLEAN=yes
delivered/true: WEDGE_RETURNED / WEDGE_ELAPSED=1.0 / WEDGE_GROUP_CLEAN=yes
delivered/false:WEDGE_RETURNED / WEDGE_ELAPSED=3.0 / WEDGE_GROUP_CLEAN=yes
```

Envelope prefix at all four: `TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=hello`. Base's thread watchdog had the fixed 1+2 s cadence (3.0 s both modes); the fiber rework returns at 1.0 s when TERM is honored (timer expiry → TERM → grace-wait sees death instantly) and keeps the 1+2 s escalation for TERM-ignoring targets. Only the `< 11` bound is frozen; the delivered arm is strictly faster on the honor path, exactly as the spec digest predicted.

### 3e. census (machine literals, verbatim command form)

```
grep -cE '\b(Thread|Mutex|ConditionVariable|Queue|WNOHANG)\b|Process\.detach|\bsleep\b' lib/tart/tools/grep.rb  → 0
grep -q 'Sync'         lib/tart/tools/grep.rb  → present
grep -q 'with_timeout' lib/tart/tools/grep.rb  → present
grep -rnE '\b(Thread|Mutex|ConditionVariable)\b' lib/ | wc -l  → 66   (exactly; base 69 − grep.rb's 3)
```

## 4. The wire battery (gate 6) — full evidence

At the lane worktree (delivered arm) the gate failed ONLY the BODY literal. Every other leg passed at the delivered tree:

```
NBODY=1            ✓
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15   ✓
params digest = d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30  ✓ (PARAMS_OK)
SESSION_GOLDEN_OK  ✓
rig ec=0 (private tmux server + kill-server teardown)  ✓
BODY=e091155ae995ab9a402059d5abadfab885b11316471f4ba3eea7aa8506c2b72d   ✗ (want 25b2d9e9…c1ced)
```

The identical gate at the BASE checkout passes completely:

```
BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
SESSION_GOLDEN_OK
WIRE_GOLDEN_OK private_tmux_server=1
```

**Root cause (diffed the captured `tart-requests.jsonl` between arms): the ONLY byte difference in the entire request body is the system prompt's `<cwd>` absolute path** — `…/​repos/tart/<SBX>/tart` (base) vs `…/build/I106-grep-idiomatic-async-core/wt/<SBX>/tart` (delivered). The gate's normalizer substitutes only the sandbox suffix (`tmp/t106-wire/run-1/sandbox` → `<SBX>`), not the worktree prefix, so the BODY literal pins the `repos/tart` absolute path **by construction** and is unsatisfiable at ANY lane worktree — for a perfect rework too. The gate was only ever pre-verified at `repos/tart` (spec digest: "then run each at repos/tart @ 438d70f"), where `<cwd>` matches trivially.

Proof that the rework moves zero wire bytes — the delivered body with ONLY the worktree prefix substituted normalizes to the frozen literal exactly:

```
body_base_norm.jsonl           BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
body_delivered_norm.jsonl      BODY=e091155ae995ab9a402059d5abadfab885b11316471f4ba3eea7aa8506c2b72d
body_delivered_patheq.jsonl    BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
```

(`body_delivered_patheq.jsonl` = delivered body with `…/build/I106-grep-idiomatic-async-core/wt/` → `…/repos/tart/`, nothing else.)

I did NOT edit the gate script, the arch file, or the acceptance fence — the wire battery belongs to the spec/architect side; this needs a one-line spec-side fix (normalize the worktree prefix the way `<SBX>` is normalized, or run the wire gate's body leg at the integration tree, which is where landing happens anyway).

## 5. Stays-intact sha table (all 12, at session end; matches the scope gate's `want` byte-for-byte)

```
1bbeba35c863f882b49db28957a624a7bc2efbca2c846c9f9599fe0ada2869cd  lib/tart/tools/safe_execute.rb
4b6741e42d33c2375806c7be5f539795601afbb79835e57a006b3987da91ddc4  lib/tart/tools/bash.rb
9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47  lib/tart/schemas/tools.rb
68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8  lib/tart/tools/registry.rb
edc2e9484e7d769cc109d78d0ebc8e9923c335152c2fe40fc8085c49bd89d86d  Gemfile
00c1bae4b0ff1eb75bb48c26e9a4f9400f42e7960a43a7a6aabbdbc650e00bfd  Gemfile.lock
d6e1dc9218497f9eb5891d4ae73e234e44b02f6bfd1c7c0825d76711bf8f6bd7  tart.gemspec
d2bcfe9b3267d0e267c8427c1ad0a7a5ab01441713433cffe4df539234af15bc  test/tools_test.rb
9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383  test/schema_seam_test.rb
c6672e1b7f0c729b6ac00ebd39a1d9ebd258a178668f5d4795d75880677fd71b  test/null_compaction_test.rb
9cd2569cd72f8ca6d6d3587758521ba83a036a02730eec522ed0bc99da3b992f  test/safe_execute_binding_test.rb
3a9f7e7dd524b960bdf316f8a0777682569f29683e116c23d4709569efd156aa  test/strict_sampling_test.rb
```

## 6. CHANGELOG diff (the one new bullet, top of `### Fixed` under `## Unreleased`)

```diff
 ### Fixed

+- **`grep`'s process management is now async/fiber native per the concurrency law.** The deadline, the stderr drain, and the reap all run as reactor fibers: `Kernel#Sync` gates the call (the live tool task runs inline; bare callers get a fresh reactor on their own fiber), pipe reads and `Process.waitpid2` park evented in the scheduler, the deadline is a `with_timeout` fiber timer with time-based TERM→KILL escalation, and the match limit TERMs the whole process group — no threads anywhere. Behavior is unchanged: the `TOOL_TIMEOUT_S` deadline (default 120 s), the teaching-refusal bytes, limit-hit results, and normal greps.
+
 - **Reading a zero-byte file is empty content, not a crash.** …
```

No version bump; existing bullets untouched.

## 7. PHASE 0 findings, disagreements, and deviations (itemized, each defended — none silent)

**D1 — `require "async"` added to grep.rb (not in the spec's letter; forced by reality).**
Probe: under bare `require "tart"` (the wedge gate's seat: `bundle exec ruby -Ilib`, no test_helper), `defined?(Sync)` is **nil** — fast-completions loads `Async::Cancel`/`Async::TimeoutError` constants but not `kernel/sync.rb`. Without the explicit require, the reworked run_rg would NameError on `Sync` in exactly the gate the battery runs. `async ~> 2.46` is already a declared dependency; a `require` line is not a dependency change (Gemfile/Gemfile.lock/gemspec untouched, sha-proven §5).

**D2 — the ensure runs full group hygiene (`status ||= expire_group(pid)` + `drain.wait`), not merely "pipes closed, the drain task settled" (spec point 9's letter).**
Probe-proven: a body exception escaping `Sync` while the stderr-drain child task is parked **permanently wedges** the fresh reactor — `Scheduler#run`'s loop waits for ALL tasks and a failed root does not cancel children (`Node#consume` moves them up; `Timeout.timeout(4)` fired around `Sync do |t| t.async { sleep 30 }; raise "boom" end` → hang). "The drain task settled" is therefore unreachable without first guaranteeing child death (reap → EOF). This also reproduces base behavior: the I102 ensure TERM'd and bounded-reaped on every unwind. Deviation from the letter, compliance with the intent: no unwind leaves rg behind, observables unchanged.

**D3 — `EscalationExpiry` (private exception class) for the two escalation bounds.**
Spec point 5 names `with_timeout(timeout, Async::TimeoutError)` for the deadline only; the grace/budget bounds need their own expiry class because with nested `with_timeout` timers a bare `rescue Async::TimeoutError` inside `bounded_wait` could swallow the DEADLINE's expiry (probe-verified failure mode: deadline firing mid-limit-reap would have been eaten by the bound's rescue). Passing the exception class to `with_timeout` is the socketry idiom (`scheduler.rb:661` signature). The deadline itself stays `Async::TimeoutError` verbatim.

**D4 — the limit-path reap reuses `expire_group` (spec point 3's "shared reap path", unbound about the timer).**
Declared normalization on top of OQ3: at the limit, TERM goes to the whole GROUP, then the same TERM→grace-timer→KILL→budgeted-reap path runs (base's limit path bounded its reap at 5 s and DETACHED a TERM-ignoring rg — a leak the census now bans; escalating to KILL is strictly stronger and cannot wedge). Divergence scenario (TERM-ignoring rg AND a match limit hit AND the deadline expiring mid-reap → ToolTimeout instead of limit results) is exercised by no frozen test: deadline pins use a never-emitting fake rg; limit pins use real rg completing in milliseconds. Side effect of D3: if the deadline fires during the limit reap, the ToolTimeout refusal wins (base parity), because the deadline's `Async::TimeoutError` is no longer swallowable by the bound.

**D5 — `Async::Task.current.async` / `Async::Task.current.with_timeout` used literally** (the spec's own vocabulary) rather than the Sync-yielded task parameter — identical object in all three Sync branches (verified in `kernel/sync.rb`), chosen for byte-level spec conformance.

**D6 — pin 7's method name kept (`test_normal_grep_unaffected_by_watchdog`) with its comment reworded** ("the reactor reaps quietly on completion"); names may clarify, intent frozen — the assertions are untouched.

**D7 — wire-golden is RED at the lane worktree for a reason outside the touch set** (§4: the BODY literal pins the `repos/tart` absolute path via the system prompt's `<cwd>`; delivered body path-normalizes to the frozen bytes EXACTLY; every other wire leg passes at the delivered tree; the identical gate passes at base). Not fixed silently — gate bodies and the acceptance fence are spec-side artifacts. Judge-time note: landing integrates INTO `repos/tart` (`project/test-infra-trilogy`), where this gate passes as written; at any lane-worktree judging it fails for ANY delivered content.

## 8. Concurrency-law audit (the absolute lane law)

grep.rb contains ZERO `Thread`, `Mutex`, `ConditionVariable`, `Queue`, `WNOHANG`, `Process.detach`, `sleep` — word-boundary, case-sensitive, comments included (machine-checked, §3e). No `Async::Process::Child`, no Open3 wait_thr, no hand-rolled reap loop, no poll quantum, no liveness probe; spawn OPTIONS (`pgroup:`, `in: :close`) are data. Every wait parks a fiber (pipe reads via `each_line`, exit via `waitpid2` through `Async::Scheduler#process_wait`, kqueue `EVFILT_PROC`); every bound is a `with_timeout` timer. Lib-wide `\b(Thread|Mutex|ConditionVariable)\b` frozen at exactly 66 (ENTRY 6's recorded scope untouched).

## 9. Machine/contended-run notes

- All suite numbers measured under load with the inlined measurement prefix (mise shims stripped, `TART_*` scrubbed except `TART_TEST_JOBS`/`TART_E2E_SPACE`, `BUNDLE_GEMFILE` unset, never `-W0`).
- No `Gemfile.lock` heal fired at any `bundle exec` this session (porcelain checked before and after every gate).
- Observed pre-existing artifact, NOT created by this session (read-only inspection): `git stash list` shows one week-old entry `stash@{0}: WIP on main: 531f4f5 tart 0.2.1 …` dated Nov 14 2026 16:57 (a Gemfile.lock heal, 1 file, from a pre-lane session on `main`). Left untouched — dropping a stash is a destructive git write (banned); it does not touch the lane branch, the working tree, or the judge's `git log 438d70f..` check (count = 0, verified).
- Probes used during design (throwaway, `/tmp/t106/probe_*.rb`): P1 Sync-hang proof, P2 `Task#stop`-on-finished → nil / `#wait`-on-cancelled → nil (no masking raise), P3 full escalation shape (honor 1.0 s / ignore 3.0 s / group clean). Probe files contain threads (`Timeout.timeout` timer) but are scratch, never shipped.

## Verdict

# I106 verdict — grep-idiomatic-async (lane `core`)

**CONTINUE — all 6 ACs PASS** (AC5 under the standing canonical-path law). Frozen at `3c0e4f9`, judged cold at `build/I106-grep-idiomatic-async-core/wt` (base `438d70f`, zero lane commits, porcelain exactly the 3-path touch set).

## Mechanical post-flight

`architect verify` 4/4 PASS (frozen sections untouched — the post-freeze diff is confined to the append-only Prompt/Report sections; no builder commits; scratch report present; in-bounds). Lane log `438d70f..` empty. Evidence transcription verbatim (193 lines, `### core` header only addition). STATUS COMPLETE_WITH_CONCERNS — the concern is D7/wire-golden, adjudicated below.

## Gate battery (cold, this session)

CLI run 1: grep-units/wedge-cold/census/scope PASS; suite-par + serial-parity FAIL with EMPTY `PARALLEL_OK` (both rake legs died instantly); wire-golden FAIL at BODY. Investigated: the identical frozen gate body run directly PASSED cold (`SUITE_PAR_OK arm=absent runs=1654 arm=delivered runs=1655`), and CLI run 2 (fully cold again) PASSED both suite gates with the frozen literals (`SUITE_PAR_OK … 1654/1655`, `SERIAL_PARITY_OK par=1655 ser=1655`). The run-1 suite legs were a transient invocation artifact (empty output, sub-minute battery), not a tree defect; recorded here because a judge never quietly retries. Assertion counts varied 11943–11959 across green runs — never pinned, per standing law.

## Per-AC verdicts (from gate transcripts + the diff; never builder prose)

- **AC1 PASS** — census GREEN cold; independently re-run by the judge: grep.rb banned tokens = 0 (word-boundary, case-sensitive, comments included), `Sync` + `with_timeout` markers present, lib-wide trio = 66 exactly (base 69 − grep.rb's 3; ENTRY 6's scope untouched). Lowercase vocabulary (sleep/detach/WNOHANG/wait_thr/Async::Process) also absent — beyond the letter.
- **AC2 PASS** — grep-units GREEN cold (8 runs / 0F / 0E / 0S). TOOL_TIMEOUT_S parse law and timeout_message bytes verbatim in the file; `unless exit_ok` wart intact in the untouched execute; return triple semantics identical; the 12-file stays-intact sha table GREEN at both arms (safe_execute `1bbeba35…` byte-identical, five neighbor tests unedited); limit-hit notices proven by the unedited neighbor tests inside the green suite.
- **AC3 PASS** — wedge-cold GREEN cold at both arms × both TERM modes: envelope prefix exact, group clean, base 3.0/3.0 vs delivered 1.0 (honor) / 3.0 (ignore) — all < 11, honoring TOOL_TIMEOUT_S at 1.0 s. The on-reactor-task pin present by name with the same envelope bytes and group-empty assertion (read in the diff).
- **AC4 PASS** — suite-par GREEN cold twice (absent 1654 / delivered 1655, 0F/0E/5S, COVERAGE_OK both arms; +1 exactly = the declared pin); serial-parity GREEN cold (par=ser=1655, identical runs/F/E/S, serial canonical). No sixth skip.
- **AC5 PASS under the standing canonical-path law (I104 J1)** — at the delivered tree, judge-run: rig ec=0, NBODY=1, TOOLS `af3bf2d7…`, params digest `d4cc39c6…`, SESSION_GOLDEN_OK — every leg but BODY holds. BODY = `e091155a…` ≠ `25b2d9e9…`: INVALID-as-written at any lane worktree — the gate normalizes only the sandbox suffix while the system prompt's `<cwd>` embeds the worktree prefix. Judge reproduced from scratch: the path prefix is the ONLY byte delta in the entire request body (byte-diffed); substituting only that prefix normalizes the delivered body to the frozen literal EXACTLY; the gate as written passes at `repos/tart` (`WIRE_GOLDEN_OK`, BODY `25b2d9e9…`, 5.8 s) — where integration lands. Not a lane defect; landing-time proof in hand. The gate-literal fix (normalize the worktree prefix, or run the body leg at the integration tree) is spec-side follow-up for the next era's re-freeze — do not carry the literal unfixed into a future worktree-judged iteration.
- **AC6 PASS** — scope GREEN cold: porcelain exactly grep.rb / grep_deadline_test.rb / CHANGELOG.md (judge re-checked after all gate activity — no Gemfile.lock heal left standing), 12-sha table holds, Unreleased bullet names grep + async/fiber in the file's voice, no version bump.

## PHASE 0 rulings (builder §7)

- **D1 `require "async"` — ACCEPT.** Judge-reproduced: bare `require "tart"` leaves `defined?(Sync)` = nil (async constants load, kernel/sync.rb does not) — the wedge gate's own seat would NameError without it. A require line is not a dependency change (Gemfile/lock/gemspec sha-pinned).
- **D2 ensure runs full group hygiene on every unwind — ACCEPT (load-bearing).** Judge-reproduced the wedge: a root-task raise with a parked child HANGS Sync permanently (Scheduler#run waits all tasks; a failed root does not cancel children) — spec point 9's "drain task settled" alone is unreachable without first guaranteeing child death (reap → EOF). Mirrors base's own ensure discipline (TERM + bounded reap + drain-join on every unwind, visible in the removed lines). Compliance with intent over letter; correct call.
- **D3 `EscalationExpiry` — ACCEPT.** With nested with_timeout timers, a bare `rescue Async::TimeoutError` in bounded_wait could swallow the deadline's expiry; a dedicated private expiry class is disambiguation, and passing the class is the socketry idiom. Deadline stays `Async::TimeoutError` verbatim.
- **D4 limit-path reap via `expire_group` — ACCEPT.** Base's limit path DETACHED a TERM-ignoring rg after a bounded reap — detach is now census-banned (a leak). KILL-escalation is strictly stronger and cannot wedge; the sole divergence (deadline mid-limit-reap → ToolTimeout) is exercised by no frozen test and is base-parity posture.
- **D5 `Task.current.async`/`.with_timeout` literally — ACCEPT.** It IS the spec's own vocabulary; identical object in all three Sync branches (kernel/sync.rb). Conformance, not deviation.
- **D6 pin-7 name kept, comment reworded — ACCEPT.** Intent frozen, assertions untouched (diff-verified). Within the letter.
- **D7 wire BODY at worktree — ACCEPT, adjudicated under the standing law** (see AC5). Correctly flagged, not silently patched.

## Frozen OQs

- **OQ1 RATIFIED** — the delivered file reads socketry-native: one Sync gateway (no seat detection), spawn+pipe+pgroup, every wait a parked fiber, every bound a fiber timer, drain as reactor child task joined with `#wait`, no poll/probe/join-budget anywhere, comments cite the law. This is the owner's "reads as idiomatic Ruby" bar, met.
- **OQ2 RATIFIED** — the three thread-in-disguise bans hold (no `Async::Process::Child`, no `Process.detach`, no Open3 wait_thr); census literals 0 judge-verified; spawn OPTIONS are data. Lib trio frozen at 66 for ENTRY 6.
- **OQ3 RATIFIED** — rg is single-process in its own group; group-TERM is observably identical and unifies the kill shape with the deadline path; limit observables proven unchanged by the green unedited neighbors.
- **OQ4 RATIFIED** — serial at delivered-only is the only new-information leg; base equivalence is I104's standing proof; base's grep runs as the absent arm of wedge/suite instead. Cold-verified.

## Records for the driver / next spec

1. Wire BODY literal is worktree-unsatisfiable by construction (standing J1 law, now re-proven) — spec-side fix before any future worktree-judged wire gate.
2. First-cli-run suite legs can fail with EMPTY PARALLEL_OK (transient, sub-minute, empty rake output) — a judge must re-run/investigate before believing it; two subsequent cold passes of the identical frozen bytes settle it.
3. The delivered honor-TERM path is strictly FASTER than base (1.0 s vs 3.0 s) — spec-digest-predicted, bounds untouched.
4. Handoff to ENTRY 6: census table 66 lines + the D2 reactor-wedge precedent (Sync + parked child on root failure) are its two key inputs.

Verdict: **continue**. Integration (driver's): `--into project/test-infra-trilogy` per the lane plan; the wire gate passes as written at the landing tree.

I106-POST-INTEGRATE-PROOF (law c, second application; driver, 2026-11-22):
(i) single lane: core
(ii) merge-base --is-ancestor 438d70f b72095d -> 0
(iii) throwaway at 438d70f + git diff 438d70f bb64180 applied; git diff --cached --exit-code b72095d -> EMPTY
(iv) this record + judge verdict eb172b4 (CONTINUE, 6/6 AC PASS, OQ1-4 RATIFIED, D1-D7 ACCEPT)
NOTE: integrate initially targeted the stale recorded branch (schema-seam-parity); corrected to project/test-infra-trilogy per the owner rename (config e639fc6) — proof shas unaffected (same commits).
RESULT: post-integrate SATISFIED BY PROOF.
