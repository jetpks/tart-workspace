# Spec digest — I117 grep-resume-restore FROZEN (2026-11-23T06:26Z)

Facts for the judge / the driver / the next spec. No narrative. (pi-1.6-repin plan
`notes/plan-20261123T030434Z-pi-1.6-repin.md` ENTRY 4 — the FINAL entry, ordinal 117;
the previous digest is `notes/spec-digest-20261123T050812Z-print-summary-semantics.md`
(I116), whose conventions are ALL carried forward binding, as are I113–I115's.)

## The frozen iteration

- Iteration `grep-resume-restore` (ordinal 117), arch file
  `architecture/I117-grep-resume-restore.md`. **Freeze SHA (space.yaml):**
  **`4313ed6b11b4053c5ac6f593e8496099347f6fec`** (the prompt-recording commit,
  auto-labeled "I117: dispatched"; the sha-recording commit is `3d0e676`). ONE lane
  `core` (repo tart, 8-path touch set: `lib/tart/tools/grep.rb`,
  `lib/tart/agent/session.rb`, `lib/tart/settings.rb`, `bin/tart`,
  `test/tools_test.rb`, `test/session_test.rb`, `test/settings_test.rb`,
  `CHANGELOG.md`). The lane worktree is ALREADY cut: `build/I117-grep-resume-restore-core/wt`
  @ `438fa57` on branch `lane/I117-grep-resume-restore-core` (materialized with the
  freeze/verify flow's lane metadata; `--base` unnecessary at dispatch — the
  provision cut at `438fa57` is the intended base).
- Operative rehearsal stamp (all eight gates cold at base `repos/tart @ 438fa57`,
  canonical seat): **`build/rehearse/I117-grep-resume-restore-20261122T232017.252701.md`**
  = **3 GREEN / 5 RED** — GREEN exactly on the three standing guards
  (`oracle-pins`, `wire-golden` FULL — all four legs incl. `SESSION_GOLDEN_OK`,
  `battery-sweep` 13/13); RED exactly on the five declared-RED gates, each with the
  clean discriminating line quoted in the arch file's rehearsal declaration
  (`grep-context` "context block bytes moved: \"cherry.rb:2: (unable to read
  file)\""; `resume-restore` "boot b1: settle timed out" — the print-mode-only abort
  kills the boot; `loadout-record` the append_tool_loadout NoMethodError;
  `suite-par` "declared def … missing"; `core-scope` "def count is 24 (want 28 …)").
  The stamp's analyzer lines are the standing advisory-noise class (I108–I116).
- The recorded ```gates fence round-trips byte-identically against ALL EIGHT source
  gate files (`/tmp/t117/gates117/*.cmd`, assembled + round-trip-proven by script);
  the recorded ```lanes fence parses with the 8 touch paths; the recorded `### core`
  prompt subsection is byte-identical to its scratch (333/333 lines).
- The session's provenance: this spec RESUMED a credit-limit-dead prior session
  (scaffold-only commit `695be1a`, no sections). The dead session's uncommitted
  #9276 scratch in `build/t117probe` was reviewed line-by-line, ADOPTED with fixes,
  and carried to the delivered-arm verification; the probe branch `probe/t117`
  (scratch commit `cd7379b` = `438fa57` + the full delivery) STAYS as the
  pre-verification record for the judge to diff against — tear it down after
  integration.

## The contract (one paragraph)

The ENTRY-4 ports closing the eleven-item ledger: **#9276** grep context from rg's
own `context` events (grep.rb: `--context N` when context > 0, match AND context
events consumed, `format_block`/`file_lines` DELETED — the matched-file-read OOM
exposure dead, the 50KB byte-cap store gate counting-not-storing, the match-limit
notice waiting for proof of one more match with the trailing-context window shown,
`decode_rg_text` for rg's base64 bytes arm; output bytes byte-identical for the
standing fixtures; DESCRIPTION/PARAMETERS_SCHEMA untouched) and **#10785** resume
tool-restore (session.rb: the system-message `toolsAdded`/`toolsRemoved` tool-delta
entry + the replay law + the context-projection system skip + the non-conversation
persist arm; settings.rb: `parse_tool_selection` with pi's getToolListError
literals + `resolve_session_tool_names`; bin/tart: `--tools` legal in both modes,
the per-session effective-loadout resolution, the fast-path/union-build Hash slice
in effective order, the prompt rebuild, and the DELTA record vs the replayed
state). The gem (0.10.0), print mode end to end, and the compaction trigger
arithmetic are FENCED. Mapped-surface tally 2 → 0 standalone — the ledger RETIRED;
**the pi-1.6-repin plan CLOSES on this entry's verdict** (its own letter: the
final entry; judge's CONTINUE = closure, KILL = reopen).

## MATERIAL facts recorded (the judge must know)

- **Membership want = 1754** = base 1741 + the 10 declared new defs (4 tools_test, 4
  session_test, 2 settings_test — named in the gate) + **3 RESURRECTED defs**: the
  I47 custom_message pins sat below a stray `private` barrier since I47 — minitest
  runs only PUBLIC test methods, so they were silently dead (35 defs on disk, 32
  running; the I105 silently-dead-tests class, SECOND instance). They were also
  unrunnable as authored (OpenStruct left Ruby 4.0's default gems) with one latent
  mis-shaped assertion; all three now run and pass on a FakeMsg Struct.
- **Two real defects the delivered-arm pre-verification caught** (the I115
  discipline — both fixed + pinned): (a) `resolve_session_tool_names`'s
  `recorded || default_tools` — an EMPTY recorded loadout is TRUTHY in Ruby →
  fresh boots carried NO tools key and rendered `(none)` in `<tools>` (the
  0-vs-nil cap cousin); the guard now tests EMPTINESS, pinned on `recorded: []`;
  (b) `session_tools_for`'s rebuild arm returned an Array where the Loop expects a
  name=>tool Hash (NoMethodError `.values` at first live boot).
- **The re-seat class is EXACTLY two pins**: `test_null_and_missing_content_tolerated_on_load`
  (its system arm now projects to NOTHING — pi's resolveTranscript law; the
  user/assistant tolerance arms byte-held) and the resurrected
  `test_custom_message_replays_as_a_user_role_context_message`'s latent assertion.
  Everything else byte-held: grep_deadline_test 8/8, print/e2e legs (print fenced),
  agent_loop_test/print_test (frozen neighbors), the wire/session goldens.
- **Delivered-arm pre-verification (before the freeze)**: the probe worktree ran the
  full suite **1754/0F/0E/5S wall 39.5–41.8 s**, all five declared-RED gates GREEN,
  the four-boot LIVE restore probe (`[read,bash]` → `+find` → `[read,find]` → bare
  `--resume` — wire tools + recorded loadouts converged), wire-golden TOOLS
  `af3bf2d7…`/params `d4cc39c6…`/`SESSION_GOLDEN_OK` exact + BODY seat-swap-proven
  `d7bb1b19…` EXACT (the I105-F9 `<cwd>` class, one occurrence), battery 12/13 at
  the probe seat with s16 the recorded seat-path-length red **re-proven CLEAN at a
  canonical-length seat** (`build/wt17`, same 10-char prefix depth as repos/tart:
  s16 `ec=0 candidates=[]` — the seat, never the arm; the wt17 worktree was torn
  down after the proof).
- **The gate-authoring sha hazard struck AGAIN** (the I108 F-2 class): one
  hand-typed neighbor sha dropped a hex digit; caught by the probe-arm run and
  REGENERATED mechanically (`git show 438fa57:<path> | shasum -a 256`). The
  15-neighbor table in `core-scope` is mechanically derived.
- **Ad-hoc gate-run harness hazard (recorded for every future session)**: a
  home-grown gate runner that does NOT de-indent the yaml `cmd: |` block by its base
  column makes heredoc terminators UNRECOGNIZED — the heredoc swallows the rest of
  the script and the gate can exit 0 VACUOUSLY (it struck this session: an early
  wire-golden "pass" had silently skipped the session-golden leg). The CLI's own
  runner de-indents correctly; ad-hoc verification must mimic it
  (`sed 's/^    //'` on the col-4 body) — and always confirm the gate's final
  SENTINEL line appeared, never just the exit code.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT — the
  socket is LOAD-BEARING for every signed commit (a commit without it HANGS; struck
  once this session).
- CLI sequence (exact): (resumed session — the scaffold existed at `695be1a`) →
  `architect section grep-resume-restore grounds --from /tmp/t117/grounds.md` →
  `… specification --from /tmp/t117/SPEC-body.md` → `… acceptance-criteria --from
  /tmp/t117/AC-body.md` (the fence assembled from the eight cold-verified gate
  sources `/tmp/t117/gates117/*.cmd`, round-trip-proven gates=8) → prompt built BY
  SCRIPT (`/tmp/t117/build-prompt.rb`: fresh lane header + the frozen Specification
  extracted verbatim, headings downshifted one) to `/tmp/t117/prompt-core.md`, copied
  cmp-verified (sha `01788bd2a21990fc83937bd397cab14fabe1a6b95e02058bab2d72c88e158069`)
  to `build/I117-grep-resume-restore-core/prompt.md`, recorded via `prompt --append
  --lane core --from build/I117-grep-resume-restore-core/prompt.md` (commit
  `4313ed6`, the freeze SHA) → `architect rehearse grep-resume-restore --color
  never` (3G/5R) → `architect freeze grep-resume-restore` (sha-recording `3d0e676`).
  `architect verify grep-resume-restore` at post-freeze: (a) PASS, (b) PASS,
  (d) PASS, (c) FAIL = the expected pre-dispatch state.
- The tart suite prefix: unchanged from I116 (`P=`/`U=` scrubs + `env $U -u
  BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake
  test:par`; cache dir `t117cache/`, era-swapped from t116).
- The three new gate probes: `grep-context` (hermetic, `File.stub :read` raiser via
  `require "minitest/mock"` — needs `-Itest`), `loadout-record` (hermetic, `-Ilib`
  only), `resume-restore` (tmux + the suite's MockLLMServer, `-Ilib -Itest`, staged
  `env -i` pane env, quiet-window settle, typed-line-verified-before-Enter,
  `request_count` polls, pid-tree KILL teardown; the probe's runtime is ~1–2 min).
- The hostile-large-file pin writes 3×8MiB lines (~24MiB) per suite run — accepted
  (mktmpdir teardown; ~1 s).
- The v1.6.0 sources: `build/pi-oracle-v1.6.0/packages/coding-agent/src/core/tools/grep.ts`
  (:70-76 decodeRgText, :168, :172-190, :231), `core/agent-session.ts`
  (:284-293, :562, :1600-1640, :1907-1948), `packages/ai/src/utils/transcript.ts`
  (:10-30, :58-66), `packages/agent/src/agent-loop.ts` (declareToolChanges),
  `packages/coding-agent/src/core/sdk.ts` (:280-291), `core/settings-manager.ts`
  (:88-118). NEVER edit the worktree.

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart): `lib/tart/tools/grep.rb` (the event rewrite —
  run_rg consumes match+context events, push_line/store-gate/proof machinery,
  decode_rg_text; format_block/file_lines DELETED), `lib/tart/agent/session.rb`
  (tool_loadout_entry + recorded_tool_decls/recorded_tools + the system-skip in
  entry_to_context_message + Recorder#append_tool_loadout; persist_custom_message
  renamed persist_non_conversation), `lib/tart/settings.rb`
  (parse_tool_selection + resolve_session_tool_names beside the existing
  apply_tool_modifiers), `bin/tart` (the interactive `--tools` wiring:
  parse_tool_selection at boot, the start_session effective-loadout resolution +
  session_tools_for + the per-session prompt rebuild + the delta record;
  build_tools/system_prompt gain `selected:`/`selected_tools:` overrides; the
  print-only abort list drops --tools), `test/tools_test.rb` (+4),
  `test/session_test.rb` (+4, the moved `private` barrier, FakeMsg),
  `test/settings_test.rb` (+2), `CHANGELOG.md`.
- Discovered — **`private` mid-test-class is a silent test-killer** (minitest runs
  only public test methods): session_test lost 3 I47-era pins to it; sweep other
  test files for the same class when def-count greps disagree with run counts.
- Discovered — **OpenStruct left Ruby 4.0's default gems**: any surviving OpenStruct
  test usage is dead code waiting; the FakeMsg Struct shape (`Struct.new(:role,
  :attrs)` + `def to_h = attrs`) is the in-repo replacement.
- Discovered — **`--tools` validation aborts cleanly at run()** now (pi's literals);
  previously a mixed list crashed with a backtrace in BOTH modes.
- Discovered — the e2e print legs stage identity pi + `PI_*` env keys via
  unsetenv_others (`test/e2e_session_test.rb:264-278` — the reusable recipe the
  restore probe mirrors); the rig's staged pane env shape at
  `gems/tui-split-rig/lib/tui_split_rig/runner.rb:620-660`.
- Untouched: repos/pi, repos/fast-llm, pi-extensions, RatatuiRuby, the promoted
  oracle worktree; NOTHING pushed. The `probe/t117` branch is LOCAL scratch
  (judge-diffable; tear down post-integration).

## House conventions the next spec must honor (deltas; the I113–I116 lists carry)

- The normalized wire-golden digester is standing (`<ORACLE_PKG>` + `d7bb1b19…`);
  the non-canonical-seat `<cwd>` red is the recorded seat-swap adjudication class;
  a lane-seat s16 battery red is the recorded seat-path-length class — re-prove at
  canonical length, never amend the frozen gate.
- Gates are cwd-relative; the lane worktree is the tree under test. Ad-hoc gate
  verification MUST de-indent the cmd block AND assert the final sentinel, never
  just the exit code (the vacuous-heredoc hazard above).
- Delivered-arm pre-verification before the freeze stays mandatory (it caught TWO
  real defects this entry). Generate sha tables mechanically; never hand-type.
- Membership growth is declared EXACTLY (want = base + N named defs + the named
  resurrected); declared-RED gates each trace to a named new deliverable with a
  clean FAIL line quoted verbatim in the arch file's declaration.
- String-literal authoring hazards: `#{…}` inside regex literals in prompt-builder
  scripts needs escaping; heredoc terminators column-0 in source; SHORT out dirs;
  /bin/sh; parallel-only; assertion counts never pinned; `mktemp` templates end in
  X's (a suffix after XXXXXX fails on this BSD mktemp).
- The gem version sequence stays 0.10.0; the next bump needs the I115
  build+install+update mechanics.
- **THE PI-1.6-REPIN PLAN CLOSES ON THIS ENTRY'S VERDICT** — there is no next entry.
  The next spec belongs to a NEW owner plan; the eleven-item mapped-surface ledger
  is RETIRED (4 already-ported free + 7 closed by work). The standing residuals the
  owner prices: LaTeX (GATED), the backlog residue (CJK stop, image sniffing, the
  I112 D-0.1 height-cap gap), the named non-ported grep.ts rows (--no-config, the
  glob ./-strip + description, #11807's cwd spawn, the floor clamps), pi's `*`-pattern
  allowlist matching, the print-mode no-restore deviation (reopened on owner pain).

## Decisions taken (one-line reasons)

- D-adopt-scratch: the dead session's #9276 probe work was sound — reviewed and
  adopted rather than rewritten (line-by-line review; the decode arm + everything
  else authored fresh).
- D-one-lane: the plan's own ENTRY-4 letter (tart-only; gem + print fenced — no
  cross-repo dependency).
- D-record-deltas-not-snapshots: pi's transcript law is toolsAdded/toolsRemoved
  DELTAS replayed in order — a fork's record must carry the DIFFERENCE to the
  effective loadout or re-replay strands dropped tools (pi declareToolChanges).
- D-record-declarations: the entry records full tool DECLARATIONS (name/
  description/parameters — pi's toToolDeclaration) while the restore reads only
  the names (Registry rebuilds instances from config; MCP/hooks merge at build).
- D-fastpath-reuse: effective == boot_tools.keys reuses the boot-built loadout and
  prompt — default sessions stay byte-identical on the wire.
- D-print-fenced: pi's print mode restores too; tart's print stays the byte-held
  child harness (the I48 §5.2 contract) — recorded as the sanctioned deviation.
- D-resurrect: the `private` barrier cure is in-lane (the pins were intended public;
  the alternative — leaving judge-visible dead pins — violates the no-silent-drift
  discipline); declared + pinned.
- D-emptiness-guard: recorded [] is truthy — the resolution law tests emptiness
  (the measured zeroing defect; pinned).
- D-tally-close: the honest net 2 → 0 frozen in Grounds §5; the plan letter's
  closure condition is the verdict itself.

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the declared membership growth want=1754 + the 10 def names
   + the 3 resurrected names.
2. OQ-2 (frozen): ratify the resurrection (the moved barrier, the Struct rewrite,
   the one re-seated assertion) as the I105-class second instance, cured in-lane.
3. OQ-3 (frozen): ratify the session-format addition (pi's system tool-delta entry)
   + the context-projection system skip (no new wire surface).
4. OQ-4 (frozen): ratify the print-mode fence incl. the mixed-list clean-abort
   improvement (no existing caller moves).
5. OQ-5 (frozen): ratify the plan-CLOSURE arithmetic (the ledger RETIRED; the plan
   closes on the verdict).
6. Watch: if PR jetpks/tart#31 lands mid-entry, the lane re-specs on a fresh standing
   branch off landed main (the PR-#28 precedent) — a new spec, never an amendment.
7. Watch: the judge re-proves wire-golden at the canonical seat; at the lane seat
   the known red is solely the `<cwd>` pointer (one occurrence, seat-swap-proven)
   and the s16 battery red is the seat-path class (canonical-length re-prove).
8. Watch: the builder's report must quote the restore probe's four-boot sequence
   from ITS OWN lane run — the probe is the AC2 gate body; any flaky settle retries
   the typed-line-verified send (the I83 race is handled, not asserted away).

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`/tmp/t117/prompt-core.md`** (333
  lines: the lane header composed fresh — the one-lane intro, the deliverable
  paragraph, the 8-path may-touch list, the must-not list, the measured spec-time
  facts (delivered-arm suite 1754, the four-boot wire sequence, the goldens
  byte-held), the hazards (empty-Array truthiness, Hash-vs-Array, the I83
  input-arming race, captured_requests DRAINS, OpenStruct, the private-barrier
  defect, the sha hazard) + the standing laws — + the frozen Specification section
  extracted from the arch file verbatim by `/tmp/t117/build-prompt.rb` with headings
  downshifted one level), copied byte-identical (sha
  `01788bd2a21990fc83937bd397cab14fabe1a6b95e02058bab2d72c88e158069`, cmp-verified)
  to **`build/I117-grep-resume-restore-core/prompt.md`**, recorded via `architect
  section grep-resume-restore prompt --append --lane core --from
  build/I117-grep-resume-restore-core/prompt.md` (commit `4313ed6`, the freeze SHA).
  The recorded `### core` subsection re-extracted and byte-compared against the
  scratch: IDENTICAL (333/333 lines).
- Section scratch sources: `/tmp/t117/grounds.md`, `/tmp/t117/SPEC-body.md`
  (Specification + the ```lanes fence), `/tmp/t117/AC-prose.md` + the rehearsal
  declaration + the eight gate bodies at `/tmp/t117/gates117/*.cmd` (all cold-verified
  at BOTH arms this session: base `repos/tart @ 438fa57` — oracle-pins/wire-golden
  (FULL, all four legs)/battery-sweep GREEN; grep-context/resume-restore/
  loadout-record/suite-par/core-scope declared-RED with clean lines; delivered-arm
  probe `build/t117probe` — all eight GREEN (wire-golden's BODY red solely the
  `<cwd>` seat pointer, seat-swap-proven `d7bb1b19…`; battery 12/13 at the lane
  seat, s16 re-proven clean at a canonical-length seat)) → assembled into
  `/tmp/t117/AC-body.md` (the fence round-trip-proven gates=8/8).
- Post-landing: the driver dispatches lane `core` as a TART SUBAGENT
  (effort HIGH; the standing builder routing) into the ALREADY-CUT worktree
  `build/I117-grep-resume-restore-core/wt` (base `438fa57`), judges +
  integrates `--into project/ratatui-event-fd-seam` (NO PUSH — the owner lands PRs
  #1/#31). On the judge's CONTINUE the pi-1.6-repin plan is CLOSED. The judge may
  diff the lane against the scratch branch `probe/t117` (`cd7379b`, LOCAL, in
  `build/t117probe`) — the pre-verified delivered arm; tear both down
  post-integration with the lane worktree.
