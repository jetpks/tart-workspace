# I107: fiber-concurrency-migration

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Grounds — I107 fiber-concurrency-migration

### The law being implemented

Owner law — concurrency model (2026-11-21, PR-#28 review; plan
`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` rev10 `6c545db` +
grounds addendum `29afc13`, ENTRY 6, "Standing context"): **Async/Fibers are
the project's concurrency model, essentially exclusively. Mutexes are
defensible ONLY with a named, specific reentrancy concern. ConditionVariables
and Threads are NOT viable strategies in product code (`lib/`).** This entry
is the law's sweep: migrate the tree's remaining Thread/Mutex/ConditionVariable
usage to async/fiber primitives. ENTRY 5 (I106) already reworked `grep.rb`
(this entry leaves it byte-intact); ENTRY 6 owns **the other 66** — the
I106-frozen lib-wide word-boundary census literal — plus the test belt.

### Base state (verified this session)

- Space `20261009-pi-port`; `repos/tart` on the standing owner PR branch
  **`project/test-infra-trilogy`** at tip **`b72095d`** = the I106 integration
  merge (lane `bb64180` onto base `438d70f` = the I104 merge on `29a0e01` =
  the I103 merge on `d566312`). Porcelain: only the exempted `t104cache/` +
  `t105cache/` untracked dirs. **PR #28 open, owner reviewing — this sweep is
  on its critical path (owner-urgent).** Integration goes `--into
  project/test-infra-trilogy`. NO PUSH, ever.
- Parallel suite at base (scrubbed seat, 8 workers, measured this session under
  load): **`PARALLEL_OK runs=1655 failures=0 errors=0 skips=5`** (transcript
  `/tmp/t107/par-base.log`); serial base literal carried from I106: 1655 runs /
  0F / 0E / exactly 5 skips (~285 s). Membership is frozen at 1655 for this
  entry (AC4). Assertions are NEVER pinned (11943–11959 vary; standing law).
- Determinism census at base (the I103 probes, re-run this session):
  **C1 `wait_until` = 0 lines; C2 statement sleeps = 19 lines; C3 deadline
  loops = 5 lines** — the I103 judge-corrected end state, held.

### The lib census at base (the deliverable's spine — every site dispositioned)

`rg -n '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/`
= **15 lines** (one is a comment: `session_sink.rb:38`); `Thread.current` =
**5 lines**; `Mutex.new` = **15 sites / 14 files**; `ConditionVariable` =
**14 lines / 7 files**; bare `Queue.new` (excl. `Async::Queue`) = **4 sites**
(mcp/client.rb:146, render/transcript.rb:86, render/user_bash.rb:122,
tools/bash.rb:268). The I106-frozen word-boundary total
(`\b(Thread|Mutex|ConditionVariable)\b` lib-wide, comments included) = **66**.

| # | site | what it is | mechanism today |
|---|---|---|---|
| T1 | `core/poller.rb:31` | the TUI native-event poller | `Thread.new { poll_loop }`; loop of `Session#poll_event(timeout: ~1/60)` → `Async::Queue` push; GVL released inside the FFI poll |
| T2 | `core/loop.rb:360` | the kernel wake | **a disposable `Thread.new { @events << item }.join` PER SIGNAL** — the lost-wakeup workaround |
| T3 | `session_sink.rb:756` | the sink flusher (the I106 digest's flagged flake surface) | `Thread.new { drain_loop }`; Mutex+CondVar debounce/due-window loop; Net::HTTP POSTs |
| T4 | `herdr.rb:162` | the herdr Reporter sender | `Thread.new { drain_loop }`; Mutex+CondVar; UNIX-socket sends w/ 500/1500 ms budgets |
| T5 | `models/listing.rb:49` | the /model menu listing fetch worker | `Thread.new` running its own `Async do … end` reactor (Async::HTTP + with_timeout); "the ONE sanctioned background-thread site" (its own comment) |
| T6 | `mcp/stdio.rb:63,69` | MCP stdio reader + stderr drainer | two reader threads; `@write_mutex` around stdin writes |
| T7 | `print.rb:121` | the `-p` child self-deadline | `Thread.new` + sleep-to-epoch + `Process.kill("-TERM", 0)`; Mutex `fired` flag |
| T8 | `subagents/manager.rb:1018` | the run watcher | `Thread.new { watch_loop }`; `IO.select(exit_pipes, POLL_INTERVAL)` + deadline ladder |
| T9 | `subagents/manager.rb:1078` | the per-run deadline supervisor | `Thread.new` + sleep(remaining) |
| T10 | `subagents/supervisor.rb:234` | the supervisor ask channel | `Thread.new { poll_loop }`; dir scan every `POLL_INTERVAL` + sleep |
| T11 | `tools/bash.rb:253-254` | bash tool pipe drainers | two reader threads (the reaper is ALREADY a reactor task, bash.rb:268-270) |
| T12 | `tools/find.rb:123-124` | find tool pipe drainers | two reader threads + blocking `waitpid2` |
| M1 | `hooks.rb:35` | hook registry guard | `@mutex` |
| M2 | `render/chat.rb:191` | the chat surface guard (I103 seam L1) | `@mutex` + `@state_cv` (lazily, :437/:907) |
| M3 | `core/loop.rb:57` | stop/interrupt/stats guard (I103 seam L2) | `@stop_mutex` + `@state_cv` (:256/:347) |
| M4 | `subagents/manager.rb:157` | run-registry guard (I103 seam L3) | `@mutex` + `@state_cv` (:420/:666) |
| M5 | `subagents/supervisor.rb:221` | channel state guard (I103 seam L4) | `@mutex` + `@state_cv` (:319/:367) |
| M6 | `session_sink.rb:425` | engine guard (I103 seam L5) | `@mutex` + `@cond` + `@state_cv` (:426/:477/:566) |
| M7 | `tui.rb:118-119` | SignalGuard waiter side (I103 seam L6) | `@wait_mutex` + `@state_cv`; producer is TRAP CONTEXT, lock-free by law (I75, judge-ACCEPTED D-2) |
| M8 | `herdr.rb:150-151` | Reporter queue guard | `@mutex` + `@resource` CondVar |
| M9 | `mcp/client.rb:44` | pending-response map guard | `@pending_mutex`; per-request `Queue` (:146) |
| M10 | `agent/loop.rb:151` | steering/follow-up queue guard | `@queues_mutex` (Arrays, not ::Queue — snapshot readbacks) |
| M11 | `print.rb:120` | deadline `fired` flag guard | local Mutex |
| M12 | `tools/output_accumulator.rb:33` | accumulator guard | `@mutex` |
| M13 | `tools/support/file_mutation_queue.rb:10,18` | same-file mutation serialization (pi file-mutation-queue.ts port) | REGISTRY_MUTEX + per-key Mutexes |
| Q1 | `render/transcript.rb:86` | scrollback hand-off | `@scrollback = Queue.new` (agent fiber → frame loop) |
| Q2 | `render/user_bash.rb:122` | user-bash chunk hand-off | `chunks = Queue.new` (drain threads → drainer task; "probe5" comment) |
| Q3 | `tools/bash.rb:268` | reaper status hand-off | `completed = Queue.new` (reaper task → caller pop) |
| Q4 | `mcp/client.rb:146` | response hand-off | per-request `Queue.new` |
| I1 | `supervisor.rb:163`, `manager.rb:1601` | temp-name uniqueness | `Thread.current.object_id` in atomic-write temp names |
| I2 | `mcp/stdio.rb:64,70` | reader-thread quieting | `Thread.current.report_on_exception` |

### Spec-time probes (all run this session at base, async 2.46.0 / io-event
### 1.22.3 / ruby 4.0.10 — scripts `/tmp/t107/{wake_matrix,lost_wakeup_stress,
### belt_matrix}.rb`, transcripts on request)

- **P1a/P1b — the park:** `Thread::Queue#pop` from a reactor fiber parks the
  FIBER (a sibling task's 0.3 s timer ran to completion while another fiber
  sat in `pop(timeout: 0.15)`; the pop returned nil at exactly 0.15). A plain
  thread's timed pop blocks the thread and returns nil at expiry (stdlib
  semantics). **One park vocabulary works at every seat.**
- **P1c — ConditionVariable#wait is ALSO fiber-park-aware on this ruby**
  (probe `/tmp/t107/dbg/cv_probe.rb`): under a scheduler, a CV wait parked
  the fiber, a sibling 0.3 s timer fired during the park, and a cross-fiber
  broadcast woke it at 0.1 s. The I103 test-helper's "CV#wait parks the
  THREAD" premise (the cooperative variant's reason for existing) is STALE
  on ruby 4.0.10 — the migration's park semantics are preserved across
  both vocabularies, so the cooperative variant's death is safe. (Mutex in
  trap context still raises ThreadError — probed: "can't be called from
  trap context"; the I75 lock-free-producer law stands.)
- **P2 — the same-thread cross-fiber push:** 200 stress rounds (consumer task
  parked in `pop`; producer task pushing after varied sub-ms sleeps while the
  selector blocks): **0 lost wakeups, worst 1.4 ms** — on THIS stack
  (io-event 1.22.3, the I92-patched selector) the direct push wakes a parked
  fiber reliably. The standing claim in `core/loop.rb:352-360` ("measured
  lost wakeups on async 2.46 / ruby 4.0") is not reproducible today; the
  frozen belt design nevertheless keeps BOTH wake paths (below) — the
  historical claim costs one extra line to honor.
- **P3a/P3b — cross-thread wakes, both directions:** a bare minitest-style
  thread woken by a reactor-fiber producer on another thread (timed pop,
  elapsed 0.0); a reactor fiber parked in `pop` woken by a bare thread's push
  (elapsed 0.2). `Async::Notification#signal` from a bare thread with no
  waiter is a no-op (`empty?` short-circuit) — with waiters it would touch
  `Fiber.scheduler` (nil off-reactor), so **Notification is not a
  cross-thread ping**; the Thread::Queue push is.
- The socketry clones (`~/architect/src/github.com/socketry/`, async at
  `v2.46.0-1-gd8f59c9` == the lock): `Async::Condition` (condition.rb — a
  `::Thread::Queue` per condition; `wait` = pop, `signal` = push ×
  num_waiting), `Async::Notification` (notification.rb — `signal` goes
  through `Fiber.scheduler.push` + a ready item whose `transfer` pushes the
  condition's queue: THE same-thread parked-fiber wake), `Async::Queue`
  (queue.rb — a `Thread::Queue` delegate, `dequeue(timeout:)` = timed pop),
  `Async::Semaphore` (semaphore.rb — `Fiber.scheduler.transfer`, reactor
  fibers ONLY, unusable at bare-thread seats), `Async::Task#with_timeout`
  (task.rb:153 → scheduler.rb:661-678), `Async::Scheduler#process_wait`
  (scheduler.rb:421-435; kqueue `EVFILT_PROC` — evented child exit, the I106
  grounding).
- **The ratatui poll is unbridgeable to fibers:** `RatatuiRuby`'s
  `poll_event` = `rb_thread_call_without_gvl(poll_without_gvl, …, None, …)`
  (ext/ratatui_ruby/src/events.rs:358-365, :407-435) — **no unblock
  function**, so a fiber calling it blocks the reactor's thread inside
  crossterm (I75 Grounds F4: `Thread#kill` cannot recover it). The poller
  thread is structurally required; BRIEF §4.1 (Design (b), I01 RESOLVED)
  adopts it verbatim: "a dedicated thread polls … and bridges native events
  into the reactor via thread-safe `Async::Queue`" — **the two sanctioned
  cross-thread seams are `Async::Queue` (native events) +
  `RatatuiRuby::SyntheticEvents.push`**.

### Carry-ins that shape this spec (the I106 record)

1. **The D2 reactor-wedge precedent (judge-ACCEPTED, load-bearing):** a body
   exception escaping `Sync` with a parked child task **permanently wedges
   the fresh reactor** (`Scheduler#run` waits all tasks; a failed root does
   not cancel children — I106 Builder Report D2, probe-proven). EVERY
   migrated worker's unwind path guarantees child death/reap before drain
   waits: base's every-unwind hygiene discipline.
2. The **66-line census baseline** (I106 AC1's frozen literal) — this
   entry's end-state literals replace it.
3. **The wire gate authoring law:** any wire-bearing gate normalizes the
   worktree prefix (J1/I106 adjudications — the I106 gate body, carried
   verbatim below, satisfies it via the `<SBX>` sandbox gsub; judge-proven
   worktree-satisfiable).
4. I106 landed at base `b72095d` on `project/test-infra-trilogy` (this
   entry's base).
5. **The session sink flusher is the flagged flake surface** (I106 digest
   watch item #6): its migration is the highest-risk single site; the
   reactor-hygiene gate owns it.
6. **The three call seats for tool execution** (I106 grounding): the reactor
   child task (`agent/chat.rb:252 parent.async { execute_tool_call }`), the
   bare minitest thread, the subagents in-process bare drive — `Kernel#Sync`
   (async/lib/async/kernel/sync.rb, three branches) is the one gateway
   covering all three (I106 D1, judge-ACCEPTED; grep.rb's landed shape is the
   in-tree precedent).

### Standing laws this entry must honor

- The I103 belt contract: `await`/`Gate` version-loop + final predicate
  re-check; the belt is a wedge guard (60/300 s), NEVER a synchronization
  mechanism; C1=0 stands (no `wait_until` re-import); the helper vocabulary
  never contains the substring `wait_until`.
- The I104 gate-economy laws: parallel-first measurement (the prefix), serial
  `rake test` canonical; every gate body pre-verified cold BEFORE rehearse
  (I95/I96); RED is the healthy pre-freeze verdict.
- The I75 SignalGuard trap-context law: the signal handler touches NO lock;
  producer-side writes are GVL-atomic; `Queue#push`-from-trap is the file's
  own precedent (tui.rb:161-163).
- The I82/I103 test-conversion law: re-authored tests keep their names and
  asserted properties.
- The frozen I43/I94/I97 surfaces and the I102/I106 tool files are
  byte-intact (the stays-intact table).

### Open questions (for the judge)

1. OQ1 — ratify **the poller thread exemption** (T1): the ONE surviving
   `Thread.new` in lib/, named by the unbridgeable FFI poll (events.rs ubf
   `None`) + BRIEF §4.1's adopted Design (b). The plan's exemption clause
   ("each exemption names the concern, owner-ratified") is the vehicle.
2. OQ2 — ratify **the file_mutation_queue Mutex exemption** (M13): the two
   surviving `Mutex.new` sites. Named concern: same-file mutation
   serialization across the three call seats (reactor child tasks, bare
   minitest threads, the subagents bare drive) — a Mutex is the one primitive
   valid at EVERY seat without a reactor (`Async::Semaphore` requires
   `Fiber.scheduler.transfer`, semaphore.rb — bare threads crash); the
   critical sections contain only regular-file IO, which never parks a fiber
   on this platform, so no fiber can deadlock on its own yield.
3. OQ3 — ratify **the belt bridge** (the plan's "bridge shape is a NAMED
   design decision"): park = `Thread::Queue#pop(timeout: belt)`; ping =
   direct queue push + `Fiber.scheduler`-ready push when a scheduler is
   present on the producer's thread (Notification::Signal's mechanism —
   notification.rb). Both paths independently sufficient on today's stack
   (P2/P3); keeping both honors the standing loop.rb lost-wakeup claim.
4. OQ4 — ratify the C2/C3 survivor-map freeze (19/5, per-file maps carried
   from I103): any delivered delta must be mechanically re-derived and
   itemized per file (the I103 judge lesson — never a hand-made map).
5. OQ5 — ratify the test-side rework latitude: test files OUTSIDE the census
   may be re-authored (Sync-wrapped scenarios, actor threads → reactor tasks)
   under the I82 conversion law; every touched test file itemized + defended.
6. OQ6 — ratify the membership freeze (1655 runs / exactly 5 skips, both
   arms): the migration adds NO pins by default; any added pin is declared
   and the suite literal moved mechanically.

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section fiber-concurrency-migration specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision fiber-concurrency-migration`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
```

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
`architect rehearse fiber-concurrency-migration` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze fiber-concurrency-migration` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse fiber-concurrency-migration` — before the freeze, while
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
subsection per lane. A copy is written to build/I107-fiber-concurrency-migration-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section fiber-concurrency-migration prompt --append --lane <lane> --from build/I107-fiber-concurrency-migration-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I107-fiber-concurrency-migration-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence fiber-concurrency-migration --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section fiber-concurrency-migration verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify fiber-concurrency-migration`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
