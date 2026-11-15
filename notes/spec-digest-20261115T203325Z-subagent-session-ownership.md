# Spec digest — I99 subagent-session-ownership (2026-11-15T20:33Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `subagent-session-ownership` (ordinal 99), arch file
  `architecture/I99-subagent-session-ownership.md`, freeze SHA
  **`4c24d6a0d4036db096b61ae95cd106886b2361dd`** (the prompt commit —
  the last contract-touching; freeze-record commit `88d12ff` "I99:
  record freeze sha"). Plan:
  `notes/plan-20261115T200131Z-subagent-session-ownership.md` ENTRY 1
  of 1 — the ONLY entry. ONE lane `core`, repo **tart**.
- **Base:** repos/tart @ `8952654ede2cd9f7a167457b5c491ca4a1600cb6` =
  the I98 integrated tip on `project/schema-seam-parity` (origin/main
  BEHIND — I97/I98 unmerged; provision the SHA, not the ref). The
  checkout SITS on that branch at exactly that SHA (verified
  `git rev-parse HEAD` this session; tolerated residue = Gemfile.lock
  heal + `t90*` scratch).
- Touch set (frozen in the lanes block + scope gate): production
  `lib/tart/subagents/manager.rb`, `lib/tart/subagents.rb`,
  `lib/tart/subagents/supervisor.rb`; tests — NEW
  `test/subagents_session_ownership_test.rb` (exactly 8 pins), EDITED
  `test/subagents_health_test.rb` (staging-only), `test/subagent_box_test.rb`
  (staging-only), `test/subagents_test.rb` (the ONE declared pin edit:
  `test_status_reconciles_from_disk` restage + gained refused-arm
  assertions). `build/I99-subagent-session-ownership-core/{scratch/**,
  report.md}`.
- The stale space-level `integration_branch: project/schema-seam-parity`
  in space.yaml is the known I97/I98 cosmetic residue — the integrator
  rewrites it (the lane record's `integration_branch` must read the
  slug-derived branch per house precedent).
- space.yaml: verdict pending; rehearsal stamp `2026-11-15T13:27:23
  -07:00` (= 2026-11-15T20:27:23Z), gates_digest `22049a3a6ccb7d620839
  b69c0d274ba1142853dba0d958e0cad0e49b55d077dc`.

## The rehearsal vector (the fresh stamp)

`build/rehearse/I99-subagent-session-ownership-20261115T132723.812100.md`:
**7 GREEN / 0 RED / 0 BROKEN** (suite 1593 at base, pins absent-arm,
isolation absent-arm — the DEFECT SHAPE RUNS INSIDE THE GATE: foreign
listed/rendered, steer file written, foreign child KILLED — intercom
sha+28, edited-pins 11/104+30/128+39, scope branch=
project/schema-seam-parity, stays-intact). Static-analyzer notes ("no
path operand (pipeline/stdin search)", "unsupported flag(s): v") are
the known informational limits (I91–I98 precedent). All 7 gate bodies
pre-verified cold BEFORE `architect rehearse` (the I95/I96 law):
extracted via `/tmp/t99-gates/extract.py` (the LAST ```gates fence,
`- id:` blocks, `cmd: |-` dedent by 4), `sh -n` each, then run at
repos/tart @ base — all 7 GREEN pre-rehearsal.

## Spec-time measurements (this session, at repos/tart @ 8952654)

- Suite cold: **1593 runs / 11311-11312 assertions / 0F / 0E / 5S**,
  wall ~234 s (assertions float — the standing dynamic-counter band).
  Lane literal by construction: **1601** (+ exactly the 8 declared
  pins).
- Standalone at base: subagents_health **11/104**, subagent_box
  **30/128**, subagents **39/317**, subagents_intercom **28/269** (all
  0F/0E/0S).
- **THE DEFECT, probe-measured at base** (`/tmp/t99-probe.rb` — kept;
  the lane copies it into scratch): fresh Manager over a staged foreign
  running dir → FLEET_LISTS_FOREIGN=true, BOX_ROWS=[foreign, legacy],
  STEER_WROTE_FOREIGN_FILE=true, FOREIGN_CHILD_ALIVE_AFTER_STOP=no
  (the cross-session KILL), FOREIGN_STATUS_FLIPPED=true,
  FOREIGN_RESULT_WRITTEN=true, LEGACY_REPAIRED=true,
  TARGETED_RESULT_NIL=false.
- **Oracle read: pi-subagents 0.88.1** (re-verified; the install moved
  0.79.1 → 0.88.1 since the I79 freeze). Working cites: async-execution
  :1437 (the spawn stamp), run-ownership.js (ownerSessionIds/ownsRun),
  session-succession.js (NOT ported), async-status.js :379/:445-456
  (fleet skip-before-reconcile; the law comment) + :134-138 (targeted
  reject), async-stop-action.js :160-166 + async-steering-action.js
  :55-61 ("was not found in the active session."), async-job-tracker.js
  :751-753/:912, session-identity.js :1-5 (sessionId = session FILE
  PATH upstream; tart's value = recorder id, D1), CHANGELOG :402 (the
  0.79.0 section — the law predates the frozen 0.79.1), interrupted-
  elsewhere.js (read-only foreign observation — NOT ported).
- Frozen-file shas at base (whole-file, the stays-intact table; full
  64-char in the gate): tools/safe_execute.rb `433cd797…839ec`,
  schemas/tools.rb `9102b439…ad47`, agent/session.rb `bb2c4b71…b1e0`,
  agent/chat.rb `b251f05d…cd09`, tools/subagent.rb `a86953ff…670f`,
  render/chat.rb `92b442fd…0d9`, render/subagent_box.rb
  `224df950…01d8`, test/subagents_intercom_test.rb `df7761f9…3b0`,
  test/safe_execute_binding_test.rb `0db66450…757`,
  test/schema_seam_test.rb `9b610fc0…9383`. The three EDITABLE
  production files at base: manager.rb `e15fa6bb…8747`, subagents.rb
  `f8f293e1…927`, supervisor.rb `bd523127…8e00`.
- Key seam facts for the builder/judge: `@runs` gains records at
  exactly TWO sites (spawn_run, disk_find — admission control makes the
  registry owned-only by construction, so box/fleet/watcher need NO
  filter); `Manager#parent_session_id` (:447, public, I74) resolves
  `@agent` → `loop&.recorder&.id`, nil in print boots/tests (print
  boots thread a recorder to the LOOP — bin/tart:336 — but never to the
  MANAGER — bin/tart:310); register runs BEFORE `surface.agent` is
  assigned (bin/tart:457 precedes start_session), so the identity MUST
  resolve lazily + memoize (D2); `SupervisorChannel` has no Manager
  coupling today (register :250 constructs it); the render seam reads
  only `box_snapshot` rows (chat.rb:1875/:1909-:1947) — zero render
  changes needed (CONFIRMED by read); `stop()` ends in `settle_run`
  regardless of `owned` — the targeted guard is what removes the
  cross-session write+kill; the intercom tests + architect_loop's live
  harness construct channels DIRECTLY (no resolver) — the nil default
  keeps them byte-compatible (D5).

## Verification commands actually used (exact, tested this session)

- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`.
- Probe runner: `bundle exec ruby -Itest /tmp/t99-probe.rb` from
  repos/tart (minitest autorun with 0 tests exits 0; the puts output is
  the evidence). The isolation gate EMBEDS its probe via a quoted
  heredoc (`<<'RUBY'`, terminator at column 0 after the 4-space
  dedent).
- Gate-block pre-verification (the I95/I96 law): `/tmp/t99-gates/
  extract.py` (rfind the LAST ```gates fence; regex the `- id:` blocks;
  dedent `cmd: |-` by 4), `sh -n` each, then `sh <gate>.sh` cold at
  repos/tart @ base BEFORE `architect rehearse`.
- Sections: `architect section subagent-session-ownership
  grounds|specification|acceptance-criteria --from tmp/t99-spec/<file>
  -m "…"`; prompt `architect section subagent-session-ownership prompt
  --append --lane core --from build/I99-subagent-session-ownership/
  prompt-core.md -m "…"` (scratch carries NO `###` heading; the CLI
  prepends `### core`).
- Rehearse/freeze: `architect rehearse subagent-session-ownership
  --color never` (~7 min incl. the suite; 7/7 GREEN),
  `architect freeze subagent-session-ownership --color never` (ec=0 on
  the fresh stamp; no --skip-rehearse).
- NOTE: `BUNDLE_GEMFILE` may be exported in the driving shell (the
  standing leak) — run the CLI as `env -u BUNDLE_GEMFILE architect …`.

## Repo seams this iteration touches or discovered

- `lib/tart/subagents/manager.rb` — the stamp (`base_status` :1185,
  spawn record :157), the identity (new `session_owner_id` beside
  `parent_session_id` :447), the guards (`sweep_home` :848,
  `disk_find` :1040). `find_run/:!` :1020/:1027 inherit the scoping
  (targeted status/result/steer/stop).
- `lib/tart/subagents.rb` — `register` :240 threads the channel's
  `owner_id:` resolver.
- `lib/tart/subagents/supervisor.rb` — `scan_requests` :299 +
  `discover_request` :386 gain the run-dir ownership guard (derive the
  run dir from the request PATH — dirname×3, never the payload runId).
- Discovered: `stop()`'s unconditional `settle_run` (the cross-session
  write+kill path — cured by the admission guard, not by editing stop);
  the print boot's recorder never reaches the Manager (bin/tart:283
  vs :310); `test_status_reconciles_from_disk`'s `second` Manager is a
  cross-session read (the one declared pin edit); the box tests'
  `write_status` + health tests' `fabricate_run` stage unstamped dirs
  (the staging-only edit class); `architect looplog` (the SPACE-ARCHITECT
  gem) reads `~/.tart/subagents/*/status.json` directly — deliberately
  unscoped, out of scope.

## House conventions the next spec must honor

- Carried (I88–I98 digests): /bin/sh no `set -e`; NEVER nohup; builders
  never commit/stage; itemize-and-defend; sentinel echo + stdout_match;
  two-arm `"<ID>_OK arm=absent|delivered"`; NO `case` inside `$( )`;
  mktemp-only gate scratch (`/tmp/t99*` this era); untracked-scratch
  exemption `^t[0-9]`; 64-char shas diff-checked never re-typed;
  Gemfile.lock exemption OFF lane branches; gate-extraction regexes
  target the LAST ```gates fence; lane-branch scope globs
  SUFFIX-TOLERANT; the absent arm RUNS the defect shape.
- NEW this session: (1) a two-arm gate whose DELIVERED-side negative
  checks use `grep -q … && { fail; }` STATEMENTS (never `grep &&
  exit` inside `$( )`), and whose probe decides cured|leaky from
  BEHAVIOR in ruby (not method presence) so the SAME command runs at
  both trees — only the arm's expectations differ; (2) a gate probe
  that needs "the manager's id, if the method exists" uses
  `respond_to?(:session_owner_id)` so the base tree still runs the
  owned arm (unstamped there = adopted at base); (3) minitest run-count
  greps for small counts use the anchored form `grep -qE "^ *N runs, "`
  (a plain `"N runs, "` false-matches e.g. "18 runs" for N=8);
  (4) the stays-intact test-diff leg ALLOWLISTS the declared
  new/edited test files (names the new pin file explicitly) so the
  post-integration commit cannot red the gate — the I98 lesson closed.
- The checkout sitting ON the integration branch that IS the base
  needs no detached worktree — re-verify `git rev-parse HEAD` + the
  lib/test zero-diff before freezing literals (carried, re-verified).

## Decisions taken (one-line reasons)

- D1 key name `sessionId` (pi's vocabulary), value = the boot recorder
  ID (tart's ONE cross-process session identity — I74's
  SESSION_SINK_PARENT_SESSION_ID; compact, cwd-independent).
- D2 ONE memoized id per Manager life — first non-nil recorder id,
  else a per-boot uuidv7 (returned unmemoized pre-loop; register
  precedes surface.agent so construction-time resolution is dead code;
  per-spawn re-resolution would orphan a session's own runs across
  /new; the collapse = pi's in-process-replacement-inherits posture
  without porting succession).
- D3 admission control, not render filtering — the guards sit where
  records ENTER @runs (sweep_home, disk_find) + the channel's
  scan/discover; box/fleet/watcher/tool/render files byte-identical.
- D4 foreign targeted id ≡ tart's EXISTING unknown-id ArgumentError
  (pi's reject→not-found posture; one vocabulary, tool surface
  untouched).
- D5 the channel consults the Manager via an `owner_id:` callable; nil
  default = UNSCOPED (direct construction only — tests,
  architect_loop's harness; production register always threads it).
- D6 unstamped legacy dirs are foreign-by-default, tolerated, never
  rewritten (pi's ownsRun(current, undefined) = false).
- D7 resumed/restarted parents inherit nothing (pi's `--continue`
  posture — the plan's declared consequence).
- D8 the I78 reap legs stay byte-intact but owned/stamped-ours-only;
  the cross-session "any new session converges orphans" arm is retired
  (pi skips foreign before reconcile; the disk-leak residual is
  owner-routed).
- D9 no new env keys/threads/row surface; the stamp is status.json-only.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D2 (the identity design).
2. OQ 2 — ratify D4 (the refusal bytes).
3. OQ 3 — ratify D5 (the channel's unscoped default + register-always-
   threads).
4. OQ 4 — ratify D6/D7 (legacy + resumed-parent foreignness; the
   owner's one-time `~/.tart/subagents` cleanup is post-landing, NOT
   scoped).
5. OQ 5 — ratify D8 (the I78 scoping).
6. Note for the judge: the dead-pid leg of the isolation gate's owned
   arm rides the ESRCH-after-detach discipline the I78 tests already
   use (pid-recycling risk is the standing, accepted class); watch the
   staging-only edit claim — health/box assertions must stay 104/128.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I99-subagent-session-ownership/prompt-core.md`** (no `###`
  heading); recorded into the arch file Builder Prompt section via
  `architect section subagent-session-ownership prompt --append --lane
  core --from …` (commit `4c24d6a` = the freeze SHA; the CLI prepends
  the `### core` heading). The driver copies it to
  `build/I99-subagent-session-ownership-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t99-spec/{grounds, specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  bytes at `4c24d6a` are the contract).
- Spec-time probes (reference only, outside the repo):
  `/tmp/t99-probe.rb`, `/tmp/t99-iso.rb` (the isolation probe's
  standalone twin); pre-verified gate bodies + the extractor at
  `/tmp/t99-gates/`.
