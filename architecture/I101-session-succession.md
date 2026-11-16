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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section session-succession specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision session-succession`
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
`architect rehearse session-succession` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze session-succession` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse session-succession` — before the freeze, while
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
subsection per lane. A copy is written to build/I101-session-succession-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section session-succession prompt --append --lane <lane> --from build/I101-session-succession-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I101-session-succession-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence session-succession --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section session-succession verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify session-succession`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
