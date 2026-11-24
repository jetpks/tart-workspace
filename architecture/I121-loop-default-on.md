# I121: loop-default-on

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I121 grounds — loop-default-on (lane `core` repo tart)

## Standing frame (facts, cited)

Plan `notes/plan-20261124T072500Z-provider-swap.md` ENTRY 2 — iteration
`loop-default-on`, repo **tart**, ONE lane `core`. Base = **`a3bea81`** = the
ENTRY 1 (I120 provider-swap) integrated tip on `project/pi-1.6-merge`
(local = the branch; integrate lands there; **NO PUSH**). Tree clean this
session; no owner-state swap. fast-llm 0.10.0 FROZEN. Binding digests:
`notes/spec-digest-20261124T080640Z-provider-swap.md` (I120 — its
conventions ALL carried forward) beneath
`notes/spec-digest-20261123T202854Z-env-templates.md` (I119).

## The gap (the defect family, one root cause)

tart ALREADY ports the full I95 architect-loop driver-mode surface —
`lib/tart/architect_loop.rb` (686 lines at the base): the `/loop` user
command AND the `architect_loop` tool (`lib/tart/tools/architect_loop.rb`,
`architect_compact.rb`), the driver-playbook install, the
`<spaceRoot>/.tart/agents/` generation (write-if-changed, self-cleaning),
loud spawn-contract validation, the session_start reset+regenerate handler,
and the builder guard on the I47 tool_call channel. But it registers ONLY
when the settings row `architect_loop` / the `<IDENTITY>_ARCHITECT_LOOP`
env tier is on — **default OFF**:

- The seat: `bin/tart:498-500` — `if architect_loop_enabled?(settings,
  identity)` around the ONE `ArchitectLoop.register(hooks:, cwd: workdir,
  …)` call, inside the INTERACTIVE boot (beside Memory/Herdr/Subagents,
  BEFORE `build_tools` :502 so the tools merge into the loadout).
- The helper: `bin/tart:744-746` (def at :744; the comment block :736-743) — a pure delegation to the module.
- The predicate: `lib/tart/architect_loop.rb:186-196` —
  `enabled?(settings, identity:, env:)` reads the env tier via
  `Identity.env_key(identity, "ARCHITECT_LOOP")`, else the settings row,
  else OFF; on spellings exactly true/"true"/"1".
- The PRINT boot never registers (I95 A-Law 1; the register string appears
  exactly twice in bin/tart — the site :499 and the delegation :745;
  measured `grep -c 'ArchitectLoop' bin/tart` = 2, both interactive-side).

So on every default boot the `architect_loop` tool is ABSENT from the wire
and `/loop` does not resolve — an architect session running IN tart cannot
launch the loop natively and must install the driver playbook by hand (the
2026-11-24 provider-swap launch deviation, plan ENTRY 2). The fix is the
gate default, nothing else: I95's own "Deliberately excluded" list names
"Default-ON for the new module (a follow-up owner call, **the I70
subagents flip precedent**; default-off keeps every settled digest trivially
frozen at base)" — a ship-state, not a frozen ruling; the plan (owner) now
rules the flip.

## The flip pattern (I70, the standing precedent — the exact shape)

`architecture/I70-subagents-default-on.md`: the default flip = (a) the ONE
DEFAULTS literal (`"subagents" => true`) + the RESOLUTION_ENV entry, the
ladder (env > file > default, `resolve_setting` with the I70
false-presence cure — a PRESENT file false beats the default, settings.rb
:172-189) + a bin/tart predicate reading the resolved value
(`resolved == true || "true" || "1"` — every other value, "0"/"false"
included, opts out); (b) the comment blocks move with the flip ("they move
with the flip" — I70 Grounds); (c) the rig parity surface stages the
explicit OPT-OUT on TWO legs (the I70 R3 staging law): `stage_tart_home`
writes the staged settings.json ALWAYS with `"subagents" => false`
(runner.rb :386-421) AND `tart_command` stages the identity-namespaced env
row `"#{prefix}SUBAGENTS" => "0"` (runner.rb :616-639) for the
non-compaction boots whose staged file `hide_staged_settings` moves aside
(:423-429, the [Context] listing); (d) the default-on shape is proven by
NEW gates, never by riding a parity path ("the runner OWNS explicit
staging; no parity path rides the app default").

## The seams (measured at `a3bea81` this session)

- `lib/tart/settings.rb` — `DEFAULTS` :46-75 (carries `memory => false`,
  `subagents => true`; NO `architect_loop` key today), `RESOLUTION_ENV`
  :93-106 (no entry), `resolve_setting` :172-189 (the three-source ladder,
  raw env values, the I70 false-presence cure comment). `Settings.load`'s
  `known = DEFAULTS.keys + %w[defaultTools]` (:131) — today a user's
  `{"architect_loop": true}` row draws an "unknown settings key" diagnostic;
  post-flip the row becomes KNOWN (the I70 subagents known-key pin
  precedent, settings_test :95-112).
- `lib/tart/architect_loop.rb` — `enabled?` :186-196 (module-local ladder;
  the I95 lane kept it out of settings.rb because settings.rb sat outside
  I95's frozen touch set — that exclusion ended, the ladder moves home with
  the flip); the module docblock :25-31 names "default-off".
- `bin/tart` — the seat :492-500 (comment block + the register call), the
  helper :736-746 (comment block + the delegation). The interactive boot's
  `settings` is `Settings.load(cwd: workdir).settings` (the resolved,
  DEFAULTS-merged hash; :276-277 the print arm, :399-400 the interactive
  arm).
- The I47 Hooks seam (frozen): `register_tool` merges registered tools
  LAST (same-name override), `register_command` (builtins win,
  `dispatch_registered` hands the arg string), `on("session_start")`,
  `on_tool_call` block semantics. NO MOTD row (I95 A-Law 1 — tools + a
  command, like subagents; registered commands render nowhere in the
  MOTD).
- The rig: `gems/tui-split-rig/lib/tui_split_rig/runner.rb` —
  `stage_tart_home` :386-421, `tart_command` :590-639,
  `hide_staged_settings` :423-429; the I70 staging pins
  `gems/tui-split-rig/test/scenario_test.rb` :336-380.
- The I95 pins that MOVE (declared, discrimination preserved):
  `test/architect_loop_test.rb:76-92` — the ONE gate pin
  `test_gate_is_default_off_with_settings_and_env_tiers` (its "foreign
  identity tier never reads" assert re-seats over a staged file opt-out:
  under default-on the DEFAULTS tier answers on, so the foreign-tier
  discrimination needs the opt-out row to stay observable).
- The live-family harness (`test/architect_loop_test.rb:826-860`):
  `build_live_harness` registers the module explicitly (the I95 legs keep
  that byte-unchanged; the I121 legs gain a `gate_settings: :default` arm
  composing the register-site shape over a DEFAULT boot's resolved
  settings).

## Measured wire + suite facts (this session, cold, both arms)

- The standing wire-golden gate at the BASE (`repos/tart @ a3bea81`):
  BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + the params digest `d4cc39c6…` +
  SESSION_GOLDEN all EXACT (the canonical-seat run; the gate body carried
  from I120's fence with era swaps only). At the PROBE ARM (the flip +
  the rig staging, `probe/I121-loop-default-on` @ `0239a73`) at the
  canonical seat: **identical — TOOLS `af3bf2d7…` EXACT** — the staged
  `ARCHITECT_LOOP=0`/`architect_loop=false` opt-out is what keeps the
  parity wire frozen through the flip (the I70 law, second application).
- The suite count is a FINDING: **1822** at the base (suite-par,
  `arm=loop-default-on`, 0F/0E/5S wall 36.8 s) / **1829** at the probe arm
  (+7 pins: architect_loop 4 net / settings 1 / launcher 1 / rig scenario
  2; wall 42.0 s). suite-par is count-agnostic by construction.
- The default PRINT wire at a default home (measured at both arms via the
  new gate's print leg): tools exactly `read bash edit write subagent` —
  subagents ON (the I70 flip, print registers), architect tools NEVER
  (the I95 interactive-only law, unchanged by this flip).
- The builder guard arms through the register (the existing I95 pin
  `test_the_guard_blocks_through_the_registry_gate_inside_a_lane_worktree`
  :433-464 covers the armed behavior given registration; the I121 seat pin
  composes predicate→register→guard so the default boot's arming is
  proven end to end hermetically).

## The SPACE-side residue (ruled here; NOT repo code)

The z.ai window flipper `bin/model-window.fish` (a SPACE file) rewrites
`architect.yaml` + `.pi/agents/architect-*.md` only — pi-era targets; its
header: "the yaml drives fresh sessions … the agent files drive the
RUNNING coordinator's spawns … In-flight sessions keep their spawn-time
provider; that's accepted tail cost, not a bug." tart reads `.tart/agents`
(I49 project tier; owner ruling 3 — tart never reads/writes `.pi/agents`
anywhere). At plan time the generated `.tart/agents/architect-*.md`
frontmatter is STALE — measured this session: `.tart/agents/architect-spec.md`
says `model: zai/glm-5.3` while `architect.yaml` says `openrouter/*`
(post-`b1d1ffe`) — precisely because no gate-on session has regenerated it
since the flipper's commit.

**Ruling (frozen here):** the generator is the SOLE tart-side carrier —
the session_start handler ALREADY regenerates the role files
write-if-changed from `architect.yaml` at every gate-on session start
(fresh/resume//new), and both launch surfaces pre-flight regenerate before
the first spawn (`generate_agent_files` inside `/loop`, the
`architect_loop` tool). The flipper grows NO `.tart/agents` leg (a fish
re-implementation of the generator would be a second carrier that can
drift; the flipper's own in-flight tail-cost law already accepts the one
residual: a session ALREADY driving when the window flips keeps its
spawn-time routing until its next session start or `/loop` launch — the
accepted tail). Post-flip every default interactive session in a space
regenerates at boot, so the stale frontmatter self-heals. The lane NEVER
commits space files; the flipper itself stays untouched.

## The frozen laws this flip must not disturb (I95 + standing)

- NO driver-playbook TEXT changes — the I95 port stands verbatim
  (`lib/tart/tools/**` byte-identical; the playbook composer and every
  carried pi string untouched — the scope gate's byte-law).
- Ruling 3 (I95): NO `.pi/agents` read or write anywhere in tart.
- The print boot never registers (I95 A-Law 1) — unchanged, re-pinned.
- Driver mode is never inherited (the session_start reset) — unchanged.
- The I47 seam semantics, the I48/I78/I94 subagents machinery, the
  compaction customInstructions carry (A-Law 7), the I119/I120 endpoint +
  resolver seams — all untouched (the scope gate's MUST-NOT list).
- The parity surface: every wire/session digest holds EXACT at the lane
  tree via the staged opt-out (never by riding the default).

## Deliberately excluded (do not build)

- Any flipper edit (the ruling above) — a space-file change the
  driver/owner executes OUTSIDE the lane, if at all.
- Any change to the register-site `if` shape, the helper delegation, the
  module's surfaces, the playbook, or the guard — the flip is the gate
  arithmetic ONLY (+ its comments, + the rig staging, + the pins/docs).
- No MOTD row for the module (I95 ruling stands).
- No subagent-children (print boots) change — children never register the
  module by construction; the I48 closed child-env pick list is untouched.
- No new tmux probe bin — the default-seat proof is the eval'd-bin/tart
  predicate + the register composition + the live-family launch leg (the
  footer-window gate idiom for the seat; the real-TUI default boot is the
  owner's post-integration test-drive domain, the I70 checkpoint
  precedent). A probe bin adds cold-reliability surface and closes zero
  additional defects — declared exclusion.
- The I70-era stale README sentence about subagents ("OPT-IN and OFF by
  default", README :363-367) is a DISCOVERED pre-existing docs defect
  outside this lane's touch set — recorded for the backlog, not fixed here
  (scope discipline; the I121 docs gate covers only this iteration's
  claims).

## Open questions for the judge

1. Ratify the default flip itself — I95's default-off was a ship-state
   (its own exclusion list names the flip as the follow-up); the plan
   rules it here.
2. Ratify the I70-shaped ladder move (DEFAULTS/RESOLUTION_ENV in
   settings.rb; the module's `enabled?` delegates; the bin/tart seat and
   helper byte-unchanged apart from comments).
3. Ratify the sole-carrier ruling (no flipper leg; the accepted
   mid-driving staleness tail; the flipper stays a space file, untouched
   by the lane).
4. Ratify the two-leg rig staging (the parity surface pins the I95-off
   opted-out shape; the wire digests hold via staging, never via the
   default).
5. Ratify the default-seat proof shape (no new tmux probe; the eval'd
   predicate + composition + live launch leg) and the declared pin move
   (the one I95 gate pin, discrimination preserved).

## Specification

# I121 specification — loop-default-on (lane `core` repo tart)

## Objective

Make the I95 architect-loop driver-mode surface an official, DEFAULT part
of tart: flip the gate default ON in the exact I70 subagents-default-on
shape — the settings row `architect_loop` and the `<IDENTITY>
_ARCHITECT_LOOP` env tier become overrides ("1"/"true" on, "0"/"false"
off — every non-on value opts out), a default interactive boot registers
the `/loop` command + the `architect_loop`/`architect_compact` tools + the
builder guard + the session-start role-file regeneration, the print boot
never registers (unchanged), and every rig parity path stages the
explicit opt-out so the frozen wire digests hold. The 2026-11-24
manual-install deviation becomes the native path: `/loop --from <plan>`
on a default boot installs the driver playbook and driving begins
in-turn. Nothing else moves — the I95 port stands verbatim (no
driver-playbook text changes), and the space-side flipper ruling (the
generator is the sole tart-side carrier) is recorded, not implemented, by
this lane.

## Base, lanes, and driver notes (exact)

- Lane `core`: repo **tart**, base **`a3bea81`** (the I120 integrated tip
  on `project/pi-1.6-merge`; local = the branch = the checked-out tip;
  integrate lands on `project/pi-1.6-merge`; **NO PUSH** — the owner lands
  PRs). Provision needs no `--base` (the integration branch IS the
  checked-out branch). Scratch: `build/I121-loop-default-on-core/`
  (prompt copy + scratch/** + report.md).
- The delivered arm is PRE-VERIFIED (the I119/I120 discipline): the
  reference implementation + the full pin set lives at the LOCAL probe
  branch **`probe/I121-loop-default-on` @ `0239a73`** (worktree
  `tmp/i121/wt`, the space's gitignored tmp/); all NINE gates GREEN at
  the CANONICAL seat with the probe staged (seat restored byte-clean,
  porcelain 0); teardown POST-INTEGRATION. Judge the lane against THIS
  contract, not byte-against the probe (the reference delta is
  `git diff a3bea81 0239a73`).
- Standing routing (`architect.yaml`): the flipper's commit governs at
  spawn time (at plan time openrouter/z-ai/*); no plan-level pins.

## The contract (one lane, five laws)

### L1 — the flip (lib/tart/settings.rb + lib/tart/architect_loop.rb)

- `settings.rb` DEFAULTS gains `"architect_loop" => true` (the I70
  comment shape: default on; opt-out via the settings row
  `{"architect_loop": false}` or the `<IDENTITY>_ARCHITECT_LOOP` env tier —
  any non-on value; "1"/"true" stay the on spellings) and RESOLUTION_ENV
  gains `"architect_loop" => "ARCHITECT_LOOP"`. The row becomes a KNOWN
  settings key (no unknown-key diagnostic — the I70 subagents known-key
  precedent). NO other registry, ladder, or schema change:
  `resolve_setting` (with its I70 false-presence cure — a PRESENT file
  false beats the default) is consumed as-is.
- `architect_loop.rb`'s `enabled?(settings, identity:, env:)` RE-SEATS to
  the subagents-gate idiom: `resolved = Settings.resolve_setting(
  "architect_loop", settings, identity:, env:)` then the on-spellings
  predicate (`resolved == true || "true" || "1"`). The signature is
  UNCHANGED (bin/tart's helper and the pins call it). The module
  docblock's "default-off" sentence rewords to the default-on law.
- `bin/tart`: the register call site and the `architect_loop_enabled?`
  helper are BYTE-UNCHANGED apart from their comment blocks, which reword
  to the default-on law (the I70 precedent — "they move with the flip").
  Exactly ONE `ArchitectLoop.register(` site remains (the interactive
  boot), gated by `architect_loop_enabled?(settings, identity)`.

### L2 — the print law (unchanged, re-pinned)

The print boot NEVER registers the module (I95 A-Law 1): no register
site, no tools, no command, no guard — pinned at the REAL launcher (a
default-home `bin/tart -p` boot over the MockLLMServer: the wire tools
are exactly `read bash edit write subagent` — subagents ON per I70,
architect tools ABSENT). Subagent children (print boots) are unaffected
by construction; the I48 closed child-env pick list is untouched.

### L3 — the parity surface: the two-leg staged opt-out (the I70 R3 law,
second application)

- `stage_tart_home` (rig runner.rb): the always-written staged
  settings.json carries `"architect_loop" => false` beside
  `"subagents" => false`; the compaction rows still ride ONLY the
  context_window scenarios (byte-identical staged bytes when present).
- `tart_command`: the staged env gains `"#{prefix}ARCHITECT_LOOP" => "0"`
  (identity-namespaced like every staged key) for the non-compaction
  boots whose staged file `hide_staged_settings` moves aside.
- NO parity path rides the app default; the wire-golden BODY
  `d7bb1b19…` + TOOLS `af3bf2d7…` + params + session digests hold EXACT at
  the lane tree (measured GREEN at the probe arm at the canonical seat).
  Staging pins in `scenario_test.rb` mirror the I70 pins (the settings
  row; the identity-namespaced env row with the cross-spelling refuted).

### L4 — the pins (one declared move + the /loop_default family; every
name-filtered leg asserts runs > 0 with a floor)

- The DECLARED MOVE (discrimination preserved):
  `test_gate_is_default_off_with_settings_and_env_tiers`
  (architect_loop_test :76-92) re-seats to
  `test_loop_default_gate_is_default_on_with_both_direction_tier_overrides`
  — default on; both file spellings ("0"/"false") and the env tier
  override BOTH directions; env beats file both ways; the identity
  namespacing; the "on"-is-not-on discrimination carried; and its
  foreign-identity assert re-seats over a staged file opt-out (under
  default-on the DEFAULTS tier answers on, so the foreign-tier
  discrimination needs the opt-out row to stay observable).
- NEW (the `loop_default` name-filter token, one stable token):
  - `test_loop_default_seat_registers_the_surface_and_arms_the_guard` —
    the register-site composition: the module predicate over a DEFAULT
    boot's resolved settings (`Settings.load` over a staged home with NO
    architect_loop row, no env) gates the one register call; the two
    tools + `/loop` land; the builder guard blocks a git-write bash call
    in a lane-worktree cwd with the carried denial; the SAME composition
    over an opted-out boot's resolved settings registers NOTHING.
  - `test_loop_default_session_start_regenerates_role_files_write_if_changed`
    — a default-gated session start regenerates the role files from a
    staged architect.yaml: a PRE-STAGED STALE spec file (a different
    provider pin — the 2026-11-24 residue shape) is rewritten to match the
    yaml; an IDENTICAL narrator file is byte-untouched with its mtime
    unchanged; the other roles generate.
  - `test_loop_default_loop_command_launch_installs_and_driving_begins_in_turn`
    — the live-family e2e: `build_live_harness(space, gate_settings:
    :default)` composes the register-site shape over a default boot's
    resolved settings (the I95 legs' explicit-register arm stays
    byte-unchanged); `/loop --from <plan>` through the registered command
    handler prints pi's engaged notice byte-carried and installs the
    composed playbook; the driver's FIRST request spawns the real
    `architect-spec` child (async, the routing pin, the role timeout) —
    the first child in flight before the turn ends (the
    never-idle-first-spawn law) — and the child settles terminal
    (`assert_run_terminal`, pid reaped).
  - `test_loop_default_architect_loop_is_a_known_key_resolving_env_over_file_over_default`
    (settings_test) — the I70 subagents known-key pin shape: no
    unknown-key diagnostic; the DEFAULTS tier on; the file opt-out; the
    env tiers both directions; env over file.
  - `test_loop_default_print_boot_never_registers_the_architect_tools`
    (launcher_smoke_test) — L2's real-launcher pin (the request_count
    peek first — the drains hazard).
  - The rig staging pins (scenario_test, filter `/architect_loop/`):
    the staged settings row + the identity-namespaced env opt-out, and
    the existing `stage_tart_home` pin gains the row assert.
- The suite count is a FINDING: 1822 at the base / 1829 at the probe arm
  (never a target; suite-par prints it).

### L5 — docs

- README gains an `## Architect loop` section: the default-on law, the
  surfaces (`/loop` + the two tools + the builder guard + the
  session-start role-file regeneration), the opt-out tiers (the settings
  row + the identity-namespaced env, both spellings), the print-never
  law, and the space requirement (space.yaml + architect.yaml).
- CHANGELOG Unreleased→Changed carries the flip entry (default-on, the
  opt-out, the print-never law, the ladder move).

## Frozen expectations (do not redesign)

- NO driver-playbook TEXT changes: `lib/tart/tools/**` byte-identical to
  the base (the scope gate's byte-law); every I95-carried string stands.
- The I47 Hooks seam, the I48/I78/I94 subagents machinery, the I49
  profile contract, the compaction carry, the I119/I120 endpoint +
  resolver seams, the models catalog, the MCP seam, the print path, the
  schemas/shapes, Gemfile/lock/spec, the rig's scenarios + bins: all
  UNTOUCHED (the scope gate's MUST-NOT list).
- The wire/session digests hold EXACT via the L3 staging (never via the
  default); the lane-seat wire-golden BODY red is the recorded I105-F9
  `<cwd>` class — the judge re-proves at the canonical seat.
- The one-lane revert (the safety path, the I70 precedent): a settings row
  `{"architect_loop": false}` or `<IDENTITY>_ARCHITECT_LOOP=0` restores
  the I95-off shape on any boot.

## Named exclusions (Constraints, itemized)

- NO flipper edit (the Grounds ruling: the generator is the sole
  tart-side carrier; the flipper is a space file the driver/owner owns —
  the lane never commits space files).
- NO new tmux probe bin; the default-seat proof is L4's composition +
  launch legs (the footer-window eval idiom at the gate level).
- NO subagents-gate change, NO memory-gate change, NO MOTD row, NO child
  -env change, NO new gems/threads.
- NO scenario-content edits (`gems/tui-split-rig/scenarios/**` untouched).
- NO `.pi/agents` read or write anywhere (I95 ruling 3).
- NO change to the I70-era stale subagents README sentence (outside the
  touch set; recorded for the backlog).

## Output format

Builder Report per the standing template: the one-paragraph result, the
suite summary line (the count printed, never targeted), the gate
one-liners table (EVERY frozen gate — an absent gate is a REJECT-class
violation), the itemized deviation list (the flip itself, the declared
pin move, the foreign-assert re-seat, the two-leg staging), residual
risks.

## Tool guidance

Read-only grounding first: `lib/tart/settings.rb` (DEFAULTS/
RESOLUTION_ENV/resolve_setting), `lib/tart/architect_loop.rb` (`enabled?`,
`register`, `generate_agent_files`, `run_loop_command`,
`install_driver_mode`), `bin/tart:492-505` + `:736-746` (the seat + the
helper), `test/architect_loop_test.rb` (the gate pin :76-92, the guard
pin :433-464, the live harness :826-860), `test/settings_test.rb:95-112`
(the known-key pin shape), `test/launcher_smoke_test.rb` (smoke_env +
the print-boot pins), `gems/tui-split-rig/lib/tui_split_rig/runner.rb`
(:148-172 boot_session, :386-429 stage_tart_home/hide, :590-639
tart_command), `gems/tui-split-rig/test/scenario_test.rb:336-380` (the
I70 staging pins),
`architecture/I70-subagents-default-on.md` (the flip pattern) +
`architecture/I95-loop-parity.md` (the module laws). Then edit; run the
suite EARLY — right after the settings/module flip, before the rig
staging — to enumerate any blast-radius miss (a test OUTSIDE the
whitelist breaking on the flip is STOP-and-disclose, the judge
adjudicates).

## Boundaries

Touch set (the scope gate's whitelist, exactly — 10 paths):
`lib/tart/settings.rb`, `lib/tart/architect_loop.rb`, `bin/tart`
(comment rewords only — the seat and the helper bodies byte-unchanged),
`gems/tui-split-rig/lib/tui_split_rig/runner.rb`,
`gems/tui-split-rig/test/scenario_test.rb`, `test/architect_loop_test.rb`,
`test/settings_test.rb`, `test/launcher_smoke_test.rb`, `README.md`,
`CHANGELOG.md`. Must-differ: `settings.rb`, `architect_loop.rb`,
`runner.rb`, `scenario_test.rb`, `architect_loop_test.rb`,
`settings_test.rb`, `launcher_smoke_test.rb`, `README.md`,
`CHANGELOG.md` (bin/tart may differ comments-only). Must-not-touch
(pinned by the scope gate): `lib/tart/tools/**` (the playbook byte-law),
`lib/tart/hooks.rb`, `lib/tart/subagents*`, `lib/tart/child_env.rb`,
`lib/tart/compaction.rb`, `lib/tart/agent/**`, `lib/tart/commands.rb`,
`lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/schemas/**`,
`lib/tart/shapes/**`, `lib/tart/models*`, `lib/tart/endpoints.rb`,
`lib/tart/config_value.rb`, `lib/tart/render/**`, `lib/tart/mcp*`,
`lib/tart/memory.rb`, `lib/tart/herdr.rb`, `lib/tart/session_sink.rb`,
`lib/tart/skills.rb`, `lib/tart/prompts.rb`, `lib/tart.rb`, Gemfile,
Gemfile.lock, tart.gemspec, bench/, Rakefile, test/support/,
`gems/tui-split-rig/scenarios/**`, `gems/tui-split-rig/bin/**`,
`gems/tui-split-rig/lib/tui_split_rig/scenario.rb`,
`gems/tui-split-rig/test/sweep_test.rb`,
`gems/tui-split-rig/test/oracle_bin_test.rb`, and every other path.

## Lane plan

- id: core
  repo: tart
  base: a3bea81
  integration_branch: project/pi-1.6-merge
  effort: high
  lanes_required: 1
  rationale: the code deltas are small (two registry entries, one
    predicate re-seat, two staging rows, comment rewords) but the audit
    surface is the flip's whole blast radius — every default-implicit
    boot path (the wire digests, the rig parity family, the print pins)
    must stay frozen via the staging, the one moved pin must keep its
    discrimination, and the live launch leg must stay hermetic and
    reliable cold.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/settings.rb
    - lib/tart/architect_loop.rb
    - bin/tart
    - gems/tui-split-rig/lib/tui_split_rig/runner.rb
    - gems/tui-split-rig/test/scenario_test.rb
    - test/architect_loop_test.rb
    - test/settings_test.rb
    - test/launcher_smoke_test.rb
    - README.md
    - CHANGELOG.md
  effort: high
```

## Effort call

High — not for code volume but for frozen-surface discipline: the flip
moves every default boot's wire shape, so the proof burden is the
staging's exactness (any drift in the staged settings bytes fails the
s-family), the moved pin's discrimination, and the live launch leg's
cold reliability (real children, the CHILD_BELT_S budgets).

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
`architect rehearse loop-default-on` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze loop-default-on` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse loop-default-on` — before the freeze, while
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
subsection per lane. A copy is written to build/I121-loop-default-on-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section loop-default-on prompt --append --lane <lane> --from build/I121-loop-default-on-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I121-loop-default-on-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence loop-default-on --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section loop-default-on verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify loop-default-on`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
