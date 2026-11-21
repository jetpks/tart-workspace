# Spec digest — I101 session-succession (2026-11-16T01:12Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `session-succession` (ordinal 101), arch file
  `architecture/I101-session-succession.md`, freeze SHA
  **`bd88e05ac51f290a651d7fd7c99a245e45c49187`** (the prompt commit —
  the last contract-touching; freeze-record commit `10b8a56` "I101:
  record freeze sha"). Plan:
  `notes/plan-20261115T221939Z-supervisor-ask-and-succession.md`
  ENTRY 2 of 2, THE LAST ENTRY (the plan closes with its landing).
  ONE lane `core`, repo **tart**.
- **Base:** repos/tart @ **`1497eef54a51f2241a23e8a77a4144e9d9c6050b`**
  = the I100 integrated tip on `project/schema-seam-parity` (NO PUSH —
  the owner lands, files the PR). The space checkout SITS on that
  branch at exactly that SHA; porcelain empty at spec time (the
  standing Gemfile.lock heal had NOT fired at this tree when
  measured).
- Touch set (frozen in the lanes block + scope gate): production
  `lib/tart/subagents/manager.rb`, `lib/tart/subagents.rb`,
  `lib/tart/subagents/supervisor.rb`; tests — NEW
  `test/session_succession_test.rb` (exactly 10 pins) + the ONE
  declared EDIT in `test/subagents_session_ownership_test.rb` (pin 2's
  swap arm; the file keeps 8 runs; assertions may grow).
- Rehearsal stamp: `build/rehearse/I101-session-succession-
  20261115T180355.199152.md` — **6 GREEN / 0 RED / 0 BROKEN** (suite
  1611 at base, pins absent-arm, succession-probe ABSENT arm — THE
  DEFECT SHAPE RUNS INSIDE THE GATE: `SWAP_OWNER_FOLLOWS=false` +
  `SUCCESSOR_STAMP_OWN=false` + `SUCCESSION_API=false` +
  `KEEP_COMMAND=absent` + `PREDECESSOR_ROW_PRESENT=true`; intercom-family
  all 9 files; scope branch=project/schema-seam-parity stays-intact).
  Static-analyzer notes ("no path operand", "unsupported flag(s): v")
  are the known informational limits (I91–I100 precedent). All 6 gate
  bodies pre-verified cold BEFORE `architect rehearse` (the I95/I96
  law): extracted via `/tmp/t101-gates/extract.py`, `sh -n`, then run
  at repos/tart — all GREEN.

## Spec-time measurements (this session, at the tree of 1497eef)

- Suite cold: **1611 runs / 11545 assertions / 0F / 0E / exactly 5S**,
  wall ~4 min. Lane literal by construction: **1621** (+ exactly the
  10 declared pins; the ownership pin edit keeps its file at 8 runs).
- Standalone at base (the intercom-family gate's frozen literals):
  intercom **28/269**, wake **6/147**, ownership **8/113**, e2e
  **12/246**, box **30/128**, subagents **39/323**, health **11/104**,
  architect_loop **26/455**, supervisor_ask_delivery **10/64**,
  tool_result_persistence **4/32**, binding **7/75**, schema_seam
  **9/72** (all 0F/0E/0S).
- **THE DEFECT, probe-measured at base** (`/tmp/t101-probe.rb` — kept;
  the gate embeds its own copy): a Manager with a mutable agent
  callable (duck-typed loops, the I99 pin-2 idiom) + real async spawns
  on MockLLMServer; swap A→B mid-life → `OWNER_AFTER_SWAP=<A>`,
  `SWAP_OWNER_FOLLOWS=false`, `SECOND_STAMP=<A>`,
  `SUCCESSOR_STAMP_OWN=false` (the poisoned stamp — the successor's
  OWN runs carry the predecessor's identity), `PREDECESSOR_ROW_PRESENT
  =true` (in-process visibility holds through `@runs` — the collapse's
  one virtue), `SUCCESSION_API=false`, `KEEP_COMMAND=absent`,
  `KEEP_INHERITS_NOTHING=false`.
- **Oracle read: pi-subagents 0.88.1** (package.json re-verified this
  session). Working cites: session-succession.js (the WHOLE file, 63
  lines: the Symbol.for registry, keep/release, recordReplacement
  :35-46 with the de-dup law :41-42, recordSessionStart :48-57,
  MAX_INHERITED_SESSIONS=8 / MAX_RECORDED_SESSIONS=64); run-ownership.js
  (whole file — ownerSessionIds = Set([self, *chain]), ownsRun false
  when either side missing); extension/index.js :897-905 (record start
  then replacement, previousSessionFile only for new/resume/fork) +
  :1191-1197 (the session_start handler, startup = reason==="startup");
  session-switch.js :8-10/:96/:101-104/:118-131 (STAY/TAKE/LEAVE;
  keepSessionWork :129, releaseSessionWork :131); intercom/
  native-supervisor-channel.js :365-383 requestMatchesOwner (:372 the
  inherited-ask consult — "an inherited run's ask is matched through
  the run's recorded owner"); result-delivery-ownership.js :32-36
  claimedSessionIds = inheritedSessionIds; foreground/
  subagent-executor.js :323-331 trustedSessionRoots (:327 — NO tart
  analog, deliberately unported); async-job-tracker.js :748-760 (the
  ≤liveness prune, "A session reopened in this process takes its runs
  back"); async-status.js :379 + :137.
- Whole-file shas at base (shasum -a 256; 64-char in the gate):
  safe_execute `433cd797…839ec`, schemas/tools `9102b439…ad47`,
  agent/chat `b251f05d…cd09`, agent/session `bb2c4b71…b1e0`,
  agent/loop `54bb06cd…ecec`, hooks `6fbf8b54…8553`,
  tools/subagent `a86953ff…670f`, tools/contact_supervisor
  `0860d6b3…241e3`, render/chat `92b442fd…90d9`,
  render/subagent_box `146c9082…238a`, commands `6823e692…cf123`,
  bin/tart `daac3560…2068d`; tests: intercom `df7761f9…a3b0`, box
  `43179d90…c56d`, subagents `6b1cca79…3b62`, health `1d8d344a…59ba`,
  wake `c603fda9…37ed`, e2e `729b2a91…7130`, architect_loop
  `e87b512e…adb0d`, supervisor_ask_delivery `831feb6a…028e`, binding
  `0db66450…7357`, schema_seam `9b610fc0…9383`, tool_result_
  persistence `0ea6ec5a…e6f8`. The three EDITABLE production files at
  base: manager.rb `9b8fd0e9…424a`, subagents.rb `bddedab6…742a`,
  supervisor.rb `018592d9…32d0`. The EDITABLE test file: ownership
  `30a0c0cb…a6b6`.
- Key seam facts for the builder/judge: tart's replacement seams are
  bin/tart:494 `start_session` (called with "new" :557 via the
  Commands reset, "resume" :546 via BOTH the CLI --resume boot and the
  in-TUI /resume picker, "startup" :576) — every call mints a FRESH
  recorder id (agent/session.rb:402 `@id = Session.uuidv7`; ids are
  NEVER revisited in-process → the observed consult sequence is
  strictly monotonic). `@runs` is never pruned today (:144 init; gains
  at spawn_run + disk_find only); the watcher iterates `@runs` per
  tick (:816-818) — so a prune stops watching by construction. The
  channel's `@owner_id` has exactly ONE consumer (`owned_request_file?`
  :506-513). `Hooks#register_command` (hooks.rb:141-149) is the
  existing I47 seam (precedent: architect_loop's `/loop`,
  architect_loop.rb:648) — the ONLY operator-reachable declaration
  surface inside the touch set. tart already emits pi's session_start
  hooks event at the swap (bin/tart:537-539) but the Manager is not on
  that path (hence D2's consult-side detection).

## Verification commands actually used (exact, tested this session)

- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`.
- Probe runner: `env -u BUNDLE_GEMFILE TERM=xterm-256color
  COLORTERM=truecolor bundle exec ruby -Itest /tmp/t101-probe.rb` from
  repos/tart (repo-relative requires `test_helper` + mock server; the
  gate embeds its own copy via `<<'RUBY'` heredoc, terminator column 0
  after the 4-space dedent). NOTE the env-un prefix: the driving shell
  leaks `BUNDLE_GEMFILE`.
- Gate-block pre-verification (the I95/I96 law): `/tmp/t101-gates/
  extract.py` (rfind the LAST ```gates fence; regex `- id:` blocks;
  dedent `cmd: |-` by 4), `sh -n` each, then `sh <gate>.sh` cold at
  repos/tart BEFORE `architect rehearse`.
- Sections: `architect section session-succession
  grounds|specification|acceptance-criteria --from tmp/t101-spec/<file>
  -m "…"`; prompt `architect section session-succession prompt
  --append --lane core --from build/I101-session-succession/
  prompt-core.md -m "…"` (scratch carries NO `###` heading; the CLI
  prepends `### core`).
- Rehearse/freeze: `architect rehearse session-succession --color
  never` (6/6 GREEN), `architect freeze session-succession --color
  never` (ec=0 on the fresh stamp; no --skip-rehearse).
- Run the CLI as `env -u BUNDLE_GEMFILE architect …` (the standing
  leak).

## Repo seams this iteration touches or discovered

- `lib/tart/subagents/manager.rb` — the succession registry
  (@session_chains/@kept_work + the public API + the 8/64/64
  constants), the `session_owner_id` consult rewrite (lazy swap
  detection), the widened `owned_status?`, the @runs prune.
- `lib/tart/subagents.rb` — register threads
  `owner_id: -> { manager.owner_session_ids }` + registers `/leave-work`.
- `lib/tart/subagents/supervisor.rb` — the String-or-collection guard
  + rescue-false consult + the additive `drop_pending(run_ids)`.
- Discovered: `/resume` EXISTS in tart's TUI (the session picker —
  BUILTINS row + `Commands::Handler` resume proc → bin/tart's
  `resume` lambda → `start_session.call(path, "resume")`) — the
  in-process replacement set is BOTH /new AND /resume-pick. The
  `architect_loop.rb` session_start handler (:660-670) already rides
  the session_start hooks event — a precedent for any future
  event-driven variant. The I99 freeze-pin (ownership pin 2) is the
  declared edit; every other family constructs bare Managers or
  direct channels (no swaps — the port cannot disturb them).

## House conventions the next spec must honor

- Carried (I88–I100 digests): /bin/sh no `set -e`; NEVER nohup;
  builders never commit/stage; itemize-and-defend; sentinel echo +
  stdout_match; two-arm `"<ID>_OK arm=absent|delivered"`; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t101*` this era);
  untracked-scratch exemption `^t[0-9]`; 64-char shas diff-checked
  never re-typed (a spec-time catch THIS session: an unmeasured
  commands.rb sha was typed from memory, caught + re-measured
  pre-freeze); gate-extraction regexes target the LAST ```gates
  fence; lane-branch scope globs SUFFIX-TOLERANT
  (`lane/*session-succession*`); the absent arm RUNS the defect
  shape; grep literals match the embedded probe's print vocabulary;
  small run-count greps anchored `^ *N runs, ` (zero-or-more spaces —
  a literal leading-space assumption cost one re-run this session).
- NEW this session: (1) a two-arm probe whose DELIVERED-arm
  expectations include EXACT `Array#inspect` bytes
  (`OWNER_SET=["<B>", "<A>"]`) — predictable, but only because the
  ids are spec-chosen literals; (2) a family gate holding RUNS-ONLY
  literals for an EDITED test file (assertions may grow by a declared
  edit — pinning both would pre-commit the builder's assertion
  count); (3) the prompt scratch must NOT carry trailing scaffold
  headings (`## Builder Report`) — this session's scratch did and the
  arch file now renders a harmless duplicate heading inside the
  Builder Prompt section (instructions-only; left as-is rather than
  re-freezing for cosmetics).

## Decisions taken (one-line reasons)

- D1 registry = Manager instance state, bounds 8/64/64 verbatim: pi's
  globalThis exists because pi re-instantiates extensions per session;
  tart's ONE Manager per process IS the host — and per-instance state
  keeps test Managers isolated.
- D2 lazy detection at the consult: the replacement events live in
  bin/tart (outside the touch set); every ownership/stamping decision
  consults the same seam, so the chain is recorded before any
  decision that depends on it; recorder ids are never revisited
  in-process (strictly monotonic), so pi's revisit laws port as
  dead-safe public API.
- D3 the un-collapse (stamp follows the live recorder): pi parity —
  the successor stamps its OWN id; the collapsed stamp mislabels the
  successor's runs foreign-to-every-future-session; the stamping
  mechanism is untouched (I99 S1/D1 hold).
- D4 keep-work surface = `/leave-work` registered command (exact
  match) via the existing I47 seam: the one real operator surface
  inside the touch set; pi's switch-away PROMPT needs TUI modal
  machinery beyond it; the mark applies to the current session and is
  spent at the replacement consult (pi's release-at-shutdown,
  equivalent for tart's reachable paths); the command prints nothing
  (no output callable at register without touching bin/tart —
  residual).
- D5 the prune (pi's tracker law) at the replacement record + the
  channel pending drop + the deadline ladder stands: the owner set
  changes only at replacement; pruned asks stay on disk unowned
  (pi's torn-down-instance posture); the spawn-time timeout is the
  child's own contract, not a successor action.
- D6 the channel guard accepts String (scalar contract, I99 pin-7
  byte-held) OR an include?-answering collection (the register
  threading), consult rescue→false: one kwarg, no signature change;
  the rescue is the I100 L1 discipline (a raising consult must not
  spin the poll loop).

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D1 (the registry seat + verbatim bounds).
2. OQ 2 — ratify D2 (lazy detection; the monotonic-recorder
   equivalence; the per-consult resolution cost).
3. OQ 3 — ratify D3 (the un-collapse + the I99 pin-2 declared edit).
4. OQ 4 — ratify D4 (the /leave-work surface; the silent feedback
   trade; the spent-mark release).
5. OQ 5 — ratify D5 (the prune; the channel pending drop; the
   deadline ladder surviving the prune; the marks staying row-less).
6. OQ 6 — ratify D6 (String-or-collection; the strictly-safer
   rescue-false delta on the scalar path).
7. Watch: the probe's `KEEP_OWNER_SET` expects successor-ONLY after
   the keep leg — if the builder's prune also drops the boot-window
   id or records differently, the gate will say so (that is its job);
   the ownership file's assertion-count growth is unpinned by design.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I101-session-succession/prompt-core.md`** (no `###`
  heading; NOTE it ends with a `## Builder Report` instruction block —
  the cosmetic duplicate-heading note above); recorded into the arch
  file Builder Prompt section via `architect section
  session-succession prompt --append --lane core --from …` (commit
  `bd88e05a` = the freeze SHA; the CLI prepends the `### core`
  heading). The driver copies it to
  `build/I101-session-succession-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t101-spec/{grounds, specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  bytes at `bd88e05a` are the contract).
- Spec-time probes (reference only, outside the repo):
  `/tmp/t101-probe.rb`; pre-verified gate bodies + the extractor at
  `/tmp/t101-gates/`.
