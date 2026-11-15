# I99: subagent-session-ownership

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

### The plan, the issue, the base

- **The iteration** — plan ENTRY 1 (the ONLY entry):
  `notes/plan-20261115T200131Z-subagent-session-ownership.md` — port
  pi-subagents' session-ownership law: async subagent runs are visible to
  and controllable from ONLY the session that spawned them. The live
  defect is root-caused in `new_problems.md` § "subagent status box leaks
  across sessions" (the owner launched tart in a fresh space while
  another tart session ran subagents and IMMEDIATELY saw the foreign
  status box + spinner; live specimen `~/.tart/subagents/01a1e0c1-*/status.json`,
  state running, no session key). BRIEF §8 (exact-parity with pi's
  observable behavior) + §6 (subagents built natively) are the standing
  contract; this is both a parity gap and a safety fix (cross-session
  kill, foreign-run disk writes).
- **Base (measured this session):** repos/tart @
  `8952654ede2cd9f7a167457b5c491ca4a1600cb6` = the I98 integrated tip on
  `project/schema-seam-parity` (origin/main is BEHIND — I97/I98 unmerged;
  provision the SHA, not the ref). The checkout SITS on that branch at
  exactly that SHA; tolerated owner residue = the standing Gemfile.lock
  heal + `t90*` gate scratch. lib/+test/ are the base tree.
- **Oracle version read: pi-subagents 0.88.1**
  (`~/.pi/agent/npm/node_modules/pi-subagents/package.json`, re-verified
  this session — the install moved 0.79.1 → 0.88.1 since the I79 freeze
  via pi's own package management). Every cite below is a 0.88.1 read.
  The ownership LAW itself predates the port's frozen 0.79.1: CHANGELOG.md
  :402 sits in the `## [0.79.0] - 2026-10-17` section (line :386 opens
  it, :430 opens 0.78.0) — "A session that takes over from another one in
  the same Pi process … now owns the old session's background runs. … A
  fresh start, `pi --continue`, or another Pi process inherits nothing."

### The defect, root-caused (tart seams, line cites at base 8952654)

The runs root is GLOBAL per user: `Subagents.home` → `<IDENTITY>_SUBAGENTS_HOME`
env else `<agent root>/subagents` = `~/.tart/subagents` (subagents.rb:256) —
every tart session on the machine shares it. Nothing on disk says whose run
a dir is:

1. `Manager#spawn_run` (manager.rb:157) builds the record and
   `write_status`/`base_status` (manager.rb:1185) writes
   id/agent/task/taskChars/mode/state/pid/cwd/asyncDir/sessionRoot/
   startedAt/lastUpdate/toolCallId (+ I79's additive model/context/
   timeoutMs/toolTimeoutMs) — NO session identity key anywhere in tart's
   status vocabulary.
2. `Manager#sweep_home` (manager.rb:848) — the fleet/box sweep — adopts ANY
   non-terminal run dir via `disk_find` (manager.rb:1040, synthesizes
   `owned: false`) with no session check, then `reap_run` (manager.rb:875).
3. `Manager#box_snapshot` (manager.rb:1111) renders ALL of `@runs`
   unfiltered; every interactive session arms `box_sweep_loop` at boot
   (render/chat.rb:1909 `arm_box_ticks`, :1929 `box_sweep_loop` →
   `Manager#box_sweep` at the ≤5s cadence → `sweep_home`).
4. Targeted control consults the same admission: `find_run`/`find_run!`
   (manager.rb:1020/:1027) fall through to `disk_find` — so `status(id:)`
   (manager.rb:339), `result(id:)` (:353), `steer(id:)` (:276), `stop(id:)`
   (:321) all act on foreign runs; `stop` even ends in `settle_run` —
   a foreign-run result.json + status.json write.
5. The reaper's legs write foreign disk: `reap_from_result` (the status
   flip), `reap_dead_repair` (result.json FIRST then the flip) — two
   concurrent sessions race to converge one run dir.
6. The supervisor channel leaks the same way:
   `SupervisorChannel#scan_requests` (supervisor.rb:299) globs
   `<home>/*/control/supervisor-requests/*.json` (supervisor.rb:378
   `request_glob`) across ALL run dirs and surfaces foreign children's
   asks into THIS session (`surface`, supervisor.rb:360 — send_next_turn
   + wake); `discover_request` (supervisor.rb:386, the reply fallback)
   answers foreign asks — a foreign-run write (`reply_path` +
   `remove_request_file`).
7. The in-memory precedent that already protects drain/shutdown:
   I78 Law 3's `owned` flag (`outstanding?` manager.rb:368, `shutdown`'s
   stop ladder, `notify_completion`'s `owned &&` gate, the watcher's
   `owned ? settle_run : reap_run` routing) — this iteration extends the
   same law to ADMISSION.

### THE DEFECT, MEASURED RED AT BASE (hermetic probe this session)

Probe `/tmp/t99-probe.rb` (kept for the lane; copy into scratch), run
`bundle exec ruby -Itest /tmp/t99-probe.rb` at repos/tart @ 8952654 —
staged home, a probe-owned live sleeper as the foreign child, a fresh
Manager in a different cwd (the owner's live shape, deterministic, no
network):

```
FLEET_LISTS_FOREIGN=true        BOX_ROWS=[foreign, legacy]   REGISTRY=[foreign, legacy]
STEER_TEXT=Steering queued …    STEER_WROTE_FOREIGN_FILE=true
STOP_TEXT=Stop requested …      FOREIGN_CHILD_ALIVE_AFTER_STOP=no
FOREIGN_STATUS_FLIPPED=true     FOREIGN_RESULT_WRITTEN=true
LEGACY_REPAIRED=true            TARGETED_STATUS=Run: … | State: stopped
TARGETED_RESULT_NIL=false
```

I.e. at base a fresh session: lists + renders the foreign run, writes a
steer request INTO the foreign dir, KILLS the foreign child, flips its
status.json, writes its result.json, repairs the unstamped legacy dir,
and serves targeted status/result for the foreign id. Every claim in the
plan's blast radius is reproduced mechanically.

### The oracle (pi-subagents 0.88.1, every cite re-read this session)

- **The spawn stamp** — async-execution.js :1437:
  `...(ctx.currentSessionId ? { sessionId: ctx.currentSessionId } : {})`
  in the initial status.json write.
- **The session identity VALUE** — shared/session-identity.js :1-5:
  `resolveCurrentSessionId = sessionManager.getSessionFile() ??
  sessionManager.getSessionId()` — pi's sessionId is the session FILE PATH
  (verified against live owner specimens by the I79 Grounds; the fallback
  is the session id).
- **Ownership** — runs/shared/run-ownership.js (whole file, 8 lines):
  `ownerSessionIds(sessionId)` = the session + its in-process succession
  chain (`shared/session-succession.js` — Symbol.for-keyed Map on
  globalThis, ≤8 inherited ids); `ownsRun(current, run)` = false when
  either side is missing — an UNSTAMPED run is foreign to everyone.
- **Scoped fleet discovery** — async-status.js `listAsyncRuns` :373+:
  `:379 const owners = options.sessionId === undefined ? undefined :
  ownerSessionIds(options.sessionId)`; per entry :445-456: read the
  status, `if (stored && !owners.has(stored.sessionId)) { observeStatus
  …; continue; }` — the comment at :445 is the law verbatim:
  "Reconciliation can rewrite state; session-scoped discovery does not
  own foreign runs." Foreign runs are skipped BEFORE any reconcile.
- **Scoped targeted resolution** — async-status.js
  `resolveTargetedAsyncRun` :104-141: when sessionId is defined, the dir's
  status is read and `if (!ownerSessionIds(sessionId).has(status?.
  sessionId)) return … { kind: "reject" }` (:134-138) — an
  ownership-rejected targeted id takes the SAME not-found flow as an
  unknown id.
- **The control-action bytes** — async-stop-action.js :160-166 and
  async-steering-action.js :55-61: on `!ownsRun(current, status?.
  sessionId)` both return `isError` with
  `` `Async run '<id>' was not found in the active session.` `` — pi's
  ownership-reject text.
- **The widget tracker** — async-job-tracker.js :751-753 (the ≤liveness
  prune: a job whose `sessionId` is defined and not in `ownerSessionIds`
  is deleted from the widget) and :912 (`restoreActiveJobs` →
  `listAsyncRuns(…, { states: ["queued","running"], sessionId:
  state.currentSessionId, … })` — restore is session-scoped; the I79
  Grounds recorded this fact and the port skipped it — this entry ports
  it).
- **Foreign orphans pi DOES surface** — interrupted-elsewhere.js
  :19-70: a READ-ONLY collector at session start ("nothing is written to
  those runs or sessions") that emits one UI notify line ("N subagent run
  was interrupted in another session. Reopen it to resume them: …").
  pi's retention machinery (async-retention.js) is separate. NEITHER is
  ported here (the plan's declared out-of-scope residuals).
- **The changelog law** — CHANGELOG.md :402 (in the 0.79.0 section, i.e.
  predating the port's frozen 0.79.1): "A fresh start, `pi --continue`,
  or another Pi process inherits nothing."

### The identity sources in tart (measured)

- `Manager#parent_session_id` (manager.rb:447, public, I74) resolves
  `@agent` (callable or loop) → `loop&.recorder&.id`; nil when no agent
  is threaded (print boots register WITHOUT agent — bin/tart:310; bare
  Managers in tests). `current_session_path` (:437) is the path twin.
- `Agent::Session::Recorder` (agent/session.rb:402): `@id =
  Session.uuidv7`, a NEW recorder per /new and per resume
  (bin/tart:510 `start_session` swaps recorder + loop). Print boots DO
  build a recorder (bin/tart:283) but never thread it to the Manager.
- `Agent::Session.uuidv7` (session.rb:56) is the public class-method
  id mint (already used by `spawn_run` for run ids).
- The register seam: `Subagents.register` (subagents.rb:240) builds the
  Manager, then `SupervisorChannel.new(home:, hooks:, kernel:, agent:)`
  (:250-251) — the channel has NO Manager coupling today; register is
  called BEFORE `surface.agent` is assigned (bin/tart:457 precedes the
  first `start_session`), so NO identity is resolvable at construction
  time in the interactive boot — any ownership identity must resolve
  lazily and memoize.
- The render seam is CONFIRMED filter-free by read: `subagent_box_rows`
  (render/chat.rb:1875) reads `manager.box_snapshot` and renders
  whatever rows arrive; `arm_box_ticks`/`box_sweep_loop`/`box_cache_stale?`
  (:1909-1947) only sweep + diff. If nothing foreign ever ENTERS `@runs`,
  the box/fleet/chat surfaces need ZERO render changes.

### The existing-pin blast radius (surveyed, code-cited)

Staged-dir pins that adopt through the fleet/targeted reads (all need a
STAMP added to their staging; assertions byte-unchanged):

- `test/subagents_health_test.rb` — `fabricate_run` (:92) stages
  unstamped dirs; pins at :109/:144/:171/:190/:227/:351/:404 adopt+reap
  them. Call sites :113/:178/:355/:406 fabricate BEFORE `new_manager`
  (two-line reorder, staging-only).
- `test/subagent_box_test.rb` — `write_status` (:577) stages unstamped
  dirs; the box/adoption pins (:275-:338 and the chat-harness family)
  adopt via `manager.status(id: nil)`/`box_sweep`.
- `test/subagents_test.rb` — `test_forensic_legacy_doubled_path…` (:464,
  inline status write) restages; **`test_status_reconciles_from_disk`
  (:841) is the ONE declared pin EDIT**: its `second` Manager (same home,
  :849) reads the FIRST manager's run by targeted id + result — the exact
  cross-session read this iteration makes unreachable. The pin keeps its
  disk-first intent by restaging the run's stamp to the second Manager's
  id (the owned arm) and GAINS the refused-arm assertions (foreign id →
  the unknown-id error + nil result).
- `test/subagents_intercom_test.rb` — constructs channels DIRECTLY
  (:740 `new_channel`, no Manager coupling) with unstaged-session dirs;
  with the channel's ownership resolver defaulting to UNSCOPED these
  pins pass byte-unchanged (the file is a byte-frozen tripwire).
- `test/subagents_e2e_test.rb`, `test/subagents_wake_wiring_test.rb`,
  `test/architect_loop_test.rb` — real spawns through their own Managers
  (owned), disk-direct assertions; no edits.

### Suite + standalone literals at base (measured cold this session)

- House bar `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`
  at repos/tart @ 8952654: **1593 runs / 11311 assertions / 0F / 0E / 5S**,
  wall ~234 s (this is the I98 integrated tip: 1589 + the 4 I98 pins).
  Lane literal by construction: **1601** (+ exactly the 8 declared pins).
- Standalone: subagents_health **11/104/0F/0E/0S**, subagent_box
  **30/128/0F/0E/0S**, subagents **39/317/0F/0E/0S**, subagents_intercom
  **28/269/0F/0E/0S** (all measured this session).

### The frozen surface (whole-file shas at base 8952654, measured)

manager.rb `e15fa6bb…8747` · subagents.rb `f8f293e1…927` · supervisor.rb
`bd523127…8e00` (the three PRODUCTION files this iteration edits) ·
tools/subagent.rb `a86953ff…670f` · render/chat.rb `92b442fd…0d9` ·
render/subagent_box.rb `224df950…01d8` · agent/session.rb
`bb2c4b71…b1e0` · agent/chat.rb `b251f05d…cd09` (the I98 belt) ·
tools/safe_execute.rb `433cd797…9ec` · schemas/tools.rb `9102b439…ad47` ·
test/subagents_intercom_test.rb `df7761f9…3b0` ·
test/safe_execute_binding_test.rb `0db66450…757` ·
test/schema_seam_test.rb `9b610fc0…9383`. (Full 64-char shas in the
stays-intact gate; diff-checked against the working tree this session,
never re-typed.)

### Decisions taken this session (one-line reasons)

- **D1 — pi's key name, tart's value = the boot recorder's ID (not the
  file path).** `sessionId` rides pi's vocabulary; the recorder id is
  tart's ONE existing cross-process session identity (I74's
  SESSION_SINK_PARENT_SESSION_ID), compact and cwd-independent, and
  resolvable through the already-public `parent_session_id`.
- **D2 — the identity is ONE id per Manager life: memoize the first
  non-nil recorder id; before that (and forever when no agent is
  threaded — print boots, tests) use a per-boot generated uuidv7.**
  Construction-time resolution is impossible (register precedes
  `surface.agent`), per-spawn re-resolution would orphan a session's own
  runs across /new, and first-resolution-wins collapses pi's
  in-process-replacement-INHERITS posture (changelog :402, pi's
  `recordSessionReplacement`) to "the process is the session" without
  porting any succession machinery. The memoized id is never observable
  pre-loop (nothing on disk carries the generated id — this process has
  spawned nothing), so the two windows cannot disagree observably.
- **D3 — admission control, not render filtering.** The ownership check
  lives at exactly the seams where records ENTER `@runs`
  (`sweep_home`'s per-dir guard BEFORE `disk_find`/`reap_run`;
  `disk_find`'s status guard) plus the channel's scan/discover guards —
  `box_snapshot`/fleet/watcher/`tools/subagent.rb`/both render files
  stay byte-identical, and the two-parents-one-dir race is unreachable
  because owner ids are unique per process.
- **D4 — a foreign/unstamped targeted id takes tart's EXISTING unknown-id
  path.** pi's targeted resolution rejects → not-found (async-status.js
  :134-138) with stop/steer speaking "was not found in the active
  session."; tart's one unknown-id vocabulary (find_run!'s ArgumentError,
  rendered through SafeExecute) is the byte-pinned equivalent — no new
  string, one vocabulary.
- **D5 — the channel consults the Manager (`owner_id:` callable), and
  its nil default is UNSCOPED.** One memoization seat (the Manager) — a
  channel-side re-resolution would diverge from the Manager after /new;
  the nil default keeps the directly-constructed channel (tests,
  architect_loop's live harness) byte-compatible, and production
  `register` ALWAYS threads the resolver (the hermetic pins gate the
  registered shape).
- **D6 — unstamped legacy dirs are foreign-by-default, tolerated, never
  rewritten.** pi's `ownsRun(current, undefined)` is false; runs spawned
  before this entry land become invisible to every session after the
  upgrade — a declared upgrade consequence, recorded not defended.
- **D7 — the resumed-parent consequence is accepted, not a defect.** A
  restarted/resumed parent is a new process with a new identity; its
  earlier async runs are foreign exactly as pi's "`pi --continue` …
  inherits nothing" (the plan's declared consequence).
- **D8 — I78's legs stay, scoped.** `reap_run`'s result-derive/dead-pid
  repair/terminal-disk adoption remain byte-intact and now fire only for
  owned/stamped-ours dirs (this process's own crash-window recovery);
  the cross-session "any new session converges the orphans" arm is
  RETIRED in favor of pi's posture (foreign orphans untouched, the
  disk-leak residual owner-routed).
- **D9 — no new env keys, no new row/record surface beyond the declared.**
  The stamp is status.json-only; the record's internal `:session_id` key
  never rides `box_snapshot` rows (the renderer is frozen); the child env
  is untouched (the I74 sink pick already carries the live recorder id).

### Standing rulings honored; out of scope

- Itemize-and-defend; /bin/sh no `set -e`; sentinel echo + stdout_match;
  NO `case` inside `$( )`; mktemp-only gate scratch (`/tmp/t99*`); NO
  nohup; builders never commit/stage; two-arm gates with the absent arm
  RUNNING the defect shape; 64-char shas diff-checked; lane-branch scope
  globs SUFFIX-TOLERANT; Gemfile.lock exemption OFF lane branches.
- OUT OF SCOPE (plan-declared): runs-root relocation; retention/deletion
  (the invisible-orphans disk leak — owner-routed follow-up); session
  succession beyond the stamping process; pi's interrupted-elsewhere
  notify + `architect looplog` (the space-architect gem's READ-ONLY
  cross-session observability surface — deliberately unscoped, it is the
  owner's inspection tool, not a session); bin/tart changes (print boots
  stamp the generated per-boot id — isolation-identical).

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section subagent-session-ownership specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision subagent-session-ownership`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
```

## Acceptance Criteria

<!-- PROOF. Write the prose conditions of correctness (AC1, AC2, …) that the
architect judges against. Calibrate precision to the property (SKILL.md §4): a
property criterion is bounded from the defect's side only — freeze a floor, not
an equality; exactness is for criteria whose number is itself the deliverable.
A presence-grep gate on prose is a tripwire, never the proof — its criterion
should say which. Runnable checks live in the fenced ```gates block below
(parsed at freeze time — absent or empty is allowed; malformed fails freeze).
Pre-freeze check — snapshot: no count/name-set/byte-identity frozen at merely
today's value; control: every baseline actually run this session; mechanism: no
*how* where the *what* is the requirement; interface: every CLI surface the
Specification names (verb, flag spelling, subcommand) executed once before it
freezes; dry-run:
`architect rehearse subagent-session-ownership` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze subagent-session-ownership` needs a fresh rehearsal stamp — editing gates
stales it; `--skip-rehearse REASON` records the skip. The stamp records that you
looked, never that gates passed. Freeze commits this file and records its SHA as
freeze_sha. Read-only afterward — any change to Grounds/Specification/Acceptance
Criteria = automatic iteration FAIL. -->

> Gate-pass is necessary, not sufficient: the architect also reads the diff against the
> cited **BRIEF §sections** intent and the §1 cardinal invariant before the verdict.

**AC1.** ...

```gates
# Each gate backs one prose AC above. Remove the comment markers to activate.
# `cmd` paths resolve against the REPO TREE; `cwd` is relative to the SPACE
# ROOT. The judge-time remap is asymmetric: a `cwd` under repos/<repo> is
# remapped into the lane worktree, one outside it passes through unchanged.
# End a multi-step `cmd` with `echo SENTINEL` + `stdout_match`: /bin/sh (the
# gate runner's shell) has no `set -e`, so an early branch can exit 0 — the
# sentinel proves the command reached its end.
# Draft, then run `architect rehearse subagent-session-ownership` — before the freeze, while
# a bad gate still costs nothing.
# - id: suite-green        # unique slug within the iteration (required)
#   ac: AC1                # which prose AC this gate backs (required)
#   cwd: repos/my-repo     # run dir, space-root-relative (optional)
#   cmd: |-                # block style by default — a plain scalar breaks on `: `
#     bundle exec rake test && echo SUITE_OK
#   expect:                # at least one of: exit_code, stdout_match, threshold
#     exit_code: 0
#     stdout_match: SUITE_OK
```

## Builder Prompt

<!-- The exact lane-prompt(s) dispatched, recorded as provenance. One ###
subsection per lane. A copy is written to build/I99-subagent-session-ownership-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section subagent-session-ownership prompt --append --lane <lane> --from build/I99-subagent-session-ownership-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I99-subagent-session-ownership-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence subagent-session-ownership --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section subagent-session-ownership verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify subagent-session-ownership`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
