# Owner ruling — I124 subagent-notify-delivery, M8 bounds override (pre-approved if needed)

**Triage (driver):** iteration I124 `subagent-notify-delivery`, lane `manager`, hazard
M8 — the settle must survive the watcher's own reactor (the I107 post-reactor seat).
The spec's reference probe could not satisfy M8 inside the lane fence
(`lib/tart/subagents/manager.rb` + two test files): the reader→queue→parked-watcher
handoff needs a scheduling hop the run-scoped reactor never gives, so the settle is
lost (`test/architect_loop_test.rb` live legs hang at the probe tip; base = 38 clean).
The spec froze M8 + the AC3 pin (architect_loop 38 clean, untouched) and kept the
fence exactly as the plan stated, flagging that a fix needing an outside-fence file
is BLOCKED → the judge rules on a bounds override (I83/I87/I105/I109 precedent).

**Owner ruling, verbatim (2026-12-08, in the driver session):**
> on the hazard, makes sense and i approve the bounds override if needed

**What it means in practice (driver's reading, for the lane and the judge):**
- The builder still tries inside the fence first; "if needed" is the condition.
- If the M8 fix genuinely requires a file outside the fence, the lane may make the
  MINIMAL edit there, must itemize it as a DECLARED deviation in the Builder Report
  (file, lines, why no in-fence shape works, the measurement that proves it), citing
  this ruling — and must keep every other fence rule (the other lane's files stay
  untouched; the notify body byte-identical; no `Thread.new`; `disk_find` unchanged).
- The judge adjudicates whether the override was NEEDED (the I85 precedent:
  itemize-and-defend; integrate under `--accept-bounds` with the reason recorded in
  space.yaml only if the judge accepts the defense). An override the judge finds
  unneeded is a lane defect, not covered by this ruling.
- The frozen arch file is NOT amended by this note; the ruling rides the judge's
  task verbatim.
