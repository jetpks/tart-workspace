# Spec digest — I100 supervisor-ask-delivery (2026-11-15T22:59Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `supervisor-ask-delivery` (ordinal 100), arch file
  `architecture/I100-supervisor-ask-delivery.md`, freeze SHA
  **`5d307914b71edd50b8c74582c4de761cebd4a447`** (the prompt commit —
  the last contract-touching; freeze-record commit `cb85062` "I100:
  record freeze sha"). Plan:
  `notes/plan-20261115T221939Z-supervisor-ask-and-succession.md`
  ENTRY 1 of 2 (ENTRY 2 = `session-succession`, bases on ENTRY 1's
  integrated tip). ONE lane `core`, repo **tart**.
- **Base:** repos/tart @ **`8a9d1e192caa37ec6c5f1c5bd3a85d321d530676`**
  = origin/main (PR #24 merged — I97+I98+I99 landed). The space
  checkout SITS on `project/schema-seam-parity` at `bebb220` — the
  direct parent of the merge commit, **tree-identical to 8a9d1e1**
  (`git diff bebb220 8a9d1e1` empty; verified this session); tolerated
  residue = the standing Gemfile.lock self-checksum heal
  (tart 0.2.0→0.2.2 + bundler checksum lines) + nothing else.
- Touch set (frozen in the lanes block + scope gate): production
  `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/manager.rb`,
  `lib/tart/subagents.rb`, `lib/tart/tools/contact_supervisor.rb`,
  `lib/tart/render/subagent_box.rb` (the D3 render leg ONLY);
  tests — NEW `test/supervisor_ask_delivery_test.rb` (exactly 10
  pins), NO existing test file edited.
- Rehearsal stamp: `build/rehearse/I100-supervisor-ask-delivery-
  20261115T155157.740520.md` — **6 GREEN / 0 RED / 0 BROKEN** (suite
  1601 at base, pins absent-arm, valve-probe absent-arm — THE DEFECT
  SHAPE RUNS INSIDE THE GATE: `VALVE_REPLY_MS=none` +
  `PENDING_REGISTERED=true` + `QUEUED_SURFACED=true` +
  `CHILD_STILL_BLOCKED=true` + `TEARDOWN_CLEAN=true`; intercom-family,
  scope branch=project/schema-seam-parity, stays-intact). Static-
  analyzer notes ("no path operand", "unsupported flag(s): v") are the
  known informational limits (I91–I99 precedent). All 6 gate bodies
  pre-verified cold BEFORE `architect rehearse` (the I95/I96 law):
  extracted via `/tmp/t100-gates/extract.py`, `sh -n`, then run at
  repos/tart — all GREEN.

## Spec-time measurements (this session, at the tree of 8a9d1e1)

- Suite cold: **1601 runs / 11456 assertions / 0F / 0E / 5S**, wall
  ~3.5 min. Lane literal by construction: **1611** (+ exactly the 10
  declared pins).
- Standalone at base: subagents_intercom **28/269**, subagent_box
  **30/128**, subagents **39/323**, subagents_health **11/104**,
  subagents_session_ownership **8/113**, subagents_wake_wiring
  **6/147**, architect_loop **26/455**, subagents_e2e **12/246** (all
  0F/0E/0S) — the intercom-family gate's frozen literals.
- **THE DEFECT, probe-measured at base** (`/tmp/t100-probe.rb` — kept;
  the gate embeds its own copy): through the PRODUCTION
  `Subagents.register` path, a real foreground `bin/tart -p` child
  over MockLLMServer asks `T100-FOREGROUND-ASK` →
  `VALVE_REPLY_MS=none` (4s watch = 16 poll ticks),
  `PENDING_REGISTERED=true`, `QUEUED_SURFACED=true` (queue-only —
  hooks.rb:115), `CHILD_STILL_BLOCKED=true` (would ride 600_000ms),
  `CHILD_TIMEOUT_ERROR=false`, `TEARDOWN_CLEAN=true` (direct pgroup
  KILL unblocks wait_for_exit; `manager.stop` on a foreground run was
  avoided — double-settle question untested).
- **Oracle read: pi-subagents 0.88.1** (package.json re-verified this
  session). Working cites: the valve `native-supervisor-channel.js`
  :809-826 (auto-reply `{message: "", error: …}`, seenFiles.add AFTER
  a successful write, resolved+cleanup, continue — never registered,
  never surfaced; write failure → retry next poll); the child error
  law :117-118 (`if (typeof parsed.error === "string") throw new
  Error(parsed.error)` — INSIDE waitForReply, after the shape checks);
  `markForegroundSupervisorAttention` :389-403 (activityState
  needs_attention, currentTool contact_supervisor, lastActivityAt =
  request.createdAt; called :839/:877 in the REGISTER arm ONLY — pi's
  valve arm never marks; tart's marks-on-valve is the owner-ruled
  delta); `clearForegroundSupervisorAttention` :401-417 (skip while
  another expectsReply pends for the run; only while status
  "detached"), called :619 (parent-tool reply arm);
  `blockingWorkflowChildren` populate/clear
  `runs/foreground/subagent-executor.js` :6322-6323 / :6454-6455 (in
  the awaiting workflow's finally); widget vocabulary
  `tui/fleet-status.js:84-85` + `tui/fleet.js:485-486` (`tool
  ${currentTool}`).
- Whole-file shas at base (shasum -a 256, the stays-intact table;
  64-char in the gate): safe_execute `433cd797…839ec`, schemas/tools
  `9102b439…ad47`, agent/chat `b251f05d…cd09`, agent/session
  `bb2c4b71…b1e0`, agent/loop `54bb06cd…ecec`, hooks
  `6fbf8b54…8553`, tools/subagent `a86953ff…670f`, render/chat
  `92b442fd…90d9`; tests: intercom `df7761f9…a3b0`, box
  `43179d90…c56d`, subagents `6b1cca79…3b62`, health
  `1d8d344a…59ba`, ownership `30a0c0cb…a6b6`, wake `c603fda9…37ed`,
  e2e `729b2a91…7130`, architect_loop `e87b512e…adb0d`,
  safe_execute_binding `0db66450…7357`, schema_seam `9b610fc0…9383`,
  tool_result_persistence `0ea6ec5a…e6f8`. NOTE: render/subagent_box.rb
  is EDITABLE this iteration (sha `b386e5fa…d80e` at base, recorded
  for the diff review, NOT in the frozen table).
- Key seam facts for the builder/judge: the foreground record law —
  `spawn_run(async: false)` appends the record to `@runs`
  (manager.rb:264) then blocks in `wait_for_exit` (:632) until the
  exit-pipe EOF + `settle_run`; **so `async:false`+`:running` in @runs
  IS pi's blockingWorkflowChildren membership, exactly for the awaited
  window** (no separate set needed; interrupts settle the record
  stopped in wait_for_exit's rescue). `@seen` is poll-thread-only
  state (safe to reposition mark_seen after the valve decision).
  `box_snapshot` (:1172-1186) already computes `attention` from
  channel pending — the marks ride the same consult. `render/chat.rb`
  `subagent_box_rows` (:1875) passes rows straight to
  `SubagentBox.render` — a new row key needs ZERO chat.rb changes
  (re-verified). The channel's `run_terminal?` (:358) is the ready
  disk probe for the marks' clear. The child tool's `read_reply`
  requires `message` String ("" passes) and IGNORES `error` today —
  the valve is INERT without the L5 raise leg.
- The `contact_supervisor` child tool in tests: `PI_SUPERVISOR_CHANNEL`
  + `PI_SUBAGENTS_AGENT` env (identity "pi"); the closed child-env
  pick list does NOT carry `PI_INTERCOM_ASK_TIMEOUT_MS` (D4 — a real
  child always rides the 600s default; the bounded probe kills the
  pgroup instead).

## Verification commands actually used (exact, tested this session)

- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`.
- Probe runner: `bundle exec ruby -Itest /tmp/t100-probe.rb` from
  repos/tart (repo-relative requires `test_helper` +
  `support/mock_llm_server`; minitest autorun exits 0; the puts lines
  are the evidence). The valve-probe gate EMBEDS its own copy via
  `<<'RUBY'` heredoc (terminator column 0 after the 4-space dedent).
- Gate-block pre-verification (the I95/I96 law): `/tmp/t100-gates/
  extract.py` (rfind the LAST ```gates fence; regex `- id:` blocks;
  dedent `cmd: |-` by 4), `sh -n` each, then `sh <gate>.sh` cold at
  repos/tart BEFORE `architect rehearse`.
- Sections: `architect section supervisor-ask-delivery
  grounds|specification|acceptance-criteria --from tmp/t100-spec/<file>
  -m "…"`; prompt `architect section supervisor-ask-delivery prompt
  --append --lane core --from build/I100-supervisor-ask-delivery/
  prompt-core.md -m "…"` (scratch carries NO `###` heading; the CLI
  prepends `### core`).
- Rehearse/freeze: `architect rehearse supervisor-ask-delivery
  --color never` (6/6 GREEN), `architect freeze
  supervisor-ask-delivery --color never` (ec=0 on the fresh stamp; no
  --skip-rehearse).
- NOTE: `BUNDLE_GEMFILE` may be exported in the driving shell (the
  standing leak) — run the CLI as `env -u BUNDLE_GEMFILE architect …`.

## Repo seams this iteration touches or discovered

- `lib/tart/subagents/supervisor.rb` — `BLOCKED_PARENT_ERROR` (D1
  bytes), the `foreground_awaited:` kwarg (L1), the valve arm +
  mark_seen repositioning in `scan_requests` (L2), the marks registry
  + its sweep (L3).
- `lib/tart/subagents/manager.rb` — `foreground_run_awaited?` (L1),
  the `box_snapshot` attention_tool fact (L4).
- `lib/tart/subagents.rb` — `register` threads the predicate (internal;
  the public signature is unchanged; both production sites
  bin/tart:310/:457 route through it).
- `lib/tart/tools/contact_supervisor.rb` — the L5 error-key raise.
- `lib/tart/render/subagent_box.rb` — the D3 tool-prefix leg in
  job_activity/step_activity (stable_key UNCHANGED — the tool fact
  never flips independently of attention).
- Discovered: `manager.stop` on a FOREGROUND run is an untested
  double-settle shape (stop's ladder + wait_for_exit's settle) — the
  probe works around it with a direct pgroup kill; NOT a defect
  finding, just unproven ground. The child env drops
  `<IDENTITY>_INTERCOM_ASK_TIMEOUT_MS` (pi passes the full parent env)
  — the D4 fidelity gap, owner-routable.

## House conventions the next spec must honor

- Carried (I88–I99 digests): /bin/sh no `set -e`; NEVER nohup; builders
  never commit/stage; itemize-and-defend; sentinel echo +
  stdout_match; two-arm `"<ID>_OK arm=absent|delivered"`; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t100*` this era);
  untracked-scratch exemption `^t[0-9]`; 64-char shas diff-checked
  never re-typed; Gemfile.lock exemption OFF lane branches;
  gate-extraction regexes target the LAST ```gates fence; lane-branch
  scope globs SUFFIX-TOLERANT; the absent arm RUNS the defect shape;
  grep literals match the embedded probe's print vocabulary (the I99
  frozen-fence lesson); small run-count greps anchored `^ *N runs, `.
- NEW this session: (1) a two-arm gate whose delivered-arm numeric
  bound (`VALVE_REPLY_MS ≤ 2000`) is extracted with
  `sed -n 's/^VALVE_REPLY_MS=//p` + `[ "$ms" -le 2000 ]` — if/fi
  statements only, never case-in-`$()`; (2) best-effort observation
  prints (`MARK_OBSERVED`/`MARK_TOOL_OBSERVED`) are printed by the
  probe but NOT gated — the deterministic proof lives in unit pins
  (the I87 no-timing-bet law, now explicit for snapshot polling);
  (3) a live-round-trip pin over a FOREGROUND spawn runs the spawn on
  a plain background Thread (no reactor needed — `wait_for_exit`'s
  cancellation checks are thread-context-free, proven by the existing
  box tests' `spawn_run(async: false)`).

## Decisions taken (one-line reasons)

- D1 valve message ADAPTED ("foreground subagent call" / "Relaunch the
  subagent with async: true"): "workflow" is pi-only machinery
  vocabulary; "foreground" is tart's own name for the async:false
  shape; the middle sentence stays pi-verbatim; the payload keeps
  pi's exact key shape (message "" + error, additive-last).
- D2 mark clears at RUN-TERMINAL (swept by the channel's disk probe),
  not at ask-resolution: clearing at the valve write would erase the
  mark inside one poll tick before any human frame — the owner's
  stated purpose is post-hoc visibility; pi's pending-skip holds BY
  CONSTRUCTION (run-scoped mark, clears only where nothing can pend);
  pi's reply-path clear arm not ported (dead code in tart — valve
  asks are never pending).
- D3 subagent_box.rb takes ONE additive leg (`tool <name> · <label>`
  prefix when attention_tool present): the Manager carries the FACTS
  but text composition lives only in the render — no Manager fact can
  surface bytes the render never reads; chat.rb zero changes; absent
  fact → byte-identical (the I79 nil-tolerance law).
- D4 the child-env ask-timeout key stays dropped: the cure makes the
  deadline unreachable for the shape; the closed pick list grows only
  with owner-ruled law; the bounded probe needs no env surgery.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D1 (the adapted valve bytes vs verbatim).
2. OQ 2 — ratify D2 (the run-terminal clear law + the by-construction
   pending-skip; the unported reply-arm clear).
3. OQ 3 — ratify D3 (the render touch + the composed bytes + the
   unchanged stable_key).
4. OQ 4 — ratify L2's mark_seen repositioning (behavior-neutral claim:
   single-threaded poll iteration, no yield between parse and action).
5. OQ 5 — ratify D4 (the child-env gap stays; the probe's pgroup-kill
   teardown over `manager.stop` on foreground runs).
6. Watch: the valve-probe delivered arm's 2000ms bound is generous
   (measured expectation ~250-500ms = one poll tick + write); a
   builder Concern about scan-order repositioning deserves the
   I99-frozen-fence class of scrutiny (grep literals vs probe
   vocabulary).

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I100-supervisor-ask-delivery/prompt-core.md`** (no `###`
  heading); recorded into the arch file Builder Prompt section via
  `architect section supervisor-ask-delivery prompt --append --lane
  core --from …` (commit `5d30791` = the freeze SHA; the CLI prepends
  the `### core` heading). The driver copies it to
  `build/I100-supervisor-ask-delivery-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t100-spec/{grounds, specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  bytes at `5d30791` are the contract).
- Spec-time probes (reference only, outside the repo):
  `/tmp/t100-probe.rb`; pre-verified gate bodies + the extractor at
  `/tmp/t100-gates/`.
