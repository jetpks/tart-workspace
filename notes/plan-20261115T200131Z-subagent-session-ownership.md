# Plan — subagent-session-ownership (async runs belong to the session that spawned them)

Operator plan 2026-11-15. Repo in scope: **tart** (repos/tart). ONE entry,
ONE lane (`core`). Iteration ordinal 99.

Standing context the spec needs:

- **The live defect (root-caused in the architect-discuss seat 2026-11-15,
  grounds = `new_problems.md` § "subagent status box leaks across sessions")**:
  the owner launched tart in a fresh space while another tart session (space
  20261110-knowledge_builder) had subagents running — the new session
  immediately rendered the foreign subagent status box + spinner. Cause:
  tart has NO session-ownership law over the shared runs root
  (`~/.tart/subagents`, global per user): `Manager#sweep_home` adopts ANY
  non-terminal run dir (no session check), `box_snapshot` renders all
  in-memory records unfiltered, and `base_status` never writes a session
  identity — nothing on disk says whose run it is. Live specimen at
  root-cause time: `~/.tart/subagents/01a1e0c1-*/status.json` (state
  running, no session key).
- **Blast radius beyond the box** (same mechanism): fleet `status` lists
  foreign runs; `stop`/`steer` by id ACT on foreign runs (session B can kill
  session A's workers); the adopter's reaper WRITES a foreign run's
  result.json/status.json flip (reap legs) — two concurrent sessions race to
  converge one run dir.
- **The oracle law (pi-subagents; predates the port's frozen 0.79.1 —
  changelog-verified "A fresh start, `pi --continue`, or another Pi process
  inherits nothing")**: every async run's status.json carries `sessionId`
  at spawn (async-execution.js :1437); ownership = `ownerSessionIds` = the
  session + its in-process succession chain (`runs/shared/run-ownership.js`,
  `shared/session-succession.js`); fleet discovery SKIPS foreign runs before
  any reconcile ("session-scoped discovery does not own foreign runs",
  async-status.js :379, :429-435); targeted id lookups are ownership-checked
  (:125-138); the widget tracker restores session-scoped (async-job-tracker.js
  :912) and prunes non-owned jobs (:751-753). NOTE: the installed extension
  moved 0.79.1 → **0.88.1** since the I79 freeze (pi's own package
  management, not ours); these cites are 0.88.1 reads from the root-cause
  session — the spec RE-VERIFIES each cite at `~/.pi/agent/npm/node_modules/
  pi-subagents/` and records the version it read. The I79 Grounds already
  recorded the restore-scoping fact (`restoreActiveJobs → listAsyncRuns(…,
  {sessionId})`) — it was known and not ported; this entry ports it.
- **Builds on**: I48 (§2.2 record/status.json contract — additive keys only,
  the I79 model/context precedent), I78 (stale-run-reconciler legs —
  PRESERVED but become owned-only), I79 (the box's frozen renderer laws).
  Latest house conventions + gate command + suite literal:
  `notes/spec-digest-20261115T062418Z-orphan-result-persistence.md` (the
  spec reads it in full).
- **Base**: repos/tart sits on `project/schema-seam-parity` @ `8952654` =
  the I98 integrated tip (lib/+test/ zero-diff; tolerated residue = the
  standing Gemfile.lock heal + `t90*` scratch). origin/main is BEHIND
  (I97/I98 unmerged) — provision the SHA, not the ref. If the owner lands
  I97/I98 before dispatch, main carries the same tree.
- **Post-landing follow-ups (deliberately OUT of scope, not lost)**:
  (1) orphaned run dirs slowly leak disk — tart never deletes run dirs and,
  after this entry, foreign orphans are invisible (pi has separate
  interrupted-elsewhere/retention machinery; separate entry if the owner
  wants it); (2) session succession beyond self (pi's in-process handoff
  chain — tart has no handoff mechanism to scope yet); (3) runs-root
  relocation (pi uses a per-uid tmp root; tart's `~/.tart/subagents` stays).

## ENTRY 1 — iteration `subagent-session-ownership` (repo: tart, 1 lane)

**Objective.** Port pi-subagents' session-ownership law so async subagent
runs are visible to and controllable from ONLY the session that spawned
them. A tart session in any directory must boot to an empty fleet/box even
while other tart sessions run subagents; cross-session `stop`/`steer`/
`result`/`status` must be unreachable. This is a live correctness defect
the owner hit (BRIEF §8 — parity with pi's observable behavior; §6 —
subagents built natively) and a safety fix (no foreign-run disk writes, no
cross-session kill).

**Grounds to read.**
- `new_problems.md` § "subagent status box leaks across sessions" — the
  root-cause chain with file:line cites (manager.rb sweep_home/disk_find/
  box_snapshot/base_status; chat.rb arm_box_ticks/box_sweep_loop; subagents.rb
  home) and the oracle cites.
- tart source: `lib/tart/subagents/manager.rb` (spawn_run record,
  base_status, sweep_home ~:848, disk_find, box_snapshot ~:1111, status/
  result/steer/stop, reap legs, `outstanding?` — note I78's `owned` flag
  already protects drain/shutdown and is the in-memory precedent for this
  law), `lib/tart/subagents.rb` (home/register),
  `lib/tart/subagents/supervisor.rb` (sweep_pending — check whether the
  supervisor channel also adopts foreign runs; scope it the same way),
  `lib/tart/tools/subagent.rb` (the management-action surface the scoping
  must cover), `lib/tart/agent/session.rb` (recorder id/path — the session
  identity source), `lib/tart/render/chat.rb` + `lib/tart/render/
  subagent_box.rb` (READ to confirm the filter can live entirely at the
  Manager seam — these files should NOT need changes).
- Architecture: `architecture/I48-subagents-core.md` (the §2.2 record
  contract), `architecture/I78-subagent-runner-health.md` (the reconciler
  legs), `architecture/I79-subagent-status-box.md` (the box laws + its
  Grounds' pi session-ownership facts).
- Oracle: `~/.pi/agent/npm/node_modules/pi-subagents/src/` — `runs/shared/
  run-ownership.js`, `shared/session-succession.js`, `runs/background/
  async-status.js` (:125-138 targeted, :379/:429-435 fleet), `runs/
  background/async-job-tracker.js` (:751-753 prune, :912 restore),
  `runs/background/async-execution.js` (:1437 the spawn stamp). Record the
  version read. pi's `sessionId` VALUE is the session FILE PATH
  (`resolveCurrentSessionId` = `getSessionFile() ?? getSessionId()`).

**Acceptance direction (spec refines into frozen AC).**
1. **Stamp**: every spawned run's status.json carries the spawning
   session's identity as an additive key (pi's key name; tart's value —
   recorder id vs session file path — is a spec decision recorded with its
   reason; legacy dirs without the key are tolerated, never rewritten).
2. **Scoped discovery**: `sweep_home` adopts ONLY owned non-terminal runs;
   foreign and unstamped dirs are skipped BEFORE any reconcile — no
   in-memory record, no disk write, ever (the two-parents-one-dir race is
   unreachable).
3. **Scoped box + fleet**: the box snapshot and fleet `status` list only
   owned runs; a fresh session with other sessions' runs on disk sees the
   empty-state everywhere (box absent, pi's FLEET_EMPTY_LINE).
4. **Scoped control**: targeted `status`/`result`/`steer`/`stop` on a
   foreign id behave exactly as pi does on an ownership-rejected id (pi:
   the targeted resolution rejects → the unknown-id path; spec pins the
   bytes).
5. **Owned behavior unchanged**: this session's own runs — spawn, box
   render, fleet, steer/stop/result, watcher notifications, drain, the I78
   crash-recovery legs — byte-identical to today (existing pins stand).
6. **Hermetic two-session proof**: gates mechanically prove the isolation —
   staged foreign run dir(s) (stamped foreign, state running) + a booted
   Manager → empty box/fleet + refused control; and the complementary
   owned-dir arm still adopts/reconciles. Suite literal = base + the
   declared new pins, zero F/E regressions.

**Constraints.**
- Repos: tart only. Verification gate: `TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake` (cwd a tart checkout / lane
  worktree); standalone files via `bundle exec ruby -Itest test/<file>.rb`.
- The frozen renderer stays frozen: `lib/tart/render/subagent_box.rb`
  unchanged; `lib/tart/render/chat.rb` changes ONLY if the spec proves the
  Manager seam cannot carry the filter alone (itemize-and-defend if
  touched).
- status.json schema: additive key(s) only — existing keys, their order,
   and every frozen digest that covers status shapes stay intact (I48/I78/
  I79 precedent; the I98 stays-intact table governs its files).
- The I98 chat.rb belt, I97 schema seam, and I96 SafeExecute machinery:
  byte-intact (their pins are the tripwire).
- Do NOT move the runs root, do NOT add retention/deletion, do NOT port
  session succession (v1 ownership = the stamping session only; a resumed
  parent's earlier async runs become foreign — pi's `--continue`-inherits-
  nothing posture, recorded as a declared consequence, not a defect).
- House conventions per the I98 spec digest (itemize-and-defend; /bin/sh
  no `set -e`; sentinel echo + stdout_match; mktemp-only gate scratch;
  two-arm absent/delivered gates with the absent arm RUNNING the defect
  shape where it strengthens evidence; builders never commit).
