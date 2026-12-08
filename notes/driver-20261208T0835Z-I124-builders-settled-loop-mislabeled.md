# Driver adjudication — I124 builders settled; lane `loop`'s run is mislabeled `failed` by defect B (live)

**Both lanes' work is complete on disk at 08:33Z:**
- `manager` — run `01a254aa-bd2e-7678-a5b9-a679c35b3c85` COMPLETED normally (notify
  received). Seat `build/I124-subagent-notify-delivery-manager/wt`: 0 commits past
  `ba6db1f`, delta = exactly the 3-path fence (+313/−50), `report.md` present; reports
  all six gates GREEN incl. M8 proven INSIDE the fence (`architect_loop_test.rb` 38/541
  clean ×4 bounded cold runs) — the owner's bounds override NOT needed.
- `loop` — run `01a254aa-bd26-78ab-9f5c-79102b298e03` is labeled **`failed`** by the
  harness: *"Async runner process 21416 exited or disappeared before writing a result.
  Marked run failed by stale-run reconciliation."* NO completion notification was ever
  delivered (the reaper path never notifies).

**The label is FALSE — this is defect B, live, in the loop that fixes it (the 13th
victim, the first outside the pretty-website space):**
- Session file (166 entries): the builder's FINAL assistant message — "**Lane `loop`
  complete.**" with the per-AC summary — landed at **08:17:41.496Z**; `report.md` was
  written at 08:17:34Z; the last gate runs before it: `SCOPE_OK lane=loop delta_files=4`,
  7 runs/88 assertions ×3 stable, `SEAM_BENCH_OK`.
- `status.json`: `endedAt` = **08:17:42.534Z** — **1.04 s** after the final message;
  `timedOut: false`; pid 21416 gone (it had genuinely exited — its work done).
- `runner.stdout.log` is COMPLETE (2066 bytes = the final summary) and was carried into
  the fabricated `result.json` as `output` by `reap_dead_repair` — so the "before
  writing a result" text is literally false for this run: the result existed on disk;
  only the watcher's `settle_run` had not run yet.
- Exposure matches the finding exactly: a sibling (the `manager` builder, 32 min) was in
  flight, so the watcher's sequential sibling-pipe wait under the shared 0.25 s timeout
  (:1117) was busy when the box sweep (≤5 s cadence) found pid dead + no `result.json`.
- Seat state is a complete, judgeable lane: `build/I124-subagent-notify-delivery-loop/wt`
  0 commits past `ba6db1f`, delta = exactly 4 of its 6 fence paths (+344/−21; the two
  untouched tests needed no delta), `t124cache/` = the suite-par gate's own disposable
  scratch (scope-exempt by the gate's rule), `report.md` present with every gate GREEN.

**Adjudication:** not a failed child, not an exception — a harness false negative on a
child whose work product is intact. No relaunch (the work is done; a rerun would only
re-roll the same race). The judge judges the lane from its delta + report, never from
the run's `failed` label. This record is cited verbatim in the judge's task.

**For the oracle (post-landing follow-up 1):** this space's own session
`01a2541c-30c5-74be-907f-a244c99b9e9b` + run dir `01a254aa-bd26…` is a fresh, dated,
fully-evidenced population-B specimen; `classify.py` should classify it `reaped_failed`
with `with_sibling_in_flight`.
