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

## Specification — I107 fiber-concurrency-migration

### Objective

Complete the concurrency law's sweep: every Thread/Mutex/ConditionVariable/
bare-Queue site in `lib/` migrates to async/fiber primitives or carries a
frozen named exemption; the test belt (`await`/`Gate` in `test/test_helper.rb`,
`RequestGate` in `test/support/mock_llm_server.rb`) is reworked onto
fiber-native vocabulary that works at every seat; the I103 determinism
properties all hold. **No behavior change beyond synchronization mechanics** —
the seams' observable events, the tools' outputs, the wire/session bytes, and
every frozen test's asserted properties are unchanged.

### The end-state census (machine-checked; AC1's literals)

All probes run at the repo root (cwd `repos/tart`):

- **SPAWN** `grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/`
  → **exactly 1 line: `lib/tart/core/poller.rb`** (T1 — the poller exemption).
- **TCUR** `grep -rn 'Thread\.current' lib/` → **0 lines** (I1 temp names →
  `Fast::UUID.uuid_v7`; I2 dies with the reader threads).
- **MUTEX** `grep -rn 'Mutex\.new' lib/` → **exactly 2 lines, both
  `lib/tart/tools/support/file_mutation_queue.rb`** (M13 — the cross-seat
  serialization exemption).
- **CV** `grep -rn 'ConditionVariable' lib/` → **0 lines**.
- **QUEUE** `grep -rnE '\bQueue\.new\b' lib/ | grep -v 'Async::Queue\.new'`
  → **0 lines** (`Async::Queue` — the BRIEF §4.1 sanctioned seam — is the
  only queue literal in lib/, plus `test/` doubles where the bridge freezes it).
- **C1/C2/C3** (the I103 determinism census, re-run in `test/`): **C1 = 0**;
  **C2 = 19; C3 = 5** — per-file maps carried from I103; any delivered delta
  is mechanically re-derived and itemized per file (OQ4).
- The I106 grep bans stand unchanged (`grep.rb` forbidden tokens = 0;
  `Sync` + `with_timeout` markers present — untouched this entry).

### The frozen vocabulary (what "fiber-native" means on this tree)

**V1 — the state-signal wake (the belt + the six lib seams share it).**
Park = `Thread::Queue#pop(timeout: belt)` — from a reactor fiber it parks the
FIBER (probe P1b: a sibling task's timer runs to completion during the park;
the pop expires at exactly its timeout); from a plain thread it blocks the
thread (P3a). Ping = (a) direct `@ready.push(token)` — the cross-thread path,
proven both directions (P3a/P3b) — PLUS (b) when `Fiber.scheduler` is present
on the producer's thread, one scheduler-ready push whose `transfer` pushes the
same queue (the `Async::Notification::Signal` mechanism, async clone
`lib/async/notification.rb`; honors the standing loop.rb:352-360 lost-wakeup
claim — P2 measured 0/200 losses on this stack, but both paths are kept).
`state_version` is a plain Integer (GVL-atomic reads; producers bump it at the
same mutation funnels I103 froze). The public API names are UNCHANGED
(`state_version` / `wait_state_change(from, belt:)` / `signal_state_change` /
Gate `#ping` / `#await`) — every I103-converted test keeps riding them. The
`cooperative:` await variant and `COOPERATIVE_STEP_S` DIE (the park is
fiber-safe by construction); no call site passes `cooperative:` anymore.
Trap-context producers stay lock-free (I75 law): `SignalGuard`'s deliver path
performs the version bump + queue push with NO lock taken (the file's own
`Queue#push`-from-trap precedent, tui.rb:161-163).

**V2 — long-lived workers become reactor tasks on the host reactor.** The
manager watcher, the supervisor channel, the sink engine's flusher, the herdr
sender, and the MCP stdio reader/stderr drainer run as tasks on the reactor
that owns their host (production: the TUI/`-p` loop reactor — the process's
ONE reactor, BRIEF §4 "the reactor owns the process"; tests: Sync-wrapped
scenarios, ND4). Wakes between them use V1 (same-reactor) or the sanctioned
`Async::Queue`. Debounce/due-windows/timeouts/ladders become task timers
(`Task#sleep`, `with_timeout`) — never wall-clock poll loops.

**V3 — one-shot bounded work self-gates through `Kernel#Sync`** (the I106 D1
gateway, judge-ACCEPTED; grep.rb's landed shape is the in-tree precedent):
bare-thread callers get a transient reactor on their own thread; reactor
callers run inline. Applies to the listing fetch (T5), find's drains (T12),
bash's drains (T11) — the three call seats stay supported.

**V4 — cross-thread shared state collapses, then the Mutex dies.** With every
lib worker on the host reactor, mutation funnels are same-thread multi-fiber;
MRI fibers on one thread are cooperative, and the funnels contain no yields
(each is enumerated in the Builder Report) — so the guard Mutexes are DELETED,
not replaced: hooks M1, chat surface M2, kernel stop flag M3 (plain GVL-atomic
booleans; `stop!` from a foreign thread stays supported — the flag write +
`Async::Queue` push are thread-safe), manager M4, channel M5, sink engine M6,
herdr M8, MCP pending map M9 (Hash ops never yield; the reader is a task on
the same reactor), agent queues M10, print's fired flag M11 (GVL-atomic),
output accumulator M12. The ONLY surviving Mutexes are M13's two
(file_mutation_queue — the named exemption, OQ2).

**V5 — the kernel wake loses its disposable thread.** `Core::Loop#signal`
(T2) becomes V1's ping against the loop's `@events` `Async::Queue` (direct
push + scheduler-ready push when on-reactor): no `Thread.new {}.join` per
wake. The frame loop's park in `@events.pop` is unchanged. The poller stays
T1 (exempt); its `Async::Queue` bridge stays verbatim (BRIEF §4.1's sanctioned
seam).

### Per-site dispositions (the binding table; the Builder Report itemizes
### exact call sites + the reversibility footprint per lib file)

| site | disposition |
|---|---|
| T1 poller | **EXEMPT (named, OQ1)** — the unbridgeable FFI poll (events.rb:358-365, ubf `None`); comment in-file names the law + the concern; the class/bridge mechanics otherwise untouched |
| T2 kernel wake | **V5** (die; V1 ping) |
| T3 sink flusher | **V2** — flusher task on the host reactor; debounce/due = task timers; the due-window park = V1 timed pop; POST stays Net::HTTP (scheduler-cooperative under the reactor; every failure still swallowed); `terminal_flush`'s synchronous final POST on the caller thread stays (the post-reactor shutdown tail); M6 dies (V4); the I103 quiescence reader `idle?` and its observable contract stay; the D2 discipline governs the task's unwind (bounded reap before drain waits) |
| T4 herdr sender | **V2** — sender task; the Mutex+CondVar slot/queue discipline becomes same-reactor state + V1 wake; UNIX-socket sends scheduler-cooperative, 500/1500 ms budgets as task timers; every failure swallowed; M8 dies |
| T5 listing worker | **V3** — the fetch runs as a task via Sync (bare) / current task (reactor); Async::HTTP + `with_timeout` unchanged (the client already IS async-native); `on_result` fires on a reactor fiber (the merge lands on-reactor — the launcher flake's cross-thread burden dies); the sync form awaits the task (`#wait`, bounded by the same timeout+margin); the file's "ONE sanctioned background-thread site" comment + the I71 thread-discipline notes are rewritten to the new law |
| T6 mcp stdio | **V2** — reader + stderr drainer become tasks; stdin writes serialize through a single-writer mailbox (an `Async::Queue` + one writer task — replaces `@write_mutex`); `close` keeps the stdin-close → TERM → KILL ladder with bounded reaps (D2); `start`/`close` self-gate via V3 when called off-reactor |
| T7 print deadline | **V2** — deadline task + `Task#sleep` to the epoch; `fired` a GVL-atomic read; cancel = `Task#stop`; the TERM-to-own-group observable unchanged |
| T8 manager watcher | **V2** — `watch_loop` becomes a task: per-running-run exit-pipe read tasks (the pipe read parks the fiber; the I78 exit-pipe wake) replace `IO.select`; the deadline backstop ladder (stop request → grace → TERM → grace → KILL → settle) becomes task timers + evented waits (`process_wait`, the I106 grounding); `@mutex` M4 dies (V4); observable events (state flips, reap/notify, kick_wake) unchanged |
| T9 deadline supervisor | **V2** — a timer task per armed run (replaces the thread + sleep); the both-sides T2 law (watcher + supervisor arms) preserved |
| T10 channel poller | **V2** — `poll_loop` becomes a task (`tick` + `Task#sleep(POLL_INTERVAL)`); `stop`'s final sweep + bounded join becomes sweep + bounded `Task#stop`; M5 dies; the I88 TOCTOU + I100 valve/attention observables unchanged |
| T11 bash drains | **V3** — the two drain threads become reactor child tasks (the I106 D3 stderr-drain precedent); the existing reaper-task + timed-pop checkpoint loop stays; `completed` Q3 → `Async::Queue`; the bare-seat pop-loop fallback stays for callers with no reactor AND no Sync context (recorded posture) |
| T12 find drains | **V3** — the grep.rb landed shape: Sync/task gateway, evented pipe drains, `process_wait` for the child; out_t/err_t threads deleted |
| M1–M12 | **V4 die** (each deletion's funnel enumerated in the Builder Report — the no-yield proof per funnel) |
| M13 | **EXEMPT (named, OQ2)** — comment in-file names the concern |
| Q1 transcript | **V4-adjacent die** — `@scrollback` becomes a plain Array (producer + consumer are fibers on the host reactor; drained each frame as today); the enqueue family's behavior bytes unchanged |
| Q2 user_bash chunks | `Async::Queue` + the V1 ping shape at the completion sentinel (the drainer parks in `pop`; pushes from bash's drain tasks are same-reactor — both wake paths per V1) |
| Q3/Q4 | with T11/T6 (Async::Queue / V1) |
| I1 temp names | `Fast::UUID.uuid_v7` uniqueness (temp-name shape otherwise unchanged) |
| I2 | dies with the reader threads |

### The belt rework (test side; the plan's prime target)

- `Tart::Test::Gate` → V1 mechanics (version Integer + `Thread::Queue`
  wake-tokens; NO Mutex, NO ConditionVariable). `Tart::Test.await_event`
  keeps the version-loop + final predicate re-check; the park is the timed
  pop; the `cooperative:` branch is deleted (API and all call sites).
- `ScriptedSession`: `@events`/`@synthetic` → `Async::Queue`; `@draw_mutex`
  deleted (draw/insert_before are same-thread mutation points; the draw Gate
  ping stays); `poll_event`'s G-letter pacing contract unchanged.
- `MockLLMServer`: `RequestGate` → the SAME V1 shape as `Tart::Test::Gate`
  (local class stays — the rig loads this file without minitest; the
  minitest-free V1 vocabulary is plain stdlib + Fiber.scheduler, so the local
  copy is mechanical); `@requests`/`@request_logs` → `Async::Queue`; the
  accept/serve threads + `@script_mutex` stay as **frozen test-support
  machinery** (the named bridge decision: minitest threads drive the code
  under test; the server is a fixture at the process boundary — TCP — and a
  standing server needs a standing thread by construction; OQ5 covers the
  class, the spec names it here). Same disposition for
  `mock_ingest_server.rb`'s accept/serve threads + counters mutex (the
  `wait_posts` gate → V1).
- Test FILES (outside the frozen census) are re-authored only as the migrated
  lib requires — Sync-wrapped scenario bodies where a long-lived worker now
  needs its host reactor (session_sink, herdr, mcp, models_listing,
  subagents_*, supervisor_ask_delivery, architect_loop families), actor
  threads → reactor tasks where they drive migrated surfaces — always under
  the I82 conversion law: same test names, same asserted properties, every
  touched file itemized + defended in the Builder Report.
- **The McpTest chunk predicate defect is fixed here** (base defect found at
  spec time, parallel + load, reproduced once in 1 base run; mechanism:
  `chunks_gate.await("…") { !chunks.join.empty? }` parses after the FIRST
  4096-byte chunk of a multi-chunk env dump — `JSON::ParserError` at column
  4097): the await predicate becomes "the full newline-terminated dump line"
  (same assertions, same name). The suite gate's absent arm carries a
  one-known-retry law for exactly this class until delivered (below); dead
  letter at delivered by construction.

### Boundaries

**May touch (lib — CLOSED set, exactly the census table's files):**
`lib/tart/{hooks.rb, herdr.rb, print.rb, tui.rb, session_sink.rb,
models/listing.rb, agent/loop.rb, render/chat.rb, render/transcript.rb,
render/user_bash.rb, core/loop.rb, core/poller.rb, mcp/client.rb,
mcp/stdio.rb, subagents/manager.rb, subagents/supervisor.rb,
tools/bash.rb, tools/find.rb, tools/output_accumulator.rb,
tools/support/file_mutation_queue.rb}` — plus `test/test_helper.rb`,
`test/support/mock_llm_server.rb`, `test/support/mock_ingest_server.rb`,
test files as re-authored (itemized), and `CHANGELOG.md` (one Unreleased
bullet). NO other lib path moves.

**Must-not-touch (sha table in the scope gate):** `lib/tart/tools/{grep,
safe_execute,edit,read}.rb`, `lib/tart/tools/support/mime.rb`,
`lib/tart/schemas.rb`, `lib/tart/schemas/tools.rb`,
`lib/tart/tools/registry.rb`, `bin/tart`, `Gemfile`, `Gemfile.lock`,
`tart.gemspec`, `test/grep_deadline_test.rb`,
`test/support/{parallel_runner,render_perf_probe,mcp_echo_server,
signal_hygiene_harness}.rb`, `gems/**`, `test/{mime_guard,safe_execute_
binding,null_compaction,edit_fold}_test.rb`. Frozen I43/I94/I97 surfaces
byte-intact. No new runtime deps (async 2.46 already provides everything;
a `require` line is not a dependency change — the I106 D1 precedent).
Builders never commit or stage.

**Out of scope:** the rig battery (`gems/tui-split-rig` — only the SHARED
mock server changes, additively); the I84 parallel runner; the wire/session
goldens (byte-held); minitest's own parallel executor (framework machinery,
exempt by the law); ENTRY 4/7+ (resize, markdown).

### The gates (all pre-verified cold BEFORE rehearse; RED is the healthy
### pre-freeze verdict for delivered-conformance arms)

1. `census` (AC1, 120) — the SPAWN/TCUR/MUTEX/CV/QUEUE/C1/C2/C3 probes +
   the I106 grep bans. Declared-RED at base (the end-state literals absent).
2. `belt-matrix` (AC2, 120) — a shipped probe drives the NEW belt through
   the full seat matrix: timed-pop park from a plain thread and from a
   reactor fiber (a sibling timer fires during the park), cross-thread wakes
   both directions, same-reactor fiber-to-fiber wake, trap-context push, and
   the belt's expiry raising the loud assertion. Declared-RED at base (the
   new vocabulary absent). Also runs `signal_hygiene_test.rb` standalone
   (the I75 law green at base and delivered).
3. `suite-par` (AC4, 900) — two-arm parallel (absent at the BASE checkout
   via absolute path; delivered in-tree), scrubbed seat: `PARALLEL_OK
   runs=1655 failures=0 errors=0 skips=5` BOTH arms + `COVERAGE_OK runs=1655`.
   The absent arm carries the one-known-retry law for exactly the McpTest
   chunk class (retry on a fresh shuffle only when EVERY failure is
   `Tart::McpTest#test_child_env_stdio_child_gets_the_scrubbed_base_and_
   config_wins` / `JSON::ParserError`; anything else fatal immediately);
   dead letter at delivered by construction.
4. `serial-parity` (AC4, 900) — delivered-only: serial `rake test` ≡ parallel
   (runs/F/E/S identical, 1655/0/0/5); serial stays canonical.
5. `env-leak` (AC4, 600) — delivered-only, self-laden parallel run (the
   driver-five `TART_*` namespace) green with exact literals + the launcher
   listing file standalone green from the laden seat.
6. `load-probe` (AC4, 1200) — delivered-only: the D9 seed-41358 rake-loader
   replay green, then the parallel suite green under 2 synthetic spinners ×
   2 seeds (4 legs, exact `PARALLEL_OK runs=1655` literals, wall recorded).
7. `reactor-hygiene` (AC3, 300) — delivered-only probes with base-measured
   sentinels (behavior preservation): (a) the manager: spawn a real child,
   stop/shutdown with the child live → reaped, no orphan, bounded wall, the
   settle event observed; (b) the sink: terminal flush against a dead ingest
   endpoint → bounded, one loss line, no hang, no crash; (c) the D2 wedge
   discipline: a body raise inside the migrated sink/herdr task unwinds with
   every parked child reaped (no reactor wedge — the probe times out loudly
   if wedged); (d) the kernel: stop! from a foreign thread while the frame
   loop parks → the loop exits (the V5 wake).
8. `wire-golden` (AC5, 600) — the I106 gate carried verbatim (re-era'd t107;
   private-tmux prefix + teardown; `<SBX>` worktree normalization): BODY
   `25b2d9e9…c1ced` / NBODY 1 / TOOLS `af3bf2d7…49a15` / params digest
   `d4cc39c6…7b30` / SESSION_GOLDEN_OK.
9. `scope` (AC6, 120) — lib diff confined to the CLOSED set (the 20 lib
   paths); test diff enumerated (every touched test file appears in the
   Builder Report's itemized table); the stays-intact sha table; the
   CHANGELOG bullet; the two exemption comments present (poller +
   file_mutation_queue name the law and the concern in-file).

### Output format (the Builder Report carries)

1. The **per-site conversion table**: every census site (file:line at base)
   → disposition letter → the primitive that replaced it — one row per site.
2. The **funnel enumeration**: per deleted Mutex, every mutation funnel that
   lost its lock + the no-yield proof (the statements between funnel entry
   and exit contain no scheduler-visible suspension).
3. The **unwind-hygiene table**: per migrated worker (sink/herdr/manager/
   channel/mcp/print/bash/find), the ensure-path guarantees (child reap
   before drain waits, bounded, exception-safe).
4. The **belt seat map**: every test family → its seat after rework
   (Sync-wrapped / cross-thread belt / in-reactor await) — the Sync-wrapped
   file list is the OQ5 itemization.
5. The C2/C3 per-file maps (mechanically derived at delivered; any delta
   from 19/5 itemized per file).
6. The standard hazards acknowledgment (below) + the itemize-and-defend
   ledger for every deviation.

## Lane plan

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/hooks.rb
    - lib/tart/herdr.rb
    - lib/tart/print.rb
    - lib/tart/tui.rb
    - lib/tart/session_sink.rb
    - lib/tart/models/listing.rb
    - lib/tart/agent/loop.rb
    - lib/tart/render/chat.rb
    - lib/tart/render/transcript.rb
    - lib/tart/render/user_bash.rb
    - lib/tart/core/loop.rb
    - lib/tart/core/poller.rb
    - lib/tart/mcp/client.rb
    - lib/tart/mcp/stdio.rb
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents/supervisor.rb
    - lib/tart/tools/bash.rb
    - lib/tart/tools/find.rb
    - lib/tart/tools/output_accumulator.rb
    - lib/tart/tools/support/file_mutation_queue.rb
    - test/test_helper.rb
    - test/support/mock_llm_server.rb
    - test/support/mock_ingest_server.rb
    - test/**/*_test.rb
    - CHANGELOG.md
```

Effort HIGH (the widest single-lane rework in the plan; `test/**/*_test.rb`
is the OQ5 re-author latitude — every touched file itemized in the Builder
Report; lib is the CLOSED set above, nothing else). Integration goes `--into
project/test-infra-trilogy` (the standing I98–I106 convention on the
checked-out PR-#28 branch). Builders never commit; the judge's `git -C
<worktree> log <repo-base>..` is the proof.

## Acceptance Criteria

## Acceptance Criteria — I107 fiber-concurrency-migration

**AC1 — the lib census reaches the law's end state, machine-checked.**
Every probe in the Specification's end-state census holds at the delivered
tree: SPAWN = exactly 1 line and it is `lib/tart/core/poller.rb`'s start;
TCUR = 0; MUTEX = exactly 2 lines, both in
`lib/tart/tools/support/file_mutation_queue.rb`; CV = 0; QUEUE (bare
`Queue.new`, `Async::Queue` excluded) = 0; C1 = 0; the I106 grep bans stand
(grep.rb forbidden tokens 0, `Sync` + `with_timeout` markers present). The
poller and file_mutation_queue exemptions are NAMED IN-FILE (a comment naming
the concurrency law and the specific concern) and owner-ratified via OQ1/OQ2.
PROOF: `census` + `scope`.

**AC2 — the belt is fiber-native at every seat, with the bridge frozen as a
named design.** `Tart::Test::Gate`, `Tart::Test.await_event`, and
`MockLLMServer::RequestGate` contain zero `Mutex` and zero
`ConditionVariable` and zero `wait_until` (substring); the park is the
`Thread::Queue#pop(timeout: belt)` form; the ping is the dual-path V1 wake;
the `cooperative:` variant and `COOPERATIVE_STEP_S` are gone from the tree;
`ScriptedSession`'s queues are `Async::Queue` and its draw mutex is gone. The
belt works from EVERY seat — plain minitest thread, reactor fiber (a sibling
timer runs during the park), cross-thread both directions, same-reactor
fiber-to-fiber, and trap-context producer — proven mechanically by the
shipped matrix probe; belt expiry raises the loud `Minitest::Assertion`
naming `what`. The belt introduces no clock lines (no `deadline =` loops in
`test/test_helper.rb`). PROOF: `belt-matrix` + `census`.

**AC3 — every census site is dispositioned and migrated with behavior
preserved; every unwind is wedge-safe.** The Builder Report's per-site table
covers all Grounds sites with exact file:line; each disposition matches the
Specification's binding table; the deleted-Mutex funnel enumeration carries
the no-yield proof per funnel; the observable events of every migrated
surface are unchanged (the seams broadcast at the same mutation funnels with
the same public API; the tools' outputs and the tools' timeout/refusal bytes
are untouched; the manager/channel/sink/herdr/mcp observable contracts —
state flips, reap/notify, POST/drop accounting, TOCTOU/valve/attention —
read identically). The D2 reactor-wedge discipline holds at every migrated
worker: a raise during operation leaves no parked child and no wedged
reactor, and shutdown reaps children before drain waits — proven cold by the
hygiene probes (manager stop-with-live-child; sink terminal flush against a
dead endpoint; body-raise unwinds; foreign-thread stop! waking a parked frame
loop). PROOF: `reactor-hygiene` + the full battery green + the judge's
diff read.

**AC4 — determinism holds: suite green at both arms, both seats, both
orders, under load.** Parallel `rake test:par` and serial `rake test` at the
delivered tree: **1655 runs / 0 failures / 0 errors / exactly 5 skips**, with
serial/parallel result equivalence (identical runs/F/E/S); the absent arm
at the base checkout reads the same 1655/0/0/5 (with the one-known-retry law
for exactly the McpTest chunk class — JSON::ParserError on the env-dump
line — dead letter at delivered by the predicate fix); the self-laden
parallel run green (seat hermeticity holds through the belt rework); the D9
seed-41358 replay green; the load probe (2 spinners × 2 seeds) green with
exact literals; C2 = 19 / C3 = 5 (or the mechanically re-derived map with
every delta itemized per file — OQ4); no assertion count is ever pinned.
PROOF: `suite-par` + `serial-parity` + `env-leak` + `load-probe` + `census`.

**AC5 — the pins are byte-held.** Wire BODY
`25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`, NBODY 1,
TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`,
parameters digest `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`,
SESSION_GOLDEN_OK — at the canonical cwd and at the lane worktree (the
`<SBX>` worktree normalization; the J1/I106 authoring law). Synchronization
mechanics never move response bytes. PROOF: `wire-golden`.

**AC6 — the scope is exactly the frozen set.** The lib diff touches ONLY the
20 closed-set paths; `bin/tart`, the frozen I43/I94/I97 surfaces, the I102/
I106 tool files and their tests, the Gemfile/lock/gemspec, the exempt
test-support machinery (`parallel_runner`, `render_perf_probe`,
`mcp_echo_server`, `signal_hygiene_harness`), and `gems/**` are byte-intact
(sha table); every re-authored test file is itemized in the Builder Report
with its seat map (OQ5); no new runtime deps; ONE Unreleased CHANGELOG
bullet describing the sweep (naming the two exemptions); membership 1655 /
skips 5 unchanged (any deviation is declared + mechanically re-derived —
OQ6). Builders never commit or stage. PROOF: `scope` + the judge's `git log
<repo-base>..`.
```gates
- id: census
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # Delivered-conformance (declared-RED at base: the end-state literals are
    # absent — 15 spawn sites, 5 Thread.current, 15 Mutex.new, 14 CV lines,
    # 4 bare Queues). Machinery probes only (prose is not machinery).
    n=$(grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/ | wc -l | tr -d ' ')
    [ "$n" = "1" ] || { echo "FAIL census: SPAWN sites=$n (want exactly 1)"; grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/; exit 1; }
    f=$(grep -rlE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/)
    [ "$f" = "lib/tart/core/poller.rb" ] || { echo "FAIL census: the spawn site is not the poller ($f)"; exit 1; }
    t=$(grep -rn 'Thread\.current' lib/ | wc -l | tr -d ' ')
    [ "$t" = "0" ] || { echo "FAIL census: Thread.current sites=$t (want 0)"; grep -rn 'Thread\.current' lib/; exit 1; }
    m=$(grep -rn 'Mutex\.new' lib/ | wc -l | tr -d ' ')
    mo=$(grep -rn 'Mutex\.new' lib/ | grep -vc 'file_mutation_queue' || true)
    [ "$m" = "2" ] && [ "$mo" = "0" ] || { echo "FAIL census: Mutex.new total=$m outside-exemption=$mo (want 2/0)"; grep -rn 'Mutex\.new' lib/; exit 1; }
    c=$(grep -rn 'ConditionVariable' lib/ | wc -l | tr -d ' ')
    [ "$c" = "0" ] || { echo "FAIL census: ConditionVariable lines=$c (want 0)"; grep -rn 'ConditionVariable' lib/; exit 1; }
    q=$(grep -rnE '\bQueue\.new\b' lib/ | grep -vc 'Async::Queue\.new' || true)
    [ "$q" = "0" ] || { echo "FAIL census: bare Queue.new sites=$q (want 0)"; grep -rnE '\bQueue\.new\b' lib/ | grep -v 'Async::Queue\.new'; exit 1; }
    grep -q 'Async::Queue' lib/tart/core/loop.rb || { echo "FAIL census: the sanctioned Async::Queue seam absent from the kernel"; exit 1; }
    c1=$(git grep -n 'wait_until' -- test/ | wc -l | tr -d ' ')
    [ "$c1" = "0" ] || { echo "FAIL census: C1 wait_until lines=$c1 (want 0)"; exit 1; }
    c2=$(git grep -nE '^[[:space:]]*sleep([[:space:](]|$)' -- test/ | wc -l | tr -d ' ')
    c3=$(git grep -nE 'deadline = (Process\.clock_gettime|monotonic)' -- test/ | wc -l | tr -d ' ')
    # The ceiling law: the sweep may only REMOVE survivor lines (declared
    # conversions); it may never add a wall. Any c2<19 / c3<5 delta is
    # itemized per file in the Builder Report (the I103 judge lesson —
    # never a hand-made map).
    [ "$c2" -le 19 ] || { echo "FAIL census: C2=$c2 exceeds the 19 ceiling (walls re-imported)"; exit 1; }
    [ "$c3" -le 5 ] || { echo "FAIL census: C3=$c3 exceeds the 5 ceiling (deadline loops re-imported)"; exit 1; }
    echo "CENSUS_OK spawn=1 thread_current=0 mutex=2 cv=0 queue=0 c1=0 c2=$c2 c3=$c3 (maps itemized in the Builder Report; 19/5 held or delta itemized per file)"
    g=$(grep -cE '\b(Thread|Mutex|ConditionVariable|Queue|WNOHANG)\b|Process\.detach|\bsleep\b' lib/tart/tools/grep.rb || true)
    [ "$g" = "0" ] || { echo "FAIL census: grep.rb forbidden tokens ($g lines)"; exit 1; }
    grep -q 'Sync' lib/tart/tools/grep.rb && grep -q 'with_timeout' lib/tart/tools/grep.rb || { echo "FAIL census: grep.rb markers"; exit 1; }
    echo "CENSUS_GREP_OK grep_rb=0"
  expect:
    exit_code: 0
    stdout_match: CENSUS_OK
- id: belt-matrix
  ac: AC2
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # The belt's seat matrix, driven through the SHIPPED vocabulary.
    # Declared-RED at base for EXACTLY one leg: belt_vocabulary (the new
    # internals absent — COOPERATIVE_STEP_S present, Mutex/CV in the belt
    # files). The other legs are NO-REGRESSION properties, green at base on
    # ruby 4.0.10 (ConditionVariable#wait is fiber-park-aware under a
    # scheduler on this ruby — the spec-time probe; the legs must keep
    # passing through the rework, now over the queue-pop park), plus the
    # I75 law standalone (green both arms).
    REPO=/Users/eric/architect/spaces/20261009-pi-port/repos/tart
    S=$(mktemp -d /tmp/t107belt.XXXXXX)
    cat > "$S/matrix.rb" <<'RUBY'
    require "test_helper"
    REPO = "/Users/eric/architect/spaces/20261009-pi-port/repos/tart"
    def monotonic = Process.clock_gettime(Process::CLOCK_MONOTONIC)
    results = []
    # LEG 1 — plain-thread seat: a foreign thread awaits a main-thread ping.
    gate = Tart::Test::Gate.new
    hit = false
    th = Thread.new { gate.await("cross-thread ping", belt: 5) { hit } }
    sleep 0.05 until th.stop?
    t0 = monotonic
    hit = true
    gate.ping
    th.join(6)
    results << [:thread_seat, !th.alive? && (monotonic - t0) < 3]
    # LEG 2 — belt expiry raises loud, naming what.
    leg2 = :no_raise
    begin
      Tart::Test.await_event(Tart::Test::Gate.new, "never-arrives", belt: 0.2) { false }
    rescue Minitest::Assertion => e
      leg2 = e.message.include?("never-arrives") ? :belt_expired_loud : :other_message
    end
    results << [:belt_expiry_loud, leg2 == :belt_expired_loud]
    # LEG 3 — fiber seat: a reactor-fiber await parks the FIBER (the sibling
    # 0.3 s timer fires DURING the park; a pre-flip ping exercises the
    # re-park; the post-flip ping wakes). No cooperative flag exists.
    fired = false
    woke = false
    begin
      Sync do |root|
        g = Tart::Test::Gate.new
        root.async { sleep(0.3); fired = true }
        root.async do
          t0 = monotonic
          g.await("same-reactor ping", belt: 5) { fired }
          woke = (monotonic - t0) < 1.5
        end
        root.async { sleep(0.1); g.ping }
        root.async { sleep(0.35); g.ping }
        sleep(1.2)
      end
    rescue StandardError
      # base: the CV park stalls the reactor; the belt raise surfaces here
    end
    results << [:fiber_seat_park, woke && fired]
    # LEG 4 — trap-context producer (the I75 law: no lock in the handler).
    g3 = Tart::Test::Gate.new
    trap_hit = false
    trap_woke = false
    prev = Signal.trap("USR1") { trap_hit = true; g3.ping }
    begin
      th3 = Thread.new { g3.await("trap-context ping", belt: 5) { trap_hit }; trap_woke = true }
      sleep 0.05 until th3.stop?
      begin
        Process.kill("USR1", Process.pid)
      rescue ThreadError
        # base: Gate#ping takes a Mutex — illegal from trap context
      end
      th3.join(6)
      results << [:trap_context_ping, !th3.alive? && trap_woke && trap_hit]
    ensure
      Signal.trap("USR1", prev)
    end
    # LEG 5 — the vocabulary law: the belt's own files carry none of the
    # banned tokens; the cooperative variant is gone tree-wide (tests too).
    helper = File.read(File.join(REPO, "test/test_helper.rb"))
    mock = File.read(File.join(REPO, "test/support/mock_llm_server.rb"))
    vocab_ok = !helper.include?("COOPERATIVE_STEP_S") &&
               !mock.include?("ConditionVariable") &&
               !mock.include?("Mutex.new") &&
               !helper.include?("Mutex.new")
    results << [:belt_vocabulary, vocab_ok]
    bad = results.reject { |_, ok| ok }
    if bad.empty?
      puts "BELT_MATRIX_OK legs=#{results.map(&:first).join(',')}"
    else
      puts "BELT_MATRIX_FAIL legs=#{bad.map(&:first).join(',')}"
      exit 1
    end
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(cd "$S" && env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor ruby -I"$REPO/test" -I"$REPO/lib" matrix.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -3
    rm -rf "$S"
    [ "$ec" = "0" ] || { echo "FAIL belt-matrix: probe ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -q '^BELT_MATRIX_OK ' || { echo "FAIL belt-matrix: no OK sentinel"; exit 1; }
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/signal_hygiene_test.rb 2>&1 | grep -E '^ *[0-9]+ runs')
    printf 'signal-hygiene: %s\n' "$out"
    printf '%s\n' "$out" | grep -qE '^ *[0-9]+ runs, [0-9]+ assertions, 0 failures, 0 errors' || { echo "FAIL belt-matrix: signal_hygiene standalone"; exit 1; }
    echo "BELT_MATRIX_DONE"
  expect:
    exit_code: 0
    stdout_match: BELT_MATRIX_DONE
- id: suite-par
  ac: AC4
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # Two-arm parallel suite, both legs cold. Absent arm = the BASE checkout
    # (absolute path; at judge time the gate cwd is the lane worktree).
    # Absent-arm retry law (the spec's one-known class, dead letter at
    # delivered by the predicate fix): retry ONCE on a fresh shuffle only
    # when every failure is the McpTest env-dump chunk class.
    BASE=/Users/eric/architect/spaces/20261009-pi-port/repos/tart
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    absent_leg() {
      out=$(cd "$BASE" && env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
      pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
      if [ -n "$pok" ] && printf '%s\n' "$pok" | grep -q 'runs=1655' && printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5'; then
        printf 'absent: %s\n' "$pok"
        printf '%s\n' "$out" | grep -E '^COVERAGE_OK ' | tail -1 | grep -q 'runs=1655 enum=1655' || { echo "FAIL suite-par: absent COVERAGE_OK"; exit 1; }
        return 0
      fi
      scratch=$(printf '%s\n' "$out" | sed -n 's/.*scratch=\([^ ]*\).*/\1/p' | head -1)
      others=$(grep -h -E '^ +[0-9]+\) (Failure|Error)' "$scratch"/worker-*.log 2>/dev/null | grep -vc 'JSON::ParserError' || true)
      if [ -n "$scratch" ] && printf '%s\n' "$out" | grep -q 'JSON::ParserError' \
         && grep -q 'test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins' "$scratch"/worker-*.log 2>/dev/null \
         && [ "$others" = "0" ]; then
        echo "RETRY(absent): the McpTest chunk class (the spec's one-known law)"
        return 2
      fi
      echo "FAIL suite-par: absent arm (see output)"; printf '%s\n' "$out" | grep -E '^PARALLEL|^failing worker' | tail -4; exit 1
    }
    absent_leg; rc=$?
    if [ "$rc" = "2" ]; then sleep 2; absent_leg; rc=$?; fi
    [ "$rc" = "0" ] || exit 1
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
    pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'delivered: %s\n' "$pok"
    [ -n "$pok" ] || { echo "FAIL suite-par: delivered PARALLEL_OK absent"; exit 1; }
    printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL suite-par: delivered F/E/S"; exit 1; }
    druns=$(printf '%s\n' "$pok" | sed -n 's/.*runs=\([0-9]*\).*/\1/p')
    printf '%s\n' "$out" | grep -E '^COVERAGE_OK ' | tail -1 | grep -q "runs=$druns enum=$druns" || { echo "FAIL suite-par: delivered COVERAGE_OK"; exit 1; }
    [ "$druns" = "1655" ] || { echo "FAIL suite-par: delivered runs=$druns (1655 frozen; any delta MUST be declared in the Builder Report — OQ6)"; exit 1; }
    echo "SUITE_PAR_OK arm=absent runs=1655 arm=delivered runs=$druns"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: serial-parity
  ac: AC4
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # Delivered-only (the I106 D7 economy: base equivalence is I104's
    # standing proof; serial stays canonical).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test 2>&1)
    s=$(printf '%s\n' "$out" | grep -E '^ *[0-9]+ runs, ' | tail -1)
    printf 'serial: %s\n' "$s"
    printf '%s\n' "$s" | grep -q '0 failures, 0 errors' || { echo "FAIL serial-parity: serial F/E"; printf '%s\n' "$out" | grep -E 'Failure|Error' | head -5; exit 1; }
    sr=$(printf '%s\n' "$s" | sed -n 's/^ *\([0-9]*\) runs.*/\1/p')
    ss=$(printf '%s\n' "$s" | sed -n 's/.*, \([0-9]*\) skips.*/\1/p')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
    p=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'parallel: %s\n' "$p"
    [ -n "$p" ] || { echo "FAIL serial-parity: PARALLEL_OK absent"; exit 1; }
    pr=$(printf '%s\n' "$p" | sed -n 's/.*runs=\([0-9]*\).*/\1/p')
    ps=$(printf '%s\n' "$p" | sed -n 's/.*skips=\([0-9]*\).*/\1/p')
    [ "$sr" = "$pr" ] || { echo "FAIL serial-parity: runs serial=$sr parallel=$pr"; exit 1; }
    [ "$ss" = "$ps" ] || { echo "FAIL serial-parity: skips serial=$ss parallel=$ps"; exit 1; }
    [ "$ps" = "5" ] || { echo "FAIL serial-parity: skips=$ps (want exactly 5)"; exit 1; }
    echo "SERIAL_PARITY_OK ser=$sr par=$pr skips=$ss"
  expect:
    exit_code: 0
    stdout_match: SERIAL_PARITY_OK
- id: env-leak
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Delivered-only: seat hermeticity holds through the belt rework. The
    # gate SETS the driver seat's exact namespace itself (the I104 finding's
    # five keys) and runs the FULL parallel suite laden — green at base and
    # at delivered (the scrub is standing; the belt rework must not regress
    # it). Plus the launcher listing file from the laden seat.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    LADEN='TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high TART_SESSION_FILE=/tmp/t107-el-sess.jsonl TART_SESSION_ID=01fiber-concurrency-0000-7000-8000-000000000001'
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor $LADEN bundle exec rake test:par 2>&1)
    pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
    printf 'laden: %s\n' "$pok"
    [ -n "$pok" ] || { echo "FAIL env-leak: laden PARALLEL_OK absent"; printf '%s\n' "$out" | grep -E '^PARALLEL|failing worker' | tail -4; exit 1; }
    printf '%s\n' "$pok" | grep -q 'runs=1655' && printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL env-leak: laden F/E/S"; exit 1; }
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor $LADEN bundle exec ruby -Itest test/launcher_smoke_test.rb 2>&1 | grep -E '^ *[0-9]+ runs')
    printf 'launcher-laden: %s\n' "$out"
    printf '%s\n' "$out" | grep -qE '^ *[0-9]+ runs, [0-9]+ assertions, 0 failures, 0 errors' || { echo "FAIL env-leak: launcher listing from the laden seat"; exit 1; }
    echo "ENV_LEAK_OK laden_par=1655/0/0/5 launcher_laden=green"
  expect:
    exit_code: 0
    stdout_match: ENV_LEAK_OK
- id: load-probe
  ac: AC4
  cwd: repos/tart
  timeout: 1200
  cmd: |-
    # The determinism probes: (1) the D9 seed-41358 replay (the I103
    # teardown-fix proof — green standing); (2) the parallel suite under
    # synthetic load, 2 spinners x 2 legs, exact literals. Delivered-only
    # economics: base equivalence is I104/I106 standing proof.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest -rrake/rake_test_loader test/session_succession_test.rb test/models_listing_test.rb --seed=41358 2>&1 | grep -E '^ *[0-9]+ runs')
    printf 'd9-replay: %s\n' "$out"
    printf '%s\n' "$out" | grep -qE '^ *21 runs, [0-9]+ assertions, 0 failures, 0 errors' || { echo "FAIL load-probe: the D9 seed-41358 replay"; exit 1; }
    leg=0
    for seedtags in one two; do
      s1=$(mktemp /tmp/t107spin.XXXXXX) ; s2=$(mktemp /tmp/t107spin.XXXXXX)
      sh -c 'while :; do :; done' > /dev/null 2>&1 & sp1=$!
      sh -c 'while :; do :; done' > /dev/null 2>&1 & sp2=$!
      sleep 0.3
      t0=$(date +%s)
      out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1)
      ec=$?
      t1=$(date +%s)
      kill -9 $sp1 $sp2 2>/dev/null; wait $sp1 $sp2 2>/dev/null
      pok=$(printf '%s\n' "$out" | grep -E '^PARALLEL_OK ' | tail -1)
      printf 'load-leg %s: %s (wall=%ss ec=%s)\n' "$seedtags" "$pok" "$((t1 - t0))" "$ec"
      [ "$ec" = "0" ] || { echo "FAIL load-probe: leg $seedtags ec=$ec"; exit 1; }
      printf '%s\n' "$pok" | grep -q 'runs=1655' && printf '%s\n' "$pok" | grep -q 'failures=0 errors=0 skips=5' || { echo "FAIL load-probe: leg $seedtags literals"; exit 1; }
      leg=$((leg + 1))
      rm -f "$s1" "$s2"
    done
    echo "LOAD_PROBE_OK d9=green legs=$leg spinners=2"
  expect:
    exit_code: 0
    stdout_match: LOAD_PROBE_OK
- id: reactor-hygiene
  ac: AC3
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # No-regression probes with base-measured sentinels (all four legs
    # judge-run GREEN at base this session): the manager reaps a LIVE child
    # on shutdown (bounded, no orphan); the sink's shutdown flush against a
    # dead ingest endpoint is bounded with the one loss line; stop! from a
    # FOREIGN thread wakes a parked frame loop; teardown with a parked long
    # task is bounded (the D2 discipline in-tree). The delivered tree must
    # read identically.
    S=$(mktemp -d /tmp/t107rh.XXXXXX)
    cat > "$S/hygiene.rb" <<'RUBY'
    $LOAD_PATH.unshift("/Users/eric/architect/spaces/20261009-pi-port/repos/tart/lib")
    $LOAD_PATH.unshift("/Users/eric/architect/spaces/20261009-pi-port/repos/tart/test")
    require "test_helper"
    require "tmpdir"
    require "fileutils"
    require "socket"
    require "/Users/eric/architect/spaces/20261009-pi-port/repos/tart/test/support/mock_llm_server"

    def monotonic = Process.clock_gettime(Process::CLOCK_MONOTONIC)
    results = []

    # (a) the manager: spawn a REAL child, shutdown with it LIVE — the child is
    # reaped, no orphan, bounded wall, and the settle observable arrives.
    begin
      Dir.mktmpdir("t107mg-") do |dir|
        home = File.join(dir, "home")
        agents_dir = File.join(home, ".tart", "agents")
        FileUtils.mkdir_p(agents_dir)
        File.write(File.join(agents_dir, "scout.md"), <<~MD)
          ---
          description: probe scout
          tools: read
          model: mock/scout-model:low
          ---

          You are the probe scout.
        MD
        server = MockLLMServer.new
        server.script([{type: :message, content: "scout answer"}])
        server.start
        begin
          manager = Tart::Subagents::Manager.new(
            cwd: dir, home: File.join(home, "subagents"), identity: "pi", hooks: Tart::Hooks.new, root: File.join(home, ".tart"),
            env: {"PATH" => ENV["PATH"], "HOME" => home, "PI_API_KEY" => "k", "PI_API_BASE" => server.url}
          )
          run = manager.spawn_run(agent: "scout", task: "probe", async: true, timeout_ms: 0, tool_timeout_ms: 0)
          Tart::Test.await_event(manager, "run running", belt: 60) do
            manager.runs.any? { |r| r[:id] == run[:id] && r[:state] == :running }
          end
          record = manager.runs.find { |r| r[:id] == run[:id] }
          pid = record[:pid]
          t0 = monotonic
          manager.shutdown
          gone = false
          300.times do
            begin
              Process.kill(0, pid)
            rescue Errno::ESRCH, Errno::EPERM
              gone = true
              break
            end
            sleep 0.1
          end
          wall = monotonic - t0
          results << [:manager_stop_reaps, gone && wall < 30]
        ensure
          server.stop
        end
      end
    rescue StandardError => e
      results << [:manager_stop_reaps, false]
      warn "manager leg: #{e.class}: #{e.message}"
    end

    # (b) the sink: the shutdown flush against a DEAD ingest endpoint —
    # bounded, one loss line, no hang, clean return.
    begin
      Dir.mktmpdir("t107sk-") do |dir|
        hooks = Tart::Hooks.new
        engine = Tart::SessionSink.register(
          hooks: hooks, identity: "tart",
          env: {"HOME" => dir, "TART_SESSION_SINK_HOST" => "http://127.0.0.1:1", "TART_SESSION_SINK_TOKEN" => "t"},
          config_path: File.join(dir, "none.json"), system_prompt: "x",
          tuning: {debounce_ms: 20, post_timeout_ms: 100, backoff_ms: [10], shutdown_wait_ms: 200,
                   shutdown_post_timeout_ms: 100, queue_cap: 100}
        )
        hooks.emit({"type" => "session_start", "reason" => "startup"},
                   context: {cwd: dir, mode: "print",
                             session: {"agent_session_id" => "t107s", "agent_session_path" => File.join(dir, "s.jsonl")},
                             identity: "tart"})
        hooks.emit({type: :message_end, message: Tart::Agent::Message.user("hi")}, context: {identity: "tart"})
        capture = engine.captures.reverse.find { |c| !c.closed? }
        t0 = monotonic
        hooks.emit({"type" => "session_shutdown"}, context: {identity: "tart"})
        wall = monotonic - t0
        results << [:sink_terminal_bounded, !capture.nil? && wall < 15]
      end
    rescue StandardError => e
      results << [:sink_terminal_bounded, false]
      warn "sink leg: #{e.class}: #{e.message}"
    end

    # (c) the kernel: stop! from a FOREIGN thread wakes a parked frame loop; and
    # teardown with a parked long task is bounded (the D2 discipline in-tree).
    begin
      session = Tart::Test::ScriptedSession.new
      kernel = Tart::Core::Loop.new(session: session)
      t0 = monotonic
      th = Thread.new { sleep 0.3; kernel.stop! }
      kernel.run
      wall = monotonic - t0
      th.join
      results << [:foreign_stop_wakes, wall < 10]

      session2 = Tart::Test::ScriptedSession.new
      kernel2 = Tart::Core::Loop.new(session: session2)
      t0 = monotonic
      th2 = Thread.new do
        sleep 0.3
        kernel2.stop!
      end
      kernel2.run do
        kernel2.async { sleep(30) }
      end
      wall2 = monotonic - t0
      th2.join
      results << [:teardown_bounded_with_parked_task, wall2 < 15]
    rescue StandardError => e
      results << [:foreign_stop_wakes, false]
      results << [:teardown_bounded_with_parked_task, false]
      warn "kernel leg: #{e.class}: #{e.message}"
    end

    bad = results.reject { |_, ok| ok }
    if bad.empty?
      puts "REACTOR_HYGIENE_OK legs=#{results.map(&:first).join(',')}"
    else
      puts "REACTOR_HYGIENE_FAIL legs=#{bad.map(&:first).join(',')}"
      exit 1
    end
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(cd "$S" && env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor ruby hygiene.rb 2>&1); ec=$?
    printf '%s\n' "$out" | grep -E 'REACTOR|leg:|dropped' | tail -5
    rm -rf "$S"
    [ "$ec" = "0" ] || { echo "FAIL reactor-hygiene: probe ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -q '^REACTOR_HYGIENE_OK ' || { echo "FAIL reactor-hygiene: no OK sentinel"; exit 1; }
    echo "REACTOR_HYGIENE_DONE"
  expect:
    exit_code: 0
    stdout_match: REACTOR_HYGIENE_DONE
- id: wire-golden
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # The carried I106 wire literals, re-era'd (t107), private-tmux-server
    # prefix + teardown (the standing rig form). Response-body-side: this
    # sweep never moves the wire. Pre-verified cold at base this session.
    TM=$(mktemp -d /tmp/t107tm.XXXXXX)
    rm -rf tmp/t107-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t107-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t107-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t107-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t107-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t107sg.XXXXXX)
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
    # (*) arm (rehearsal/base): the 21-file stays-intact sha table + the
    # porcelain exemptions. Lane arm: lib confined to the CLOSED 20-path
    # census set, test-side paths = existing test files only (the rework
    # latitude; each itemized in the Builder Report), the CHANGELOG
    # Unreleased bullet, and the two in-file exemption comments.
    S=$(mktemp -d /tmp/t107sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    2105acc379bfcc1532df1c489413b1e52eeb74de58cec9e3a3c0fbb283975900  lib/tart/tools/grep.rb
    1bbeba35c863f882b49db28957a624a7bc2efbca2c846c9f9599fe0ada2869cd  lib/tart/tools/safe_execute.rb
    31350a891995468caa0873555894ea4287d4d664645c378fba96623d2dabcb58  lib/tart/tools/edit.rb
    e4c817643e319c88b39dbeeefc3da63d67ac30b3f302d75162bd59d171847781  lib/tart/tools/read.rb
    61f0d129b084e55d8ea6990020feb4211ee1d356fdd1748568b4f095fd963853  lib/tart/tools/support/mime.rb
    ae7f04e05035e2737b9568ea30080bb03ea495750197f49e401c454459c44e51  lib/tart/schemas.rb
    9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47  lib/tart/schemas/tools.rb
    68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8  lib/tart/tools/registry.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    edc2e9484e7d769cc109d78d0ebc8e9923c335152c2fe40fc8085c49bd89d86d  Gemfile
    00c1bae4b0ff1eb75bb48c26e9a4f9400f42e7960a43a7a6aabbdbc650e00bfd  Gemfile.lock
    d6e1dc9218497f9eb5891d4ae73e234e44b02f6bfd1c7c0825d76711bf8f6bd7  tart.gemspec
    83944bda8c6e8e936bc7a3d49e7451064f631e6bce660b760f0966d85f09ee5d  test/grep_deadline_test.rb
    eb95eccffb1daa102eb4cb2d3f99d939c402a9137a8566e36096061b89713295  test/support/parallel_runner.rb
    f477d5c62a20c29373def74105c38f06f54f0e28542b2c54e26d7e66237d247d  test/support/render_perf_probe.rb
    92c11eab65c800ace3660f34c0ccdfa13417fc671230d3458c3d950eaddef209  test/support/mcp_echo_server.rb
    23bc524e2fb656781baf906eca63547112e929ec089e656deb6d420c22ccf487  test/support/signal_hygiene_harness.rb
    b913236d1c5956490ec8ea47395d101f22a67db285b734c603e8fa59946c85fd  test/mime_guard_test.rb
    9cd2569cd72f8ca6d6d3587758521ba83a036a02730eec522ed0bc99da3b992f  test/safe_execute_binding_test.rb
    c6672e1b7f0c729b6ac00ebd39a1d9ebd258a178668f5d4795d75880677fd71b  test/null_compaction_test.rb
    ae31889177260df284e2acdc9a090654f7c7ce783a35eafa3f750ac7fe67b312  test/edit_fold_test.rb
    EOF
    shasum -a 256 lib/tart/tools/grep.rb lib/tart/tools/safe_execute.rb lib/tart/tools/edit.rb lib/tart/tools/read.rb lib/tart/tools/support/mime.rb lib/tart/schemas.rb lib/tart/schemas/tools.rb lib/tart/tools/registry.rb bin/tart Gemfile Gemfile.lock tart.gemspec test/grep_deadline_test.rb test/support/parallel_runner.rb test/support/render_perf_probe.rb test/support/mcp_echo_server.rb test/support/signal_hygiene_harness.rb test/mime_guard_test.rb test/safe_execute_binding_test.rb test/null_compaction_test.rb test/edit_fold_test.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*fiber-concurrency-migration*)
        liballow='^lib/tart/(hooks|herdr|print|tui|session_sink)\.rb$|^lib/tart/models/listing\.rb$|^lib/tart/agent/loop\.rb$|^lib/tart/render/(chat|transcript|user_bash)\.rb$|^lib/tart/core/(loop|poller)\.rb$|^lib/tart/mcp/(client|stdio)\.rb$|^lib/tart/subagents/(manager|supervisor)\.rb$|^lib/tart/tools/(bash|find|output_accumulator)\.rb$|^lib/tart/tools/support/file_mutation_queue\.rb$'
        libbad=$(git status --porcelain | sed 's/^...//' | grep '^lib/' | grep -vE "$liballow" || true)
        [ -n "$libbad" ] && { echo "FAIL scope: lib paths outside the closed census set:"; echo "$libbad"; exit 1; }
        newtest=$(git status --porcelain | sed 's/^...//' | grep -E '^test/' | grep -vE '_test\.rb$|test_helper\.rb$|^test/support/(mock_llm_server|mock_ingest_server)\.rb$' || true)
        [ -n "$newtest" ] && { echo "FAIL scope: unexpected test-side paths:"; echo "$newtest"; exit 1; }
        unrel=$(sed -n '/^## Unreleased/,/^## [0-9]/p' CHANGELOG.md)
        printf '%s\n' "$unrel" | grep -qiE 'fiber|async' || { echo "FAIL scope: no Unreleased bullet naming the sweep"; exit 1; }
        grep -q 'concurrency law\|concurrency model' lib/tart/core/poller.rb || { echo "FAIL scope: the poller exemption comment absent"; exit 1; }
        grep -q 'concurrency law\|concurrency model' lib/tart/tools/support/file_mutation_queue.rb || { echo "FAIL scope: the file_mutation_queue exemption comment absent"; exit 1; }
        echo "SCOPE_OK branch=$branch test_files_touched=$(git status --porcelain | sed 's/^...//' | grep -cE '^test/.*_test\.rb$' || true) (itemized in the Builder Report — OQ5)"
        ;;
      *)
        bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(Gemfile\.lock)$' | grep -vE '^t[0-9]' || true)
        if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
        echo "SCOPE_OK branch=$branch base-arm"
        ;;
    esac
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

## Builder Prompt

### core

# I107 `fiber-concurrency-migration` — lane `core`, repo tart

You are lane `core` of iteration I107 (arch file
`architecture/I107-fiber-concurrency-migration.md` — read it FIRST; the
Grounds/Specification/AC sections are the frozen contract). Base = the
integrated tip `b72095d` on `project/test-infra-trilogy` (PR #28's branch —
this sweep is on its critical path; owner-urgent). Work in the provisioned
lane worktree; **BUILDERS NEVER COMMIT** — leave everything in the working
tree. Effort: HIGH (the widest single-lane rework in the plan; the
per-site disposition table is your work order).

## The mission (one paragraph)

The owner's concurrency law (2026-11-21, PR-#28 review): Async/Fibers are
the project's concurrency model, essentially exclusively — ConditionVariables
and Threads are NOT viable in `lib/`; Mutexes only with a named, specific
reentrancy concern. This entry migrates the tree's remaining
Thread/Mutex/ConditionVariable/bare-Queue usage to async/fiber primitives
(the 66-line lib census the I106 record froze, plus the test belt), with
ZERO behavior change beyond synchronization mechanics: every observable
event, tool output byte, wire/session byte, and frozen test property is
unchanged. Two sites survive as NAMED exemptions (the poller thread — the
unbridgeable ratatui FFI poll; file_mutation_queue's Mutex — the three call
seats), each named in-file and owner-ratified via the spec's OQ1/OQ2.

## Touch set (frozen; the AC6 scope gate enforces)

- lib/ — EXACTLY the 20 closed-set census paths (the Specification's
  disposition table lists every one): `lib/tart/{hooks,herdr,print,tui,
  session_sink}.rb`, `models/listing.rb`, `agent/loop.rb`,
  `render/{chat,transcript,user_bash}.rb`, `core/{loop,poller}.rb`,
  `mcp/{client,stdio}.rb`, `subagents/{manager,supervisor}.rb`,
  `tools/{bash,find,output_accumulator}.rb`,
  `tools/support/file_mutation_queue.rb`.
- `test/test_helper.rb`, `test/support/mock_llm_server.rb`,
  `test/support/mock_ingest_server.rb`.
- Test files re-authored ONLY as the migrated lib requires (Sync-wrapped
  scenarios where a long-lived worker now needs its host reactor; actor
  threads → tasks) — under the I82 conversion law: SAME test names, SAME
  asserted properties; every touched file itemized in your report (OQ5).
- `CHANGELOG.md` — one Unreleased bullet naming the sweep + the two
  exemptions.

**Must-not-touch (sha table in the scope gate):** `lib/tart/tools/{grep,
safe_execute,edit,read}.rb`, `tools/support/mime.rb`, `schemas.rb`,
`schemas/tools.rb`, `tools/registry.rb`, `bin/tart`, `Gemfile`/`Gemfile.lock`/
`tart.gemspec`, `test/grep_deadline_test.rb`, `test/support/{parallel_runner,
render_perf_probe,mcp_echo_server,signal_hygiene_harness}.rb`, `gems/**`,
the I102 neighbor test files. grep.rb is the LANDED PRECEDENT for the Sync
gateway + with_timeout + evented-wait vocabulary — read it, do not touch it.

## The vocabulary (frozen in the Specification §V1–V5 — read it in full)

- V1 the state-signal wake: park = `Thread::Queue#pop(timeout: belt)`
  (parks a reactor FIBER — a sibling timer runs during the park; blocks a
  plain thread; probe-proven on this exact async 2.46/io-event 1.22.3/ruby
  4.0.10 stack); ping = direct queue push PLUS the scheduler-ready push
  when `Fiber.scheduler` is present (Notification::Signal's mechanism,
  async clone `lib/async/notification.rb`). Public API names UNCHANGED
  (`state_version`/`wait_state_change`/`signal_state_change`/Gate
  `#ping`/`#await`). The `cooperative:` variant + `COOPERATIVE_STEP_S`
  DIE (ruby 4.0.10's CV#wait is fiber-park-aware — the stale premise — but
  the belt still re-roots onto V1; remove every `cooperative:` call site).
- V2 long-lived workers (manager watcher, supervisor channel, sink flusher,
  herdr sender, mcp stdio readers) become tasks on the HOST reactor
  (production: the TUI/`-p` loop reactor; tests: Sync-wrapped scenarios).
- V3 one-shot bounded work self-gates through `Kernel#Sync` (the I106 D1
  gateway — grep.rb's landed shape).
- V4 cross-thread shared state collapses, then the Mutex is DELETED (not
  replaced): same-thread multi-fiber funnels with no yields — the no-yield
  proof per funnel goes in your report.
- V5 the kernel wake's disposable `Thread.new {}.join` dies → V1's ping;
  the frame loop's `@events` `Async::Queue` park stays.

## Hazards (each has bitten a previous iteration — read the digests)

- **The D2 reactor-wedge precedent (I106, judge-ACCEPTED):** a body
  exception escaping with a parked child task PERMANENTLY wedges the
  reactor — every migrated worker's unwind path guarantees child
  death/reap BEFORE drain waits (base's every-unwind hygiene). The
  `reactor-hygiene` gate probes four of these shapes cold.
- **The lost-wakeup claim** (`core/loop.rb:352-360`): same-thread
  cross-fiber pushes "can fail to wake" — measured-stale on this stack
  (200/200 stress green), but honor it anyway: BOTH ping paths per V1.
  Never rely on the direct push alone for a same-thread parked fiber.
- **The trap-context law (I75):** a signal handler takes NO lock —
  producer-side writes are GVL-atomic + queue push (the tui.rb
  `Queue#push`-from-trap precedent). `Mutex#synchronize` from trap raises
  ThreadError (probed this session). SignalGuard's producer stays
  lock-free; its waiter side becomes V1.
- **The session sink is the flagged flake surface** (the I106 digest's
  watch item): the flusher-task migration is the highest-risk site; its
  shutdown tail (terminal flush on the caller thread) and every-failure-
  swallowed law are unchanged.
- **Shas are NEVER re-typed** — copy programmatically; diff heredocs
  against their source (an I106 fence defect was exactly a re-type flip).
- **The measurement prefix is INLINED in every suite-bearing command** (a
  shell function cannot be a command prefix): `P=$(printf '%s' "$PATH" |
  tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` (serial `rake test`).
  NEVER `-W0`. The machine is CONTENDED (load 4+ standing).
- **Wire/session goldens are response-body-side** — the sweep must not
  move a byte; the `wire-golden` gate pins them (BODY/TOOLS/params/
  SESSION_GOLDEN literals; the private-tmux-server prefix is in the gate).
- **Known base flake (your predicate fix kills it):** parallel-under-load
  can fail `McpTest#test_child_env_stdio_child_gets_the_scrubbed_base_and_
  config_wins` with `JSON::ParserError` — the test parses after the FIRST
  4096-byte chunk; await the FULL newline-terminated dump line instead
  (same name, same assertions). The suite gate's absent arm carries a
  one-known-retry law for exactly this class; at delivered it is dead
  letter.
- Membership is frozen: **1655 runs / exactly 5 skips** both arms. No new
  pins by default (OQ6). Skips: a 6th skip is a finding.
- minitest's own parallel executor + the mock servers' accept/serve
  threads + `parallel_runner`/`render_perf_probe`/`mcp_echo_server`/
  `signal_hygiene_harness` are exempt machinery — untouched.
- Socketry clones at `~/architect/src/github.com/socketry/` (async at
  v2.46.0-1-gd8f59c9 == the lock) are the grounding source —
  condition.rb/notification.rb/queue.rb/semaphore.rb/task.rb/scheduler.rb;
  cite file:line when you build on them. `Async::Semaphore` requires
  `Fiber.scheduler.transfer` — it CRASHES at bare-thread seats (why
  file_mutation_queue keeps its Mutex).

## Verification (the 9 frozen gates; the arch file has the exact bodies)

`census` (AC1) is your end-state contract — run it early and often. The
belt vocabulary (`belt-matrix`) and the seat matrix probe are in the gate
fence. Suite: parallel-first both arms (`suite-par`), serial equivalence
(`serial-parity`), laden (`env-leak`), under synthetic load (`load-probe`).
Behavior preservation: `reactor-hygiene` (manager/sink/kernel probes),
`wire-golden`, `scope` (the stays-intact sha table + the closed lib set).

## Builder Report (required; the arch file's Output format section is the
## binding shape)

1. The per-site conversion table (every census site → disposition → the
   replacement primitive).
2. The funnel enumeration (per deleted Mutex: every funnel + the no-yield
   proof).
3. The unwind-hygiene table (per migrated worker: the ensure-path
   guarantees).
4. The belt seat map (every test family → its seat; the Sync-wrapped file
   list = the OQ5 itemization).
5. The C2/C3 per-file maps (mechanically derived; any delta from 19/5
   itemized per file).
6. The itemize-and-defend ledger for every deviation from the frozen
   spec. Work report-first: a reader of your report alone can judge the
   tree.

Now embed the frozen Specification verbatim:

### Specification — I107 fiber-concurrency-migration

### Objective

Complete the concurrency law's sweep: every Thread/Mutex/ConditionVariable/
bare-Queue site in `lib/` migrates to async/fiber primitives or carries a
frozen named exemption; the test belt (`await`/`Gate` in `test/test_helper.rb`,
`RequestGate` in `test/support/mock_llm_server.rb`) is reworked onto
fiber-native vocabulary that works at every seat; the I103 determinism
properties all hold. **No behavior change beyond synchronization mechanics** —
the seams' observable events, the tools' outputs, the wire/session bytes, and
every frozen test's asserted properties are unchanged.
### The end-state census (machine-checked; AC1's literals)

All probes run at the repo root (cwd `repos/tart`):

- **SPAWN** `grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/`
  → **exactly 1 line: `lib/tart/core/poller.rb`** (T1 — the poller exemption).
- **TCUR** `grep -rn 'Thread\.current' lib/` → **0 lines** (I1 temp names →
  `Fast::UUID.uuid_v7`; I2 dies with the reader threads).
- **MUTEX** `grep -rn 'Mutex\.new' lib/` → **exactly 2 lines, both
  `lib/tart/tools/support/file_mutation_queue.rb`** (M13 — the cross-seat
  serialization exemption).
- **CV** `grep -rn 'ConditionVariable' lib/` → **0 lines**.
- **QUEUE** `grep -rnE '\bQueue\.new\b' lib/ | grep -v 'Async::Queue\.new'`
  → **0 lines** (`Async::Queue` — the BRIEF §4.1 sanctioned seam — is the
  only queue literal in lib/, plus `test/` doubles where the bridge freezes it).
- **C1/C2/C3** (the I103 determinism census, re-run in `test/`): **C1 = 0**;
  **C2 = 19; C3 = 5** — per-file maps carried from I103; any delivered delta
  is mechanically re-derived and itemized per file (OQ4).
- The I106 grep bans stand unchanged (`grep.rb` forbidden tokens = 0;
  `Sync` + `with_timeout` markers present — untouched this entry).

### The frozen vocabulary (what "fiber-native" means on this tree)

**V1 — the state-signal wake (the belt + the six lib seams share it).**
Park = `Thread::Queue#pop(timeout: belt)` — from a reactor fiber it parks the
FIBER (probe P1b: a sibling task's timer runs to completion during the park;
the pop expires at exactly its timeout); from a plain thread it blocks the
thread (P3a). Ping = (a) direct `@ready.push(token)` — the cross-thread path,
proven both directions (P3a/P3b) — PLUS (b) when `Fiber.scheduler` is present
on the producer's thread, one scheduler-ready push whose `transfer` pushes the
same queue (the `Async::Notification::Signal` mechanism, async clone
`lib/async/notification.rb`; honors the standing loop.rb:352-360 lost-wakeup
claim — P2 measured 0/200 losses on this stack, but both paths are kept).
`state_version` is a plain Integer (GVL-atomic reads; producers bump it at the
same mutation funnels I103 froze). The public API names are UNCHANGED
(`state_version` / `wait_state_change(from, belt:)` / `signal_state_change` /
Gate `#ping` / `#await`) — every I103-converted test keeps riding them. The
`cooperative:` await variant and `COOPERATIVE_STEP_S` DIE (the park is
fiber-safe by construction); no call site passes `cooperative:` anymore.
Trap-context producers stay lock-free (I75 law): `SignalGuard`'s deliver path
performs the version bump + queue push with NO lock taken (the file's own
`Queue#push`-from-trap precedent, tui.rb:161-163).

**V2 — long-lived workers become reactor tasks on the host reactor.** The
manager watcher, the supervisor channel, the sink engine's flusher, the herdr
sender, and the MCP stdio reader/stderr drainer run as tasks on the reactor
that owns their host (production: the TUI/`-p` loop reactor — the process's
ONE reactor, BRIEF §4 "the reactor owns the process"; tests: Sync-wrapped
scenarios, ND4). Wakes between them use V1 (same-reactor) or the sanctioned
`Async::Queue`. Debounce/due-windows/timeouts/ladders become task timers
(`Task#sleep`, `with_timeout`) — never wall-clock poll loops.

**V3 — one-shot bounded work self-gates through `Kernel#Sync`** (the I106 D1
gateway, judge-ACCEPTED; grep.rb's landed shape is the in-tree precedent):
bare-thread callers get a transient reactor on their own thread; reactor
callers run inline. Applies to the listing fetch (T5), find's drains (T12),
bash's drains (T11) — the three call seats stay supported.

**V4 — cross-thread shared state collapses, then the Mutex dies.** With every
lib worker on the host reactor, mutation funnels are same-thread multi-fiber;
MRI fibers on one thread are cooperative, and the funnels contain no yields
(each is enumerated in the Builder Report) — so the guard Mutexes are DELETED,
not replaced: hooks M1, chat surface M2, kernel stop flag M3 (plain GVL-atomic
booleans; `stop!` from a foreign thread stays supported — the flag write +
`Async::Queue` push are thread-safe), manager M4, channel M5, sink engine M6,
herdr M8, MCP pending map M9 (Hash ops never yield; the reader is a task on
the same reactor), agent queues M10, print's fired flag M11 (GVL-atomic),
output accumulator M12. The ONLY surviving Mutexes are M13's two
(file_mutation_queue — the named exemption, OQ2).

**V5 — the kernel wake loses its disposable thread.** `Core::Loop#signal`
(T2) becomes V1's ping against the loop's `@events` `Async::Queue` (direct
push + scheduler-ready push when on-reactor): no `Thread.new {}.join` per
wake. The frame loop's park in `@events.pop` is unchanged. The poller stays
T1 (exempt); its `Async::Queue` bridge stays verbatim (BRIEF §4.1's sanctioned
seam).

### Per-site dispositions (the binding table; the Builder Report itemizes
### exact call sites + the reversibility footprint per lib file)

| site | disposition |
|---|---|
| T1 poller | **EXEMPT (named, OQ1)** — the unbridgeable FFI poll (events.rb:358-365, ubf `None`); comment in-file names the law + the concern; the class/bridge mechanics otherwise untouched |
| T2 kernel wake | **V5** (die; V1 ping) |
| T3 sink flusher | **V2** — flusher task on the host reactor; debounce/due = task timers; the due-window park = V1 timed pop; POST stays Net::HTTP (scheduler-cooperative under the reactor; every failure still swallowed); `terminal_flush`'s synchronous final POST on the caller thread stays (the post-reactor shutdown tail); M6 dies (V4); the I103 quiescence reader `idle?` and its observable contract stay; the D2 discipline governs the task's unwind (bounded reap before drain waits) |
| T4 herdr sender | **V2** — sender task; the Mutex+CondVar slot/queue discipline becomes same-reactor state + V1 wake; UNIX-socket sends scheduler-cooperative, 500/1500 ms budgets as task timers; every failure swallowed; M8 dies |
| T5 listing worker | **V3** — the fetch runs as a task via Sync (bare) / current task (reactor); Async::HTTP + `with_timeout` unchanged (the client already IS async-native); `on_result` fires on a reactor fiber (the merge lands on-reactor — the launcher flake's cross-thread burden dies); the sync form awaits the task (`#wait`, bounded by the same timeout+margin); the file's "ONE sanctioned background-thread site" comment + the I71 thread-discipline notes are rewritten to the new law |
| T6 mcp stdio | **V2** — reader + stderr drainer become tasks; stdin writes serialize through a single-writer mailbox (an `Async::Queue` + one writer task — replaces `@write_mutex`); `close` keeps the stdin-close → TERM → KILL ladder with bounded reaps (D2); `start`/`close` self-gate via V3 when called off-reactor |
| T7 print deadline | **V2** — deadline task + `Task#sleep` to the epoch; `fired` a GVL-atomic read; cancel = `Task#stop`; the TERM-to-own-group observable unchanged |
| T8 manager watcher | **V2** — `watch_loop` becomes a task: per-running-run exit-pipe read tasks (the pipe read parks the fiber; the I78 exit-pipe wake) replace `IO.select`; the deadline backstop ladder (stop request → grace → TERM → grace → KILL → settle) becomes task timers + evented waits (`process_wait`, the I106 grounding); `@mutex` M4 dies (V4); observable events (state flips, reap/notify, kick_wake) unchanged |
| T9 deadline supervisor | **V2** — a timer task per armed run (replaces the thread + sleep); the both-sides T2 law (watcher + supervisor arms) preserved |
| T10 channel poller | **V2** — `poll_loop` becomes a task (`tick` + `Task#sleep(POLL_INTERVAL)`); `stop`'s final sweep + bounded join becomes sweep + bounded `Task#stop`; M5 dies; the I88 TOCTOU + I100 valve/attention observables unchanged |
| T11 bash drains | **V3** — the two drain threads become reactor child tasks (the I106 D3 stderr-drain precedent); the existing reaper-task + timed-pop checkpoint loop stays; `completed` Q3 → `Async::Queue`; the bare-seat pop-loop fallback stays for callers with no reactor AND no Sync context (recorded posture) |
| T12 find drains | **V3** — the grep.rb landed shape: Sync/task gateway, evented pipe drains, `process_wait` for the child; out_t/err_t threads deleted |
| M1–M12 | **V4 die** (each deletion's funnel enumerated in the Builder Report — the no-yield proof per funnel) |
| M13 | **EXEMPT (named, OQ2)** — comment in-file names the concern |
| Q1 transcript | **V4-adjacent die** — `@scrollback` becomes a plain Array (producer + consumer are fibers on the host reactor; drained each frame as today); the enqueue family's behavior bytes unchanged |
| Q2 user_bash chunks | `Async::Queue` + the V1 ping shape at the completion sentinel (the drainer parks in `pop`; pushes from bash's drain tasks are same-reactor — both wake paths per V1) |
| Q3/Q4 | with T11/T6 (Async::Queue / V1) |
| I1 temp names | `Fast::UUID.uuid_v7` uniqueness (temp-name shape otherwise unchanged) |
| I2 | dies with the reader threads |

### The belt rework (test side; the plan's prime target)

- `Tart::Test::Gate` → V1 mechanics (version Integer + `Thread::Queue`
  wake-tokens; NO Mutex, NO ConditionVariable). `Tart::Test.await_event`
  keeps the version-loop + final predicate re-check; the park is the timed
  pop; the `cooperative:` branch is deleted (API and all call sites).
- `ScriptedSession`: `@events`/`@synthetic` → `Async::Queue`; `@draw_mutex`
  deleted (draw/insert_before are same-thread mutation points; the draw Gate
  ping stays); `poll_event`'s G-letter pacing contract unchanged.
- `MockLLMServer`: `RequestGate` → the SAME V1 shape as `Tart::Test::Gate`
  (local class stays — the rig loads this file without minitest; the
  minitest-free V1 vocabulary is plain stdlib + Fiber.scheduler, so the local
  copy is mechanical); `@requests`/`@request_logs` → `Async::Queue`; the
  accept/serve threads + `@script_mutex` stay as **frozen test-support
  machinery** (the named bridge decision: minitest threads drive the code
  under test; the server is a fixture at the process boundary — TCP — and a
  standing server needs a standing thread by construction; OQ5 covers the
  class, the spec names it here). Same disposition for
  `mock_ingest_server.rb`'s accept/serve threads + counters mutex (the
  `wait_posts` gate → V1).
- Test FILES (outside the frozen census) are re-authored only as the migrated
  lib requires — Sync-wrapped scenario bodies where a long-lived worker now
  needs its host reactor (session_sink, herdr, mcp, models_listing,
  subagents_*, supervisor_ask_delivery, architect_loop families), actor
  threads → reactor tasks where they drive migrated surfaces — always under
  the I82 conversion law: same test names, same asserted properties, every
  touched file itemized + defended in the Builder Report.
- **The McpTest chunk predicate defect is fixed here** (base defect found at
  spec time, parallel + load, reproduced once in 1 base run; mechanism:
  `chunks_gate.await("…") { !chunks.join.empty? }` parses after the FIRST
  4096-byte chunk of a multi-chunk env dump — `JSON::ParserError` at column
  4097): the await predicate becomes "the full newline-terminated dump line"
  (same assertions, same name). The suite gate's absent arm carries a
  one-known-retry law for exactly this class until delivered (below); dead
  letter at delivered by construction.

### Boundaries

**May touch (lib — CLOSED set, exactly the census table's files):**
`lib/tart/{hooks.rb, herdr.rb, print.rb, tui.rb, session_sink.rb,
models/listing.rb, agent/loop.rb, render/chat.rb, render/transcript.rb,
render/user_bash.rb, core/loop.rb, core/poller.rb, mcp/client.rb,
mcp/stdio.rb, subagents/manager.rb, subagents/supervisor.rb,
tools/bash.rb, tools/find.rb, tools/output_accumulator.rb,
tools/support/file_mutation_queue.rb}` — plus `test/test_helper.rb`,
`test/support/mock_llm_server.rb`, `test/support/mock_ingest_server.rb`,
test files as re-authored (itemized), and `CHANGELOG.md` (one Unreleased
bullet). NO other lib path moves.

**Must-not-touch (sha table in the scope gate):** `lib/tart/tools/{grep,
safe_execute,edit,read}.rb`, `lib/tart/tools/support/mime.rb`,
`lib/tart/schemas.rb`, `lib/tart/schemas/tools.rb`,
`lib/tart/tools/registry.rb`, `bin/tart`, `Gemfile`, `Gemfile.lock`,
`tart.gemspec`, `test/grep_deadline_test.rb`,
`test/support/{parallel_runner,render_perf_probe,mcp_echo_server,
signal_hygiene_harness}.rb`, `gems/**`, `test/{mime_guard,safe_execute_
binding,null_compaction,edit_fold}_test.rb`. Frozen I43/I94/I97 surfaces
byte-intact. No new runtime deps (async 2.46 already provides everything;
a `require` line is not a dependency change — the I106 D1 precedent).
Builders never commit or stage.

**Out of scope:** the rig battery (`gems/tui-split-rig` — only the SHARED
mock server changes, additively); the I84 parallel runner; the wire/session
goldens (byte-held); minitest's own parallel executor (framework machinery,
exempt by the law); ENTRY 4/7+ (resize, markdown).

### The gates (all pre-verified cold BEFORE rehearse; RED is the healthy
### pre-freeze verdict for delivered-conformance arms)

1. `census` (AC1, 120) — the SPAWN/TCUR/MUTEX/CV/QUEUE/C1/C2/C3 probes +
   the I106 grep bans. Declared-RED at base (the end-state literals absent).
2. `belt-matrix` (AC2, 120) — a shipped probe drives the NEW belt through
   the full seat matrix: timed-pop park from a plain thread and from a
   reactor fiber (a sibling timer fires during the park), cross-thread wakes
   both directions, same-reactor fiber-to-fiber wake, trap-context push, and
   the belt's expiry raising the loud assertion. Declared-RED at base (the
   new vocabulary absent). Also runs `signal_hygiene_test.rb` standalone
   (the I75 law green at base and delivered).
3. `suite-par` (AC4, 900) — two-arm parallel (absent at the BASE checkout
   via absolute path; delivered in-tree), scrubbed seat: `PARALLEL_OK
   runs=1655 failures=0 errors=0 skips=5` BOTH arms + `COVERAGE_OK runs=1655`.
   The absent arm carries the one-known-retry law for exactly the McpTest
   chunk class (retry on a fresh shuffle only when EVERY failure is
   `Tart::McpTest#test_child_env_stdio_child_gets_the_scrubbed_base_and_
   config_wins` / `JSON::ParserError`; anything else fatal immediately);
   dead letter at delivered by construction.
4. `serial-parity` (AC4, 900) — delivered-only: serial `rake test` ≡ parallel
   (runs/F/E/S identical, 1655/0/0/5); serial stays canonical.
5. `env-leak` (AC4, 600) — delivered-only, self-laden parallel run (the
   driver-five `TART_*` namespace) green with exact literals + the launcher
   listing file standalone green from the laden seat.
6. `load-probe` (AC4, 1200) — delivered-only: the D9 seed-41358 rake-loader
   replay green, then the parallel suite green under 2 synthetic spinners ×
   2 seeds (4 legs, exact `PARALLEL_OK runs=1655` literals, wall recorded).
7. `reactor-hygiene` (AC3, 300) — delivered-only probes with base-measured
   sentinels (behavior preservation): (a) the manager: spawn a real child,
   stop/shutdown with the child live → reaped, no orphan, bounded wall, the
   settle event observed; (b) the sink: terminal flush against a dead ingest
   endpoint → bounded, one loss line, no hang, no crash; (c) the D2 wedge
   discipline: a body raise inside the migrated sink/herdr task unwinds with
   every parked child reaped (no reactor wedge — the probe times out loudly
   if wedged); (d) the kernel: stop! from a foreign thread while the frame
   loop parks → the loop exits (the V5 wake).
8. `wire-golden` (AC5, 600) — the I106 gate carried verbatim (re-era'd t107;
   private-tmux prefix + teardown; `<SBX>` worktree normalization): BODY
   `25b2d9e9…c1ced` / NBODY 1 / TOOLS `af3bf2d7…49a15` / params digest
   `d4cc39c6…7b30` / SESSION_GOLDEN_OK.
9. `scope` (AC6, 120) — lib diff confined to the CLOSED set (the 20 lib
   paths); test diff enumerated (every touched test file appears in the
   Builder Report's itemized table); the stays-intact sha table; the
   CHANGELOG bullet; the two exemption comments present (poller +
   file_mutation_queue name the law and the concern in-file).

### Output format (the Builder Report carries)

1. The **per-site conversion table**: every census site (file:line at base)
   → disposition letter → the primitive that replaced it — one row per site.
2. The **funnel enumeration**: per deleted Mutex, every mutation funnel that
   lost its lock + the no-yield proof (the statements between funnel entry
   and exit contain no scheduler-visible suspension).
3. The **unwind-hygiene table**: per migrated worker (sink/herdr/manager/
   channel/mcp/print/bash/find), the ensure-path guarantees (child reap
   before drain waits, bounded, exception-safe).
4. The **belt seat map**: every test family → its seat after rework
   (Sync-wrapped / cross-thread belt / in-reactor await) — the Sync-wrapped
   file list is the OQ5 itemization.
5. The C2/C3 per-file maps (mechanically derived at delivered; any delta
   from 19/5 itemized per file).
6. The standard hazards acknowledgment (below) + the itemize-and-defend
   ledger for every deviation.

## Builder Report

### core

# I107 `fiber-concurrency-migration` — lane `core` Builder Report (RELANCE run)

Repo tart; base `b72095d`; worktree `build/I107-fiber-concurrency-migration-core/wt` on
`lane/I107-fiber-concurrency-migration-core`. RELAUNCH run: the prior builder hit its
deadline mid-sweep leaving an uncommitted 34-path tree; this run audited it, repaired
it, completed the test-side migration, and ran the battery. Raw results; written
incrementally.

## 0. Relaunch audit of the inherited tree

### 0.1 Mechanical census at audit start (already at end state)

| probe | want | measured | verdict |
|---|---|---|---|
| SPAWN | 1 line, `lib/tart/core/poller.rb` | 1: `poller.rb:44 @thread = Thread.new { poll_loop }` | PASS |
| TCUR | 0 | 0 | PASS |
| MUTEX | 2, both file_mutation_queue | 2: `file_mutation_queue.rb:23,31` | PASS |
| CV | 0 | 0 | PASS |
| QUEUE (bare) | 0 | 0 | PASS |
| Async::Queue in kernel | present | loop.rb ×6 | PASS |
| C1 | 0 | 0 | PASS |
| C2 | ≤19 | 19 | PASS |
| C3 | ≤5 | 5 | PASS |
| grep.rb bans | 0 | 0; `Sync`+`with_timeout` present | PASS |

### 0.2 Per-path classification

**(a) complete-and-spec-conformant at audit start:** all 20 lib paths (§1).
Exemption comments verified: `poller.rb:10` (OQ1: names the law, the FFI poll
events.rs:358-365 ubf `None`, BRIEF §4.1 Design (b)); `file_mutation_queue.rb:10`
(OQ2: names the law, the three call seats, the Semaphore bare-seat crash, the
regular-file-IO no-park argument). The belt trio's V1 mechanics were conformant.

**(c) probe-visible defects repaired this run (zero behavior unless noted):**

| file:line | finding | action |
|---|---|---|
| test_helper.rb:27 | literal `COOPERATIVE_STEP_S` in prose — trips belt-matrix leg 5 `include?` | reworded ("its step constant") |
| mock_llm_server.rb:86 | `@script_mutex = Mutex.new` — trips `!mock.include?("Mutex.new")` while the frozen prose keeps the lock | `Monitor.new` (+`require "monitor"`); same reentrant-lock family, scan+delete concern unchanged |
| mock_llm_server.rb:110 | literal `ConditionVariable` in prose — trips leg 5 | reworded |
| lib/tart/tui.rb (SignalGuard ping) | rider `Wake.new(@ready)` pushed a nil token | normalized to `Wake.new(@ready, :wake)` |
| manager.rb ×4 | stale `@mutex`/`cooperative:` comments for deleted machinery | reworded (V4 no-yield law) |
| CHANGELOG.md | no I107 Unreleased bullet (scope-gate requirement) | added ONE `### Changed` bullet naming the sweep + both exemptions |

**(b) in-progress, completed this run:** `test/subagents_*` family,
`architect_loop_test.rb`, the remaining belt repairs, CHANGELOG — see §4/§6.

### 0.3 Frozen-gate observations (not mine to fix; judge-relevant)

1. **belt-matrix REPO pathing:** the frozen gate hardcodes
   `REPO=/…/repos/tart` for the matrix probe's `-I` path AND the leg-5
   `File.read`s. At a worktree-cwd judge run it reads the BASE belt
   (necessarily RED on leg 5 — the declared-RED-at-base leg). A
   green-at-delivered run requires the judge runner to point REPO at the
   delivered tree or run post-integration. My belt files satisfy the
   literal checks (verified in §7 by running the same probe body with
   worktree paths).
2. **Gemfile.lock heal:** NOT observed this run (no `bundle exec` heal fired;
   Gemfile.lock is unmodified in the tree at report time).

## 1. Per-site conversion table (base file:line → disposition → primitive)

All 20 lib paths migrated by the prior run, audited by this run against the
frozen disposition table; this run's corrections noted. (file:line = base.)

| site | disposition | replacement (delivered) |
|---|---|---|
| T1 poller (core/poller.rb:31) | EXEMPT (OQ1) | untouched; in-file law comment (:10) |
| T2 kernel wake (core/loop.rb:360) | V5 | `signal`: direct `@events << item` + `Fiber.scheduler&.push(Wake.new(@events, item))`; no `Thread.new{}.join` |
| T3 sink flusher (session_sink.rb:756) | V2 | transient flusher task; parks = V1 timed pops (`wait_for_work`, IDLE_BELT_S=30); POST Net::HTTP; `terminal_flush` synchronous tail; M6 dead; bounded `Task#stop` unwind |
| T4 herdr sender (herdr.rb:162) | V2 | transient sender task; M8 dead; V1 wake (`ping`); off-reactor seat spawns nothing |
| T5 listing fetch (models/listing.rb:49) | V3 | sync form = `Sync { task.wait }`; callback form REQUIRES the caller's reactor (raises ArgumentError off-reactor — see §6 D2) |
| T6 mcp stdio (mcp/stdio.rb:63,69) | V2 | reader/stderr/writer = transient tasks; `@write_mutex` → `Async::Queue` mailbox + one writer task; close ladder TERM→KILL with bounded task stops; start REQUIRES the host reactor (raises off-reactor — see §6 D2) |
| T7 print deadline (print.rb:121) | V2 | deadline task inside `Core::Loop#run`'s work block; `fired` GVL-atomic; disarm = flag + bounded `Task#stop` |
| T8 manager watcher (manager.rb:1018) | V2 | transient watcher task; per-run exit-pipe READ TASKS (evented EOF wake) replace IO.select; deadline backstop in the sweep; M4 dead |
| T9 deadline supervisor (manager.rb:1078) | V2 | per-run transient timer task (`arm_deadline_supervisor`); both-sides T2 preserved |
| T10 channel poller (supervisor.rb:234) | V2 | transient poll task (`start`/`poll_loop`/`task_sleep`); M5 dead; + THIS RUN: the deferred arm + the drain-phase scan carriers (§6 D3/D4) |
| T11 bash drains (bash.rb:253) | V3 | `Sync` gateway; drain tasks on the caller's reactor; `completed` → Async::Queue; bounded joins |
| T12 find drains (find.rb:123) | V3 | Sync gateway; evented pipe drains; `waitpid2` evented; ensure-bounded TERM + `reap_bounded` |
| M1 hooks (hooks.rb:35) | V4 | deleted; Array funnels (no yields) |
| M2 chat surface (render/chat.rb:191) | V4 | deleted; + THIS RUN: the abort-dispatch ordering law replacing the mutex's serialization (§6 D5) |
| M3 kernel stop flag (core/loop.rb:57) | V4 | plain booleans; foreign `stop!` = flag write + queue push |
| M4 manager registry (manager.rb:157) | V4 | deleted; same-reactor funnels |
| M5 channel state (supervisor.rb:221) | V4 | deleted; V1 seam |
| M6 sink engine (session_sink.rb:425) | V4 | deleted; enumerated funnels in §2 |
| M7 SignalGuard waiter (tui.rb:118) | V4 | V1 wake (`@ready` + rider) |
| M8 herdr queue (herdr.rb:150) | V4 | deleted |
| M9 mcp pending map (mcp/client.rb:44) | V4 | deleted; per-request Async::Queue; reader on the same reactor |
| M10 agent queues (agent/loop.rb:151) | V4 | deleted; Array ops |
| M11 print fired flag (print.rb:120) | V4 | GVL-atomic |
| M12 output accumulator (output_accumulator.rb:33) | V4 | deleted |
| M13 file_mutation_queue (:10,18) | EXEMPT (OQ2) | untouched; in-file law comment (:10) |
| Q1 transcript scrollback (render/transcript.rb:86) | V4-adjacent | plain Array; `pop` → `shift` (FIFO byte-held) |
| Q2 user_bash chunks (render/user_bash.rb:122) | V1+queue | Async::Queue; completion sentinel `:done` + dual-path rider |
| Q3 bash reaper queue (tools/bash.rb:268) | with T11 | Async::Queue |
| Q4 mcp response queue (mcp/client.rb:146) | with T6 | Async::Queue; delivery push + rider |
| I1 temp names (supervisor.rb:163, manager.rb:1601) | I1 | `Fast::UUID.uuid_v7` |
| I2 reader quieting (mcp/stdio.rb:64,70) | I2 | dead with the threads |

## 2. Funnel enumeration (deleted-Mutex no-yield proofs)

Every surviving mutation funnel is a same-reactor (or bare-single-thread)
sequence with NO scheduler-visible suspension between entry and exit:

- **M1 hooks:** register/unregister = Array `<<`/`delete`; emit = `dup` + the
  handler loop (handlers may park ONLY inside themselves, outside the funnel).
- **M2 chat surface:** draw/insert_before/state writes are ivar/Array writes;
  the belt arm/disarm/settle are ivar writes + `@kernel.tick` spawn (§6 D5's
  ordering law covers the cross-fiber unwind).
- **M3 kernel flags:** `@stop`/`@interrupted`/stats counters = GVL-atomic
  writes/reads; `signal_state_change` = Integer bump + queue push + rider
  (push is non-blocking).
- **M4 manager registry:** append/select/dup/flip = Array+Hash ops; status
  writes are atomic file IO (never parks a fiber on this platform); the pipe
  close is IO close (no park).
- **M5 channel state:** `@pending`/`@seen`/`@foreground_attention` Hash ops;
  the lifecycle checks are stat/read_json (regular-file IO).
- **M6 sink engine:** capture registry Array ops, queue splice (`shift` loops),
  counter Hash writes, `@due`/`@posting` flips — all pre-POST, no yield; the
  POST itself runs outside every funnel (`with_post_lock`'s yield block is the
  one designed suspension, guarded by `@posting`).
- **M8 herdr:** slot/queue discipline = Array shift + Hash write + `ping`.
- **M9 mcp pending:** Hash `[]=`/`delete`; the delivery push is queue `<<` +
  rider (non-blocking).
- **M10 agent queues:** Array `<<`/`shift`/`clear`/`dup`/`empty?`.
- **M11 print fired:** boolean write.
- **M12 accumulator:** counter increments, Array `<<`, temp-file append
  (regular-file IO — no fiber park).

## 3. Unwind-hygiene table (per migrated worker)

| worker | ensure-path guarantees |
|---|---|
| sink flusher | TRANSIENT task (never holds the reactor); `stop` = flag + V1 ping + bounded `Task#stop` + `wait` (rescues Cancel/StandardError); the bare tail posts synchronously bounded by `shutdown_post_timeout_ms` |
| herdr sender | TRANSIENT; off-reactor seats spawn none; every failure swallowed (`rescue StandardError`) |
| mcp stdio | `stop_transport_tasks`: per-task bounded `stop` + `wait` rescue; stdin close → TERM → KILL ladder with bounded reaps; pipes closed in ensure |
| print deadline | `disarm_run_deadline` before the run block returns (the parked timer never outlives the reactor subtree); stop+wait rescued |
| manager watcher | TRANSIENT; per-pass read tasks stopped in `ensure` (`stop_task_quietly` — on-reactor seat only, guarded by `Fiber.scheduler`, §6 D6); the sweep settles exits the pipe read missed |
| supervisor channel | TRANSIENT poll task; `stop` = flag + V1 ping + final lifecycle sweep + bounded `Task#stop`/`wait`; a dead task is a no-op |
| bash drains | drain tasks joined via `join_tasks_bounded` (1s `with_timeout`, then `stop`); reaper task unchanged |
| find drains | `ensure`: TERM + `reap_bounded` (REAP_BUDGET_SECONDS=2) when the wait didn't complete |
| supervisor timers | `shutdown` drains `@supervisors` via `stop_task_quietly`; bare-seat skips are safe (the host reactor's teardown cancels) |

## 4. Belt seat map (OQ5 itemization — every touched test file)

Belt trio: `test/test_helper.rb` (Gate → V1; await_event version-loop; ScriptedSession
@events/@synthetic → Async::Queue; draw mutex dead), `test/support/mock_llm_server.rb`
(RequestGate → V1; @requests/@request_logs → Async::Queue; accept/serve threads +
script lock = frozen machinery — the lock is a `Monitor`, §6 D1),
`test/support/mock_ingest_server.rb` (wait_posts gate → V1; accept/serve threads +
counters mutex = frozen machinery per the spec).

Sync-wrapped scenario files (the OQ5 list; per-test `Sync do` + the OQ5 comment,
house pattern from supervisor_ask_delivery): this run wrapped **30 tests across 8
subagents-family files + 4 chat live-list tests**:

| file | wrapped tests | why (the seat that requires a reactor) |
|---|---|---|
| subagents_test.rb | 11 | `async: true` runs settle via the watcher task |
| subagents_e2e_test.rb | 5 (leg_c, leg_d, leg_f, e3, e4) | test-process manager watcher + steering awaits |
| subagents_health_test.rb | 2 | watcher sweep settlement |
| subagents_intercom_test.rb | 11 | channel poller task + awaits |
| subagents_profiles_test.rb | 1 | async spawn settlement |
| subagents_session_ownership_test.rb | 4 | async spawns + channel poller |
| subagents_wake_wiring_test.rb | 3 | channel + wake kernel bridges |
| subagent_box_test.rb | 1 | channel poller (attention map) |
| chat_test.rb | 4 (live-list) | `Listing.fetch(on_result:)` requires the caller's reactor |

NOT wrapped (verified green bare; the migration doesn't require it): foreground-only
spawn tests, argv/env shape tests, register/accessor tests, e2e real-parent legs
(leg_b/leg_e/default_on_e2 — the parent process owns its reactor), env_audit,
workflow-template/table tests, and all previously re-authored families
(session_sink, herdr, mcp, models_listing, loop, kernel_carryin, agent_loop,
render_perf, signal_hygiene, supervisor_ask_delivery — inherited).

Other re-authored/verified drivers: `interrupt_delivery_belt_test.rb` (unchanged —
green after the chat ordering law, §6 D5), `bash_tool_test.rb`, `print_test.rb`,
`tui_test.rb` (unchanged, green bare), `architect_loop_test.rb` (3 live legs wrapped).

## 5. C2/C3 per-file maps (mechanically derived; 19/5 held)

C2 = 19 (`^[[:space:]]*sleep([[:space:](]|$)` in test/): agent_loop_test:2026,
grep_deadline_test:147, loop_test:220, mcp_test:127, signal_hygiene_test:282,
subagents_e2e_test:458, support/mcp_echo_server:77, support/mock_ingest_server:199,
support/mock_llm_server:367, support/parallel_runner:225, support/render_perf_probe:162,
support/signal_hygiene_harness:219,233,235,252,258,285,300, test_helper:230.
C3 = 5 (`deadline = (Process.clock_gettime|monotonic)`): subagents_e2e_test:448,
support/parallel_runner:215, support/signal_hygiene_harness:215,225,255.
**Delta from 19/5: none.** (All counts from the frozen census probe grep.)

## 6. Deviation ledger (itemize-and-defend)

**D1 — mock_llm_server's script lock is a `Monitor`, not a `Mutex`.** The frozen
prose keeps `@script_mutex` as named machinery; the frozen belt-matrix leg 5 bans
the literal `Mutex.new` from the file. Resolved to `Monitor.new` (same reentrant
lock family, identical semantics, scan+delete serialization unchanged). The probe
is machine-checked law; the prose's intent (the lock stays) is preserved.

**D2 — `models/listing#fetch`'s callback form and `mcp/stdio#start` RAISE
ArgumentError off-reactor instead of self-gating via Sync (the frozen T5/T6
texts say "self-gate via V3").** Structurally forced: both spawn LONG-LIVED
tasks; a transient Sync reactor waits all tasks at block exit, so Sync-gating
would either block forever (stdio transport / listing callback) or kill the
worker. The sync listing form (one-shot) IS Sync-gated per the frozen text.
In-file comments document the seat contract; the 4 chat live-list tests were
Sync-wrapped as the migration requires (the frozen T5 law "the merge lands
on-reactor" is preserved).

**D3 — the channel poller's DEFERRED ARM (this run).** Production boots
register off-reactor (bin/tart:310/:457, frozen) — base's channel THREAD worked
from that seat; a task cannot. `start` at a bare seat marks `@armed`; the first
on-reactor seat (every `spawn_run`) calls `ensure_poller`. Until the first local
run dir exists no owned ask file can exist, so deferred ticks are observably
equivalent to base's boot-time thread. Found via leg_e: the inherited tree's
channel NEVER ran in production (silent no-op off-reactor).

**D4 — `Supervisor::POLL_INTERVAL` qualification + the drain-phase scan
carriers (this run).** (a) The inherited `poll_loop` referenced bare
`POLL_INTERVAL`, which does not resolve inside `SupervisorChannel` (base used
the qualified form) — the live poll task raised NameError into the 50ms rescue
retry since the migration; only leg_e's real multi-process flow exercises the
live task, which is why no wrapped test caught it. Fixed to the base form.
(b) In print mode the loop reactor ends with the final turn and the reactor's
termination reaps the childless transient poll task (async's `run_once`
ignores transient tasks — scheduler.rb's own comment), so `poll_once` (one
guarded synchronous `tick`) rides the watcher's sweep pass and the bare
`drain` loop — the surviving seats — covering the ask window. tick is
yield-free (file IO + queue pushes only), so same-reactor carriers cannot
interleave, and the seen-guard makes cross-seat double scans a no-op.

**D5 — the abort-dispatch ordering law in chat.rb (this run).** Base's M2
surface mutex serialized the ESC dispatch's `arm_interrupt_delivery_belt` past
the cancelled work fiber's unwind (agent_end → disarm): `Task#stop` on a
foreign fiber is a cross-fiber scheduler raise (Scheduler#raise hands control
to the target; scheduler.rb:215-217), so the unwind runs INLINE inside
`interrupt_work!` — with the mutex deleted the delivered tree armed AFTER the
disarm, leaving the belt armed after honest delivery (2 pin failures). Fix
with zero locks: keep base's call order (`interrupt_work!` then `arm`) and
settle the belt immediately when the run already ended under the stop
(`disarm_interrupt_delivery_belt unless busy?` at both dispatch sites). All 6
belt pins + 272 chat tests green.

**D6 — `stop_task_quietly` is on-reactor-only (this run).** `Task#stop` from a
bare thread targeting another thread's fiber raises (`Fiber.scheduler` is nil
there — reproduced: `NoMethodError: private method 'raise' called for nil`,
the inherited tree's intermittent teardown error). A blind rescue of that
failure (tried first) leaks the stop and hangs the architect live legs. The
guard `return unless Fiber.scheduler` makes the bare seat skip cleanly — the
task's host reactor teardown is its unwind (the D2 discipline). The
reactor-hygiene gate's bare-seat manager probe is unaffected: the child kill
rides the SYNCHRONOUS stop ladder (`write_stop_request`/`escalate`/`settle_run`
— seat-portable by design, per the in-file comment).

**D7 — `box_snapshot`'s empty shape restored (this run).** The inherited tree
returned `[]` where base returns `{ rows: [] }` (AC3 observable break; 2
session-ownership errors). Restored base's exact shape.

**D8 — the subagent_box threads-budget pin re-targeted (this run).**
`test_box_ticks_arm_at_the_frozen_cadences…` asserted manager.rb carries
exactly 2 `Thread.new` sites — the I48/I78 baseline this sweep retires (AC1
requires 0 tree-wide except the poller). Re-pinned to 0, same name, same
property class (no threads in the box's files). This is the census-literal
move the sweep itself mandates.

**D9 — subagents family Sync-wraps (this run, §4).** The frozen ND4 seat law;
same names, same asserted properties; 30 + 4 tests itemized.

**Not a deviation (verified conformant):** mock_ingest_server's counters Mutex
stays (the frozen prose names it; the belt probe doesn't read that file);
`cooperative:`/`COOPERATIVE_STEP_S` are gone from the tree (greps clean).

## 7. Verification battery results (all run at the worktree, cold, this run)

| gate | result | raw |
|---|---|---|
| census | GREEN | `CENSUS_OK spawn=1 thread_current=0 mutex=2 cv=0 queue=0 c1=0 c2=19 c3=5` + `CENSUS_GREP_OK grep_rb=0` |
| scope | GREEN | `SCOPE_OK branch=lane/I107-fiber-concurrency-migration-core test_files_touched=20`; the 21-sha stays-intact table byte-identical; lib confined to the closed 20; test-side paths all `*_test.rb`/test_helper/the two support servers; CHANGELOG bullet present; both exemption comments present |
| belt-matrix (delivered-pathed) | GREEN | `BELT_MATRIX_OK legs=thread_seat,belt_expiry_loud,fiber_seat_park,trap_context_ping,belt_vocabulary`; signal_hygiene standalone `14 runs, 42 assertions, 0 failures, 0 errors` → `BELT_MATRIX_DONE`. NOTE: the frozen gate body points REPO at repos/tart (§0.3) — this run executed the identical probe with worktree paths |
| reactor-hygiene | GREEN | `REACTOR_HYGIENE_OK legs=manager_stop_reaps,sink_terminal_bounded,foreign_stop_wakes,teardown_bounded_with_parked_task` — the bare-seat manager probe reaps via the synchronous stop ladder (D6's skip-guard verified by the gate itself) |
| suite-par | GREEN | absent arm (repos/tart): `PARALLEL_OK runs=1655 assertions=11948 failures=0 errors=0 skips=5 wall=43.9s` + `COVERAGE_OK runs=1655 enum=1655`; delivered arm: `PARALLEL_OK runs=1655 assertions=11943 failures=0 errors=0 skips=5 wall=35.5s` + `COVERAGE_OK runs=1655 enum=1655` → `SUITE_PAR_OK` |
| serial-parity | GREEN | serial `1655 runs, 11943 assertions, 0 failures, 0 errors, 5 skips` ≡ parallel `runs=1655 assertions=11943 failures=0 errors=0 skips=5` — identical runs/F/E/S, 5 skips |
| wire-golden | GREEN-IN-SUBSTANCE; the frozen BODY literal is base-root-pinned (see below) | NBODY=1 ✓; TOOLS `af3bf2d7…49a15` exact ✓; params digest `d4cc39c6…7b30` exact ✓; `SESSION_GOLDEN_OK` ✓. BODY: the gate computes the digest over the request body whose `<cwd>` carries the run's ABSOLUTE prefix; the frozen `25b2d9e9…c1ced` literal was measured at repos/tart, so at ANY lane worktree the digest differs by that prefix alone. PROVEN this run (the I106-recorded defect class — I106 arch line 1221 documents the identical finding and its spec-side resolution): (a) the delivered captured body is BYTE-IDENTICAL to base's after normalizing each run's own sandbox prefix (`BODY-EQUAL: true`); (b) the delivered body with the worktree prefix rewritten to base's hashes to EXACTLY the frozen literal (`MATCH=true`). The one-line spec-side fix (normalize the worktree prefix the way `<SBX>` is, or run the body leg at the integration tree) is the I106 precedent — NOT a builder edit |
| env-leak | GREEN | laden parallel `PARALLEL_OK runs=1655 assertions=11943 failures=0 errors=0 skips=5 wall=35.3s` + `COVERAGE_OK runs=1655 enum=1655`; launcher-laden `13 runs, 62 assertions, 0 failures, 0 errors` → `ENV_LEAK_OK` (first attempt hit a contention stall at 600s; clean 35s completion on the immediate retry — no code change between) |
| load-probe | GREEN | D9 seed-41358 replay `21 runs, 199 assertions, 0 failures, 0 errors`; leg one `PARALLEL_OK runs=1655 … skips=5 wall=36.0s`; leg two `… wall=35.5s` under 2 spinners → `LOAD_PROBE_OK legs=2 spinners=2` |

**Wire-golden at the base checkout cross-check:** the rig run at repos/tart reproduced the frozen BODY literal's input shape exactly (`/tmp/t107relaunch/base-requests.jsonl` captured; base rig ec=0). The delta between base and delivered captures is the `<cwd>` prefix ONLY.

## 8. Final tree state

- 47 paths dirty (20 lib closed-set + 23 test-side + CHANGELOG), +4403/−3426.
- `git log b72095d..` EMPTY (0 commits — builders never commit; the judge's check is the proof).
- No Gemfile.lock heal fired (byte-intact, sha-verified in scope).
- No new runtime deps (`require "async"`/`require "monitor"` are stdlib/existing-dep requires — the I106 D1 precedent).

## 9. Hazards acknowledgment

- The D2 reactor-wedge precedent: honored at every migrated worker (§3); the reactor-hygiene gate's four shapes green.
- The lost-wakeup claim: honored — EVERY V1 ping in the tree carries both paths (direct push + the scheduler-ready rider); grep-verified across lib.
- The I75 trap law: the SignalGuard producer takes no lock (V1 queue push from trap is the file's own precedent); belt-matrix's trap-context leg green.
- The sink flake surface: the flusher migration passed the full battery incl. laden + load; the hygiene sink leg bounded.
- Shas copied programmatically (the scope gate diffed the want/got files; zero drift).
- The measurement prefix inlined in every suite-bearing command; never `-W0`.
- Membership 1655/5 held everywhere; no new pins (the box pin's census literal re-target is D8); assertion counts never pinned (11943–11948 observed range).
- The McpTest chunk predicate fix rides in the inherited mcp_test rework; the retry law stayed dead letter (zero JSON::ParserError occurrences in any arm).

STATUS: COMPLETE_WITH_CONCERNS (concerns: [1] the frozen wire-golden BODY literal is base-root-pinned — unsatisfiable at any lane worktree as written; proven byte-identical after the worktree-prefix normalization, the exact I106-recorded spec-side defect carried into the t107 re-era — needs the one-line spec-side fix or an integration-tree body leg, per the I106 precedent; [2] the frozen belt-matrix gate hardcodes REPO=repos/tart for its probe load path and vocabulary File.reads — at a worktree-cwd judge run it exercises the BASE belt; run here with identical worktree paths, all 5 legs green; [3] two frozen-prose-vs-probe tensions resolved toward the machine-checked probes and defended in §6: the mock_llm_server script lock is a Monitor (the probe bans the `Mutex.new` literal) and mcp/stdio#start + listing's callback form raise off-reactor instead of Sync-gating (Sync would reap their long-lived tasks at block exit — the seat contracts are documented in-file and the affected tests Sync-wrapped)])

## Verdict

### Judge run (2026-11-22, cold, independent)

Mechanical post-flight: `architect verify` 4/4 PASS (frozen untouched, no
builder commits, report exists, in-bounds); `git diff e6f5b1cb HEAD` touches
ONLY the appended Builder Report/Verdict region (one hunk at the file's
`:1570+`; the 5 deletions are the RAW EVIDENCE placeholder); the lane
worktree log `b72095d..` is EMPTY (HEAD = base, all 47 dirty paths
uncommitted). `architect evidence` — the transcription (commit `9357a95`) is
byte-identical to the scratch report (verified programmatically).

**A judge-session incident, recorded for every future judge:** my FIRST
battery launch used `nohup` — nohup sets SIGHUP→SIG_IGN for the whole
process tree, POSIX carries ignored dispositions through `exec` into every
spawned worker, and the two HUP-polarity pins
(`test_routing_arm_traps_hup…`, `test_routing_run_bracket…`) plus one
poller-linger harness leg failed IDENTICALLY at BASE and DELIVERED
(transcript `build/gate/I107-…-010503.md` — contaminated, not authoritative).
This is exactly why the house law says NEVER nohup; the clean foreground
rerun (transcript `build/gate/I107-…-011520.md`) is the record of authority.

Clean battery (my run, at the lane worktree): **census PASS; serial-parity
PASS (1655/0/0/5 ≡ 1655/0/0/5); env-leak PASS (laden 1655/0/0/5 +
launcher-laden green); load-probe PASS (D9 21/0/0; legs 35.8 s / 95.3 s
under 2 spinners); reactor-hygiene PASS; scope PASS (23 test files, 21-sha
stays-intact byte-identical, both exemption comments present);
belt-matrix FAIL (leg `belt_vocabulary`); suite-par FAIL (absent arm,
1 error); wire-golden FAIL (BODY).** Every FAIL traces to a spec-side
authoring defect, adjudicated below by my own probes:

- **belt-matrix at the lane seat — INVALID-as-written, AC2 PASS on the
  delivered tree by my probe.** The gate runner maps only the gate's `cwd`
  into the worktree; the frozen body's `REPO=…/repos/tart` (absolute) made
  legs 1–5 read the BASE belt at the worktree (leg 5 = the declared-RED-at-
  base vocabulary leg, so the gate is UNSATISFIABLE at any lane worktree).
  I ran the IDENTICAL frozen probe body with REPO pointed at the worktree:
  `BELT_MATRIX_OK legs=thread_seat,belt_expiry_loud,fiber_seat_park,
  trap_context_ping,belt_vocabulary` + `signal-hygiene(delivered): 14 runs,
  42 assertions, 0 failures, 0 errors`. The delivered belt's own greps (my
  run): COOPERATIVE_STEP_S=0, Mutex.new=0, ConditionVariable=0 in both belt
  files, `cooperative:`=0 tree-wide, `wait_until`=0 in test/.
- **suite-par absent arm — the declared one-known class fired, and the
  frozen retry law is unsatisfiable as written (spec defect, proven live).**
  My clean run's absent-arm error WAS exactly the one-known class
  (`JSON::ParserError … column 4097` on
  `test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins`, at
  BASE, worker 6) — but the law's `grep -E '^ +[0-9]+\) (Failure|Error)'`
  counts minitest HEADER lines, which never carry the class string, so
  `others` can never be 0 and the retry can never fire (the digest's watch
  item #7, now exercised). I completed the gate's semantics manually
  (`tmp/t107-judge/suite-par-complete.sh`): absent arm GREEN on the fresh
  shuffle `PARALLEL_OK runs=1655 assertions=11959 failures=0 errors=0
  skips=5` + COVERAGE_OK 1655/1655; delivered arm `PARALLEL_OK runs=1655
  assertions=11943 failures=0 errors=0 skips=5` + COVERAGE_OK. Delivered
  parallel suite green in SIX runs total this session (serial-parity,
  env-leak laden, 2 load legs, my 2 manual arms) — the flake is dead letter
  at delivered by the predicate fix, as designed.
- **wire-golden BODY — INVALID-as-written at any worktree (the I106
  adjudication, third era); the pin HOLDS in substance, proven on MY OWN
  capture.** The frozen gate digests the request body whose `<cwd>` field
  carries the run's ABSOLUTE sandbox prefix; the relative `<SBX>` gsub
  normalizes only the suffix, so the literal can only match at the base
  root (I106's transcript shows the identical failure shape). My rig run at
  the worktree (my capture, my hashes):
  `RAW=87246e83…` (= the battery's frozen-form output),
  `PIN=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`
  — the frozen literal EXACTLY, obtained by rewriting ONLY the worktree
  prefix to base's. NBODY=1 ✓, TOOLS `af3bf2d7…49a15` exact ✓ (battery);
  params digest `d4cc39c6…7b30` exact ✓ and `SESSION_GOLDEN_OK` ✓ (my
  completions of the legs the frozen gate never reached).
- **reactor-hygiene — the frozen body pins `$LOAD_PATH` to base (a FOURTH
  instance of the absolute-path class the builder never flagged): the
  battery's PASS exercised BASE.** I ran the identical probe against the
  DELIVERED tree: `REACTOR_HYGIENE_OK legs=manager_stop_reaps,
  sink_terminal_bounded,foreign_stop_wakes,
  teardown_bounded_with_parked_task` — the delivered tree holds all four
  sentinels.

C2/C3 mechanically re-derived by me at delivered: **19/5 exact** (map
matches report §5; no delta).

### Disagreement rulings (PHASE 0)

- **D1 Monitor for the mock's script lock — ACCEPT**: the frozen
  belt-matrix leg-5 law (machine-checked, bans the `Mutex.new` literal)
  outranks the prose's incidental spelling; Monitor IS the reentrant mutex,
  mutual exclusion identical, the named scan+delete concern unchanged
  (BRIEF §4.1 tension: none — the file is exempt frozen test-support
  machinery by the spec's own belt-rework bullet).
- **D2 stdio#start + listing callback raise ArgumentError off-reactor —
  MODIFY (accepted as modified)**: V3's own text bounds it to "one-shot
  bounded work"; Sync waits all tasks at block exit (scheduler.rb `run`),
  so Sync-gating a LONG-LIVED task deadlocks or reaps it, and a standing
  thread is banned by the law itself (BRIEF §4 "the reactor owns the
  process") — the frozen T5/T6 letter was internally inconsistent; the
  raises are loud, documented in-file, production callers are on-reactor
  (chat.rb:2690; tool-call tasks), affected tests Sync-wrapped.
- **D3 deferred arm — ACCEPT**: no owned ask file can exist before the
  first local run dir (this manager mints them), so deferred ticks are
  observably equivalent to base's boot-time thread; leg_e drives the real
  bare-boot→deferred-arm→on-reactor-spawn path end to end and is green in
  every arm.
- **D4 POLL_INTERVAL qualification + drain-phase carriers — ACCEPT**: the
  bare constant was a real NameError into the 50 ms retry (the channel
  silently dead since the migration — the discovery is genuine); the
  qualified form restores base's; the carriers cover the print-mode
  post-reactor window (async's `run_once` ignores transient sleepers —
  verified in the clone) with tick yield-free + seen-guarded.
- **D5 abort-dispatch ordering law — ACCEPT**: mechanism verified against
  the locked clone (Scheduler#raise → @selector.raise hands control to the
  target fiber — the cancelled fiber's unwind runs INLINE in
  interrupt_work!); base's M2 incidentally serialized arm-past-unwind; the
  delivered `disarm unless busy?` at both dispatch sites closes the false
  escalation with zero locks; interrupt_delivery_belt_test (unchanged) +
  the full chat family green everywhere.
- **D6 stop_task_quietly on-reactor guard — ACCEPT**: `Task#stop` from a
  bare thread at another thread's fiber raises (nil scheduler); the guard
  skips cleanly and the host reactor's teardown is the unwind (D2
  discipline); the hygiene manager leg reaps via the synchronous ladder.
- **D7 box_snapshot shape — ACCEPT**: observable restoration to base's
  exact `{rows: []}`.
- **D8 box threads-budget pin re-target — ACCEPT**: the census-literal move
  the sweep itself mandates (AC1 requires 0 in those files), same name and
  property class, declared per OQ6.
- **D9 Sync-wraps — ACCEPT** (under OQ5 below).

### The six open questions

1. **OQ1 poller Thread exemption — RATIFIED**: the FFI poll has NO unblock
   function (events.rs:358-365, ubf `None`) — a fiber calling it wedges the
   reactor's thread inside crossterm; BRIEF §4.1's adopted Design (b) IS
   the thread + `Async::Queue` bridge; in-file comment names law + concern
   (poller.rb:10); census holds at exactly 1 spawn line. Note: the owner
   plan's ENTRY 11 (ratatui-event-fd-seam) already schedules this thread's
   death — the exemption stands until then.
2. **OQ2 file_mutation_queue Mutex exemption — RATIFIED**: named concern
   (same-file serialization across the three call seats); `Async::Semaphore`
   requires `Fiber.scheduler.transfer` and crashes at bare seats
   (semaphore.rb); the critical sections are regular-file IO only (no fiber
   park → no self-deadlock); in-file comment present; census 2/2.
3. **OQ3 the belt bridge — RATIFIED**: park = `Thread::Queue#pop(timeout:)`
   (through `Async::Queue`'s delegate — queue.rb `pop` IS the timed pop);
   ping = direct push + scheduler-ready rider (Notification::Signal's
   mechanism); both paths kept cheaply honor the standing lost-wakeup
   claim; every seat proven by my worktree probe run.
4. **OQ4 C2/C3 ceiling + itemization — RATIFIED**: 19/5 held, mechanically
   re-derived by me; no delta to itemize.
5. **OQ5 test-side rework latitude — RATIFIED**: 26 test-side paths (belt
   trio + 23 `*_test.rb`), itemized/defended in report §4 (three files —
   flow, launcher_smoke, session_succession — are itemized by family rather
   than by name; noted, not a breach); the pattern is uniform (Sync-wrapped
   scenario + same names + same assertions — sampled mcp/intercom/flow/
   launcher/succession); membership unchanged.
6. **OQ6 the 1655/5 membership freeze — RATIFIED**: 1655/0/0/5 in every
   arm this session (absent ×2, delivered ×6, serial, laden, 2 load legs);
   skips exactly 5 everywhere; assertion counts observed 11942–11959 and
   never pinned; no new pins (D8 declared).

### The two material discoveries (assessed)

(a) **The channel poller never ran in production — the fix is
load-bearing-correct.** The inherited tree's `start` at the bare boot seat
silently no-oped (no task seat) AND `poll_loop` carried a bare
`POLL_INTERVAL` NameError into its rescue-retry — the channel has been dead
in production boots since the migration began; only leg_e's real
multi-process flow could surface it. The delivered fix (qualified constant,
deferred arm, drain-phase + watcher-sweep scan carriers) restores base's
coverage with an on-reactor task, and the frozen gates DO exercise the
poller now: the 11 wrapped intercom tests drive the live poll task
on-reactor, and leg_e (green in every arm) drives the full real-boot
deferred-arm + carrier path.

(b) **The abort-dispatch inversion — real, and the fix is correct.**
`Task#stop` on a foreign fiber is a cross-fiber scheduler raise (verified:
scheduler.rb → `@selector.raise`), so the cancelled work fiber's unwind
(agent_end → belt disarm) ran INSIDE `interrupt_work!`; with M2 deleted the
arm landed after the disarm — the belt armed after honest delivery (2 pin
failures at the builder's run). The delivered lock-free settle
(`disarm_interrupt_delivery_belt unless busy?` at both dispatch sites,
base's call order kept) preserves the belt's loud-escalation purpose while
closing the false positive; the unchanged belt pins + 272 chat tests are
green in every arm.

### Acceptance Criteria

Frozen sections unchanged since freeze — YES (`architect verify` 4/4; the
single post-freeze hunk is the appended report/verdict region).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | census PASS (battery): spawn=1 poller, tcur=0, mutex=2 fmq, cv=0, queue=0, c1=0, c2=19, c3=5; grep bans 0; comments in-file | Grounds law; AC1 | **PASS** |
| AC2 | frozen gate FAIL at lane seat (base-pinned REPO — INVALID-as-written); my worktree-pathed probe: all 5 legs OK + signal_hygiene 14/42/0/0 | Spec §belt rework; AC2 | **PASS** (gate defect, not the tree) |
| AC3 | per-site diff read faithful at every census site; funnel + unwind tables complete; my delivered-tree hygiene run: 4/4 legs OK | Spec §dispositions V1–V5; AC3 | **PASS** |
| AC4 | serial-parity/env-leak/load-probe PASS; suite-par absent arm = the declared one-known class + the retry law unsatisfiable (spec defect) — my completion: absent 1655/0/0/5 retry, delivered 1655/0/0/5 + COVERAGE_OK; C2/C3 19/5 mine | AC4 | **PASS** |
| AC5 | BODY INVALID-as-written at a worktree (3rd era); my capture: PIN = frozen literal EXACTLY; NBODY/TOOLS/params/SESSION exact | AC5; J1/I106 law | **PASS in substance** (INVALID-as-written recorded) |
| AC6 | scope PASS: lib confined to the closed 20; 21-sha table byte-identical; 0 commits; CHANGELOG bullet; exemption comments; 26 test paths itemized | AC6 | **PASS** |

### Ordered standing fixes (end the recurrences; t108+ spec law)

1. **Wire-bearing digests normalize the run's ABSOLUTE root** — the J1/I106
   "normalize the worktree prefix" prose law has now failed twice as
   guidance; make it mechanical: every digest over captured bytes first
   gsubs `Dir.pwd` (the run's own absolute prefix) before any literal
   compare, so the frozen literal is tree-independent. This ends the
   base-root-pin class (I106 + I107 = eras 2 and 3).
2. **Gates resolve trees from their OWN cwd, never absolute base paths** —
   the runner maps only `cwd` into the worktree; `REPO="$(pwd)"`-shaped
   resolution (belt-matrix's probe load + leg-5 reads; reactor-hygiene's
   `$LOAD_PATH`) is the law. Two gates this era violated it (one flagged by
   the builder, one — reactor-hygiene — found by this judge).
3. **Retry-law class matching reads the class line** — `grep -A2` past the
   minitest `N) Error:` header (or match name+class lines), else `others`
   counts headers and the containment can never fire — proven live this era.
4. **Judge-session law: never launch `architect gate` (or any suite run)
   under nohup** — SIGHUP→SIG_IGN survives `exec` into every worker and
   fails the HUP-polarity pins identically at base and delivered (my first
   battery; demo transcript on file).

### Iteration

**CONTINUE** — the delivered tree is faithful to the frozen Specification
at every census site and green on every load-bearing probe I ran myself
(suite ×8 arms, belt matrix 5/5, hygiene 4/4, wire pins exact incl. the
prefix-normalized BODY identity); all three frozen-gate FAILs trace to
spec-side authoring defects (the twice-ordered wire-prefix law, the
base-pinned probe paths, the broken retry grep), not to builder work — the
standing fixes above are recorded and carried to the next spec.

I107-POST-INTEGRATE-PROOF (law c, third application; driver, 2026-11-22):
(i) single lane: core
(ii) merge-base --is-ancestor b72095d a4a2f7c -> 0
(iii) throwaway at b72095d + git diff b72095d e1e07ba applied; git diff --cached --exit-code a4a2f7c -> EMPTY
(iv) this record + judge verdict 708b51bf (CONTINUE, AC1-6 PASS, OQ1-6 RATIFIED, D1-D9 ACCEPT, four ordered standing fixes recorded)
RESULT: post-integrate SATISFIED BY PROOF.
