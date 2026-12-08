# Driver note — spec timeout + one replacement (I124 subagent-notify-delivery)

- 05:51:45Z spec `01a25435-3e0e-74c7-befd-757977167d18` spawned (`zai/glm-5.4:high`,
  timeout_ms 3600000). The `spec-launched` ping bounced (iteration not yet in
  space.yaml — the spec's own `architect new` had not run; one line, not a gate).
- 06:51:45Z it settled `stopped` / `timedOut: true` / `(no output)` — the 1h budget,
  mid-rehearsal (last session entries 06:50:25Z were gate test runs). On disk at
  timeout: `architecture/I124-subagent-notify-delivery.md` = the bare scaffold
  (space `a62be45`), `space.yaml` current iteration with empty freeze_sha and
  lanes [], and the rehearsal probe worktree `tmp/i124/wt` (branch
  `probe/I124-subagent-notify-delivery` @ `ba6db1f`, UNCOMMITTED ~500-line delta across
  exactly the fence files: loop.rb, hooks.rb, manager.rb, agent_loop_test.rb,
  hooks_test.rb, subagents_test.rb). No freeze, no digest, no lane prompts.
- 06:53Z ONE replacement spawned per the playbook (a timed-out child is not
  infrastructure death; no resume): spec `01a2546e-a28c-7abc-9b67-41a7f88e694c`,
  same cwd (space root), `zai/glm-5.4:high`, timeout_ms **7200000**, first task =
  audit the inherited scaffold + probe (read the diff, run its tests cold, judge it
  against the plan's constraints), then author/rehearse/freeze/digest/prompts with
  an explicit time box (spec by ~40 min, freeze by ~80, digest+prompts by ~110) and
  an instruction to STOP and report a blocker rather than run out the clock.
- The probe is rehearsal scratch only — never committed to a project branch, never
  shown to the lanes.
