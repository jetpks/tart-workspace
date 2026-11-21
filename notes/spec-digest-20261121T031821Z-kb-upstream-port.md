# Spec digest — I102 kb-upstream-port (2026-11-21T03:18Z)

Facts for the judge / the driver / the next spec. No narrative. (Replacement
architect-spec session: the predecessor timed out mid-run with the sections
still in scratch; this session audited, corrected, finished, froze.)

## The frozen iteration

- Iteration: `kb-upstream-port` (ordinal 102), arch file
  `architecture/I102-kb-upstream-port.md`, freeze SHA
  **`140c6d767f02fb5eb63f96c0aca9e53b2727d202`** (the acceptance-criteria
  commit; freeze-record commit `fb8cb5f`; prompt append `1c61cb0`;
  integration-branch normalization `601b482`). Plan:
  `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` (rev4
  `256462a`; ENTRY 1 of 6 — ENTRYs 2–5 + 6 remain). ONE lane `core`,
  repo **tart**.
- **Base:** repos/tart @ **`3e3b8a25c8cafb502b1603ce1310058cfd733b66`**
  = main (ruby 4.0.10 pin, post-PR-#26 which carried I97–I101). NO PUSH.
  Integration branch `project/kb-upstream-port` (set in the lane record,
  space commit `601b482`, the I93/I67 pre-dispatch precedent — provisioning
  leaves it nil). The freeze MATERIALIZED the lane worktree:
  `build/I102-kb-upstream-port-core/wt` @ base on branch
  `lane/I102-kb-upstream-port-core` (worktree list verified).
- Touch set (frozen in lanes + scope gate): production
  `lib/tart/tools/{read,support/mime,grep,safe_execute,edit}.rb`; tests —
  NEW `test/{mime_guard,grep_deadline,null_compaction}_test.rb` (exactly
  6/7/13 pins) + EDIT `test/safe_execute_binding_test.rb` (+1; 7→8 runs)
  + EDIT `test/edit_fold_test.rb` (+2; 13→15 runs); `CHANGELOG.md` (fresh
  `## Unreleased`, no graph mention). NOTHING else.
- Rehearsal stamp: `build/rehearse/I102-kb-upstream-port-20261120T201112.143354.md`
  — **7 GREEN / 0 RED / 0 BROKEN** (the I101 two-arm absent-green shape:
  every deliverable gate RUNS the measured defect shape at base and greens
  on it; suite 1621/0F/0E/5S under the PATH contract). Static-analyzer
  notes ("no path operand", "unsupported flag(s): v") are the known
  informational limits (I91–I101 precedent). All 7 gate bodies
  pre-verified cold BEFORE `architect rehearse` (the I95/I96 law):
  extracted via `/tmp/t102-gates/extract.py`, `sh -n`, then run at
  repos/tart — 7/7 GREEN (suite attempt=1).

## THE DISCOVERY THIS SESSION: the base order-flake (D9) — root-caused, measured, gate-lawed

- The cold suite at base (PATH contract HELD) intermittently reds with
  EXACTLY 2 errors, both `Tart::ModelsListingTest` `in_surface` tests,
  `NoMethodError: undefined method 'async' for ListingIdleKernel` at
  `render/chat.rb` `#arm_box_ticks`. **Measured 2 red / 5 cold runs**
  (~4m10s wall each), DETERMINISTIC under seed replay: seed 41358 red
  (×2), 52247/51747 green (×2 each). The predecessor's Grounds draft
  MISDIAGNOSED this as "the I101-transient-contention family" — corrected
  in the frozen Grounds.
- Mechanism (probe-traced with an out-of-tree `Subagents.current_manager=`
  tracer shim — `/tmp/t102-trace.rb`, run via the rake loader with
  `ruby -Itest -Ilib -r SHIM <rake/rake_test_loader.rb> <files>
  --seed=N`; 118 assignment events captured): **minitest 6.1.0 shuffles
  CLASS run order per seed** (session_succession_test observed running
  FIRST). `Subagents.register` (`lib/tart/subagents.rb:273`) sets the
  PROCESS-GLOBAL `current_manager`. `test/session_succession_test.rb`
  (the I101 landing, via PR #26) registers at :305/:321 and its teardown
  (:33-46) shuts the manager down but NEVER NILS the slot — the exact
  failure class `test/subagents_test.rb`'s teardown comment names
  ("without this reset a leaked manager arms the Chat box ticks in
  whichever test class runs next — order-dependent"; that file nils it
  at :37; child_encoding_test at :42 does too). A shuffle running a
  registering class before `models_listing_test` leaks a dead manager
  into `ListingIdleKernel` (no `async`) → the 2E.
- NOT fixable in this iteration: the file is outside the frozen touch set
  (scope gate) and outside the plan's bring/adapt lists. The ONE-LINE
  owner-routed fix: add the `subagents_test.rb:37` reset idiom
  (`Subagents.current_manager = nil`) to `session_succession_test.rb`'s
  teardown — at the owner's next landing (or a future spec's touch set).
- **D9 (frozen in AC6 + the suite gate):** the suite gate retries a
  fresh shuffle (≤4 attempts) ONLY when EVERY failure/error in the
  attempt is exactly that class (name lines match `^Tart::ModelsListingTest#`
  AND the `undefined method 'async'` message count covers them); ANY
  other red fails IMMEDIATELY, no retry. Branch-logic dry-verified on
  three real saved logs: the pure 2E red → retryable; the MIXED red
  (mise e2e 1F + 2 order-fluke errors, `/tmp/t102-suite-base.log`) →
  fatal immediately (the retry cannot mask e2e or anything else); a
  green log → the ec=0 exit branch. The exemption cannot mask the lane
  (the touch set touches neither the slot, that file, nor
  models_listing). Until the owner lands the teardown fix, EVERY
  suite-bearing gate on this tree should carry this law.

## The inherited open question resolved (GATE_EC=124)

- The predecessor's `GATE_EC=124` was its own manual `timeout` wrapper
  around the suite pre-verify — the gate body greens in ~250–290 s cold
  (measured repeatedly this session: 4m09s–4m42s), so a 240 s wrapper
  (I101's "≈ 4 min" applied literally) kills it; ec=124 is
  `timeout(1)`'s code, and the gate body buffers rake output in `$out`,
  so a killed run leaves an EMPTY log (the 0-byte
  /tmp/t102-suite-gate.log). The suite does NOT hang.
- Gate-runner facts (read in the space-architect 9.9.3 gem,
  `lib/space_architect/architect_project.rb`): `DEFAULT_GATE_TIMEOUT =
  900` s per gate (a gate GROUP takes the max of members' declared
  timeouts); the gates block accepts an optional per-gate **`timeout:`**
  (positive number; linted by `GateContract`); a runner kill reports
  `timed out after Ns`, never ec=124. The frozen suite gate now declares
  **`timeout: 1800`** (4 retry attempts ≈ 1200 s + bundler boots; the
  900 s default cannot hold retries; single-attempt headroom ≥ 6×).
- Every other gate body is bounded ≤ ~90 s (defects 25.5 s incl. the
  wedge kill; wire 5.7 s; pins 1.0 s; the rest instant) — defaults hold.

## THE AUTHORING DEFECT CAUGHT AT SECTION-WRITE TIME (YAML)

- The predecessor's gates draft embedded heredoc bodies (`cat > …
  <<'RUBY'` … `RUBY`) at COLUMN 1 inside `cmd: |-` block scalars —
  illegal YAML (a column-1 line terminates the block scalar; the parser
  then chokes on `require "tart"` as a key: "could not find expected
  ':'"). Latent because scratch extraction (`extract.py` dedents by 4
  and leaves column-1 lines as-is) produced CORRECT shell — only
  `architect section … acceptance-criteria` (the first YAML consumer)
  exposed it. **House rule (the I101 idiom, now explicit): heredoc
  bodies inside a gate `cmd: |-` are indented 4 spaces in the YAML; the
  dedent lands them at column 0 in the shell; the heredoc TERMINATOR is
  written at exactly 4 so it dedents to column 0.** Fixed by indenting
  90 column-1 lines; the extracted bytes were proven IDENTICAL before
  and after (diff -r), so the cold verification stayed valid.

## Spec-time measurements (this session, at base 3e3b8a2; all under the PATH contract)

- Suite cold: **1621 runs / 11742–11747 assertions / 0F / 0E / exactly
  5S** (the assertion spread across greens is a timing-dependent retry
  assertion in a standing test, the I101-known variance — NEVER pin
  assertion counts; runs/F/E/S are exact). Wall ~250–290 s.
- Standalone at base (gate literals): safe_execute_binding **7/75**,
  edit_fold **13/29**, session-golden probe `SESSION_GOLDEN_OK` (I47
  literals unedited), suite-family all green cold.
- Rig wire battery (s1_text_turn, out-dir under gitignored `tmp/`):
  BODY0 `f65e8e305475904ba89802a7dbcd493cfa5bdb32c0b5e252898cacb0083ea4ff`
  (deterministic ×2), TOOLS
  `7360fd1ec6419b5f9966c3067588314cdd0d29231a78346443a0002923c23707`
  (absent-arm literal), parameters-only digest
  `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`
  invariant. Delivered-arm TOOLS literal (prototype-verified against the
  KB DESCRIPTION text):
  `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`.
- Whole-file shas at base: carried in the frozen Grounds' sha table
  (leave-list lib, frozen I43/I94/I97 surfaces, byte-held neighbor
  tests, deliverable-side pre-port) — diff-check from the arch file,
  never re-type.
- Defect-shape probe (gate-embedded vocabulary, absent arm): ZB_READ=
  envelope, MIME_ZERO=raise, LEGACY_EDIT=refusal, CLI_HINT=absent,
  OPTPROPS=absent, WEDGE=blocked-25s — all re-verified cold this session
  (the predecessor's GREENs confirmed, not redone).

## Verification commands actually used (exact, tested this session)

- House suite (PATH contract, D8): `P=$(printf '%s' "$PATH" | tr ':'
  '\n' | grep -v '/mise/shims$' | paste -sd: -)` then
  `env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test` (cwd a tart checkout / lane worktree).
  Standalone: same prefix, `bundle exec ruby -Itest test/<file>.rb`.
  Seed replay: append `TESTOPTS="--seed=41358"` (rake) or
  `--seed=41358` (direct).
- The mise shim breakage (D8's cause, still standing): harness-spawned
  shells put `~/.local/share/mise/shims` FIRST on PATH; e2e's hermetic
  child (staged HOME, `unsetenv_others`) gets `mise ERROR … not
  trusted` → grep maps to "No matches found" → deterministic 1F
  WITHOUT the prune. Owner-routed (e2e child-PATH hermeticity).
- Gate-block pre-verification (the I95/I96 law): `/tmp/t102-gates/
  extract.py <arch-or-scratch-md> <outdir>` (rfind the LAST ```gates
  fence; regex `- id:` blocks; dedent `cmd: |-` by 4), `sh -n` each,
  then `sh <gate>.sh` cold at repos/tart BEFORE `architect rehearse`.
  CAUTION: the extractor dedents only lines starting with 4 spaces —
  it will happily extract illegal-YAML column-1 heredocs as valid shell;
  YAML-parse the fence separately (`ruby -ryaml`) before section-write.
- Tracer idiom (read-only forensics on the suite): a shim file
  reopening the singleton accessor (`/tmp/t102-trace.rb`), run via the
  rake loader: `ruby -Itest -Ilib -rSHIM
  <GEMDIR>/gems/rake-13.4.2/lib/rake/rake_test_loader.rb <files>
  --seed=N`. NOTE: the shim's stdout prints CORRUPT byte-comparing
  tests (schemas_test tables, undo_stack scalars failed under the
  tracer) — the traced run's failure roster is NOT evidence of tree
  defects; only the CM_SET timeline is.
- Sections: `architect section kb-upstream-port
  grounds|specification|acceptance-criteria --from tmp/t102-spec/<file>
  -m "…"`; prompt `architect section kb-upstream-port prompt --append
  --lane core --from build/I102-kb-upstream-port/prompt-core.md -m "…"`
  (scratch carries NO `###` heading and NO trailing `## ` scaffold
  headings — bold label used for the report instruction; the CLI
  prepends `### core`).
- Rehearse/freeze: `architect rehearse kb-upstream-port --color never`
  (7/7 GREEN), `architect freeze kb-upstream-port --color never` (ec=0
  on the fresh stamp; no --skip-rehearse; freeze ALSO materialized the
  lane worktree + branch).
- Run the CLI as `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock env -u
  BUNDLE_GEMFILE architect …` (the harness shell unsets SSH_AUTH_SOCK
  while the space repo signs commits; the driver's commit-bearing
  commands need the same prefix).

## Repo seams this iteration touches or discovered

- Touching: `lib/tart/tools/read.rb` (zero-byte guard),
  `support/mime.rb` (nil-tolerant sniff), `grep.rb` (the watchdog:
  spawn `in: :close, pgroup: true`, TOOL_TIMEOUT_S, TIME-based
  TERM→grace→probe→KILL, bounded `reap_rg`/joins, `ToolTimeout`
  refusal), `safe_execute.rb` (ToolTimeout class + belt arm after the
  CancelledError re-raise; CLI_FLAG_HINT; `optional_properties` +
  `compact_null_optionals` as `call`'s FIRST argument step),
  `edit.rb` (both-spelling legacy fold + canonical-shape DESCRIPTION),
  the five test files, CHANGELOG.md.
- Discovered (owner-routed, NOT touched): the
  `Subagents.current_manager` process-global + the
  `session_succession_test` teardown leak (see D9 above — the one-line
  fix); the mise-shim PATH breakage of e2e's child; the grep
  `unless exit_ok` non-zero-exit wart; the pre-existing `png?`
  buffer-less call at mime.rb:16 (identical at KB; recorded loudly,
  not fixed).
- Discovered (tooling): gates accept per-gate `timeout:`; freeze
  materializes the lane worktree; `architect section
  acceptance-criteria` YAML-parses the gates fence (the first consumer
  of the scratch fence — parse BEFORE writing).

## House conventions the next spec must honor

- Carried (I88–I101 digests): /bin/sh no `set -e`; NEVER nohup;
  builders never commit/stage; itemize-and-defend; sentinel echo +
  stdout_match; two-arm `"<ID>_OK arm=absent|delivered"`; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t10N*` per era);
  untracked-scratch exemption `^t[0-9]`; 64-char shas diff-checked
  never re-typed; gate-extraction regexes target the LAST ```gates
  fence; lane-branch scope globs SUFFIX-TOLERANT; the absent arm RUNS
  the defect shape; grep literals match the embedded probe's print
  vocabulary; small run-count greps anchored `^ *N runs, `.
- NEW this session: (1) **heredoc bodies in gate `cmd: |-` blocks are
  indented 4 in the YAML** (terminator at 4 → column 0 after dedent) —
  column-1 bodies are illegal YAML that extraction masks; YAML-parse
  the fence before `architect section acceptance-criteria`. (2)
  **Suite-bearing gates on this tree carry the D9 one-known-retry law**
  (identity-checked, ≤4 attempts, `timeout: 1800`) until the owner
  lands the session_succession teardown fix — then DELETE the law.
  (3) **Never pin suite assertion counts** (11742–11747 variance across
  greens, the standing retry assertion); runs/F/E/S only. (4) Long gate
  bodies declare explicit `timeout:` (runner default 900 s). (5)
  minitest 6 shuffles CLASS order per seed — cross-class state leaks
  are SEED-dependent, replayable with `--seed`, and bisectable with the
  rake-loader + shim idiom above. (6) A tracer that prints to stdout
  corrupts byte-comparing tests — treat traced-run rosters as noise;
  only the traced events are signal.

## Decisions taken (one-line reasons)

- D1 content-level, byte-faithful, cite-re-anchored port — no KB
  history imports (KB interleaves graph everywhere; fork-point
  byte-equality measured).
- D2 null-optional compaction at `call`'s FIRST argument step — the
  owner-ruled behavior change made structural (nil≡omitted stops
  depending on every contract keeping `.maybe`); required nils and
  off-schema keys byte-held; golden enumeration recorded (none pin an
  explicit-nil refusal through the seam; the one adjacent schemas_test
  pin is required-param, below the seam, byte-held).
- D3 the watchdog ports as-shipped (120/2/5, TOOL_TIMEOUT_S parse
  rules, TIME-based escalation) — the plan's "preserved as-shipped";
  time-based because a TERM-ignoring target must not wedge (KB-probed).
- D4 wire reconciliation — BODY0 byte-held; the TOOLS digest moves
  exactly the ruled DESCRIPTION delta 7360fd1e→af3bf2d7 and is pinned
  both arms (any other declaration drift reds).
- D5 zero-byte read needs BOTH halves (read guard + mime nil guard) —
  the base crash is the mime NoMethodError; the read guard alone hits
  the beyond-EOF refusal; the png? wart stays loud and unfixed.
- D6 test adaptation holds KB counts 6/7/13/+1/+2 with cite
  re-anchoring and graph-context sentences dropped.
- D7 fresh upstream `## Unreleased` CHANGELOG voice, no graph, no KB
  terminology, no version bump.
- D8 the gates' PATH contract (mise-shim prune) travels in every
  suite-bearing gate body — rehearsal and judge stay environment-proof.
- D9 the suite gate's one-known-retry law for the measured base
  order-flake (identity-checked exemption; anything else fatal
  immediately; `timeout: 1800`) — the class is pre-existing at base,
  outside the frozen touch set, and encoding the I101-judge-style
  adjudication in the gate is the only shape that neither flakes nor
  masks.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D2 (the seam position + the golden enumeration).
2. OQ 2 — ratify D4 (the wire-battery reconciliation; BODY0 held,
   TOOLS moves exactly the ruled delta).
3. OQ 3 — ratify D5 (both halves; the png? wart loud and unfixed).
4. OQ 4 — ratify D8 (the PATH contract; e2e/grep-wart residuals
   owner-routed).
5. OQ 5 — ratify D6/D7 (adaptation rules; the fresh CHANGELOG entry).
6. OQ 6 — ratify D9 (the one-known-retry law + the owner-routed
   one-line teardown fix).
7. Watch: the delivered-arm TOOLS literal `af3bf2d7…` is
   prototype-verified against the KB DESCRIPTION text — if the builder
   adapts the description bytes, the wire gate will say so (that is its
   job); the suite's D9 NOTE line at judge time is EXPECTED (base
   order-flake), never a lane defect; the Gemfile.lock self-checksum
   heal class (I96/I97/I98/I100/I101 adjudication) may fire at the
   lane worktree's first `bundle exec` — restore base bytes, re-run
   scope, record.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I102-kb-upstream-port/prompt-core.md`** (no `###` heading;
  report instruction as a bold label, NOT a `## ` heading — the I101
  cosmetic lesson), recorded into the arch file Builder Prompt section
  via `architect section kb-upstream-port prompt --append --lane core`
  (commit `1c61cb0`). The driver copies it to
  `build/I102-kb-upstream-port-core/prompt.md` for stdin dispatch.
- Section scratch sources: `tmp/t102-spec/{grounds,specification,
  acceptance}.md` (the arch file at `140c6d76` is authoritative). The
  predecessor's scratch was audited against the plan's ENTRY 1 letter:
  bring-list, leave-list, and the null-optional ruling all matched; the
  ONE substantive correction = the order-flake re-diagnosis + D9 (the
  "I101-transient-contention" reading was wrong); one representation
  fix (the heredoc YAML indent); no plan-letter contradictions found.
- Spec-time probes (reference only, outside the repo):
  `/tmp/t102-defects.rb`, `/tmp/t102-wedge-child.rb`,
  `/tmp/t102-session-golden.rb`, `/tmp/t102-desc-digest.rb`; gate
  bodies + the extractor at `/tmp/t102-gates/`; suite logs
  `/tmp/t102-suite-verify{,3,4,5}.log`, `/tmp/t102-suite-base.log`,
  `/tmp/t102-suite-pruned.log`; the tracer `/tmp/t102-trace.rb` (keep
  for the teardown-fix verification).
