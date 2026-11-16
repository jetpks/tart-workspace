# I101: session-succession

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

### The plan, the entry, the base

- **The iteration** — plan ENTRY 2 (the LAST entry — the plan closes with
  its landing): `notes/plan-20261115T221939Z-supervisor-ask-and-succession.md`
  § "ENTRY 2 — iteration `session-succession`" — port pi-subagents'
  session-succession chain: a session REPLACED in the same process
  re-owns its predecessors' async runs; a fresh startup inherits nothing;
  the operator can declare "leave the work behind" (the successor then
  inherits nothing). BRIEF §8 (exact-parity with pi's observable
  behavior) is the standing contract; this is pi-parity work whose
  oracle exists and whose absence in tart is a RECORDED deferral, not an
  accident: I99's D2 collapsed pi's in-process-replacement-INHERITS
  posture to ONE memoized id per Manager life precisely to defer this
  port (the I99 arch file's own words, :246-249: "first-resolution-wins
  collapses pi's in-process-replacement-INHERITS posture … without
  porting any succession machinery").
- **Base (measured this session):** repos/tart @
  **`1497eef54a51f2241a23e8a77a4144e9d9c6050b`** = the I100 integrated
  tip on `project/schema-seam-parity` (the merge of lane
  `e8a6251`; NO PUSH — the owner lands). The checkout SITS on that
  branch at exactly that SHA (verified `git rev-parse HEAD` this
  session; `git status --porcelain` empty). Suite cold at this tree:
  **1611 runs / 11545 assertions / 0F / 0E / exactly 5S** (the standing
  measured baseline re-confirmed this session, wall ~4 min).
- **Oracle version read: pi-subagents 0.88.1**
  (`~/.pi/agent/npm/node_modules/pi-subagents/package.json`, re-verified
  this session). Every cite below is a 0.88.1 read, line-verified this
  session.

### The oracle (pi-subagents 0.88.1, every cite re-read this session)

- **The succession registry** — `src/shared/session-succession.js` (the
  whole file, 63 lines, read in full): a `Symbol.for`-keyed Map on
  globalThis (`"pi-subagents.session-succession"`) because "Each Pi
  session replacement runs in a new extension instance, so the chain
  lives on globalThis"; `MAX_INHERITED_SESSIONS = 8` ("keep only the
  most recent ones" of a chain), `MAX_RECORDED_SESSIONS = 64` ("A
  long-lived host (pi-web) can replace sessions for days"). The four
  operations:
  - `keepSessionWork(sessionId)` (:25-30) — mark the OUTGOING session's
    work as staying there: delete-then-add (recency), FIFO-evict the
    kept set at 64. "its successor inherits nothing, and sessionId
    keeps its own chain when it is reopened. The mark lasts until
    sessionId shuts down again without it."
  - `releaseSessionWork(sessionId)` (:32-33) — the shutdown-without-
    leaving arm: "whoever replaces it next inherits as usual."
  - `recordSessionReplacement(sessionId, previousSessionId)` (:35-46) —
    `inherited = keptWork.has(previous) ? [] : [previous,
    ...(successions.get(previous) ?? [])]`; `own = keptWork.has(sessionId)
    ? successions.get(sessionId) ?? [] : []`; the DE-DUP LAW verbatim
    (:41-42): "Resuming back and forth can revisit a session: keep the
    chain distinct and free of sessionId itself, so the bound holds real
    predecessors and discovery never scans one session twice" —
    `[...new Set([...inherited, ...own])].filter(id => id !== sessionId)`,
    sliced to 8, delete-then-set (recency), FIFO-evict the registry at 64.
  - `recordSessionStart(sessionId, startup)` (:48-57) — `startup` clears
    the session's OWN chain + its kept mark ("A startup replaces no
    session, so the session also drops what it inherited before");
    always removes the session from EVERY other chain ("A session
    starting in this process is live again, so no other session
    inherits its runs any more").
- **The owner-SET consult** — `src/runs/shared/run-ownership.js` (the
  whole file, 8 lines): `ownerSessionIds(sessionId)` = `new
  Set([sessionId, ...inheritedSessionIds(sessionId)])`; `ownsRun(current,
  run)` = false when either side is missing (an UNSTAMPED run is foreign
  to everyone — I99's D6 law, unchanged by succession).
- **The record event sites** — `src/extension/index.js:897`
  `resetSessionState(ctx, recovering, startup, previousSessionFile)`;
  :902 `recordSessionStart(state.currentSessionId, startup)`;
  :903-905 "Pi passes previousSessionFile only for new/resume/fork,
  after tearing that session down in this process" — `if
  (previousSessionFile) recordSessionReplacement(state.currentSessionId,
  previousSessionFile)`; the `session_start` handler :1191-1197
  (`startup = event.reason === "startup"`; reasons
  startup|new|resume|reload|fork). The ids threaded are
  `resolveCurrentSessionId(sessionManager)` = the session FILE path
  (`src/shared/session-identity.js:1-5`, the I99 D1 value ruling —
  tart's value = the recorder id, unchanged here).
- **The keep-work declaration** — `src/extension/session-switch.js` (the
  guard, read :1-140): with a UI AND outstanding work (active runs +
  nested + undelivered results + pending questions), a switch-away
  prompts STAY / "Switch and take the work" / "Switch and leave the work
  here" (:8-10, :96); LEAVE captures `leave = {sessionId, reason}`
  (:101-104); `sessionShutdown` (:118-131) records the posture at
  commit: `keepSessionWork(sessionId)` when the choice was LEAVE
  (:129), else `releaseSessionWork(sessionId)` (:131) — "Recorded only
  once the switch commits, so a switch another extension cancels keeps
  the default handoff." Default (no UI / no outstanding work): TAKE —
  the successor inherits.
- **The consumers of the widened consult** (the surfaces that consult
  the owner SET rather than the scalar):
  - `src/intercom/native-supervisor-channel.js:365-383`
    `requestMatchesOwner` — :372: "an inherited run's ask is matched
    through the run's recorded owner" — when the chain is non-empty,
    the ask's run dir status is read and `ownsRun(currentSessionId,
    status?.sessionId)` decides; called at :447 (the scan) and :801
    (the poll). An unreadable status counts as not owned.
  - `src/runs/background/result-delivery-ownership.js:32-36`
    `claimedSessionIds()` = `inheritedSessionIds(currentSessionId)` —
    inherited runs' RESULTS deliver to the successor.
  - `src/runs/foreground/subagent-executor.js:323-331`
    `trustedSessionRoots` — inherited sessions' child-session roots stay
    trusted (:327). NO tart analog (tart's child sessions live under
    the run dir's own `sessions/` root, `base_status`'s `sessionRoot`)
    — deliberately unported, recorded.
  - `src/runs/background/async-status.js:379` (fleet discovery
    consults `ownerSessionIds`) and `:137` (targeted resolve rejects
    outside the set) — I99's consult sites; this entry WIDENS them.
  - `src/runs/background/async-job-tracker.js:748-760` — the widget
    tracker's prune, the law verbatim (:750): "A session reopened in
    this process takes its runs back from the session that replaced
    it" — every liveness pass deletes jobs whose `sessionId` is defined
    and NOT in `ownerSessionIds(current)` (watcher closed, widget row
    gone). This is the oracle for the tart `@runs` prune law.
- **The changelog law** — CHANGELOG.md :402 (0.79.0 section, predating
  the port's frozen 0.79.1; the I99 Grounds cite, re-verified): "A
  session that takes over from another one in the same Pi process …
  now owns the old session's background runs. … A fresh start,
  `pi --continue`, or another Pi process inherits nothing."

### Tart's seams today (line cites at base 1497eef)

- **The identity consult (I99 S2/D2 — the collapse this entry
  retires).** `Manager#session_owner_id` (manager.rb:478-489): the
  FIRST non-nil `parent_session_id` resolution memoized under `@mutex`
  wins for the Manager's whole life; until a recorder resolves — and
  forever when no agent is threaded (print boots, bare test Managers,
  the `@boot_session_id` minted at :141) — the per-boot uuidv7 is
  returned unmemoized. `parent_session_id` (:459-467) resolves
  `@agent` (callable or loop) → `loop&.recorder&.id`, rescuing to nil.
  CONSEQUENCE (the measured defect below): after an in-process
  replacement the successor KEEPS the predecessor's id — its own new
  runs are STAMPED with the predecessor's identity (the stamp seat:
  manager.rb:232 `session_id: session_owner_id` in the spawn record →
  `base_status`'s `"sessionId"` appended LAST at :1306, preserved
  through every settle/reap flip — I99 S1, byte-unchanged by this
  entry).
- **The replacement seams (where tart mints successor recorders).**
  `bin/tart:494` `start_session = lambda { |resume_target, reason| }`
  builds a FRESH `Agent::Session::Recorder` (a NEW `Session.uuidv7` id
  per Recorder — agent/session.rb:418-419: every /new, resume, and
  startup mints a fresh id; ids are NEVER revisited in-process) and a
  fresh `Agent::Loop`, then `surface.agent =` (the swap is an atomic
  ivar write — no nil window; every Recorder mints a FRESH id,
  agent/session.rb:402 `@id = Session.uuidv7` — never revisited
  in-process). The three callers: the TUI `/new` reset
  seam (bin/tart:557 `reset: lambda { start_session.call(nil, "new");
  surface.new_session }` — dispatched by `Commands::Handler` when
  `/new` matches exactly, commands.rb:153), the resume seam
  (bin/tart:545-547 `resume = lambda { |path| start_session.call(path,
  "resume"); surface.resume_session(path) }` — BOTH the CLI `--resume`
  boot AND the in-TUI `/resume` picker's enter), and the startup boot
  (bin/tart:576). tart already EMITS pi's lifecycle event at the swap
  (bin/tart:536-539, `hooks.emit({"type" => "session_start", "reason" =>
  reason})`, reasons startup|new|resume) — but the Manager is not on
  that dispatch path, and bin/tart is OUTSIDE this iteration's touch
  set (the plan's constraint), so the port detects replacements at the
  consult seam instead (D2 below).
- **The consult sites that widen.** `Manager#owned_status?`
  (manager.rb:1104-1106): `status["sessionId"].is_a?(String) &&
  status["sessionId"] == session_owner_id` — consulted by `sweep_home`
  (:900-915, the fleet/box sweep, skip-before-adopt) and `disk_find`
  (:1108-1116, targeted admission). The supervisor channel's
  `owned_request_file?` (supervisor.rb:506-513): derives the run dir
  from the request PATH (dirname ×3), reads its status, compares
  `status["sessionId"] == owner` where `owner = @owner_id.call` —
  consulted by `scan_requests` (:338, :346) and `discover_request`
  (:521, :530). The resolver is threaded at `Subagents.register`
  (subagents.rb:252, `owner_id: -> { manager.session_owner_id }` —
  nil default = UNSCOPED, direct constructions only, the I99 D5 shape;
  the ONLY other consumer of `@owner_id` is that one guard). The I99
  pin 7 constructs the channel with a SCALAR String resolver
  (test/subagents_session_ownership_test.rb:255) — the scalar contract
  must survive the widening.
- **The in-memory registry (why in-process visibility already holds —
  and what does not).** `@runs` (manager.rb:144) gains records at
  exactly two sites (spawn_run, disk_find) and is NEVER pruned today;
  the box renders `@runs` unfiltered (`box_snapshot` :1187-1213), the
  watcher iterates `@runs.select { state == :running }` per tick
  (:816-818), targeted control is registry-first (`find_run`), and
  `outstanding?`/`shutdown`/`notify_completion` gate on the I78
  `:owned` flag. So under the I99 collapse an in-process replacement
  does NOT strand visibility (the records stay in `@runs`) — the
  DEFECT is the identity: the successor's own runs carry the
  predecessor's stamp (foreign to every future session after any
  process death — I99 D7 makes EVERY fresh boot mint fresh ids, so a
  mislabeled stamp is unowned forever), there is no succession
  registry, no keep-work posture, and the consults are scalar. Porting
  pi's semantics REQUIRES un-collapsing the stamp (pi's successor
  stamps its own id — async-execution.js :1437 stamps
  `ctx.currentSessionId`), which WITHOUT a chain would strand the
  predecessor's still-running runs the moment the consult widened —
  the chain is what keeps them owned.
- **The declaration seam for keep-work.** `Tart::Hooks#register_command`
  (hooks.rb:141-149, the I47 extension seam — EXISTING API, byte-
  untouched): exact-match when `args: false`, dispatched AFTER builtins
  (commands.rb:169-184), listed in `/help`; the precedent is
  architect_loop's `/loop` (architect_loop.rb:648). `Subagents.register`
  already holds `hooks:` (subagents.rb:240) — a registered command is
  the ONE declaration surface reachable WITHOUT touching commands.rb or
  bin/tart (the plan's touch set).
- **The existing-pin blast radius (surveyed, code-cited).** Exactly ONE
  existing pin contradicts the port: `test_session_owner_id_freezes_on_
  the_first_live_recorder_and_is_stable_without_an_agent`
  (test/subagents_session_ownership_test.rb:80-107) asserts "A later
  swap keeps the first id — ONE identity per Manager life" + the
  successor's stamp rides the FIRST id — the declared EDIT (the I99
  `test_status_reconciles_from_disk` precedent: itemized, the pin keeps
  its intent, gains the successor arms). Every other family constructs
  bare Managers (no agent swaps — boot-id stable) or direct channels
  (scalar/absent owner resolver): intercom 28/269, box 30/128, health
  11/104, subagents 39/323, wake 6/147, e2e 12/246, architect_loop
  26/455, supervisor_ask_delivery 10/64 — all standalone-verified at
  base this session with those exact literals.

### THE DEFECT, measured at base (hermetic probe this session)

Probe `/tmp/t101-probe.rb` (kept; the gate embeds its own copy), run
`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle
exec ruby -Itest /tmp/t101-probe.rb` from repos/tart @ 1497eef — a
Manager whose agent callable swaps a duck-typed loop A→B mid-life (the
`/new` shape), real async spawns on MockLLMServer:

```
FIRST_STAMP=01aaa111-…-aaaa            OWNER_AT_A=01aaa111-…-aaaa
OWNER_AFTER_SWAP=01aaa111-…-aaaa       SWAP_OWNER_FOLLOWS=false
SECOND_STAMP=01aaa111-…-aaaa           SUCCESSOR_STAMP_OWN=false
PREDECESSOR_ROW_PRESENT=true           SUCCESSION_API=false
KEEP_COMMAND=absent                    REGISTERED_COMMANDS=[]
KEEP_INHERITS_NOTHING=false
```

I.e. at base: the successor keeps the predecessor's identity
(`SWAP_OWNER_FOLLOWS=false`), its OWN run is stamped with the
predecessor's id (`SUCCESSOR_STAMP_OWN=false` — the poisoned stamp:
after any process death those runs are foreign to every future
session), there is no succession API, no keep-work declaration surface,
and no prune. In-process visibility of the predecessor's runs holds
(`PREDECESSOR_ROW_PRESENT=true`) only through the `@runs` registry —
pi's semantics (per-session stamps + the chain) are absent.

### Spec-time measurements (this session, at the tree of 1497eef)

- Suite cold: **1611 runs / 11545 assertions / 0F / 0E / exactly 5S**.
  Lane literal by construction: **1621** (+ exactly the 10 declared
  pins; the ONE declared pin EDIT keeps its file at 8 runs).
- Standalone at base (the intercom-family gate's frozen literals):
  intercom **28/269**, wake **6/147**, ownership **8/113**, e2e
  **12/246**, box **30/128**, subagents **39/323**, health **11/104**,
  architect_loop **26/455**, supervisor_ask_delivery **10/64**,
  tool_result_persistence **4/32**, binding **7/75**, schema_seam
  **9/72** (all 0F/0E/0S).
- Whole-file shas at base (shasum -a 256, the stays-intact table;
  64-char in the gate): safe_execute `433cd797…839ec`, schemas/tools
  `9102b439…ad47`, agent/chat `b251f05d…cd09`, agent/session
  `bb2c4b71…b1e0`, agent/loop `54bb06cd…ecec`, hooks `6fbf8b54…8553`,
  tools/subagent `a86953ff…670f`, tools/contact_supervisor
  `0860d6b3…241e3`, render/chat `92b442fd…90d9`, render/subagent_box
  `146c9082…238a`, bin/tart `daac3560…2068d`; tests: intercom
  `df7761f9…a3b0`, binding `0db66450…7357`, schema_seam
  `9b610fc0…9383`, tool_result_persistence `0ea6ec5a…e6f8`, box
  `43179d90…c56d`, health `1d8d344a…59ba`, subagents `6b1cca79…3b62`,
  wake `c603fda9…37ed`, e2e `729b2a91…7130`, architect_loop
  `e87b512e…adb0d`, supervisor_ask_delivery `831feb6a…028e`,
  ownership `30a0c0cb…a6b6`. The three EDITABLE production files at
  base (recorded for the diff review, NOT in the frozen table):
  manager.rb `9b8fd0e9…424a`, subagents.rb `bddedab6…742a`,
  supervisor.rb `018592d9…32d0`.

### Open questions (the judge ratifies; the Specification decides)

1. OQ 1 — ratify D1 (the registry seat + the verbatim 8/64/64 bounds).
2. OQ 2 — ratify D2 (lazy detection at the consult; zero event wiring;
   the monotonic-recorder invariant that makes it equivalent).
3. OQ 3 — ratify D3 (the un-collapse: the stamp follows the live
   recorder; I99's D2 freeze generalizes to per-identity-window).
4. OQ 4 — ratify D4 (the `/leave-work` registered command as the
   minimal declaration surface; the silent-feedback trade).
5. OQ 5 — ratify D5 (the prune law + the channel pending drop + the
   deadline ladder surviving the prune).
6. OQ 6 — ratify D6 (the channel consult widening: String-or-collection
   + rescue-false; the scalar-path strictly-safer byte-delta).

## Specification

- **Objective (BRIEF §8 discipline: a pi-parity port, deviations itemized).** Port pi's session-succession chain onto tart's manager identity/ownership seam: an in-process session replacement (`/new`, the `/resume` picker — any fresh recorder minted while the Manager lives) records the succession, the successor stamps its OWN runs with its OWN recorder id, and the widened owner set (current + inherited chain) keeps the predecessor's stamped runs fully owned (listed, steerable, stoppable, result-readable, their asks answerable); a fresh startup inherits nothing (I99 D7 stands — foreign/unstamped tolerance byte-identical); the operator can declare "leave the work behind" for the next replacement (the successor then inherits nothing and the declared session's records leave the surfaces). No on-disk chain persistence (the registry is in-process state, pi's own posture); no change to HOW runs are stamped (the key `sessionId`, the additive-LAST seat, the flip-preservation — I99 S1/D1 stand; succession widens WHO owns).

- **Decision log (the Grounds' OQs, decided and why):**
  - **D1 — the registry seat: Manager instance state; the bounds port verbatim (8/64/64)** (OQ 1). pi keeps the chain in a `Symbol.for` Map on globalThis because each Pi session replacement runs a NEW extension instance — the chain must outlive the instance. tart's Manager IS the host: ONE Manager per process at the register seam, persisting across every replacement (subagents.rb:240-255; the `agent:` callable exists precisely "because /new and resume swap the loop"), so per-instance state has exactly pi's in-process reach — AND keeps test Managers isolated (a process-global would cross-contaminate the suite's many same-process Managers). The chain bound `MAX_INHERITED_SESSIONS = 8`, the registry cap `MAX_RECORDED_SESSIONS = 64`, and the kept-set cap 64 are pi's own numbers (session-succession.js :6/:9/:11) — no tart reason to diverge; they exist for long-lived hosts that replace sessions for days, which is exactly tart's TUI shape. Plain Arrays (insertion-ordered Hash for the chains, Array for the kept set) — no new requires.
  - **D2 — replacements are detected at the consult seam, not by event wiring** (OQ 2). pi records at the `session_start` event (index.js :902/:905); tart's replacement events live in bin/tart's `start_session` lambda + the hooks emit — OUTSIDE this iteration's touch set (the plan's constraint: the manager identity/ownership seam plus tests). So `session_owner_id` itself detects the replacement: it re-resolves the live recorder on every consult, and a changed non-nil id IS the replacement. EQUIVALENCE: the chain matters only where ownership/stamping is decided, and every such decision consults `session_owner_id` — so the chain is recorded before any decision that could depend on it, by construction. The observed id sequence is strictly monotonic (every `/new`/`resume` mints a fresh uuidv7 recorder, agent/session.rb:402; ids are never revisited in-process), so pi's revisit laws (`recordSessionStart`'s live-again arm, the de-dup filter) port as public API but are unreachable through the consult — dead-safe, kept for law-faithfulness and pinned directly. A nil resolution (agent-less, or a transiently raising callable — `parent_session_id` rescues) is NEVER a replacement: the consult returns the memoized id (or the boot mint) unchanged. Cost note: the memo no longer short-circuits resolution — one duck-typed callable invocation per consult (spawn, sweep tick, disk admission, channel poll), the same cost class as the existing `current_session_path` consults; measured immaterial next to the disk reads those paths already do.
  - **D3 — the un-collapse: the stamp follows the live recorder** (OQ 3). I99's D2 froze ONE identity per Manager life "per-spawn re-resolution would orphan a session's own runs across /new … without porting any succession machinery." This entry ports the machinery, so the freeze generalizes to a per-identity-window freeze: within one recorder's window the id is stable and memoized; a window change records the succession. pi parity demands it (pi's successor stamps `ctx.currentSessionId` — its OWN id; the collapsed stamp mislabels the successor's runs with the predecessor's identity, leaving them foreign to every future session after any process death — the measured defect). The STAMPING MECHANISM is untouched: spawn stamps `record[:session_id] = session_owner_id` (manager.rb:232), `base_status` appends `"sessionId"` LAST (:1306), every settle/reap flip preserves it (I99 S1 — the pin holds).
  - **D4 — the keep-work declaration surface: the registered command `/leave-work`, exact match, via the EXISTING I47 `hooks.register_command` seam** (OQ 4). The plan rules "minimal is acceptable, absent is not silently" and makes the surface a spec decision. pi's own surface is a three-choice PROMPT at switch-away (session-switch.js :96) — porting it needs TUI modal machinery + a commands/bin/tart threading far beyond the manager identity/ownership seam. The registered command is the one real operator surface reachable inside the touch set: `Subagents.register` already holds `hooks:`; `/leave-work` (no args) marks the CURRENT session's work to stay — the NEXT replacement of this session inherits nothing; it lists in `/help` beside `/loop` (the architect_loop precedent). Semantics (pi's, adapted to the declarative form): the mark applies to the current session id; it is consulted exactly at the replacement record (`inherited = kept?(previous) ? [] : […]`); after the consult the mark is RELEASED (pi releases at the not-left shutdown — :131 — equivalent for tart's reachable paths: a replaced session is never replaced again, so an unconsumed mark could never matter; recorded). FEEDBACK TRADE (declared): the command prints NOTHING — `Subagents.register` has no output callable, and threading one (the architect_loop shape, bin/tart:483) would widen the touch set to bin/tart. The `/help` row + the immediately observable effect (the fleet empties at the next `/new`) are the surface. A future iteration that opens bin/tart may thread an output callable; recorded as a residual.
  - **D5 — the prune law (pi's tracker law) + the channel pending drop + the deadline ladder stands** (OQ 5). pi's widget tracker deletes jobs whose session is not in the current owner set, every liveness pass (async-job-tracker.js :748-760). tart's owner set changes only at a replacement, so the prune runs at the replacement record — equivalent. LAW: after recording a replacement, every `@runs` record whose `:session_id` is NOT in the successor's `owner_session_ids` is REMOVED from `@runs` (the box/fleet/targeted surfaces forget it; the watcher stops watching it — watch_loop re-reads `@runs` per tick, :816-818). Under a normal replacement the predecessor's chain IS in the set, so nothing prunes; under a keep-marked replacement the predecessor's records prune — "inherits nothing" made real. The channel DROPS its pending entries for pruned run ids (an additive `SupervisorChannel#drop_pending(run_ids)` under the channel's own mutex; NO reply file is written, NO request file is touched — the ask files stay on disk, examinable every tick, never answered: the I99 foreign-ask posture; pi's torn-down extension instance leaves them identically). The I100 foreground marks for pruned runs stay (run-scoped; their rows are gone so they render nothing; the terminal/dir sweep clears them). The deadline ladder (`arm_deadline_supervisor`'s thread holds the record object directly) SURVIVES the prune: the spawn-time timeout is the child's own contract set by the spawning session, not a successor control action — a kept run still dies at its declared deadline (owner-ratifiable; the alternative, disarming, would let a declared-timeout run leak forever). Lock discipline: the prune collects ids under the manager `@mutex`; the channel drop is called STRICTLY AFTER the manager mutex is released (the existing ordering law — `box_snapshot` reads channel state outside the manager lock the same way; no manager→channel nesting ever exists while holding the manager lock).
  - **D6 — the channel consult widens to the owner SET; the scalar contract survives; a raising consult reads false** (OQ 6). `Subagents.register` threads `owner_id: -> { manager.owner_session_ids }` (the kwarg, its nil-default UNSCOPED semantics, and the register signature are unchanged — I99 D5/I100 L1 shapes). `owned_request_file?` accepts EITHER a String (the scalar contract — the I99 pin-7 direct-construction shape, byte-held) OR an `include?`-answering collection (the register threading): `stamp = status.is_a?(Hash) ? status["sessionId"] : nil; owner.is_a?(String) ? stamp == owner : owner.include?(stamp)`. The consult wraps `@owner_id.call` in a StandardError rescue reading FALSE (the I100 L1 discipline — a broken consult must not spin the poll loop; a DECLARED, strictly-safer byte-delta on the scalar path: at base a raising scalar resolver propagates into the poll loop's retry; nothing pins that).

- **Laws (the contract the builder implements):**
  - **L1 — the succession registry (Manager state, public API, pi's laws verbatim).** `Manager` gains `@session_chains` (a Hash `id => Array`, insertion-ordered) and `@kept_work` (an Array used as an ordered set), both under `@mutex`, plus the frozen public constants `MAX_INHERITED_SESSIONS = 8`, `MAX_RECORDED_SESSIONS = 64`. Public methods (all mutex-guarded; NO callable code under the lock — the standing discipline):
    - `record_session_replacement(new_id, previous_id)` — `inherited = kept?(previous_id) ? [] : [previous_id, *@session_chains.fetch(previous_id, [])]`; `own = kept?(new_id) ? @session_chains.fetch(new_id, []) : []`; `chain = (inherited + own).uniq.reject { |id| id == new_id }.first(MAX_INHERITED_SESSIONS)` (the de-dup law: distinct, free of the successor itself); `@session_chains.delete(new_id); @session_chains[new_id] = chain` (delete-then-set = recency); evict FIFO while size > 64 (`@session_chains.shift`); then `release_session_work(previous_id)` (the mark is spent — D4).
    - `record_session_start(id, startup:)` — when `startup`: `@session_chains.delete(id)` and drop id from `@kept_work` (a startup inherits nothing); ALWAYS remove id from every other chain (`@session_chains.each_key { |k| @session_chains[k] = @session_chains[k] - [id] if @session_chains[k].include?(id) }` — a session live in this process is inherited by no one).
    - `keep_session_work(id)` — remove-then-append id to `@kept_work`; drop the oldest while size > 64.
    - `release_session_work(id)` — remove id from `@kept_work`.
    - `inherited_session_ids(id)` — `@session_chains.fetch(id, []).dup`.
    - `owner_session_ids` — `[session_owner_id, *inherited_session_ids(session_owner_id)].uniq.freeze` (pi run-ownership.js's Set law, newest-first: self, then the chain).
  - **L2 — the identity consult (the un-collapse + lazy detection).** `session_owner_id`: agent-less fast path (`return @boot_session_id unless @agent` — print boots and bare Managers keep today's bytes exactly); otherwise resolve `parent_session_id` OUTSIDE `@mutex`; a nil resolution returns the memoized id when one exists, else `@boot_session_id` — NEVER a replacement; a resolution equal to the memo returns the memo; otherwise, under `@mutex` (re-reading the memo first — concurrent consults of one swap record exactly once): first-ever resolution → `record_session_start(resolved, startup: true)` (the registry arms; on a fresh registry this is a no-op — pi's startup arm), else → `record_session_replacement(resolved, memoized)`; set the memo to `resolved`; collect the prune set (L4); return `resolved` after performing the channel drop outside the lock. The memo is per-identity-WINDOW (D3): within one recorder's life the consult is stable and re-records nothing.
  - **L3 — the widened admission consults.** `owned_status?(status)` becomes `status["sessionId"].is_a?(String) && owner_session_ids.include?(status["sessionId"])` — the ONE widening point for `sweep_home` (fleet/box admission, skip-before-adopt) and `disk_find` (targeted admission → the existing unknown-id `ArgumentError` path for foreign ids — I99 D4's bytes). The channel's `owned_request_file?` widens per D6 (String-or-collection, rescue-false). NOTHING else consults the identity for admission (`foreground_run_awaited?` is registry-only; `find_run` is registry-first).
  - **L4 — the prune law.** At every recorded replacement (L2), remove from `@runs` every record whose `:session_id` is not in the new `owner_session_ids`; after releasing the manager mutex, call `@supervisor_channel&.drop_pending(pruned_ids)` (D5). A normal replacement prunes nothing (the chain owns the predecessors); a keep-marked replacement prunes the declared session's records. The pruned dirs are NEVER written by this process again (foreign-by-stamp; the watcher no longer iterates them; the I99 disk-leak posture applies).
  - **L5 — the declaration surface.** `Subagents.register` registers the command: `hooks.register_command("leave-work", description: "Leave this session's subagent work behind on the next /new or /resume", args: false) { manager.keep_session_work(manager.session_owner_id) }` — the exact description bytes frozen here. The command is registered on every `Subagents.register` call (interactive boots; print boots register too — harmless: an agent-less Manager's id never replaces, so the mark can never be consulted; it costs one `/help` row). Builtins are untouched (`Commands::BUILTINS` byte-identical — registered commands dispatch after builtins and can never shadow one, the frozen I47 law).
  - **L6 — untouched surfaces.** The stamp mechanism (spawn :232, `base_status` :1306 additive-LAST, flip-preservation) byte-unchanged; status.json gains NO new key; `spawn_run`'s stamp seat consults `session_owner_id` exactly as today (the VALUE now follows the window — D3); `foreground_run_awaited?`, the I100 valve/marks, the ask deadline (600_000), the I48 wake law, `notify_completion`'s `owned &&` gate, `outstanding?`/`shutdown`'s stop ladder, the reaper legs, and the render family are untouched; `register`'s public signature is unchanged (the threading body widens); no new threads (the watcher and the channel's poll thread remain the only background threads); no new env keys; no on-disk persistence of the chain.

- **Deliverables.** Production: `lib/tart/subagents/manager.rb` (the registry + constants, the L2 consult, the widened `owned_status?`, the prune), `lib/tart/subagents.rb` (register threads the owner-set resolver + registers `/leave-work`), `lib/tart/subagents/supervisor.rb` (the D6 guard widening + `drop_pending`). Tests: ONE new file `test/session_succession_test.rb` with EXACTLY 10 pins, plus the ONE declared EDIT in `test/subagents_session_ownership_test.rb` (pin 2's swap arm — see below):
  1. `test_the_stamp_follows_the_live_recorder_and_the_swap_widens_ownership` — the umbrella: a Manager over a mutable agent callable (the pin-2 duck-typed loop idiom); loop A → spawn a real async run (MockLLMServer) → status.json `sessionId` == A; swap to loop B → `session_owner_id` == B's id; `owner_session_ids` == [B, A]; spawn a second async run → its `sessionId` == B; BOTH records in `@runs`; the box carries both rows; steer the predecessor run (delivered/queued receipt); stop it → settles stopped with the stamp preserved; the successor run's result is readable after settle.
  2. `test_predecessor_disk_runs_stay_owned_after_the_swap` — staged homes (the I99 staging idiom): an A-stamped non-terminal dir (live pid) + swap → the fleet lists it (adopted through `sweep_home`/`status(id: nil)`); targeted `status(id:)` serves it; a FOREIGN-stamped dir stays invisible + refused with the pinned unknown-id bytes; no disk write to either.
  3. `test_predecessor_asks_stay_owned_through_the_channel` — a `SupervisorChannel` constructed with the register-shaped resolver (`owner_id: -> { manager.owner_session_ids }`): a staged A-stamped run dir + its ask → after the swap the ask registers pending + surfaces through the hooks queue; `reply` lands + unlinks the request file; a FOREIGN ask never registers and its file is never touched.
  4. `test_a_fresh_manager_inherits_nothing` — a fresh Manager + fresh recorder over staged A-stamped, B-stamped, and unstamped dirs (a whole predecessor PROCESS's output): fleet byte-exact empty (`FLEET_EMPTY_LINE`), box rows empty, `runs` empty, targeted refused (unknown-id bytes), every dir byte-identical after (no status/control/result write) — the I99 D7 posture, now asserted against SUCCESSION-shaped stamps too.
  5. `test_keep_work_declaration_inherits_nothing` — loop A → spawn a real async run; `keep_session_work(A)`; swap to B → `owner_session_ids` == [B]; the predecessor's record is PRUNED (`runs` empty, box empty); a staged A-stamped dir is invisible + refused; a staged A-stamped ask is neither surfaced nor answerable (`pending` empty; `reply` raises the no-pending-request error); the A-stamped dirs' bytes untouched; B's own new spawn stamps B and stays owned.
  6. `test_leave_work_is_registered_through_the_hooks_seam` — `Subagents.register` (print-boot shape) → `hooks.registered_commands` carries the row (name "leave-work", the frozen description, args false); invoking the handler marks the CURRENT session (a subsequent replacement then inherits nothing — assert via the pin-5 shape on a fresh Manager/agent pair); `Commands::BUILTINS` unchanged (no "leave-work" key — registered commands never shadow builtins).
  7. `test_chain_bounds_and_registry_caps` — the public API driven directly: ten successive replacements → `inherited_session_ids` of the last == exactly the 8 newest predecessors (order newest-first); 65+ distinct sessions recorded → `@session_chains` size ≤ 64 with the OLDEST evicted (observable: the first-recorded session's chain reads [] after eviction… assert via `inherited_session_ids` of an evicted root returning [] and the registry's public surface staying bounded — use `manager.send` NO: assert behaviorally — after 65 replacements the FIRST predecessor no longer widens anyone); the kept set caps at 64 (keep 65 ids → the oldest mark no longer suppresses inheritance).
  8. `test_back_and_forth_dedup_and_live_again_laws` — the pi two-call law: `record_session_replacement(B, A)`; `record_session_start(A, startup: false)`; `record_session_replacement(A, B)` → `inherited_session_ids(A)` == [B] (the de-dup dropped A from its own chain), `inherited_session_ids(B)` == [] (the live-again arm removed A); `record_session_start(A, startup: true)` clears A's own chain AND its kept mark (a kept A + startup-start → the chain is gone; then a replacement by A inherits as usual).
  9. `test_the_consult_discipline` — agent-less: the boot mint stable, `owner_session_ids` == [boot]; a raising agent callable → the consult returns the memo/boot and NEVER raises (the `parent_session_id` rescue); repeated consults within one window record nothing (the registry is empty after N stable consults); the channel: a raising owner resolver reads false (a foreign ask posture, never a spin — assert via a stub resolver raising, one tick, the poll thread alive).
  10. `test_the_in_process_replacement_end_to_end` — the live leg: a real async child over MockLLMServer; mid-flight swap (A→B) while the child runs; the child completes → the successor's box shows the completed row; exactly ONE completion notification queues (`pending_next_turn`, `NOTIFY_CUSTOM_TYPE`); the result is readable through the successor's `result(id:)`.
  THE DECLARED EDIT (itemized, the I99 `test_status_reconciles_from_disk` precedent): `test_session_owner_id_freezes_on_the_first_live_recorder_and_is_stable_without_an_agent` (ownership file pin 2) — the swap arm now asserts the FOLLOWER (`session_owner_id` == loop2's id after the swap), the widened set (`owner_session_ids` == [loop2, loop1]), and the successor's stamp riding loop2's id; the no-agent boot-mint arms (stable, per-boot distinct, not a recorder id) stay byte-held. The file keeps its 8 runs. Every other byte of the file unchanged.

- **Output format.** Raw facts in the lane report: the diffstat, the standalone pin-file output (`N runs, M assertions, 0 failures, 0 errors, 0 skips`), the edited ownership file's standalone output, the full-suite output, the two-arm probe outputs (absent at base / delivered at the lane tree) with the sentinel lines, and the stays-intact sha table (whole-file, `shasum -a 256`, 64-char, diff-checked never re-typed).

- **Tool guidance (exact, tested this session).** House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` (cwd the tart checkout / lane worktree). Standalone: `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/<file>.rb`. The probe: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t101-probe.rb` from repos/tart (minitest autorun exits 0; the puts lines are the evidence; the lane copies it to `build/I101-session-succession-core/scratch/t101-probe.rb`). `BUNDLE_GEMFILE` may be exported in the driving shell — prefix CLI/bundle runs with `env -u BUNDLE_GEMFILE` where it matters. Oracle re-verification before coding: `grep -m1 '"version"' ~/.pi/agent/npm/node_modules/pi-subagents/package.json` (expect 0.88.1; if it moved, re-verify the Grounds' cites and record the version read).

- **Boundaries.** MAY touch (the whole touch set, no globs): `lib/tart/subagents/manager.rb`, `lib/tart/subagents.rb`, `lib/tart/subagents/supervisor.rb`, `test/session_succession_test.rb` (new), `test/subagents_session_ownership_test.rb` (the ONE declared pin-2 edit), `build/I101-session-succession-core/{scratch/**, report.md}`. MUST NOT touch (byte-intact, sha-pinned in the gates): `lib/tart/tools/safe_execute.rb` (I96), `lib/tart/schemas/tools.rb` (I97 seam), `lib/tart/agent/chat.rb` (I98 belt), `lib/tart/agent/session.rb`, `lib/tart/agent/loop.rb` (the I48 wake law), `lib/tart/hooks.rb` (the I47 seam — `register_command` is USED, not edited), `lib/tart/tools/subagent.rb`, `lib/tart/tools/contact_supervisor.rb` (I100's L5 law), `lib/tart/render/chat.rb`, `lib/tart/render/subagent_box.rb`, `lib/tart/commands.rb` (the builtin table + dispatch), `bin/tart`, every existing test file EXCEPT the declared ownership edit, status.json's key set (additive-only at most — and this iteration needs NO new key), `Gemfile.lock` (the standing self-checksum heal class restores base bytes pre-report if it fires; the I96/I97/I98/I100 adjudication). OUT OF SCOPE: on-disk chain persistence (session-continuity-at-a-distance — a different feature), pi's switch-away PROMPT (STAY/TAKE/LEAVE modal — D4 records the minimal declarative surface instead; a future iteration may port the prompt), pi's `trustedSessionRoots` inherited-roots consult (no tart analog — child sessions live under the run dir), the pre-I99 orphan disk leak, pi's interrupted-elsewhere notify, `architect looplog`. No new threads. No new env keys.

- **Lane plan.** ONE lane, repo **tart**, base **`1497eef54a51f2241a23e8a77a4144e9d9c6050b`** (the I100 integrated tip on `project/schema-seam-parity`, NO PUSH — provision the SHA, not the ref; the space checkout SITS at exactly that SHA and is NOT the lane worktree). The machine-readable declaration is the ```lanes block below.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents.rb
    - lib/tart/subagents/supervisor.rb
    - test/session_succession_test.rb
    - test/subagents_session_ownership_test.rb
```

- **Effort.** Set at dispatch by the driver (`architect dispatch --effort`); standing role routing (architect.yaml): builder `zai/glm-5.3-flash:high`. One line of why: a three-file identity-seam edit + a registry transcription with pi's laws verbatim + a 10-pin battery and one declared pin edit — surgical, but the consult/prune concurrency discipline and the two-arm gate deserve high reasoning.

## Acceptance Criteria

**AC1 — an in-process replacement re-owns the predecessor's runs (the successor is a real owner, and stamps its own).** After a recorder swap observed by the Manager (`/new` or the `/resume` picker shape): `session_owner_id` returns the SUCCESSOR's recorder id (the un-collapse, D3); `owner_session_ids` == [successor, *inherited chain] (pi run-ownership.js's Set law); the successor's new runs carry the successor's stamp, the predecessor's existing runs keep the predecessor's stamp BYTE-UNchanged (never rewritten); and the predecessor's stamped runs are OWNED on every surface: listed (fleet + box rows + registry membership), steerable (the delivered/queued receipt), stoppable (the stop settle preserves the stamp), result-readable, their disk-dir admissions pass (`sweep_home` adopts, targeted serves), their supervisor asks register + surface + are answerable through the channel's widened consult (D6), and their completions notify exactly once through the successor's hooks queue (pi result-delivery-ownership's `claimedSessionIds` posture — the watcher's `:owned` records flow unchanged). The stamping mechanism is byte-unchanged (spawn seat, additive-LAST `sessionId`, flip-preservation — I99 S1/D1 hold). PROOF: pins 1, 2, 3, 10 + the `succession-probe` delivered arm (`SWAP_OWNER_FOLLOWS=true`, `SUCCESSOR_STAMP_OWN=true`, `PREDECESSOR_STAMP_PRESERVED=true`, `OWNER_SET`/`INHERITED` exact, `PREDECESSOR_ROW_PRESENT=true`).

**AC2 — a fresh startup inherits nothing (I99 D7 stands, tolerance byte-identical).** A fresh Manager (fresh process, fresh recorder — the registry is in-process state and dies with the process) sees predecessor-stamped, successor-stamped, foreign-stamped, and unstamped dirs EXACTLY as I99 ruled: fleet byte-exact empty (`FLEET_EMPTY_LINE`), box rows empty, registry empty, targeted ids refused with the pinned unknown-id `ArgumentError` bytes before any write or signal, no status/control/result write, unstamped legacy dirs tolerated and never rewritten. No on-disk chain persistence exists (the chain lives in the host only). PROOF: pin 4 + the I99 pins holding (the edited ownership file keeps pins 1, 3-8 byte-held; `intercom-family` green standalone).

**AC3 — the keep-work posture is honored (an operator-declared "leave work behind" replacement inherits nothing).** The declaration surface exists and is operator-reachable: `/leave-work` (exact match, no args) registered through the I47 `hooks.register_command` seam on every `Subagents.register`, listed in `/help`, never shadowing a builtin (the frozen dispatch law). Declaring it marks the CURRENT session; the NEXT replacement of that session inherits NOTHING: the declared session's records are PRUNED from `@runs` (box/fleet/registry forget them), its dirs are invisible + refused (unknown-id bytes), its asks neither surface nor answer (the channel drops their pending; the request files stay on disk untouched, examinable, never answered — the foreign-ask posture), its disk bytes are never written again, and the successor's owner set excludes the declared session. A normal (undeclared) replacement inherits as usual (AC1). PROOF: pins 5, 6 + the `succession-probe` delivered arm (`KEEP_COMMAND=present`, `KEEP_INHERITS_NOTHING=true`, `KEEP_OWNER_SET=[successor-only]`).

**AC4 — the chain bounds and the back-and-forth de-dup laws port faithfully.** The registry implements pi's session-succession.js laws verbatim at tart's seat (D1): `MAX_INHERITED_SESSIONS = 8` (a chain holds the 8 newest real predecessors, distinct, free of the successor itself — the de-dup law), `MAX_RECORDED_SESSIONS = 64` (registry + kept set FIFO-evict the oldest), `record_session_start`'s two arms (startup clears own chain + kept mark; a live-again session is removed from every other chain), and the replacement consult's kept-arm (`inherited = []` for a kept predecessor). PROOF: pins 7, 8.

**AC5 — seams, scope, and the floor.** The production touch set is EXACTLY the three declared files (manager, subagents, supervisor); tests add EXACTLY the one new pin file (10 pins) plus the ONE declared edit in the ownership file (pin 2's swap arm — itemized in the report; the file keeps 8 runs); I96 `safe_execute.rb`, I97 `schemas/tools.rb`, I98 `agent/chat.rb`, `agent/session.rb`, `agent/loop.rb`, `hooks.rb`, `tools/subagent.rb`, I100's `tools/contact_supervisor.rb` + `render/subagent_box.rb`, `render/chat.rb`, `commands.rb`, `bin/tart` byte-intact (sha table); status.json gains NO new key; `register`'s public signature unchanged; no new threads; no new env keys; the suite floor grows by exactly the declared pins: **1611 → 1621 runs / 0F / 0E / 5S** at the lane tree. PROOF: `scope` + `stays-intact` + `suite`.

**AC6 — the hermetic two-arm proof, and the standing pins hold.** The gate battery runs BOTH arms: the absent arm (base `1497eef`) RUNS the measured defect shape through the production Manager seam — the collapse (`SWAP_OWNER_FOLLOWS=false`), the poisoned successor stamp (`SUCCESSOR_STAMP_OWN=false`), no succession API, no keep surface; the delivered arm (lane tree) proves the port end-to-end over real MockLLMServer children. Every standing family is green standalone UNEDITED (the ownership file's declared edit excepted — runs literal held); all six gates PASS at the lane tree (`architect gate session-succession`), and the rehearsal stamp records the absent-arm greens at base.

```gates

---
# I101 gate battery — bespoke, 6 gates, era prefix t101 (mktemp-only
# scratch /tmp/t101*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart @ 1497eef (the checkout
# SITS at that SHA; porcelain empty; tolerated owner residue = the
# standing Gemfile.lock heal). The lane suite literal is by construction
# (1611 + 10 when the declared pin file is present; the ownership edit
# keeps its file at 8 runs). /bin/sh: no set -e — every leg chains its
# own exit; every gate ends in a sentinel echo + stdout_match; NO case
# inside $( ); shas diff-checked never re-typed; two-arm gates use
# "<ID>_OK arm=absent|delivered"; grep literals match the embedded
# probe's print vocabulary; small run-count greps anchored "^ *N runs, ".
# NEVER nohup.
- id: suite
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1611,
    # pin file absent). Lane tree: ec=0, exactly 1611 + 10 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1611
    [ -f test/session_succession_test.rb ] && want=$((want + 10))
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
    # Deliverable arm: the new file standalone — exactly 10 runs,
    # 0F/0E, 0S (the live leg rides the mock server, hermetic; no
    # live-keyed legs). The EDITED ownership file is asserted in the
    # intercom-family gate (its assertion count may grow by the
    # declared edit; its run count may not).
    if [ ! -f test/session_succession_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/session_succession_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *10 runs, " || { echo "FAIL pins: runs literal drift (want 10)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: succession-probe
  ac: AC1, AC3, AC6
  cwd: repos/tart
  cmd: |-
    # TWO ARM, both RUN the probe end-to-end through the PRODUCTION
    # Manager seam (a real Manager over MockLLMServer with a mutable
    # agent callable — the /new replacement shape; real async spawns;
    # the register-shaped hooks consult for the keep surface). ABSENT
    # arm (base): the measured collapse — the owner stays the FIRST
    # id across the swap, the successor's own run is stamped with the
    # predecessor's id (the poisoned stamp), no succession API, no
    # keep-work command; in-process visibility of the predecessor's
    # row still holds through the @runs registry (the collapse's one
    # virtue — grounded). DELIVERED arm (lane): the owner follows the
    # swap, the successor stamps its OWN id, the predecessor's stamp
    # is preserved byte-exact, the owner set widens exactly, the
    # /leave-work command is registered, and a keep-declared
    # replacement inherits NOTHING (records pruned, owner set
    # successor-only).
    arm=absent
    [ -f test/session_succession_test.rb ] && arm=delivered
    cat > /tmp/t101-succession-gate.rb <<'RUBY'
    require "test_helper"
    require "support/mock_llm_server"
    require "tmpdir"
    require "fileutils"
    require "json"
    home = Dir.mktmpdir("t101-gate-home-")
    cwd = Dir.mktmpdir("t101-gate-cwd-")
    server = MockLLMServer.new.start
    manager = nil
    spawns = []
    begin
      recorder_a = Struct.new(:id, :path).new("01aaa111-0000-7000-8000-00000000aaaa", "/x/a.jsonl")
      recorder_b = Struct.new(:id, :path).new("01bbb222-0000-7000-8000-00000000bbbb", "/x/b.jsonl")
      loop_a = Struct.new(:recorder).new(recorder_a)
      loop_b = Struct.new(:recorder).new(recorder_b)
      current = [loop_a]
      hooks = Tart::Hooks.new
      manager = Tart::Subagents::Manager.new(
        cwd: cwd, home: File.join(home, "subagents"),
        env: {"PATH" => ENV["PATH"], "HOME" => home, "PI_API_KEY" => "gate-key", "PI_API_BASE" => server.url},
        identity: "pi", hooks: hooks, agent: -> { current.first }
      )
      server.script([{type: :stream, content: "first"}, {type: :stream, content: "second"}])
      r1 = manager.spawn_run(agent: "worker", task: "predecessor run", async: true, timeout_ms: 0, tool_timeout_ms: 0)
      spawns << r1[:pgid] if r1[:pgid]
      stamp1 = JSON.parse(File.read(File.join(r1[:dir], "status.json")))["sessionId"]
      puts "FIRST_STAMP=#{stamp1}"
      puts "OWNER_AT_A=#{manager.session_owner_id}"
      current[0] = loop_b
      owner_after = manager.session_owner_id
      puts "OWNER_AFTER_SWAP=#{owner_after}"
      puts "SWAP_OWNER_FOLLOWS=#{owner_after == recorder_b.id}"
      r2 = manager.spawn_run(agent: "worker", task: "successor run", async: true, timeout_ms: 0, tool_timeout_ms: 0)
      spawns << r2[:pgid] if r2[:pgid]
      stamp2 = JSON.parse(File.read(File.join(r2[:dir], "status.json")))["sessionId"]
      puts "SECOND_STAMP=#{stamp2}"
      puts "SUCCESSOR_STAMP_OWN=#{stamp2 == recorder_b.id}"
      row1 = manager.box_snapshot[:rows].find { |r| r[:id] == r1[:id] }
      puts "PREDECESSOR_ROW_PRESENT=#{!row1.nil?}"
      r1_after = JSON.parse(File.read(File.join(r1[:dir], "status.json"))) rescue {}
      puts "PREDECESSOR_STAMP_PRESERVED=#{r1_after["sessionId"] == recorder_a.id}"
      if manager.respond_to?(:owner_session_ids)
        puts "SUCCESSION_API=true"
        puts "OWNER_SET=#{manager.owner_session_ids.inspect}"
        puts "INHERITED=#{manager.inherited_session_ids(recorder_b.id).inspect}"
      else
        puts "SUCCESSION_API=false"
      end
      begin
        reg_hooks = Tart::Hooks.new
        Tart::Subagents.register(hooks: reg_hooks, cwd: cwd, home: File.join(home, "subagents2"),
                                 env: {"PATH" => ENV["PATH"], "HOME" => home},
                                 identity: "pi", root: File.join(home, ".tart"))
        names = reg_hooks.registered_commands.map { |c| c[:name] }
        puts "KEEP_COMMAND=#{names.include?("leave-work") ? "present" : "absent"}"
        puts "REGISTERED_COMMANDS=#{names.inspect}"
      rescue StandardError => e
        puts "KEEP_COMMAND=absent (#{e.class})"
      end
      if manager.respond_to?(:keep_session_work)
        manager.keep_session_work(manager.session_owner_id)
        recorder_c = Struct.new(:id, :path).new("01ccc333-0000-7000-8000-00000000cccc", "/x/c.jsonl")
        current[0] = Struct.new(:recorder).new(recorder_c)
        manager.session_owner_id
        rows = manager.box_snapshot[:rows]
        puts "KEEP_INHERITS_NOTHING=#{rows.empty?}"
        puts "KEEP_OWNER_SET=#{manager.owner_session_ids.inspect}"
      else
        puts "KEEP_INHERITS_NOTHING=false"
      end
    ensure
      manager&.shutdown
      server&.stop
      spawns.each do |pgid|
        Process.kill("KILL", -pgid) rescue nil
      end
      FileUtils.rm_rf(home)
      FileUtils.rm_rf(cwd)
    end
    RUBY
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t101-succession-gate.rb 2>&1); ec=$?
    echo "$out" | grep -E "FIRST_STAMP|OWNER_|SWAP_|SECOND_|SUCCESSOR_|PREDECESSOR_|SUCCESSION_|KEEP_|REGISTERED_|GATE_FAIL"
    [ "$ec" -eq 0 ] || { echo "FAIL succession-probe: probe ec=$ec"; exit 1; }
    echo "$out" | grep -q "^FIRST_STAMP=01aaa111-0000-7000-8000-00000000aaaa$" || { echo "FAIL succession-probe: the predecessor stamp is not the first recorder id"; exit 1; }
    echo "$out" | grep -q "^PREDECESSOR_ROW_PRESENT=true$" || { echo "FAIL succession-probe: the predecessor row vanished in-process"; exit 1; }
    if [ "$arm" = absent ]; then
      echo "$out" | grep -q "^SWAP_OWNER_FOLLOWS=false$" || { echo "FAIL succession-probe: base no longer collapses the owner (defect shape gone?)"; exit 1; }
      echo "$out" | grep -q "^SUCCESSOR_STAMP_OWN=false$" || { echo "FAIL succession-probe: base successor stamps its own id"; exit 1; }
      echo "$out" | grep -q "^SUCCESSION_API=false$" || { echo "FAIL succession-probe: base carries a succession API"; exit 1; }
      echo "$out" | grep -q "^KEEP_COMMAND=absent$" || { echo "FAIL succession-probe: base registers a keep-work command"; exit 1; }
    else
      echo "$out" | grep -q "^SWAP_OWNER_FOLLOWS=true$" || { echo "FAIL succession-probe: the owner did not follow the swap"; exit 1; }
      echo "$out" | grep -q "^SUCCESSOR_STAMP_OWN=true$" || { echo "FAIL succession-probe: the successor did not stamp its own id"; exit 1; }
      echo "$out" | grep -q "^PREDECESSOR_STAMP_PRESERVED=true$" || { echo "FAIL succession-probe: the predecessor stamp was rewritten"; exit 1; }
      echo "$out" | grep -q "^SUCCESSION_API=true$" || { echo "FAIL succession-probe: no succession API at the lane tree"; exit 1; }
      echo "$out" | grep -q '^OWNER_SET=\["01bbb222-0000-7000-8000-00000000bbbb", "01aaa111-0000-7000-8000-00000000aaaa"\]$' || { echo "FAIL succession-probe: owner set not [B, A]"; exit 1; }
      echo "$out" | grep -q '^INHERITED=\["01aaa111-0000-7000-8000-00000000aaaa"\]$' || { echo "FAIL succession-probe: inherited chain not [A]"; exit 1; }
      echo "$out" | grep -q "^KEEP_COMMAND=present$" || { echo "FAIL succession-probe: /leave-work not registered"; exit 1; }
      echo "$out" | grep -q "^KEEP_INHERITS_NOTHING=true$" || { echo "FAIL succession-probe: a keep-declared replacement still inherits"; exit 1; }
      echo "$out" | grep -q '^KEEP_OWNER_SET=\["01ccc333-0000-7000-8000-00000000cccc"\]$' || { echo "FAIL succession-probe: keep owner set not successor-only"; exit 1; }
    fi
    echo "SUCCESSION_PROBE_OK arm=$arm"
  expect:
    exit_code: 0
    stdout_match: SUCCESSION_PROBE_OK
- id: intercom-family
  ac: AC2, AC4, AC5, AC6
  cwd: repos/tart
  cmd: |-
    # The standing families this iteration must NOT edit (the
    # ownership file's ONE declared pin edit excepted — its RUN count
    # is held, its assertion count may grow by the declared edit):
    # standalone green at BOTH trees. Direct-constructed channels +
    # bare Managers prove the nil default and the scalar owner
    # contract kept every standing byte.
    for spec in "subagents_intercom_test.rb 28 269" "subagents_wake_wiring_test.rb 6 147" "subagents_e2e_test.rb 12 246" "subagent_box_test.rb 30 128" "subagents_test.rb 39 323" "subagents_health_test.rb 11 104" "architect_loop_test.rb 26 455" "supervisor_ask_delivery_test.rb 10 64"; do
      set -- $spec
      out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "test/$1" 2>&1); ec=$?
      echo "$1: $(echo "$out" | grep -E 'runs, ' | tail -1)"
      [ "$ec" -eq 0 ] || { echo "FAIL intercom-family: $1 ec=$ec"; exit 1; }
      echo "$out" | grep -qE "^ *$2 runs, $3 assertions, " || { echo "FAIL intercom-family: $1 literal drift (want $2/$3)"; exit 1; }
      echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL intercom-family: $1 F/E/S drift"; exit 1; }
    done
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_session_ownership_test.rb 2>&1); ec=$?
    echo "subagents_session_ownership_test.rb: $(echo "$out" | grep -E 'runs, ' | tail -1)"
    [ "$ec" -eq 0 ] || { echo "FAIL intercom-family: ownership ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *8 runs, " || { echo "FAIL intercom-family: ownership runs literal drift (want 8 — the declared edit adds assertions, not tests)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL intercom-family: ownership F/E/S drift"; exit 1; }
    echo INTERCOM_FAMILY_OK
  expect:
    exit_code: 0
    stdout_match: INTERCOM_FAMILY_OK
- id: scope
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: the standing Gemfile.lock heal). Lane
    # branch: every porcelain path inside the frozen touch set (the
    # Gemfile.lock exemption is OFF lane branches; the only
    # legitimate movement there is the I85/I86 bundler heal class,
    # itemized in the report). The lane glob is SUFFIX-TOLERANT (the
    # I96 verdict lesson). case/esac as a STATEMENT only — never
    # inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*session-succession*)
        allow='^(lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|test/session_succession_test\.rb|test/subagents_session_ownership_test\.rb)$' ;;
      *)
        allow='^(Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC2, AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the checkout tree IS the declared base
    # 1497eef). The regression freeze at the lane tree: the frozen
    # sha table byte-exact (I96/I97/I98 surfaces, I100's two outputs,
    # the session/wake/hooks seams, the render family, commands.rb,
    # bin/tart, EVERY existing test file this iteration declares
    # unedited); the production diff confined to the three declared
    # files; the tracked test diff confined to the one new pin file
    # + the ONE declared ownership edit.
    base=1497eef54a51f2241a23e8a77a4144e9d9c6050b
    for pair in "lib/tart/tools/safe_execute.rb 433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec" "lib/tart/schemas/tools.rb 9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47" "lib/tart/agent/chat.rb b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09" "lib/tart/agent/session.rb bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0" "lib/tart/agent/loop.rb 54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec" "lib/tart/hooks.rb 6fbf8b54f534edfb90634572efdf8f2e564827754a0dbd8b4a798407f3f78553" "lib/tart/tools/subagent.rb a86953ffd69dceb356f39c5270e268d6e25f7eaf8ad68aad9a0bbf5db180670f" "lib/tart/tools/contact_supervisor.rb 0860d6b39e6e7a570809e4bff1e73af6ba78f1af49bc561d1b6b507857f241e3" "lib/tart/render/chat.rb 92b442fd5683a5c489b62fae0bd952f7ec154531afb5da715e24e787faf690d9" "lib/tart/render/subagent_box.rb 146c908261955e9fcd70518dd42c3b0c6265ad58c0e8a78c879395356712238a" "bin/tart daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d" "lib/tart/commands.rb 6823e692e1362631e19cb1320fa989b0a19964ef274a2f88509097fb969cf123" "test/subagents_intercom_test.rb df7761f9bd631e851f4b185a46615ac27e66e0421e97b3907c13c7276367a3b0" "test/subagent_box_test.rb 43179d906db375695052836f806cbdeb663b762d434f8c2e813080cda8f1c56d" "test/subagents_test.rb 6b1cca79f11f05f7b5df5fd843b8cb82988a4b3b5f277f8388dd4cc4d7c63b62" "test/subagents_health_test.rb 1d8d344a970d99150a1ace3d295ff511afaf398d269543552cce48012a0859ba" "test/subagents_wake_wiring_test.rb c603fda9525efcf969adbd2251b9b54a493136b486e05f824dc262d7cbe337ed" "test/subagents_e2e_test.rb 729b2a91940c456bb283618c266e3f911d2448d6b1c386f2efb8cfc806117130" "test/architect_loop_test.rb e87b512e24796335df8e89db388d156b83394a62ae6d26e56a829904b9aadb0d" "test/supervisor_ask_delivery_test.rb 831feb6a05074e02ef5543e6fc4ce8c9ea3e61770094dd84b9ddc3a301fc028e" "test/safe_execute_binding_test.rb 0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357" "test/schema_seam_test.rb 9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383" "test/tool_result_persistence_test.rb 0ea6ec5af4be5a0247650ab86e0168f7cedcd5c11bbf7e6c07c7f692a32ee6f8"; do
      set -- $pair
      sha=$(shasum -a 256 "$1" | cut -d" " -f1)
      [ "$sha" = "$2" ] || { echo "FAIL stays-intact: $1 drifted ($sha)"; exit 1; }
    done
    extra=$(git diff --name-only "$base" -- lib bin | grep -vE '^(lib/tart/subagents/supervisor\.rb|lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: production diff beyond the three declared files:"; echo "$extra"; exit 1; }
    tdiff=$(git diff --name-only "$base" -- test | grep -vE '^(test/session_succession_test\.rb|test/subagents_session_ownership_test\.rb)$' || true)
    [ -z "$tdiff" ] || { echo "FAIL stays-intact: tracked test diff beyond the new pin file + the declared ownership edit:"; echo "$tdiff"; exit 1; }
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

## Builder Prompt

### core

## The task in one paragraph

Port pi-subagents' session-succession chain onto tart's manager identity/ownership seam (plan `notes/plan-20261115T221939Z-supervisor-ask-and-succession.md` ENTRY 2, the LAST entry). Today (I99's deliberate deferral, D2): ONE memoized identity per Manager life — after an in-process session replacement (`/new` or the `/resume` picker — both mint a FRESH recorder, `agent/session.rb:402`, and swap the live loop) the successor KEEPS the predecessor's id and stamps its OWN runs with it (the measured defect: `SWAP_OWNER_FOLLOWS=false`, `SUCCESSOR_STAMP_OWN=false` — the successor's runs are mislabeled foreign-to-every-future-session), and there is no succession registry and no keep-work posture. Ship: (1) the SUCCESSION REGISTRY (pi `src/shared/session-succession.js` verbatim laws at the Manager seat: record replacement/start, keep/release work, the 8/64/64 bounds, the back-and-forth de-dup law); (2) THE UN-COLLAPSE — the identity consult re-resolves the live recorder, records the replacement lazily at the consult, and the successor stamps its OWN runs (the stamping mechanism untouched — I99 S1/D1 hold); (3) THE WIDENED CONSULT — every admission site (`owned_status?`, the channel's `owned_request_file?`) tests membership in the owner SET [current + inherited chain] instead of scalar equality, so the predecessor's stamped runs stay listed/steerable/stoppable/result-readable and their asks answerable; (4) THE KEEP-WORK DECLARATION — `/leave-work` registered through the EXISTING I47 `hooks.register_command` seam marks the current session; its next replacement inherits NOTHING (its records prune from `@runs`, its dirs go foreign, its asks die on disk unowned). A fresh startup still inherits NOTHING (I99 D7 stands, byte-identical tolerance). Oracle: pi-subagents 0.88.1 at `~/.pi/agent/npm/node_modules/pi-subagents/src/shared/session-succession.js` (+ run-ownership.js, extension/index.js:897-905/:1191-1197, session-switch.js:8-10/:96/:118-131, native-supervisor-channel.js:365-383, result-delivery-ownership.js:32-36, async-job-tracker.js:748-760, async-status.js:379/:137).

## Where you work

- Repo: repos/tart (a provisioned worktree at base `1497eef` = the I100 integrated tip on `project/schema-seam-parity`, NO PUSH — provision the SHA, not the ref). Lane branch `lane/I101-session-succession-core`.
- NEVER commit or stage — lane work stays uncommitted in the worktree.
- Scratch + report under `build/I101-session-succession-core/` (scratch/**, report.md). Copy `/tmp/t101-probe.rb` into scratch as your defect reference (it prints the absent-arm facts at base).

## Read first (grounds, in order)

1. The iteration file `architecture/I101-session-succession.md` Grounds + Specification — the probe facts measured at base, the 0.88.1 oracle cites (every one line-verified), the tart seam anatomy, the sha table, and decisions D1-D6 + laws L1-L6 (each binding, with its reason).
2. pi oracle (READ THE FILES): `src/shared/session-succession.js` (the WHOLE file — 63 lines), `src/runs/shared/run-ownership.js` (the whole file), `src/extension/index.js:897-905` + `:1191-1197` (record start/replacement at the session_start event — tart detects at the consult instead, D2), `src/extension/session-switch.js` (the STAY/TAKE/LEAVE guard + keepSessionWork :129 / releaseSessionWork :131), `src/intercom/native-supervisor-channel.js:365-383` (requestMatchesOwner — the inherited-ask consult), `src/runs/background/async-job-tracker.js:748-760` (the prune law), `src/runs/background/async-status.js:379` + `:137`.
3. tart source: `lib/tart/subagents/manager.rb` (initialize :117-146 — `@boot_session_id` :141, `@session_owner_id` :142; the spawn stamp :232; `parent_session_id` :459-467; `session_owner_id` :478-489 — THE consult you rewrite; `sweep_home` :900-915; `owned_status?` :1104-1106 — THE widening point; `disk_find` :1108-1116; `box_snapshot` :1187; `watch_loop` :816-818 — iterates `@runs` per tick, so a prune stops the watching), `lib/tart/subagents.rb` (register :236-259 — the `owner_id:` threading :252 you widen + where `/leave-work` registers), `lib/tart/subagents/supervisor.rb` (`scan_requests` :338, `owned_request_file?` :506-513, `discover_request` :521, the channel `@mutex` discipline), `lib/tart/hooks.rb:141-149` (register_command — USED, never edited), `bin/tart:494-576` (READ ONLY — the replacement seams: start_session, the `/new` reset :557, the resume lambda :545-547, startup :576).
4. Prior law: `architecture/I99-subagent-session-ownership.md` (D1-D9 — especially D2's collapse language you are retiring, D4's unknown-id bytes, D5's owner_id nil-default, D6/D7's foreign/resumed posture), `architecture/I100-supervisor-ask-delivery.md` (the L1 raising-consult-reads-false discipline you extend; the marks that stay run-scoped through a prune), `architecture/I78-subagents-core.md` (the `:owned` flag law — records pruned from `@runs` keep their spawn-time ownership contracts).
5. The existing pin you EDIT (the ONE declared edit): `test/subagents_session_ownership_test.rb:80-107` — pin 2's swap arm asserts the freeze you retire; every other byte of the file holds.

## The measured defect (RED at base — re-run it yourself)

`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t101-probe.rb` from the repo root (or your scratch copy): a real Manager over the mock server with a mutable agent callable; swap A→B mid-life. At base it prints `OWNER_AFTER_SWAP=<A>`, `SWAP_OWNER_FOLLOWS=false`, `SECOND_STAMP=<A>`, `SUCCESSOR_STAMP_OWN=false`, `SUCCESSION_API=false`, `KEEP_COMMAND=absent`, `KEEP_INHERITS_NOTHING=false` (and `PREDECESSOR_ROW_PRESENT=true` — the collapse's one virtue: in-process visibility through `@runs`). The delivered tree must print `SWAP_OWNER_FOLLOWS=true`, `SUCCESSOR_STAMP_OWN=true`, `PREDECESSOR_STAMP_PRESERVED=true`, `SUCCESSION_API=true`, `OWNER_SET=["<B>", "<A>"]`, `INHERITED=["<A>"]`, `KEEP_COMMAND=present`, `KEEP_INHERITS_NOTHING=true`, `KEEP_OWNER_SET=["<C>"]` — the succession-probe gate body embeds this exact probe; extract it from the acceptance fence and run it.

## The laws (frozen — L1 through L6 of the Specification; the arch file is authoritative)

- L1 the registry: Manager state `@session_chains` (Hash id→Array, insertion-ordered) + `@kept_work` (Array as ordered set), under `@mutex`, NO callable code under the lock; public constants `MAX_INHERITED_SESSIONS = 8`, `MAX_RECORDED_SESSIONS = 64`; public `record_session_replacement(new_id, previous_id)` (inherited = kept?(previous) ? [] : [previous, *chain(previous)]; own = kept?(new) ? chain(new) : []; chain = (inherited + own).uniq.reject { == new }.first(8); delete-then-set; FIFO-evict at 64; then `release_session_work(previous)` — the mark is spent), `record_session_start(id, startup:)` (startup: delete own chain + drop the kept mark; ALWAYS remove id from every other chain), `keep_session_work(id)` (remove-then-append; drop oldest past 64), `release_session_work(id)`, `inherited_session_ids(id)` (dup), `owner_session_ids` ([session_owner_id, *inherited].uniq.freeze).
- L2 the consult: `session_owner_id` — `return @boot_session_id unless @agent` (print boots byte-held); resolve `parent_session_id` OUTSIDE `@mutex`; nil → the memoized id else the boot mint (NEVER a replacement); == memo → the memo; else under `@mutex` (re-read the memo first — one swap records exactly once): first-ever → `record_session_start(resolved, startup: true)`; else → `record_session_replacement(resolved, memoized)`; memo = resolved; collect the prune set (L4); the channel drop runs STRICTLY AFTER the manager mutex is released.
- L3 the widened consults: `owned_status?` = `status["sessionId"].is_a?(String) && owner_session_ids.include?(status["sessionId"])` (the ONE widening point for sweep_home + disk_find; foreign ids keep the existing unknown-id ArgumentError path); the channel's `owned_request_file?` accepts a String (scalar — the I99 pin-7 contract, byte-held) OR an include?-answering collection (the register threading): `owner.is_a?(String) ? stamp == owner : owner.include?(stamp)`; the `@owner_id.call` consult is wrapped in a StandardError rescue reading false (the I100 L1 discipline).
- L4 the prune: at every recorded replacement, remove from `@runs` every record whose `:session_id` is NOT in the new `owner_session_ids`; after releasing the manager mutex call `@supervisor_channel&.drop_pending(pruned_ids)` (a NEW additive channel method under the channel's own mutex; NO files touched — pruned asks stay on disk, examinable, never answered); I100 marks for pruned runs stay (row-less; the terminal/dir sweep clears them); the deadline ladder's threads hold their records and STAND (the spawn-time timeout is the child's own contract, not a successor action — D5).
- L5 the declaration: in `Subagents.register`, `hooks.register_command("leave-work", description: "Leave this session's subagent work behind on the next /new or /resume", args: false) { manager.keep_session_work(manager.session_owner_id) }` — the description bytes frozen; registered on every register call; `Commands::BUILTINS` and the dispatch order untouched (registered commands dispatch after builtins, never shadow).
- L6 frozen neighbors: the stamp mechanism (spawn :232 → base_status `"sessionId"` additive-LAST :1306 → flip-preservation) byte-unchanged; NO new status.json keys; `register`'s public signature unchanged (the threading body widens); `foreground_run_awaited?`, the I100 valve/marks, the ask deadline, the I48 wake law, `notify_completion`'s owned gate, `outstanding?`/`shutdown`, the reaper legs, the render family untouched; no new threads; no new env keys; NO on-disk chain persistence.

## Deliverables

1. Production diff in EXACTLY three files: `lib/tart/subagents/manager.rb` (the registry + constants, the L2 consult, the widened `owned_status?`, the prune), `lib/tart/subagents.rb` (register threads `owner_id: -> { manager.owner_session_ids }` + registers `/leave-work`), `lib/tart/subagents/supervisor.rb` (the D6 guard widening + `drop_pending`).
2. NEW `test/session_succession_test.rb` — EXACTLY the 10 pins enumerated in the Specification (staged + mock-server hermetic; the duck-typed-loop swap idiom from the ownership family; no timing bets — the established wait_until discipline).
3. THE ONE DECLARED EDIT in `test/subagents_session_ownership_test.rb`: pin 2 (`test_session_owner_id_freezes_on_the_first_live_recorder_and_is_stable_without_an_agent`) — the swap arm now asserts the FOLLOWER + the widened set + the successor's stamp riding loop2's id; the no-agent boot-mint arms byte-held; the file keeps exactly 8 runs. Itemize the edit's diff in the report.
4. `build/I101-session-succession-core/{scratch/**, report.md}` — the report carries: the absent-arm probe facts at base, the delivered-arm facts at the lane tree, the standalone literals, the PHASE 0 record, and any itemized deviations.

## Constraints

- MUST NOT TOUCH (byte-frozen, the stays-intact sha table): lib/tart/tools/safe_execute.rb, lib/tart/schemas/tools.rb, lib/tart/agent/chat.rb, lib/tart/agent/session.rb, lib/tart/agent/loop.rb, lib/tart/hooks.rb, lib/tart/tools/subagent.rb, lib/tart/tools/contact_supervisor.rb, lib/tart/render/chat.rb, lib/tart/render/subagent_box.rb, lib/tart/commands.rb, bin/tart, and EVERY test file EXCEPT the new one + the declared ownership edit (scope gate).
- status.json: NO new keys at all this iteration.
- Do NOT persist the chain on disk; do NOT port pi's switch-away PROMPT (D4 records the declarative surface); do NOT port `trustedSessionRoots` (no tart analog); do NOT touch `architect looplog`; no new threads; no new env keys.
- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` — exactly 1621 runs / 0F / 0E / 5S at the lane tree (1611 + your 10 pins; the ownership edit adds assertions, not tests). Standalone: `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/session_succession_test.rb` (10 runs / 0F / 0E / 0S).
- `BUNDLE_GEMFILE` may be exported in the driving shell — prefix bundle runs with `env -u BUNDLE_GEMFILE` where it matters.
- /bin/sh discipline in any gate/scratch script: no set -e, sentinel echo, mktemp-only scratch (/tmp/t101*), never nohup.
- Itemize-and-defend: ANY deviation from the frozen letters above is declared in PHASE 0 with its reason BEFORE you build, or in the report if discovered mid-build.

## PHASE 0 (declare before you build)

Read the decisions D1-D6 and the laws L1-L6. Declare any disagreement, ambiguity, or unreachable letter NOW (with file:line evidence) — especially: the lazy-detection equivalence (D2), the un-collapse's interaction with the I99 pin-2 edit (D3), the prune's lock discipline and the deadline-ladder ruling (D5), and the channel's String-or-collection guard (D6). Zero declarations = you assert every letter is buildable as written.

## Builder Report

When done, write `build/I101-session-succession-core/report.md` with: the diffstat, the standalone pin literals, the full-suite tail, the two-arm probe outputs, the PHASE 0 record, and the itemized deviations. Do not commit.

### core

# I101-session-succession — lane `core` — Builder Report

Tree: `build/I101-session-succession-core/wt` @ branch `lane/I101-session-succession-core`, base
`1497eef54a51f2241a23e8a77a4144e9d9c6050b` (verified `git rev-parse --abbrev-ref HEAD` +
`git rev-parse HEAD` at session start; porcelain empty except the touch set at delivery).
Oracle re-verified at PHASE 0: **pi-subagents 0.88.1** (`~/.pi/agent/npm/node_modules/pi-subagents/package.json`,
`"version": "0.88.1"` read this session). Delivered UNCOMMITTED on the lane branch; no git write
command was run at any point (the only `git` invocations were read-only: `rev-parse`, `diff`,
`status --porcelain`, `show <sha>:Gemfile.lock` for the adjudicated lock-byte restore).

## PHASE 0 record (declared before the first edit)

- **Oracle re-verification:** 0.88.1 confirmed; every Grounds cite line-verified against the
  installed files: `src/shared/session-succession.js` (whole file), `src/runs/shared/run-ownership.js`
  (whole file), `src/extension/index.js:895-910` (resetSessionState: recordSessionStart :902,
  previousSessionFile arm :903-905) + `:1189-1200` (session_start handler, `event.reason === "startup"`),
  `src/extension/session-switch.js:1-12` (STAY/TAKE/LEAVE) + `:94-135` (LEAVE capture :101-104,
  sessionShutdown keepSessionWork/releaseSessionWork :129/:131), `src/intercom/native-supervisor-channel.js:360-390`
  (requestMatchesOwner — inherited-ask consult, unreadable-status-reads-not-owned),
  `src/runs/background/async-job-tracker.js:744-764` (the prune law),
  `src/runs/background/async-status.js:130-140` + `:375-383` (targeted reject / fleet owner set),
  `src/runs/background/result-delivery-ownership.js:28-40` (claimedSessionIds = inheritedSessionIds).
  All match the Grounds verbatim.
- **RED probe at base** (`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Itest /tmp/t101-probe.rb`, copied to `scratch/t101-probe.rb`): reproduced the arch facts
  exactly — `OWNER_AFTER_SWAP=01aaa111-…aaaa`, `SWAP_OWNER_FOLLOWS=false`, `SECOND_STAMP=01aaa111-…aaaa`,
  `SUCCESSOR_STAMP_OWN=false`, `PREDECESSOR_ROW_PRESENT=true`, `SUCCESSION_API=false`,
  `KEEP_COMMAND=absent`, `REGISTERED_COMMANDS=[]`, `KEEP_INHERITS_NOTHING=false`.
- **Ruling: BUILDABLE-AS-WRITTEN**, with the itemized implementation notes below (no law letter
  changed; each is the only deadlock-free or strictly-safer reading of the cited letters).

### PHASE 0 declarations (itemized, with reasons)

1. **L1×L2 calling convention** — L1 says the public registry methods are mutex-guarded; L2 has the
   consult record "under `@mutex`". Literally calling the public methods inside the consult's own
   `synchronize` self-deadlocks (MRI Mutex is non-reentrant). Implemented as public mutex-guarded API
   delegating to private locked internals; the consult synchronizes ONCE and drives the internals
   (replacement / start / release-mark / memo / prune atomically). Observable behavior identical.
2. **The prune rides the replacement arm only** (L4's letter: "At every recorded replacement"). The
   first-ever `record_session_start(resolved, startup: true)` records no prune — pi's start arm never
   prunes either. Consequence: a boot-mint-stamped run (spawned while the callable resolved nil)
   survives the first resolution in `@runs` — in-process visible, unadoptable at the admission sites.
3. **The in-lock owner set** is computed from the resolved id + the just-recorded chain
   (`[resolved, *@session_chains.fetch(resolved, [])]`) — calling the public `owner_session_ids`
   inside the lock would re-enter the mutex, and its consult would be a redundant callable invocation.
   Value identical by construction (the memo is already the resolved id at that point).
4. **D5 deadline-ladder consequence:** a pruned record's pre-armed deadline-supervisor thread still
   holds the record object and, when its deadline fires, settles it — including the disk terminal
   flip and the (`owned && async`) completion notification into the successor's hooks. D5 ratifies
   the ladder standing whole ("the spawn-time timeout is the child's own contract"); the notification
   rides that standing contract. Unobservable in the pins (all pin spawns use `timeout_ms: 0` — no
   ladder is armed).
5. **D6 guard completion:** `owner.is_a?(String) || owner.respond_to?(:include?)` → else false. The
   letter's bare ternary would call `nil.include?` for a nil/non-conforming resolver return —
   NoMethodError into the poll loop, which `poll_loop`'s rescue would retry forever (the exact spin
   D6 forbids). The String path stays byte-identical; a conforming collection path identical.
6. **Pin-2 keeps its method name** after the declared body edit (the arch names the edit target by
   that exact name; the "freezes" wording survives via the no-agent boot-mint arms, which are
   byte-held).

## The diffstat (vs base 1497eef)

```
 Gemfile.lock                             |   4 +-   (healed during gate runs; RESTORED to base bytes pre-report — see deviations)
 lib/tart/subagents.rb                    |  32 ++++--
 lib/tart/subagents/manager.rb            | 186 +++++++++++++++++++++++++++----
 lib/tart/subagents/supervisor.rb         |  45 +++++++-
 test/subagents_session_ownership_test.rb |  14 ++-
 5 files changed, 242 insertions(+), 39 deletions(-)
```
plus the new `test/session_succession_test.rb` (untracked at the diffstat; 10 pins, ~470 lines).

## Standalone literals (raw)

- New pin file (`bundle exec ruby -Itest test/session_succession_test.rb`):
  `10 runs, 180 assertions, 0 failures, 0 errors, 0 skips` (finished in 5.37s).
- Edited ownership file (`bundle exec ruby -Itest test/subagents_session_ownership_test.rb`):
  `8 runs, 114 assertions, 0 failures, 0 errors, 0 skips` (the run count literal held at 8; the
  declared edit grew the assertion count 113 → 114).
- Intercom-family leg (each standalone, exact frozen literals, all 0F/0E/0S):
  - `subagents_intercom_test.rb: 28 runs, 269 assertions`
  - `subagent_box_test.rb: 30 runs, 128 assertions`
  - `subagents_test.rb: 39 runs, 323 assertions`
  - `subagents_health_test.rb: 11 runs, 104 assertions`
  - `architect_loop_test.rb: 26 runs, 455 assertions`
  - `supervisor_ask_delivery_test.rb: 10 runs, 64 assertions`
  - `subagents_wake_wiring_test.rb: 6 runs, 147 assertions`
  - `subagents_e2e_test.rb: 12 runs, 246 assertions`
  - `safe_execute_binding_test.rb: 7 runs, 75 assertions`
  - `schema_seam_test.rb: 9 runs, 72 assertions`
  - `tool_result_persistence_test.rb: 4 runs, 32 assertions`

## Full-suite tail (`TERM=xterm-256color COLORTERM=truecolor bundle exec rake`, lane tree)

```
.........................

Finished in 249.735984s, 6.4909 runs/s, 46.9736 assertions/s.

1621 runs, 11731 assertions, 0 failures, 0 errors, 5 skips
```
Exactly the declared floor: 1611 + 10 pins / 0F / 0E / exactly 5S. (A first rake attempt was killed
at a 900s wall-clock timeout with no output — environmental contention, not a test red; the
recorded re-run above completed cold in 249.7s with the exact literals.)

## Two-arm probe outputs

ABSENT arm at base 1497eef (PHASE 0, `scratch/t101-probe.rb`):

```
OWNER_AT_A=01aaa111-0000-7000-8000-00000000aaaa
OWNER_AFTER_SWAP=01aaa111-0000-7000-8000-00000000aaaa
SWAP_OWNER_FOLLOWS=false
SECOND_STAMP=01aaa111-0000-7000-8000-00000000aaaa
SUCCESSOR_STAMP_OWN=false
PREDECESSOR_ROW_PRESENT=true
PREDECESSOR_STAMP_PRESERVED=true
SUCCESSION_API=false
KEEP_COMMAND=absent
REGISTERED_COMMANDS=[]
KEEP_INHERITS_NOTHING=false
```

DELIVERED arm at the lane tree (raw capture: `scratch/delivered-arm-probe.txt`; every
succession-probe gate delivered-arm regex matches):

```
FIRST_STAMP=01aaa111-0000-7000-8000-00000000aaaa
OWNER_AT_A=01aaa111-0000-7000-8000-00000000aaaa
OWNER_AFTER_SWAP=01bbb222-0000-7000-8000-00000000bbbb
SWAP_OWNER_FOLLOWS=true
SECOND_STAMP=01bbb222-0000-7000-8000-00000000bbbb
SUCCESSOR_STAMP_OWN=true
PREDECESSOR_ROW_PRESENT=true
PREDECESSOR_STAMP_PRESERVED=true
SUCCESSION_API=true
OWNER_SET=["01bbb222-0000-7000-8000-00000000bbbb", "01aaa111-0000-7000-8000-00000000aaaa"]
INHERITED=["01aaa111-0000-7000-8000-00000000aaaa"]
KEEP_COMMAND=present
REGISTERED_COMMANDS=["leave-work"]
KEEP_INHERITS_NOTHING=true
KEEP_OWNER_SET=["01ccc333-0000-7000-8000-00000000cccc"]
```

## The declared ownership-file edit (itemized)

`test/subagents_session_ownership_test.rb`, pin 2 (`test_session_owner_id_freezes_on_the_first_live_recorder_and_is_stable_without_an_agent`) —
method name retained (PHASE 0 declaration 6); the no-agent boot-mint arms are byte-held; only the
swap arm changed:

- REMOVED: `# A later swap keeps the first id — ONE identity per Manager life.` + the assertion
  `assert_equal "01aaa111-…aaaa", manager.session_owner_id, "the FIRST resolution is memoized for the Manager's life"`.
- ADDED: the comment `# A later swap is a REPLACEMENT (I101 D3 — the I99 freeze retires): the owner follows the live recorder, the first id rides the inherited chain, and the successor's stamp rides its OWN id.` + three assertions:
  `assert_equal "01bbb222-…bbbb", manager.session_owner_id, "the owner follows the swapped-in recorder"`;
  `assert_equal ["01bbb222-…bbbb", "01aaa111-…aaaa"], manager.owner_session_ids, "the owner set widens to [successor, predecessor]"`;
  and the spawn-stamp assertion now expects `"01bbb222-…bbbb"` (was `"01aaa111-…aaaa"`) with the
  comment `# And the successor's stamp rides ITS OWN recorder id.`.
- Net: 8 runs held; assertions 113 → 114. Every other byte of the file unchanged (sha-checked in the
  family leg run + the diff confinement check).

## Scope + stays-intact results (gate-leg equivalents, raw)

- `git status --porcelain` at delivery (after the lock restore): exactly
  `M lib/tart/subagents.rb`, `M lib/tart/subagents/manager.rb`, `M lib/tart/subagents/supervisor.rb`,
  `M test/subagents_session_ownership_test.rb`, `?? test/session_succession_test.rb`.
- `git diff --name-only <base> -- lib bin` filtered beyond the three declared files: **empty**.
- `git diff --name-only <base> -- test` filtered beyond the new pin file + the declared edit: **empty**.
- stays-intact sha table (all 23 frozen pairs from the gate body, `shasum -a 256`, diff-checked):
  **zero drift** — every frozen file byte-exact, including `bin/tart`, `lib/tart/commands.rb`,
  `lib/tart/hooks.rb`, `agent/session.rb`, `agent/loop.rb`, the render family, and every unedited
  test file.

## Itemized deviations / residuals

1. **Gemfile.lock heal (the I85/I86 adjudicated class):** the lock self-healed during bundle runs
   (`tart (0.2.0)` → `tart (0.2.2)`; `lib/tart/version.rb` is 0.2.2 while the base commit's lock
   pins 0.2.0 — every bundle run rewrites it). Restored to base bytes pre-report via
   `git show <base>:Gemfile.lock > Gemfile.lock` (read-only git + shell redirect; no repository
   mutation). ANY subsequent bundle run at this tree will re-heal it — the standing "tolerated owner
   residue"; the architect's gate rehearsal adjudicates identically.
2. **Pin 5 construction order:** the staged A-stamped dir + its ask are created AFTER the swap (the
   arch pin does not order the staging relative to the swap). Reason (discovered mid-build, declared
   per the itemize-and-defend rule): an ask staged + registered BEFORE the swap on a dir that never
   enters `@runs` survives the prune — L4's `drop_pending(pruned_ids)` is keyed on pruned `@runs` ids
   by law, and the seen-mark keeps the poll from re-guarding it. The law-faithful construction proves
   the REAL drop arm on the spawned run's ask (registered while owned, dropped by the prune), and the
   staged dir's ask is refused by the widened guard on every post-swap tick. Every arch literal for
   pin 5 holds: records pruned, owner set successor-only, staged dir invisible + refused, staged ask
   neither surfaced nor answerable (`pending` empty; `reply` raises the no-pending error), bytes
   untouched, B's spawn stamps B.
3. **PHASE 0 declarations 1-6 above** are implementation-shape notes, not behavior deviations; the
   observable contract (laws L1-L6, AC1-AC6) is met as written.
4. **Residual (recorded, owner-ratified by D5):** a keep-pruned run with a DECLARED deadline still
   dies at its deadline via its pre-armed supervisor thread, and that settle queues a completion
   notification into the successor's hooks (the ladder stands whole — the child's own contract).
5. **Residual (pi-parity, recorded in D4):** `/leave-work` prints nothing (no output callable inside
   the touch set); the `/help` row + the fleet emptying at the next `/new` are the surface.

STATUS: COMPLETE

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I101-session-succession-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence session-succession --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

### core

- **Disagreement rulings (PHASE 0 declarations + declared deviations):**
  - **P0-1 L1×L2 calling convention (locked internals) — ACCEPT.** MRI's Mutex is non-reentrant; literally calling the mutex-guarded public registry methods inside the consult's own synchronize self-deadlocks. The delivered shape (public API → `_locked` internals; the consult synchronizes ONCE and drives replacement/start/mark/prune atomically) is the only deadlock-free reading of the letters, with observable behavior identical — judge-read in full in manager.rb.
  - **P0-2 the prune rides the replacement arm only — ACCEPT.** L4's letter is "at every recorded replacement"; pi's `recordSessionStart` arm prunes nothing either. The bounded consequence (a boot-mint-stamped run spawned before the first resolution survives in `@runs`, in-process visible, unadoptable at the admission sites) is disclosed and law-consistent.
  - **P0-3 the in-lock owner set — ACCEPT.** `[resolved, *@session_chains.fetch(resolved, [])]` is value-identical to the public `owner_session_ids` at that point by construction (the just-recorded chain rejects `new_id`, so `uniq` is a no-op; the memo becomes `resolved` immediately after) — and calling the public method under the lock would re-enter the mutex AND invoke the callable redundantly. The one non-reentrant-correct reading.
  - **P0-4 D5 deadline-ladder consequence — ACCEPT.** D5 ratifies the ladder standing whole ("the spawn-time timeout is the child's own contract"); the pre-armed supervisor thread holding the record still settles a pruned run at its declared deadline and that settle queues the (`owned && async`) completion notification through the standing contract. Declared; unobservable in the battery (every pin spawn uses `timeout_ms: 0` — no ladder armed).
  - **P0-5 D6 guard completion — ACCEPT.** `owner.is_a?(String) || owner.respond_to?(:include?)` → else false is strictly-safer: the letter's bare ternary would raise NoMethodError on a nil/non-conforming resolver return into `poll_loop`'s rescue-retry — the exact spin D6 forbids. The String path stays byte-identical; the conforming-collection path identical.
  - **P0-6 pin-2 name retention — ACCEPT.** The Specification names the edit target by that exact method name ("test_session_owner_id_freezes…"); the no-agent boot-mint arms are byte-held, carrying the freeze vocabulary.
  - **Deviation 1 — the standing Gemfile.lock self-checksum heal — ACCEPT (the I85/I96/I97/I98/I100 adjudication).** Judge reproduced the exact sequence first-hand: the battery's own `bundle exec` legs re-heal the lock (tart 0.2.0→0.2.2 self-checksum, version.rb 0.2.2) and the scope leg — lane arm, no lock exemption — flags the residue; base bytes restored (`git show <base>:Gemfile.lock`), the frozen scope leg re-run VERBATIM: `SCOPE_OK branch=lane/I101-session-succession-core`. The lane commit carries ONLY the 5+1 deliverables.
  - **Deviation 2 — pin 5 staging AFTER the swap — ACCEPT.** The Specification's pin 5 does not order the staging relative to the swap; the delivered construction proves BOTH arms lawfully: the REAL drop arm on the spawned run's ask (registered while owned, then dropped by `drop_pending` at the prune — the L4 letters exercised end-to-end) and the guard-refusal arm on the staged ask (refused by the widened consult on every post-swap tick, file never touched). Every arch literal for pin 5 asserted and green.
  - **Judge-noted construction observation (undeclared, immaterial):** pin 1 takes the predecessor's steer receipt BEFORE the swap ("no consumption bet" — steering a mock-scripted child post-swap races its completion); the post-swap targeted-control path is instead proven by the post-swap STOP settle (the same registry-first `find_run` path) plus pin 2's disk admissions and pin 3's asks. The pin enumeration does not order the steer; the no-timing-bets constraint favors the delivered construction. No letter violated.
- **Digest watch items, ruled:**
  - *The ownership file's unpinned assertion-count growth* — accounted exactly: 113 → 114 = the declared edit's net (−1 freeze assert, +2 follower/set asserts, +1 widened stamp rewrite); the run count held at 8 (family leg literal). No unaccounted growth.
  - *The probe's exact-inspect `OWNER_SET`/`INHERITED`/`KEEP_OWNER_SET` expectations* — matched byte-exact in BOTH the builder's capture and the judge's cold delivered-arm run (`["01bbb222-…bbbb", "01aaa111-…aaaa"]` / `["01aaa111-…aaaa"]` / `["01ccc333-…cccc"]`).
- **OQ ratifications (the Specification decided; the judge confirms each against the delivered diff):** OQ1/D1 registry at Manager instance state with pi's verbatim 8/64/64 — confirmed (constants + insertion-ordered Hash + ordered-set Array under `@mutex`; a process-global would cross-contaminate the suite's same-process Managers). OQ2/D2 lazy detection at the consult — confirmed (every ownership/stamping decision consults `session_owner_id`; the chain records before any dependent decision, by construction; nil resolutions never replace). OQ3/D3 the un-collapse — confirmed (per-identity-window memo; the stamp mechanism byte-untouched; pin 2's follower edit exactly the declared arm). OQ4/D4 `/leave-work` via the I47 seam — confirmed (frozen description bytes exact; `Commands::BUILTINS` untouched; the silent-feedback trade declared). OQ5/D5 prune + `drop_pending` + ladder standing — confirmed (prune under the manager lock, channel drop strictly after release, no file touched, I100 marks run-scoped and row-less). OQ6/D6 String-or-collection + rescue-false — confirmed (scalar contract byte-held on the String path; the declared strictly-safer rescue delta on the raising path).
- **Acceptance Criteria integrity** — frozen sections unchanged since the freeze `bd88e05` (diff vs HEAD: zero deletions, only the Builder Report transcription appended); `architect verify session-succession` 4/4 PASS; no builder commits (`git log 1497eef..` empty at the wt); wt porcelain exactly the 3 modified production files + 1 modified ownership test + 1 new untracked pin file.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | Probe delivered arm cold (judge-run): `SWAP_OWNER_FOLLOWS=true`, `SUCCESSOR_STAMP_OWN=true`, `PREDECESSOR_STAMP_PRESERVED=true`, `PREDECESSOR_ROW_PRESENT=true`, `OWNER_SET=[B,A]`, `INHERITED=[A]`; pins 1, 2, 3, 10 green standalone (10/180/0F/0E/0S); diff read: spawn stamp consults `session_owner_id` untouched in mechanism, `base_status` additive-LAST + flip-preservation untouched, `owned_status?` widened to set membership (the ONE point), channel widened per D6, `drop_pending` additive under the channel mutex | §8 | PASS |
| AC2 | Pin 4 green: fresh Manager + fresh recorder over A-stamped/B-stamped/unstamped dirs → `FLEET_EMPTY_LINE` byte-exact, box/rows/registry empty, targeted refused with the pinned unknown-id "(none)" bytes, every dir byte-identical; I99 pins 1,3-8 byte-held (ownership file 8 runs / 114 asserts / 0F/0E/0S — only the declared swap arm changed); no on-disk chain persistence in the diff | §8 | PASS |
| AC3 | Pins 5, 6 green: keep-marked replacement prunes (`runs`/box empty, owner set successor-only), spawned ask DROPPED + unanswerable with the file never touched, staged dir invisible + refused, bytes unwritten, B's spawn stamps B; `/leave-work` registered (frozen description, args false), handler marks the current session through the real dispatch table, `BUILTINS` unshadowed; probe `KEEP_COMMAND=present`, `KEEP_INHERITS_NOTHING=true`, `KEEP_OWNER_SET=[C]`-only | §8 | PASS |
| AC4 | Pins 7, 8 green: chain = exactly the 8 newest predecessors newest-first after ten replacements; registry FIFO-evicts at 64 (the evicted root no longer widens anyone); kept set caps at 64 (the oldest mark stops suppressing); back-and-forth de-dup (`inherited(A)==[B]`, own chain free of self), live-again removal, startup clears own chain + spent kept mark | §8 | PASS |
| AC5 | Touch set exactly the 3 declared production files + the new pin file + the ONE declared ownership edit (porcelain + stays-intact confinements); sha table 23/23 zero drift (incl. `bin/tart`, `commands.rb`, `hooks.rb`, session/loop, render, contact_supervisor); status.json gains NO key; `register`'s signature unchanged; no new threads; suite floor **1621 runs / 0F / 0E / exactly 5S** cold (judge re-run from base lock bytes; = 1611 + the 10 pins) | §8 | PASS |
| AC6 | Two-arm proof both RUN: the absent arm reproduced at base (judge rehearsal: `SWAP_OWNER_FOLLOWS=false`, `SUCCESSOR_STAMP_OWN=false`, `SUCCESSION_API=false`, `KEEP_COMMAND=absent`); the delivered arm cold at the lane tree with every sentinel exact; all standing families green standalone UNEDITED (8 frozen literals + ownership run-count-held); all six gates adjudicated PASS cold at the lane tree — suite after a judge-reproduced transient-contention red (re-run from the IDENTICAL precondition state: base lock bytes, EC=0, exact literals; the builder's own first-attempt hang was the same class), scope after the standing-lock restore (the I100 adjudication, both classes PROVEN not skipped) | §8 | PASS |

- **Iteration — CONTINUE.** The diff is faithful to every frozen letter (judge read all three production files + both test files in full; the PHASE 0 shape notes are the only deadlock-free/strictly-safer readings), the floor is exactly the declared growth, the two battery reds were the standing heal class and a transient contention red — both reproduced and adjudicated, neither a code defect nor a fence defect — and nothing was weakened.

- **Residuals (owner-routed, none blocking):** (1) the standing Gemfile.lock self-checksum heal fires on any `bundle exec` and will land at the owner's next run (pre-existing, I96 class; the tart gemspec version outran the committed lock); (2) one ungated variance observed: the suite's assertion count read 11731 (builder) vs 11732 (judge) across two greens of the same tree — a timing-dependent retry assertion in a standing test; the gate pins runs/F/E/S only, and both were exact — worth a future no-timing-bet sweep; (3) `/leave-work` prints nothing (D4's declared trade — a future bin/tart-opening iteration may thread an output callable); (4) a pruned run with a declared timeout still dies at its deadline and notifies once (D5's ratified ladder consequence); (5) the plan (`notes/plan-20261115T221939Z-supervisor-ask-and-succession.md`) CLOSES with this landing — ENTRY 2 of 2, both entries landed CONTINUE on `project/schema-seam-parity`.
