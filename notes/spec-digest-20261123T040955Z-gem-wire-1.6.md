# Spec digest — I115 gem-wire-1.6 FROZEN (2026-11-23T04:09Z)

Facts for the judge / the driver / the next spec. No narrative. (pi-1.6-repin plan
`notes/plan-20261123T030434Z-pi-1.6-repin.md` ENTRY 2, ordinal 115; the previous digest is
`notes/spec-digest-20261123T031530Z-oracle-repin.md` (I114), whose conventions are ALL
carried forward binding, as are I113's.)

## The frozen iteration

- Iteration `gem-wire-1.6` (ordinal 115), arch file `architecture/I115-gem-wire-1.6.md`.
  Freeze SHA (space.yaml): **`e1f7c51ba0f093fbf87307f0ce94b38d59cb012b`** (the
  acceptance-criteria commit, the I112–I114 convention; the sha-recording commit is
  `bfbcefe`). **TWO lanes, sequential by real dependency** (supervisor Fork-1 ruling): `gem`
  (repo fast-llm, 18-path touch set) lands FIRST — dispatch, judge, integrate — then `lock`
  (repo tart, 4-path touch set: `Gemfile`, `Gemfile.lock`, `test/agent_loop_test.rb`,
  `CHANGELOG.md`), whose first act builds + installs the MERGED 0.10.0 artifact. The driver
  owns the sequencing.
- Operative rehearsal stamp (produced from the drafted fence, both repos at base):
  **`build/rehearse/I115-gem-wire-1.6-20261122T210808.989702.md`** = **7 GREEN / 3 RED** —
  RED exactly on the three declared-new gates: `gem-state` ("#10741: the vocabulary default
  did not flip to false"), `lock-repin` ("Gemfile does not pin 0.10.0"), `lock-pins`
  ("developer-role assert count is 5 (want 1…)") — all clean discriminating lines,
  cold-verified BEFORE the rehearsal. GREEN: `oracle-pins`, `wire-golden` (BODY
  `d7bb1b19…` reproduced), `suite-par` (1739/0F/0E/5S wall 37s), `battery-sweep` (13/13
  legs ok), `lock-scope`, `gem-suite` (290/0), `gem-scope`. The stamp's analyzer lines are
  the standing advisory-noise class (the I108–I114 precedent).
- Sections recorded via `architect section` (ZERO direct arch-file edits); the recorded
  ```gates fence round-trips byte-identical against ALL TEN cold-verified gate sources
  (verified programmatically; sources at `/tmp/t115/gates-src/*.cmd`); the recorded
  ```lanes fence parses with the 18+4 touch paths; the recorded `### gem` and `### lock`
  prompt subsections are byte-identical to their scratches (`/tmp/t115/prompt-gem.md` sha
  `acfcb6ac01feaaf46a60b1d037e63a1cb2565691db27b7cd5ebaef5ab14d63f5`, 297 lines;
  `/tmp/t115/prompt-lock.md` sha
  `59a0e9b1a356932af705cc7db188a08b3205542a32745e47c0f3f2abddbea64d`, 294 lines;
  cmp-verified at `build/I115-gem-wire-1.6-{gem,lock}/prompt.md`).

## The contract (one paragraph)

Close the wire-parity half of the ratified REPIN: the fast-completions gem absorbs the three
v1.6.0 wire fixes — **#10741** the dialect vocabulary default flips
`supports_developer_role` true → false (pi-ai openai-completions.js:1259-1265 +
:890; the shipped trio's explicit declarations byte-held), **#10995** cross-model non-empty
thinking DROPS, never folds to text (transform-messages.js:99-105), **#11843** the `tools:
[]` fallback on tool history gates behind the new `requires_tools_with_tool_history`
vocabulary key, default false (openai-completions.js:595-597 + detected :1273) — and the 6
moved FROZEN_DIGESTS rows + fixture bytes re-pin EXACTLY at the frozen literals (the 7
stable + both zai_strict rows byte-held: the strict surface byte-stable across the whole
1.1.0→1.6.0 range). Version 0.9.0 → 0.10.0; tart's lock re-pins IN-LANE to the lane-built,
locally-installed artifact (the version-pin shape stands, I52 D8; NO publish dependency —
cold seats resolve only after the owner's `gem push` of the lane-built artifact, the
`114ea3` recorded-transient class, noted in the lane PR body). The two agent_loop_test pins
asserting the PRE-fix developer role on the DEFAULT dialect arm re-seat IN PLACE
(developer → system + the v1.6.0 source cites; nothing else rides in the file; membership
stays 1739). The I114-ordered STANDING FIX lands in the frozen wire-golden gate: the body
digester PATH-NORMALIZES the running oracle's package dir (resolved through tart's own
`SystemPrompt.pi_package_dir` on the rig's DEFAULT oracle) before hashing — the standing
literal **`d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b`** is
pointer-independent (supersedes the raw `1497b893…` docket literal). Zero screen movement
(full battery). The s7 `max_completion_tokens` field is ENTRY 3's (#9512), fenced OUT;
LaTeX GATED, never a build item.

## MATERIAL facts recorded (the judge must know)

- **THE BASE MOVED MID-PROGRAM (supervisor-ratified):** the owner landed fast-llm **PR
  #11** (i06-tool-call-truth — the I06 `ToolArgumentsFailure` serving-stack marker) and
  **PUBLISHED gem 0.9.0** (tag v0.9.0; sha
  `10402f6015ac2f68e10f945865457afc601ea01d7a4bb8a415563f1d4d4bf991` == tart's lock
  checksum). The space checkout was STALE at ff11267/0.8.0; ff'd to landed main
  **`b4f1ea6`** (main + project/pi-port + HEAD all at b4f1ea6, on project/pi-port) per the
  plan's own landed-main law. **Version bump therefore 0.9.0 → 0.10.0.** The plan's "1 lane
  gem" letter and "tart lock re-pin ONLY" premise were both superseded by supervisor
  ruling on measured evidence. The task-fact line "the standing-fix row is queued, NOT
  this entry's" was WRONG (supervisor corrected on the record): the I114 verdict governs —
  the path-normalized wire gate is THIS entry's.
- **The blast-radius measurement (Grounds-grade, the judge re-verifies):** a
  FULLY-FIXED scratch 0.10.0 gem (all three fixes) reproduces ALL 13 v1.6.0 capture bytes
  byte-exactly with the re-pinned table+fixtures (the wire_parity suite GREEN); the gem's
  own suite fails EXACTLY 5 pre-fix pins (dialects_spec:9/:71, codec_spec:76/:191,
  protocol_spec:80 — re-seated in-lane); the FULL tart suite against it:
  `PARALLEL_FAIL runs=1739 failures=2` — exactly agent_loop_test Pin 8
  (:483/:486) + Pin 9 (:517/:525), the PRE-fix developer-role asserts on the DEFAULT
  dialect arm. Nothing else in tart moves; the rig wire goldens are byte-held across the
  flip (the s1 mock model declares `reasoning: false` ⇒ role `system` before AND after).
- **The 6 movers' new v1.6.0 digests (frozen literals):** openai_ladder_on
  `a7569746d7d76f927e56a63935c34c6005bca38f48346a572d858e86db6a8c77`, openai_ladder_off
  `5def24d7711819d5a609d94b515c3c89bf05e4b1b36434dab4ff2923a9aa2533`, thinking_replay
  `7093eff382dc5af5f2cb74f1d031b8b3e5330cc85f899b1b4858c550b57bc89a`,
  reasoning_details_replay
  `f910f27e72efaf5dca1be07ab7703830482c093fc0e46efe8503d5263830cb6a`,
  cross_model_thinking_replay
  `7b737b8f59590d748f31286aa597ec87e1933fd59fb853069e4756994e4d891f`, budget_field
  `1e6dd9ae04ff155060a4ea65fea65e8680ff5d22d232e20c83d8f0d210d5d00f`. Field-level diffs
  match the census exactly (role ×5; role + content `"let me thinkHi!"` → `"Hi!"` on
  cross_model). The re-capture drivers are SCRATCH twins with the `streamSimple` import
  swapped to
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`
  (the I113 leg-10 discipline).
- **The standing-fix digester mechanics (frozen in the wire-golden gate):**
  `pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env:
  {}))`, `gsub(pkg, "<ORACLE_PKG>")` AFTER the sandbox gsub. Raw `1497b893…` re-verified at
  base; normalized literal measured cold ×2 (two out dirs) + the ALT-INSTALL-PATH
  SIMULATION proves pointer-independence (a hypothetical different oracle path yields the
  SAME digest). The package dir appears exactly 3× (the `<docs>` triple). The `<cwd>` seat
  pointer stays the I105-F9 same-path-swap class. **EVERY future wire-golden-bearing gate
  (ENTRY 3+ specs) carries this normalized digester + the `d7bb1b19…` literal — the
  pointer-derived-literal class is CLOSED.**
- **Lock re-pin mechanics (verified in scratch):** `gem build` from
  `gems/completions` (the I51 invocation law), `gem install <artifact>`, `bundle update
  fast-completions` — bundler resolves the UNPUBLISHED version from the locally-installed
  gem (the remote lacks it; the lock entry carries no checksum until the remote has it —
  expected). Cold seats fail `bundle install` until the owner's `gem push` of the lane-built
  artifact (verified both directions). Record the artifact's sha256 in the lane report.
- **Suite at base:** tart 1739/0F/0E/5S wall 37s (this seat is fast again); fast-llm 290
  examples / 0 failures (~10s; 281 + 9 I06 examples at b4f1ea6). **Known flake:** the
  fast-llm telemetry median tripwire flaked 1/5 under load at spec time — a single flake is
  the re-run adjudication class, never an auto-kill.
- I114's wire-golden as-frozen will STILL read RED at the delivered tree forever (the
  recorded docket; `architect gate` reads gates at the freeze commit) — I115's gate is the
  cure and is GREEN at base.
- t114cache is stale for I115: the suite-par gate uses `t115cache/` (era-swapped).

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT — **the
  socket is LOAD-BEARING for every commit; without it the section/freeze commits HANG**
  (it struck this session: the scaffold + grounds commits had to be recovered by
  committing the staged scaffold by hand as `I115: scaffold gem-wire-1.6` `a84c426`, then
  re-running the idempotent `architect section`).
- CLI sequence (exact): `architect new gem-wire-1.6` (scaffold, recovered as `a84c426`) →
  `architect section gem-wire-1.6 grounds --from /tmp/t115/grounds.md` (`bd0c910`) → `…
  specification --from /tmp/t115/SPEC-body.md` (`3685444`) → `… acceptance-criteria
  --from /tmp/t115/AC-body.md` (`5aac3ba`; the fence assembled by
  `/tmp/t115/assemble-fence.rb` with the round-trip proof; RE-RECORDED with the `cwd:`
  lines after the first rehearsal refused — the first fence omitted them → `e1f7c51`) →
  prompts assembled BY SCRIPT (`/tmp/t115/build-prompt.rb`: fresh per-lane header + the
  frozen Specification extracted verbatim with headings downshifted one + the report-path
  footer) to `/tmp/t115/prompt-{gem,lock}.md`, copied cmp-verified to
  `build/I115-gem-wire-1.6-{gem,lock}/prompt.md`, recorded via `prompt --append --lane`
  (`0e6e886`, `cd5edf7`) → `architect rehearse gem-wire-1.6 --color never` (7G/3R) →
  `architect freeze gem-wire-1.6` (sha-recording commit `bfbcefe`).
- The v1.6.0 re-capture: `cd /tmp/t113b/fl` (the I113 scratch twins survive) — or fresh
  scratch twins from `gems/completions/spec/fixtures/wire/CAPTURE{,-STRICT}.mjs` with the
  import swap; `node CAPTURE-11-v16.mjs <out>` → `CAPTURE_DONE 11`, `node CAPTURE-2-v16.mjs
  <out>` → `CAPTURE_DONE 2`; digest-compare the manifest against FROZEN_DIGESTS.
- The fast-llm suite: `cd repos/fast-llm && unset BUNDLE_GEMFILE && bundle exec rspec`.
- The tart suite prefix: unchanged from the I114 digest (`P=`/`U=` scrubs +
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`).
- The fixture tree digest command is PATH-FORM-SENSITIVE:
  `find "$FL/gems/completions/spec/fixtures/wire" -type f -exec shasum -a 256 {} + | sort
  -k2 | shasum -a 256` with `$FL` ABSOLUTE reproduces I114's `a97ed89c…`; a relative
  operand path yields a different digest (a false-diff trap).
- The normalized body digest (canonical seat): the rig wire leg (caps prefix, out
  `tmp/t115-wire`) then
  `env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e 'require
  "tart"; require "tui_split_rig"; pkg =
  Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}));
  …; Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub(sandbox,
  "<SBX>").gsub(pkg, "<ORACLE_PKG>"))'` → `d7bb1b19…` (the full digester is frozen in the
  gate).
- The tart blast-radius probe: `RUBYOPT="-I<fixed-gem>/lib" bundle exec rake test:par` (or
  single files with `bundle exec ruby -Ilib -Itest test/agent_loop_test.rb`) — the RUBYOPT
  load-path override wins over the locked gem (verified: prints VERSION 0.10.0).

## Repo seams this iteration touches or discovered

- Touching (lane `gem`, repo fast-llm): `dialects.rb` (the :19 default + the new key),
  `codec.rb` (`normalize_thinking_block`'s cross-model fall-through, :77), `protocol.rb`
  (:98-100 the tools gate), `version.rb`, `docs/reference/dialects.md` (the 14→15-key
  vocabulary table), `CHANGELOG.md`, `wire_parity_spec.rb` (the table), the three re-seated
  spec files, the 6 movers' fixture JSONs, `CAPTURE.mjs` (import + header digests +
  provenance note), the repo-root `Gemfile.lock` (the PATH gem's version).
- Touching (lane `lock`, repo tart): `Gemfile` (:11 the pin), `Gemfile.lock`,
  `test/agent_loop_test.rb` (Pins 8/9 in place, :483/:486/:517/:525), `CHANGELOG.md`
  (Unreleased).
- Discovered — **tart's DEFAULT_DIALECT seam** (`lib/tart/models.rb:252`): the nil/non-zai
  arm rides the gem's VOCABULARY DEFAULT (`supports_finish_reason: false` the only
  override) — so every gem default flip is a live tart behavior change on the default arm;
  `dialect_for` needs NO change (BY CONSTRUCTION), but tart pins may need re-seating (two
  did). Future gem default changes must check this seam + the tart suite.
- Discovered — `pi_docs_paths`/`pi_package_dir` (`lib/tart/agent/system_prompt.rb:173/:184`)
  embed the RUNNING oracle's package dir 3× in `<docs>` (the standing-fix pointer source).
- Discovered — **fast-llm is NOT in space.yaml's repos: registry** (13 repos listed, no
  fast-llm) yet lane `repo: fast-llm` works (worktree_add joins `repos/<name>` directly);
  `architect sync` skips it — fetches are manual (`git fetch origin` + the SSH socket).
  Past fast-llm lanes recorded `integration_branch: main`.
- Discovered — provision's base resolution for fast-llm: `project_integration_branch` =
  `project/pi-port` (the space slug) exists in the clone ⇒ resolve_lane_base picks it;
  after the session's ff it equals main `b4f1ea6`, so a bare `architect provision
  gem-wire-1.6 --lane gem` cuts from b4f1ea6. For tart the SAME branch name exists at a
  STALE cd13c83 (an ancestor of origin/main ccb9e7b) — provision without `--base` would
  sync + cut from ccb9e7b, NOT the standing tip: **the driver MUST provision the lock lane
  with `--base 72f8598`** (the I114 practice).
- Discovered — `architect section` is IDEMPOTENT (replace semantics) — safe to re-run after
  a hung commit; the write commits ONLY the arch file (`git commit -- <rel>`), so a
  scaffold's staged space.yaml needs the one-time hand commit (this session's `a84c426`).
- Untouched: repos/pi, repos/RatatuiRuby, pi-extensions, the promoted oracle worktree;
  NOTHING pushed.

## House conventions the next spec must honor (deltas; the I105–I114 lists carry)

- **The normalized wire-golden digester is STANDING** (this entry closed the
  pointer-derived-literal class): every future wire-golden gate carries the
  `<ORACLE_PKG>` normalization + the literal measured under it (`d7bb1b19…` at 72f8598;
  re-measure on any system-prompt touching change). The `<cwd>` F9 same-path-swap class is
  unchanged and still judge-side.
- **Two-repo entries are two lanes** (one repo per lane is a machinery constraint); a real
  cross-repo artifact dependency = sequential dispatches owned by the driver, never a
  driver-side integrate-fix.
- **Pins that pinned the pre-fix behavior are RE-SEATED with the fix, never deleted**
  (supervisor's named pattern — gem suite AND tart suite).
- **The gate fence needs `cwd:` on EVERY gate in a multi-repo iteration** (the rehearse
  tool refuses to default when the lanes block names multiple repos — first rehearsal
  refused; re-recorded).
- **Heredoc terminators in gate cmds are column-0 after the YAML strip** — author gate
  sources in EXECUTABLE form (no base indent) and let the assembler add the fence indent;
  the round-trip proof then compares parsed-vs-source directly (the assembler:
  `/tmp/t115/assemble-fence.rb`).
- The gem version sequence is now repo-main == published == tart-locked (0.9.0); the next
  bump is 0.10.0→(0.11.0|1.0.0) and AGAIN needs the build+install+update mechanics (or a
  published-then-bump, the ab8f9e3 class, if the owner publishes first).
- Scratch-capture discipline, measurement prefixes, rig caps law, declared-RED law,
  string-literal authoring hazard (verify hit-counts after every scripted patch — it
  struck repeatedly THIS session in the assembler scripts), SHORT out dirs, /bin/sh
  authorship, parallel-only, assertion counts never pinned — all unchanged.

## Decisions taken (one-line reasons)

- D-base-b4f1ea6: the gem lane bases at landed main (the owner's PR #11 + 0.9.0 publish
  landed mid-program; the plan's landed-main law; 0.9.0 is taken — the bump goes to
  0.10.0).
- D-two-lanes: the lane machinery is one-repo-per-lane and the lock re-pin depends on the
  landed artifact (supervisor Fork-1; sequential dispatch, driver-owned).
- D-version-pin-shape: keep I52 D8 — build+install+`bundle update` in-lane; the publish
  stays the owner's; cold-seat resolution is the recorded-transient class (supervisor
  Fork-2).
- D-standing-fix-in-115: the I114 verdict governs over the task-fact line (supervisor
  Fork-3, corrected on the record); the normalized digester + measured literal frozen.
- D-lock-touch-expansion: the measured #10741 echo forced `test/agent_loop_test.rb` +
  `CHANGELOG.md` into the lock lane (supervisor-ratified; "the pins are the OBSERVABLE of
  the fix itself").
- D-capture-provenance: `CAPTURE.mjs` re-imported at the v1.6.0 worktree dist + header
  digests re-pinned (the driver then REPRODUCES every current fixture byte — provenance
  that actually reproduces); `CAPTURE-STRICT.mjs` byte-held (its rows never moved).
- D-flat-membership: suite-par want=1739 flat (zero new defs declared; in-place re-seating
  keeps def names — any membership move fails the gate).
- D-fence-cwd: every gate carries an explicit `cwd:` (the multi-repo rehearse refusal made
  it mandatory).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the fast-llm base move to b4f1ea6 + the 0.9.0→0.10.0 bump
   (supervisor-ratified at spec time; the judge re-verifies the premise: published 0.9.0
   sha == tart's lock checksum).
2. OQ-2 (frozen): ratify the two-lane sequential topology (the plan's "1 lane gem"
   letter superseded).
3. OQ-3 (frozen): ratify the normalized wire-golden digester + the `d7bb1b19…` literal
   (the standing fix; the raw `1497b893…` stays the recorded I114 docket state).
4. OQ-4 (frozen): ratify the lock lane's touch-set expansion (the measured #10741 echo).
5. Watch: the lock lane's suite/battery gates at the DELIVERED arm require the 0.10.0
   artifact INSTALLED in the judge's seat — if the judge runs cold without it, run the
   lock lane's own build+install steps first (the report records them; the artifact sha is
   pinned in the report).
6. Watch: if PR jetpks/tart#31 lands mid-entry, the lock lane specs on a fresh standing
   branch off landed main (the PR-#28 precedent) — the frozen gates' sha tables would
   need the standing-tip re-derivation treatment (a new spec, never an amendment).
7. Watch: the telemetry median flake (1/5 at spec time) — a single flake re-runs, never
   weakens.

## Lane + Builder Prompt provenance

- `gem`: prompt scratch assembled BY SCRIPT at **`/tmp/t115/prompt-gem.md`** (297 lines:
  the lane header composed fresh — the lane letter, the 18-path may-touch list, the
  must-not list, the measured spec-time facts incl. the frozen digests + the
  already-proven fixed-gem facts, the hazards — + the frozen Specification section
  extracted from the arch file verbatim by `/tmp/t115/build-prompt.rb` with headings
  downshifted one level + the report-path footer), copied byte-identical (sha
  `acfcb6ac…`, cmp-verified) to **`build/I115-gem-wire-1.6-gem/prompt.md`**, recorded via
  `architect section gem-wire-1.6 prompt --append --lane gem --from
  build/I115-gem-wire-1.6-gem/prompt.md` (commit `0e6e886`). The recorded `### gem`
  subsection re-extracted and byte-compared against the scratch: IDENTICAL (297/297
  lines).
- `lock`: prompt scratch **`/tmp/t115/prompt-lock.md`** (294 lines, same construction with
  the lock-lane header incl. the build+install+re-pin mechanics, the exact re-seat counts,
  the artifact-sha256 + recorded-transient notes), copied byte-identical (sha
  `59a0e9b1…`, cmp-verified) to **`build/I115-gem-wire-1.6-lock/prompt.md`**, recorded via
  `prompt --append --lane lock --from build/I115-gem-wire-1.6-lock/prompt.md` (commit
  `cd5edf7`). Recorded `### lock` subsection: IDENTICAL (294/294).
- Section scratch sources: `/tmp/t115/grounds.md`, `/tmp/t115/SPEC-body.md` (Specification
  + the ```lanes fence), `/tmp/t115/AC-prose.md` + the ten gate bodies at
  `/tmp/t115/gates-src/*.cmd` (all cold-verified at the bases this session:
  `repos/tart @ 72f8598` — oracle-pins, wire-golden (×2 + the alt-install simulation),
  suite-par, battery-sweep, lock-scope GREEN; lock-repin + lock-pins clean-FAIL
  declared-RED; `repos/fast-llm @ b4f1ea6` — gem-suite, gem-scope GREEN; gem-state
  clean-FAIL declared-RED) → assembled into `/tmp/t115/AC-body.md` by
  `/tmp/t115/assemble-fence.rb` (the fence round-trip proof, twice — the second run added
  the mandatory `cwd:` lines).
- Post-landing: the driver provisions (`architect provision gem-wire-1.6`; **`--lane
  lock --base 72f8598`** — tart's stale project/pi-port makes a bare provision cut from
  origin/main) + dispatches lane `gem` as a TART SUBAGENT (effort HIGH; the standing
  builder routing), judges + integrates, THEN dispatches lane `lock`. ENTRY 3
  (`print-summary-semantics`: #10799 + #9512, the s7 `max_completion_tokens` cure) specs on
  the lock lane's landing tip — and its wire-golden gate carries the normalized digester +
  `d7bb1b19…` unchanged.
