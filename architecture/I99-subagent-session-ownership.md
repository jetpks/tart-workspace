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

- **Objective** — port pi-subagents' session-ownership law (BRIEF §8 —
  parity with pi's observable behavior; §6 — subagents built natively):
  async subagent runs are visible to and controllable from ONLY the
  session that spawned them. A tart session in any directory boots to an
  empty fleet/box even while other tart sessions run subagents;
  cross-session `stop`/`steer`/`result`/`status` are unreachable; no
  session ever writes another session's run dir. This cures the live
  defect (new_problems.md § "subagent status box leaks across sessions")
  and is a safety fix (no foreign-run disk writes, no cross-session
  kill).

- **The law (frozen — every clause normative).**

  - **S1 — The stamp.** Every spawned run's status.json carries the
    spawning session's identity under pi's key name `"sessionId"`
    (additive; the ONLY new status.json key). The value is the
    Manager's **session owner id** (S2). Mechanics: the record literal
    in `spawn_run` gains an internal `:session_id` key (set to the
    session owner id at spawn); `disk_find`'s synthesis reads it from
    disk (`status["sessionId"]`); `base_status` writes
    `payload["sessionId"] = record[:session_id]` ONLY when present —
    appended AFTER the existing conditional keys, so every existing
    key, their order, and every legacy/nil-tolerant shape stay
    byte-unchanged and the settle/reap flips preserve the stamp
    (they merge over `base_status`). Legacy dirs without the key are
    tolerated (S6) and NEVER rewritten to add it.

  - **S2 — The session owner id.** ONE identity per Manager life,
    exposed as the public reader `Manager#session_owner_id`:
    resolve `parent_session_id` (the live loop's recorder id — the I74
    seam); the FIRST non-nil resolution is memoized under `@mutex` and
    wins for the Manager's whole life (a /new replacement keeps the
    process id — pi's in-process-replacement-inherits posture collapsed
    to one id, D2); until a recorder resolves — and forever when no
    agent is threaded (print boots, bare test Managers) — the id is a
    per-boot `Agent::Session.uuidv7` generated in `initialize` and
    returned WITHOUT memoizing (the pre-loop window matches nothing on
    disk by construction: this process has spawned nothing yet, and
    owner ids are unique per process). Consequences (declared, not
    defects): a resumed/restarted parent inherits nothing (its earlier
    async runs are foreign — pi's `--continue` posture, D7); unstamped
    pre-upgrade dirs are foreign to everyone (D6).

  - **S3 — Scoped discovery.** `sweep_home` adopts ONLY non-terminal
    dirs whose status.json `"sessionId"` is a String equal to
    `session_owner_id`. The guard sits AFTER the existing
    readable-Hash/state guards and BEFORE `disk_find`/`reap_run` — a
    foreign or unstamped dir gets NO in-memory record, NO disk write,
    ever (the two-parents-one-dir race is unreachable: owner ids are
    unique per process). `Dir.children` sorting, the never-fatal
    rescue, and the terminal-not-adopted law stay byte-identical.

  - **S4 — Scoped admission + control.** `disk_find` returns nil
    unless the on-disk status carries `"sessionId"` equal to
    `session_owner_id` (same guard, after the existing Hash check).
    Because `find_run`/`find_run!` fall through to `disk_find`,
    targeted `status(id:)`/`result(id:)`/`steer(id:)`/`stop(id:)` on a
    foreign or unstamped id take tart's EXISTING unknown-id path,
    byte-pinned: `find_run!` raises `ArgumentError` —
    `"unknown subagent run <id.inspect>. Active runs: <ids or (none)>."`
    — BEFORE any disk write or signal, and `result` returns nil. This
    is pi's ownership-reject→not-found posture (async-status.js
    :134-138; stop/steer's "was not found in the active session."
    :160-166/:55-61) in tart's one vocabulary (D4). `tools/subagent.rb`
    is byte-unchanged (the refusal rides the existing
    ArgumentError→SafeExecute path).

  - **S5 — Scoped supervisor channel.** `SupervisorChannel.new` gains
    an additive `owner_id: nil` kwarg (a callable returning the current
    session owner id). `Subagents.register` threads
    `owner_id: -> { manager.session_owner_id }` (ONE memoization seat —
    the Manager; D5). When set, `scan_requests` skips every request
    file whose containing run dir is not owned: derive the run dir from
    the request PATH (`File.dirname` ×3 — never the payload's runId),
    read its status.json, require `"sessionId" ==
    owner_id.call`; a skipped file is NOT registered, NOT surfaced,
    NOT unlinked. `discover_request` (the reply fallback) applies the
    same per-dir guard — a foreign ask is never answered, its file
    never removed. `owner_id: nil` (the default) = UNSCOPED, today's
    bytes — reachable only by direct construction (tests,
    architect_loop's live harness); production register ALWAYS threads
    the resolver, and the registered shape is what the hermetic pins
    gate. `sweep_pending`/`run_terminal?`/lifecycle semantics are
    unchanged (they only see registered — owned — asks once S5 holds).

  - **S6 — Owned behavior unchanged.** For this session's OWN runs —
    spawn, the stamp, box render, fleet list, steer/stop/result,
    watcher settle + notification + wake, drain, shutdown, the I78
    crash-recovery legs (result-derive, dead-pid repair,
    terminal-disk adoption — now firing only for owned/stamped-ours
    dirs, D8) — every observable is byte-identical to base: `@runs`
    becomes owned-only BY CONSTRUCTION (admission control, D3), so
    `box_snapshot`, the fleet list, `outstanding?`, the watcher, and
    both render files need ZERO changes (chat.rb + subagent_box.rb are
    sha-frozen; their pins are the tripwire). A fresh Manager over a
    root holding only foreign runs: `status(id: nil)` returns
    `FLEET_EMPTY_LINE` byte-exact, `box_snapshot` rows `[]`, `runs`
    `[]` — the box is absent everywhere.

  - **S7 — No new surface beyond the declared.** No new env keys (the
    child env is untouched — S1's stamp is status.json-only); no new
    threads; `:session_id` never rides `box_snapshot` rows or any
    wire/tool surface; `bin/tart`, `lib/tart/render/**`,
    `lib/tart/agent/**`, `lib/tart/tools/**` are byte-frozen (the
    stays-intact sha table).

- **Deliverables.**

  1. **Production — exactly three files** (the whole production diff):
     `lib/tart/subagents/manager.rb` (S1/S2/S3/S4: the owner-id
     reader + boot id, the record keys, the `base_status` additive
     write, the `sweep_home` + `disk_find` guards),
     `lib/tart/subagents.rb` (S5: register threads `owner_id:`),
     `lib/tart/subagents/supervisor.rb` (S5: the kwarg + the
     scan/discover guards).
  2. **Tests — one NEW file + three edited files.**
     NEW `test/subagents_session_ownership_test.rb` — exactly 8 pins
     (the hermetic battery, mock-server + staged-dir discipline per
     the existing families):
     (1) spawn stamps `sessionId == manager.session_owner_id`, the key
     set is the base keys + `sessionId` LAST, and the stamp survives
     the terminal flip (a foreground spawn's final status.json still
     carries it);
     (2) `session_owner_id` freezes on the first live recorder (a stub
     loop double; a later swap keeps the first id) and is a stable
     non-nil String when no agent is threaded;
     (3) a fresh Manager over foreign (stamped-other) + unstamped
     non-terminal dirs: `FLEET_EMPTY_LINE` byte-exact, box rows `[]`,
     `runs` `[]`, both dirs byte-identical (status bytes unchanged,
     no steer/stop/request files, no result.json);
     (4) targeted control on a foreign id: `status`/`steer`/`stop`
     each raise the pinned unknown-id ArgumentError (naming
     `(none)`), `result` nil, no file written into the dir, a live
     foreign child SURVIVES the stop attempt;
     (5) two LIVE Managers share one home: manager A's real async run
     (mock server) is invisible + uncontrollable from manager B,
     while A lists/steers/stops it normally;
     (6) the owned complementary arm: a dir stamped
     `manager.session_owner_id` (running, dead pid) adopts + converges
     through the fleet read (state failed, result.json with the
     pinned repair message — the I78 legs preserved); a live-pid
     stamped-ours dir lists running, byte-identical;
     (7) the channel scoping: a channel built WITH the
     `owner_id:` resolver surfaces + registers an owned ask and NEVER
     registers/surfaces/unlinks a foreign ask (file still on disk,
     `pending` empty, no next-turn queued; `discover_request` refuses
     the foreign id);
     (8) the owned umbrella: one real async run end-to-end —
     `outstanding?` true, box row running, terminal fleet line
     `- <id> | completed | single | worker`, exactly one completion
     notification, result readable.
     EDITED `test/subagents_health_test.rb` + `test/subagent_box_test.rb`
     — STAGING-ONLY: `fabricate_run`/`write_status` gain a
     `session_id:` pass-through and every call site that expects
     adoption passes `manager.session_owner_id` (reordering
     manager-first where needed); every assertion byte-unchanged, run
     counts stay 11 and 30. EDITED `test/subagents_test.rb` — the ONE
     declared pin edit: `test_status_reconciles_from_disk` restages
     the run's stamp to the second Manager's id for its disk-first
     arm and GAINS the refused-arm assertions (the first Manager's
     stamp read from the second Manager → the unknown-id error + nil
     result); `test_forensic_legacy_doubled_path…` restages
     stamped-ours (assertions unchanged); run count stays 39.
     `test/subagents_intercom_test.rb` is NOT edited (byte-frozen
     tripwire — the nil-default channel keeps it green).
  3. **Scratch + report** — `build/I99-subagent-session-ownership-core/
     {scratch/**, report.md}` (the spec probe `/tmp/t99-probe.rb`
     copied in; the isolation probe the gate embeds; any PHASE 0
     records).

- **Tool guidance (exact, tested this session).** House bar:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` (cwd a
  tart checkout / the lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`. Probe runner: `bundle exec ruby -Itest
  /tmp/t99-probe.rb` (minitest autorun with 0 tests exits 0; the puts
  output is the evidence). Oracle tree:
  `~/.pi/agent/npm/node_modules/pi-subagents/src/` (0.88.1 — re-verify
  `package.json` before citing; the cites live in Grounds).

- **Boundaries.** MAY TOUCH: the three production files + the four
  test files above + `build/I99-subagent-session-ownership-core/**`.
  MUST NOT TOUCH (sha-frozen, the stays-intact table): bin/tart,
  lib/tart/render/chat.rb, lib/tart/render/subagent_box.rb,
  lib/tart/agent/session.rb, lib/tart/agent/chat.rb,
  lib/tart/tools/subagent.rb, lib/tart/tools/safe_execute.rb,
  lib/tart/schemas/tools.rb, test/subagents_intercom_test.rb,
  test/safe_execute_binding_test.rb, test/schema_seam_test.rb — and
  every other tracked path (scope gate). OUT OF SCOPE: runs-root
  relocation; retention/deletion; session succession beyond the
  stamping process; pi's interrupted-elsewhere notify; `architect
  looplog`; bin/tart print-boot recorder threading. No
  status.json key removals/reorders; no new env keys; no new threads;
  no README/docs changes.

- **Lane plan (the frozen source of truth).** ONE lane, repo tart.

- **Effort** — set at dispatch (`architect dispatch --effort`);
  recommended `high`: a correctness+safety port whose blast radius
  spans four test families and whose pin edits must stay
  staging-only.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents.rb
    - lib/tart/subagents/supervisor.rb
    - test/subagents_session_ownership_test.rb
    - test/subagents_health_test.rb
    - test/subagent_box_test.rb
    - test/subagents_test.rb
```

## Acceptance Criteria

Frozen at spec time. RED-at-base evidence (hermetic probe this session at
repos/tart @ `8952654`, `/tmp/t99-probe.rb` + the gate-embedded isolation
probe, both run cold): a fresh Manager over a foreign running dir —
`FLEET_LISTS_FOREIGN=true`, `BOX_ROWS=[foreign, legacy]`,
`STEER_WROTE_FOREIGN_FILE=true`, `FOREIGN_CHILD_ALIVE_AFTER_STOP=no`
(the cross-session KILL), `FOREIGN_STATUS_FLIPPED=true`,
`FOREIGN_RESULT_WRITTEN=true`, `LEGACY_REPAIRED=true`,
`TARGETED_RESULT_NIL=false`, `SESSION_OWNERSHIP=leaky`.

- **AC1 — The stamp.** Every spawned run's status.json carries
  `"sessionId"` (pi's key name) = the spawning Manager's session owner
  id — the boot recorder's id (memoized on first resolution; a /new
  replacement keeps the process id) when a live loop resolves, else a
  per-boot generated uuidv7 (print boots, bare Managers). The key is
  additive and appends LAST: every existing key, their order, and every
  legacy/nil-tolerant shape stay byte-unchanged; the settle/reap flips
  preserve it; a foreground run's terminal status.json still carries it;
  legacy dirs without it are never rewritten.
- **AC2 — Scoped discovery.** `sweep_home` adopts ONLY non-terminal dirs
  whose status.json `"sessionId"` equals the session owner id; foreign
  and unstamped dirs are skipped BEFORE `disk_find`/`reap_run` — no
  in-memory record (`runs` stays `[]`), no disk write (status bytes
  byte-identical, no steer/stop/request files, no result.json), ever.
  The never-fatal rescue, the dir sorting, and the terminal-not-adopted
  law are unchanged.
- **AC3 — Scoped box + fleet.** A fresh Manager over a runs root holding
  other sessions' non-terminal runs: `status(id: nil)` returns
  `FLEET_EMPTY_LINE` byte-exact, `box_snapshot` rows `[]`, the registry
  empty — the empty-state everywhere, box absent. The filter lives
  entirely at the Manager admission seams: `lib/tart/render/chat.rb` +
  `lib/tart/render/subagent_box.rb` + `lib/tart/tools/subagent.rb` are
  byte-identical to base (sha-frozen).
- **AC4 — Scoped control.** Targeted `status`/`result`/`steer`/`stop` on
  a foreign or unstamped id behave exactly as on an unknown id: the
  pinned ArgumentError `"unknown subagent run … Active runs: …"` (via
  SafeExecute on the tool surface) BEFORE any disk write or signal;
  `result` nil; a live foreign child SURVIVES the stop attempt. The
  supervisor channel (the registered construction) surfaces, replies to,
  and unlinks ONLY owned asks — a foreign request file is left on disk,
  never registered, never surfaced.
- **AC5 — Owned behavior unchanged.** This session's own runs — spawn,
  box render, fleet, steer/stop/result, watcher notifications, drain,
  shutdown, and the I78 crash-recovery legs (result-derive, dead-pid
  repair, terminal-disk adoption, now owned/stamped-ours only) —
  byte-identical to base (the existing pins stand: health/box/subagents
  assertions byte-unchanged with staging-only stamp edits, run counts
  11/30/39; the ONE declared pin edit is
  `test_status_reconciles_from_disk`'s restage + gained refused-arm
  assertions). The I96/I97/I98 frozen surfaces byte-intact (the sha
  table); the intercom file byte-frozen and green at 28 runs.
- **AC6 — Hermetic two-session proof + suite.** The `isolation` gate
  mechanically proves both directions: staged foreign run dir (stamped
  foreign, state running, live child) + unstamped legacy dir + a booted
  Manager — the absent arm RUNS the defect shape (fleet lists foreign,
  steer writes the file, stop kills the child, disk flipped/written);
  the delivered arm proves the cure (empty fleet/box/registry, refused
  control, byte-identical dirs, child alive) AND the complementary
  owned-dir arm still adopts + converges. Suite: exactly 1593 + 8 =
  **1601 runs / 0F / 0E / 5S** at the lane tree; the new pin file
  standalone **8 runs / 0F / 0E / 0S**; the three edited files keep
  their base run counts (11 / 30 / 39) with health+box assertion counts
  unchanged (104 / 128); zero F/E regressions.

```gates
---
# I99 gate battery — bespoke, 7 gates, era prefix t99 (mktemp-only
# scratch /tmp/t99*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart @ 8952654 (the
# checkout SITS at base on project/schema-seam-parity; tolerated owner
# residue = Gemfile.lock heal + t90* scratch). The lane suite literal is
# by construction (1593 + 8 when the declared pin file is present).
# /bin/sh: no set -e — every leg chains its own exit; every gate ends
# in a sentinel echo + stdout_match; NO case inside $( ); shas
# diff-checked; two-arm gates use "<ID>_OK arm=absent|delivered". NEVER
# nohup.
- id: suite
  ac: AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1593,
    # pin file absent). Lane tree: ec=0, exactly 1593 + 8 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1593
    [ -f test/subagents_session_ownership_test.rb ] && want=$((want + 8))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC3, AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (pin file absent at base).
    # Deliverable arm: the new file standalone — exactly 8 runs,
    # 0F/0E, 0S (no live-keyed legs in this file).
    if [ ! -f test/subagents_session_ownership_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_session_ownership_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *8 runs, " || { echo "FAIL pins: runs literal drift (want 8)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: isolation
  ac: AC2, AC3, AC4, AC6
  cwd: repos/tart
  cmd: |-
    # TWO ARM, both RUN the probe end-to-end (hermetic: staged home, a
    # probe-owned live sleeper as the foreign child, a dead pid for the
    # owned arm; no network, no bundle beyond the runner). ABSENT arm
    # (base): the defect shape measured at spec time — the foreign run
    # is listed + rendered, steer WRITES into the foreign dir, stop
    # KILLS the foreign child, the owned arm still converges. DELIVERED
    # arm (lane): full isolation + refused control + byte-identical
    # dirs + the child ALIVE, and the complementary owned arm still
    # adopts + converges (the I78 legs, scoped).
    arm=absent
    [ -f test/subagents_session_ownership_test.rb ] && arm=delivered
    cat > /tmp/t99-iso-gate.rb <<'RUBY'
    require "test_helper"
    require "json"
    require "fileutils"
    require "tmpdir"
    home = Dir.mktmpdir("t99-iso-")
    cwd = Dir.mktmpdir("t99-cwd-")
    hooks = Tart::Hooks.new
    env = {"PATH" => ENV["PATH"], "HOME" => home, "PI_API_KEY" => "k",
           "PI_API_BASE" => "http://127.0.0.1:9/v1"}
    sleeper = Process.spawn("sleep", "300", pgroup: true)
    Process.detach(sleeper)
    dead = Process.spawn("sleep", "0.05")
    Process.detach(dead)
    deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + 5
    begin
      loop do
        Process.kill(0, dead)
        sleep 0.05
        raise "dead pid never died" if Process.clock_gettime(Process::CLOCK_MONOTONIC) > deadline
      end
    rescue Errno::ESRCH
      nil
    end
    sleep 0.05
    mk = lambda do |id, pid, extra = {}|
      dir = File.join(home, "subagents", id)
      FileUtils.mkdir_p([dir, File.join(dir, "control", "steer-requests"),
                         File.join(dir, "control", "stop-requests"),
                         File.join(dir, "control", "supervisor-requests")])
      payload = {"id" => id, "agent" => "worker", "task" => nil, "taskChars" => nil,
                 "mode" => "single", "state" => "running", "pid" => pid, "cwd" => cwd,
                 "asyncDir" => dir, "sessionRoot" => File.join(dir, "sessions"),
                 "startedAt" => nil, "lastUpdate" => nil, "toolCallId" => nil}.merge(extra)
      File.write(File.join(dir, "status.json"), JSON.generate(payload))
      dir
    end
    FOREIGN = "01aaa111-0000-7000-8000-000000000001"
    UNSTAMPED = "01bbb222-0000-7000-8000-000000000002"
    OWNED = "01ccc333-0000-7000-8000-000000000003"
    fdir = mk.call(FOREIGN, sleeper, "sessionId" => "01fff000-0000-7000-8000-00000000000f")
    fbytes = File.read(File.join(fdir, "status.json"))
    udir = mk.call(UNSTAMPED, sleeper)
    ubytes = File.read(File.join(udir, "status.json"))
    manager = Tart::Subagents::Manager.new(cwd: cwd, home: File.join(home, "subagents"),
                                           env: env, identity: "pi", hooks: hooks,
                                           arm_deadline_supervisor: false, root: File.join(home, ".tart"))
    fleet = manager.status(id: nil)
    fleet_empty = fleet == Tart::Subagents::Manager::FLEET_EMPTY_LINE
    rows = manager.box_snapshot.fetch(:rows).map { |r| r[:id] }
    registry = manager.runs.map { |r| r[:id] }
    status_raised = steer_raised = stop_raised = false
    begin
      manager.status(id: FOREIGN)
    rescue ArgumentError
      status_raised = true
    end
    begin
      manager.steer(id: FOREIGN, message: "foreign steer", ack_timeout_ms: 200)
    rescue ArgumentError
      steer_raised = true
    end
    begin
      manager.stop(id: FOREIGN)
    rescue ArgumentError
      stop_raised = true
    end
    result_nil = manager.result(id: FOREIGN).nil?
    fdir_untouched = File.read(File.join(fdir, "status.json")) == fbytes &&
                     Dir.children(File.join(fdir, "control", "steer-requests")).empty? &&
                     !File.file?(File.join(fdir, "result.json"))
    udir_untouched = File.read(File.join(udir, "status.json")) == ubytes &&
                     !File.file?(File.join(udir, "result.json"))
    child_alive = !(Process.kill(0, sleeper) rescue nil).nil?
    steer_wrote = !Dir.children(File.join(fdir, "control", "steer-requests")).empty?
    puts "FLEET_EMPTY=#{fleet_empty}"
    puts "FLEET_LISTS_FOREIGN=#{fleet.include?(FOREIGN)}"
    puts "BOX_ROWS=#{rows.inspect}"
    puts "REGISTRY=#{registry.inspect}"
    puts "TARGETED_ALL_RAISED=#{status_raised && steer_raised && stop_raised}"
    puts "TARGETED_RESULT_NIL=#{result_nil}"
    puts "FOREIGN_DIR_UNTOUCHED=#{fdir_untouched}"
    puts "UNSTAMPED_DIR_UNTOUCHED=#{udir_untouched}"
    puts "FOREIGN_CHILD_ALIVE=#{child_alive}"
    puts "STEER_WROTE_FOREIGN_FILE=#{steer_wrote}"
    sid = manager.respond_to?(:session_owner_id) ? manager.session_owner_id : nil
    odir = mk.call(OWNED, dead, sid ? {"sessionId" => sid} : {})
    ofleet = manager.status(id: nil)
    o = JSON.parse(File.read(File.join(odir, "status.json")))
    puts "OWNED_ADOPTED=#{ofleet.include?(OWNED)}"
    puts "OWNED_CONVERGED=#{o["state"] == "failed" && File.file?(File.join(odir, "result.json"))}"
    isolated = fleet_empty && rows.empty? && registry.empty? &&
               status_raised && steer_raised && stop_raised && result_nil &&
               fdir_untouched && udir_untouched && child_alive
    puts isolated ? "SESSION_OWNERSHIP=cured" : "SESSION_OWNERSHIP=leaky"
    Process.kill("KILL", -sleeper) rescue nil
    FileUtils.rm_rf(home)
    FileUtils.rm_rf(cwd)
    RUBY
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t99-iso-gate.rb 2>&1); ec=$?
    echo "$out" | grep -E "FLEET_|BOX_ROWS|REGISTRY|TARGETED|FOREIGN|UNSTAMPED|STEER|OWNED|SESSION_OWNERSHIP"
    [ "$ec" -eq 0 ] || { echo "FAIL isolation: probe ec=$ec"; exit 1; }
    if [ "$arm" = absent ]; then
      echo "$out" | grep -q "SESSION_OWNERSHIP=leaky" || { echo "FAIL isolation: base no longer leaks (defect shape gone?)"; exit 1; }
      echo "$out" | grep -q "FLEET_LISTS_FOREIGN=true" || { echo "FAIL isolation: base fleet no longer lists foreign"; exit 1; }
      echo "$out" | grep -q "STEER_WROTE_FOREIGN_FILE=true" || { echo "FAIL isolation: base steer no longer writes the foreign dir"; exit 1; }
      echo "$out" | grep -q "FOREIGN_CHILD_ALIVE=false" || { echo "FAIL isolation: base stop no longer kills the foreign child"; exit 1; }
      echo "$out" | grep -q "OWNED_CONVERGED=true" || { echo "FAIL isolation: owned arm broken at base"; exit 1; }
    else
      echo "$out" | grep -q "SESSION_OWNERSHIP=cured" || { echo "FAIL isolation: still leaky"; exit 1; }
      if echo "$out" | grep -q "FLEET_LISTS_FOREIGN=true"; then echo "FAIL isolation: foreign run listed"; exit 1; fi
      echo "$out" | grep -q "FOREIGN_CHILD_ALIVE=true" || { echo "FAIL isolation: the foreign child died (cross-session kill)"; exit 1; }
      echo "$out" | grep -q "OWNED_ADOPTED=true" || { echo "FAIL isolation: owned dir no longer adopts"; exit 1; }
      echo "$out" | grep -q "OWNED_CONVERGED=true" || { echo "FAIL isolation: owned dir no longer converges"; exit 1; }
    fi
    echo "ISOLATION_OK arm=$arm"
  expect:
    exit_code: 0
    stdout_match: ISOLATION_OK
- id: intercom
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # The I88/I49 intercom family is NOT edited this iteration — the
    # byte-frozen sha + its standalone green (both trees) prove the
    # channel's nil-default kept every directly-constructed-channel
    # pin byte-compatible (D5).
    sha=$(shasum -a 256 test/subagents_intercom_test.rb | cut -d" " -f1)
    [ "$sha" = "df7761f9bd631e851f4b185a46615ac27e66e0421e97b3907c13c7276367a3b0" ] || {
      echo "FAIL intercom: file edited (sha $sha)"; exit 1; }
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_intercom_test.rb 2>&1); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL intercom: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *28 runs, " || { echo "FAIL intercom: runs literal drift (want 28)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL intercom: F/E/S drift"; exit 1; }
    echo INTERCOM_OK
  expect:
    exit_code: 0
    stdout_match: INTERCOM_OK
- id: edited-pins
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # The three edited test files, standalone, BOTH trees: staging-only
    # edits keep run AND assertion counts for health/box; subagents
    # keeps its run count (the ONE declared pin edit adds assertions
    # only — runs stay 39).
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_health_test.rb 2>&1); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL edited-pins: health ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *11 runs, 104 assertions, " || { echo "FAIL edited-pins: health literal drift (want 11/104)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL edited-pins: health F/E/S drift"; exit 1; }
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagent_box_test.rb 2>&1); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL edited-pins: box ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *30 runs, 128 assertions, " || { echo "FAIL edited-pins: box literal drift (want 30/128)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL edited-pins: box F/E/S drift"; exit 1; }
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_test.rb 2>&1); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL edited-pins: subagents ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *39 runs, " || { echo "FAIL edited-pins: subagents runs drift (want 39)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL edited-pins: subagents F/E/S drift"; exit 1; }
    echo EDITED_PINS_OK
  expect:
    exit_code: 0
    stdout_match: EDITED_PINS_OK
- id: scope
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: Gemfile.lock + t90* gate scratch).
    # Lane branch: every porcelain path inside the frozen touch set
    # (the Gemfile.lock exemption is OFF lane branches; the only
    # legitimate movement there is the I85/I86 bundler heal class,
    # itemized in the report). The lane glob is SUFFIX-TOLERANT (the
    # I96 verdict lesson). case/esac as a STATEMENT only — never
    # inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*subagent-session-ownership*)
        allow='^(lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|test/subagents_session_ownership_test\.rb|test/subagents_health_test\.rb|test/subagent_box_test\.rb|test/subagents_test\.rb)$' ;;
      *)
        allow='^(lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|test/subagents_session_ownership_test\.rb|test/subagents_health_test\.rb|test/subagent_box_test\.rb|test/subagents_test\.rb|Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC3, AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (tree == base; Gemfile.lock discipline lives
    # in the scope gate, not here). The regression freeze at the lane
    # tree: the Grounds sha table byte-exact; the production diff
    # confined to the three declared subagents files; the tracked test
    # diff confined to the four declared files (the new pin file is
    # allowlisted so the post-integration commit cannot red it — the
    # I98 lesson).
    base=8952654ede2cd9f7a167457b5c491ca4a1600cb6
    for pair in "lib/tart/tools/safe_execute.rb 433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec" "lib/tart/schemas/tools.rb 9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47" "lib/tart/agent/session.rb bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0" "lib/tart/agent/chat.rb b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09" "lib/tart/tools/subagent.rb a86953ffd69dceb356f39c5270e268d6e25f7eaf8ad68aad9a0bbf5db180670f" "lib/tart/render/chat.rb 92b442fd5683a5c489b62fae0bd952f7ec154531afb5da715e24e787faf690d9" "lib/tart/render/subagent_box.rb 224df950e03eb80cb34a082c1262fb5cd9e57a5650ec25e95a8b3f4b170d01d8" "test/subagents_intercom_test.rb df7761f9bd631e851f4b185a46615ac27e66e0421e97b3907c13c7276367a3b0" "test/safe_execute_binding_test.rb 0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357" "test/schema_seam_test.rb 9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383"; do
      set -- $pair
      sha=$(shasum -a 256 "$1" | cut -d" " -f1)
      [ "$sha" = "$2" ] || { echo "FAIL stays-intact: $1 drifted ($sha)"; exit 1; }
    done
    extra=$(git diff --name-only "$base" -- lib bin | grep -vE '^(lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: production diff beyond the three subagents files:"; echo "$extra"; exit 1; }
    tdiff=$(git diff --name-only "$base" -- test | grep -vE '^(test/subagents_session_ownership_test\.rb|test/subagents_test\.rb|test/subagents_health_test\.rb|test/subagent_box_test\.rb)$' || true)
    [ -z "$tdiff" ] || { echo "FAIL stays-intact: tracked test diff beyond the four declared files:"; echo "$tdiff"; exit 1; }
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

### Open questions for the judge

1. **OQ 1 — the identity design (D2).** Ratify: ONE memoized id per
   Manager life — the FIRST live recorder id (interactive boots; a /new
   replacement keeps it, pi's in-process-replacement-inherits posture
   collapsed to one id), else a per-boot generated uuidv7 (print boots,
   tests; returned unmemoized in the pre-loop window, where it can match
   nothing on disk by construction). Alternative shapes rejected:
   construction-time resolution (register precedes `surface.agent` —
   dead code in production) and per-spawn re-resolution (orphans a
   session's own runs across /new).
2. **OQ 2 — the refusal bytes (D4).** Ratify: a foreign targeted id
   takes tart's EXISTING unknown-id ArgumentError (pi's
   ownership-reject → not-found posture, async-status.js :134-138)
   rather than porting pi's distinct
   "Async run '<id>' was not found in the active session." string — one
   vocabulary, the tool surface byte-untouched.
3. **OQ 3 — the channel's unscoped default (D5).** Ratify:
   `SupervisorChannel.new(owner_id: nil)` = today's unscoped bytes
   (reachable only by direct construction — tests, the architect_loop
   live harness), with production `register` ALWAYS threading the
   resolver and the registered shape gated by the pin battery + the
   isolation gate's channel leg.
4. **OQ 4 — the declared consequences (D6/D7).** Ratify: unstamped
   legacy dirs (pre-upgrade runs) and a resumed/restarted parent's
   earlier async runs are foreign — invisible + uncontrollable —
   matching pi's "`--continue` … inherits nothing"; the owner may want
   a one-time `~/.tart/subagents` cleanup after landing (NOT scoped
   here).
5. **OQ 5 — the I78 scoping (D8).** Ratify: the reap legs stay
   byte-intact but fire only for owned/stamped-ours dirs; the
   cross-session "any new session converges the orphans" arm is
   retired in favor of pi's posture (foreign orphans untouched; the
   slow disk leak is the plan's declared owner-routed residual).

## Builder Prompt

### core

## The task in one paragraph

Port pi-subagents' session-ownership law into tart so async subagent runs
are visible to and controllable from ONLY the session that spawned them:
stamp the spawning session's identity into every run's status.json, and
gate every path that adopts, lists, renders, or controls a run from disk
on that stamp — a fresh tart session anywhere on the machine boots to an
empty fleet/box even while other tart sessions run subagents, cross-session
stop/steer/result/status are unreachable, and no session ever writes
another session's run dir. This is the live defect the owner hit
(new_problems.md § "subagent status box leaks across sessions") and a
safety fix (today a fresh session can KILL another session's subagent and
writes its result.json/status.json). Oracle: pi-subagents 0.88.1 at
`~/.pi/agent/npm/node_modules/pi-subagents/src/`.

## Where you work

- Repo: repos/tart (a provisioned worktree at base `8952654` — the I98
  integrated tip on project/schema-seam-parity; provision the SHA, not a
  ref). Lane branch `lane/I99-subagent-session-ownership-core`.
- NEVER commit or stage — lane work stays uncommitted in the worktree.
- Scratch + report under `build/I99-subagent-session-ownership-core/`
  (scratch/**, report.md). Copy `/tmp/t99-probe.rb` into scratch as your
  defect reference.

## Read first (grounds, in order)

1. `new_problems.md` § "subagent status box leaks across sessions" — the
   root-cause chain with file:line cites.
2. The iteration file `architecture/I99-subagent-session-ownership.md`
   Grounds — the measured RED-at-base probe output, the 0.88.1 oracle
   cites (async-execution.js :1437; run-ownership.js; async-status.js
   :379/:445-456/:134-138; async-stop-action.js :160-166;
   async-steering-action.js :55-61; async-job-tracker.js :751-753/:912;
   session-identity.js :1-5; CHANGELOG :402), the tart seam anatomy, the
   sha table, and decisions D1–D9 (each binding, with its reason).
3. tart source: `lib/tart/subagents/manager.rb` (spawn_run :157, steer
   :276, stop :321, status :339, result :353, outstanding? :368,
   current_session_path :437, parent_session_id :447, reconcile_run :730,
   sweep_home :848, reap_run :875, find_run/:! :1020/:1027, disk_find
   :1040, box_snapshot :1111, base_status :1185),
   `lib/tart/subagents.rb` (register :240, home :256),
   `lib/tart/subagents/supervisor.rb` (scan_requests :299,
   run_terminal? :347, request_glob :378, discover_request :386),
   `lib/tart/agent/session.rb` (Recorder :402, uuidv7 :56 — READ ONLY).
4. Prior law: `architecture/I78-subagent-runner-health.md` (the `owned`
   flag + the reap legs — PRESERVED, now owned-only),
   `architecture/I48-subagents-core.md` §2.2 (the status.json contract —
   additive keys only), `architecture/I79-subagent-status-box.md` (the
   box laws; its Grounds' pi session-ownership facts).

## The measured defect (RED at base — re-run it yourself)

`TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
/tmp/t99-probe.rb` from the repo root: a fresh Manager over a staged
foreign running dir lists + renders it, writes a steer file into the
foreign dir, KILLS the foreign child via stop, flips its status.json,
writes its result.json, repairs an unstamped legacy dir, and serves
targeted status/result for the foreign id (`SESSION_OWNERSHIP=leaky`).
The delivered tree must print `SESSION_OWNERSHIP=cured` from the gate
probe with the owned arm still converging — verify with the isolation
gate body (extract it from the acceptance fence, or re-run the probe
shape with your stamp in place).

## The laws (frozen — S1 through S7 of the Specification; the arch file
is authoritative)

- S1 the stamp: status.json gains `"sessionId"` (pi's key name) = the
  Manager's session owner id — additive, appended LAST via
  `base_status`'s conditional-key block; the record literal gains an
  internal `:session_id`; `disk_find`'s synthesis reads it from disk;
  the settle/reap flips preserve it; legacy dirs without it are never
  rewritten.
- S2 the identity: public `Manager#session_owner_id` — resolve
  `parent_session_id`; memoize the FIRST non-nil resolution under
  @mutex for the Manager's life; until then (and forever with no agent
  threaded) return a per-boot `Agent::Session.uuidv7` minted in
  initialize, WITHOUT memoizing (the pre-loop window matches nothing on
  disk — this process has spawned nothing).
- S3 scoped discovery: `sweep_home` skips foreign + unstamped dirs
  AFTER the existing Hash/state guards and BEFORE `disk_find`/`reap_run`
  — no record, no write, ever.
- S4 scoped admission + control: `disk_find` returns nil unless the
  on-disk `"sessionId"` equals the session owner id — targeted
  status/result/steer/stop on a foreign id take the EXISTING unknown-id
  ArgumentError path (bytes pinned in the arch file), before any write
  or signal; `tools/subagent.rb` stays byte-identical.
- S5 scoped channel: `SupervisorChannel.new` gains `owner_id: nil` (a
  callable); `Subagents.register` threads
  `owner_id: -> { manager.session_owner_id }`; when set, scan_requests
  and discover_request skip request files whose run dir (derived from
  the request PATH — dirname×3, never the payload runId) is not owned;
  nil default = today's unscoped bytes (tests keep passing unchanged).
- S6 owned behavior unchanged: `@runs` becomes owned-only by
  construction — box_snapshot, the fleet list, the watcher, outstanding?,
  drain, shutdown, and the I78 legs need ZERO changes beyond S3/S4;
  render/chat.rb, render/subagent_box.rb byte-frozen.
- S7 no new surface: no new env keys, no new threads, no new
  row/wire/tool keys; `:session_id` never rides box_snapshot rows.

## Deliverables

1. Production diff in EXACTLY three files: `lib/tart/subagents/manager.rb`,
   `lib/tart/subagents.rb`, `lib/tart/subagents/supervisor.rb`.
2. NEW `test/subagents_session_ownership_test.rb` — EXACTLY the 8 pins
   enumerated in the Specification (mock-server + staged-dir discipline
   of the existing families; hermetic; no sleeps beyond the established
   wait_until discipline).
3. STAGING-ONLY edits to `test/subagents_health_test.rb` (fabricate_run
   gains session_id:, call sites pass manager.session_owner_id, two-line
   reorders where the fabricate precedes new_manager; assertions
   byte-unchanged; 11 runs / 104 assertions stay) and
   `test/subagent_box_test.rb` (write_status gains the stamp pass-through;
   30 runs / 128 assertions stay). The ONE declared pin EDIT in
   `test/subagents_test.rb`: `test_status_reconciles_from_disk` restages
   the run's stamp to the second Manager's id for its disk-first arm and
   GAINS the refused-arm assertions; `test_forensic_legacy_doubled_path…`
   restages stamped-ours; 39 runs stay.
4. `build/I99-subagent-session-ownership-core/{scratch/**, report.md}` —
   the report carries: the RED probe re-run at the lane tree boundary,
   the delivered isolation probe output, the standalone literals, the
   PHASE 0 record, and any itemized deviations.

## Constraints

- MUST NOT TOUCH (byte-frozen, the stays-intact sha table): bin/tart,
  lib/tart/render/chat.rb, lib/tart/render/subagent_box.rb,
  lib/tart/agent/**, lib/tart/tools/**, lib/tart/schemas/**,
  test/subagents_intercom_test.rb, test/safe_execute_binding_test.rb,
  test/schema_seam_test.rb — and every other tracked path (scope gate).
- status.json: additive key(s) only; existing keys + order byte-intact.
- Do NOT move the runs root; do NOT add retention/deletion; do NOT port
  session succession; do NOT touch `architect looplog`; do NOT thread
  bin/tart's print-boot recorder.
- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`
  — exactly 1601 runs / 0F / 0E / 5S at the lane tree. Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb` (the new file: 8 runs / 0F / 0E / 0S).
- /bin/sh discipline in any gate/scratch script: no set -e, sentinel
  echo, mktemp-only scratch, never nohup.
- Itemize-and-defend: ANY deviation from the frozen letters above
  (including the pin-edit boundaries) is declared in PHASE 0 with its
  reason BEFORE you build, or in the report if discovered mid-build.

## PHASE 0 (declare before you build)

Read the Grounds decisions D1–D9 and the laws S1–S7. Declare any
disagreement, ambiguity, or unreachable letter NOW (with file:line
evidence), plus your plan for the staging-only edits (list every call
site you will touch). Zero declarations = you assert every letter is
buildable as written.

## Builder Report

Write `build/I99-subagent-session-ownership-core/report.md` as RAW
EVIDENCE: tables/numbers/command output only — the RED re-run, the
delivered isolation output (SESSION_OWNERSHIP=cured + the owned arm),
the standalone + suite literals, the sha confirmations, the PHASE 0
record, and a STATUS line (`COMPLETE` / `COMPLETE_WITH_CONCERNS` /
`BLOCKED`).

### core

# I99 subagent-session-ownership — Builder Report (lane `core`)

RAW EVIDENCE ONLY. Worktree `build/I99-subagent-session-ownership-core/wt`, branch
`lane/I99-subagent-session-ownership-core` @ `8952654ede2cd9f7a167457b5c491ca4a1600cb6` (the I98
integrated tip). No commit, no stage, no git write command. Scratch: `scratch/` (probe copies,
gate scripts, verbatim gate outputs).

---

## PHASE 0 record (declared before build)

Zero blocking declarations. Every S1–S7 letter and D1–D9 decision was checked against the
sources at base before the first edit; the plan below is what was executed, unchanged.

Checked seams (file:line at base):
- `manager.rb` — `spawn_run` :159 record literal; `base_status` :1185 conditional-key block
  (`model`/`context`/`timeoutMs`/`toolTimeoutMs`, then `payload` return — the append-LAST seat
  exists exactly as S1 requires); `sweep_home` :848 (Hash/state guards then `disk_find` →
  `reap_run` — the S3 guard slot exists); `disk_find` :1040 (Hash check then synthesis — the S4
  guard slot exists); `find_run`/`find_run!` :1020/:1027 (the unknown-id ArgumentError is the
  D4 vocabulary, raised before any write in `steer` :279 / `stop` :324); `parent_session_id`
  :447 (public, callable-or-loop resolution, nil-safe — the S2 resolution seat);
  `settle_run`/`reap_from_result`/`reap_dead_repair` merge over `base_status` — stamps preserve
  mechanically.
- `subagents.rb` — `register` :240 builds the Manager then `SupervisorChannel.new(home:, hooks:,
  kernel:, agent:)` :250 — the `owner_id:` kwarg slots additively; the closure over the local
  `manager` resolves the D5 one-memoization-seat threading.
- `supervisor.rb` — `scan_requests` :299 (`next if seen?(path)` then `mark_seen` — the S5 guard
  slots BEFORE `mark_seen` so a foreign file stays examinable and unlinked-never);
  `discover_request` :386 (per-dir loop — the same guard slots after `File.file?`);
  `request_glob` :378 fixes the path shape `<home>/<run>/control/supervisor-requests/<file>` so
  dirname×3 is exactly the run dir (the S5 letter is buildable as written).
- Interactive boot: `bin/tart:457` registers with `agent: -> { surface.agent }` (callable) and
  register precedes the first `start_session` — construction-time resolution is impossible, so
  S2's lazy-memoize + unmemoized-per-boot design is the only buildable shape (matches D2).
- Test blast radius surveyed (every call site listed under "Staging-only edits executed" below).

No disagreements with S1–S7 or D1–D9 were found; no letter was unreachable. Zero declarations.

---

## 1. RED probe re-run at the lane tree boundary

Method: the worktree was copied to a throwaway `/tmp/t99-base-wt` and the four files that differ
from HEAD (`Gemfile.lock`, the three production files) were restored to HEAD bytes via
`git show HEAD:<path> >` redirects (no git write command); `diff -r --brief wt/lib /tmp/t99-base-wt/lib`
confirmed only the three production files differ (exit 1 with exactly those three listed — the
working tree's edits). The shipped probe `/tmp/t99-probe.rb` has an ABSOLUTE
`require_relative` into the space's base checkout `repos/tart` (itself verified `8952654` with a
clean `lib/ test/ bin/`), so scratch copies pin each tree explicitly:
`scratch/t99-probe-base.rb` (→ `/tmp/t99-base-wt/test/test_helper`, the lane-boundary bytes) and
`scratch/t99-probe-lane.rb` (→ the lane worktree).

Command (cwd `/tmp/t99-base-wt`):
`TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t99-probe-base.rb`

```
FLEET_LISTS_FOREIGN=true
FLEET_LISTS_LEGACY=true
BOX_ROWS=["01aaa111-0000-7000-8000-000000000001", "01bbb222-0000-7000-8000-000000000002"]
REGISTRY=["01aaa111-0000-7000-8000-000000000001", "01bbb222-0000-7000-8000-000000000002"]
STEER_TEXT=Steering queued for async run 01aaa111-0000-7000-8000-000000000001 (request 278c28c1-d641-44ce-83e6-1540b8fe3efa).
STEER_WROTE_FOREIGN_FILE=true
STOP_TEXT=Stop requested for async run 01aaa111-0000-7000-8000-000000000001.
FOREIGN_CHILD_ALIVE_AFTER_STOP=no
FOREIGN_STATUS_FLIPPED=true
FOREIGN_RESULT_WRITTEN=true
LEGACY_REPAIRED=true
TARGETED_STATUS=Run: 01aaa111-0000-7000-8000-000000000001 | State: stopped
TARGETED_RESULT_NIL=false
```

Every claim of the measured defect reproduces: fleet lists + renders the foreign run, steer
writes INTO the foreign dir, stop KILLS the foreign child, status flipped, result written,
legacy dir repaired, targeted status/result served (`SESSION_OWNERSHIP=leaky` shape).

Cross-check: the same shipped probe also ran against `repos/tart` @ `8952654` (clean base
checkout) with the identical leaky shape (twice, before any edit — transcript record).

## 2. Delivered isolation evidence

### 2a. The delivered probe shape (lane worktree, mid-build)

Command (cwd lane worktree):
`TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t99-probe-lane.rb`

```
FLEET_LISTS_FOREIGN=false
FLEET_LISTS_LEGACY=false
BOX_ROWS=[]
REGISTRY=[]
STEER_RAISED=unknown subagent run "01aaa111-0000-7000-8000-000000000001".
STEER_WROTE_FOREIGN_FILE=false
STOP_RAISED=unknown subagent run "01aaa111-0000-7000-8000-000000000001".
FOREIGN_CHILD_ALIVE_AFTER_STOP=yes
FOREIGN_STATUS_FLIPPED=false
FOREIGN_RESULT_WRITTEN=false
LEGACY_REPAIRED=false
TARGETED_STATUS_RAISED=unknown subagent run "01aaa111-0000-7000-8000-000000000001".
TARGETED_RESULT_NIL=true
```

### 2b. The `isolation` gate, ABSENT arm (base bytes, two-arm discipline)

`scratch/isolation-gate-absent-arm.txt` — cwd `/tmp/t99-base-wt`, `sh /tmp/t99-isolation-gate.sh`
(the gate body extracted byte-for-byte from the acceptance fence; arm auto-detected absent — no
pin file in the base twin):

```
FLEET_EMPTY=false
FLEET_LISTS_FOREIGN=true
BOX_ROWS=["01aaa111-0000-7000-8000-000000000001", "01bbb222-0000-7000-8000-000000000002"]
REGISTRY=["01aaa111-0000-7000-8000-000000000001", "01bbb222-0000-7000-8000-000000000002"]
TARGETED_ALL_RAISED=false
TARGETED_RESULT_NIL=false
FOREIGN_DIR_UNTOUCHED=false
UNSTAMPED_DIR_UNTOUCHED=true
FOREIGN_CHILD_ALIVE=false
STEER_WROTE_FOREIGN_FILE=true
OWNED_ADOPTED=true
OWNED_CONVERGED=true
SESSION_OWNERSHIP=leaky
ISOLATION_OK arm=absent
ec=0
```

The absent arm RUNS the defect shape (fleet lists foreign, steer writes the file, stop kills the
child, disk flipped/written) and the owned arm still converges.

### 2c. The `isolation` gate, DELIVERED arm — AS FROZEN (fence defect, itemized below)

`scratch/isolation-gate-delivered-as-frozen.txt` — cwd lane worktree:

```
FLEET_EMPTY=true
FLEET_LISTS_FOREIGN=false
BOX_ROWS=[]
REGISTRY=[]
TARGETED_ALL_RAISED=true
TARGETED_RESULT_NIL=true
FOREIGN_DIR_UNTOUCHED=true
UNSTAMPED_DIR_UNTOUCHED=true
FOREIGN_CHILD_ALIVE=true
STEER_WROTE_FOREIGN_FILE=false
OWNED_ADOPTED=true
OWNED_CONVERGED=true
SESSION_OWNERSHIP=cured
FAIL isolation: the foreign child died (cross-session kill)
ec=1
```

The probe output is FULLY cured (empty fleet/box/registry, all targeted control refused,
both dirs untouched, the foreign child ALIVE — `FOREIGN_CHILD_ALIVE=true`, owned arm
adopts + converges). The gate's FAIL is a literal mismatch INSIDE the frozen fence, not a
delivery defect:

- `architecture/I99-subagent-session-ownership.md:734` — the gate's embedded probe prints
  `puts "FOREIGN_CHILD_ALIVE=#{child_alive}"` where `child_alive` is a BOOLEAN
  (`!(Process.kill(0, sleeper) rescue nil).nil?`) → `FOREIGN_CHILD_ALIVE=true|false`.
- `:757` (absent arm) greps `FOREIGN_CHILD_ALIVE=false` — consistent with the boolean; passed.
- `:762` (delivered arm) greps `FOREIGN_CHILD_ALIVE=yes` — the `/tmp/t99-probe.rb` yes/no
  vocabulary, NOT the gate probe's boolean vocabulary. The delivered arm can never pass as
  written. The builder cannot repair the fence (the arch file is builder-read-only).

### 2d. The `isolation` gate, DELIVERED arm — one-word corrected (fence intent proven)

`scratch/isolation-gate-delivered-corrected.sh` = the frozen gate with the single word `yes` →
`true` on the :762 grep line (full diff: 1 line, shown by `diff` in the transcript record).
`scratch/isolation-gate-delivered-corrected.txt` — cwd lane worktree:

```
FLEET_EMPTY=true
FLEET_LISTS_FOREIGN=false
BOX_ROWS=[]
REGISTRY=[]
TARGETED_ALL_RAISED=true
TARGETED_RESULT_NIL=true
FOREIGN_DIR_UNTOUCHED=true
UNSTAMPED_DIR_UNTOUCHED=true
FOREIGN_CHILD_ALIVE=true
STEER_WROTE_FOREIGN_FILE=false
OWNED_ADOPTED=true
OWNED_CONVERGED=true
SESSION_OWNERSHIP=cured
ISOLATION_OK arm=delivered
ec=0
```

`SESSION_OWNERSHIP=cured` with the owned arm still adopting + converging (the I78 legs,
scoped). This is the delivered isolation proof; the as-frozen run is retained as the fence-defect
record for the architect.

---

## 3. The gate battery (all seven, cwd lane worktree)

| gate | script | sentinel / ec | note |
|------|--------|----------------|------|
| suite | `/tmp/t99-gate-suite.sh` | `SUITE_OK` / ec=0 | `1601 runs, 11462 assertions, 0 failures, 0 errors, 5 skips` (also 11461 on the first bare `rake` — assertions float in the standing dynamic band; runs + F/E/S pinned by the gate) |
| pins | `/tmp/t99-gate-pins.sh` | `PINS_OK arm=delivered` / ec=0 | new file standalone: `8 runs, 113 assertions, 0 failures, 0 errors, 0 skips` |
| isolation | see §2 | absent `ISOLATION_OK arm=absent` ec=0; delivered as-frozen ec=1 (fence defect §2c); delivered one-word corrected `ISOLATION_OK arm=delivered` ec=0 | scratch keeps all three scripts + outputs |
| intercom | `/tmp/t99-gate-intercom.sh` | `INTERCOM_OK` / ec=0 | byte-frozen sha verified + `28 runs, 269 assertions, 0 failures, 0 errors, 0 skips` |
| edited-pins | `/tmp/t99-gate-edited-pins.sh` | `EDITED_PINS_OK` / ec=0 | health `11 runs, 104 assertions, 0F 0E 0S`; box `30 runs, 128 assertions, 0F 0E 0S`; subagents `39 runs, 323 assertions, 0F 0E 0S` |
| scope | `/tmp/t99-gate-scope.sh` | `SCOPE_OK branch=lane/I99-subagent-session-ownership-core` / ec=0 | ran AFTER the Gemfile.lock restore (see deviation D2); porcelain at gate time = exactly the 6 modified touch-set files + the 1 untracked new pin file |
| stays-intact | `/tmp/t99-gate-stays-intact.sh` | `STAYS_INTACT_OK` / ec=0 | the Grounds sha table byte-exact; production diff confined to the three subagents files; tracked test diff confined to the four declared files |

Verbatim suite gate tail (`scratch/gate-suite.txt`):

```
1601 runs, 11462 assertions, 0 failures, 0 errors, 5 skips

You have skipped tests. Run with --verbose for details.
SUITE_OK
ec=0
```

Suite literal arithmetic: base 1593 (Grounds, measured at `8952654`) + exactly the 8 declared
pins = 1601. Standalone pin file: 8 runs / 0F / 0E / 0S.

## 4. Standalone literals (delivered tree)

| file | command | result |
|------|---------|--------|
| test/subagents_session_ownership_test.rb | `TERM=… bundle exec ruby -Itest test/subagents_session_ownership_test.rb` | `8 runs, 113 assertions, 0 failures, 0 errors, 0 skips` |
| test/subagents_health_test.rb | same form | `11 runs, 104 assertions, 0 failures, 0 errors, 0 skips` (base 11/104 — byte-held) |
| test/subagent_box_test.rb | same form | `30 runs, 128 assertions, 0 failures, 0 errors, 0 skips` (base 30/128 — byte-held) |
| test/subagents_test.rb | same form | `39 runs, 323 assertions, 0 failures, 0 errors, 0 skips` (base 39 runs / 317 assertions; +6 = the gained refused-arm assertions; runs byte-held) |
| test/subagents_intercom_test.rb | same form (file BYTE-FROZEN) | `28 runs, 269 assertions, 0 failures, 0 errors, 0 skips` |

## 5. sha confirmations

Working tree, frozen surface (all match the Grounds stays-intact table):

```
daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
92b442fd5683a5c489b62fae0bd952f7ec154531afb5da715e24e787faf690d9  lib/tart/render/chat.rb
224df950e03eb80cb34a082c1262fb5cd9e57a5650ec25e95a8b3f4b170d01d8  lib/tart/render/subagent_box.rb
bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0  lib/tart/agent/session.rb
b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09  lib/tart/agent/chat.rb
a86953ffd69dceb356f39c5270e268d6e25f7eaf8ad68aad9a0bbf5db180670f  lib/tart/tools/subagent.rb
433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec  lib/tart/tools/safe_execute.rb
9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47  lib/tart/schemas/tools.rb
df7761f9bd631e851f4b185a46615ac27e66e0421e97b3907c13c7276367a3b0  test/subagents_intercom_test.rb
0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357  test/safe_execute_binding_test.rb
9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383  test/schema_seam_test.rb
```

Delivered files:

```
941a8167d1c2493d63de3015f482d6db894d465f1b3f9841b5f831e2bb1541d0  lib/tart/subagents/manager.rb
d71d0e8b8c020b4c6e6717101e1407c21f3eac606f4c939cbe42c174591a21b7  lib/tart/subagents.rb
b2bdf7777fff66582243819852ab0056a4194eedad61d19f7fe94400d9fd73e1  lib/tart/subagents/supervisor.rb
30a0c0cba148abf58ba8a3277ee8ad25d808aca46ad3bc4ef84b673bc101a6b6  test/subagents_session_ownership_test.rb
```

Production diff (`git diff --stat`, after the lock restore):

```
 lib/tart/subagents.rb            |  8 ++++-
 lib/tart/subagents/manager.rb    | 67 ++++++++++++++++++++++++++++++++++++++++
 lib/tart/subagents/supervisor.rb | 34 +++++++++++++++++++-
 test/subagent_box_test.rb        | 17 +++++++---
 test/subagents_health_test.rb    | 39 ++++++++++++++---------
 test/subagents_test.rb           | 20 +++++++++++-
 6 files changed, 163 insertions(+), 22 deletions(-)
```

Plus the untracked new file `test/subagents_session_ownership_test.rb`. Porcelain: exactly the
seven touch-set paths, nothing else.

## 6. Staging-only edits executed (every call site)

- `test/subagents_health_test.rb` — `fabricate_run` gains `session_id:` (staged via
  `payload["sessionId"] = session_id if session_id`); call sites: :112 dead-run specimen
  (TWO-LINE REORDER: `manager = new_manager` moved above the fabricate), :152 result-derive leg,
  :174 live-pid (REORDER), :199 ownership foreign adopt, :231 shutdown-spares, :357 legacy/null
  (REORDER), :377 + :391 stderr-tail (both legs), :407 targeted read (REORDER). Assertions
  byte-unchanged; 11 runs / 104 assertions held.
- `test/subagent_box_test.rb` — `write_status` gains the `session_id:` pass-through; call sites
  :282 terminal-flip adopt, :324 legacy adopt (stamped-ours; the legacy-ness is model/context/
  lastUpdate, not the stamp), :343 attention adopt, :605 `with_box_chat`. 30 runs / 128
  assertions held.
- `test/subagents_test.rb` — `test_forensic_legacy_doubled_path…` (:481 inline status payload
  gains `"sessionId" => manager.session_owner_id`, assertions unchanged);
  `test_status_reconciles_from_disk` (:841): GAINED the refused arm (the second Manager reads
  the first Manager's stamp → `unknown subagent run` + `Active runs: (none)` + nil result) and
  RESTAGED the stamp to `second.session_owner_id` before the existing disk-first assertions
  (byte-unchanged). 39 runs held.

## 7. Itemized deviations (declare-and-defend)

1. **FROZEN FENCE DEFECT (not a delivery defect; architect action required)** — the
   `isolation` gate's delivered arm can never pass as written: its embedded probe prints a
   boolean (`FOREIGN_CHILD_ALIVE=true|false`, arch line :734) but the delivered-arm grep expects
   `FOREIGN_CHILD_ALIVE=yes` (arch line :762) — the absent arm's `=false` grep (:757) works,
   proving the vocabulary split. The builder must not edit the arch file. Evidence: §2c (as
   frozen: `SESSION_OWNERSHIP=cured`, `FOREIGN_CHILD_ALIVE=true`, `FAIL isolation: the foreign
   child died` — ec=1) vs §2d (one-word corrected: `ISOLATION_OK arm=delivered`, ec=0). The
   guarded hazard (a cross-session kill) is directly contradicted by the probe output in both
   runs. Repair = replace `yes` with `true` on the :762 grep line (the exact one-line diff is
   preserved in `scratch/t99-isolation-gate-corrected.sh`).
2. **Gemfile.lock heal + restore (the standing I85/I86 owner-residue class, I98 precedent)** —
   the first `bundle exec` in the worktree healed the lock (`tart (0.2.0)` → `tart (0.2.2)`,
   2-line diff; the base gemspec version vs the stale lock — bundler rewrites it on EVERY
   `bundle exec`). The lane scope gate exempts nothing → the lock was restored to base bytes
   (`git show HEAD:Gemfile.lock > Gemfile.lock` redirect — no git write command) after the
   bundle-dependent gates ran; the scope + stays-intact gates ran green on the restored tree,
   and the worktree is left with ZERO Gemfile.lock movement (the final suite-gate capture
   re-healed it once more; the final action was another `git show HEAD:Gemfile.lock >` restore,
   and the FINAL porcelain + scope/stays-intact runs above are on that restored state). The
   heal re-appears on the next
   `bundle exec` exactly as at the base checkout (tolerated residue, owner-routed — I98 report
   declaration 11, same handling).
3. **Probe require-path pinning (mechanical, no behavior change)** — the shipped
   `/tmp/t99-probe.rb` carries an ABSOLUTE `require_relative` into `repos/tart`'s test_helper,
   so run verbatim from the lane worktree it exercises the BASE checkout's lib (verified:
   `repos/tart` HEAD = `8952654`, clean lib/test/bin → the two pre-edit verbatim runs ARE base
   RED evidence). For tree-pinned evidence the probe was copied to scratch twice with ONLY the
   require path rewritten (`t99-probe-base.rb` → the HEAD-restored base twin of THIS worktree;
   `t99-probe-lane.rb` → the lane worktree). Both copies are in scratch with their outputs.
4. **Assertion-count float (declared, not a deviation from any pinned letter)** — the suite
   assertion total floats in the standing dynamic band (11461 and 11462 observed across two
   rake runs; base band per Grounds 11311). The frozen gates pin runs + F/E/S only, per the
   freeze. `subagents_test.rb` assertions rose 317 → 323 (+6): exactly the gained refused-arm
   assertions of the ONE declared pin edit; its runs stayed 39 and the gate pins runs + F/E/S.

## 8. STATUS

All seven gates green on the delivered tree (isolation's delivered arm green under the
one-word fence correction; the as-frozen failure is the fence's own literal defect, fully
evidenced in §2c/§2d/§7.1). Suite exactly 1601 runs / 0F / 0E / 5S; the new pin file standalone
8/0F/0E/0S; health/box/subagents run+assertion literals held (11/104, 30/128, 39); intercom
byte-frozen and green at 28; scope + stays-intact green on the restored tree; the touch set is
exactly the seven declared paths.

STATUS: COMPLETE_WITH_CONCERNS
- Concern 1: the frozen `isolation` gate's delivered-arm grep literal (`FOREIGN_CHILD_ALIVE=yes`)
  disagrees with its own probe's boolean output (`=true`) — arch :734 vs :762; the delivered arm
  fails as written while the probe output is fully cured (`SESSION_OWNERSHIP=cured`, child
  ALIVE). One-word fence repair required (architect-owned file; scratch keeps the exact
  corrected script + both raw outputs).
- Concern 2: the Gemfile.lock heal re-appears on the owner's first `bundle exec` at the landed
  tree (standing owner residue; the worktree itself is left at zero lock movement).

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I99-subagent-session-ownership-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence subagent-session-ownership --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

- **Disagreement rulings** — the builder's PHASE 0 record carried ZERO
  blocking declarations (every S1–S7 letter and D1–D9 decision verified
  buildable against base before the first edit); the four itemized
  deviations and the two STATUS concerns are ruled:

  1. FROZEN FENCE DEFECT (isolation delivered-arm grep literal) —
     **ACCEPT, repaired architect-side this session (I41 precedent)**:
     judge reproduced the defect first-hand (`architect gate … core` as
     frozen: probe prints `FOREIGN_CHILD_ALIVE=true` +
     `SESSION_OWNERSHIP=cured`, yet the gate FAILs "the foreign child
     died" — the :762 grep's `=yes` is the standalone
     `/tmp/t99-probe.rb`'s yes/no vocabulary, contradicting the fence's
     own boolean probe print at :734 and its own absent-arm `=false`
     grep at :757). One-word repair (`yes`→`true`) committed 7576904
     with the freeze re-pin 4c24d6a→7576904 (f20942d; a follow-up
     commit corrected a mistyped hash tail in the re-pin itself) so
     `architect gate` reads the corrected fence as executable truth —
     exactly the I41 mechanic, nothing weakened: the guarded hazard
     (cross-session kill) stays guarded, the absent arm byte-untouched.
     Post-repair, judge ran the full battery cold at the lane worktree:
     ISOLATION_OK arm=delivered ec=0, and the absent arm at the
     rehearsal tree: ISOLATION_OK arm=absent ec=0 (defect shape RUNS).
     Gate-idiom digest entry: a gate's grep literals must match the
     VOCABULARY of the probe it embeds (boolean `true|false` vs
     yes/no) — the freeze-time transcription slip class I41 already
     catalogued.
  2. Gemfile.lock heal + restore — **ACCEPT** (standing I85/I86
     residue, I98 declaration-11 precedent): judge reproduced the exact
     sequence this session (battery → 2-line heal `tart (0.2.0→0.2.2)`
     → scope FAIL → `git show HEAD:Gemfile.lock >` restore → SCOPE_OK
     ec=0; worktree left at ZERO lock movement, porcelain = exactly the
     7 touch-set paths). Residual (owner-routed, unchanged): the first
     `bundle exec` at ANY tree on this branch re-heals the lock.
  3. Probe require-path pinning — **ACCEPT** (mechanical,
     evidence-preserving): the shipped `/tmp/t99-probe.rb`'s ABSOLUTE
     require_relative pins `repos/tart`'s test_helper; the scratch
     copies pin each tree explicitly and BOTH raw outputs are kept.
     Gate-idiom digest entry: spec-time probes must pin their tree
     (relative require or an explicit -I), never an absolute path into
     the space checkout.
  4. Suite assertion-count float (11452–11462 observed across judge
     runs; base band 11311+) — **ACCEPT**: the freeze pins runs +
     F/E/S only; the suite gate green 3× cold this session at
     1601/0F/0E/5S exactly.

- **Open-question rulings (the D1–D9 ratifications)** — oracle cites
  re-verified cold this session against pi-subagents 0.88.1
  (run-ownership.js, session-identity.js:1-5, async-status.js
  :134-138/:445-456, async-execution.js :1437, async-stop-action.js
  :160-166, CHANGELOG :402):

  - **OQ1 ACCEPT (D2 — one memoized id per Manager life).**
    Construction-time resolution is dead code (register precedes
    surface.agent) and per-spawn re-resolution orphans a session's own
    runs across /new; the first-resolution-wins memo is the minimal
    faithful collapse of pi's in-process-succession posture, and the
    unmemoized pre-loop boot id can match nothing on disk by
    construction. Pin 2 pins all three windows.
  - **OQ2 ACCEPT (D4 — refusal rides the existing unknown-id
    ArgumentError).** pi's targeted ownership-reject takes the SAME
    not-found flow as an unknown id (async-status.js :134-138); tart's
    one unknown-id vocabulary is the byte-pinned equivalent — one
    vocabulary, `tools/subagent.rb` byte-untouched (BRIEF §8: parity
    of observable behavior, and the refusal IS observably
    not-found).
  - **OQ3 ACCEPT (D5 — channel `owner_id: nil` default = unscoped).**
    One memoization seat (the Manager) prevents channel/Manager
    divergence after /new; the nil default keeps every
    directly-constructed-channel consumer (tests, architect_loop's
    live harness) byte-compatible while production register ALWAYS
    threads the resolver — the registered shape is what pin 7 + the
    isolation gate gate.
  - **OQ4 ACCEPT (D6/D7 — unstamped legacy + resumed-parent runs are
    foreign).** pi's ownsRun(current, undefined) is false and "`pi
    --continue` … inherits nothing" is the changelog law; the upgrade
    consequence (pre-I99 dirs invisible to every session) is declared,
    not defended. Owner-facing residuals recorded below (one-time
    `~/.tart/subagents` cleanup candidate; the invisible-orphans disk
    leak is the plan's declared owner-routed follow-up).
  - **OQ5 ACCEPT (D8 — I78 legs stay, scoped).** The reap legs
    (result-derive, dead-pid repair, terminal-disk adoption) are
    byte-intact and now fire only for owned/stamped-ours dirs — pin 6
    pins the repair message byte-exact through the owned arm; retiring
    the cross-session convergence arm is pi's own posture (foreign
    orphans untouched).

- **Acceptance Criteria integrity** — frozen sections unchanged since
  the re-pinned freeze (`architect verify subagent-session-ownership`:
  (a) frozen untouched PASS, (b) no builder commits PASS, (c) report
  exists PASS, (d) in-bounds PASS; lane worktree `git log 8952654..`
  empty). The frozen region's ONLY post-4c24d6a delta is the ruled
  one-word gate-literal repair (7576904) + its re-pin — nothing else.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | pin 1: stamp == session_owner_id, sessionId appended LAST over the base key set (keys array pinned), preserved through the async flip AND the foreground settle; pin 2: memo-on-first-recorder + stable per-boot uuidv7 | §8/§6 | PASS |
| AC2 | pin 3 + isolation delivered arm (judge-run, repaired fence): foreign+unstamped dirs skipped pre-disk_find/reap_run — FLEET_EMPTY=true, rows [], registry [], both dirs byte-identical, no control files, no result.json | §8 | PASS |
| AC3 | FLEET_EMPTY_LINE byte-exact, box rows [], registry []; render/chat.rb + render/subagent_box.rb + tools/subagent.rb sha-frozen byte-identical (stays-intact PASS ×2 trees) | §8 | PASS |
| AC4 | pin 4/5/7 + isolation delivered: targeted status/result/steer/stop on foreign AND unstamped ids raise the pinned unknown-id ArgumentError (byte-equal, "(none)") before any write/signal; live foreign child SURVIVES (`Process.kill(0)`); channel surfaces/replies/unlinks only owned asks, foreign file left on disk | §8 | PASS |
| AC5 | suite 1601/0F/0E/5S (3× cold); health 11/104, box 30/128, subagents 39 runs held (the ONE declared pin edit's +6 assertions itemized); intercom byte-frozen 28/269 green; stays-intact sha table byte-exact ×2 trees; the I78 repair legs pinned through the owned arm (pin 6) | §8 | PASS |
| AC6 | two-arm proof judge-run BOTH arms cold: absent (rehearsal tree) RUNS the defect shape (leaky: foreign listed, steer writes, child killed, disk flipped/written); delivered (lane worktree) fully cured + owned arm adopts/converges; gate mechanically green post-repair (ISOLATION_OK arm=delivered ec=0; the as-frozen FAIL is ruled the fence's own literal defect, deviation 1) | §8 | PASS |

- **Iteration** — **CONTINUE** — the diff is the Specification
  faithfully landed: admission control at exactly the declared seams
  (S1–S5 letter-for-letter in three production files, +109/-0
  production lines, zero render/tool/agent bytes moved), the
  two-session cure proven mechanically in both directions, and every
  frozen neighbor byte-intact; integrate lane `core`.
