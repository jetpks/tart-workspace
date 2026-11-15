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
