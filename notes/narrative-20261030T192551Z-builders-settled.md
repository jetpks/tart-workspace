# builders-settled — I91 raise-mechanism — 2026-10-30T19:25:51Z

## What finished

- Spec phase SKIPPED as frozen: spec run e6478f0f completed 2026-10-30
  pre-restart; freeze SHA f64b2a4fd08a4c5939b5d97e3a8c51291dd8eeb6
  (freeze-record ec06fc2); rehearsal stamp 3 GREEN / 5 RED — all five
  REDs are the declared absent-at-base deliverable legs; digest
  notes/spec-digest-20261030T183811Z-raise-mechanism.md; arch file
  architecture/I91-raise-mechanism.md.
- Program resumed in DRIVER MODE (space-architect 9.8.0 removed the
  architect-coordinator role; the driving session is the loop) per
  notes/handoff-20261030T185352Z-io-event-raise-patch-driver-resume.md;
  space head 6fd3957, tree clean.
- Provisioned lane `forensics` (repo io-event): worktree
  build/I91-raise-mechanism-forensics/wt @ 6cc4bfd (upstream main,
  clean); symlink build/I91-raise-mechanism/wt → that worktree so the
  frozen prompt's literal path is valid.
- Lane prompt copied to build/I91-raise-mechanism-forensics/prompt.md
  (source build/I91-raise-mechanism/prompt.md, committed f64b2a4).

## Running now

- Builder spawned and RUNNING: architect-builder run
  f162c49c-63cb-47de-9c1b-7d01b1a69136, model zai/glm-5.3-flash:high,
  timeoutMs 7200000, cwd = lane worktree, launched ~2026-10-30T18:57Z.
  Mission: catch the swallowed-raise mechanism line-level —
  self-contained async+io-event repro (zero tart), darwin+Linux firing
  rates, deterministic attempt, caught C mechanism, fix-shape
  RECOMMENDATION for ENTRY 2. Touch set:
  build/I91-raise-mechanism/scratch/** + build/I91-raise-mechanism/report.md;
  investigate-only, zero tracked diff in io-event.

## What's next

- Driver tends the builder; on completion spawns architect-judge
  (kimi-coding/k3:high) against the frozen 8-gate t91 battery.
