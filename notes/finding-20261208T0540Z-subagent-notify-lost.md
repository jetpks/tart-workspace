# Finding — subagent completion notifications lost (two independent tart harness defects)

**Incident.** Owner-reported from the `20261127-pretty-website` space
(2026-12-07): "subagent notifications not landing when they should — most
often when the parent session is busy doing something else; sometimes I
have to send another user message before the subagent message appears in
the TUI." Audited from the session records, not from memory: 35 parent
sessions under `~/.tart/sessions/--Users-eric-architect-spaces-20261127-pretty-website--`
(17,803 message entries, 345 `custom_message` entries) joined against the
271 run dirs under `~/.tart/subagents/` whose `status.json.cwd` is that
space. Method: a deterministic timeline classifier
(`notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py`) — for
every async spawn in a parent transcript, reconstruct the parent's busy
state at the child's `endedAt` and locate the first `subagent-notify`
`custom_message` that mentions the run id afterwards. No transcripts were
read by hand; no workers were needed.

## The numbers

252 async spawns via the `subagent` tool (the other 19 run dirs are
`architect dispatch` CLI runs). **208 landed cleanly** (parent idle at
completion, notify recorded within 5s). **44 did not (17%)** — and they
split into two populations with disjoint signatures:

| population | n | parent state at completion | what happened |
|---|---|---|---|
| **A. wake dropped mid-run** | 32 | busy (run in flight) | notify stranded until the human typed (10: lags 81s–1041s; +1 at 28 min, compaction in flight), or until a *different* child completed while idle (6, batched with that child's notify), or 1 rescued by a `/skill` message; 2 never rescued (session abandoned) |
| **B. reaped as "failed" by the box sweep** | 12 | (irrelevant) | `status.json` says `failed` / "Async runner process N exited or disappeared before writing a result. Marked run failed by stale-run reconciliation." — **no notification is ever sent on this path**. 11 of 12 are narrators; all 12 finished their work (clean final assistant message 2–5s before the reap) |

The 14 `LANDED_BUSY_after_idle_gap` cases (lag 0.0s, landed right after
the final assistant message) are the race in A resolving happily — the
kick's fiber ran just after the run ended. They are not defects but they
show how narrow the window is.

## Root cause A — the completion kick is one-shot and nothing re-kicks it

`lib/tart/subagents/manager.rb:1475-1486` (`notify_completion`): queue the
notify on `hooks.send_next_turn`, then `kick_wake` **once** (:1485).
`kick_wake` (:1492-1498) has exactly one caller. `lib/tart/agent/loop.rb:253-272`
(`Loop#wake`): `return false if @in_run` (:254) — "the completion kick that
lands mid-run is dropped and the queued notification rides the in-flight
run's next `add_user_message` drain instead". That drain happens only
inside `add_user_message` (:939-948), i.e. only when a prompt or steering
message arrives. The outer loop's exit check is
`held = steering_messages + follow_up_messages; break if held.empty?`
(:511-512) — the pending next-turn queue is **never consulted** at run
end, and no `agent_end` listener re-kicks (the three `agent_end` hooks in
`herdr.rb`, `agent/status.rb`, `render/chat.rb` are unrelated).

So: child completes while the parent is mid-run (long bash tool, model
call in flight, or **compaction** — `run_pending_manual_compaction` runs
inside `run_loop`, so `@in_run` is true for the whole summarization call;
the 28-minute case is exactly this, compaction 00:11:20→00:11:45, child
completed 00:11:38) → kick dropped → run ends → notify stranded until the
human types (then it lands *attached to the human's message*, which is the
reported symptom) or until another child happens to complete while the
parent is idle (then both land together). This is the user-visible defect.

## Root cause B — `sweep_home` routes OWNED live records through the reaper

`lib/tart/subagents/manager.rb:1236-1256` (`sweep_home`, the I78 fleet
sweep): for every non-terminal dir that passes `owned_status?`,
`record = disk_find(child); reap_run(record) if record` (:1252-1254).
`disk_find` (:1441-1466) returns the **existing in-memory record** when
`@runs` already has it (:1463-1464) — the owned, live, watcher-tracked
record. `sweep_home` then calls `reap_run` on it **unconditionally**.
`reap_run` (:1271-1290) is the NON-OWNED convergence seam by contract
("Never settle_run — no notification", :1262-1270); its dead-pid leg
`reap_dead_repair` (:1354-1378) fabricates the "stale-run reconciliation"
failure and flips `status.json` to `failed` — silently.

`sweep_home` runs from the TUI box's ≤5s sweep (`box_sweep` :1546-1554 ←
`render/chat.rb:2105-2113`, `BOX_SWEEP_INTERVAL_SECONDS`) and from a
fleet `subagent status`. The watcher (`watch_loop` :1088-1150) is the
legitimate settler, but after a child's exit-pipe EOFs it still waits on
the **sibling** pipes sequentially (`read_tasks.each { wait_task_quietly }`
:1117) up to `POLL_INTERVAL` = 0.25s before its re-scan reaches
`settle_run` (:1137-1145). Any box sweep landing in that window sees the
pid dead + no `result.json` → `reap_dead_repair` wins → the watcher then
finds the record terminal and skips. The pending `notify` is never queued.

**Exposure is perfectly separated in the data:** 12 of 64 completions
*with a sibling in flight* were reaped (**19%**); **0 of 206** without.
And the victim is structurally always the narrator: the driver spawns the
narrator at verdict-landed and the next spec ~60s later; the narrator
finishes in ~2 min while the spec runs for ~40, so it is the one child
that always exits with a sibling running. The lone non-narrator victim
(a spec, 12-05 22:38) also had a builder sibling in flight. The sibling's
own completion later settled normally in all 11 cases — the watcher was
alive; it simply lost that one race.

Cost: 10 iterations' narrations silently "failed" while actually
succeeding (the narrative files are committed), and the driver's
"tend the narrator" step waited on a notify that never came.

## Fix direction (owner-routed; two small, independent changes)

**A — deliver the pending next-turn queue when a run ends.** Add a
non-draining `Hooks#next_turn_pending?` (peek under the queue's mutex —
`pending_next_turn` is a drain, `hooks.rb:121-125`) and make `run_loop`'s
exit check consult it: `break if held.empty? && !next_turn_pending?`, and
at the top of the next outer iteration, when `held` is empty, drain the
next-turn queue as the opening messages (the same `drain_next_turn_messages`
path the `@wake_opening` arm already takes at :500). Alternative with the
same effect: register an `agent_end` hook in the Manager that re-kicks
`wake` when a notify is pending — but the loop-side fix closes the window
for every `send_next_turn` producer (supervisor asks, the driver playbook
re-send), not just subagent notifies. Either way the `@in_run` guard in
`wake` stays (two fibers must never drive one Loop).

**B — never route an owned record through the reaper.** In `sweep_home`:
`reap_run(record) if record && !record[:owned]`. Defense in depth: at the
top of `reap_run`, `return reconcile_run(record) if record[:owned]` — the
reaper's own comment already states the contract; this makes it hold under
the `disk_find`-returns-existing path. Owned records converge only through
the watcher / `reconcile_run` → `settle_run` → `notify_completion`.
(Optional, separate: the sequential sibling wait at :1117 widens the race
for every producer; not required once B lands.)

## Verification targets for the fix iteration

- A: a `Loop` test that queues `send_next_turn` while `@in_run`, ends the
  run, and asserts a new run opens with the custom message recorded —
  including the compaction case (`request_manual_compaction` +
  `send_next_turn` during the summarization).
- B: a Manager test that spawns an owned async record, kills the runner,
  calls `box_sweep` before the watcher's re-scan, and asserts the state
  settles `completed` with a notification queued (today it flips `failed`
  with the stale-run message and no notify).
- Re-run `classify.py` against a fresh space: population B must be 0;
  population A's `after_human` / `with_other_notify` classes must be 0.
