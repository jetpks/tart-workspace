# I124: subagent-notify-delivery

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Standing frame (facts, cited)

- Plan: `notes/plan-20261208T0548Z-subagent-notify-delivery.md` (ENTRY 1, ordinal 124). Finding + same-day addendum: `notes/finding-20261208T0540Z-subagent-notify-lost.md` (read in full this session). The audit classifier (the post-landing oracle, NOT a lane gate): `notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py`.
- Repo `tart` (`repos/tart`), base **`main` @ `ba6db1f`** (= origin/main, PR #44 merged; `git log -1` verified this session). Integrate `--into project/subagent-notify-delivery`, **NO PUSH** (the owner lands).
- This is a REPLACEMENT spec: the first spec session (run `01a25435`) hit its 1 h timeout mid-rehearsal having written NO spec content into this file (the committed scaffold was bare — every block a commented template). Its one durable product is the rehearsal probe at `tmp/i124/wt` (§3). Its session record is read-only; nothing of it is resumed.
- Binding house conventions: the I123 digest (`notes/spec-digest-20261124T205639Z-pr34-review-fixes.md`) in full — PARALLEL-ONLY suite; the suite count is a FINDING never a target; `t<NN>cache/` disposable scratch excluded by the scope gate's `t[0-9]*cache/*` case; programmatic lane-prompt assembly; `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` before any CLI step that commits; builders never commit; judge against the CONTRACT, never byte-against a probe; re-prove any lane-seat red at the canonical seat before adjudicating. The I32 carry-in: the ```lanes block is the source of truth — the scope gate is GENERATED from it, never hand-written alongside.
- BRIEF §5.1 (foundation-mechanics carve-out): signal delivery and process spawn/reap are the sanctioned deviation category — "the carve-out covers the *mechanism* … never the *contract*". BRIEF §8 (exact parity): deviations itemized in the parity table every iteration; observable behavior is parity-first. This iteration changes two MECHANISMS (how a queued message gets its round; how the watcher waits) and zero observables (the notify's wire/session shape is byte-held — AC4).

## §1 The two defects (from the finding; measurements not re-derived)

252 async `subagent` spawns audited in the `20261127-pretty-website` space; 44 (17 %) did not land cleanly, in two disjoint populations:

- **A — wake dropped mid-run (n=32).** `Manager#notify_completion` (`manager.rb:1475-1486`) queues the notify on `Hooks#send_next_turn` and calls `kick_wake` ONCE (`:1492-1498`, its only caller). `Loop#wake` (`agent/loop.rb:253-272`) returns false while `@in_run` (`:254`). The only drain of that queue is `add_user_message` (`:939-948`), i.e. a human prompt or a steering message; the outer loop's exit check `break if held.empty?` (`:511-512`) never consults the queue and no `agent_end` listener re-kicks. A child completing while the parent runs a tool, a model call, or the post-run compaction (`run_pending_manual_compaction` runs INSIDE `@in_run`) strands its notify until the human types — the reported symptom.
- **B — reaped as "failed" by the box sweep (n=12; 11 narrators).** `sweep_home` (`manager.rb:1236-1256`) does `record = disk_find(child); reap_run(record) if record` (`:1252-1254`) unconditionally; `disk_find` (`:1441-1466`) returns the LIVE in-memory OWNED record when `@runs` has it (`:1463-1464`); the reaper's dead-pid leg `reap_dead_repair` (`:1354-1378`) fabricates "Marked run failed by stale-run reconciliation." and flips `status.json` to `failed` with NO notification. The watcher's sequential sibling-pipe wait (`:1117` `read_tasks.each { … wait_task_quietly(task) }` under one shared `with_timeout(POLL_INTERVAL)`) widens the window. Exposure perfectly separated: 12/64 completions WITH a sibling in flight reaped (19 %), 0/206 without. Every victim had finished its work.

Fix shape (the addendum, three changes; two load-bearing): B-root (never reap an owned record), B-window (the watcher's wait becomes an event queue), A (the run-end drain; no async primitive involved).

## §2 The seams, measured at `ba6db1f` this session (line numbers verified)

- `lib/tart/agent/loop.rb`: `@in_run` set at `:389`, cleared at `:400`; `wake` `:253` (`return false if @in_run` `:254`; the emptiness check is a DRAIN-then-restore of the hooks queue — a transient empty window); `run_loop` `:471` (`@wake_opening` drain arm `:500-501`; exit check `:512`); `request_manual_compaction` `:444`, `run_pending_manual_compaction` called at `:555` (inside the run); `add_user_message` `:939`, `drain_next_turn_messages` `:958`.
- `lib/tart/hooks.rb`: `@next_turn = []` (`:41`) — a same-reactor Array since I107 with **NO mutex**; `send_next_turn` `:114-118` (queue append only); `pending_next_turn` `:121-125` (the only DRAIN). There is no non-draining peek at the base (`grep -rn next_turn_pending lib bin` → 0 hits). The ENTRY's "pure read under the queue's mutex" therefore has nothing to take at this base — the contract is "drains nothing, adds no lock, no scheduler-visible suspension".
- `lib/tart/subagents/manager.rb`: `POLL_INTERVAL = 0.25` `:71`; spawn record `:284` (`exit_pipe: exit_rd`); `drain` `:466`, `reconcile_outstanding` `:482`; `exited?` `:960`; `settle_run` `:978-1040` (the JUDGE FIX at `:1032`: `notify_completion(record) if record[:owned] && record[:async]` inside the settle's critical section — the terminal flip, the queue-append, the `signal_state_change` broadcast at `:1035` and the `close_exit_pipe` at `:1037` with no yield between them); `reconcile_run` `:1047` (`return reap_run(record) unless record[:owned]` `:1048`); `close_exit_pipe` `:1065`; `ensure_watcher` `:1080` (`Async::Task.current`, `transient: true`); `watch_loop` `:1088-1150` (the sequential wait `:1117`, the per-pass re-arm + stop `:1124`, the re-scan `:1137-1145`); `enforce_deadline` `:1186`; `sweep_home` `:1236` (`reap_run(record) if record` `:1254`); `reap_run` `:1271-1290`; `reap_dead_repair` `:1354`; `disk_find` `:1441`; `notify_completion` `:1475-1486`; `kick_wake` `:1492-1498`; `box_sweep` `:1549`. `NOTIFY_CUSTOM_TYPE = "subagent-notify"` lives in `lib/tart/subagents.rb:38` (outside both fences). `Thread.new` count in the file: **0**; `read_tasks` occurrences: **4**; "event queue" mentions: **0**.
- The house idiom reused (no new pattern): `lib/tart/tools/bash.rb:286-295` (`completed = Async::Queue.new`, a reaper task pushes, the caller parks on `pop(timeout:)`) and the I103 `@ready` park (`manager.rb:173`, `lib/tart/wake.rb`). `Async::Queue` is Thread::Queue-backed, `pop(timeout:)` returns nil on expiry, fiber-scheduler-aware (async **2.46.0** = the lockfile; researched in the finding's addendum against the socketry clone — `Barrier` is all-of, `Waiter` deprecated; an event queue is the any-of shape). No Gemfile change.
- The sweep cadence (read-only): `lib/tart/render/chat.rb:89` `BOX_SWEEP_INTERVAL_SECONDS = 5.0`, `box_sweep_loop` `:2105-2113` → `manager.box_sweep` → `sweep_home`. Untouched.
- Base test counts (cold, `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`, this session): `agent_loop` **77** runs/390 assertions; `hooks` **18**/45; `subagents` **44**/335; `subagent_box` **30**/128; `subagents_wake_wiring` **6**/155; `subagents_e2e` **12**/264; `loop` 15/28; `session_succession` **10**/180; `subagents_health` **11**/104; `architect_loop` **38**/541. All 0F/0E. (`main` @ `ba6db1f` carries the I110–I123 content landed through PR #42 "land-stack-chain" under NEW SHAs — `context_usage` sits at `agent/loop.rb:285`, the I123 leg names are in `architect_loop_test.rb` — but the I123 integrate SHAs are not ancestors and the I123-era wire-golden literals were not re-measured at this base; see §5.)

## §3 The inherited rehearsal probe (audited this session; reference arm, never a deliverable)

Worktree `tmp/i124/wt`, branch `probe/I124-subagent-notify-delivery` @ `ba6db1f`, **uncommitted** delta = exactly the plan's six fence files (`git diff --stat`: `loop.rb` +33/−18, `hooks.rb` +8, `manager.rb` +85/−50, `agent_loop_test.rb` +207, `hooks_test.rb` +13, `subagents_test.rb` +154). Cold at the probe tip: `hooks` **19**/50, `agent_loop` **84**/469, `subagents` **49**/375 — all 0F/0E. The same probe TESTS on the BASE lib (scratch worktree `tmp/i124/wt-base`, detached @ `ba6db1f`): `hooks` 19/45 **1 error** (`NoMethodError … next_turn_pending?`); `subagents` 49/350 **3 failures** (the box-sweep race leg, the reaper-refusal leg, the armed-once/no-leak leg); `agent_loop` RED on the model-call / tool-call / compaction / FIFO legs and the idle leg (NoMethodError), GREEN on the steering and follow-up precedence legs (both-arms pins by design).

Verdict on the five audit points — **on each of them the probe does what the plan asks; it is the synthetic tip for the GREEN-at-tip rehearsal of the gates' own legs and nothing more**:
1. `@in_run` guard in `wake`: KEPT (`return false if @in_run` byte-held). The drain-then-restore emptiness check is replaced by the pure peek — behavior-preserving, removes the transient empty window.
2. `reap_run` refuses owned records up front: YES (`return reconcile_run(record) if record[:owned]` is the first statement), AND `sweep_home` guards `!record[:owned]` — both lines of defence the finding asks for.
3. Watcher: readers armed ONCE per running record (`arm_exit_reader` returns if `record[:exit_reader]&.alive?`), parked on `readpartial(1)`, pushing into an `Async::Queue` the watcher parks on with `pop(timeout: POLL_INTERVAL)`; `close_exit_pipe` stops the reader first. **No `Thread.new`.** The sequential `read_tasks` fan-out is gone.
4. Notify body byte-identical: `notify_completion` is UNTOUCHED by the probe diff; `settle_run` untouched (the JUDGE FIX order intact); the probe's only edit near the notify is `kick_wake`'s doc comment.
5. `disk_find`: its return-existing behavior is untouched; the probe adds `exit_reader: nil` to the synthesized record (key normalization, nil-tolerant reads make it optional) — not a change to the lookup.
- Where the probe is weaker than the contract (the lanes must still write these): its "first exit at once while a sibling runs" leg passes at the BASE too (the base's sequential wait only delays ≤ `POLL_INTERVAL`; a single-run latency threshold cannot discriminate deterministically) — it is a both-arms regression pin, and the discriminating legs are armed-once/no-leak (RED at base) plus the structural tripwires (the `read_tasks` fan-out gone, the comment names the event queue).
- **Where the probe is NOT a valid reference (found this session, after the bisection):** its MANAGER half hangs the LIVE legs of `test/architect_loop_test.rb` (outside both fences; base: the file runs 38 clean in ~3 s, the cadence live leg alone in 1 s). Measured: base lib + probe `loop.rb`+`hooks.rb` only → the cadence live leg passes; probe `manager.rb` (alone or with the loop half) → it never returns (150 s timeout; three different live legs hang under four seeds). TracePoint facts (no file edited): at the base the watcher armed by `spawn_run` on the driver run's own reactor (the harness's `Async do |root| root.async { agent.run }.wait end` background thread) makes its pass and `settle_run`s the child; at the probe tip the watcher makes exactly ONE pass, arms one reader (`arm_exit_reader` once), and is never resumed — the child process exits after finishing its work ("toy spec complete" on its stdout), `status.json` stays `running`, no `result.json`, no notify, no wake. That run reactor completes when the run ends and takes its transient tasks with it (the I107 post-reactor seat); the base's in-fiber sequential wait completed the settle inside its own pass, the probe's reader → `exits.push` → parked-watcher handoff did not. The probe's own `subagents_test.rb` legs never exercise this seat (they spawn from the long-lived `Sync` reactor). So the probe is the reference for the FIVE audit points and for the gates' name-filtered legs, and a NEGATIVE reference for the watcher's lifecycle: the lane must prove the live legs green untouched (AC3/AC4/AC5), not copy the probe's lifecycle. Instrumenting `manager.rb` by editing it is not a valid probe technique here — even a harmless appended line at the base made the same leg hang (two runs); use TracePoint.
- The probe's tests are the right KIND (cold, server-request-gated, no sleep-based sync; the race driven deterministically on the bare seat with the sweep invoked at the exited-not-yet-settled point). The SPEC below declares their NAMES as the frozen leg names because the gates filter by name; the lanes never see the probe and may write better bodies under those names.

## §4 The contracts this iteration keeps (frozen by reference)

- **I48 §5.3** (wake-wiring): idle session — notify → `wake` → `run(nil)` with `@wake_opening` opens on the pending queue. Behavior-unchanged (A4).
- **I78 Law 2/3** (reaper): `reap_run` is the NON-OWNED convergence seam — legs (a)–(d), "Never settle_run — no notification": the adopter never speaks for a run it did not spawn. Verbatim for non-owned records (B5), now enforced by construction for owned ones too (B1).
- **I98/I99/I101** (session-ownership / succession): `test/session_succession_test.rb` + `test/subagents_health_test.rb` stay green UNTOUCHED (outside both fences).
- **I103/I107** (reactor law): the watcher is a transient task on the host reactor; `poll_once` rides every pass (the drain-phase carrier); no `Thread.new`.
- **The JUDGE FIX** (in `settle_run`): the notification queues inside the settle's critical section — before the state-change broadcast and the pipe close (the file holds no Ruby Mutex; the guarantee is the absence of a suspension point between the flip and the queue-append).
- **BRIEF §8 / C1**: the notify contract — `custom_type "subagent-notify"`, body lines (`Background task <state>: **<agent>**`, the error line when not completed, the preview, `Run dir:`, `Session file:`), `display: state != "completed"` — byte-identical. No observable deviation is expected; the parity table has nothing to itemize. (A lane that finds one STOPS and reports it in PHASE 0 — the parity table is outside both fences.)

## §5 Deliberately excluded (do not build)

- `lib/tart/tools/find.rb:148-149` unbounded two-pipe drain — its own backlog line (post-landing follow-up 2).
- The standing oracle (`classify.py` against a fresh space; follow-up 1) and the C4 live-run oracle — judge/driver-level, NOT a lane gate, NOT a freeze blocker.
- An `agent_end` re-kick hook from the Manager (the finding's rejected alternative — producer-specific; the Loop-side drain covers every `send_next_turn` producer).
- The sweep cadence (`render/chat.rb`, 5 s), `lib/tart/wake.rb` (reused as-is), the on-disk `status.json` / `result.json` vocabulary, `POLL_INTERVAL`'s role, any new gem.
- The I123-era `wire-golden` gate is NOT carried: its literals were measured on the pre-landing `project/pi-1.6-merge` SHAs, were not re-measured at `ba6db1f` this session, and no lane touches the wire, the tool schemas or the session recorder (the next spec at this base may re-measure and re-carry it). `oracle-pins` (a space-level environment guard) is not carried either — the plan's C3 names exactly the parallel suite, the seam bench and scope. Recorded here as a decision, not an oversight.

## Open questions for the judge

- **OQ-1.** The ENTRY allows "whatever non-draining peek the lane names"; the Specification freezes the name `Hooks#next_turn_pending?` because gate `loop-run-end-drain` greps it. Ratify the freezing (the ENTRY's own suggestion, zero design loss).
- **OQ-2.** The "first EOF handled at once regardless of sibling pipes" property is proven by the armed-once/no-leak leg plus structural tripwires rather than a latency assertion (a single-run latency bound cannot discriminate the base deterministically — §3). Ratify.
- **OQ-3.** `wire-golden` / `oracle-pins` not carried (§5). Ratify, or name the standing guard you want re-measured at this base.
- **OQ-4.** The reference arm's manager half is a NEGATIVE reference (§3): lane `manager` must deliver the event-queue watcher WITHOUT the lost-settle in the post-reactor seat — proven by `test/architect_loop_test.rb` (38 clean, untouched), `test/subagents_e2e_test.rb` (12 clean, untouched by lane `manager`), the full parallel suite and the two live-harness facts in the Specification's hazard (5). The fences stand as the ENTRY states them; a builder that concludes the fix needs a file outside its fence reports BLOCKED with the evidence — the judge rules on a bounds override then (the I83/I87/I105/I109 precedent), never the builder.

## Specification

## Objective

Land the two independent harness fixes from the finding as ONE iteration on `main` @ `ba6db1f`, in two lanes with disjoint fences. **(A, lane `loop`)** a `send_next_turn` message queued while a run is in flight — a subagent completion during a tool call, a model call, or the post-run compaction — is delivered as the OPENING of the next outer round the moment the in-flight run ends, with no human message and no re-kick machinery. **(B, lane `manager`)** an OWNED run never converges through the reaper: the box sweep can no longer fabricate a silent "stale-run reconciliation" failure for a child that finished its work, and the watcher handles the first exit-pipe EOF at once regardless of sibling pipes. Both are MECHANISM changes sanctioned by BRIEF §5.1 (signal delivery / process spawn-reap); the OBSERVABLE notify contract is byte-held under BRIEF §8 (AC4). Zero observable deviation is expected — nothing to itemize in the parity table.

## Base, lanes, and driver notes (exact)

- Base `main` @ `ba6db1f`. Integrate `--into project/subagent-notify-delivery`. **NO PUSH** — the owner lands. Builders never commit.
- TWO lanes, repo tart, fences DISJOINT — the ```lanes block below is the single source of truth (gate `scope` is GENERATED from it; nothing in this file re-lists it by hand):

```lanes
  - name: loop
    repo: tart
    touch:
      - lib/tart/agent/loop.rb
      - lib/tart/hooks.rb
      - test/agent_loop_test.rb
      - test/hooks_test.rb
      - test/subagents_wake_wiring_test.rb
      - test/subagents_e2e_test.rb
  - name: manager
    repo: tart
    touch:
      - lib/tart/subagents/manager.rb
      - test/subagents_test.rb
      - test/subagent_box_test.rb
```

- Neither lane reads-writes the other's files. At a lane seat the OTHER lane's gate is RED by construction (its legs do not exist there) — not yours to satisfy, never a reason to touch its files.
- Routing pins (the plan): builder `zai/glm-5.3-flash:high` for both lanes; effort high at dispatch.
- Verification gate (exact): `bundle exec rake` is replaced by the PARALLEL-ONLY suite (the standing prefix below), plus the seam bench. Per-file cold: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb`.

## Lane `loop` — the run-end drain (defect A)

**L1. The non-draining peek — `lib/tart/hooks.rb`.** Add `Hooks#next_turn_pending?` (the frozen name — OQ-1): true iff the nextTurn queue is non-empty. A PURE READ: drains nothing, appends nothing, emits nothing, adds no lock and no scheduler-visible suspension. Fact: the queue is a same-reactor Array since I107 (`@next_turn`, `hooks.rb:41`) with no mutex at the base — there is nothing to take; do not add one. `pending_next_turn` (`:121-125`) stays the only drain. `send_next_turn` (`:114-118`) is unchanged.

**L2. The run-end drain — `lib/tart/agent/loop.rb#run_loop` (`:471-513`).** The outer loop's exit check (`:511-512`) consults the peek as a THIRD source beside steering and follow-ups: `held.empty?` no longer ends the run while a nextTurn message is pending. On the next outer iteration, when nothing was added by the prompt/steering/follow-up arms, the pending next-turn queue IS the round's opening — drained through the EXISTING `drain_next_turn_messages` (`:958`, the §I47 path: `custom_message` session entry, `:message_start`/`:message_end` carrying `Hooks::CustomMessage`) exactly as the `@wake_opening` arm already does at `:500-501`; if the queue raced empty between the check and the drain → break with NO model call.

**L3. Precedence and exactly-once (pi's, unchanged).** A prompt opens the run; else steering opens the round (held follow-ups ride after it, arrival order); else follow-ups open on the empty steering drain — and in every one of those arms the next-turn queue drains AFTER the opening through the existing `add_user_message` path (`:939-948`), which calls the drain per added message. FIFO across all arms. Exactly once: the queue has ONE drain family (`drain_next_turn_messages`, reached from `add_user_message` or the opening arm) and is never re-queued — nothing is duplicated, nothing dropped, whether or not the completion kick's fiber got to run.

**L4. `Loop#wake` (`:253-272`) — the guard stays, the emptiness check becomes the peek.** `return false if @in_run` (`:254`) STAYS byte-for-byte — never two fibers driving one Loop. Replace the drain-then-restore emptiness check (`pending = @hooks.pending_next_turn` … `reverse_each { send_next_turn(**item) }`) with the pure peek: nothing pending (next-turn AND queued messages AND the steer inbox) → return false; else `@wake_opening = true; run(nil)`. The idle wake-open path (I48 §5.3) is BEHAVIOR-UNCHANGED. No `agent_end` hook, no re-kick, no timer, no poll: an idle session with nothing pending makes no model call and spins nothing (A2).

**L5. Doc truthfulness (house style: comments cite the pi/async source they mirror, line numbers verified against the space's pi oracle checkout).** The `running?` and `wake` comments no longer describe the dropped kick riding the next prompt's drain as design (the sentence ending "add_user_message drain instead" is gone); they describe the run-end delivery. Comments only — no behavior rides on this item.

**L6. The pins — the FROZEN LEG NAMES (gate `loop-run-end-drain` filters by name; bodies are yours, every assertion below is required):**

| file | leg name (exact) | must prove |
|---|---|---|
| `test/hooks_test.rb` | `test_next_turn_pending_is_a_pure_peek_that_drains_nothing` | false on empty; true after a queue; still true after a second; the drain returns BOTH in FIFO order (the peek drained nothing); false after the drain |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_model_call_opens_the_run_end_round` | the model call is in flight (`running?` asserted) when `send_next_turn` lands; the run's final answer lands; exactly ONE further request carries the notify as its trailing user message AFTER that answer; the model answers it; `:message_start`/`:message_end` with a `role == :custom` message, `custom_type "subagent-notify"`; ONE `custom_message` session entry; ONE `agent_start`/`agent_end` (the notify round is an outer round of the SAME run); the queue is empty after |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_tool_call_opens_the_run_end_round` | the same contract with a tool call in flight (a bash-shaped tool) when the notify lands |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_the_post_run_compaction_opens_the_run_end_round` | `request_manual_compaction` scheduled; the notify lands while the summarization request is in flight (`running?` asserted; a `:compaction` event observed); the notify round rides the COMPACTED history (the summary is in its request) and opens AFTER the compaction — the 28-minute shape |
| `test/agent_loop_test.rb` | `test_next_turn_messages_queued_mid_run_drain_fifo_exactly_once` | two notifies queued mid-run both open ONE round in arrival order; a `wake` landing mid-run still returns false and changes nothing; one `custom_message` session entry per message, nothing left queued |
| `test/agent_loop_test.rb` | `test_run_end_steering_opens_the_round_and_the_next_turn_queue_drains_after_it` | a steering message at run end opens the round; the notify follows it through the `add_user_message` path (both-arms pin — it holds at the base too) |
| `test/agent_loop_test.rb` | `test_run_end_follow_up_opens_the_round_and_the_next_turn_queue_drains_after_it` | the follow-up arm of the same precedence (both-arms pin) |
| `test/agent_loop_test.rb` | `test_a_run_ending_with_nothing_pending_makes_no_extra_request` | the peek is false before and after; no further request arrives after the run (a short settle window); the run is not left `running?` |

Cold and deterministic: gate on the mock server's request count, never on sleeps for synchronisation; every `Hooks` in the new legs is a real `Hooks` holding the event sink and a real `Agent::Session::Recorder` (the session entry is asserted from the file, not from memory).

**Hazards (read first).** (1) `test/subagents_e2e_test.rb` may carry pins that scripted the STRANDED notify (no request after the run while a notify sat queued) — that is the defect's own footprint: re-seat such a pin to the delivered behavior and SAY SO in the report (which pin, why); never delete or weaken one. (2) The I48 wake-wiring pins (`test/subagents_wake_wiring_test.rb`, 6 runs) must stay green — the idle path is unchanged. (3) `run(nil)` without `@wake_opening` must still make no model call on an empty queue (the raced-empty arm). (4) Do not touch `lib/tart/wake.rb`, `lib/tart/subagents/**`, `lib/tart/tools/bash.rb`, `lib/tart/render/chat.rb`.

## Lane `manager` — owned records never meet the reaper; the watcher's event queue (defect B)

**M1. `sweep_home` (`:1236-1256`) skips owned records.** The reap call is guarded: `reap_run(record) if record && !record[:owned]`. The fleet read leaves an owned record to the watcher / `reconcile_run` → `settle_run` → `notify_completion`.

**M2. `reap_run` (`:1271-1290`) refuses an owned record UP FRONT.** The FIRST statement of its body — before the terminal check and before any leg — routes an owned record to `reconcile_run` (the owned path). Legs (a)–(d), `adopt_terminal_disk`, `reap_dead_repair` and its text "Marked run failed by stale-run reconciliation." stay VERBATIM for NON-OWNED records (I78 Law 2/3) — now unreachable for a run this process spawned. `reconcile_run`'s own `return reap_run(record) unless record[:owned]` (`:1048`) is its mirror; the two never recurse for one ownership value.

**M3. The watcher's exit wait is an EVENT QUEUE (async 2.46.0 `lib/async/queue.rb`; the house idiom `tools/bash.rb:286-295` + the I103 `@ready` park).** `ensure_watcher` (`:1080-1086`) creates one `Async::Queue` per watcher instance and stays a transient child of `Async::Task.current`. ONE transient reader task per RUNNING record (`Async::Task.current.async(transient: true)`), ARMED ONCE and tracked on the record (re-arming returns early while the reader is alive — never per pass), parks on the exit pipe's `readpartial(1)` (rescuing `EOFError`/`Errno::EIO`/`IOError`) and pushes the record into the queue at the child's death EOF. The watcher parks on `exits.pop(timeout: POLL_INTERVAL)` — the FIRST EOF is handled at once regardless of sibling pipes still open; the per-pass re-scan after the pop keeps today's cadence and content (the settle pass, `enforce_deadline` both-sides T2, the supervisor channel `poll_once`). `close_exit_pipe` (`:1065`) stops the record's reader FIRST, then closes the pipe — a record settling by any other path (deadline backstop, stop ladder, the reconcile pass, shutdown) leaves no parked reader, and the watcher skips terminal records. The watcher still exits when no record is running and `ensure_watcher` still restarts it on spawn. `POLL_INTERVAL = 0.25` (`:71`) keeps ONLY its role as the sweep-cadence / deadline-backstop bound (the pop timeout). **No `Thread.new` — the watcher stays on the reactor.** The sequential per-sibling waits under one shared timeout (`:1117`) are gone.

**M4. `disk_find` (`:1441-1466`) — return-existing behavior FROZEN.** The fix is at the reap call sites, never the lookup. The only sanctioned delta inside it is initializing the new reader slot on the record it synthesizes (as on the spawn record at `:284`); nil-tolerant reads make even that optional.

**M5. Doc truthfulness (house style: cite the async source mirrored).** `watch_loop`'s comment no longer describes sibling read tasks / sequential waits as design — it describes the event queue, the once-per-record reader, the pop timeout as cadence; `sweep_home`'s and `kick_wake`'s comments describe the new behavior (the kick is only the idle session's door). Comments only.

**M6. Unchanged in behavior (B4 — existing pins stay green un-weakened):** `enforce_deadline` (both-sides T2), the stop ladder (owned-only, `:495-497`), `poll_once` every pass, the print-mode `drain`/`reconcile_outstanding` settlement path, `box_sweep`'s "did any box-observable fact change" contract, `settle_run` and `notify_completion` (byte-held — AC4).

**M7. The pins — the FROZEN LEG NAMES in `test/subagents_test.rb` (gate `manager-owned-settle` / `manager-watcher-queue` filter by name; bodies are yours, every assertion below is required):**

| leg name (exact) | must prove |
|---|---|
| `test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies` | an owned async record; the runner has EXITED and nothing has settled it (still `:running`, no `result.json` — the race window, driven deterministically: the bare seat where `ensure_watcher` arms nothing, or the watcher's re-scan held back); `box_sweep` runs HERE; the record settles `completed`; `status.json` state `completed`; `result.json` `success: true`; `outstanding?` false; a `subagent-notify` queued on the hooks whose body starts `Background task completed: **<agent>**` and carries the output preview, `display: false`; NO file in the run dir contains "stale-run reconciliation" |
| `test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it` | `sweep_home` alone leaves an owned running record byte-identical (`status.json` before == after, state `:running`, nothing queued); a DIRECT `reap_run(record)` on it converges through the owned path: `completed`, `success: true`, no stale-run text in `result.json`/`status.json`, the notify queued |
| `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path` | on the reactor (`Sync do … end`): the watcher arms the record's reader; across several `POLL_INTERVAL` passes it is the SAME live task (not re-armed); the record settles by the STOP LADDER (`stop(id:)` — not the watcher's re-scan); afterwards the reader slot is cleared and the task is not alive |
| `test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs` | the slow sibling spawned FIRST, the fast child second; the fast child settles `completed` while the sibling is still `:running` and its pid alive; then the sibling settles; exactly two notifies (both-arms pin — it holds at the base too; the discriminating legs are the armed-once leg and the tripwires) |
| `test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn` | the watcher task exits once no record is running (bounded await); the next spawn arms a NEW live watcher task |

Cold and deterministic; `Process.detach(pid).join` (ECHILD/ESRCH tolerated) is the house way to wait for a child's death AND reap. `test/subagent_box_test.rb` (in the fence) may gain a pin that `box_sweep` over an owned exited-not-settled record still reports a box-observable change — optional; its 30 existing pins stay green.

**M8. The settle must survive the watcher's own reactor (the I107 post-reactor seat — the reference arm FAILS this; do not inherit its lifecycle).** Measured this session: in the I95/I123 live harness (`test/architect_loop_test.rb`, OUTSIDE the fence, must stay green UNTOUCHED) `spawn_run` runs on the driver run's own reactor — a background thread's `Async do |root| root.async { agent.run }.wait end` — which COMPLETES when the run ends and takes its transient tasks with it. At the base the watcher's pass settles the child inside that pass (`settle_run` on the watcher fiber, TracePoint-verified); at the reference arm the watcher makes exactly one pass, arms one reader, and is never resumed — the child exits after finishing its work and NOTHING settles it (`status.json` stays `running`, no `result.json`, no notify; three live legs hang). The properties the lane owes: (i) once the exit pipe EOFs, the settle must not depend on a further scheduling hop that a completing host reactor can drop — the record is settled by the pass that observes the exit; (ii) a reader left behind by a completed reactor must never block a later `ensure_watcher` on a live reactor from re-arming and settling exited records (a dead reactor's task is not "alive" for re-arm purposes); (iii) the print-mode `drain` / `reconcile_outstanding` path stays the bare-tail settler (B4). Prove it with the two harness facts above plus your own leg under the frozen name `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path`.

**Hazards (read first).** (1) Do NOT make the reaper notify (an adopter never speaks for a run it did not spawn) and do NOT change `disk_find`'s lookup. (2) A reader that fires for a record the re-scan leaves `:running` would re-arm on the next pass — the base's per-pass reads behaved the same; introduce no new spin and add no sleep to paper over it. (3) The stop ladder / deadline / shutdown paths must leave no reader task alive (`close_exit_pipe` is the single funnel — keep it so). (4) `test/session_succession_test.rb` and `test/subagents_health_test.rb` are READ-ONLY proofs (outside the fence): run them, never edit them. (5) M8: `test/architect_loop_test.rb` (38 runs cold at the base, ~3 s — the live legs spawn real children) is your regression proof for the post-reactor seat; run it cold after every watcher change and quote the run line; a leg that never returns is the reference arm's failure mode, not a flake. (6) Do not edit `lib/` to trace — use `TracePoint` from a `-r` script if you need to see the watcher.

## Both lanes — the frozen invariants

- **C1 (BRIEF §8) — the notify contract is byte-identical.** `notify_completion` (`manager.rb:1475-1486`) is untouched by lane `manager`; the settle order `notify_completion` → `signal_state_change` → `close_exit_pipe` (`:1032-1037`) is untouched; `NOTIFY_CUSTOM_TYPE` (`lib/tart/subagents.rb:38`, outside both fences) is untouched; the notification queues inside the settle's critical section (the JUDGE FIX). Gate `notify-contract` holds all of it (a both-arms regression guard).
- **C2 — no new surface.** No new dependency, no `Gemfile*` change; the primitives come from the locked `async` 2.46.0. No `Thread.new` in the watcher. No change to the on-disk `status.json` / `result.json` vocabulary or to `POLL_INTERVAL`'s role.
- **Not touched by either lane:** `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/wake_bridge.rb`, `lib/tart/tools/subagent.rb`, `lib/tart/architect_loop.rb`, `lib/tart/render/chat.rb`, `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`, `lib/tart/tools/find.rb`, `lib/tart/wake.rb`, `Gemfile*`, `bench/**`, `CHANGELOG.md`, and every test file outside the fences. The scope gate catches ANY path outside the lane's own fence — this list names the tempting ones.

## Frozen expectations (do not redesign)

- The designed-RED vector is in the Acceptance Criteria. At the PRE-VERIFIED reference arm (the §3 probe, an UNCOMMITTED delta in `tmp/i124/wt`, never committed anywhere, never shown to builders): `hooks` 19 runs, `agent_loop` 84, `subagents` 49, all 0F/0E; the three new gates GREEN there. Judge each lane against ITS CONTRACT, never byte-against the probe.
- No test deleted or weakened; no network in tests; no sleeps for synchronisation; no README/CHANGELOG requirement; NO PUSH.

## Named exclusions (do not build)

- `lib/tart/tools/find.rb`'s unbounded drain (its own backlog line); the C4 live-run oracle and `classify.py` (judge/driver-level); an `agent_end` re-kick hook (the finding's rejected, producer-specific alternative); any change to the 5 s sweep cadence.

## Verification (exact — run from your lane worktree)

```
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb
# the parallel suite, the standing prefix:
P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' '); env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
timeout 90 bundle exec ruby bench/seam_bench.rb        # prints SEAM_BENCH_OK + JSON on pass
```
Your lane's gate + the four shared gates (`notify-contract`, `scope`, `suite-par`, `seam-bench`) must be GREEN at your seat; the other lane's gate is RED there by construction.

## Acceptance Criteria

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **7 gates — 3 new (one per defect
lane) + 4 shared (`notify-contract`, `scope`, `suite-par`,
`seam-bench`)**. `suite-par` and `seam-bench` are the standing guards
carried from the I123 frozen fence with the era swap only
(`t123cache`→`t124cache`, the arm label); `scope` is GENERATED from the
```lanes block (the I32 carry-in — nothing re-lists the fences by hand);
`notify-contract` holds BRIEF §8. Suite semantics: count-agnostic (0F/0E +
the runner's coverage audit runs==enum + wall ≤ 150 s; the count is a
FINDING — never a target). Floors are floors: base + the declared legs,
never a snapshot.

**The designed-RED vector (3):** `loop-run-end-drain` (no peek + runs=0 on
the name-filtered legs at the base), `manager-owned-settle` (the `reap_run`
up-front tripwire, then the sweep's fabricated failure; runs=0), and
`manager-watcher-queue` (the `read_tasks` fan-out survives; the armed-once
leg cannot exist). **The reference arm is GREEN on the three new gates' own
legs and RED on `notify-contract` (its manager half hangs the live
architect-loop legs — Grounds §3): that RED is the defect lane `manager`
must not inherit, not a gate fault. **GREEN by design (4):** `notify-contract` and `scope`
are both-arms regression guards (the base already satisfies them; the
scope gate's arms were exercised by hand against the probe's uncommitted
delta and a reconstructed out-of-fence delta — Grounds §3), `suite-par`
and `seam-bench` are the standing guards. Measured arms (Grounds §2/§3):
base `hooks` 18 / `agent_loop` 77 / `subagents` 44 / `subagent_box` 30;
the reference arm 19 / 84 / 49 / 30.

### AC1 — lane `loop`: the run-end drain (gate `loop-run-end-drain`)

A `send_next_turn` message queued while a run is in flight — during a
MODEL call, a TOOL call, and the SCHEDULED post-run compaction — is
delivered the moment that run ends as the OPENING of the next outer
round: exactly ONE further model request carries it as the trailing user
message (after the run's final answer when there is one), the §I47 path
records it (`:message_start`/`:message_end` with the `CustomMessage`,
`custom_type "subagent-notify"`, ONE `custom_message` session entry), the
model is called on it, the round is an outer round of the SAME run, and
the queue is empty afterwards. Two queued messages drain FIFO in ONE
round, each delivered exactly once, with a mid-run `wake` still returning
false; pi's precedence stands at run end (steering opens, follow-ups open
on an empty steering drain, the next-turn queue drains after the opening
through `add_user_message`). `Hooks#next_turn_pending?` is a pure peek
(drains nothing); `Loop#wake`'s `@in_run` guard is byte-held; a run
ending with nothing pending makes NO further request; the idle wake-open
path (I48 §5.3) is unchanged (the wake-wiring pins stay green). The
frozen leg names (eight) exist and run clean; the two files hold their
floors (`hooks` ≥ 19, `agent_loop` ≥ 84). RED at the base on the peek
grep and runs=0.

### AC2 — lane `manager`: an owned record never meets the reaper — the race closed (gate `manager-owned-settle`)

`reap_run`'s FIRST statement routes an owned record to `reconcile_run`
(never a reaper leg), and `sweep_home` does not hand it one at all.
Driven deterministically at the exited-not-yet-settled point, `box_sweep`
settles the owned run `completed` with `success: true` in `result.json`,
`outstanding?` false, the `subagent-notify` queued on the hooks (body
`Background task completed: **<agent>**` + preview, `display: false`), and
the string "stale-run reconciliation" in NO file of the run dir;
`sweep_home` alone leaves the owned record byte-identical. The NON-OWNED
path is verbatim (I78 Law 2/3): the repair text stays, and
`test/session_succession_test.rb` (≥ 10) + `test/subagents_health_test.rb`
(≥ 11) stay green UNTOUCHED (outside the fence — the scope gate holds
that). `subagents` ≥ 49 and `subagent_box` ≥ 30 hold their floors.
RED at the base on the `reap_run` up-front tripwire — and behind it both
legs fail on the fabricated failure.

### AC3 — lane `manager`: the watcher's event queue (gate `manager-watcher-queue`)

Readers are armed ONCE per running record (the same live task across
watcher passes), a record settling by another path (the stop ladder here)
leaves no live reader and a cleared slot, the first exit is settled while
a sibling still runs (a both-arms pin), and the watcher exits with the
last record and is re-armed by the next spawn. No `Thread.new` in the
manager; the per-pass `read_tasks` fan-out (the sequential sibling wait's
vehicle) is gone (tripwire); an `Async::Queue` is the watcher's park and
its comment says so (truthfulness tripwire). The settle survives the
watcher's own reactor completing (the I107 post-reactor seat,
Specification M8): `test/architect_loop_test.rb` runs its 38 pins clean
UNTOUCHED (the live legs hang at the reference arm — a RED there is the
lost-settle defect, never a flake). RED at the base on the
fan-out tripwire and the armed-once leg.

### AC4 — both lanes: the notify contract and the frozen surface (gate `notify-contract`)

`notify_completion` is byte-identical to the base `ba6db1f` (the body
lines, the error line when not completed, the preview, `Run dir:` /
`Session file:`, `display: state != "completed"`); the settle's
critical-section order is the JUDGE FIX's (notify, broadcast, pipe
close); `NOTIFY_CUSTOM_TYPE` is untouched; the body-pinning suite outside
both fences (`test/architect_loop_test.rb`, ≥ 38) stays green. GREEN at
the base by design — a both-arms regression guard; a RED here means a
lane moved the pi-carried contract.

### AC5 — both lanes: the frozen scope + the standing guards (gates `scope`, `suite-par`, `seam-bench`)

At a lane seat the delta vs `ba6db1f` (committed + uncommitted tracked +
untracked, the disposable `t<NN>cache/` scratch excluded) lies INSIDE
that lane's own fence — read from the frozen ```lanes block at run time,
per lane (the branch name selects the fence; any other seat judges the
union); the two fences are disjoint by construction. Standing: the full
parallel suite green and count-agnostic, the seam-bench sentinel. GREEN
at the base by design (guards).

**Judging notes (frozen).** Judge each lane against ITS CONTRACT, not
byte-against the probe (Grounds §3 — `tmp/i124/wt` is one valid shape,
never committed, tear down post-integration). The leg NAMES are the
contract (the gates filter by name); the bodies are the builder's, held
to the "must prove" column of the Specification's tables. A re-seated
e2e pin that scripted the stranded notify is sanctioned when the report
names it. Lane-seat reds on `suite-par` re-run cold at the canonical seat
before adjudicating. The OQs (Grounds) are ratified or overturned at
verdict.

```gates
- id: loop-run-end-drain
  ac: AC1
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC1 (lane loop, defect A) — the run-end drain: a nextTurn message
    # queued while a run is in flight opens the next outer round the moment
    # the run ends, with no prompt, no steering and no re-kick. The three
    # busy shapes (model call, tool call, the post-run compaction) each
    # prove the full §I47 delivery; FIFO + exactly-once + pi's
    # steering/follow-up precedence; the idle contract (nothing pending ->
    # no extra request). The @in_run guard in Loop#wake stays.
    # Base RED class: no peek (grep) and runs=0 on the name-filtered legs.
    fail() { echo "FAIL loop-run-end-drain: $1"; exit 1; }
    grep -q "return false if @in_run" lib/tart/agent/loop.rb || fail "the @in_run guard left Loop#wake (never two fibers driving one Loop)"
    grep -q "def next_turn_pending?" lib/tart/hooks.rb || fail "Hooks has no non-draining next-turn peek (base RED class)"
    grep -q "add_user_message drain instead" lib/tart/agent/loop.rb && fail "the wake doc still describes the dropped kick riding the next prompt's drain as design (truthfulness)"
    run_leg() {
      floor=$1; file=$2; filter=$3; label=$4
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$file" -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "$label: not a clean 0F/0E run"; fi
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor (base RED class: the legs do not exist)"
    }
    run_leg 1 test/hooks_test.rb "/test_next_turn_pending_is_a_pure_peek_that_drains_nothing/" "the pure-peek leg"
    run_leg 3 test/agent_loop_test.rb "/test_next_turn_queued_during_a_model_call_opens_the_run_end_round|test_next_turn_queued_during_a_tool_call_opens_the_run_end_round|test_next_turn_queued_during_the_post_run_compaction_opens_the_run_end_round/" "the three busy shapes"
    run_leg 4 test/agent_loop_test.rb "/test_next_turn_messages_queued_mid_run_drain_fifo_exactly_once|test_run_end_steering_opens_the_round_and_the_next_turn_queue_drains_after_it|test_run_end_follow_up_opens_the_round_and_the_next_turn_queue_drains_after_it|test_a_run_ending_with_nothing_pending_makes_no_extra_request/" "the FIFO / exactly-once / precedence / idle legs"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/hooks_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 19 ] || fail "the hooks pin set is not a clean >= 19-run hold (18 held + 1 new): runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/agent_loop_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 84 ] || fail "the agent_loop pin set is not a clean >= 84-run hold (77 held + 7 new): runs='$runs'"
    echo "LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once idle=no_request"
  expect:
    exit_code: 0
    stdout_match: LOOP_RUN_END_DRAIN_OK
- id: manager-owned-settle
  ac: AC2
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC2 (lane manager, defect B-root) — an OWNED record never
    # converges through the reaper: sweep_home skips owned records AND
    # reap_run refuses one up front (routes it to reconcile_run ->
    # settle_run -> notify_completion). The race closed deterministically:
    # box_sweep at the exited-not-yet-settled point settles
    # completed/success:true with the notify queued and NO "stale-run
    # reconciliation" text anywhere in the run dir. The NON-OWNED repair
    # text stays verbatim (I78 Law 2/3).
    # Base RED class: both legs fail (the sweep flips the owned run failed).
    fail() { echo "FAIL manager-owned-settle: $1"; exit 1; }
    grep -q "Marked run failed by stale-run reconciliation." lib/tart/subagents/manager.rb || fail "the NON-OWNED stale-run repair text moved (I78 Law 2/3: the reaper's legs stay verbatim)"
    ruby - <<'RUBY' || exit 1
    lines = File.readlines("lib/tart/subagents/manager.rb")
    i = lines.index { |l| l =~ /^\s*def reap_run\b/ } or abort "FAIL manager-owned-settle: no def reap_run"
    indent = lines[i][/^\s*/].length
    body = lines[(i + 1)...lines.length].take_while { |l| l !~ /^\s{#{indent}}end\b/ }
    first = body.find { |l| !l.strip.empty? && !l.strip.start_with?("#") } or abort "FAIL manager-owned-settle: reap_run has an empty body"
    (first =~ /record\[:owned\]/ && first =~ /reconcile_run/) or abort "FAIL manager-owned-settle: reap_run does not refuse an owned record UP FRONT (its first statement must route an owned record to reconcile_run)"
    puts "REAP_RUN_REFUSES_UP_FRONT first_statement=#{first.strip}"
    RUBY
    run_leg() {
      floor=$1; file=$2; filter=$3; label=$4
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$file" -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "$label: not a clean 0F/0E run"; fi
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor (base RED class: the legs do not exist)"
    }
    run_leg 2 test/subagents_test.rb "/test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies|test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it/" "the owned-record refusal legs"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 49 ] || fail "the subagents pin set is not a clean >= 49-run hold (44 held + 5 new): runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagent_box_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 30 ] || fail "the subagent_box pin set is not a clean >= 30-run hold: runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/session_succession_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 10 ] || fail "the session_succession pins (I78/I98/I99/I101, untouched) are not a clean >= 10-run hold: runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_health_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 11 ] || fail "the subagents_health pins (untouched) are not a clean >= 11-run hold: runs='$runs'"
    echo "MANAGER_OWNED_SETTLE_OK sweep=skips_owned reap_run=refuses_up_front race=settles_completed_and_notifies stale_run_text=non_owned_only"
  expect:
    exit_code: 0
    stdout_match: MANAGER_OWNED_SETTLE_OK
- id: manager-watcher-queue
  ac: AC3
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC3 (lane manager, defect B-window) — the watcher's exit wait is
    # an event queue: readers armed ONCE per running record (tracked on the
    # record), the first EOF handled at once regardless of sibling pipes,
    # no reader leaking past a settle by another path, the watcher's
    # exit/re-arm lifecycle intact, no Thread.new (the reactor law).
    # Base RED class: the read_tasks fan-out (the sequential sibling wait's
    # vehicle) survives; the armed-once leg cannot exist.
    fail() { echo "FAIL manager-watcher-queue: $1"; exit 1; }
    [ "$(grep -c "Thread.new" lib/tart/subagents/manager.rb)" = "0" ] || fail "Thread.new in the manager (the watcher stays on the reactor)"
    [ "$(grep -c "read_tasks" lib/tart/subagents/manager.rb)" = "0" ] || fail "the per-pass read_tasks fan-out survives (the sequential sibling wait's vehicle — tripwire)"
    grep -q "Async::Queue.new" lib/tart/subagents/manager.rb || fail "the watcher has no event queue (Async::Queue — the bash tool's house idiom)"
    grep -qi "event queue" lib/tart/subagents/manager.rb || fail "the watcher comment does not describe the event-queue park (truthfulness)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_test.rb -n "/test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path|test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs|test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "the watcher legs (armed once / first exit / lifecycle): not a clean 0F/0E run"; fi
    [ "$runs" -ge 3 ] || fail "the watcher legs: runs=$runs want >= 3 (base RED class: the armed-once leg does not exist)"
    echo "MANAGER_WATCHER_QUEUE_OK readers=armed_once no_leak=true first_eof=at_once no_thread_new=0 no_sequential_sibling_wait=0"
  expect:
    exit_code: 0
    stdout_match: MANAGER_WATCHER_QUEUE_OK
- id: notify-contract
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I124 AC4 (both lanes, C1/C2) — the notify contract is byte-identical
    # (BRIEF §8): notify_completion is byte-for-byte the base's (the body
    # lines, the error line, the preview, display: state != "completed"),
    # the settle's critical-section order is the JUDGE FIX's (notify, then
    # the broadcast, then the pipe close), the custom type is untouched,
    # and the body-pinning suite OUTSIDE both fences stays green.
    # A both-arms REGRESSION GUARD: GREEN at the base by design.
    fail() { echo "FAIL notify-contract: $1"; exit 1; }
    grep -q 'NOTIFY_CUSTOM_TYPE = "subagent-notify"' lib/tart/subagents.rb || fail "the notify custom type moved (lib/tart/subagents.rb — outside both fences)"
    ruby - <<'RUBY' || exit 1
    path = "lib/tart/subagents/manager.rb"
    now = File.readlines(path)
    base = IO.popen(["git", "show", "ba6db1f:#{path}"], &:read).lines
    abort "FAIL notify-contract: the base #{path} is unreadable at ba6db1f" if base.empty?
    grab = lambda do |lines, name|
      i = lines.index { |l| l.match?(/^\s*def #{Regexp.escape(name)}\b/) } or abort "FAIL notify-contract: no def #{name}"
      indent = lines[i][/^\s*/].length
      j = ((i + 1)...lines.length).find { |k| lines[k].match?(/^\s{#{indent}}end\b/) } or abort "FAIL notify-contract: no end for #{name}"
      lines[i..j]
    end
    if grab.call(now, "notify_completion").join != grab.call(base, "notify_completion").join
      abort "FAIL notify-contract: notify_completion is not byte-identical to ba6db1f (the body lines and the display flag are the pi-carried contract, BRIEF §8)"
    end
    settle = grab.call(now, "settle_run").reject { |l| l.strip.start_with?("#") }.join
    order = ["notify_completion(record)", "signal_state_change", "close_exit_pipe(record)"].map do |needle|
      settle.index(needle) or abort "FAIL notify-contract: settle_run lost `#{needle}` (the JUDGE FIX: the notify queues inside the settle's critical section, before the broadcast and the pipe close)"
    end
    abort "FAIL notify-contract: the settle_run order moved (notify must precede the broadcast and the close)" unless order == order.sort
    puts "NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close"
    RUBY
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 38 ] || fail "the body-pinning architect_loop pins (outside both fences) are not a clean >= 38-run hold: runs='$runs'"
    echo "NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix"
  expect:
    exit_code: 0
    stdout_match: NOTIFY_CONTRACT_OK
- id: scope
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I124 AC5 — scope, GENERATED from the frozen ```lanes block of the
    # arch file (the I32 carry-in: the lanes block is the source of truth —
    # nothing here re-lists a fence by hand). The seat's lane is read off
    # the branch name (lane/*-loop / lane/*-manager); any other seat (the
    # rehearsal base, the integration checkout) judges the UNION. The delta
    # vs ba6db1f = committed + uncommitted tracked (renames split, deletes
    # counted) + untracked files, the disposable t<NN>cache/ scratch
    # excluded; every path must be inside the selected fence.
    # A GUARD: GREEN at the base by construction (the tree is clean); its
    # arms were exercised by hand against the probe's uncommitted delta and
    # a reconstructed out-of-fence delta (Grounds §3).
    fail() { echo "FAIL scope: $1"; exit 1; }
    ARCH=/Users/eric/architect/spaces/20261009-pi-port/architecture/I124-subagent-notify-delivery.md
    BASE=ba6db1f
    br=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)
    case "$br" in lane/*-loop) lane=loop ;; lane/*-manager) lane=manager ;; *) lane= ;; esac
    fences=$(mktemp /tmp/t124fence.XXXXXX)
    ruby -ryaml - "$ARCH" > "$fences" <<'RUBY' || { rm -f "$fences"; fail "the frozen lanes block did not parse"; }
    text = File.read(ARGV[0])
    block = text[/^```lanes\n(.*?)^```/m, 1] or abort "no lanes block in the arch file"
    lanes = YAML.safe_load(block)
    abort "the lanes block is not a list of lanes" unless lanes.is_a?(Array) && lanes.size >= 2
    seen = {}
    lanes.each do |l|
      paths = l["touch"] or abort "lane #{l["name"]} declares no touch set"
      paths.each do |p|
        abort "the touch sets overlap on #{p} (the lane-separation law)" if seen[p]
        seen[p] = true
      end
      puts "FENCE_#{l["name"].upcase}='#{paths.join(" ")}'"
    end
    puts "FENCE_UNION='#{seen.keys.join(" ")}'"
    RUBY
    . "$fences"; rm -f "$fences"
    case "$lane" in
      loop) fence="$FENCE_LOOP" ;;
      manager) fence="$FENCE_MANAGER" ;;
      *) fence="$FENCE_UNION" ;;
    esac
    [ -n "$fence" ] || fail "no fence resolved for lane '${lane}'"
    delta=$(git diff --name-only --no-renames "$BASE" -- .; git status --porcelain -uall | grep '^??' | cut -c4-)
    outside=""
    n=0
    for f in $delta; do
      case "$f" in t[0-9]*cache/*) continue ;; esac
      n=$((n + 1))
      found=0
      for t in $fence; do [ "$f" = "$t" ] && found=1; done
      [ "$found" = 1 ] || outside="$outside $f"
    done
    [ -z "$outside" ] || fail "delta outside the lane '${lane:-union}' fence:$outside"
    echo "SCOPE_OK lane=${lane:-union} delta_files=$n fences=generated_from_lanes_block overlap=none"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC5 (carried) — carried from I123's frozen fence byte-for-byte apart from the
    # era swap (t123cache -> t124cache), the arm label and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t124cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T124_CACHE:-$PWD/t124cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
    if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
      echo "CACHE_HIT key=$ck_k"
      pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
    else
      echo "CACHE_MISS key=$ck_k"
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
      pec=$?
      echo "$pec" > "$ck_e"
      pout=$(cat "$ck_t")
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=subagent-notify-delivery runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: seam-bench
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # ARCHITECT.md's per-repo verification gate, second leg: the seam bench.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL seam-bench: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | tail -1 | grep -q '^SEAM_BENCH_OK' || { echo "FAIL seam-bench: no SEAM_BENCH_OK"; exit 1; }
    echo "SEAM_BENCH_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SEAM_BENCH_SENTINEL
```

## Builder Prompt

### loop

# I124 subagent-notify-delivery — lane `loop` (repo tart)

You are the builder for ONE lane of iteration `subagent-notify-delivery`: lane `loop` — the
run-end drain (defect A of the finding). Today `Hooks#send_next_turn` queues a
message that is only drained by the next user/steering message, and `Loop#wake`
no-ops while a run is in flight — so a subagent completion that lands while the
parent runs a tool, a model call, or the post-run compaction strands its
notification until a human types. You make the END of the in-flight run deliver
it: a pure peek on the hooks queue, a third source in `run_loop`'s exit check,
and the existing drain path as the next round's opening. `lib/tart/agent/loop.rb`
and `lib/tart/hooks.rb` are your two lib files; `Loop#wake`'s `@in_run` guard
STAYS byte-for-byte. The OTHER lane of this iteration (`manager`) fixes the
reaper and the watcher in `lib/tart/subagents/manager.rb` — its three files are
NOT yours. Your lane worktree is cut at `main` @ `ba6db1f`; your deliverable is
the WORKING-TREE state of that worktree. No new gem, no `Gemfile*` change, no
timer, no poll, no `agent_end` re-kick. The observable notify contract
(`custom_message` entry, `custom_type "subagent-notify"`, body, display flag)
is byte-held — it lives in files that are not yours. NO PUSH — the owner lands.

## The operating rules (the lane-prompt template — verbatim)

Execute the architect spec below. Operating rules:

PHASE 0 — Before any code: reply with your plan and EVERY disagreement you have
with this spec, with reasons, citing real files in this repo. Silent compliance
is a failure. Silent scope additions are a failure. If you have no
disagreements, state what you checked before concluding the spec is sound.
Verify the named APIs/formats/versions against the live dependencies before
planning around them.

PHASE 1 — Treat the shared contracts (schemas/interfaces) named in the spec,
and the repo's existing public interfaces, as FROZEN: do not change them —
other lanes depend on them. You have no access to the space's architecture/
directory; the architect owns it. The ACCEPTANCE CRITERIA below are frozen —
verify your work against them; never weaken or work around them. If an AC's
letter can only be satisfied by making the artifact worse than the property the
AC asserts, build the right thing and raise the conflict in your report — name
the AC, the conflict, and the evidence. This is not permission to skip work or
weaken a criterion: the conflict is reported, never silently resolved.

PHASE 2 — Build YOUR LANE ONLY: exactly the files listed in BOUNDARIES. You
are one of several parallel lane agents working in isolated worktrees; files
outside your lane belong to other agents — touching them fails your lane.
No placeholder implementations — search the codebase before implementing;
full implementations only. Write IDIOMATIC, house-consistent code: read the
neighbouring code and match its conventions (naming, guards, predicates,
error/persistence idioms, the language's expressive collection/enumerable
forms); well-factored and DRY-ish; terse but clear; pragmatic, not clever — the
smallest change that does the job, no abstraction it doesn't need. Consistency
with the surrounding code is part of correctness here: a change that works but
fights the house style (or introduces an inconsistency a careful reader of this
repo would never write) is not done. Tests stay simple and terse, exercising
public behavior, no mock/stub of the class under test. Verify your work by
running the acceptance criteria's gate commands and record the verbatim output. Do NOT commit and do NOT run any
git write command (commit/add/branch/reset/checkout) — the architect commits
and merges after verification, and verifies you made no commits. Do NOT delete
lock files or escalate privileges if a command fails; record the exact error
and continue. Do NOT use `run_in_background` (or shell `&`) for your own work —
this process terminates when you end your turn and reaps its own children, so
backgrounded work is SIGTERMed and its output lost while the run still exits
0; run long commands serially in the foreground instead. Give every
potentially long command an explicit timeout; if a
runtime will not start unattended (interactive prompt, server with no timeout),
record the exact failure in your report and route around it — never busy-wait
or retry in a loop. The one sanctioned exception is a deliberate wait on a
detached process this lane itself launched: end that phase at
`STATUS: SWEEP_RUNNING` (pid + run dir) per `### Long-running sweep` in
dispatch.md, instead of polling for it to finish — this clause still forbids
retry loops and sitting on an unattended runtime with no timeout. When done, write your report to the scratch file given to
you, build/<id>-<lane>/report.md (an absolute path outside your worktree),
with RAW results only — tables, numbers, command output — no interpretation, no
"promising". Every status claim must be backed by a command result from this
run. Keep the report compact — tables and numbers, not prose. Do not title the
report — the architect's tooling supplies the `### <lane>` heading when it
transcribes; keep any headings inside the report at `###` or deeper. End it with
exactly one status line: STATUS: COMPLETE | COMPLETE_WITH_CONCERNS (list them)
| BLOCKED (exact blocker + what you tried). Verdicts belong to the architect
and the human. Persist until your lane is fully handled end-to-end; do not stop
at analysis or partial fixes.

Your scratch report path (the template's "scratch file given to you"):
`/Users/eric/architect/spaces/20261009-pi-port/build/I124-subagent-notify-delivery-loop/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/checkout/branch/reset/…). `git status`, `git diff`, `git log`,
  `git show` are allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never commit — the CLI owns commits. NEVER modify
  `repos/pi`, `build/pi-oracle-*`, `repos/fast-llm`, `repos/pi-extensions`, the space's files, or any remote. **NO PUSH** — the owner lands.
- **No test deleted or weakened; no assertion relaxed.** The held pins pass UN-WEAKENED at your arm (the floors below assert it).
- **The leg NAMES are the contract**: the gates filter tests by name (the tables in the Specification). Write those exact names; the bodies
  are yours and must prove the "must prove" column, every line of it.
- **The fences are disjoint**: lane `loop` may write ONLY the files under "May touch" below. At your seat the OTHER lane's gate is RED by
  construction (its legs do not exist there) — not yours to satisfy, never a reason to touch its files.
- **No observable deviation** is expected (BRIEF §8): the notify's wire/session shape is byte-identical. If you find one, STOP and report it
  in PHASE 0 — never edit anything outside your fence to accommodate it.
- Cold and deterministic tests only: gate on the mock server's request count / real process state, never on sleeps for synchronisation.

## May touch (the frozen 6-path set of lane `loop` — exactly; `architect verify` and the `scope` gate enforce it)

- `lib/tart/agent/loop.rb`
- `lib/tart/hooks.rb`
- `test/agent_loop_test.rb`
- `test/hooks_test.rb`
- `test/subagents_wake_wiring_test.rb`
- `test/subagents_e2e_test.rb`

## Must NOT touch (byte-identical to `ba6db1f`)

Lane `manager`'s fence (3 paths — the other builder's files):

- `lib/tart/subagents/manager.rb`
- `test/subagents_test.rb`
- `test/subagent_box_test.rb`

The named exclusions: `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/wake_bridge.rb`, `lib/tart/subagents.rb`,
`lib/tart/tools/subagent.rb`, `lib/tart/architect_loop.rb`, `lib/tart/tools/architect_loop.rb`, `lib/tart/tools/architect_compact.rb`,
`lib/tart/render/chat.rb` (the 5 s sweep cadence stays), `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`,
`lib/tart/tools/find.rb`, `lib/tart/wake.rb` (reused as-is), `Gemfile*`, `bench/**`, `CHANGELOG.md`, and every test file not in your
fence (notably `test/architect_loop_test.rb`, `test/session_succession_test.rb`, `test/subagents_health_test.rb`, `test/loop_test.rb`).
The `scope` gate fails on ANY path outside your fence — this list names the tempting ones.

## Measured spec-time facts (the base `ba6db1f`; a pre-verified reference arm exists — match the contract, defend every line)

- Base `main` @ `ba6db1f` cold counts (`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`):
  `hooks` **18 runs / 45 assertions**; `agent_loop` **77 / 390**; `subagents_wake_wiring` **6 / 155**;
  `subagents_e2e` **12 / 264**; `loop` 15 / 28; `architect_loop` 38 / 541 (outside your fence — must stay green UNTOUCHED).
  All 0F/0E.
- Measured seams (line numbers at `ba6db1f`): `agent/loop.rb` — `wake` :253 (`return false if @in_run` :254; the emptiness check
  DRAINS the hooks queue and re-queues it — a transient empty window), `run_loop` :471 (the `@wake_opening` drain arm :500-501; the exit
  check :511-512 `break if held.empty?`), `request_manual_compaction` :444, the post-run compaction call :555 (inside the run),
  `add_user_message` :939 (the only drain caller today), `drain_next_turn_messages` :958; `hooks.rb` — `@next_turn = []` :41 (a
  same-reactor Array since I107, NO mutex), `send_next_turn` :114-118, `pending_next_turn` :121-125 (the only DRAIN). There is no
  non-draining peek at the base.
- A pre-verified reference arm exists (never shown to you; the architect's rehearsal scratch): `hooks` 19 / 50, `agent_loop` 84 / 469,
  0F/0E — so the contract is satisfiable inside your fence with the frozen leg names. Judge yourself against the CONTRACT, not against it.
- The mock LLM server (`test/support/mock_llm_server.rb`) serves `match:` entries by request content; when nothing matches an
  exhausted script it answers an EMPTY assistant message. An unexpected extra round therefore shows up as an empty answer, not an error —
  script the run-end round's response explicitly in your new legs (the three busy shapes need `slow_stream`, a sleeping tool, and a
  `request_manual_compaction` + slow summarization respectively).

## Hazards (read first)

- (1) `test/subagents_e2e_test.rb` may carry pins that scripted the STRANDED notify (no request after the run while a notify sat queued) —
  that is the defect's own footprint. Re-seat such a pin to the delivered behavior and SAY SO in the report (which pin, why); never delete or
  weaken one. Its 12 pins stay green.
- (2) The I48 wake-wiring pins (`test/subagents_wake_wiring_test.rb`, 6 runs) stay green — the idle wake-open path is BEHAVIOR-UNCHANGED
  (notify → `wake` → `run(nil)` with `@wake_opening`). Replacing `wake`'s drain-then-restore emptiness check with the pure peek is sanctioned
  (it removes a transient empty window); the `@in_run` guard is not.
- (3) `run(nil)` on an empty queue (the raced-empty arm) makes NO model call. A run ending with nothing pending makes NO further request.
- (4) In the I48/I95 harnesses `wake` runs on another thread's reactor than `run` (the wake kernel); `@in_run` is read across threads by the
  harness's design — add no thread-safety machinery, change no event vocabulary (`agent_start`/`agent_end`/`:turn_start`/`:turn_end` counts
  must stay: the run-end round is an OUTER round of the same run).
- (5) The playbook re-send (`lib/tart/architect_loop.rb`, `hooks.on(:compaction)` → `send_next_turn`) and memory's `send_next_turn` ride your
  drain too — that is A5, not a bug. `test/architect_loop_test.rb` (38 pins) must stay green UNTOUCHED at your seat; a change there is a
  PHASE 0 report, never an edit.

## Verification (exact — run from your lane worktree)

- Your pins (the `loop-run-end-drain` gate legs): `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/hooks_test.rb`
  → a clean **≥ 19** runs (18 held + 1 new); `… test/agent_loop_test.rb` → a clean **≥ 84** (77 held + 7 new); the name filters in the gates
  below → 1 / 3 / 4 runs clean. Also quote `… test/subagents_wake_wiring_test.rb` (≥ 6), `… test/subagents_e2e_test.rb` (≥ 12) and
  `… test/architect_loop_test.rb` (≥ 38, untouched).
- Full suite: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`;
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N` + wall ≤ 150 s (the count is a FINDING).
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## Rulings you inherit (do not re-litigate; PHASE 0 may still flag conflicts)

- OQ-1: the peek's name is frozen as `Hooks#next_turn_pending?` (the ENTRY allowed any name; gate `loop-run-end-drain` greps this one).
- OQ-2: "the first EOF is handled at once regardless of sibling pipes" is proven by the armed-once/no-leak leg plus the structural tripwires,
  not by a latency assertion (a single-run latency bound cannot discriminate the base deterministically — the base's sequential wait only
  delays ≤ `POLL_INTERVAL`). Do not add timing thresholds.
- OQ-4 (lane `manager`): the reference arm's lost-settle in the post-reactor seat is the defect you must NOT inherit (M8). The fence stands
  as frozen; if you conclude the fix needs a file outside it, report BLOCKED with the evidence — the judge rules on a bounds override, never
  the builder.
- A re-seated e2e pin that scripted the stranded notify is sanctioned when the report names it (which pin, why).
- Standing laws: no push, no commits, no test weakening, byte-carried strings, lanes never touch each other's files. Judge-time: each lane is
  judged against ITS contract, never byte-against any reference arm; a lane-seat red on `suite-par` is re-run cold at the canonical seat.

## The frozen Specification (verbatim from the arch file)

## Objective

Land the two independent harness fixes from the finding as ONE iteration on `main` @ `ba6db1f`, in two lanes with disjoint fences. **(A, lane `loop`)** a `send_next_turn` message queued while a run is in flight — a subagent completion during a tool call, a model call, or the post-run compaction — is delivered as the OPENING of the next outer round the moment the in-flight run ends, with no human message and no re-kick machinery. **(B, lane `manager`)** an OWNED run never converges through the reaper: the box sweep can no longer fabricate a silent "stale-run reconciliation" failure for a child that finished its work, and the watcher handles the first exit-pipe EOF at once regardless of sibling pipes. Both are MECHANISM changes sanctioned by BRIEF §5.1 (signal delivery / process spawn-reap); the OBSERVABLE notify contract is byte-held under BRIEF §8 (AC4). Zero observable deviation is expected — nothing to itemize in the parity table.

## Base, lanes, and driver notes (exact)

- Base `main` @ `ba6db1f`. Integrate `--into project/subagent-notify-delivery`. **NO PUSH** — the owner lands. Builders never commit.
- TWO lanes, repo tart, fences DISJOINT — the ```lanes block below is the single source of truth (gate `scope` is GENERATED from it; nothing in this file re-lists it by hand):

```lanes
  - name: loop
    repo: tart
    touch:
      - lib/tart/agent/loop.rb
      - lib/tart/hooks.rb
      - test/agent_loop_test.rb
      - test/hooks_test.rb
      - test/subagents_wake_wiring_test.rb
      - test/subagents_e2e_test.rb
  - name: manager
    repo: tart
    touch:
      - lib/tart/subagents/manager.rb
      - test/subagents_test.rb
      - test/subagent_box_test.rb
```

- Neither lane reads-writes the other's files. At a lane seat the OTHER lane's gate is RED by construction (its legs do not exist there) — not yours to satisfy, never a reason to touch its files.
- Routing pins (the plan): builder `zai/glm-5.3-flash:high` for both lanes; effort high at dispatch.
- Verification gate (exact): `bundle exec rake` is replaced by the PARALLEL-ONLY suite (the standing prefix below), plus the seam bench. Per-file cold: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb`.

## Lane `loop` — the run-end drain (defect A)

**L1. The non-draining peek — `lib/tart/hooks.rb`.** Add `Hooks#next_turn_pending?` (the frozen name — OQ-1): true iff the nextTurn queue is non-empty. A PURE READ: drains nothing, appends nothing, emits nothing, adds no lock and no scheduler-visible suspension. Fact: the queue is a same-reactor Array since I107 (`@next_turn`, `hooks.rb:41`) with no mutex at the base — there is nothing to take; do not add one. `pending_next_turn` (`:121-125`) stays the only drain. `send_next_turn` (`:114-118`) is unchanged.

**L2. The run-end drain — `lib/tart/agent/loop.rb#run_loop` (`:471-513`).** The outer loop's exit check (`:511-512`) consults the peek as a THIRD source beside steering and follow-ups: `held.empty?` no longer ends the run while a nextTurn message is pending. On the next outer iteration, when nothing was added by the prompt/steering/follow-up arms, the pending next-turn queue IS the round's opening — drained through the EXISTING `drain_next_turn_messages` (`:958`, the §I47 path: `custom_message` session entry, `:message_start`/`:message_end` carrying `Hooks::CustomMessage`) exactly as the `@wake_opening` arm already does at `:500-501`; if the queue raced empty between the check and the drain → break with NO model call.

**L3. Precedence and exactly-once (pi's, unchanged).** A prompt opens the run; else steering opens the round (held follow-ups ride after it, arrival order); else follow-ups open on the empty steering drain — and in every one of those arms the next-turn queue drains AFTER the opening through the existing `add_user_message` path (`:939-948`), which calls the drain per added message. FIFO across all arms. Exactly once: the queue has ONE drain family (`drain_next_turn_messages`, reached from `add_user_message` or the opening arm) and is never re-queued — nothing is duplicated, nothing dropped, whether or not the completion kick's fiber got to run.

**L4. `Loop#wake` (`:253-272`) — the guard stays, the emptiness check becomes the peek.** `return false if @in_run` (`:254`) STAYS byte-for-byte — never two fibers driving one Loop. Replace the drain-then-restore emptiness check (`pending = @hooks.pending_next_turn` … `reverse_each { send_next_turn(**item) }`) with the pure peek: nothing pending (next-turn AND queued messages AND the steer inbox) → return false; else `@wake_opening = true; run(nil)`. The idle wake-open path (I48 §5.3) is BEHAVIOR-UNCHANGED. No `agent_end` hook, no re-kick, no timer, no poll: an idle session with nothing pending makes no model call and spins nothing (A2).

**L5. Doc truthfulness (house style: comments cite the pi/async source they mirror, line numbers verified against the space's pi oracle checkout).** The `running?` and `wake` comments no longer describe the dropped kick riding the next prompt's drain as design (the sentence ending "add_user_message drain instead" is gone); they describe the run-end delivery. Comments only — no behavior rides on this item.

**L6. The pins — the FROZEN LEG NAMES (gate `loop-run-end-drain` filters by name; bodies are yours, every assertion below is required):**

| file | leg name (exact) | must prove |
|---|---|---|
| `test/hooks_test.rb` | `test_next_turn_pending_is_a_pure_peek_that_drains_nothing` | false on empty; true after a queue; still true after a second; the drain returns BOTH in FIFO order (the peek drained nothing); false after the drain |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_model_call_opens_the_run_end_round` | the model call is in flight (`running?` asserted) when `send_next_turn` lands; the run's final answer lands; exactly ONE further request carries the notify as its trailing user message AFTER that answer; the model answers it; `:message_start`/`:message_end` with a `role == :custom` message, `custom_type "subagent-notify"`; ONE `custom_message` session entry; ONE `agent_start`/`agent_end` (the notify round is an outer round of the SAME run); the queue is empty after |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_tool_call_opens_the_run_end_round` | the same contract with a tool call in flight (a bash-shaped tool) when the notify lands |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_the_post_run_compaction_opens_the_run_end_round` | `request_manual_compaction` scheduled; the notify lands while the summarization request is in flight (`running?` asserted; a `:compaction` event observed); the notify round rides the COMPACTED history (the summary is in its request) and opens AFTER the compaction — the 28-minute shape |
| `test/agent_loop_test.rb` | `test_next_turn_messages_queued_mid_run_drain_fifo_exactly_once` | two notifies queued mid-run both open ONE round in arrival order; a `wake` landing mid-run still returns false and changes nothing; one `custom_message` session entry per message, nothing left queued |
| `test/agent_loop_test.rb` | `test_run_end_steering_opens_the_round_and_the_next_turn_queue_drains_after_it` | a steering message at run end opens the round; the notify follows it through the `add_user_message` path (both-arms pin — it holds at the base too) |
| `test/agent_loop_test.rb` | `test_run_end_follow_up_opens_the_round_and_the_next_turn_queue_drains_after_it` | the follow-up arm of the same precedence (both-arms pin) |
| `test/agent_loop_test.rb` | `test_a_run_ending_with_nothing_pending_makes_no_extra_request` | the peek is false before and after; no further request arrives after the run (a short settle window); the run is not left `running?` |

Cold and deterministic: gate on the mock server's request count, never on sleeps for synchronisation; every `Hooks` in the new legs is a real `Hooks` holding the event sink and a real `Agent::Session::Recorder` (the session entry is asserted from the file, not from memory).

**Hazards (read first).** (1) `test/subagents_e2e_test.rb` may carry pins that scripted the STRANDED notify (no request after the run while a notify sat queued) — that is the defect's own footprint: re-seat such a pin to the delivered behavior and SAY SO in the report (which pin, why); never delete or weaken one. (2) The I48 wake-wiring pins (`test/subagents_wake_wiring_test.rb`, 6 runs) must stay green — the idle path is unchanged. (3) `run(nil)` without `@wake_opening` must still make no model call on an empty queue (the raced-empty arm). (4) Do not touch `lib/tart/wake.rb`, `lib/tart/subagents/**`, `lib/tart/tools/bash.rb`, `lib/tart/render/chat.rb`.

## Lane `manager` — owned records never meet the reaper; the watcher's event queue (defect B)

**M1. `sweep_home` (`:1236-1256`) skips owned records.** The reap call is guarded: `reap_run(record) if record && !record[:owned]`. The fleet read leaves an owned record to the watcher / `reconcile_run` → `settle_run` → `notify_completion`.

**M2. `reap_run` (`:1271-1290`) refuses an owned record UP FRONT.** The FIRST statement of its body — before the terminal check and before any leg — routes an owned record to `reconcile_run` (the owned path). Legs (a)–(d), `adopt_terminal_disk`, `reap_dead_repair` and its text "Marked run failed by stale-run reconciliation." stay VERBATIM for NON-OWNED records (I78 Law 2/3) — now unreachable for a run this process spawned. `reconcile_run`'s own `return reap_run(record) unless record[:owned]` (`:1048`) is its mirror; the two never recurse for one ownership value.

**M3. The watcher's exit wait is an EVENT QUEUE (async 2.46.0 `lib/async/queue.rb`; the house idiom `tools/bash.rb:286-295` + the I103 `@ready` park).** `ensure_watcher` (`:1080-1086`) creates one `Async::Queue` per watcher instance and stays a transient child of `Async::Task.current`. ONE transient reader task per RUNNING record (`Async::Task.current.async(transient: true)`), ARMED ONCE and tracked on the record (re-arming returns early while the reader is alive — never per pass), parks on the exit pipe's `readpartial(1)` (rescuing `EOFError`/`Errno::EIO`/`IOError`) and pushes the record into the queue at the child's death EOF. The watcher parks on `exits.pop(timeout: POLL_INTERVAL)` — the FIRST EOF is handled at once regardless of sibling pipes still open; the per-pass re-scan after the pop keeps today's cadence and content (the settle pass, `enforce_deadline` both-sides T2, the supervisor channel `poll_once`). `close_exit_pipe` (`:1065`) stops the record's reader FIRST, then closes the pipe — a record settling by any other path (deadline backstop, stop ladder, the reconcile pass, shutdown) leaves no parked reader, and the watcher skips terminal records. The watcher still exits when no record is running and `ensure_watcher` still restarts it on spawn. `POLL_INTERVAL = 0.25` (`:71`) keeps ONLY its role as the sweep-cadence / deadline-backstop bound (the pop timeout). **No `Thread.new` — the watcher stays on the reactor.** The sequential per-sibling waits under one shared timeout (`:1117`) are gone.

**M4. `disk_find` (`:1441-1466`) — return-existing behavior FROZEN.** The fix is at the reap call sites, never the lookup. The only sanctioned delta inside it is initializing the new reader slot on the record it synthesizes (as on the spawn record at `:284`); nil-tolerant reads make even that optional.

**M5. Doc truthfulness (house style: cite the async source mirrored).** `watch_loop`'s comment no longer describes sibling read tasks / sequential waits as design — it describes the event queue, the once-per-record reader, the pop timeout as cadence; `sweep_home`'s and `kick_wake`'s comments describe the new behavior (the kick is only the idle session's door). Comments only.

**M6. Unchanged in behavior (B4 — existing pins stay green un-weakened):** `enforce_deadline` (both-sides T2), the stop ladder (owned-only, `:495-497`), `poll_once` every pass, the print-mode `drain`/`reconcile_outstanding` settlement path, `box_sweep`'s "did any box-observable fact change" contract, `settle_run` and `notify_completion` (byte-held — AC4).

**M7. The pins — the FROZEN LEG NAMES in `test/subagents_test.rb` (gate `manager-owned-settle` / `manager-watcher-queue` filter by name; bodies are yours, every assertion below is required):**

| leg name (exact) | must prove |
|---|---|
| `test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies` | an owned async record; the runner has EXITED and nothing has settled it (still `:running`, no `result.json` — the race window, driven deterministically: the bare seat where `ensure_watcher` arms nothing, or the watcher's re-scan held back); `box_sweep` runs HERE; the record settles `completed`; `status.json` state `completed`; `result.json` `success: true`; `outstanding?` false; a `subagent-notify` queued on the hooks whose body starts `Background task completed: **<agent>**` and carries the output preview, `display: false`; NO file in the run dir contains "stale-run reconciliation" |
| `test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it` | `sweep_home` alone leaves an owned running record byte-identical (`status.json` before == after, state `:running`, nothing queued); a DIRECT `reap_run(record)` on it converges through the owned path: `completed`, `success: true`, no stale-run text in `result.json`/`status.json`, the notify queued |
| `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path` | on the reactor (`Sync do … end`): the watcher arms the record's reader; across several `POLL_INTERVAL` passes it is the SAME live task (not re-armed); the record settles by the STOP LADDER (`stop(id:)` — not the watcher's re-scan); afterwards the reader slot is cleared and the task is not alive |
| `test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs` | the slow sibling spawned FIRST, the fast child second; the fast child settles `completed` while the sibling is still `:running` and its pid alive; then the sibling settles; exactly two notifies (both-arms pin — it holds at the base too; the discriminating legs are the armed-once leg and the tripwires) |
| `test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn` | the watcher task exits once no record is running (bounded await); the next spawn arms a NEW live watcher task |

Cold and deterministic; `Process.detach(pid).join` (ECHILD/ESRCH tolerated) is the house way to wait for a child's death AND reap. `test/subagent_box_test.rb` (in the fence) may gain a pin that `box_sweep` over an owned exited-not-settled record still reports a box-observable change — optional; its 30 existing pins stay green.

**M8. The settle must survive the watcher's own reactor (the I107 post-reactor seat — the reference arm FAILS this; do not inherit its lifecycle).** Measured this session: in the I95/I123 live harness (`test/architect_loop_test.rb`, OUTSIDE the fence, must stay green UNTOUCHED) `spawn_run` runs on the driver run's own reactor — a background thread's `Async do |root| root.async { agent.run }.wait end` — which COMPLETES when the run ends and takes its transient tasks with it. At the base the watcher's pass settles the child inside that pass (`settle_run` on the watcher fiber, TracePoint-verified); at the reference arm the watcher makes exactly one pass, arms one reader, and is never resumed — the child exits after finishing its work and NOTHING settles it (`status.json` stays `running`, no `result.json`, no notify; three live legs hang). The properties the lane owes: (i) once the exit pipe EOFs, the settle must not depend on a further scheduling hop that a completing host reactor can drop — the record is settled by the pass that observes the exit; (ii) a reader left behind by a completed reactor must never block a later `ensure_watcher` on a live reactor from re-arming and settling exited records (a dead reactor's task is not "alive" for re-arm purposes); (iii) the print-mode `drain` / `reconcile_outstanding` path stays the bare-tail settler (B4). Prove it with the two harness facts above plus your own leg under the frozen name `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path`.

**Hazards (read first).** (1) Do NOT make the reaper notify (an adopter never speaks for a run it did not spawn) and do NOT change `disk_find`'s lookup. (2) A reader that fires for a record the re-scan leaves `:running` would re-arm on the next pass — the base's per-pass reads behaved the same; introduce no new spin and add no sleep to paper over it. (3) The stop ladder / deadline / shutdown paths must leave no reader task alive (`close_exit_pipe` is the single funnel — keep it so). (4) `test/session_succession_test.rb` and `test/subagents_health_test.rb` are READ-ONLY proofs (outside the fence): run them, never edit them. (5) M8: `test/architect_loop_test.rb` (38 runs cold at the base, ~3 s — the live legs spawn real children) is your regression proof for the post-reactor seat; run it cold after every watcher change and quote the run line; a leg that never returns is the reference arm's failure mode, not a flake. (6) Do not edit `lib/` to trace — use `TracePoint` from a `-r` script if you need to see the watcher.

## Both lanes — the frozen invariants

- **C1 (BRIEF §8) — the notify contract is byte-identical.** `notify_completion` (`manager.rb:1475-1486`) is untouched by lane `manager`; the settle order `notify_completion` → `signal_state_change` → `close_exit_pipe` (`:1032-1037`) is untouched; `NOTIFY_CUSTOM_TYPE` (`lib/tart/subagents.rb:38`, outside both fences) is untouched; the notification queues inside the settle's critical section (the JUDGE FIX). Gate `notify-contract` holds all of it (a both-arms regression guard).
- **C2 — no new surface.** No new dependency, no `Gemfile*` change; the primitives come from the locked `async` 2.46.0. No `Thread.new` in the watcher. No change to the on-disk `status.json` / `result.json` vocabulary or to `POLL_INTERVAL`'s role.
- **Not touched by either lane:** `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/wake_bridge.rb`, `lib/tart/tools/subagent.rb`, `lib/tart/architect_loop.rb`, `lib/tart/render/chat.rb`, `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`, `lib/tart/tools/find.rb`, `lib/tart/wake.rb`, `Gemfile*`, `bench/**`, `CHANGELOG.md`, and every test file outside the fences. The scope gate catches ANY path outside the lane's own fence — this list names the tempting ones.

## Frozen expectations (do not redesign)

- The designed-RED vector is in the Acceptance Criteria. At the PRE-VERIFIED reference arm (the §3 probe, an UNCOMMITTED delta in `tmp/i124/wt`, never committed anywhere, never shown to builders): `hooks` 19 runs, `agent_loop` 84, `subagents` 49, all 0F/0E; the three new gates GREEN there. Judge each lane against ITS CONTRACT, never byte-against the probe.
- No test deleted or weakened; no network in tests; no sleeps for synchronisation; no README/CHANGELOG requirement; NO PUSH.

## Named exclusions (do not build)

- `lib/tart/tools/find.rb`'s unbounded drain (its own backlog line); the C4 live-run oracle and `classify.py` (judge/driver-level); an `agent_end` re-kick hook (the finding's rejected, producer-specific alternative); any change to the 5 s sweep cadence.

## Verification (exact — run from your lane worktree)

```
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb
# the parallel suite, the standing prefix:
P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' '); env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
timeout 90 bundle exec ruby bench/seam_bench.rb        # prints SEAM_BENCH_OK + JSON on pass
```
Your lane's gate + the four shared gates (`notify-contract`, `scope`, `suite-par`, `seam-bench`) must be GREEN at your seat; the other lane's gate is RED there by construction.


## The frozen Acceptance Criteria (verbatim from the arch file — your lane: AC1; AC4's and AC5's shared gates judge every seat)

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **7 gates — 3 new (one per defect
lane) + 4 shared (`notify-contract`, `scope`, `suite-par`,
`seam-bench`)**. `suite-par` and `seam-bench` are the standing guards
carried from the I123 frozen fence with the era swap only
(`t123cache`→`t124cache`, the arm label); `scope` is GENERATED from the
```lanes block (the I32 carry-in — nothing re-lists the fences by hand);
`notify-contract` holds BRIEF §8. Suite semantics: count-agnostic (0F/0E +
the runner's coverage audit runs==enum + wall ≤ 150 s; the count is a
FINDING — never a target). Floors are floors: base + the declared legs,
never a snapshot.

**The designed-RED vector (3):** `loop-run-end-drain` (no peek + runs=0 on
the name-filtered legs at the base), `manager-owned-settle` (the `reap_run`
up-front tripwire, then the sweep's fabricated failure; runs=0), and
`manager-watcher-queue` (the `read_tasks` fan-out survives; the armed-once
leg cannot exist). **The reference arm is GREEN on the three new gates' own
legs and RED on `notify-contract` (its manager half hangs the live
architect-loop legs — Grounds §3): that RED is the defect lane `manager`
must not inherit, not a gate fault. **GREEN by design (4):** `notify-contract` and `scope`
are both-arms regression guards (the base already satisfies them; the
scope gate's arms were exercised by hand against the probe's uncommitted
delta and a reconstructed out-of-fence delta — Grounds §3), `suite-par`
and `seam-bench` are the standing guards. Measured arms (Grounds §2/§3):
base `hooks` 18 / `agent_loop` 77 / `subagents` 44 / `subagent_box` 30;
the reference arm 19 / 84 / 49 / 30.

### AC1 — lane `loop`: the run-end drain (gate `loop-run-end-drain`)

A `send_next_turn` message queued while a run is in flight — during a
MODEL call, a TOOL call, and the SCHEDULED post-run compaction — is
delivered the moment that run ends as the OPENING of the next outer
round: exactly ONE further model request carries it as the trailing user
message (after the run's final answer when there is one), the §I47 path
records it (`:message_start`/`:message_end` with the `CustomMessage`,
`custom_type "subagent-notify"`, ONE `custom_message` session entry), the
model is called on it, the round is an outer round of the SAME run, and
the queue is empty afterwards. Two queued messages drain FIFO in ONE
round, each delivered exactly once, with a mid-run `wake` still returning
false; pi's precedence stands at run end (steering opens, follow-ups open
on an empty steering drain, the next-turn queue drains after the opening
through `add_user_message`). `Hooks#next_turn_pending?` is a pure peek
(drains nothing); `Loop#wake`'s `@in_run` guard is byte-held; a run
ending with nothing pending makes NO further request; the idle wake-open
path (I48 §5.3) is unchanged (the wake-wiring pins stay green). The
frozen leg names (eight) exist and run clean; the two files hold their
floors (`hooks` ≥ 19, `agent_loop` ≥ 84). RED at the base on the peek
grep and runs=0.

### AC2 — lane `manager`: an owned record never meets the reaper — the race closed (gate `manager-owned-settle`)

`reap_run`'s FIRST statement routes an owned record to `reconcile_run`
(never a reaper leg), and `sweep_home` does not hand it one at all.
Driven deterministically at the exited-not-yet-settled point, `box_sweep`
settles the owned run `completed` with `success: true` in `result.json`,
`outstanding?` false, the `subagent-notify` queued on the hooks (body
`Background task completed: **<agent>**` + preview, `display: false`), and
the string "stale-run reconciliation" in NO file of the run dir;
`sweep_home` alone leaves the owned record byte-identical. The NON-OWNED
path is verbatim (I78 Law 2/3): the repair text stays, and
`test/session_succession_test.rb` (≥ 10) + `test/subagents_health_test.rb`
(≥ 11) stay green UNTOUCHED (outside the fence — the scope gate holds
that). `subagents` ≥ 49 and `subagent_box` ≥ 30 hold their floors.
RED at the base on the `reap_run` up-front tripwire — and behind it both
legs fail on the fabricated failure.

### AC3 — lane `manager`: the watcher's event queue (gate `manager-watcher-queue`)

Readers are armed ONCE per running record (the same live task across
watcher passes), a record settling by another path (the stop ladder here)
leaves no live reader and a cleared slot, the first exit is settled while
a sibling still runs (a both-arms pin), and the watcher exits with the
last record and is re-armed by the next spawn. No `Thread.new` in the
manager; the per-pass `read_tasks` fan-out (the sequential sibling wait's
vehicle) is gone (tripwire); an `Async::Queue` is the watcher's park and
its comment says so (truthfulness tripwire). The settle survives the
watcher's own reactor completing (the I107 post-reactor seat,
Specification M8): `test/architect_loop_test.rb` runs its 38 pins clean
UNTOUCHED (the live legs hang at the reference arm — a RED there is the
lost-settle defect, never a flake). RED at the base on the
fan-out tripwire and the armed-once leg.

### AC4 — both lanes: the notify contract and the frozen surface (gate `notify-contract`)

`notify_completion` is byte-identical to the base `ba6db1f` (the body
lines, the error line when not completed, the preview, `Run dir:` /
`Session file:`, `display: state != "completed"`); the settle's
critical-section order is the JUDGE FIX's (notify, broadcast, pipe
close); `NOTIFY_CUSTOM_TYPE` is untouched; the body-pinning suite outside
both fences (`test/architect_loop_test.rb`, ≥ 38) stays green. GREEN at
the base by design — a both-arms regression guard; a RED here means a
lane moved the pi-carried contract.

### AC5 — both lanes: the frozen scope + the standing guards (gates `scope`, `suite-par`, `seam-bench`)

At a lane seat the delta vs `ba6db1f` (committed + uncommitted tracked +
untracked, the disposable `t<NN>cache/` scratch excluded) lies INSIDE
that lane's own fence — read from the frozen ```lanes block at run time,
per lane (the branch name selects the fence; any other seat judges the
union); the two fences are disjoint by construction. Standing: the full
parallel suite green and count-agnostic, the seam-bench sentinel. GREEN
at the base by design (guards).

**Judging notes (frozen).** Judge each lane against ITS CONTRACT, not
byte-against the probe (Grounds §3 — `tmp/i124/wt` is one valid shape,
never committed, tear down post-integration). The leg NAMES are the
contract (the gates filter by name); the bodies are the builder's, held
to the "must prove" column of the Specification's tables. A re-seated
e2e pin that scripted the stranded notify is sanctioned when the report
names it. Lane-seat reds on `suite-par` re-run cold at the canonical seat
before adjudicating. The OQs (Grounds) are ratified or overturned at
verdict.


## The frozen gates (verbatim from the arch file's ```gates block — yours first)

### `loop-run-end-drain`

```yaml
- id: loop-run-end-drain
  ac: AC1
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC1 (lane loop, defect A) — the run-end drain: a nextTurn message
    # queued while a run is in flight opens the next outer round the moment
    # the run ends, with no prompt, no steering and no re-kick. The three
    # busy shapes (model call, tool call, the post-run compaction) each
    # prove the full §I47 delivery; FIFO + exactly-once + pi's
    # steering/follow-up precedence; the idle contract (nothing pending ->
    # no extra request). The @in_run guard in Loop#wake stays.
    # Base RED class: no peek (grep) and runs=0 on the name-filtered legs.
    fail() { echo "FAIL loop-run-end-drain: $1"; exit 1; }
    grep -q "return false if @in_run" lib/tart/agent/loop.rb || fail "the @in_run guard left Loop#wake (never two fibers driving one Loop)"
    grep -q "def next_turn_pending?" lib/tart/hooks.rb || fail "Hooks has no non-draining next-turn peek (base RED class)"
    grep -q "add_user_message drain instead" lib/tart/agent/loop.rb && fail "the wake doc still describes the dropped kick riding the next prompt's drain as design (truthfulness)"
    run_leg() {
      floor=$1; file=$2; filter=$3; label=$4
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$file" -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "$label: not a clean 0F/0E run"; fi
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor (base RED class: the legs do not exist)"
    }
    run_leg 1 test/hooks_test.rb "/test_next_turn_pending_is_a_pure_peek_that_drains_nothing/" "the pure-peek leg"
    run_leg 3 test/agent_loop_test.rb "/test_next_turn_queued_during_a_model_call_opens_the_run_end_round|test_next_turn_queued_during_a_tool_call_opens_the_run_end_round|test_next_turn_queued_during_the_post_run_compaction_opens_the_run_end_round/" "the three busy shapes"
    run_leg 4 test/agent_loop_test.rb "/test_next_turn_messages_queued_mid_run_drain_fifo_exactly_once|test_run_end_steering_opens_the_round_and_the_next_turn_queue_drains_after_it|test_run_end_follow_up_opens_the_round_and_the_next_turn_queue_drains_after_it|test_a_run_ending_with_nothing_pending_makes_no_extra_request/" "the FIFO / exactly-once / precedence / idle legs"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/hooks_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 19 ] || fail "the hooks pin set is not a clean >= 19-run hold (18 held + 1 new): runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/agent_loop_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 84 ] || fail "the agent_loop pin set is not a clean >= 84-run hold (77 held + 7 new): runs='$runs'"
    echo "LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once idle=no_request"
  expect:
    exit_code: 0
    stdout_match: LOOP_RUN_END_DRAIN_OK
```
## The frozen gates (verbatim from the arch file's ```gates block — then the shared four)

### `notify-contract`

```yaml
- id: notify-contract
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I124 AC4 (both lanes, C1/C2) — the notify contract is byte-identical
    # (BRIEF §8): notify_completion is byte-for-byte the base's (the body
    # lines, the error line, the preview, display: state != "completed"),
    # the settle's critical-section order is the JUDGE FIX's (notify, then
    # the broadcast, then the pipe close), the custom type is untouched,
    # and the body-pinning suite OUTSIDE both fences stays green.
    # A both-arms REGRESSION GUARD: GREEN at the base by design.
    fail() { echo "FAIL notify-contract: $1"; exit 1; }
    grep -q 'NOTIFY_CUSTOM_TYPE = "subagent-notify"' lib/tart/subagents.rb || fail "the notify custom type moved (lib/tart/subagents.rb — outside both fences)"
    ruby - <<'RUBY' || exit 1
    path = "lib/tart/subagents/manager.rb"
    now = File.readlines(path)
    base = IO.popen(["git", "show", "ba6db1f:#{path}"], &:read).lines
    abort "FAIL notify-contract: the base #{path} is unreadable at ba6db1f" if base.empty?
    grab = lambda do |lines, name|
      i = lines.index { |l| l.match?(/^\s*def #{Regexp.escape(name)}\b/) } or abort "FAIL notify-contract: no def #{name}"
      indent = lines[i][/^\s*/].length
      j = ((i + 1)...lines.length).find { |k| lines[k].match?(/^\s{#{indent}}end\b/) } or abort "FAIL notify-contract: no end for #{name}"
      lines[i..j]
    end
    if grab.call(now, "notify_completion").join != grab.call(base, "notify_completion").join
      abort "FAIL notify-contract: notify_completion is not byte-identical to ba6db1f (the body lines and the display flag are the pi-carried contract, BRIEF §8)"
    end
    settle = grab.call(now, "settle_run").reject { |l| l.strip.start_with?("#") }.join
    order = ["notify_completion(record)", "signal_state_change", "close_exit_pipe(record)"].map do |needle|
      settle.index(needle) or abort "FAIL notify-contract: settle_run lost `#{needle}` (the JUDGE FIX: the notify queues inside the settle's critical section, before the broadcast and the pipe close)"
    end
    abort "FAIL notify-contract: the settle_run order moved (notify must precede the broadcast and the close)" unless order == order.sort
    puts "NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close"
    RUBY
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 38 ] || fail "the body-pinning architect_loop pins (outside both fences) are not a clean >= 38-run hold: runs='$runs'"
    echo "NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix"
  expect:
    exit_code: 0
    stdout_match: NOTIFY_CONTRACT_OK
```

### `scope`

```yaml
- id: scope
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I124 AC5 — scope, GENERATED from the frozen ```lanes block of the
    # arch file (the I32 carry-in: the lanes block is the source of truth —
    # nothing here re-lists a fence by hand). The seat's lane is read off
    # the branch name (lane/*-loop / lane/*-manager); any other seat (the
    # rehearsal base, the integration checkout) judges the UNION. The delta
    # vs ba6db1f = committed + uncommitted tracked (renames split, deletes
    # counted) + untracked files, the disposable t<NN>cache/ scratch
    # excluded; every path must be inside the selected fence.
    # A GUARD: GREEN at the base by construction (the tree is clean); its
    # arms were exercised by hand against the probe's uncommitted delta and
    # a reconstructed out-of-fence delta (Grounds §3).
    fail() { echo "FAIL scope: $1"; exit 1; }
    ARCH=/Users/eric/architect/spaces/20261009-pi-port/architecture/I124-subagent-notify-delivery.md
    BASE=ba6db1f
    br=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)
    case "$br" in lane/*-loop) lane=loop ;; lane/*-manager) lane=manager ;; *) lane= ;; esac
    fences=$(mktemp /tmp/t124fence.XXXXXX)
    ruby -ryaml - "$ARCH" > "$fences" <<'RUBY' || { rm -f "$fences"; fail "the frozen lanes block did not parse"; }
    text = File.read(ARGV[0])
    block = text[/^```lanes\n(.*?)^```/m, 1] or abort "no lanes block in the arch file"
    lanes = YAML.safe_load(block)
    abort "the lanes block is not a list of lanes" unless lanes.is_a?(Array) && lanes.size >= 2
    seen = {}
    lanes.each do |l|
      paths = l["touch"] or abort "lane #{l["name"]} declares no touch set"
      paths.each do |p|
        abort "the touch sets overlap on #{p} (the lane-separation law)" if seen[p]
        seen[p] = true
      end
      puts "FENCE_#{l["name"].upcase}='#{paths.join(" ")}'"
    end
    puts "FENCE_UNION='#{seen.keys.join(" ")}'"
    RUBY
    . "$fences"; rm -f "$fences"
    case "$lane" in
      loop) fence="$FENCE_LOOP" ;;
      manager) fence="$FENCE_MANAGER" ;;
      *) fence="$FENCE_UNION" ;;
    esac
    [ -n "$fence" ] || fail "no fence resolved for lane '${lane}'"
    delta=$(git diff --name-only --no-renames "$BASE" -- .; git status --porcelain -uall | grep '^??' | cut -c4-)
    outside=""
    n=0
    for f in $delta; do
      case "$f" in t[0-9]*cache/*) continue ;; esac
      n=$((n + 1))
      found=0
      for t in $fence; do [ "$f" = "$t" ] && found=1; done
      [ "$found" = 1 ] || outside="$outside $f"
    done
    [ -z "$outside" ] || fail "delta outside the lane '${lane:-union}' fence:$outside"
    echo "SCOPE_OK lane=${lane:-union} delta_files=$n fences=generated_from_lanes_block overlap=none"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

### `suite-par`

```yaml
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC5 (carried) — carried from I123's frozen fence byte-for-byte apart from the
    # era swap (t123cache -> t124cache), the arm label and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t124cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T124_CACHE:-$PWD/t124cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
    if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
      echo "CACHE_HIT key=$ck_k"
      pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
    else
      echo "CACHE_MISS key=$ck_k"
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
      pec=$?
      echo "$pec" > "$ck_e"
      pout=$(cat "$ck_t")
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=subagent-notify-delivery runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
```

### `seam-bench`

```yaml
- id: seam-bench
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # ARCHITECT.md's per-repo verification gate, second leg: the seam bench.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL seam-bench: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | tail -1 | grep -q '^SEAM_BENCH_OK' || { echo "FAIL seam-bench: no SEAM_BENCH_OK"; exit 1; }
    echo "SEAM_BENCH_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SEAM_BENCH_SENTINEL
```
## Effort call

- Effort HIGH, one builder, this single lane. A self-contained change with pre-verified legs and hermetic, fixture-driven pins; no cross-lane coordination — the other lane's files are simply not yours. Nothing here needs a long-running sweep; every command in this prompt is bounded.

### manager

# I124 subagent-notify-delivery — lane `manager` (repo tart)

You are the builder for ONE lane of iteration `subagent-notify-delivery`: lane `manager` — an
OWNED run never meets the reaper, and the watcher's exit wait becomes an event
queue (defect B of the finding). Today the ≤5 s box sweep (`sweep_home`) hands
the reaper the LIVE owned record (`disk_find` returns the in-memory one) and the
reaper's dead-pid leg fabricates a silent "stale-run reconciliation" failure for
a child that finished its work; the watcher's sequential sibling-pipe waits under
one shared timeout widen that window. `lib/tart/subagents/manager.rb` is your one
lib file. `reap_run` must refuse an owned record UP FRONT and `sweep_home` must
not hand it one; the watcher parks on an `Async::Queue` of exit events with ONE
reader per running record, armed once — no `Thread.new`, the watcher stays on
the reactor. `disk_find`'s return-existing behavior, the NON-OWNED reaper legs,
`settle_run`, `notify_completion` and the on-disk vocabulary stay byte-identical.
The OTHER lane of this iteration (`loop`) changes `lib/tart/agent/loop.rb` and
`lib/tart/hooks.rb` — its six files are NOT yours. Your lane worktree is cut at
`main` @ `ba6db1f`; your deliverable is the WORKING-TREE state of that worktree.
No new gem, no `Gemfile*` change. NO PUSH — the owner lands.

## The operating rules (the lane-prompt template — verbatim)

Execute the architect spec below. Operating rules:

PHASE 0 — Before any code: reply with your plan and EVERY disagreement you have
with this spec, with reasons, citing real files in this repo. Silent compliance
is a failure. Silent scope additions are a failure. If you have no
disagreements, state what you checked before concluding the spec is sound.
Verify the named APIs/formats/versions against the live dependencies before
planning around them.

PHASE 1 — Treat the shared contracts (schemas/interfaces) named in the spec,
and the repo's existing public interfaces, as FROZEN: do not change them —
other lanes depend on them. You have no access to the space's architecture/
directory; the architect owns it. The ACCEPTANCE CRITERIA below are frozen —
verify your work against them; never weaken or work around them. If an AC's
letter can only be satisfied by making the artifact worse than the property the
AC asserts, build the right thing and raise the conflict in your report — name
the AC, the conflict, and the evidence. This is not permission to skip work or
weaken a criterion: the conflict is reported, never silently resolved.

PHASE 2 — Build YOUR LANE ONLY: exactly the files listed in BOUNDARIES. You
are one of several parallel lane agents working in isolated worktrees; files
outside your lane belong to other agents — touching them fails your lane.
No placeholder implementations — search the codebase before implementing;
full implementations only. Write IDIOMATIC, house-consistent code: read the
neighbouring code and match its conventions (naming, guards, predicates,
error/persistence idioms, the language's expressive collection/enumerable
forms); well-factored and DRY-ish; terse but clear; pragmatic, not clever — the
smallest change that does the job, no abstraction it doesn't need. Consistency
with the surrounding code is part of correctness here: a change that works but
fights the house style (or introduces an inconsistency a careful reader of this
repo would never write) is not done. Tests stay simple and terse, exercising
public behavior, no mock/stub of the class under test. Verify your work by
running the acceptance criteria's gate commands and record the verbatim output. Do NOT commit and do NOT run any
git write command (commit/add/branch/reset/checkout) — the architect commits
and merges after verification, and verifies you made no commits. Do NOT delete
lock files or escalate privileges if a command fails; record the exact error
and continue. Do NOT use `run_in_background` (or shell `&`) for your own work —
this process terminates when you end your turn and reaps its own children, so
backgrounded work is SIGTERMed and its output lost while the run still exits
0; run long commands serially in the foreground instead. Give every
potentially long command an explicit timeout; if a
runtime will not start unattended (interactive prompt, server with no timeout),
record the exact failure in your report and route around it — never busy-wait
or retry in a loop. The one sanctioned exception is a deliberate wait on a
detached process this lane itself launched: end that phase at
`STATUS: SWEEP_RUNNING` (pid + run dir) per `### Long-running sweep` in
dispatch.md, instead of polling for it to finish — this clause still forbids
retry loops and sitting on an unattended runtime with no timeout. When done, write your report to the scratch file given to
you, build/<id>-<lane>/report.md (an absolute path outside your worktree),
with RAW results only — tables, numbers, command output — no interpretation, no
"promising". Every status claim must be backed by a command result from this
run. Keep the report compact — tables and numbers, not prose. Do not title the
report — the architect's tooling supplies the `### <lane>` heading when it
transcribes; keep any headings inside the report at `###` or deeper. End it with
exactly one status line: STATUS: COMPLETE | COMPLETE_WITH_CONCERNS (list them)
| BLOCKED (exact blocker + what you tried). Verdicts belong to the architect
and the human. Persist until your lane is fully handled end-to-end; do not stop
at analysis or partial fixes.

Your scratch report path (the template's "scratch file given to you"):
`/Users/eric/architect/spaces/20261009-pi-port/build/I124-subagent-notify-delivery-manager/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/checkout/branch/reset/…). `git status`, `git diff`, `git log`,
  `git show` are allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never commit — the CLI owns commits. NEVER modify
  `repos/pi`, `build/pi-oracle-*`, `repos/fast-llm`, `repos/pi-extensions`, the space's files, or any remote. **NO PUSH** — the owner lands.
- **No test deleted or weakened; no assertion relaxed.** The held pins pass UN-WEAKENED at your arm (the floors below assert it).
- **The leg NAMES are the contract**: the gates filter tests by name (the tables in the Specification). Write those exact names; the bodies
  are yours and must prove the "must prove" column, every line of it.
- **The fences are disjoint**: lane `manager` may write ONLY the files under "May touch" below. At your seat the OTHER lane's gate is RED by
  construction (its legs do not exist there) — not yours to satisfy, never a reason to touch its files.
- **No observable deviation** is expected (BRIEF §8): the notify's wire/session shape is byte-identical. If you find one, STOP and report it
  in PHASE 0 — never edit anything outside your fence to accommodate it.
- Cold and deterministic tests only: gate on the mock server's request count / real process state, never on sleeps for synchronisation.

## May touch (the frozen 3-path set of lane `manager` — exactly; `architect verify` and the `scope` gate enforce it)

- `lib/tart/subagents/manager.rb`
- `test/subagents_test.rb`
- `test/subagent_box_test.rb`

## Must NOT touch (byte-identical to `ba6db1f`)

Lane `loop`'s fence (6 paths — the other builder's files):

- `lib/tart/agent/loop.rb`
- `lib/tart/hooks.rb`
- `test/agent_loop_test.rb`
- `test/hooks_test.rb`
- `test/subagents_wake_wiring_test.rb`
- `test/subagents_e2e_test.rb`

The named exclusions: `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/wake_bridge.rb`, `lib/tart/subagents.rb`,
`lib/tart/tools/subagent.rb`, `lib/tart/architect_loop.rb`, `lib/tart/tools/architect_loop.rb`, `lib/tart/tools/architect_compact.rb`,
`lib/tart/render/chat.rb` (the 5 s sweep cadence stays), `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`,
`lib/tart/tools/find.rb`, `lib/tart/wake.rb` (reused as-is), `Gemfile*`, `bench/**`, `CHANGELOG.md`, and every test file not in your
fence (notably `test/architect_loop_test.rb`, `test/session_succession_test.rb`, `test/subagents_health_test.rb`, `test/loop_test.rb`).
The `scope` gate fails on ANY path outside your fence — this list names the tempting ones.

## Measured spec-time facts (the base `ba6db1f`; a pre-verified reference arm exists — match the contract, defend every line)

- Base `main` @ `ba6db1f` cold counts (`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`):
  `subagents` **44 runs / 335 assertions**; `subagent_box` **30 / 128**; `session_succession` **10 / 180** and `subagents_health` **11 / 104**
  (both outside your fence — green UNTOUCHED); `architect_loop` 38 / 541 (outside your fence — green UNTOUCHED; its live legs spawn real
  `bin/tart` children and are your post-reactor proof, Specification M8); `subagents_e2e` 12 / 264 (the OTHER lane's file — green through your
  change). All 0F/0E.
- Measured seams (line numbers at `ba6db1f`): `POLL_INTERVAL = 0.25` :71; the spawn record :284 (`exit_pipe: exit_rd`); `drain` :466;
  `reconcile_outstanding` :482; `exited?` :960; `settle_run` :978-1040 (the JUDGE FIX :1032 — notify, broadcast :1035, pipe close :1037);
  `reconcile_run` :1047 (`return reap_run(record) unless record[:owned]` :1048); `close_exit_pipe` :1065; `ensure_watcher` :1080;
  `watch_loop` :1088-1150 (the sequential wait :1117, the per-pass re-arm/stop :1124, the re-scan :1137-1145); `enforce_deadline` :1186;
  `sweep_home` :1236 (`reap_run(record) if record` :1254); `reap_run` :1271-1290; `reap_dead_repair` :1354; `disk_find` :1441;
  `notify_completion` :1475-1486; `kick_wake` :1492; `box_sweep` :1549. `Thread.new` count 0; `read_tasks` occurrences 4 (all in the old
  watcher); `NOTIFY_CUSTOM_TYPE = "subagent-notify"` lives in `lib/tart/subagents.rb:38` (not yours).
- The house idiom you reuse: `lib/tart/tools/bash.rb:286-295` (`completed = Async::Queue.new`, a reaper task pushes, the caller parks on
  `pop(timeout:)`) and the I103 `@ready` park (`manager.rb:173`, `lib/tart/wake.rb`). async **2.46.0** is the locked version:
  `Async::Queue#pop(timeout:)` returns nil on expiry (verified this session: `Sync { Async::Queue.new.pop(timeout: 0.1) }` → nil after 0.10 s).
- A pre-verified reference arm exists (never shown to you): its five `subagents_test.rb` legs run green (49 / 375) — the contract's legs are
  satisfiable. **It is a NEGATIVE reference for the watcher's lifecycle**: its watcher arms one reader, parks on the queue, and is never
  resumed when the run reactor that armed it completes — the child exits after finishing its work and NOTHING settles it (three live legs of
  `test/architect_loop_test.rb` hang; at the base they pass in ~1 s each, the file in ~3 s). TracePoint facts: at the base the watcher armed
  by `spawn_run` on the driver run's own reactor makes its pass and `settle_run`s the child ON ITS OWN FIBER; the reference arm needs a second
  scheduling hop (reader → `exits.push` → parked watcher) that the completing reactor drops. Do the M8 properties, not its lifecycle.

## Hazards (read first)

- (1) Do NOT make the reaper notify (an adopter never speaks for a run it did not spawn — I78 Law 2/3) and do NOT change `disk_find`'s
  return-existing behavior (the fix is at the reap call sites). The "Marked run failed by stale-run reconciliation." text STAYS, reachable
  only for NON-OWNED records.
- (2) M8 is the lane's hardest property: the settle must survive the watcher's own reactor completing. Prove it after EVERY watcher change by
  running `test/architect_loop_test.rb` cold (≈3 s at the base; a leg that never returns is the lost-settle defect, never a flake — bound every
  run with `timeout 120`). A reader left behind by a completed reactor must not block a later `ensure_watcher` on a live reactor from re-arming
  and settling exited records.
- (3) A reader that fires for a record the re-scan leaves `:running` would re-arm on the next pass — the base's per-pass reads behaved the
  same; introduce no new spin and add no sleep to paper over it. `POLL_INTERVAL` keeps ONLY its role as the sweep-cadence / deadline-backstop
  bound (the pop timeout).
- (4) The stop ladder / deadline / shutdown paths must leave no reader task alive (`close_exit_pipe` is the single funnel — keep it so).
- (5) `test/session_succession_test.rb` and `test/subagents_health_test.rb` are READ-ONLY proofs (outside the fence): run them, never edit them.
- (6) Do not edit `lib/` to trace — it perturbs the live legs (measured: a harmless appended line at the base made one hang). Use
  `TracePoint` from a `-r` script if you need to see the watcher, and run the suite un-instrumented.

## Verification (exact — run from your lane worktree)

- Your pins (the `manager-owned-settle` / `manager-watcher-queue` gate legs): `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_test.rb`
  → a clean **≥ 49** runs (44 held + 5 new); the name filters in the gates below → 2 / 3 runs clean; `… test/subagent_box_test.rb` → ≥ 30;
  `… test/session_succession_test.rb` → ≥ 10 and `… test/subagents_health_test.rb` → ≥ 11 (untouched); `… test/architect_loop_test.rb`
  → ≥ 38 clean inside `timeout 120` (the M8 proof, untouched).
- Full suite: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`;
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N` + wall ≤ 150 s (the count is a FINDING). A hung live leg
  is the M8 defect — go back to (2), do not re-run and hope.
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## Rulings you inherit (do not re-litigate; PHASE 0 may still flag conflicts)

- OQ-1: the peek's name is frozen as `Hooks#next_turn_pending?` (the ENTRY allowed any name; gate `loop-run-end-drain` greps this one).
- OQ-2: "the first EOF is handled at once regardless of sibling pipes" is proven by the armed-once/no-leak leg plus the structural tripwires,
  not by a latency assertion (a single-run latency bound cannot discriminate the base deterministically — the base's sequential wait only
  delays ≤ `POLL_INTERVAL`). Do not add timing thresholds.
- OQ-4 (lane `manager`): the reference arm's lost-settle in the post-reactor seat is the defect you must NOT inherit (M8). The fence stands
  as frozen; if you conclude the fix needs a file outside it, report BLOCKED with the evidence — the judge rules on a bounds override, never
  the builder.
- A re-seated e2e pin that scripted the stranded notify is sanctioned when the report names it (which pin, why).
- Standing laws: no push, no commits, no test weakening, byte-carried strings, lanes never touch each other's files. Judge-time: each lane is
  judged against ITS contract, never byte-against any reference arm; a lane-seat red on `suite-par` is re-run cold at the canonical seat.

## The frozen Specification (verbatim from the arch file)

## Objective

Land the two independent harness fixes from the finding as ONE iteration on `main` @ `ba6db1f`, in two lanes with disjoint fences. **(A, lane `loop`)** a `send_next_turn` message queued while a run is in flight — a subagent completion during a tool call, a model call, or the post-run compaction — is delivered as the OPENING of the next outer round the moment the in-flight run ends, with no human message and no re-kick machinery. **(B, lane `manager`)** an OWNED run never converges through the reaper: the box sweep can no longer fabricate a silent "stale-run reconciliation" failure for a child that finished its work, and the watcher handles the first exit-pipe EOF at once regardless of sibling pipes. Both are MECHANISM changes sanctioned by BRIEF §5.1 (signal delivery / process spawn-reap); the OBSERVABLE notify contract is byte-held under BRIEF §8 (AC4). Zero observable deviation is expected — nothing to itemize in the parity table.

## Base, lanes, and driver notes (exact)

- Base `main` @ `ba6db1f`. Integrate `--into project/subagent-notify-delivery`. **NO PUSH** — the owner lands. Builders never commit.
- TWO lanes, repo tart, fences DISJOINT — the ```lanes block below is the single source of truth (gate `scope` is GENERATED from it; nothing in this file re-lists it by hand):

```lanes
  - name: loop
    repo: tart
    touch:
      - lib/tart/agent/loop.rb
      - lib/tart/hooks.rb
      - test/agent_loop_test.rb
      - test/hooks_test.rb
      - test/subagents_wake_wiring_test.rb
      - test/subagents_e2e_test.rb
  - name: manager
    repo: tart
    touch:
      - lib/tart/subagents/manager.rb
      - test/subagents_test.rb
      - test/subagent_box_test.rb
```

- Neither lane reads-writes the other's files. At a lane seat the OTHER lane's gate is RED by construction (its legs do not exist there) — not yours to satisfy, never a reason to touch its files.
- Routing pins (the plan): builder `zai/glm-5.3-flash:high` for both lanes; effort high at dispatch.
- Verification gate (exact): `bundle exec rake` is replaced by the PARALLEL-ONLY suite (the standing prefix below), plus the seam bench. Per-file cold: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb`.

## Lane `loop` — the run-end drain (defect A)

**L1. The non-draining peek — `lib/tart/hooks.rb`.** Add `Hooks#next_turn_pending?` (the frozen name — OQ-1): true iff the nextTurn queue is non-empty. A PURE READ: drains nothing, appends nothing, emits nothing, adds no lock and no scheduler-visible suspension. Fact: the queue is a same-reactor Array since I107 (`@next_turn`, `hooks.rb:41`) with no mutex at the base — there is nothing to take; do not add one. `pending_next_turn` (`:121-125`) stays the only drain. `send_next_turn` (`:114-118`) is unchanged.

**L2. The run-end drain — `lib/tart/agent/loop.rb#run_loop` (`:471-513`).** The outer loop's exit check (`:511-512`) consults the peek as a THIRD source beside steering and follow-ups: `held.empty?` no longer ends the run while a nextTurn message is pending. On the next outer iteration, when nothing was added by the prompt/steering/follow-up arms, the pending next-turn queue IS the round's opening — drained through the EXISTING `drain_next_turn_messages` (`:958`, the §I47 path: `custom_message` session entry, `:message_start`/`:message_end` carrying `Hooks::CustomMessage`) exactly as the `@wake_opening` arm already does at `:500-501`; if the queue raced empty between the check and the drain → break with NO model call.

**L3. Precedence and exactly-once (pi's, unchanged).** A prompt opens the run; else steering opens the round (held follow-ups ride after it, arrival order); else follow-ups open on the empty steering drain — and in every one of those arms the next-turn queue drains AFTER the opening through the existing `add_user_message` path (`:939-948`), which calls the drain per added message. FIFO across all arms. Exactly once: the queue has ONE drain family (`drain_next_turn_messages`, reached from `add_user_message` or the opening arm) and is never re-queued — nothing is duplicated, nothing dropped, whether or not the completion kick's fiber got to run.

**L4. `Loop#wake` (`:253-272`) — the guard stays, the emptiness check becomes the peek.** `return false if @in_run` (`:254`) STAYS byte-for-byte — never two fibers driving one Loop. Replace the drain-then-restore emptiness check (`pending = @hooks.pending_next_turn` … `reverse_each { send_next_turn(**item) }`) with the pure peek: nothing pending (next-turn AND queued messages AND the steer inbox) → return false; else `@wake_opening = true; run(nil)`. The idle wake-open path (I48 §5.3) is BEHAVIOR-UNCHANGED. No `agent_end` hook, no re-kick, no timer, no poll: an idle session with nothing pending makes no model call and spins nothing (A2).

**L5. Doc truthfulness (house style: comments cite the pi/async source they mirror, line numbers verified against the space's pi oracle checkout).** The `running?` and `wake` comments no longer describe the dropped kick riding the next prompt's drain as design (the sentence ending "add_user_message drain instead" is gone); they describe the run-end delivery. Comments only — no behavior rides on this item.

**L6. The pins — the FROZEN LEG NAMES (gate `loop-run-end-drain` filters by name; bodies are yours, every assertion below is required):**

| file | leg name (exact) | must prove |
|---|---|---|
| `test/hooks_test.rb` | `test_next_turn_pending_is_a_pure_peek_that_drains_nothing` | false on empty; true after a queue; still true after a second; the drain returns BOTH in FIFO order (the peek drained nothing); false after the drain |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_model_call_opens_the_run_end_round` | the model call is in flight (`running?` asserted) when `send_next_turn` lands; the run's final answer lands; exactly ONE further request carries the notify as its trailing user message AFTER that answer; the model answers it; `:message_start`/`:message_end` with a `role == :custom` message, `custom_type "subagent-notify"`; ONE `custom_message` session entry; ONE `agent_start`/`agent_end` (the notify round is an outer round of the SAME run); the queue is empty after |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_a_tool_call_opens_the_run_end_round` | the same contract with a tool call in flight (a bash-shaped tool) when the notify lands |
| `test/agent_loop_test.rb` | `test_next_turn_queued_during_the_post_run_compaction_opens_the_run_end_round` | `request_manual_compaction` scheduled; the notify lands while the summarization request is in flight (`running?` asserted; a `:compaction` event observed); the notify round rides the COMPACTED history (the summary is in its request) and opens AFTER the compaction — the 28-minute shape |
| `test/agent_loop_test.rb` | `test_next_turn_messages_queued_mid_run_drain_fifo_exactly_once` | two notifies queued mid-run both open ONE round in arrival order; a `wake` landing mid-run still returns false and changes nothing; one `custom_message` session entry per message, nothing left queued |
| `test/agent_loop_test.rb` | `test_run_end_steering_opens_the_round_and_the_next_turn_queue_drains_after_it` | a steering message at run end opens the round; the notify follows it through the `add_user_message` path (both-arms pin — it holds at the base too) |
| `test/agent_loop_test.rb` | `test_run_end_follow_up_opens_the_round_and_the_next_turn_queue_drains_after_it` | the follow-up arm of the same precedence (both-arms pin) |
| `test/agent_loop_test.rb` | `test_a_run_ending_with_nothing_pending_makes_no_extra_request` | the peek is false before and after; no further request arrives after the run (a short settle window); the run is not left `running?` |

Cold and deterministic: gate on the mock server's request count, never on sleeps for synchronisation; every `Hooks` in the new legs is a real `Hooks` holding the event sink and a real `Agent::Session::Recorder` (the session entry is asserted from the file, not from memory).

**Hazards (read first).** (1) `test/subagents_e2e_test.rb` may carry pins that scripted the STRANDED notify (no request after the run while a notify sat queued) — that is the defect's own footprint: re-seat such a pin to the delivered behavior and SAY SO in the report (which pin, why); never delete or weaken one. (2) The I48 wake-wiring pins (`test/subagents_wake_wiring_test.rb`, 6 runs) must stay green — the idle path is unchanged. (3) `run(nil)` without `@wake_opening` must still make no model call on an empty queue (the raced-empty arm). (4) Do not touch `lib/tart/wake.rb`, `lib/tart/subagents/**`, `lib/tart/tools/bash.rb`, `lib/tart/render/chat.rb`.

## Lane `manager` — owned records never meet the reaper; the watcher's event queue (defect B)

**M1. `sweep_home` (`:1236-1256`) skips owned records.** The reap call is guarded: `reap_run(record) if record && !record[:owned]`. The fleet read leaves an owned record to the watcher / `reconcile_run` → `settle_run` → `notify_completion`.

**M2. `reap_run` (`:1271-1290`) refuses an owned record UP FRONT.** The FIRST statement of its body — before the terminal check and before any leg — routes an owned record to `reconcile_run` (the owned path). Legs (a)–(d), `adopt_terminal_disk`, `reap_dead_repair` and its text "Marked run failed by stale-run reconciliation." stay VERBATIM for NON-OWNED records (I78 Law 2/3) — now unreachable for a run this process spawned. `reconcile_run`'s own `return reap_run(record) unless record[:owned]` (`:1048`) is its mirror; the two never recurse for one ownership value.

**M3. The watcher's exit wait is an EVENT QUEUE (async 2.46.0 `lib/async/queue.rb`; the house idiom `tools/bash.rb:286-295` + the I103 `@ready` park).** `ensure_watcher` (`:1080-1086`) creates one `Async::Queue` per watcher instance and stays a transient child of `Async::Task.current`. ONE transient reader task per RUNNING record (`Async::Task.current.async(transient: true)`), ARMED ONCE and tracked on the record (re-arming returns early while the reader is alive — never per pass), parks on the exit pipe's `readpartial(1)` (rescuing `EOFError`/`Errno::EIO`/`IOError`) and pushes the record into the queue at the child's death EOF. The watcher parks on `exits.pop(timeout: POLL_INTERVAL)` — the FIRST EOF is handled at once regardless of sibling pipes still open; the per-pass re-scan after the pop keeps today's cadence and content (the settle pass, `enforce_deadline` both-sides T2, the supervisor channel `poll_once`). `close_exit_pipe` (`:1065`) stops the record's reader FIRST, then closes the pipe — a record settling by any other path (deadline backstop, stop ladder, the reconcile pass, shutdown) leaves no parked reader, and the watcher skips terminal records. The watcher still exits when no record is running and `ensure_watcher` still restarts it on spawn. `POLL_INTERVAL = 0.25` (`:71`) keeps ONLY its role as the sweep-cadence / deadline-backstop bound (the pop timeout). **No `Thread.new` — the watcher stays on the reactor.** The sequential per-sibling waits under one shared timeout (`:1117`) are gone.

**M4. `disk_find` (`:1441-1466`) — return-existing behavior FROZEN.** The fix is at the reap call sites, never the lookup. The only sanctioned delta inside it is initializing the new reader slot on the record it synthesizes (as on the spawn record at `:284`); nil-tolerant reads make even that optional.

**M5. Doc truthfulness (house style: cite the async source mirrored).** `watch_loop`'s comment no longer describes sibling read tasks / sequential waits as design — it describes the event queue, the once-per-record reader, the pop timeout as cadence; `sweep_home`'s and `kick_wake`'s comments describe the new behavior (the kick is only the idle session's door). Comments only.

**M6. Unchanged in behavior (B4 — existing pins stay green un-weakened):** `enforce_deadline` (both-sides T2), the stop ladder (owned-only, `:495-497`), `poll_once` every pass, the print-mode `drain`/`reconcile_outstanding` settlement path, `box_sweep`'s "did any box-observable fact change" contract, `settle_run` and `notify_completion` (byte-held — AC4).

**M7. The pins — the FROZEN LEG NAMES in `test/subagents_test.rb` (gate `manager-owned-settle` / `manager-watcher-queue` filter by name; bodies are yours, every assertion below is required):**

| leg name (exact) | must prove |
|---|---|
| `test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies` | an owned async record; the runner has EXITED and nothing has settled it (still `:running`, no `result.json` — the race window, driven deterministically: the bare seat where `ensure_watcher` arms nothing, or the watcher's re-scan held back); `box_sweep` runs HERE; the record settles `completed`; `status.json` state `completed`; `result.json` `success: true`; `outstanding?` false; a `subagent-notify` queued on the hooks whose body starts `Background task completed: **<agent>**` and carries the output preview, `display: false`; NO file in the run dir contains "stale-run reconciliation" |
| `test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it` | `sweep_home` alone leaves an owned running record byte-identical (`status.json` before == after, state `:running`, nothing queued); a DIRECT `reap_run(record)` on it converges through the owned path: `completed`, `success: true`, no stale-run text in `result.json`/`status.json`, the notify queued |
| `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path` | on the reactor (`Sync do … end`): the watcher arms the record's reader; across several `POLL_INTERVAL` passes it is the SAME live task (not re-armed); the record settles by the STOP LADDER (`stop(id:)` — not the watcher's re-scan); afterwards the reader slot is cleared and the task is not alive |
| `test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs` | the slow sibling spawned FIRST, the fast child second; the fast child settles `completed` while the sibling is still `:running` and its pid alive; then the sibling settles; exactly two notifies (both-arms pin — it holds at the base too; the discriminating legs are the armed-once leg and the tripwires) |
| `test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn` | the watcher task exits once no record is running (bounded await); the next spawn arms a NEW live watcher task |

Cold and deterministic; `Process.detach(pid).join` (ECHILD/ESRCH tolerated) is the house way to wait for a child's death AND reap. `test/subagent_box_test.rb` (in the fence) may gain a pin that `box_sweep` over an owned exited-not-settled record still reports a box-observable change — optional; its 30 existing pins stay green.

**M8. The settle must survive the watcher's own reactor (the I107 post-reactor seat — the reference arm FAILS this; do not inherit its lifecycle).** Measured this session: in the I95/I123 live harness (`test/architect_loop_test.rb`, OUTSIDE the fence, must stay green UNTOUCHED) `spawn_run` runs on the driver run's own reactor — a background thread's `Async do |root| root.async { agent.run }.wait end` — which COMPLETES when the run ends and takes its transient tasks with it. At the base the watcher's pass settles the child inside that pass (`settle_run` on the watcher fiber, TracePoint-verified); at the reference arm the watcher makes exactly one pass, arms one reader, and is never resumed — the child exits after finishing its work and NOTHING settles it (`status.json` stays `running`, no `result.json`, no notify; three live legs hang). The properties the lane owes: (i) once the exit pipe EOFs, the settle must not depend on a further scheduling hop that a completing host reactor can drop — the record is settled by the pass that observes the exit; (ii) a reader left behind by a completed reactor must never block a later `ensure_watcher` on a live reactor from re-arming and settling exited records (a dead reactor's task is not "alive" for re-arm purposes); (iii) the print-mode `drain` / `reconcile_outstanding` path stays the bare-tail settler (B4). Prove it with the two harness facts above plus your own leg under the frozen name `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path`.

**Hazards (read first).** (1) Do NOT make the reaper notify (an adopter never speaks for a run it did not spawn) and do NOT change `disk_find`'s lookup. (2) A reader that fires for a record the re-scan leaves `:running` would re-arm on the next pass — the base's per-pass reads behaved the same; introduce no new spin and add no sleep to paper over it. (3) The stop ladder / deadline / shutdown paths must leave no reader task alive (`close_exit_pipe` is the single funnel — keep it so). (4) `test/session_succession_test.rb` and `test/subagents_health_test.rb` are READ-ONLY proofs (outside the fence): run them, never edit them. (5) M8: `test/architect_loop_test.rb` (38 runs cold at the base, ~3 s — the live legs spawn real children) is your regression proof for the post-reactor seat; run it cold after every watcher change and quote the run line; a leg that never returns is the reference arm's failure mode, not a flake. (6) Do not edit `lib/` to trace — use `TracePoint` from a `-r` script if you need to see the watcher.

## Both lanes — the frozen invariants

- **C1 (BRIEF §8) — the notify contract is byte-identical.** `notify_completion` (`manager.rb:1475-1486`) is untouched by lane `manager`; the settle order `notify_completion` → `signal_state_change` → `close_exit_pipe` (`:1032-1037`) is untouched; `NOTIFY_CUSTOM_TYPE` (`lib/tart/subagents.rb:38`, outside both fences) is untouched; the notification queues inside the settle's critical section (the JUDGE FIX). Gate `notify-contract` holds all of it (a both-arms regression guard).
- **C2 — no new surface.** No new dependency, no `Gemfile*` change; the primitives come from the locked `async` 2.46.0. No `Thread.new` in the watcher. No change to the on-disk `status.json` / `result.json` vocabulary or to `POLL_INTERVAL`'s role.
- **Not touched by either lane:** `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/wake_bridge.rb`, `lib/tart/tools/subagent.rb`, `lib/tart/architect_loop.rb`, `lib/tart/render/chat.rb`, `lib/tart/render/subagent_box.rb`, `lib/tart/tools/bash.rb`, `lib/tart/tools/find.rb`, `lib/tart/wake.rb`, `Gemfile*`, `bench/**`, `CHANGELOG.md`, and every test file outside the fences. The scope gate catches ANY path outside the lane's own fence — this list names the tempting ones.

## Frozen expectations (do not redesign)

- The designed-RED vector is in the Acceptance Criteria. At the PRE-VERIFIED reference arm (the §3 probe, an UNCOMMITTED delta in `tmp/i124/wt`, never committed anywhere, never shown to builders): `hooks` 19 runs, `agent_loop` 84, `subagents` 49, all 0F/0E; the three new gates GREEN there. Judge each lane against ITS CONTRACT, never byte-against the probe.
- No test deleted or weakened; no network in tests; no sleeps for synchronisation; no README/CHANGELOG requirement; NO PUSH.

## Named exclusions (do not build)

- `lib/tart/tools/find.rb`'s unbounded drain (its own backlog line); the C4 live-run oracle and `classify.py` (judge/driver-level); an `agent_end` re-kick hook (the finding's rejected, producer-specific alternative); any change to the 5 s sweep cadence.

## Verification (exact — run from your lane worktree)

```
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<file>_test.rb
# the parallel suite, the standing prefix:
P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' '); env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
timeout 90 bundle exec ruby bench/seam_bench.rb        # prints SEAM_BENCH_OK + JSON on pass
```
Your lane's gate + the four shared gates (`notify-contract`, `scope`, `suite-par`, `seam-bench`) must be GREEN at your seat; the other lane's gate is RED there by construction.


## The frozen Acceptance Criteria (verbatim from the arch file — your lane: AC2 + AC3; AC4's and AC5's shared gates judge every seat)

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **7 gates — 3 new (one per defect
lane) + 4 shared (`notify-contract`, `scope`, `suite-par`,
`seam-bench`)**. `suite-par` and `seam-bench` are the standing guards
carried from the I123 frozen fence with the era swap only
(`t123cache`→`t124cache`, the arm label); `scope` is GENERATED from the
```lanes block (the I32 carry-in — nothing re-lists the fences by hand);
`notify-contract` holds BRIEF §8. Suite semantics: count-agnostic (0F/0E +
the runner's coverage audit runs==enum + wall ≤ 150 s; the count is a
FINDING — never a target). Floors are floors: base + the declared legs,
never a snapshot.

**The designed-RED vector (3):** `loop-run-end-drain` (no peek + runs=0 on
the name-filtered legs at the base), `manager-owned-settle` (the `reap_run`
up-front tripwire, then the sweep's fabricated failure; runs=0), and
`manager-watcher-queue` (the `read_tasks` fan-out survives; the armed-once
leg cannot exist). **The reference arm is GREEN on the three new gates' own
legs and RED on `notify-contract` (its manager half hangs the live
architect-loop legs — Grounds §3): that RED is the defect lane `manager`
must not inherit, not a gate fault. **GREEN by design (4):** `notify-contract` and `scope`
are both-arms regression guards (the base already satisfies them; the
scope gate's arms were exercised by hand against the probe's uncommitted
delta and a reconstructed out-of-fence delta — Grounds §3), `suite-par`
and `seam-bench` are the standing guards. Measured arms (Grounds §2/§3):
base `hooks` 18 / `agent_loop` 77 / `subagents` 44 / `subagent_box` 30;
the reference arm 19 / 84 / 49 / 30.

### AC1 — lane `loop`: the run-end drain (gate `loop-run-end-drain`)

A `send_next_turn` message queued while a run is in flight — during a
MODEL call, a TOOL call, and the SCHEDULED post-run compaction — is
delivered the moment that run ends as the OPENING of the next outer
round: exactly ONE further model request carries it as the trailing user
message (after the run's final answer when there is one), the §I47 path
records it (`:message_start`/`:message_end` with the `CustomMessage`,
`custom_type "subagent-notify"`, ONE `custom_message` session entry), the
model is called on it, the round is an outer round of the SAME run, and
the queue is empty afterwards. Two queued messages drain FIFO in ONE
round, each delivered exactly once, with a mid-run `wake` still returning
false; pi's precedence stands at run end (steering opens, follow-ups open
on an empty steering drain, the next-turn queue drains after the opening
through `add_user_message`). `Hooks#next_turn_pending?` is a pure peek
(drains nothing); `Loop#wake`'s `@in_run` guard is byte-held; a run
ending with nothing pending makes NO further request; the idle wake-open
path (I48 §5.3) is unchanged (the wake-wiring pins stay green). The
frozen leg names (eight) exist and run clean; the two files hold their
floors (`hooks` ≥ 19, `agent_loop` ≥ 84). RED at the base on the peek
grep and runs=0.

### AC2 — lane `manager`: an owned record never meets the reaper — the race closed (gate `manager-owned-settle`)

`reap_run`'s FIRST statement routes an owned record to `reconcile_run`
(never a reaper leg), and `sweep_home` does not hand it one at all.
Driven deterministically at the exited-not-yet-settled point, `box_sweep`
settles the owned run `completed` with `success: true` in `result.json`,
`outstanding?` false, the `subagent-notify` queued on the hooks (body
`Background task completed: **<agent>**` + preview, `display: false`), and
the string "stale-run reconciliation" in NO file of the run dir;
`sweep_home` alone leaves the owned record byte-identical. The NON-OWNED
path is verbatim (I78 Law 2/3): the repair text stays, and
`test/session_succession_test.rb` (≥ 10) + `test/subagents_health_test.rb`
(≥ 11) stay green UNTOUCHED (outside the fence — the scope gate holds
that). `subagents` ≥ 49 and `subagent_box` ≥ 30 hold their floors.
RED at the base on the `reap_run` up-front tripwire — and behind it both
legs fail on the fabricated failure.

### AC3 — lane `manager`: the watcher's event queue (gate `manager-watcher-queue`)

Readers are armed ONCE per running record (the same live task across
watcher passes), a record settling by another path (the stop ladder here)
leaves no live reader and a cleared slot, the first exit is settled while
a sibling still runs (a both-arms pin), and the watcher exits with the
last record and is re-armed by the next spawn. No `Thread.new` in the
manager; the per-pass `read_tasks` fan-out (the sequential sibling wait's
vehicle) is gone (tripwire); an `Async::Queue` is the watcher's park and
its comment says so (truthfulness tripwire). The settle survives the
watcher's own reactor completing (the I107 post-reactor seat,
Specification M8): `test/architect_loop_test.rb` runs its 38 pins clean
UNTOUCHED (the live legs hang at the reference arm — a RED there is the
lost-settle defect, never a flake). RED at the base on the
fan-out tripwire and the armed-once leg.

### AC4 — both lanes: the notify contract and the frozen surface (gate `notify-contract`)

`notify_completion` is byte-identical to the base `ba6db1f` (the body
lines, the error line when not completed, the preview, `Run dir:` /
`Session file:`, `display: state != "completed"`); the settle's
critical-section order is the JUDGE FIX's (notify, broadcast, pipe
close); `NOTIFY_CUSTOM_TYPE` is untouched; the body-pinning suite outside
both fences (`test/architect_loop_test.rb`, ≥ 38) stays green. GREEN at
the base by design — a both-arms regression guard; a RED here means a
lane moved the pi-carried contract.

### AC5 — both lanes: the frozen scope + the standing guards (gates `scope`, `suite-par`, `seam-bench`)

At a lane seat the delta vs `ba6db1f` (committed + uncommitted tracked +
untracked, the disposable `t<NN>cache/` scratch excluded) lies INSIDE
that lane's own fence — read from the frozen ```lanes block at run time,
per lane (the branch name selects the fence; any other seat judges the
union); the two fences are disjoint by construction. Standing: the full
parallel suite green and count-agnostic, the seam-bench sentinel. GREEN
at the base by design (guards).

**Judging notes (frozen).** Judge each lane against ITS CONTRACT, not
byte-against the probe (Grounds §3 — `tmp/i124/wt` is one valid shape,
never committed, tear down post-integration). The leg NAMES are the
contract (the gates filter by name); the bodies are the builder's, held
to the "must prove" column of the Specification's tables. A re-seated
e2e pin that scripted the stranded notify is sanctioned when the report
names it. Lane-seat reds on `suite-par` re-run cold at the canonical seat
before adjudicating. The OQs (Grounds) are ratified or overturned at
verdict.


## The frozen gates (verbatim from the arch file's ```gates block — yours first)

### `manager-owned-settle`

```yaml
- id: manager-owned-settle
  ac: AC2
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC2 (lane manager, defect B-root) — an OWNED record never
    # converges through the reaper: sweep_home skips owned records AND
    # reap_run refuses one up front (routes it to reconcile_run ->
    # settle_run -> notify_completion). The race closed deterministically:
    # box_sweep at the exited-not-yet-settled point settles
    # completed/success:true with the notify queued and NO "stale-run
    # reconciliation" text anywhere in the run dir. The NON-OWNED repair
    # text stays verbatim (I78 Law 2/3).
    # Base RED class: both legs fail (the sweep flips the owned run failed).
    fail() { echo "FAIL manager-owned-settle: $1"; exit 1; }
    grep -q "Marked run failed by stale-run reconciliation." lib/tart/subagents/manager.rb || fail "the NON-OWNED stale-run repair text moved (I78 Law 2/3: the reaper's legs stay verbatim)"
    ruby - <<'RUBY' || exit 1
    lines = File.readlines("lib/tart/subagents/manager.rb")
    i = lines.index { |l| l =~ /^\s*def reap_run\b/ } or abort "FAIL manager-owned-settle: no def reap_run"
    indent = lines[i][/^\s*/].length
    body = lines[(i + 1)...lines.length].take_while { |l| l !~ /^\s{#{indent}}end\b/ }
    first = body.find { |l| !l.strip.empty? && !l.strip.start_with?("#") } or abort "FAIL manager-owned-settle: reap_run has an empty body"
    (first =~ /record\[:owned\]/ && first =~ /reconcile_run/) or abort "FAIL manager-owned-settle: reap_run does not refuse an owned record UP FRONT (its first statement must route an owned record to reconcile_run)"
    puts "REAP_RUN_REFUSES_UP_FRONT first_statement=#{first.strip}"
    RUBY
    run_leg() {
      floor=$1; file=$2; filter=$3; label=$4
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$file" -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "$label: not a clean 0F/0E run"; fi
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor (base RED class: the legs do not exist)"
    }
    run_leg 2 test/subagents_test.rb "/test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies|test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it/" "the owned-record refusal legs"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 49 ] || fail "the subagents pin set is not a clean >= 49-run hold (44 held + 5 new): runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagent_box_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 30 ] || fail "the subagent_box pin set is not a clean >= 30-run hold: runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/session_succession_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 10 ] || fail "the session_succession pins (I78/I98/I99/I101, untouched) are not a clean >= 10-run hold: runs='$runs'"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_health_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 11 ] || fail "the subagents_health pins (untouched) are not a clean >= 11-run hold: runs='$runs'"
    echo "MANAGER_OWNED_SETTLE_OK sweep=skips_owned reap_run=refuses_up_front race=settles_completed_and_notifies stale_run_text=non_owned_only"
  expect:
    exit_code: 0
    stdout_match: MANAGER_OWNED_SETTLE_OK
```

### `manager-watcher-queue`

```yaml
- id: manager-watcher-queue
  ac: AC3
  cwd: repos/tart
  timeout: 900
  cmd: |
    # I124 AC3 (lane manager, defect B-window) — the watcher's exit wait is
    # an event queue: readers armed ONCE per running record (tracked on the
    # record), the first EOF handled at once regardless of sibling pipes,
    # no reader leaking past a settle by another path, the watcher's
    # exit/re-arm lifecycle intact, no Thread.new (the reactor law).
    # Base RED class: the read_tasks fan-out (the sequential sibling wait's
    # vehicle) survives; the armed-once leg cannot exist.
    fail() { echo "FAIL manager-watcher-queue: $1"; exit 1; }
    [ "$(grep -c "Thread.new" lib/tart/subagents/manager.rb)" = "0" ] || fail "Thread.new in the manager (the watcher stays on the reactor)"
    [ "$(grep -c "read_tasks" lib/tart/subagents/manager.rb)" = "0" ] || fail "the per-pass read_tasks fan-out survives (the sequential sibling wait's vehicle — tripwire)"
    grep -q "Async::Queue.new" lib/tart/subagents/manager.rb || fail "the watcher has no event queue (Async::Queue — the bash tool's house idiom)"
    grep -qi "event queue" lib/tart/subagents/manager.rb || fail "the watcher comment does not describe the event-queue park (truthfulness)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/subagents_test.rb -n "/test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path|test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs|test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    if [ -z "$runs" ]; then printf '%s\n' "$out" | grep -E '^ +[0-9]+\) (Failure|Error):|^Tart::[A-Za-z]+Test#|Error:|Expected|Actual|runs, ' | head -16; fail "the watcher legs (armed once / first exit / lifecycle): not a clean 0F/0E run"; fi
    [ "$runs" -ge 3 ] || fail "the watcher legs: runs=$runs want >= 3 (base RED class: the armed-once leg does not exist)"
    echo "MANAGER_WATCHER_QUEUE_OK readers=armed_once no_leak=true first_eof=at_once no_thread_new=0 no_sequential_sibling_wait=0"
  expect:
    exit_code: 0
    stdout_match: MANAGER_WATCHER_QUEUE_OK
```

## The frozen gates (verbatim from the arch file's ```gates block — then the shared four)

### `notify-contract`

```yaml
- id: notify-contract
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I124 AC4 (both lanes, C1/C2) — the notify contract is byte-identical
    # (BRIEF §8): notify_completion is byte-for-byte the base's (the body
    # lines, the error line, the preview, display: state != "completed"),
    # the settle's critical-section order is the JUDGE FIX's (notify, then
    # the broadcast, then the pipe close), the custom type is untouched,
    # and the body-pinning suite OUTSIDE both fences stays green.
    # A both-arms REGRESSION GUARD: GREEN at the base by design.
    fail() { echo "FAIL notify-contract: $1"; exit 1; }
    grep -q 'NOTIFY_CUSTOM_TYPE = "subagent-notify"' lib/tart/subagents.rb || fail "the notify custom type moved (lib/tart/subagents.rb — outside both fences)"
    ruby - <<'RUBY' || exit 1
    path = "lib/tart/subagents/manager.rb"
    now = File.readlines(path)
    base = IO.popen(["git", "show", "ba6db1f:#{path}"], &:read).lines
    abort "FAIL notify-contract: the base #{path} is unreadable at ba6db1f" if base.empty?
    grab = lambda do |lines, name|
      i = lines.index { |l| l.match?(/^\s*def #{Regexp.escape(name)}\b/) } or abort "FAIL notify-contract: no def #{name}"
      indent = lines[i][/^\s*/].length
      j = ((i + 1)...lines.length).find { |k| lines[k].match?(/^\s{#{indent}}end\b/) } or abort "FAIL notify-contract: no end for #{name}"
      lines[i..j]
    end
    if grab.call(now, "notify_completion").join != grab.call(base, "notify_completion").join
      abort "FAIL notify-contract: notify_completion is not byte-identical to ba6db1f (the body lines and the display flag are the pi-carried contract, BRIEF §8)"
    end
    settle = grab.call(now, "settle_run").reject { |l| l.strip.start_with?("#") }.join
    order = ["notify_completion(record)", "signal_state_change", "close_exit_pipe(record)"].map do |needle|
      settle.index(needle) or abort "FAIL notify-contract: settle_run lost `#{needle}` (the JUDGE FIX: the notify queues inside the settle's critical section, before the broadcast and the pipe close)"
    end
    abort "FAIL notify-contract: the settle_run order moved (notify must precede the broadcast and the close)" unless order == order.sort
    puts "NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close"
    RUBY
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 38 ] || fail "the body-pinning architect_loop pins (outside both fences) are not a clean >= 38-run hold: runs='$runs'"
    echo "NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix"
  expect:
    exit_code: 0
    stdout_match: NOTIFY_CONTRACT_OK
```

### `scope`

```yaml
- id: scope
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I124 AC5 — scope, GENERATED from the frozen ```lanes block of the
    # arch file (the I32 carry-in: the lanes block is the source of truth —
    # nothing here re-lists a fence by hand). The seat's lane is read off
    # the branch name (lane/*-loop / lane/*-manager); any other seat (the
    # rehearsal base, the integration checkout) judges the UNION. The delta
    # vs ba6db1f = committed + uncommitted tracked (renames split, deletes
    # counted) + untracked files, the disposable t<NN>cache/ scratch
    # excluded; every path must be inside the selected fence.
    # A GUARD: GREEN at the base by construction (the tree is clean); its
    # arms were exercised by hand against the probe's uncommitted delta and
    # a reconstructed out-of-fence delta (Grounds §3).
    fail() { echo "FAIL scope: $1"; exit 1; }
    ARCH=/Users/eric/architect/spaces/20261009-pi-port/architecture/I124-subagent-notify-delivery.md
    BASE=ba6db1f
    br=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)
    case "$br" in lane/*-loop) lane=loop ;; lane/*-manager) lane=manager ;; *) lane= ;; esac
    fences=$(mktemp /tmp/t124fence.XXXXXX)
    ruby -ryaml - "$ARCH" > "$fences" <<'RUBY' || { rm -f "$fences"; fail "the frozen lanes block did not parse"; }
    text = File.read(ARGV[0])
    block = text[/^```lanes\n(.*?)^```/m, 1] or abort "no lanes block in the arch file"
    lanes = YAML.safe_load(block)
    abort "the lanes block is not a list of lanes" unless lanes.is_a?(Array) && lanes.size >= 2
    seen = {}
    lanes.each do |l|
      paths = l["touch"] or abort "lane #{l["name"]} declares no touch set"
      paths.each do |p|
        abort "the touch sets overlap on #{p} (the lane-separation law)" if seen[p]
        seen[p] = true
      end
      puts "FENCE_#{l["name"].upcase}='#{paths.join(" ")}'"
    end
    puts "FENCE_UNION='#{seen.keys.join(" ")}'"
    RUBY
    . "$fences"; rm -f "$fences"
    case "$lane" in
      loop) fence="$FENCE_LOOP" ;;
      manager) fence="$FENCE_MANAGER" ;;
      *) fence="$FENCE_UNION" ;;
    esac
    [ -n "$fence" ] || fail "no fence resolved for lane '${lane}'"
    delta=$(git diff --name-only --no-renames "$BASE" -- .; git status --porcelain -uall | grep '^??' | cut -c4-)
    outside=""
    n=0
    for f in $delta; do
      case "$f" in t[0-9]*cache/*) continue ;; esac
      n=$((n + 1))
      found=0
      for t in $fence; do [ "$f" = "$t" ] && found=1; done
      [ "$found" = 1 ] || outside="$outside $f"
    done
    [ -z "$outside" ] || fail "delta outside the lane '${lane:-union}' fence:$outside"
    echo "SCOPE_OK lane=${lane:-union} delta_files=$n fences=generated_from_lanes_block overlap=none"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

### `suite-par`

```yaml
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC5 (carried) — carried from I123's frozen fence byte-for-byte apart from the
    # era swap (t123cache -> t124cache), the arm label and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t124cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T124_CACHE:-$PWD/t124cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
    if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
      echo "CACHE_HIT key=$ck_k"
      pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
    else
      echo "CACHE_MISS key=$ck_k"
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
      pec=$?
      echo "$pec" > "$ck_e"
      pout=$(cat "$ck_t")
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=subagent-notify-delivery runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
```

### `seam-bench`

```yaml
- id: seam-bench
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # ARCHITECT.md's per-repo verification gate, second leg: the seam bench.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL seam-bench: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | tail -1 | grep -q '^SEAM_BENCH_OK' || { echo "FAIL seam-bench: no SEAM_BENCH_OK"; exit 1; }
    echo "SEAM_BENCH_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SEAM_BENCH_SENTINEL
```
## Effort call

- Effort HIGH, one builder, this single lane. A self-contained change with pre-verified legs and hermetic, fixture-driven pins; no cross-lane coordination — the other lane's files are simply not yours. Nothing here needs a long-running sweep; every command in this prompt is bounded.

## Builder Report

### loop

### lane loop — I124 subagent-notify-delivery (repo tart, base ba6db1f, branch lane/I124-subagent-notify-delivery-loop)

Working tree left DIRTY (uncommitted). `git status --porcelain -uall`:
```
 M lib/tart/agent/loop.rb
 M lib/tart/hooks.rb
 M test/agent_loop_test.rb
 M test/hooks_test.rb
?? t124cache/…par-c1.ec / .log   (the suite-par gate's own disposable cache; scope-excluded by the gate's rule)
```
`git diff --stat`: 4 files changed, 344 insertions(+), 21 deletions(-). NO commits, NO git writes.

### Per-AC status

| AC | status | evidence |
|---|---|---|
| AC1 (lane loop, gate loop-run-end-drain) | PASS | gate GREEN at this seat (below); 8 frozen legs exist and run clean; floors hooks ≥ 19 (19), agent_loop ≥ 84 (84) |
| AC4 (notify-contract, shared) | PASS | NOTIFY_BUILDER_OK + NOTIFY_CONTRACT_OK, exit 0; architect_loop 38/541 untouched |
| AC5 (scope / suite-par / seam-bench, shared) | PASS | SCOPE_OK lane=loop delta_files=4; SUITE_PAR_OK runs=1865 wall=82s; SEAM_BENCH_OK |
| AC2/AC3 (lane manager's gates) | RED AT THIS SEAT BY CONSTRUCTION | its legs do not exist here — never a reason to touch its files |

### Base measured at this seat (pre-change, cold, `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`)

| file | runs/assertions | F/E |
|---|---|---|
| hooks | 18 runs, 45 assertions | 0/0 |
| agent_loop | 77 runs, 390 assertions | 0/0 |
| subagents_wake_wiring | 6 runs, 155 assertions | 0/0 |
| subagents_e2e | 12 runs, 264 assertions | 0/0 |
| loop | 15 runs, 28 assertions | 0/0 |
| architect_loop | 38 runs, 541 assertions | 0/0 |

All match the brief's measured base exactly.

### What changed, per spec item

| item | file | change |
|---|---|---|
| L1 | lib/tart/hooks.rb | +`Hooks#next_turn_pending?` (the frozen name): `!@next_turn.empty?` — a pure read, no drain/append/emit, no lock. `pending_next_turn` untouched (still the only drain); `send_next_turn` untouched. |
| L2 | lib/tart/agent/loop.rb | Exit check `break if held.empty?` → `break if held.empty? && !next_turn_pending?`. The opening arm: `opening = first ? @wake_opening : next_turn_pending?` then `drain_next_turn_messages if opening; break if opening && @new_messages.size == before` — the existing `@wake_opening` arm generalized; raced-empty → break with NO model call. Private `Loop#next_turn_pending?` helper (`@hooks ? @hooks.next_turn_pending? : false`) beside the drain family. |
| L3 | (no code) | Precedence/exactly-once unchanged: one drain family (`drain_next_turn_messages`, reached from `add_user_message` per added message or the opening arm); the peek never drains, so nothing can duplicate. |
| L4 | lib/tart/agent/loop.rb | `wake`: `return false if @in_run` BYTE-HELD; the drain-then-restore emptiness check replaced by the pure peek (`!@hooks&.next_turn_pending? && !queued_messages? && !steer_inbox_pending?` → return false); the re-queue lines deleted. Idle wake-open path behavior-unchanged. |
| L5 | lib/tart/agent/loop.rb | `running?` and `wake` comments now describe the run-end delivery; the sentence ending "add_user_message drain instead" is gone (only occurrence in the repo's lib except supervisor.rb:191 — OUTSIDE the fence, untouched, flagged under open questions). |
| L6 | test/hooks_test.rb (+1), test/agent_loop_test.rb (+7) | The eight frozen legs, all bodies proving the "must prove" column. Real `Hooks` + real `Agent::Session::Recorder` everywhere the session entry is asserted (read from the file via `Agent::Session.load_entries`). |

### The eight legs (frozen names) — filtered runs (verbatim)

```
ruby -Ilib -Itest test/hooks_test.rb -n "/test_next_turn_pending_is_a_pure_peek_that_drains_nothing/"
→ 1 runs, 18 assertions, 0 failures, 0 errors, 0 skips
ruby -Ilib -Itest test/agent_loop_test.rb -n "/…model_call…|…tool_call…|…post_run_compaction…/"
→ 3 runs, 37 assertions, 0 failures, 0 errors, 0 skips
ruby -Ilib -Itest test/agent_loop_test.rb -n "/…fifo_exactly_once|…steering_opens_the_round…|…follow_up_opens_the_round…|…nothing_pending_makes_no_extra_request/"
→ 4 runs, 33 assertions, 0 failures, 0 errors, 0 skips
(7 legs together, 3 consecutive cold repetitions: 7 runs, 88 assertions, 0F/0E — every time)
```

Determinism notes (for the record): the three busy shapes gate on `@server.request_count` via `await(@server, …)` — the I103 arrival gate — never on sleeps for synchronisation; the in-flight windows are the fixtures themselves (slow_stream chunks, a real `bash` tool running `sleep 0.5`, the slow summarization stream, a 0.5 s `on_tool_call` consult for the steering leg's wind-down — the SleepTool fixture idiom). The idle leg's absence proof uses the sanctioned bounded settle (0.2 s) then gates on `@server.request_count == 1`.

### Gate runs (exact commands + verbatim results, this seat)

1. `loop-run-end-drain` (gate body verbatim, run as a script from the worktree root):
```
LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once idle=no_request   (exit 0)
```
2. `notify-contract` (gate body verbatim):
```
NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close
NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix   (exit 0)
```
3. `scope` (gate body verbatim):
```
SCOPE_OK lane=loop delta_files=4 fences=generated_from_lanes_block overlap=none   (exit 0)
```
(ran twice: before and after `t124cache/` appeared — GREEN both times)
4. `suite-par` (the standing prefix; gate script with the era-swapped cache):
```
ARM=lane/I124-subagent-notify-delivery-loop want=FINDING
CACHE_MISS key=ba6db1f…par-c1
COVERAGE_OK runs=1865 enum=1865
PARALLEL_OK runs=1865 assertions=13659 failures=0 errors=0 skips=5 workers=8 wall=82.7s
PARALLEL_LEG runner_wall=82s (budget 150s)
SUITE_PAR_OK arm=subagent-notify-delivery runs=1865 finding=never-a-target parallel_wall=82s   (exit 0)
```
(a direct cold `rake test:par` before the gate also printed `PARALLEL_OK runs=1865 assertions=13659 failures=0 errors=0 skips=5 workers=8 wall=41.2s` + `COVERAGE_OK runs=1865 enum=1865`)
5. `seam-bench`: `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`, exit 0.

### Post-change cold holds (all in-fence + the untouched-fence proofs)

| file | command (prefix as above) | result | floor |
|---|---|---|---|
| hooks | `… ruby -Ilib -Itest test/hooks_test.rb` | 19 runs, 50 assertions, 0F/0E | ≥ 19 ✓ |
| agent_loop | `… ruby -Ilib -Itest test/agent_loop_test.rb` (3 consecutive cold runs) | 84 runs, 478 assertions, 0F/0E — every time | ≥ 84 ✓ |
| subagents_wake_wiring | `… test/subagents_wake_wiring_test.rb` | 6 runs, 155 assertions, 0F/0E (byte-identical to base) | ≥ 6 ✓ |
| subagents_e2e | `… test/subagents_e2e_test.rb` | 12 runs, 264 assertions, 0F/0E (byte-identical to base) | ≥ 12 ✓ |
| architect_loop (UNTOUCHED) | `… test/architect_loop_test.rb` | 38 runs, 541 assertions, 0F/0E (byte-identical to base) | ≥ 38 ✓ |
| loop (UNTOUCHED, outside fence) | `… test/loop_test.rb` | 15 runs, 28 assertions, 0F/0E (byte-identical to base) | — |

### Deviations (itemized)

1. NONE against the frozen Specification, gates, fences, or rulings. The `@in_run` guard is byte-held; the peek name is `next_turn_pending?`; no new gem/deps/timer/poll/`agent_end` re-kick; no `Gemfile*`/`bench/**`/`CHANGELOG.md` change; no excluded file touched.
2. Hazard 1 (e2e stranded-notify pin re-seat) proved VACUOUS at this seat: all 12 e2e pins read pre-change; none scripts a stranded notify. The async notify pins (leg B, E2) ride print mode, where the Manager gets no kernel (`Subagents.register` passes neither kernel nor agent on print boots) so `kick_wake` no-ops and the `drain`/`reconcile_outstanding` settler records the session tail — the defect-A delivery path never engages there. `test/subagents_e2e_test.rb` is UNTOUCHED (12/264 = base exactly). Named per the hazard's reporting duty; no pin re-seated.
3. `test/subagents_wake_wiring_test.rb` and `test/subagents_e2e_test.rb` carry NO delta (in-fence permission, not an obligation — the 8 legs live in hooks_test/agent_loop_test per the frozen L6 table). The final delta is exactly 4 paths, all in the fence.
4. The steering leg drives "steering at run end opens the round" deterministically via an all-terminate batch whose `on_tool_call` consult sleeps 0.5 s (the SleepTool fixture idiom), so the steering reaches the exit check's `held` arm instead of racing a microsecond wind-down window; the shape also holds at the base (verified by reading the base path — the held arm is base behavior; no base run was executed for this pin).
5. Scratch left in the worktree: `t124cache/` (created by the suite-par gate itself; the gate's own rule excludes `t[0-9]*cache/*` from the scope delta — scope re-run GREEN after it appeared). Gate scripts live OUTSIDE the worktree at `../gate-scripts/`.

### Open questions (none blocking)

- `lib/tart/subagents/supervisor.rb:191` still carries the comment "queued ask rides the next add_user_message drain" — a doc-truthfulness residue of the pre-I124 busy-parent shape (the ask now delivers at run end like the completion notify). OUTSIDE this lane's fence (named exclusion) — untouched, flagged for the architect only.
- suite-par runs=1865 is the FINDING value recorded at this seat (base-seat count not re-measured in this run; the gate is count-agnostic).

STATUS: COMPLETE

### manager

### Per-AC status

| AC | lane | status | evidence |
|---|---|---|---|
| AC2 (owned records never meet the reaper) | manager | GREEN | gate `manager-owned-settle` ec=0 (verbatim output below); `subagents` 49/383, `subagent_box` 31/134, `session_succession` 10/180 (untouched), `subagents_health` 11/104 (untouched), all 0F/0E |
| AC3 (the watcher's event queue + M8 post-reactor settle) | manager | GREEN | gate `manager-watcher-queue` ec=0; `architect_loop` 38/541 clean in 4 cold `timeout 120` runs (untouched file, live legs never hung) |
| AC4 (notify contract, shared) | both | GREEN at this seat | gate `notify-contract` ec=0: `NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close` |
| AC5 (scope + standing guards, shared) | both | GREEN at this seat | `SCOPE_OK lane=manager delta_files=3`; `SUITE_PAR_OK runs=1863 … wall=40.7s`; `SEAM_BENCH_SENTINEL` |

### Delta (uncommitted working tree; `git log ba6db1f..HEAD` = 0 entries)

| file | change |
|---|---|
| `lib/tart/subagents/manager.rb` | (M1) `sweep_home` reap call site: `reap_run(record) if record && !record[:owned]` + comment. (M2) `reap_run` FIRST statement `return reconcile_run(record) if record[:owned]` + comment; legs (a)–(d), `adopt_terminal_disk`, `reap_dead_repair` and its text byte-verbatim. (M3) `ensure_watcher` creates one `Async::Queue` per watcher instance (`@exits`); new `arm_exit_reader` — ONE transient reader per RUNNING record, armed ONCE, tracked on `record[:exit_reader]`, parks on `exit_pipe.readpartial(1)` (rescuing `EOFError`/`Errno::EIO`/`IOError`) and pushes the record into the queue; `watch_loop` parks on `@exits.pop(timeout: POLL_INTERVAL)` with `rescue Async::Cancel`, then the UNCHANGED per-pass re-scan (`poll_once`, `enforce_deadline`, `exited?` → `settle_run`/`reap_run`); the `read_tasks` fan-out + per-pass re-arm deleted (4 occurrences → 0); `close_exit_pipe` stops the record's reader FIRST, then closes the pipe and clears the slot. No `Thread.new` (0 before, 0 after). (M4) `exit_reader: nil` added to the spawn record and `disk_find`'s synthesized record only; the lookup untouched. (M5) doc truthfulness: `ensure_watcher`/`watch_loop`/`arm_exit_reader`/`sweep_home`/`kick_wake`/`close_exit_pipe`/`wait_task_quietly`/`stop_task_quietly` comments + the stale class-level "plain thread" line; the "event queue" description present. `settle_run`, `notify_completion`, `enforce_deadline`, the stop ladder, `drain`/`reconcile_outstanding`, `box_sweep`, `POLL_INTERVAL`, the on-disk vocabulary: untouched |
| `test/subagents_test.rb` | +5 legs, the frozen names: `test_box_sweep_between_the_exit_and_the_settle_completes_the_owned_run_and_notifies`, `test_the_reaper_refuses_an_owned_record_and_the_fleet_sweep_skips_it` (both deliberately BARE-seat — `ensure_watcher` arms nothing there, so the exited child sits in the race window deterministically), `test_exit_readers_are_armed_once_and_never_leak_past_a_settle_by_another_path`, `test_the_watcher_settles_the_first_exit_at_once_while_a_sibling_still_runs`, `test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn` (Sync reactor), + 1 helper `await_armed_reader`. No existing test touched |
| `test/subagent_box_test.rb` | +1 optional pin (sanctioned by M7): `test_box_sweep_over_an_owned_exited_not_settled_run_reports_a_change` — `box_sweep` returns true over an owned exited-not-settled record and no stale-run text lands. No existing pin touched |

### Gate runs (exact commands, verbatim results)

`bash <gate-script transcribed verbatim from the gates block>` from the lane worktree:

```
REAP_RUN_REFUSES_UP_FRONT first_statement=return reconcile_run(record) if record[:owned]
MANAGER_OWNED_SETTLE_OK sweep=skips_owned reap_run=refuses_up_front race=settles_completed_and_notifies stale_run_text=non_owned_only   (ec=0)
MANAGER_WATCHER_QUEUE_OK readers=armed_once no_leak=true first_eof=at_once no_thread_new=0 no_sequential_sibling_wait=0   (ec=0)
NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close
NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix   (ec=0)
SCOPE_OK lane=manager delta_files=3 fences=generated_from_lanes_block overlap=none   (ec=0)
PARALLEL_OK runs=1863 assertions=13616 failures=0 errors=0 skips=5 workers=8 wall=40.7s
COVERAGE_OK runs=1863 enum=1863
PARALLEL_LEG runner_wall=40s (budget 150s)
SUITE_PAR_OK arm=subagent-notify-delivery runs=1863 finding=never-a-target parallel_wall=40s   (ec=0)
SEAM_BENCH_OK        (via `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb`, ec=0 → SEAM_BENCH_SENTINEL)
```

### Per-file cold runs (the prompt's verification commands, `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`)

| file | base | this seat | runs |
|---|---|---|---|
| `subagents_test.rb` | 44 / 335 | **49 / 383** 0F/0E | ×2 (both clean, 35.9s) |
| `subagent_box_test.rb` | 30 / 128 | **31 / 134** 0F/0E | ×2 (both clean, 2.1s) |
| `architect_loop_test.rb` (untouched, M8 proof, `timeout 120`) | 38 / 541 | **38 / 541** 0F/0E | ×4 cold, all clean, never hung |
| `session_succession_test.rb` (read-only) | 10 / 180 | **10 / 180** 0F/0E | gate + standalone |
| `subagents_health_test.rb` (read-only) | 11 / 104 | **11 / 104** 0F/0E | gate + standalone |
| `subagents_e2e_test.rb` (the OTHER lane's file — green through my change) | 12 / 264 | **12 / 264** 0F/0E | standalone |

Name-filtered gate legs: owned-settle filter → `2 runs, 29 assertions, 0 failures, 0 errors, 0 skips`; watcher filter → `3 runs, 19 assertions, 0 failures, 0 errors, 0 skips`.

### M8 evidence (the settle survives the watcher's own reactor) — no bounds override needed

The owner's M8 override ruling was NOT triggered: the whole fix is inside `lib/tart/subagents/manager.rb`. Measurements:

- BEFORE (base `ba6db1f`): `timeout 120 env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb` → `38 runs, 541 assertions, 0 failures, 0 errors, 0 skips` (2.698s).
- AFTER (my watcher): same command → `38 runs, 541 assertions, 0 failures, 0 errors, 0 skips` ×4 (2.70–2.77s). No leg ever hung.
- Mechanism, verified against the locked async 2.46.0 source and a script-side `prepend` probe (no lib edits): `Async::Cancel < Exception` (async-2.46.0 `lib/async/cancel.rb:8`), NOT a `StandardError`. At the post-reactor seat, when the run task completes, the unfinished transient watcher moves up to the root (`Node#consume`) and `Scheduler#run_once → finished? → stop` injects `Async::Cancel` AT THE WATCHER'S PARK. Probe at base: `settle_run` executes ON THE WATCHER FIBER (same thread, different fiber, scheduler present) AFTER the run task completed and BEFORE `Async do … end` returns — the base survives because its park (`wait_task_quietly`) swallows that Cancel and the re-scan becomes the final settle pass. A pop park without that rescue (the reference arm's shape) unwinds the watcher → lost settle → the live legs hang. My `rescue Async::Cancel` around the pop reproduces the base's swallow exactly; the settle never depends on the reader→push hop: a dropped hop degrades to the pop timeout or the cancel rescue, and in both cases the re-scan observes the exit via `exited?` and settles on the watcher fiber.
- Property (ii): `Task#alive?` is false for a cancelled/dead task (`finish!` nils `@fiber`), so a reader left behind by a completed reactor never blocks re-arm; leg `test_the_watcher_exits_with_the_last_record_and_rearms_on_the_next_spawn` pins the watcher side, and `arm_exit_reader`'s guard re-arms on the next live watcher (proven by the same 38/541 live legs, where the wake turns run on a different reactor).

### Probe-measured facts recorded during the work (scratch `t124cache/`, removed post-verification)

- Reader-arm ordering: the arm's slot assignment lands ONE scheduler hop after `spawn_run` returns (probe trace: `ensure_watcher exit` at t=0.0091, `arm_exit_reader exit slot=<Task>` at t=0.0092) — the reader's eager resume parks in the pipe read and hands control through the event loop. This is why `await_armed_reader` (bounded 10s state poll, 0.02s step) gates the armed-once leg instead of an immediate read.
- Reader stability: same task object, `alive?=true`, queue size 0 (no spurious pushes) across 1.2s of passes with the child alive.

### Deviations (itemized)

1. **No bounds override.** The sanctioned M8 out-of-fence edit was not needed; no file outside the 3-path fence was touched (`git diff --name-only ba6db1f` = exactly the fence; every named exclusion byte-identical; proven by the scope gate + explicit `git diff --stat` over the exclusion list, empty).
2. **Leg `test_exit_readers_are_armed_once…` elapses 2.5 × `POLL_INTERVAL` with one `sleep`.** The window IS the assertion (a negative — the reader is not re-armed across passes); it is not event synchronisation and adds no timing threshold (OQ-2 respected: no latency bounds anywhere).
3. **`await_armed_reader` helper** (bounded state poll) — see probe facts above; the arm has no signal seam, so a poll on the observable slot is the only deterministic gate.
4. **`wait_terminal` returns nil by design** (`Test.await_event` uses a bare `return if yield`), so the new legs call it for its settling side effect and assert the state on the `runs` snapshot — matching the file's existing leg style.
5. **Optional box pin added** — explicitly sanctioned by M7 ("may gain a pin").

### Open questions

- None blocking. Recorded for the judge: a reader whose push races a settle leaves a stale queue item; the watcher's re-scan skips terminal records, so it is a harmless wake, and the next pass re-arms at the normal cadence — base-equivalent per hazard (2), no new spin introduced (probe: queue size stayed 0 with a live child across passes).

STATUS: COMPLETE

## Verdict

- **Judged in a fresh session 2026-12-08 (pre-integration at both lane seats and the canonical staged seat, then post-integration against the integrated tip `c2f45fe`).** Judged against the frozen CONTRACT (freeze `ff1ceaa`, Grounds + Specification M1–M8 + the prose ACs + the ```gates block), never byte-against the probe. Evidence files: `build/gate/I124-subagent-notify-delivery-20261208T014218.949553.md` (base arm), `…T014435.791794.md` (lane loop seat), `…T022240.604163.md` (lane manager seat), `…T023501.488861.md` (canonical staged union), `…T024247.129395.md` (integrated tip) + the judge's own transcripts, diffs, probes and wedge dumps under `build/gate/I124-judge/`.

## Mechanical post-flight (by command, at judge start)

- `architect verify subagent-notify-delivery` — 7/8: (a) frozen untouched, (b) no builder commits, (c) report exists — PASS ×both lanes; (d) in-bounds PASS manager, **FAIL lane `loop`** — on exactly the two untracked `t124cache/…par-c1.{ec,log}` files the `suite-par` gate itself writes (the frozen scope gate's `t[0-9]*cache/*` rule excludes them and read `SCOPE_OK lane=loop delta_files=4`; the CLI's in-bounds check has no such exemption). The disposable era cache was copied to `build/gate/I124-judge/loop-seat-t124cache-builder/` and deleted per the gate's own instruction ("disposable — delete before integrate if the bounds check balks"); re-run pre-integrate: **8/8 PASS**. No `--accept-bounds` was passed (the touch-set is not the defect and the lane never wrote outside it).
- `git diff ff1ceaa HEAD -- architecture/I124-subagent-notify-delivery.md` — frozen region (lines 1–588, through the ```gates closing fence) **byte-identical** at judge start, after both evidence transcriptions, and at HEAD; the only post-freeze deletions in the whole file are the 4 Builder-Prompt + 5 Builder-Report template comment lines (`cmp` by region). Builder Prompt byte-identical to the recorded one.
- `git -C <lane wt> log ba6db1f..` — EMPTY in both lane worktrees (HEAD == `ba6db1f`; dirty only): loop exactly 4 of its 6 fence paths (+344/−21: `lib/tart/agent/loop.rb`, `lib/tart/hooks.rb`, `test/agent_loop_test.rb`, `test/hooks_test.rb`), manager exactly its 3-path fence (+313/−50). Lanes committed nothing.
- Driver fact (a) honored: lane `loop` judged from its delta + report; the harness's `failed` label on run `01a254aa` is the live 13th instance of defect B (`notes/driver-20261208T0835Z-I124-builders-settled-loop-mislabeled.md`), never a lane fact.

## Disagreement rulings (PHASE 0)

Neither lane raised a PHASE 0 disagreement. Every deviation/note the two reports recorded is ruled on:

lane `loop`:
1. **"NONE against the frozen Specification" — ACCEPT.** Re-read in the diff: `return false if @in_run` byte-held; `Hooks#next_turn_pending?` is `!@next_turn.empty?` (pure, lock-free, no drain); the exit check gains only `&& !next_turn_pending?`; the opening arm is the existing `@wake_opening` arm generalized (`opening = first ? @wake_opening : next_turn_pending?`, raced-empty → break with no model call); no `agent_end` hook, timer, poll, gem or fence-external file.
2. **Hazard 1 (e2e stranded-notify pin re-seat) vacuous — ACCEPT.** No e2e pin scripts the stranded notify; `test/subagents_e2e_test.rb` (12/264) and `test/subagents_wake_wiring_test.rb` (6/155) are byte-untouched and green at every seat — in-fence permission, not an obligation.
3. **The 0.5 s consult/SleepTool windows and the 0.2 s idle settle window — ACCEPT.** Arrival is gated on the mock server's `request_count` (the I103 gate), never on a sleep; the windows are the span over which a precedence or a NEGATIVE is asserted (the idle window is L6's own "short settle window").
4. **`lib/tart/subagents/supervisor.rb:191` comment residue — ACCEPT as out-of-fence**, recorded below as a residual (a named exclusion; not this lane's to edit).
5. **The report's `architect_loop 38/541` claim — ACCEPT** (consistent with the judge's 6/6 at the tip; the leg's intermittent TEARDOWN wedge in Judge finding 2 is base-reproduced, not the lane's).

lane `manager`:
6. **"No bounds override" — ACCEPT, and VERIFIED** (see the adjudication below).
7. **The armed-once leg's `sleep(POLL_INTERVAL * 2.5)` — ACCEPT:** the elapse IS the assertion (one reader object alive across passes — a negative over the cadence), not event synchronisation, no latency threshold (OQ-2 respected).
8. **`await_armed_reader` (bounded 10 s state poll, 0.02 s step) — ACCEPT:** the arm has no signal seam; the poll is on the observable slot with a belt — the file's `await` idiom.
9. **`wait_terminal` nil-return style — ACCEPT** (no criterion rides on its return; the state is asserted on the snapshot).
10. **The optional box pin — ACCEPT** (sanctioned verbatim by M7).
11. **The stale-queue-item note — ACCEPT:** the popped value is only a wake; the re-scan reads `@runs`, so a push that races a settle is a harmless wake (hazard 2 — no new spin).

## OQ rulings (the frozen "Open questions for the judge")

- **OQ-1 ACCEPT** — `Hooks#next_turn_pending?` is the frozen name and the delivered one; pure read (`!@next_turn.empty?`), `pending_next_turn` stays the only drain.
- **OQ-2 ACCEPT** — "first EOF at once" is proven by the armed-once/no-leak leg plus the two structural tripwires (`read_tasks` 4→0; the "event queue" comment), with the first-exit leg named a both-arms pin; the delivered bodies match that shape.
- **OQ-3 ACCEPT** — `wire-golden` / `oracle-pins` not carried: no lane touches the wire, the tool schemas or the recorder (the 7-file diffstat against the exclusion list is empty); unmeasured at this base, so the next spec at this base re-measures before re-carrying.
- **OQ-4 ACCEPT** — the negative reference was NOT inherited: the delivered watcher's park (`@exits.pop(timeout: POLL_INTERVAL)`) rescues `Async::Cancel` into the FINAL re-scan pass — the base's `wait_task_quietly` swallow reproduced by design (`Async::Cancel < Exception`, so a bare `rescue` would have unwound it), and the reader→push hop is only a wake, never the settle vehicle. Proven: `test/architect_loop_test.rb` 38/541 clean ×4 (builder, `timeout 120`) + ×6 (judge, bounded, at the integrated tip) + inside every gate run; `test/subagents_e2e_test.rb` 12/264 untouched; the full suite. Caveat recorded as Judge finding 2: the base itself carries an intermittent TEARDOWN wedge on the escalation leg — not a lost settle — so the frozen premise "a leg that never returns is … never a flake" holds for the SETTLE, not for the harness's teardown.

## Acceptance Criteria integrity

Frozen sections unchanged since the freeze — re-proven bytewise at judge start, after evidence, and at HEAD (`build/gate/I124-verify*.txt`). Both Builder Reports transcribed VERBATIM (`4576b3c` loop, `feb2177` manager; `cmp` clean modulo the surrounding blank lines). The judge wrote to no lane worktree except deleting the gate's own disposable `t124cache/` (copies kept) and ran every probe from OUTSIDE the seats (`build/gate/I124-judge/probe/`, loaded by absolute path).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once idle=no_request` at the loop seat, the staged union and the integrated tip; the eight frozen legs exist (hooks 1 + agent_loop 7) and run clean; floors `hooks` 19/50, `agent_loop` 84/478; RED at the base on "Hooks has no non-draining next-turn peek" | §5.1 (signal-delivery mechanism), §8 (ONE parity deviation itemized below — Judge finding 1) | PASS |
| AC2 | `MANAGER_OWNED_SETTLE_OK sweep=skips_owned reap_run=refuses_up_front race=settles_completed_and_notifies stale_run_text=non_owned_only` with `REAP_RUN_REFUSES_UP_FRONT first_statement=return reconcile_run(record) if record[:owned]`; `subagents` 49/383, `subagent_box` 31/134 (≥30), `session_succession` 10/180 + `subagents_health` 11/104 UNTOUCHED; RED at the base on the up-front tripwire | §5.1 (spawn/reap mechanism), I78 Law 2/3 held verbatim for non-owned records | PASS |
| AC3 | `MANAGER_WATCHER_QUEUE_OK readers=armed_once no_leak=true first_eof=at_once no_thread_new=0 no_sequential_sibling_wait=0`; M8 inside the fence — `architect_loop` 38/541 clean ×6 bounded at the tip; RED at the base on "the per-pass read_tasks fan-out survives" | §5.1, I103/I107 reactor law (no `Thread.new`, transient watcher on the host reactor) | PASS |
| AC4 | `NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close` + `NOTIFY_CONTRACT_OK` at every seat; `NOTIFY_CUSTOM_TYPE` untouched; the body-pinning suite 38/541 green | §8 (the notify's wire/session shape byte-held; the JUDGE FIX order intact) | PASS |
| AC5 | `SCOPE_OK lane=union delta_files=7` (loop seat `delta_files=4`, manager seat `delta_files=3`, base `delta_files=0`); `SUITE_PAR_OK runs=1871` 0F/0E/5S, wall 32.8 s at the integrated tip (a FINDING: base 1857 + 8 loop + 6 manager, closing the lane arithmetic exactly — loop seat 1865, manager seat 1863); `SEAM_BENCH_SENTINEL` | §2 (scope laws: the ```lanes block the single source; the fences disjoint) | PASS |

## Gate evidence (all arms, cold)

- **Base arm** (`repos/tart` @ `ba6db1f` clean; suite CACHE_HIT on the rehearsal's own cold key): 4 GREEN / 3 RED — exactly the designed vector and the rehearsal's discriminators: `loop-run-end-drain` "Hooks has no non-draining next-turn peek (base RED class)"; `manager-owned-settle` "reap_run does not refuse an owned record UP FRONT (its first statement must route an owned record to reconcile_run)"; `manager-watcher-queue` "the per-pass read_tasks fan-out survives"; GREEN `notify-contract`, `scope` (`delta_files=0`), `suite-par` (`runs=1857`, 43.9 s), `seam-bench`.
- **Lane seats** (cold — the loop builder's `t124cache/` removed first so `suite-par` was a CACHE_MISS): loop = its gate GREEN (`LOOP_RUN_END_DRAIN_OK`), `notify-contract` GREEN, `scope` GREEN (`lane=loop delta_files=4`), `suite-par` GREEN (`runs=1865`, wall 82 s), `seam-bench` GREEN, the two manager gates RED BY CONSTRUCTION on their base discriminators; manager = its two gates GREEN, `notify-contract` GREEN, `scope` GREEN (`lane=manager delta_files=3`), `suite-par` GREEN (`runs=1863`, wall 42 s), `seam-bench` GREEN, `loop-run-end-drain` RED BY CONSTRUCTION. Every cross-lane red re-proven GREEN at the canonical seat below (the pre-declared class, never amended).
- **Canonical seat, both lanes staged** (7 paths = the union, file-for-file identical to the lane trees): 6/7 GREEN + `suite-par` **TIMED OUT at 600 s** (CACHE_MISS; worker-0 never finished — its shard carries `test_live_escalation_round_trip_replies_on_the_leaf_request_id`, the base-reproduced intermittent wedge of Judge finding 2; attribution probable, not certain — the same file ran 38/541 clean inside the same run's `notify-contract`). The same gate `cmd` re-run cold: `SUITE_PAR_OK runs=1871` 0F/0E/5S, 33.9 s (`build/gate/I124-judge/04-canonical-staged-suite-par-rerun1.txt`).
- **Integrated tip `c2f45fe`** (`repos/tart` on `project/subagent-notify-delivery`, porcelain clean): **ALL SEVEN GREEN, cold** (suite CACHE_MISS): `LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once idle=no_request`; `REAP_RUN_REFUSES_UP_FRONT first_statement=return reconcile_run(record) if record[:owned]` + `MANAGER_OWNED_SETTLE_OK sweep=skips_owned reap_run=refuses_up_front race=settles_completed_and_notifies stale_run_text=non_owned_only`; `MANAGER_WATCHER_QUEUE_OK readers=armed_once no_leak=true first_eof=at_once no_thread_new=0 no_sequential_sibling_wait=0`; `NOTIFY_BUILDER_OK notify_completion=byte_identical_to_ba6db1f settle_order=notify<broadcast<close` + `NOTIFY_CONTRACT_OK builder=byte_identical_to_base custom_type=subagent-notify settle_order=judge_fix`; `SCOPE_OK lane=union delta_files=7 fences=generated_from_lanes_block overlap=none`; `ARM=project/subagent-notify-delivery` / `COVERAGE_OK runs=1871 enum=1871` / `PARALLEL_OK runs=1871 assertions=13725 failures=0 errors=0 skips=5 workers=8 wall=32.8s` / `SUITE_PAR_OK arm=subagent-notify-delivery runs=1871 finding=never-a-target parallel_wall=32s`; `SEAM_BENCH_SENTINEL`. Explicit bounded re-proofs at the tip: `architect_loop_test.rb` 38/541 ×6/6, `subagents_e2e_test.rb` 12/264, `subagents_wake_wiring_test.rb` 6/155.

## Judge findings (measured this session, both arms)

1. **ONE parity deviation — ITEMIZED (BRIEF §8); the Grounds expected an empty table.** The run-end drain (plan A5, Specification L2/L3) treats every `send_next_turn` message as turn-triggering, but pi splits its custom messages by `triggerTurn`: the subagent notify is `triggerTurn: true` (I48), while the I123 architect-driver playbook re-send is **`triggerTurn: false` — "a child wake resumes the driver"** (`repos/pi-extensions/architect-loop.ts:640-646` @ `6576da6`; the port's own comment `architect_loop.rb:698-705`: "queue only; … a re-send never opens a turn by itself"). Judge probe (`build/gate/I124-judge/probe/playbook_self_turn_probe_test.rb`, the harness's own background-reactor shape, the hook byte-shaped on `architect_loop.rb:704-707`, a scheduled post-run compaction): **base = 2 requests, the playbook still pending after the run, 1 assistant message; the delivered arm (loop seat and the integrated tip) = 3 requests, 2 assistant messages, the playbook delivered as an UNPROMPTED opening round** (`custom_msgs_seen_by_model=["architect-driver-playbook","architect-driver-playbook"]`, same `agent_start`/`agent_end` — an outer round of the same run). Effect: after every mid-drive compaction whose run then ends with no steering, the driver takes one extra model turn whose only new input is the hidden playbook (model-dependent content — in driver mode it can act). This is the contract's own design (A5 names the re-send as a beneficiary), so no criterion is relaxed and no lane is faulted — but it reverses I123 ruling B's ratified pi parity and is recorded here as I124's parity-table entry, with the named follow-up **`next-turn-trigger-turn-false`** below. The lane did not detect it (the parity table is outside both fences, per the Grounds). `memory.rb`'s recall (session_start only) and the supervisor ask surface (I100, the completion-kick shape) are unaffected or pi-consistent in practice; the follow-up audits all four producers against pi's `sendCustomMessage` cases.
2. **A PRE-EXISTING live-harness teardown wedge — base-reproduced, NOT a lane defect, NOT the M8 lost settle.** `test/architect_loop_test.rb#test_live_escalation_round_trip_replies_on_the_leaf_request_id` intermittently never returns: whole-file cold runs under `timeout` wedged base 4/30, loop seat 2/43, manager seat 3/30 (integrated tip 0/6); single-leg loops wedged base 3, manager 1, loop 1. Anatomy (`-r wedge_dump.rb`, no lib edit; `build/gate/I124-judge/probe/wedge-dump-*.txt`): at +12 s the test body is DONE — the judge record `:completed`, the watcher finished, the reader slot cleared (`reader_alive=none pipe=false`), the loop idle, the queue empty — and the main thread sits in `teardown` → `stop_kernel` → `@kernel_thread.join` (`architect_loop_test.rb:1257`) with the kernel reactor still in `select` after `stop!`. So the settle and the delivery both happened; the I48 wake-kernel's stop path is the wedge. It is why the canonical seat's first `suite-par` timed out and is a standing ~10 % RED risk for `notify-contract`/`suite-par` at EVERY seat including the base. Named follow-up **`live-harness-kernel-stop-wedge`** (test harness). M8's frozen premise is refined accordingly: a hang there is "never a flake" for the SETTLE; the harness's own teardown can flake.
3. **The loop seat's suite wall (82 s vs 42–43 s elsewhere) is seat/load-specific, not the delta's** — the integrated tip carries the same tests and runs 32.8 s; per-file timings (`build/gate/I124-judge/*file-timings*.txt`) show `subagents_e2e` ≈80 s standalone at the BASE too. A FINDING, inside the 150 s budget everywhere.
4. The loop builder's run is the live 13th instance of defect B (driver fact a) — `classify.py`'s population B is still the post-landing oracle (follow-up 1); C4 (≥5 live children with siblings in flight) was NOT attempted — not feasible in the loop; it stays the known unknown follow-up 1 closes (driver fact e: not a gate, not a freeze blocker).

## Bounds-override adjudication (driver fact b — the owner's conditional M8 ruling)

**NOT NEEDED — no override applied.** The owner sanctioned an out-of-fence edit "only if NEEDED, with the measurement that proves no in-fence shape works". The manager builder's claim ("the whole fix is inside `lib/tart/subagents/manager.rb`") is VERIFIED: the lane delta is exactly its 3-path fence (`SCOPE_OK lane=manager delta_files=3`), M8 is met inside `manager.rb` by the `Async::Cancel` rescue into the final re-scan pass plus the dead-reader `alive?` re-arm guard, and the proof the Specification names holds — `architect_loop_test.rb` 38/541 clean untouched (×4 builder, ×6 judge at the tip), `subagents_e2e_test.rb` 12/264 untouched, the full parallel suite, the two live-harness facts. `space.yaml` carries `bounds_override_reason = nil` for both lanes; `architect integrate` ran WITHOUT `--accept-bounds`. The I85 itemize-and-defend precedent is therefore not engaged.

## Integration record

- Base `main` @ `ba6db1f`; `architect integrate subagent-notify-delivery --lanes loop,manager --into project/subagent-notify-delivery` (the plan's target, NOT space.yaml's default `project/pi-1.6-merge`; `--into` passed explicitly). Landed lane-per-commit: `7a5bdaf lane loop: integrate` merged as `0f49679`; `6be5aa1 lane manager: integrate` merged as **`c2f45fe` = the branch tip** (`project/subagent-notify-delivery` @ `c2f45fe3c7c4542b4456e2fefc0de26cf49176c8`). `git diff --stat ba6db1f..c2f45fe` = exactly the 7 fence paths, +657/−71; the integrated tree is file-for-file identical to the judge-staged union and to both lane trees (the first tree where A and B compose — gates GREEN cold there, above). space.yaml: `80823dd` (integrate records) + `19cd5c5` (teardown record).
- **NO PUSH** — nothing pushed by any command this session; no remote-tracking ref exists for the branch; `origin/main` still `ba6db1f`. `main` (`ba6db1f`) and `project/pi-1.6-merge` (`2501d4f`) untouched. `repos/tart` is left on `project/subagent-notify-delivery` @ `c2f45fe` (the canonical seat for any re-run).
- Teardown: `architect integrate subagent-notify-delivery --teardown` — both lane worktrees removed and both lane branches deleted (`build/I124-*/{prompt,report}.md` kept). The probe `tmp/i124/wt` + `probe/I124-subagent-notify-delivery` (6-file uncommitted delta) LEFT STANDING for the driver's post-integration teardown (driver fact d); the stale I100/I41/I57/I68/I99 lane worktrees untouched.
- Judge-session operations on lane state: the gate's own disposable `t124cache/` deleted from both lane worktrees before integrate (copies: `build/gate/I124-judge/*t124cache*/`); nothing else in any lane tree was written.

## Residuals (itemized)

- **Parity (BRIEF §8 table, I124's one row):** `triggerTurn: false` producers (the I123 playbook re-send) self-trigger one run-end round after I124's drain — pi does not (finding 1). Follow-up `next-turn-trigger-turn-false`.
- **Pre-existing harness wedge** (finding 2) — follow-up `live-harness-kernel-stop-wedge`; until it lands, a cold `notify-contract`/`suite-par` red on the escalation leg re-runs cold per the frozen judging note.
- `lib/tart/subagents/supervisor.rb:191` still says "queued ask rides the next add_user_message drain" — a doc-truthfulness residue outside both fences (the ask now delivers at run end like the notify); next spec at this base.
- `wire-golden` / `oracle-pins` unmeasured at `ba6db1f` (OQ-3) — re-measure before re-carrying.
- C4 + `classify.py` — the post-landing oracle (follow-up 1); `find.rb`'s unbounded drain stays backlog `find-drain-no-bound` (follow-up 2).
- The manager builder's stale-queue-item note: a reader push that races a settle leaves one harmless wake in the watcher's queue (dropped with the next `Async::Queue`); base-equivalent spin.

## Iteration

**CONTINUE.** Decisive reason: both lanes' deltas are faithful to the frozen contract — lane `loop` delivers the run-end drain as specified (the pure peek, the third source in the exit check, the `@wake_opening` arm generalized, the `@in_run` guard byte-held, the idle contract held, eight legs proving the "must prove" column) and lane `manager` delivers B-root and B-window as specified (`sweep_home` skip + `reap_run`'s up-front refusal with the non-owned legs verbatim; the once-armed event-queue watcher with no `Thread.new`, no `read_tasks`, no leaked reader, M8 met INSIDE the fence so the owner's conditional bounds override was never needed) — and ALL SEVEN GATES ARE GREEN COLD at the integrated tip `c2f45fe`, with `SUITE_PAR_OK runs=1871` closing the lane arithmetic exactly (1857 + 8 + 6). The one parity deviation the judge found (pi's `triggerTurn: false` re-send now self-turns) is the contract's own A5 design, is itemized per BRIEF §8 with its follow-up named, and is reversible at landing (NO PUSH — the owner reviews the branch).

**Plan closure:** ENTRY 1 of 1 of `notes/plan-20261208T0548Z-subagent-notify-delivery.md` — the plan CLOSES at this verdict-landed. Post-loop (driver/owner): review + land `project/subagent-notify-delivery` (base `main` @ `ba6db1f`); the driver tears down the probe; after a day of real use re-run `classify.py` against the fresh space (population B must be 0; A's `after_human` / `with_other_notify` / rescuable `NEVER_LANDED` classes must be 0); spec the two named follow-ups.
