# Spec digest — I121 loop-default-on FROZEN (2026-11-24T08:27Z)

Facts for the judge / the driver / the next spec. No narrative. (provider-swap
plan `notes/plan-20261124T072500Z-provider-swap.md` ENTRY 2 of 3, ordinal 121 —
the I95 gate-off ship-state flipped per the plan; the previous digest is
`notes/spec-digest-20261124T080640Z-provider-swap.md` (I120), whose conventions
are ALL carried forward binding, beneath
`notes/spec-digest-20261123T202854Z-env-templates.md` (I119).)

## The frozen iteration

- Iteration `loop-default-on` (ordinal 121), arch file
  `architecture/I121-loop-default-on.md`. **Freeze SHA (space.yaml):**
  **`a54c02c3f8384d7af839ed3980fb39d2a4f3f005`** (the prompt-recording commit
  "I121: dispatched"; the sha-recording commit is `3b87747`). ONE lane `core`
  (repo tart, the frozen 10-path touch set below; base `project/pi-1.6-merge` @
  `a3bea81` = the I120 integrated tip = local; integrate lands on
  `project/pi-1.6-merge`; NO PUSH).
- Operative rehearsal stamp (nine gates cold at the base `repos/tart @
  a3bea81`, the rehearsal seat):
  **`build/rehearse/I121-loop-default-on-20261124T012657.211671.md`** = **4
  GREEN / 5 RED** (a first rehearsal at `…T012548.368785.md` gave the identical
  vector). GREEN exactly on the four standing guards (`suite-par` —
  `SUITE_PAR_OK arm=loop-default-on runs=1822` 0F/0E/5S wall 38.8 s; the count
  is a FINDING; `wire-golden` — BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params +
  session EXACT at the canonical seat; `seam-bench` — `SEAM_BENCH_SENTINEL`;
  `oracle-pins`), RED exactly on the five new gates, each with the
  discriminating line quoted in the AC prose (`loop-default-law` "the DEFAULTS
  row did not flip: nil"; `loop-default-boot` "the default boot resolved
  settings answer OFF (the flip did not land)" — its PRINT leg is GREEN at
  base, the regression pin; `loop-launch-e2e` "architect_loop pins runs=0 (want
  >=4; 0 = filter empty, declared-new)"; `loop-rig-staging` "staging pins
  runs=1 (want >=3)" — only the pre-existing stage pin matches at base;
  `scope-docs` "README carries no Architect loop section"). The stamp's
  analyzer lines are the standing advisory-noise class ("could not locate a
  recognizable grep invocation" / "no path operand" / "unsupported flag(s):
  v" — the I108–I120 lineage); zero BROKEN/EMPTY.
- The delivered-arm pre-verification (the I117–I120 discipline): a REFERENCE
  implementation + the full pin set was built and run this session. Probe
  refs, kept for the judge/driver (LOCAL in the tart object store, never
  pushed): branch **`probe/I121-loop-default-on` @ `0239a73`**, checked out
  at the worktree **`tmp/i121/wt`** (the space's `tmp/`, gitignored). The
  reference delta vs `a3bea81` is EXACTLY the 10 touch-set paths (+178/−12).
  All NINE gates GREEN at the CANONICAL seat with the probe staged
  (`git -C repos/tart checkout --detach 0239a73`, gates run, `git -C repos/tart
  checkout project/pi-1.6-merge` — restored to `a3bea81` byte-clean, porcelain
  0). Measured there: `LOOP_DEFAULT_LAW_OK tiers=env>file>default
  directions=both spellings=1/true-on_0/false-off seat=delegating`;
  `LOOP_DEFAULT_BOOT_OK surface=tools+loop+guard opt_out=registers_nothing
  print=never_registers`; `LOOP_LAUNCH_E2E_OK legs=6 (gate 4 / settings 1 /
  launcher 1)`; `LOOP_RIG_STAGING_OK settings_row=architect_loop_false
  env_tier=identity_namespaced_0 legs=3`; `SCOPE_DOCS_OK touch_set=10
  register_sites=1 playbook_text=byte_identical docs=2`; **`SUITE_PAR_OK
  arm=loop-default-on runs=1829`** (0F/0E/5S wall 42 s = the base's 1822 + the
  7 pins: 4 net architect_loop + 1 settings + 1 launcher + 2 rig staging);
  **`WIRE_GOLDEN_OK body+tools+params+session=exact`** — TOOLS `af3bf2d7…`
  EXACT THROUGH THE FLIP (the staged opt-out is the proof, never the default);
  `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`. Tear down `tmp/i121/wt` + the probe
  branch POST-INTEGRATION.

## The contract (one paragraph)

The I95 architect-loop gate flips DEFAULT ON in the exact I70
subagents-default-on shape: `settings.rb` DEFAULTS gains `"architect_loop" =>
true` (the I70 comment shape) + RESOLUTION_ENV gains `"architect_loop" =>
"ARCHITECT_LOOP"` (the row becomes a KNOWN settings key — no unknown-key
diagnostic); `ArchitectLoop.enabled?` re-seats onto
`Settings.resolve_setting` (env > file > default, the I70 false-presence cure;
on spellings true/"true"/"1"; every other value — "0"/"false"/"on" — opts out;
signature unchanged); bin/tart's register seat (:498-500) + helper (:744-746)
are BYTE-UNCHANGED apart from comment rewords (exactly ONE
`ArchitectLoop.register(` site remains, interactive-only); the print boot
never registers (I95, unchanged — pinned at the real launcher: a default-home
`bin/tart -p` wire is exactly `read bash edit write subagent`); the rig
parity surface stages the explicit opt-out on BOTH I70 legs
(`stage_tart_home`'s always-written settings row `"architect_loop" => false` +
`tart_command`'s identity-namespaced `"#{prefix}ARCHITECT_LOOP" => "0"`); ONE
declared pin move (the I95 gate pin re-seats to default-on with the
foreign-identity assert re-seated over a staged file opt-out — under
default-on that discrimination is observable only against an opt-out row);
NEW `/loop_default` pin family (the seat-composition pin with the armed
guard + the opted-out seat registering nothing; the session-start
regeneration-against-a-stale-yaml write-if-changed pin; the live `/loop
--from` launch leg — `build_live_harness(gate_settings: :default)`, additive
kwarg, the I95 explicit arm byte-unchanged — engaged notice + composed
playbook + the first real `bin/tart -p` child in flight in the launch turn,
terminal-settled, pid reaped; the settings known-key pin; the launcher print
pin); docs: the README `## Architect loop` section + the CHANGELOG
Unreleased entry. SPACE-SIDE RULING (recorded, NOT lane work): the generator
(session_start + both launch surfaces' pre-flight) is the SOLE tart-side
carrier for `.tart/agents` freshness — the flipper `bin/model-window.fish`
grows NO `.tart/agents` leg (the lane never commits space files; the
mid-driving staleness tail is accepted, mirroring the flipper's own
in-flight tail-cost law; the stale `zai/*` frontmatter self-heals at the next
default session start).

## MATERIAL facts recorded (the judge must know)

- The I95 default-off was a SHIP-STATE, not a frozen ruling: I95's own
  "Deliberately excluded" list names "Default-ON for the new module (a
  follow-up owner call, the I70 subagents flip precedent)" — the plan ENTRY 2
  rules the flip; the arch file's Grounds cites it.
- The measured space-side residue at spec time: `.tart/agents/architect-*.md`
  frontmatter says `model: zai/glm-5.3` while `architect.yaml` says
  `openrouter/*` (post-`b1d1ffe`) — no gate-on session has regenerated it
  since the flipper's commit. The regen pin's STALE-file leg reproduces
  exactly this shape (a different-provider frontmatter against the staged
  yaml) and proves the write-if-changed rewrite; the IDENTICAL-file leg
  proves the no-write (bytes + mtime unchanged).
- Under default-on the DEFAULTS tier answers ON for every DEFAULTS-merged
  settings hash — the foreign-identity discrimination (`PI_ARCHITECT_LOOP`
  under a `tart` identity) is observable ONLY over a staged file opt-out (the
  moved pin re-seats that way; the probe's first run caught the
  default-answers-on case as a RED before the re-seat).
- The rig's staged settings.json is a `[Context]` MOTD source — the I70
  `hide_staged_settings` law composes unchanged (the non-compaction boots'
  opt-out rides the env tier; the compaction scenarios keep the file; the
  staged bytes stay `JSON.pretty_generate`-shaped with the two-key row).
- The default PRINT wire (measured at BOTH arms via the new gate's print
  leg): exactly `read bash edit write subagent` — subagents ON per I70
  (print registers subagents), architect tools NEVER (interactive-only).
  The `architect_loop`/`architect_compact` tools appear on the INTERACTIVE
  default wire only (the hooks-registry names are pinned by the
  seat-composition pin; the interactive default wire's full digest is NOT
  re-pinned — the parity surface pins the opted-out shape by the I70 law).
- DISCOVERED pre-existing docs defect (OUT OF SCOPE, backlog candidate): the
  README's Subagents section still says subagents is "OPT-IN and OFF by
  default" (README :363-367) — stale since the I70 flip (I70's touch set
  carried no README). Recorded, not fixed (scope discipline).
- The suite count is a FINDING: 1822 at the base (rehearsal, twice) / 1829 at
  the probe arm (+7 pins). suite-par is count-agnostic by construction.
- The one-lane revert (the I70 safety-path precedent): a settings row
  `{"architect_loop": false}` or `<IDENTITY>_ARCHITECT_LOOP=0` restores the
  I95-off shape on any boot.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT. The
  socket is load-bearing for EVERY `git commit` in `repos/tart` and its
  worktrees (`commit.gpgsign=true` + `gpg.format=ssh`; the I119/I120 finding
  holds). NOTE: `git -c commit.gpgsign=ssh commit` is a BAD-BOOLEAN error —
  commit plainly with the socket exported.
- CLI sequence (exact): `architect new loop-default-on` (scaffold) →
  `architect section loop-default-on grounds --from tmp/i121/grounds.md`
  (`15f6a24e`) → `… specification --from tmp/i121/SPEC-head.md` (`5fa337f5`;
  the ```lanes fence with `  touch:` at TWO spaces and items at FOUR parsed
  clean) → `… acceptance-criteria --from tmp/i121/AC-full.md` (`3d4bd721`) →
  `… prompt --from tmp/i121/prompt-record.md` (REPLACE — the `### core` + body
  form; commit `a54c02c`, the freeze SHA) → `architect rehearse
  loop-default-on --color never` ×2 (`…T012548.368785.md`, then the operative
  `…T012657.211671.md`; identical vectors) → `architect freeze
  loop-default-on` (sha-recording `3b87747`).
- The canonical-seat re-prove recipe (used for every probe-arm gate): `git -C
  repos/tart checkout --detach 0239a73` → run the nine `tmp/i121/gates121/*.cmd`
  bodies with `sh` from `repos/tart` → `git -C repos/tart checkout
  project/pi-1.6-merge` (byte-exact; the gates' own scratch `tmp/t121-wire`/
  `t121cache` cleaned — none survived at the canonical seat).
- The nine gate bodies live at `tmp/i121/gates121/<id>.cmd` (sh -n clean; each
  cold-verified at BOTH arms): `loop-default-law`, `loop-default-boot`,
  `loop-launch-e2e`, `loop-rig-staging`, `suite-par`, `wire-golden`,
  `seam-bench`, `scope-docs`, `oracle-pins`. The fence was assembled by
  `tmp/i121/build-ac-fence.rb` (ROUND_TRIP_OK gates=9 sha256=118c76f7b18fd9b3)
  from the `.cmd` files; `suite-par`/`wire-golden`/`seam-bench`/`oracle-pins`
  were extracted from the I120 arch file's fence with the era swaps only
  (`t120cache`→`t121cache`, `T120_CACHE`→`T121_CACHE`, `tmp/t120-wire`→
  `tmp/t121-wire`, `/tmp/t120{tm,sg}.XXXXXX`→`/tmp/t121{tm,sg}.XXXXXX`) + the
  arm-label swap (`arm=provider-swap`→`arm=loop-default-on`).
- The tart suite prefix: unchanged from I119/I120 (`P=`/`U=` scrubs + `env $U
  -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle
  exec rake test:par`; cache `t121cache/`, era-swapped, disposable).
  Single-file legs: `env -u BUNDLE_GEMFILE TERM=xterm-256color
  COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>.rb -n
  /loop_default/` (floors: architect_loop ≥ 4 / settings ≥ 1 / launcher ≥ 1);
  the rig staging legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib
  -Igems/tui-split-rig/lib -Igems/tui-split-rig/test
  gems/tui-split-rig/test/scenario_test.rb -n
  "/architect_loop|stages_two_mock_models/"` (floor ≥ 3).
- The bin/tart seat-predicate probe (the footer-window gate idiom, verified
  cold at BOTH arms): `require "tart"` then `eval(File.read("bin/tart").sub(
  /^Tart::Executable\.run\(ARGV\)\n\z/, ""), TOPLEVEL_BINDING, "bin/tart")`
  → `Tart::Executable.architect_loop_enabled?(settings, identity)`; the
  module constants are `Tart::`-namespaced from `-e`.

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart — the frozen 10-path set):
  `lib/tart/settings.rb` (DEFAULTS + RESOLUTION_ENV rows + comments),
  `lib/tart/architect_loop.rb` (`enabled?` re-seat + docblock),
  `bin/tart` (comment rewords at :492-497 + :736-743; the seat :498-500 and
  the helper :744-746 byte-unchanged),
  `gems/tui-split-rig/lib/tui_split_rig/runner.rb` (stage_tart_home :417 row +
  tart_command :634-638 env row), `gems/tui-split-rig/test/scenario_test.rb`
  (+2 pins, +1 assert), `test/architect_loop_test.rb` (the moved gate pin +
  3 new pins/legs + the `gate_settings:` harness kwarm),
  `test/settings_test.rb` (+1 known-key pin), `test/launcher_smoke_test.rb`
  (+1 print pin), `README.md` (the `## Architect loop` section),
  `CHANGELOG.md` (the Unreleased entry). At the probe: +178/−12.
- Discovered seams (read, not touched): the print boot's tool assembly
  (bin/tart :280-346 — `Print.run` builds its loadout with NO ArchitectLoop
  reference; `grep -c 'ArchitectLoop' bin/tart` = 2, both interactive-side);
  `Settings.load`'s `known = DEFAULTS.keys + %w[defaultTools]` (:131 — the
  known-key diagnostic law the flip composes with); `resolve_setting`'s
  I70 false-presence cure (:172-189 — a PRESENT file false beats the
  default; consumed, never modified); the live-family harness
  (`test/architect_loop_test.rb:826-860` — the explicit-register arm is the
  I95 legs' byte-frozen shape; the `gate_settings: :default` kwarg is
  additive).
- Discovered — the default interactive wire GAINS `architect_loop` +
  `architect_compact` (registered tools merge LAST, the I47 order) on every
  default boot; its full digest is deliberately NOT re-pinned (the parity
  surface pins the opted-out shape; the interactive default wire's names are
  pinned at the hooks-registry level by the seat-composition pin).
- Untouched: repos/pi, build/pi-oracle-v1.6.0, repos/fast-llm, the fork repo,
  the standing branch, every remote ref, every space file (incl.
  `bin/model-window.fish`, `architect.yaml`, `.tart/agents/**`,
  `.pi/agents/**`). NOTHING was pushed this session.

## House conventions the next spec must honor (deltas; the I120 list carries)

- The pre-verify-the-delivered-arm discipline stays BINDING (probe branch
  `probe/I<NN>-<name>`, all gates GREEN at the canonical seat with the probe
  staged, seat restored byte-clean, probe sha cited in the frozen sections,
  teardown POST-INTEGRATION) — this session it caught the
  foreign-identity-under-default-on re-seat before any frozen section cited
  the measurement.
- Default-flip law (the I70 pattern, now twice-applied — cite BOTH I70 and
  I121 to any future flip): the DEFAULTS literal + RESOLUTION_ENV entry + the
  comment blocks move; the seat and helper bodies stay byte-unchanged; the
  parity surface stages the explicit opt-out on BOTH legs (settings row +
  identity-namespaced env row); the default-on shape is proven by NEW gates,
  never by riding a parity path; the one-lane revert (a settings row or env
  opt-out) is the documented safety path.
- Under a default-ON gate, absence/foreign-identity discriminations need a
  staged opt-out row to stay observable — re-seat the moved pin's asserts
  accordingly (discrimination preserved is the law, not the literal).
- Gates: authoring unchanged (separate `.cmd` bodies, `sh -n`, cold at BOTH
  arms, fence by script with round-trip proof — mind the every-line 4-space
  indent and the exact `"  expect:\n"` split); the era-swap recipe gained the
  arm-label token; the count stays a FINDING; every name-filtered leg asserts
  runs > 0 with a FLOOR; one stable token per iteration (`loop_default`).
- Shell hazard struck ONCE this session (recorded for every future gate
  author): an APOSTROPHE inside a single-quoted `ruby -e` body terminates the
  shell quote (`boot's` — `sh -n` catches it as "unexpected EOF"; write the
  message without the apostrophe).
- The next spec's integrate lands on `project/pi-1.6-merge` (unchanged).

## Decisions taken (one-line reasons)

- D-i70-shape: the ladder moves into `Settings.resolve_setting` with the
  DEFAULTS/RESOLUTION_ENV registries (settings.rb's I95 touch-set exclusion
  ended) — the exact I70 precedent; the module predicate delegates and its
  signature is unchanged so the bin/tart seat stays byte-frozen.
- D-sole-carrier: the generator (session_start + both launch surfaces'
  pre-flight regeneration) is the SOLE tart-side carrier for `.tart/agents`
  freshness; NO flipper leg — a fish re-implementation of the generator would
  be a second carrier that can drift; the flipper's own in-flight tail-cost
  law already accepts the one residual (mid-driving staleness until the next
  session start or `/loop` launch).
- D-two-leg-staging: the parity opt-out rides BOTH I70 legs (the staged
  settings row + the identity-namespaced env row) — the wire digests hold via
  staging, never via the default; measured TOOLS `af3bf2d7…` EXACT through
  the flip at the canonical seat.
- D-no-probe-bin: no new tmux probe — the default-seat proof is the
  eval'd-bin/tart predicate + the register composition + the live launch
  leg (the footer-window gate idiom); the real-TUI default boot is the
  owner's post-integration test-drive domain (the I70 checkpoint precedent).
- D-pin-move: exactly ONE declared move (the I95 gate pin) with the
  foreign-identity assert re-seated over a staged file opt-out — under
  default-on the DEFAULTS tier answers on, so the discrimination needs the
  opt-out row (probe-verified RED before the re-seat).
- D-print-pin-green: the print-never leg is GREEN at the base (a regression
  pin inside a designed-RED gate) — the I95 law must hold through the flip,
  not just appear after it.
- D-harness-kwarg: `build_live_harness(gate_settings: :default)` is an
  ADDITIVE kwarg (default nil = the I95 explicit-register arm,
  byte-unchanged) — the I121 legs compose the register-site shape without
  re-seating any I95 live leg.
- D-stale-docs-recorded: the I70-era subagents README sentence is recorded
  as a backlog candidate, not fixed — outside the touch set; the I121 docs
  gate covers only this iteration's claims.

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the default flip itself (I95's default-off was a
   ship-state; the plan rules the flip — the Grounds cites both).
2. OQ-2 (frozen): ratify the I70-shaped ladder move (the registries in
   settings.rb; the module delegates; the seat/helper byte-unchanged apart
   from comments).
3. OQ-3 (frozen): ratify the sole-carrier ruling (no flipper leg; the
   accepted mid-driving staleness tail; the flipper stays a space file the
   driver/owner owns).
4. OQ-4 (frozen): ratify the two-leg rig staging (the parity surface pins
   the I95-off opted-out shape; TOOLS `af3bf2d7…` holds via staging).
5. OQ-5 (frozen): ratify the default-seat proof shape (the eval'd predicate
   + the register composition + the live launch leg; no new tmux probe).
6. OQ-6 (frozen): ratify the declared pin move (one I95 gate pin, the
   foreign-assert re-seat, discrimination preserved).
7. Watch: the lane-seat wire-golden BODY red is the recorded `<cwd>` class —
   the judge re-proves at the canonical seat (the probe arm measured TOOLS
   exact there; the BODY is `d7bb1b19…` at `repos/tart`).
8. Watch: judge the lane against the CONTRACT, not byte-against the probe
   (`probe/I121-loop-default-on` @ `0239a73` is one valid shape; the
   reference delta is `git diff a3bea81 0239a73`).
9. Watch: the live launch leg spawns REAL `bin/tart -p` children — a
   transient cold failure re-runs cold before adjudicating (the standing
   practice; the leg measured 0.37 s warm at the probe).
10. Backlog candidates for the driver's index update at verdict-landed (NOT
    lane work): the stale I70-era subagents README sentence (README
    :363-367); `model-change-recording` + the listing's boot-facts
    fallback-tier residual + `mcp-print-reactor` stand (the I120 list).
11. For the DRIVER (post-integration, owner-paced — the I70 checkpoint
    precedent): the owner's interactive test-drive of the default boot in a
    SPACE (e.g. this one) is the live confirmation that `/loop` resolves and
    `.tart/agents` self-heals at session start; the one-line revert is
    `{"architect_loop": false}` or `<IDENTITY>_ARCHITECT_LOOP=0`.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`tmp/i121/prompt-core.md`**
  (500 lines, 29,271 bytes; built by `tmp/i121/build-prompt.rb`): the lane
  header composed fresh (the one-lane intro + base + the do-not-touch
  rulings incl. the flipper), the dispatch.md "Lane-prompt template"
  operating rules VERBATIM (`tmp/i121/phase-rules.md` — extracted from the
  9.9.3 architect-discuss skill's dispatch.md :533-591, byte-identical to
  I119's/I120's extraction, diff-verified this session; inserted by
  concatenation, never interpolated), the scratch report path
  `build/I121-loop-default-on-core/report.md`, the ground rules (guard law),
  the frozen 10-path may-touch list, the must-not list, the measured
  spec-time facts (probe 1829, base 1822, the five base REDs, the `<cwd>`
  seat class), the ten hazards, the exact verification commands, + the frozen
  Specification extracted from the arch file verbatim (headings downshifted
  one level; the ```lanes fence included). The record form `### core` + body
  at `tmp/i121/prompt-record.md` was recorded via `architect section
  loop-default-on prompt --from tmp/i121/prompt-record.md` (REPLACE; commit
  `a54c02c`, the freeze SHA). The recorded `### core` subsection re-extracted
  and byte-compared against the scratch: IDENTICAL (rstrip-equal; the
  extraction boundary is the `"## Builder Report"` heading).
- Section scratch sources: `tmp/i121/grounds.md`,
  `tmp/i121/SPEC-head.md` (Specification + the ```lanes fence),
  `tmp/i121/AC-prose.md` + the nine gate bodies at `tmp/i121/gates121/*.cmd`
  (cold-verified at the base — 4G/5R — and at the probe arm — 9G at the
  canonical seat) → assembled into the ```gates fence by
  `tmp/i121/build-ac-fence.rb` (ROUND_TRIP_OK gates=9) →
  `tmp/i121/AC-full.md`.
- Post-landing: the driver provisions (no `--base` needed — the integration
  branch IS the checked-out branch at `a3bea81`), copies the prompt to
  `build/I121-loop-default-on-core/prompt.md`, dispatches lane `core` as a
  TART SUBAGENT (effort HIGH) into `build/I121-loop-default-on-core/wt`,
  judges + merges `--into project/pi-1.6-merge`. The judge may diff the lane
  against the probe `probe/I121-loop-default-on` @ `0239a73` (LOCAL, at
  `tmp/i121/wt`) — the pre-verified arm; tear the worktree + the probe branch
  down post-integration. The flipper space-file edit is NOT lane work and NOT
  required by the ruling (the sole-carrier decision) — the driver/owner may
  optionally note the ruling in the flipper's header at their pace.
