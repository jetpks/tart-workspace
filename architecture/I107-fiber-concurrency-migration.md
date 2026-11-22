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
