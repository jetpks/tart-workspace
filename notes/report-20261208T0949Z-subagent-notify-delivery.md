# Completion report — plan `subagent-notify-delivery` (I124), CLOSED 1 of 1

Driver report 2026-12-08T09:49Z. Plan `notes/plan-20261208T0548Z-subagent-notify-delivery.md`
(space `d0a7dbe`): ONE entry → I124 `subagent-notify-delivery`, repo tart, two disjoint lanes
`loop` + `manager`. **Verdict CONTINUE**, integrated, plan closed.

## The iteration

| | |
|---|---|
| Iteration | I124 `subagent-notify-delivery` — `architecture/I124-subagent-notify-delivery.md` |
| Freeze | `ff1ceaaad0cee15ca4645cab9867d45acb2b7bab` (recorded `ee712a4`) |
| Base | `main` @ `ba6db1f` (= origin/main) |
| Integrated | `project/subagent-notify-delivery` @ **`c2f45fe`** (`0f49679` merge loop ← lane commit `7a5bdaf`; `6be5aa1` lane manager) — **NO PUSH**; `origin/main` still `ba6db1f` |
| Delta | exactly the 7 fence paths, +657/−71 (`loop.rb`, `hooks.rb`, `manager.rb`, 4 test files) |
| Verdict | **CONTINUE** (`eff8f8d`); all 5 ACs PASS; **7/7 gates GREEN cold at the integrated tip** (`SUITE_PAR_OK runs=1871` = 1857+8+6, 0F/0E/5S, 32.8 s; `SCOPE_OK lane=union delta_files=7`; `LOOP_RUN_END_DRAIN_OK`, `MANAGER_OWNED_SETTLE_OK`, `MANAGER_WATCHER_QUEUE_OK`, `NOTIFY_CONTRACT_OK`, `SEAM_BENCH_SENTINEL`) |
| Bounds override | NOT needed, NOT applied — M8 (the settle survives the watcher's own reactor) met inside `lib/tart/subagents/manager.rb`; the owner's conditional pre-approval (`notes/ruling-20261208T0815Z-I124-m8-bounds-override.md`) was never triggered |
| Index | ARCHITECT.md index + backlog by the judge (`68ab785`): `subagent-notify-delivery` → LANDED; two new backlog lines |

## Child run ids (this session)

| role | run id | outcome |
|---|---|---|
| spec (1st) | `01a25435-3e0e-74c7-befd-757977167d18` | **timed out** at its 1h budget (06:51:45Z) mid-rehearsal — scaffolded I124 (`a62be45`), left the rehearsal probe `tmp/i124/wt`; no spec content, no freeze |
| spec (replacement, 2h) | `01a2546e-a28c-7abc-9b67-41a7f88e694c` | **completed** in ~1h: freeze `ff1ceaaa`, 3R/4G rehearsal, probe audited (manager half = NEGATIVE reference on M8 → frozen as M8 + AC3 pin), lane prompts byte-verified, digest `dce0f03` |
| builder `loop` | `01a254aa-bd26-78ab-9f5c-79102b298e03` | **complete** — harness labeled the run `failed`, FALSE: defect B live (final message 08:17:41.496Z, box sweep reaped 08:17:42.534Z, sibling in flight, no notify); work intact, all gates GREEN — `notes/driver-20261208T0835Z-…` (`ea0fd0c`) |
| builder `manager` | `01a254aa-bd2e-7678-a5b9-a679c35b3c85` | **completed** — all six gates GREEN, M8 inside the fence |
| judge | `01a254ca-915a-7db8-aa15-9af16e3e1071` | **completed** — CONTINUE, integrated, teardown of lane worktrees/branches, ARCHITECT.md index |
| narrator (plan-complete) | spawned after this report | best-effort |

Phase pings (best-effort): `spec-launched` bounced once (iteration not yet in space.yaml — the
first spec's `architect new` had not run), 200 on the replacement; `builders-settled` 200;
`judge-running` 200. `architect looplog` hung past 30 s at the first reground (one line; `status` worked).

## What landed (the fix, in one breath)

- **A — `lib/tart/hooks.rb` + `lib/tart/agent/loop.rb`:** `Hooks#next_turn_pending?` (pure
  peek); `run_loop`'s exit check consults it (`break if held.empty? && !next_turn_pending?`) and
  the pending next-turn queue opens the run-end round through the existing §I47 drain, with the
  wake arm's race guard (an empty drain → no model call). The `@in_run` guard in `wake` stays.
  Proven for a tool call, a model call, and a scheduled compaction in flight.
- **B — `lib/tart/subagents/manager.rb`:** `sweep_home` skips owned records and `reap_run`
  refuses them up front (→ `reconcile_run`), so the box sweep can no longer fabricate the
  "stale-run reconciliation" failure for a run this process spawned; the watcher's sequential
  sibling-pipe wait is replaced by one `Async::Queue` of exit events + one reader per running
  record armed once (tracked on the record), parked on `pop(timeout: POLL_INTERVAL)`, with the
  settle riding the watcher fiber through the reactor's cancel (M8). No `Thread.new`, no new
  dependency, notify body byte-identical, the non-owned reaper path verbatim.

## Two things the plan did not foresee (judge-found; both on the backlog)

1. **`next-turn-trigger-turn-false` — the ONE parity deviation (BRIEF §8), for the owner to
   weigh BEFORE landing.** The run-end drain treats every `send_next_turn` message as
   turn-triggering, but pi splits by `triggerTurn`: the subagent notify is `triggerTurn: true`
   (I48) while the I123 architect-driver playbook re-send is `triggerTurn: false`
   (`architect-loop.ts:640-646`; the port's own `architect_loop.rb:698-705` "a re-send never
   opens a turn by itself"). Judge probe at the integrated tip: base 2 requests with the
   playbook still pending; I124 3 requests — the playbook delivered as an UNPROMPTED driver
   turn after a mid-drive compaction, i.e. one extra model turn per compaction (model-dependent
   content). It is the contract's own A5 design, so no criterion was relaxed and no lane is
   faulted. Fix shape (small): a per-message trigger flag on `send_next_turn` (or a separate
   non-triggering queue) so the peek sees only triggering messages; audit all four producers.
2. **`live-harness-kernel-stop-wedge` — pre-existing test-harness wedge, base-reproduced
   (~10% under load):** `test_live_escalation_round_trip_replies_on_the_leaf_request_id` hangs
   in `teardown` → `stop_kernel` → `@kernel_thread.join` AFTER a clean settle. Not a lane
   defect, not the M8 lost settle; it caused the canonical seat's first `suite-par` timeout
   (cold re-run green). Backlog; cold reds on that leg re-run cold.

## Post-landing follow-ups (owner's)

1. **Decide, then land:** weigh `next-turn-trigger-turn-false` (above) — land `c2f45fe` now and
   schedule the trigger-flag iteration next, or fix first. Landing = PR `project/subagent-notify-delivery`
   → `main` (NO PUSH was honored; `origin/main` still `ba6db1f`). Note `project/pi-1.6-merge`
   (I110–I123) is still un-landed and diverged from main 17/13; both it and this branch touch
   `loop.rb`/`manager.rb` — the landing order is the owner's call.
2. **The standing oracle:** after a day of real use, point `classify.py`'s `SESS_DIR` at a fresh
   space and re-run — population B must be 0 and A's stranded classes must be 0. This space's
   own dated specimen for the BEFORE picture: run `01a254aa-bd26…` (population B, sibling in
   flight, 08:17:42Z).
3. **Backlog (no ordinals):** `next-turn-trigger-turn-false`, `live-harness-kernel-stop-wedge`,
   `tool-output-escape-width`, `find-drain-no-bound`, plus the pre-existing items.
4. **Housekeeping:** `repos/tart` is left ON the integration branch `project/subagent-notify-delivery`
   @ `c2f45fe` (the judge's choice — easy to review; `main` @ `ba6db1f` untouched); `t124cache/`
   untracked at the canonical seat = the suite-par gate's disposable cache; stale worktrees of
   CLOSED iterations (I100/I41/I57/I68/I99 under build/, plus `tmp/i66-base`, `tmp/i67-*`,
   `tmp/t96-spec`, `tmp/t94-spec`, `tmp/t97-spec`) were deliberately untouched — owner's call;
   `architect.yaml` is modified-uncommitted (the owner's; the window script flips it);
   `tmp/i124/` spec scratch is disposable (prompts are copied to `build/I124-…/prompt.md`).
   The driver tore down the probe (`tmp/i124/wt` + branch `probe/I124-…`); the judge tore down
   both lane worktrees + `lane/I124-*` branches.
5. **Judge residuals:** `supervisor.rb:191` doc residue (out of fence); `wire-golden` /
   `oracle-pins` unmeasured at this base; the C4 live ≥5-children oracle was not attempted in
   the loop — follow-up 2 closes it.

## Evidence map

Finding `notes/finding-20261208T0540Z-subagent-notify-lost.md` (+ addendum) · classifier
`notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py` · plan (above) · spec digest
`notes/spec-digest-20261208T075600Z-subagent-notify-delivery.md` · builder reports
`build/I124-subagent-notify-delivery-{loop,manager}/report.md` · judge transcripts
`build/gate/I124-subagent-notify-delivery-20261208T01{4218,4435}…`, `…T022240…`, `…T023501…`,
`…T024247…` + `build/gate/I124-judge/` (README indexes the probes) · driver notes
`notes/driver-20261208T0653Z-…` (timeout + replacement), `notes/driver-20261208T0835Z-…` (the
live defect-B mislabel), `notes/ruling-20261208T0815Z-…` (owner ruling) · verdict commits
`eff8f8d` (verdict), `19cd5c5`/`80823dd` (integration), `68ab785` (ARCHITECT index).
