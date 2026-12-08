# Plan — subagent-notify-delivery (subagent completion notifications must land without a human message)

Operator plan 2026-12-08 (UTC). Repo **tart** (`repos/tart`), ONE iteration,
TWO lanes with disjoint touch sets: `loop` and `manager`. Base **`main` @
`ba6db1f`** (= origin/main, PR #44 merged); integrate `--into
project/subagent-notify-delivery`, NO PUSH (the owner lands).

## Standing context the spec needs

**The defect, root-caused and measured.** Read
`notes/finding-20261208T0540Z-subagent-notify-lost.md` IN FULL (including
the same-day addendum) before writing a word. It carries the two
independent root causes with source-line citations, the per-spawn
classification of 252 async spawns in the `20261127-pretty-website` space
(44 did not land cleanly: 32 wake-dropped mid-run, 12 reaped-as-failed by
the box sweep), the perfectly separated exposure for defect B (12/64
completions WITH a sibling in flight reaped, 0/206 without), the async
primitive research (an event queue, not a Barrier — Barrier is all-of),
the sequential-wait scan (exactly one instance: `manager.rb:1117`), and
the refined three-change fix shape. The classifier is at
`notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py`
(rewrites `SESS_DIR` to audit another space; it is the post-landing oracle,
not a lane gate).

**Why this is in-scope under the BRIEF.** BRIEF §5.1 (foundation-mechanics
carve-out): signal delivery and process spawn/reap are the sanctioned
deviation category — the wait primitive and the run-end drain are
Ruby-idiomatic *mechanism* changes. BRIEF §8 binds the *observable*: the
notification's wire/session shape (`custom_message` entry, `customType
"subagent-notify"`, body lines, `display: state != "completed"`) is pi
parity and must not change by a byte. The existing tests that pin the
notify body are the contract — they stay green untouched.

**Source loci (all line numbers at `main` @ `ba6db1f`; identical on the
un-landed `project/pi-1.6-merge` lineage — verified, so no landing
conflict is expected in these files).**
- Defect A: `lib/tart/agent/loop.rb` — `Loop#wake` :253-272 (`return false
  if @in_run` at :254 — the guard STAYS); `run_loop` :472-513 (the
  `@wake_opening` drain arm at :500 is the shape to reuse; the exit check
  `held = steering_messages + follow_up_messages; break if held.empty?`
  at :511-512 never consults the pending next-turn queue);
  `add_user_message` :939-948 (the only drain caller today) and
  `drain_next_turn_messages` :950-976 (the §I47 drain path — reuse
  verbatim); `request_manual_compaction` :440-449 and the
  `run_pending_manual_compaction` call inside `inner_loop` (compaction
  runs INSIDE `@in_run` — the 28-minute stranded case). `lib/tart/hooks.rb`
  :114-125 — `send_next_turn` (queue append) and `pending_next_turn`
  (a DRAIN — there is no non-draining peek today). The one-shot kick:
  `lib/tart/subagents/manager.rb` :1475-1486 `notify_completion` →
  `kick_wake` :1492-1498 (exactly one caller; no `agent_end` re-kick
  anywhere — the three `agent_end` hooks in `herdr.rb`,
  `agent/status.rb`, `render/chat.rb` are unrelated).
- Defect B: `lib/tart/subagents/manager.rb` — `sweep_home` :1236-1256
  (the I78 fleet sweep; :1252-1254 `record = disk_find(child); reap_run(record)
  if record` — unconditional); `disk_find` :1441-1466 (returns the EXISTING
  owned record from `@runs` at :1463-1464 when present — so the sweep hands
  the reaper a live owned record); `reap_run` :1271-1290 (the NON-OWNED
  convergence seam by contract: "Never settle_run — no notification");
  `reap_dead_repair` :1354-1378 (fabricates the "Async runner process N
  exited or disappeared before writing a result. Marked run failed by
  stale-run reconciliation." failure); `reconcile_run` :1047-1063 (the
  owned path: `exited?` → `settle_run` → `notify_completion` at :1032);
  `watch_loop` :1088-1150 (the sequential sibling wait at :1117
  `read_tasks.each { |_record, task| wait_task_quietly(task) }` under the
  shared `with_timeout(POLL_INTERVAL)`; the re-scan at :1137-1145);
  `POLL_INTERVAL = 0.25` :71; `exited?` :960-971; `box_sweep` :1546-1554
  (the TUI's ≤5s sweep: `render/chat.rb:2105-2113`,
  `BOX_SWEEP_INTERVAL_SECONDS`); `ensure_watcher` :1080-1086 (parented to
  `Async::Task.current`; `transient: true`); `settle_run` :978-1040 (the
  JUDGE FIX: the notify queues INSIDE the settle mutex).
- The house idiom to reuse (no new pattern): `lib/tart/tools/bash.rb`
  :286-295 — `completed = Async::Queue.new`, a reaper task pushes, the
  caller parks on `completed.pop(timeout: CHECKPOINT_INTERVAL)`; and the
  I103 `@ready` park (`manager.rb:452`, `Tart::Wake` in
  `lib/tart/wake.rb`, nine call sites). `Async::Queue` is Thread::Queue-
  backed, `pop(timeout:)` returns nil on expiry, fiber-scheduler-aware.
- The async gem's primitive semantics, at the LOCKFILE-MATCHED version:
  the socketry clone `~/architect/src/github.com/socketry/async` @
  **v2.46.0** (= tart's Gemfile.lock) — `lib/async/queue.rb`,
  `barrier.rb` (all-of fan-out; its `wait` block form yields per finished
  task but loops until `@tasks.empty?` or `break`), `waiter.rb`
  (`@deprecated` → Barrier), `task.rb` (`wait_all` is itself sequential;
  `async(transient:)`; `cancel` sets `transient = false` at :348). No
  Gemfile change, no new dependency.

**Routing pins (from `architect.yaml` at spawn time — the file is flipped
on a schedule by `bin/model-window.fish`, so the driver reads it at every
spawn and passes the pin explicitly):** spec / judge / architect
`zai/glm-5.4:high`; builder `zai/glm-5.3-flash:high`; narrator
`zai/glm-5.3-flash:low`. No ENTRY-level override.

**House conventions carried from the I123 digest
(`notes/spec-digest-20261124T205639Z-pr34-review-fixes.md`, binding):**
PARALLEL-ONLY suite; the suite count is a FINDING never a target;
`t<NN>cache/` is disposable scratch excluded by the scope gate's
`t[0-9]*cache/*` case; lane-prompt assembly is PROGRAMMATIC (sed
line-ranges + diff-verify of the frozen regions, copied byte-for-byte to
`build/<iter>-<lane>/prompt.md`, recorded via `architect section <iter>
prompt --append --lane <lane> --from build/…`, scratch path + sha in the
commit message); export `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock`
before any CLI step that commits; builders NEVER commit; judge against
the CONTRACT, never byte-against a probe; re-prove any lane-seat red at
the canonical seat before adjudicating.

**Verification gate (exact — `architecture/ARCHITECT.md` + README
"Development"):**
```
cd repos/tart && bundle install --quiet && bundle exec rake        # minitest suite (test/**/*_test.rb)
timeout 90 bundle exec ruby bench/seam_bench.rb                    # prints SEAM_BENCH_OK + JSON on pass
# parallel suite, the standing prefix (I123 digest):
P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' '); env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
# per-file cold:
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb
```

**Post-landing follow-ups (outside the loop — named so they are not lost):**
1. **The standing oracle:** after a day of real use, point
   `classify.py`'s `SESS_DIR` at the fresh space's session dir and re-run —
   population B must be 0 and A's `after_human` / `with_other_notify` /
   `NEVER_LANDED-while-rescuable` classes must be 0. The owner's call.
2. **`lib/tart/tools/find.rb:148-149` has NO bound on its two-pipe drain**
   (a grandchild holding the pipe blocks forever) — a different bug class
   found in the sequential-wait scan; its own backlog line, NOT this
   iteration.
3. The un-landed `project/pi-1.6-merge` lineage (I110–I123, 13 commits,
   NO PUSH) is the owner's landing call; this plan bases on `main` and
   does not touch it.

## ENTRY 1 — iteration `subagent-notify-delivery` (repo: tart, 2 lanes: `loop`, `manager`)

**Objective.** Make subagent completion notifications land without a human
message, and stop the box sweep from fabricating silent failures. Two
independent defects (the finding has the measurements): **(A)** the
completion kick is one-shot and `Loop#wake` no-ops while a run is in
flight — nothing re-kicks at run end, so a child that completes while the
parent runs a tool, a model call, or a compaction strands its notify until
the human types (the owner's reported symptom: "sometimes I have to send
another user message before the subagent message appears"). **(B)** the
≤5s TUI box sweep (`sweep_home`) hands the reaper the live OWNED record,
and the reaper's dead-pid leg fabricates a "stale-run reconciliation"
failure with NO notification — racing the watcher's `settle_run`, whose
sequential sibling-pipe wait widens the window; 19% of completions with a
sibling in flight hit it, structurally always the narrator, every victim
having finished its work. Mechanism changes are Ruby-idiomatic under BRIEF
§5.1; the observable notify contract is byte-pinned under BRIEF §8.

**Grounds to read.** The finding + addendum (above) FIRST. Then the source
loci above, in this order: `lib/tart/agent/loop.rb` (:253-272, :472-513,
:939-976, :440-449 and the compaction call in `inner_loop`),
`lib/tart/hooks.rb` (:105-125), `lib/tart/subagents/manager.rb` (:71,
:978-1040, :1047-1063, :1080-1160, :1236-1256, :1271-1290, :1354-1378,
:1441-1466, :1475-1498, :1546-1554, :960-971), `lib/tart/wake.rb`,
`lib/tart/tools/bash.rb` (:280-300 — the house event-queue precedent),
`lib/tart/render/chat.rb` (:2080-2113 — the sweep cadence, read-only),
and the async gem's `queue.rb` / `task.rb` at the clone above. The tests
that pin today's behavior: `test/agent_loop_test.rb`, `test/hooks_test.rb`,
`test/loop_test.rb`, `test/subagents_wake_wiring_test.rb`,
`test/subagents_e2e_test.rb` (lane `loop`); `test/subagents_test.rb`,
`test/subagent_box_test.rb`, `test/session_succession_test.rb`,
`test/subagents_health_test.rb` (lane `manager` — read the last two, do
not edit them). The I48 wake-wiring and I78 reaper rulings in the
`architecture/I48-*.md` and `architecture/I78-*.md` files (the contracts
this iteration must keep).

**Acceptance direction (spec refines into frozen AC).**

*Defect A — lane `loop` (`lib/tart/agent/loop.rb`, `lib/tart/hooks.rb`;
tests `test/agent_loop_test.rb`, `test/hooks_test.rb`,
`test/subagents_wake_wiring_test.rb`, `test/subagents_e2e_test.rb`):*
- A1. A `send_next_turn` message queued while a run is in flight is
  delivered as the OPENING messages of a new run the moment the in-flight
  run ends — with NO user message and NO steering — recorded through the
  existing §I47 drain path (`custom_message` session entry, `:message_start`
  / `:message_end` with the `Hooks::CustomMessage`), and the model is
  called on it. Proven cold for all three busy shapes: a tool call in
  flight (bash), a model call in flight, and a SCHEDULED COMPACTION
  (`request_manual_compaction` + a completion during the summarization —
  the 28-minute case).
- A2. `Loop#wake`'s `@in_run` guard stays (never two fibers driving one
  Loop); the fix is the run-end drain. An idle session with nothing pending
  makes NO model call and spins nothing (no poll, no timer).
- A3. Ordering and exactly-once: pending next-turn messages drain FIFO
  AFTER the run's final message. When a steering or follow-up message
  arrives at run end, pi's precedence stands (steering opens the round;
  follow-ups open only on an empty steering drain) and the next-turn queue
  drains after that opening via the existing `add_user_message` path —
  never duplicated, never dropped, each queued message delivered exactly
  once across every arm.
- A4. The idle-session wake-open path (I48 §5.3: notify → `wake` →
  `run(nil)` with `@wake_opening`) is behavior-unchanged; the fresh
  `Hooks#next_turn_pending?` (or whatever non-draining peek the lane
  names) is a pure read under the queue's mutex and drains nothing.
- A5. Every `send_next_turn` producer benefits (subagent notifies, the
  supervisor's request custom type, the architect-driver-playbook re-send,
  memory's custom type) — the drain is at the Loop, not per producer.

*Defect B — lane `manager` (`lib/tart/subagents/manager.rb`; tests
`test/subagents_test.rb`, `test/subagent_box_test.rb`):*
- B1. An OWNED record never converges through `reap_run`: `sweep_home`
  skips owned records for the reap AND `reap_run` itself refuses an owned
  record up front (routes it to `reconcile_run`). The "stale-run
  reconciliation" message can never be written for a run this process
  spawned — assert it directly.
- B2. The race, closed: an owned async record whose runner exits after
  finishing settles `completed` with `success: true` in `result.json` and
  its notification queued on the hooks — even when `box_sweep` runs
  BETWEEN the runner's exit and the watcher's settle. The test drives that
  interleaving deterministically (the watcher's re-scan is held back or
  the sweep is invoked at the exited-not-yet-settled point).
- B3. The watcher handles the first exit-pipe EOF immediately regardless
  of sibling pipes still open — no sequential per-sibling waits under a
  shared timeout. Readers are armed ONCE per running record (tracked on
  the record), not re-armed per pass; a record that settles by another
  path (deadline, stop ladder, reconcile) leaves no leaked reader (the
  existing `close_exit_pipe` EOFs it; the watcher skips terminal records);
  the watcher still exits when no records are running and `ensure_watcher`
  still restarts it on spawn.
- B4. Unchanged in behavior: the deadline backstop (`enforce_deadline`,
  both-sides T2), the stop ladder (owned-only, :495-497), the supervisor
  channel scan (`poll_once` every pass — the I107 drain-phase carrier),
  the print-mode `drain` / `reconcile_outstanding` settlement path, and
  `box_sweep`'s "did any box-observable fact change" contract.
- B5. The NON-OWNED path is preserved verbatim (I78 Law 2/3, the I98/I99/
  I101 succession rulings): a foreign or adopted run (`owned: false` from
  `disk_find`, `sessionId` in the owner chain) still converges via the
  reaper's legs (a)–(d) with NO notification; `test/session_succession_test.rb`
  and `test/subagents_health_test.rb` stay green UNTOUCHED.

*Both lanes:*
- C1. The notify contract is byte-identical — `custom_type
  "subagent-notify"`, the body lines (`Background task <state>: **<agent>**`,
  the error line when not completed, the preview, `Run dir:`, `Session file:`),
  `display: state != "completed"`, queued UNDER the settle mutex (the JUDGE
  FIX). The tests that pin the body stay green untouched.
- C2. No new dependency, no Gemfile/lockfile change; the primitives come
  from the locked `async` 2.46.0. No `Thread.new` in the watcher — it stays
  on the reactor. No change to the on-disk `status.json` / `result.json`
  vocabulary or to `POLL_INTERVAL`'s role as the deadline backstop.
- C3. Full gate green: `bundle exec rake`, the parallel suite with the
  standing prefix, `SEAM_BENCH_OK`. Scope: each lane's diff is exactly its
  fence (the scope gate is generated from the lanes block — never
  hand-written alongside, the I32 carry-in).
- C4. Post-integration oracle (judge/driver-level, NOT a lane gate, and
  NOT a freeze blocker): if a live run is feasible, drive ≥5 async
  children to completion with siblings in flight in a scratch session and
  confirm every notify lands without a human message and `status.json`
  never carries the stale-run message for an owned run. If not feasible
  in the loop, record it as the known-unknown the post-landing follow-up 1
  closes.

**Constraints.** Repo `tart`. Base `main` @ `ba6db1f`; integrate
`--into project/subagent-notify-delivery`; NO PUSH. **Fence — lane
`loop`:** `lib/tart/agent/loop.rb`, `lib/tart/hooks.rb`,
`test/agent_loop_test.rb`, `test/hooks_test.rb`,
`test/subagents_wake_wiring_test.rb`, `test/subagents_e2e_test.rb`.
**Fence — lane `manager`:** `lib/tart/subagents/manager.rb`,
`test/subagents_test.rb`, `test/subagent_box_test.rb`. The two fences are
disjoint; neither lane reads-writes the other's files. **Not touched by
either lane:** `lib/tart/subagents/supervisor.rb`,
`lib/tart/subagents/wake_bridge.rb`, `lib/tart/tools/subagent.rb`,
`lib/tart/architect_loop.rb`, `lib/tart/render/chat.rb` (the 5s sweep
cadence stays), `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`,
`lib/tart/tools/find.rb` (its unbounded drain is post-landing follow-up 2),
`lib/tart/wake.rb` (reuse as-is), `Gemfile*`, `bench/**`. Do NOT remove the
`@in_run` guard in `wake`; do NOT make the reaper notify (an adopter never
speaks for a run it did not spawn); do NOT change `disk_find`'s
return-existing behavior (the fix is at the reap call sites, not the
lookup). Keep the `wake` and `watch_loop` doc comments truthful — they
currently describe the dropped-kick and the sequential wait as design;
rewrite them to describe the new behavior. House style: comments cite the
pi/async source they mirror; itemize any observable deviation in the
iteration's parity table (none is expected — the observable is unchanged).
Builders never commit.
