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

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **9 gates — 4 standing carried from
the I120 frozen fence with era swaps only (`suite-par`, `wire-golden`,
`seam-bench`, `oracle-pins`; the arm label swaps to `arm=loop-default-on`,
the cache/wire scratch era-swaps `t120*`→`t121*`) + 5 new** (the flip's
own discriminators + the scope/docs guard). The carried gates keep their
standing semantics: suite-par is count-agnostic (0F/0E + coverage
runs==enum + wall ≤150 s; the count is a FINDING — **1822** measured at
the base, **1829** at the probe arm, never a target), wire-golden pins
BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + the params digest `d4cc39c6…` +
the session golden EXACT at the canonical seat (the lane-seat BODY red is
the recorded I105-F9 `<cwd>` class — re-prove at the canonical seat,
never amend), seam-bench the `SEAM_BENCH_SENTINEL`, oracle-pins the
environment-static guard.

**The designed-RED vector (5, every one verified RED-for-the-right-reason
at the base `a3bea81` by direct cold runs this session):**
`loop-default-law` ("the DEFAULTS row did not flip: nil"),
`loop-default-boot` ("the default boot resolved settings answer OFF (the
flip did not land)" — leg 1, the register-site composition; the gate's
print leg is GREEN at base, the regression pin), `loop-launch-e2e`
("architect_loop pins runs=0 (want >=4; 0 = filter empty, declared-new)"),
`loop-rig-staging` ("staging pins runs=1 (want >=3)" — only the pre-existing
stage pin matches at base; the staging legs are declared-new),
`scope-docs` ("README carries no Architect loop section"). The four
standing gates are GREEN at the base (suite-par `runs=1822` 0F/0E/5S wall
36.8 s; wire-golden body+tools+params+session exact; SEAM_BENCH_SENTINEL;
ORACLE_PINS_OK). At the PRE-VERIFIED probe arm
(`probe/I121-loop-default-on` @ `0239a73`, the canonical seat staged): all
NINE GREEN — `LOOP_DEFAULT_LAW_OK`, `LOOP_DEFAULT_BOOT_OK`,
`LOOP_LAUNCH_E2E_OK legs=6 (gate 4 / settings 1 / launcher 1)`,
`LOOP_RIG_STAGING_OK legs=3`, `SCOPE_DOCS_OK touch_set=10
register_sites=1 playbook_text=byte_identical docs=2`,
`SUITE_PAR_OK arm=loop-default-on runs=1829` (0F/0E/5S wall 42 s),
`WIRE_GOLDEN_OK body+tools+params+session=exact` (TOOLS `af3bf2d7…` — the
staged opt-out keeps the parity wire frozen through the flip),
`SEAM_BENCH_SENTINEL`, `ORACLE_PINS_OK`.

**AC1 — a DEFAULT boot registers the loop surface, hermetically at the
default seat.** With NO settings row and NO env tier, the module
predicate over a default boot's resolved settings answers ON
(`Settings::DEFAULTS["architect_loop"] == true`; the bin/tart seat helper
— eval'd source, the footer-window gate idiom — agrees), and the
register-site composition (the module predicate gating the ONE register
call, bin/tart's exact `if` shape) lands the full surface: the
`architect_loop` + `architect_compact` tools on the hooks registry, the
`/loop` command, and the builder guard ARMED (a git-write bash call in a
lane-worktree cwd blocks with the I95-carried denial; a plain cwd is
outside this pin's seat — the existing I95 guard pins cover the
outside-worktree pass-through, byte-unchanged). The opted-out seat (the
SAME composition over an explicit `{"architect_loop": false}` row)
registers NOTHING. Gates: `loop-default-law`, `loop-default-boot` (leg 1).

**AC2 — both-direction overrides, the ladder, the identity namespacing.**
The settings row and the env tier override BOTH directions: file
`false`/`"0"`/`"false"` opts out; env `"1"`/`"true"` turns on and BEATS an
off file row; env `"0"`/`"false"` opts out and BEATS an on file row; the
env tier rides the identity namespace (`PI_`/`TART_`, never the other
identity's spelling — the discrimination re-seated over a staged file
opt-out so it stays observable under default-on); the "on" spelling
stays off (the carried I95 discrimination); the resolution lives in
`Settings.resolve_setting` (env > file > default, the I70 false-presence
cure) with the DEFAULTS/RESOLUTION_ENV registries in settings.rb and the
module predicate delegating. The row is a KNOWN settings key (no
unknown-key diagnostic — the I70 known-key precedent, pinned in
settings_test). Gate: `loop-default-law` (+ the settings legs of
`loop-launch-e2e`).

**AC3 — the print boot never registers.** A default-home `bin/tart -p`
boot (NO settings.json at all) answers the wire tools exactly
`read bash edit write subagent` — subagents ON (the I70 flip, print
registers), architect tools NEVER (the I95 interactive-only law,
unchanged by this flip). GREEN at the base (the regression pin) and must
stay GREEN at the lane tree. Gate: `loop-default-boot` (leg 2) + the
launcher leg of `loop-launch-e2e`.

**AC4 — the session-start regeneration, write-if-changed, against a
staged yaml.** A default-gated session start (fresh) regenerates the
role agent files under `<spaceRoot>/.tart/agents/` from the staged
`architect.yaml`: a PRE-STAGED STALE file (a different provider pin —
the measured 2026-11-24 residue shape: `zai/glm-5.3` frontmatter against
an `openrouter/*`-era yaml) is REWRITTEN to match the yaml; an IDENTICAL
file is byte-untouched with its mtime unchanged (write-if-changed); the
remaining roles generate. The regeneration is the SOLE tart-side carrier
for the flipper-era staleness (the Grounds ruling: no flipper leg; the
flipper stays a space file). Gate: `loop-launch-e2e` (the regen leg).

**AC5 — the end-to-end default launch.** On a default-gated live harness
(the register-site composition over a default boot's resolved settings —
the I95 legs' explicit-register arm byte-unchanged), `/loop --from
<plan>` through the registered command handler prints pi's engaged
notice byte-carried, installs the composed driver playbook (the
module-state text equals the composer's output), and DRIVING BEGINS
IN-TURN: the driver's first request spawns the real `architect-spec`
child (async, the routing model pin, the role timeout — a REAL
`bin/tart -p` child through the real Manager over the generated
project-tier profile), the first child in flight before the turn ends,
and the child settles terminal with its pid reaped. The 2026-11-24
manual-install deviation is the native path. Gate: `loop-launch-e2e`
(the launch leg).

**AC6 — the parity surface: explicit staging, the frozen digests hold.**
Every rig parity path stages the explicit opt-out on BOTH I70 legs:
`stage_tart_home` writes the staged settings.json ALWAYS carrying
`"architect_loop" => false` (beside `"subagents" => false`; the
compaction rows still ride ONLY the context_window scenarios,
byte-identical when present), and `tart_command` stages the
identity-namespaced env row `PI_/TART_ARCHITECT_LOOP=0` (the
non-compaction boots' staged file is moved aside). No parity path rides
the app default. The wire-golden BODY/TOOLS/params/session digests hold
EXACT at the lane tree (measured GREEN at the probe arm at the canonical
seat: TOOLS `af3bf2d7…` through the flip). Gates: `loop-rig-staging` +
`wire-golden`.

**AC7 — the standing guards + the static laws + scope + docs.** The
standing battery holds (suite-par count-agnostic with the count printed —
1822 base / 1829 probe arm, a FINDING; seam-bench; oracle-pins), the
integrated diff vs `a3bea81` touches EXACTLY the frozen 10-path touch
set (bin/tart comment-only), the MUST-NOT files are byte-identical
(`lib/tart/tools/**` — NO driver-playbook text changes — plus the I47
seam, the subagents machinery, the compaction seam, the I119/I120
endpoint/resolver seams, the models catalog, the MCP seam, the print
path, the schemas/shapes, the gem/lock/spec, the rig's scenarios/bins),
exactly ONE `ArchitectLoop.register(` site remains in bin/tart gated by
`architect_loop_enabled?(settings, identity)`, and the docs land (the
README `## Architect loop` section with the default-on law + both
opt-out tiers + the print-never law; the CHANGELOG Unreleased entry).
Deviations itemized in the lane report: the default flip itself (ruled
here), the declared pin move (discrimination preserved), the foreign-tier
assert re-seat, the two-leg staging. Gates: `suite-par`, `seam-bench`,
`oracle-pins`, `scope-docs`.

Gate calibration (pre-declared): the 5 designed-RED gates must all cure at
the lane tree (GREEN, non-vacuous — the floors assert runs > 0); the 4
carried gates must stay GREEN. A test OUTSIDE the whitelist breaking on
the flip is a STOP-and-disclose, never a silent widening. The
launcher/SystemPrompt environment-dependent pins inside suite-par
adjudicate env-class exactly as standing (the I59+ class); the live
launch leg's cold-boot budget rides the runner's own belts
(CHILD_BELT_S) — a reproducible cold failure is root-cause territory, a
transient re-run cold before adjudicating (the standing practice).

```gates
- id: loop-default-law
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I121 AC1/AC2 — the flip's resolution law: the DEFAULTS row + the
    # RESOLUTION_ENV entry, the resolve_setting ladder (env > file > default)
    # overriding in BOTH directions ("1"/"true" on, "0"/"false" off), the module
    # predicate delegating to it, and the bin/tart seat helper (eval'd source —
    # the footer-window gate idiom). Designed-RED at the base: the DEFAULTS row
    # does not exist pre-flip. The ambient gate tier scrubs both identity
    # spellings (the never-ride-the-parent-env law).
    out=$(env -u BUNDLE_GEMFILE -u TART_ARCHITECT_LOOP -u PI_ARCHITECT_LOOP bundle exec ruby -Ilib -e 'require "tart"
    S = Tart::Settings
    AL = Tart::ArchitectLoop
    fail = ->(m) { abort "FAIL: #{m}" }
    fail.("the DEFAULTS row did not flip: #{S::DEFAULTS["architect_loop"].inspect}") unless S::DEFAULTS["architect_loop"] == true
    fail.("the env registry entry moved") unless S::RESOLUTION_ENV["architect_loop"] == "ARCHITECT_LOOP"
    fail.("the module predicate is not default-on") unless AL.enabled?({}, identity: "pi", env: {}) == true
    fail.("the file opt-out tier lost") unless AL.enabled?({"architect_loop" => false}, identity: "pi", env: {}) == false
    fail.("the file 0 spelling lost") unless AL.enabled?({"architect_loop" => "0"}, identity: "pi", env: {}) == false
    fail.("the file false spelling lost") unless AL.enabled?({"architect_loop" => "false"}, identity: "pi", env: {}) == false
    fail.("the env on tier lost") unless AL.enabled?({}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "1"}) == true
    fail.("the env true spelling lost") unless AL.enabled?({}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "true"}) == true
    fail.("the env off tier lost") unless AL.enabled?({}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "0"}) == false
    fail.("the env false spelling lost") unless AL.enabled?({}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "false"}) == false
    fail.("env-over-file on lost") unless AL.enabled?({"architect_loop" => false}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "1"}) == true
    fail.("env-over-file off lost") unless AL.enabled?({"architect_loop" => true}, identity: "tart", env: {"TART_ARCHITECT_LOOP" => "0"}) == false
    fail.("a foreign identity tier reads") unless AL.enabled?({"architect_loop" => false}, identity: "tart", env: {"PI_ARCHITECT_LOOP" => "1"}) == false
    src = File.read("bin/tart").sub(/^Tart::Executable\.run\(ARGV\)\n\z/, "")
    eval(src, TOPLEVEL_BINDING, "bin/tart")
    fail.("the bin/tart seat helper is not default-on") unless Tart::Executable.architect_loop_enabled?({}, "pi") == true
    fail.("the seat helper lost the file opt-out") unless Tart::Executable.architect_loop_enabled?({"architect_loop" => false}, "pi") == false
    puts "LOOP_DEFAULT_LAW_OK"'); ec=$?
    [ "$ec" -eq 0 ] || { echo "FAIL loop-default-law: ec=$ec"; printf '%s\n' "$out" | tail -4; exit 1; }
    printf '%s\n' "$out" | grep -q 'LOOP_DEFAULT_LAW_OK' || { echo "FAIL loop-default-law: no OK sentinel"; printf '%s\n' "$out" | tail -4; exit 1; }
    echo "LOOP_DEFAULT_LAW_OK tiers=env>file>default directions=both spellings=1/true-on_0/false-off seat=delegating"
  expect:
    exit_code: 0
    stdout_match: LOOP_DEFAULT_LAW_OK
- id: loop-default-boot
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I121 AC1/AC3 — the default-seat proof, hermetic at the seat itself:
    # (leg 1, interactive) the register-site composition — the module predicate
    # over a DEFAULT boot s resolved settings (no architect_loop row, no env
    # tier) gates the ONE register call — lands the full surface (both tools +
    # the /loop command) and ARMS the builder guard (a git-write bash call in a
    # lane-worktree cwd blocks with the carried denial); the opted-out seat
    # registers NOTHING. (leg 2, print) the print boot NEVER registers the
    # module at a DEFAULT home (no settings.json at all — subagents on, the
    # I70 flip; architect tools ABSENT, the I95 law unchanged by the flip).
    # Designed-RED at the base: the predicate answers OFF pre-flip, so leg 1
    # fails at the composition assert; leg 2 is GREEN at base (the regression
    # pin). The print leg mirrors the I70 subagents-default-boot gate shape.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(env -u BUNDLE_GEMFILE -u TART_ARCHITECT_LOOP -u PI_ARCHITECT_LOOP PATH="$P" bundle exec ruby -Ilib -Itest -Itest/support -e 'require "tart"
    require "mock_llm_server"
    require "tmpdir"; require "fileutils"; require "json"; require "open3"; require "rbconfig"
    fail = ->(m) { abort "FAIL: #{m}" }
    dir = Dir.mktmpdir("i121-boot-")
    begin
      space = File.join(dir, "space")
      FileUtils.mkdir_p(space)
      File.write(File.join(space, "space.yaml"), "name: toy\n")
      File.write(File.join(space, "architect.yaml"), <<~YAML)
        version: 1
        roles:
          spec: {model: mock/toy-spec}
          builder: {model: mock/toy-builder}
          judge: {model: mock/toy-judge}
          narrator: {model: mock/toy-narrator}
      YAML
      home = File.join(dir, "home")
      FileUtils.mkdir_p(File.join(home, ".tart"))
      File.write(File.join(home, ".tart", "models.json"), JSON.generate(
        "providers" => {"mock" => {"name" => "mock", "baseUrl" => "http://127.0.0.1:9",
          "models" => %w[toy-spec toy-builder toy-judge toy-narrator].map { |id| {"id" => id, "name" => id} }}}))
      settings = Tart::Settings.load(cwd: space, root: File.join(home, ".tart")).settings
      fail.("the default boot resolved settings answer OFF (the flip did not land)") unless Tart::ArchitectLoop.enabled?(settings, identity: "pi")
      hooks = Tart::Hooks.new
      notices = []
      lane_wt = File.join(dir, "build", "i121-x", "wt")
      FileUtils.mkdir_p(lane_wt)
      Tart::ArchitectLoop.register(hooks: hooks, cwd: lane_wt, identity: "pi", agent: -> { nil },
        output: ->(t) { notices << t },
        env: {"SPACE_ARCHITECT_GLOBAL_CONFIG" => File.join(dir, "absent.yaml")},
        catalog: -> { Tart::Models.load(root: File.join(home, ".tart")) }) if Tart::ArchitectLoop.enabled?(settings, identity: "pi")
      names = hooks.registered_tools.map { |t| t.name.to_s }.sort
      fail.("the default boot registered no module surface: #{names.inspect}") unless names == %w[architect_compact architect_loop]
      fail.("/loop not registered") unless hooks.registered_commands.any? { |c| c[:name] == "loop" }
      tools = Tart::Tools::Registry.build(selected: %w[bash], cwd: lane_wt, hooks: hooks)
      blocked = tools["bash"].call(command: "git commit -m nope")
      fail.("the builder guard did not arm: #{blocked.inspect}") unless blocked.to_s.start_with?("architect builder guard: git commit")
      # The opted-out seat: the SAME composition over an explicit file opt-out.
      opt_home = File.join(dir, "opt-home")
      FileUtils.mkdir_p(File.join(opt_home, ".tart"))
      File.write(File.join(opt_home, ".tart", "settings.json"), JSON.generate("architect_loop" => false))
      opt_settings = Tart::Settings.load(cwd: space, root: File.join(opt_home, ".tart")).settings
      fail.("the file opt-out resolves on") if Tart::ArchitectLoop.enabled?(opt_settings, identity: "pi")
      hooks2 = Tart::Hooks.new
      Tart::ArchitectLoop.register(hooks: hooks2, cwd: lane_wt, identity: "pi", agent: -> { nil },
        output: ->(t) { notices << t },
        env: {"SPACE_ARCHITECT_GLOBAL_CONFIG" => File.join(dir, "absent.yaml")},
        catalog: -> { Tart::Models.load(root: File.join(home, ".tart")) }) if Tart::ArchitectLoop.enabled?(opt_settings, identity: "pi")
      fail.("the opted-out seat registered: #{hooks2.registered_tools.map { |t| t.name.to_s }.inspect}") unless hooks2.registered_tools.empty? && hooks2.registered_commands.empty?
      # (leg 2) the print boot at a DEFAULT home: subagents ON (I70), architect
      # tools NEVER (I95). The I70 t70_boot gate shape: real bin/tart -p over
      # the MockLLMServer, the request_count peek first (the drains hazard).
      server = MockLLMServer.new
      server.script([{type: :message, content: "ok"}])
      server.start
      print_home = Dir.mktmpdir("i121-print-")
      print_env = {"PATH" => ENV.fetch("PATH"), "HOME" => print_home, "TART_IDENTITY" => "pi",
                   "PI_API_KEY" => "k", "PI_API_BASE" => server.url,
                   "TART_MCP_CONFIG" => File.join(print_home, "absent-mcp.json")}
      _out, _err, st = Open3.capture3(print_env, RbConfig.ruby, "bin/tart", "-p", "say hi", chdir: Dir.pwd)
      fail.("print boot exit #{st.exitstatus}") unless st.exitstatus == 0
      fail.("the print boot made no request") unless server.request_count >= 1
      body = server.captured_request_logs.pop[:body]
      server.stop
      FileUtils.rm_rf(print_home)
      pnames = body["tools"].map { |t| t["function"]["name"] }
      fail.("the default print wire moved: #{pnames.inspect} (subagents must be ON, architect tools NEVER)") unless pnames == %w[read bash edit write subagent]
      puts "LOOP_DEFAULT_BOOT_OK"
    ensure
      FileUtils.rm_rf(dir)
    end'); ec=$?
    [ "$ec" -eq 0 ] || { echo "FAIL loop-default-boot: ec=$ec"; printf '%s\n' "$out" | tail -6; exit 1; }
    printf '%s\n' "$out" | grep -q 'LOOP_DEFAULT_BOOT_OK' || { echo "FAIL loop-default-boot: no OK sentinel"; printf '%s\n' "$out" | tail -6; exit 1; }
    echo "LOOP_DEFAULT_BOOT_OK surface=tools+loop+guard opt_out=registers_nothing print=never_registers"
  expect:
    exit_code: 0
    stdout_match: LOOP_DEFAULT_BOOT_OK
- id: loop-launch-e2e
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC4/AC5 — the end-to-end default launch, hermetic: the /loop_default/
    # pin family. (a) the gate law + both-direction tiers (the moved I95 gate
    # pin, discrimination preserved); (b) the register-site composition over a
    # DEFAULT boot's resolved settings registers the surface and arms the guard
    # (the opted-out seat registers nothing); (c) a default-gated session start
    # regenerates the role files from a staged architect.yaml WRITE-IF-CHANGED
    # (the stale .tart/agents residue is the designed-RED discriminator); (d)
    # the /loop --from launch on a default-gated harness installs the driver
    # playbook (pi's engaged notice byte-carried) and driving begins in-turn —
    # the first child in flight in the launch turn (a REAL bin/tart -p child
    # through the real Manager); (e) the settings known-key pin; (f) the print
    # never-registers pin (the real launcher). Designed-RED at the base: the
    # gate pin fails at the DEFAULTS row, the family legs fail at the predicate.
    # The live leg boots real children — the CHILD_BELT_S cold-boot budget
    # rides the runner's own belts.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out1=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n /loop_default/ 2>&1); ec1=$?
    runs1=$(printf '%s\n' "$out1" | grep -oE '[0-9]+ runs, ' | head -1 | cut -d' ' -f1)
    [ "${runs1:-0}" -ge 4 ] || { echo "FAIL loop-launch-e2e: architect_loop pins runs=${runs1:-0} (want >=4; 0 = filter empty, declared-new)"; printf '%s\n' "$out1" | tail -6; exit 1; }
    [ "$ec1" -eq 0 ] || { echo "FAIL loop-launch-e2e: architect_loop pins ec=$ec1"; printf '%s\n' "$out1" | tail -8; exit 1; }
    out2=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/settings_test.rb -n /loop_default/ 2>&1); ec2=$?
    runs2=$(printf '%s\n' "$out2" | grep -oE '[0-9]+ runs, ' | head -1 | cut -d' ' -f1)
    [ "${runs2:-0}" -ge 1 ] || { echo "FAIL loop-launch-e2e: settings pins runs=${runs2:-0} (want >=1)"; exit 1; }
    [ "$ec2" -eq 0 ] || { echo "FAIL loop-launch-e2e: settings pins ec=$ec2"; printf '%s\n' "$out2" | tail -8; exit 1; }
    out3=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/launcher_smoke_test.rb -n /loop_default/ 2>&1); ec3=$?
    runs3=$(printf '%s\n' "$out3" | grep -oE '[0-9]+ runs, ' | head -1 | cut -d' ' -f1)
    [ "${runs3:-0}" -ge 1 ] || { echo "FAIL loop-launch-e2e: launcher pins runs=${runs3:-0} (want >=1)"; exit 1; }
    [ "$ec3" -eq 0 ] || { echo "FAIL loop-launch-e2e: launcher pins ec=$ec3"; printf '%s\n' "$out3" | tail -8; exit 1; }
    echo "LOOP_LAUNCH_E2E_OK legs=6 (gate $runs1 / settings $runs2 / launcher $runs3)"
  expect:
    exit_code: 0
    stdout_match: LOOP_LAUNCH_E2E_OK
- id: loop-rig-staging
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I121 AC6 — the parity surface: the I70 explicit-staging ruling, second
    # application. Every rig parity path stages the explicit architect-loop
    # OPT-OUT (no parity path rides the app default, which flipped ON this
    # iteration) on BOTH legs the I70 flip established: the always-staged
    # settings.json row ("architect_loop" => false, beside "subagents" =>
    # false) and the identity-namespaced env tier (PI_/TART_ARCHITECT_LOOP=0)
    # for the non-compaction boots whose staged file moves aside. The frozen
    # wire digests ride the standing wire-golden gate. Designed-RED at the
    # base: neither staging leg exists pre-flip.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Igems/tui-split-rig/lib -Igems/tui-split-rig/test gems/tui-split-rig/test/scenario_test.rb -n "/architect_loop|stages_two_mock_models/" 2>&1); ec=$?
    runs=$(printf '%s\n' "$out" | grep -oE '[0-9]+ runs, ' | head -1 | cut -d' ' -f1)
    [ "${runs:-0}" -ge 3 ] || { echo "FAIL loop-rig-staging: staging pins runs=${runs:-0} (want >=3; 0 = the legs are declared-new)"; printf '%s\n' "$out" | tail -6; exit 1; }
    [ "$ec" -eq 0 ] || { echo "FAIL loop-rig-staging: ec=$ec"; printf '%s\n' "$out" | tail -8; exit 1; }
    grep -q '"architect_loop" => false' gems/tui-split-rig/lib/tui_split_rig/runner.rb || { echo "FAIL loop-rig-staging: the staged settings row is absent from stage_tart_home"; exit 1; }
    grep -q 'ARCHITECT_LOOP.*"0"' gems/tui-split-rig/lib/tui_split_rig/runner.rb || { echo "FAIL loop-rig-staging: the staged env tier is absent from tart_command"; exit 1; }
    echo "LOOP_RIG_STAGING_OK settings_row=architect_loop_false env_tier=identity_namespaced_0 legs=$runs"
  expect:
    exit_code: 0
    stdout_match: LOOP_RIG_STAGING_OK
- id: suite-par
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC7 — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t121cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t121cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T121_CACHE:-$PWD/t121cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
    if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
      echo "CACHE_HIT key=$ck_k"
      pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
    else
      echo "CACHE_MISS key=$ck_k"
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
      pec=$?
      echo "$pec" > "$ck_e"
      pout=$(cat "$ck_t")
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=loop-default-on runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC7 — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t117 -> t119 out-dirs) and this header. Lane-seat BODY reds are
    # the recorded I105-F9 <cwd> pointer class — re-prove at the canonical seat,
    # never amend.
    # Carried from I114's frozen fence, AMENDED per the I114 verdict's
    # STANDING FIX (the pointer-derived-literal class, third strike:
    # I107/J1 base-root-pin, I102 BODY absolute-prefix, I114
    # oracle-package-dir): the body digester now PATH-NORMALIZES the
    # running oracle's package dir out of the <docs> triple before
    # hashing, resolving the pointer through tart's OWN
    # SystemPrompt.pi_package_dir on the rig's DEFAULT oracle — the
    # literal survives every future repin that moves the oracle install
    # path (proved by the alt-install-path simulation at freeze time).
    # The normalized literal d7bb1b19 (measured cold twice at 72f8598,
    # two different out dirs) SUPERSEDES the raw 1497b893 docket literal;
    # the <cwd> seat pointer stays the I105-F9 same-path-swap
    # adjudication (unchanged). TOOLS/params/session literals unchanged.
    # Private-tmux prefix + BOTH rail kill switches + HERDR_*/detection
    # scrubs.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    # I118 amendment: the override is set ONLY when the lock carries a GIT
    # section (the standing base at rehearsal); at the delivered arm the
    # published lock makes bundler ignore it anyway — never setting it is
    # the fork-independence proof.
    if grep -q "^GIT" Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t121tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t121-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t121-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t121-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t121-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t121-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t121sg.XXXXXX)
    cat > "$S/sg.rb" <<'RUBY'
        require "tart"
        require "tmpdir"
        require "json"
        require "digest"
        FakeMsg = Struct.new(:role, :attrs) do def to_h = attrs end
        VOLATILE = %w[id parentId timestamp parentSession cwd firstKeptEntryId].freeze
        normalize = lambda do |obj|
          case obj
          when Hash then obj.each_with_object({}) { |(k, v), h| h[k] = VOLATILE.include?(k) && !v.nil? ? "<#{k}>" : normalize.call(v) }
          when Array then obj.map { |v| normalize.call(v) }
          else obj
          end
        end
        digest_lines = lambda { |path| Digest::SHA256.hexdigest(File.readlines(path).map { |l| JSON.generate(normalize.call(JSON.parse(l))) }.join("\n")) }
        out = {}
        Dir.mktmpdir do |dir|
          root = File.join(dir, "agent")
          plain = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
          plain.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
          plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
          plain.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
          plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
          rec = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
          rec.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
          rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
          rec.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
          rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
          rec.append_bash_execution(Tart::Agent::Session.bash_execution_message(command: "echo hi", output: "hi", exit_code: 0, cancelled: false, truncated: false, full_output_path: nil))
          rec.append_compaction(summary: "Earlier turns summarized.", first_kept_entry_id: nil, tokens_before: 15, details: "auto")
          forked = Tart::Agent::Session::Recorder.new(cwd: dir, root: root, parent_session: rec.path)
          forked.append_message(FakeMsg.new(:user, {role: "user", content: "after the fork"}))
          out[:plain] = digest_lines.call(plain.path)
          out[:plain_context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(plain.path)))
          out[:plain_roles] = Tart::Agent::Session.context_messages(plain.path).map { |m| m[:role] }.inspect
          out[:primary] = digest_lines.call(rec.path)
          out[:forked] = digest_lines.call(forked.path)
          out[:context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(rec.path)))
          out[:fork_roles] = Tart::Agent::Session.context_messages(forked.path).map { |m| m[:role] }.inspect
        end
        want = {plain: "928183de7736e9ad59237d6eb4bf7eb0215f8933ac1e1c2c4d8cb0e61ca38728", plain_context: "d3c1574f049f9688309656a21d42100e32b0203025f77f8afbed70819cb228ee", plain_roles: "[:user, :assistant, :tool, :assistant]", primary: "cb29e42e1ba9ecc29e28ce3d833e68fbd8f17ddfa2700b02b1b6bd98b24baa29", forked: "3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d", context: "f75f99b4516b3e69f41d847bb5266d7cac897e3fd320190f588d83e26497a029", fork_roles: "[:user, :user]"}
        bad = want.keys.select { |k| out[k] != want[k] }
        abort "session bytes moved: #{bad.inspect}" unless bad.empty?
        puts "SESSION_GOLDEN_OK"
    RUBY
    sgout=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/sg.rb" 2>&1); sgec=$?
    rm -rf "$S"
    printf '%s\n' "$sgout" | tail -2
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden probe ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q 'SESSION_GOLDEN_OK' || { echo "FAIL wire-golden: session sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: seam-bench
  ac: AC7
  cwd: repos/tart
  timeout: 120
  cmd: |
    # ARCHITECT.md's per-repo verification gate, second leg: the seam bench.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL seam-bench: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | tail -1 | grep -q '^SEAM_BENCH_OK' || { echo "FAIL seam-bench: no SEAM_BENCH_OK"; exit 1; }
    echo "SEAM_BENCH_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SEAM_BENCH_SENTINEL
- id: scope-docs
  ac: AC7
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I121 AC7 — scope + the static laws + docs, judged from the tree itself.
    # (a) the lane's delta vs the base `a3bea81` (tracked diff + untracked
    #     files, the disposable t<N>cache/ scratch excluded) is INSIDE the
    #     frozen touch set; (b) the MUST-NOT files are byte-identical to the
    #     base (the I95 port's tool bodies — NO driver-playbook TEXT changes,
    #     the whole tools/ dir; the I47 Hooks seam; the subagents machinery;
    #     the compaction seam; the I119/I120 endpoint + resolver seam; the
    #     models catalog; the MCP seam; the print path; the schemas/shapes;
    #     the gem/lock/spec; the rig's scenarios + bins); (c) the seat laws:
    #     exactly ONE ArchitectLoop.register call site in bin/tart (the
    #     interactive boot), gated by architect_loop_enabled? — the print boot
    #     has NO site; (d) docs: the README's Architect loop section (the
    #     default-on law + both opt-out tiers) + the CHANGELOG Unreleased
    #     entry.
    BASE=a3bea81
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    touch_set="lib/tart/settings.rb lib/tart/architect_loop.rb bin/tart gems/tui-split-rig/lib/tui_split_rig/runner.rb gems/tui-split-rig/test/scenario_test.rb test/architect_loop_test.rb test/settings_test.rb test/launcher_smoke_test.rb README.md CHANGELOG.md"
    delta=$(git diff --name-only "$BASE" -- .)
    delta="$delta $(git status --porcelain | grep '^??' | cut -c4-)"
    outside=""
    for f in $delta; do
      case "$f" in t[0-9]*cache/*) continue ;; esac
      found=0
      for t in $touch_set; do [ "$f" = "$t" ] && found=1; done
      [ "$found" = 1 ] || outside="$outside $f"
    done
    [ -z "$outside" ] || fail "delta outside the frozen touch set:$outside"
    git diff --quiet "$BASE" -- lib/tart/tools lib/tart/hooks.rb lib/tart/subagents.rb lib/tart/subagents lib/tart/child_env.rb lib/tart/compaction.rb lib/tart/agent lib/tart/commands.rb lib/tart/print.rb lib/tart/identity.rb lib/tart/schemas lib/tart/shapes lib/tart/models.rb lib/tart/models lib/tart/endpoints.rb lib/tart/config_value.rb lib/tart/render lib/tart/mcp.rb lib/tart/mcp lib/tart.rb lib/tart/memory.rb lib/tart/herdr.rb lib/tart/session_sink.rb lib/tart/skills.rb lib/tart/prompts.rb Gemfile Gemfile.lock tart.gemspec bench Rakefile test/support gems/tui-split-rig/scenarios gems/tui-split-rig/bin gems/tui-split-rig/lib/tui_split_rig/scenario.rb gems/tui-split-rig/test/sweep_test.rb gems/tui-split-rig/test/oracle_bin_test.rb || fail "a MUST-NOT file moved vs $BASE"
    [ "$(grep -c 'ArchitectLoop.register(' bin/tart)" = "1" ] || fail "bin/tart must carry exactly ONE register site (the interactive boot)"
    grep -q 'if architect_loop_enabled?(settings, identity)' bin/tart || fail "the register site is not gated by architect_loop_enabled? (the seat byte-law)"
    stray=$(grep -n 'ArchitectLoop' bin/tart | grep -v '#' | grep -vE 'ArchitectLoop\.register\(hooks:, cwd: workdir|ArchitectLoop\.enabled\?\(settings, identity:\)')
    [ -z "$stray" ] || fail "a stray ArchitectLoop reference outside the seat:$stray"
    grep -q '^## Architect loop' README.md || fail "README carries no Architect loop section"
    grep -q '"architect_loop": false' README.md || fail "README does not document the settings opt-out row"
    grep -q 'ARCHITECT_LOOP' README.md || fail "README does not document the env opt-out tier"
    grep -q 'Print mode never' README.md || fail "README does not document the print-never law"
    awk '/^## Unreleased/{u=1} /^## [0-9]/{u=0} u' CHANGELOG.md | grep -q 'Architect loop is on by default' || fail "CHANGELOG Unreleased carries no loop-default-on entry"
    echo "SCOPE_DOCS_OK touch_set=10 register_sites=1 playbook_text=byte_identical docs=2"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: oracle-pins
  ac: AC7
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I119 AC8 — carried verbatim from I118's frozen fence (the standing
    # environment-static guard: pi is the read-only oracle).
    # The retirement + promotion guard (GREEN at base, judge re-proves): the
    # retired v1.1.0 pin NEVER moved and its I67-built dist is BYTE-STABLE
    # (retirement != deletion — the worktree-oracle law), the promoted
    # oracle-v1.6.0 branch == tag v1.6.0 and is LOCAL-ONLY (never pushed),
    # the worktree sits ON that branch and its built cli.js boots 1.6.0, and
    # repos/pi local main stays at the I67 freeze. All paths absolute (the
    # FORK-precedent law — this gate runs from any seat incl. the
    # lane-worktree remap).
    S=/Users/eric/architect/spaces/20261009-pi-port
    PI=$S/repos/pi
    WT=$S/build/pi-oracle-v1.6.0
    CAN=$WT/packages/coding-agent/dist/bundle/cli.js
    RET=$PI/packages/coding-agent/dist/bundle/cli.js
    fail() { echo "FAIL oracle-pins: $1"; exit 1; }
    [ "$(git -C "$PI" branch --show-current)" = "oracle-v1.1.0" ] || fail "repos/pi HEAD moved off the retired pin branch"
    [ "$(git -C "$PI" rev-parse HEAD)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "retired pinned HEAD moved"
    [ "$(git -C "$PI" rev-parse oracle-v1.1.0)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "oracle-v1.1.0 branch moved"
    [ -z "$(git -C "$PI" status --porcelain -uno)" ] || fail "repos/pi tracked tree dirty"
    [ "$(git -C "$PI" rev-parse main)" = "f1b2e77f5b13b2a199b1052cb79c235451afe7d7" ] || fail "repos/pi local main moved (I67 froze f1b2e77f)"
    [ "$(git -C "$PI" rev-parse oracle-v1.6.0)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "promoted branch != tag v1.6.0"
    git -C "$PI" branch -r | grep -q 'oracle-v1.6.0' && fail "promoted branch exists on a remote (pushed!)"
    [ "$(git -C "$WT" rev-parse HEAD)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "the candidate worktree moved off oracle-v1.6.0"
    [ -x "$CAN" ] || fail "promoted cli.js missing/not executable (rebuild IN THE WORKTREE ONLY: npm ci && npm run build at build/pi-oracle-v1.6.0 — NEVER in repos/pi)"
    v=$(env -u PI_PACKAGE_DIR node "$CAN" --version 2>/dev/null)
    [ "$v" = "1.6.0" ] || fail "promoted cli.js --version said '$v' (PI_PACKAGE_DIR hazard: I67 — strip it)"
    [ -x "$RET" ] || fail "the retired v1.1.0 dist cli.js is GONE (retirement is byte-stable, never deletion)"
    rv=$(env -u PI_PACKAGE_DIR node "$RET" --version 2>/dev/null)
    [ "$rv" = "1.1.0" ] || fail "the retired dist no longer boots 1.1.0 (said '$rv')"
    n=$(find "$PI/packages/coding-agent/dist" -type f | wc -l | tr -d ' ')
    [ "$n" = "1070" ] || fail "retired dist file census moved: $n != 1070"
    d=$(find "$PI/packages/coding-agent/dist" -type f -exec shasum -a 256 {} + | sort -k2 | shasum -a 256 | cut -d' ' -f1)
    [ "$d" = "c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411" ] || fail "retired dist BYTES moved (tree digest $d)"
    echo "ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1"
  expect:
    exit_code: 0
    stdout_match: ORACLE_PINS_OK
```

## Builder Prompt

### core

# I121 loop-default-on — lane `core` (repo tart)

You are the builder for ONE lane of iteration `loop-default-on`: flip the
architect-loop driver-mode gate DEFAULT ON — the exact I70
subagents-default-on shape. The settings row `architect_loop` and the
`<IDENTITY>_ARCHITECT_LOOP` env tier become overrides ("1"/"true" on,
"0"/"false" off — every non-on value opts out): the DEFAULTS literal +
the RESOLUTION_ENV entry in `lib/tart/settings.rb`, the module predicate
(`ArchitectLoop.enabled?`) re-seated onto `Settings.resolve_setting`, the
bin/tart comment blocks reworded (the seat + the helper bodies
BYTE-UNCHANGED), the rig parity surface staging the explicit opt-out on
BOTH I70 legs (the staged settings row + the identity-namespaced env row),
the ONE declared pin move + the `/loop_default` pin family, and the docs.
A default interactive boot then registers `/loop` + the
`architect_loop`/`architect_compact` tools + the builder guard + the
session-start role-file regeneration; the print boot NEVER registers
(I95, unchanged); the wire digests hold via the staging. The lane worktree
is cut at `project/pi-1.6-merge` @ `a3bea81` (the I120 integrated tip);
your deliverable is the WORKING-TREE state of that worktree. NO
driver-playbook TEXT changes (`lib/tart/tools/**` byte-identical); the I95
port stands verbatim — this lane ONLY flips the gate. fast-llm stays
FROZEN at 0.10.0. pi is the READ-ONLY oracle; the flipper
`bin/model-window.fish` is a SPACE file OUTSIDE your worktree — never
touch it (the spec's ruling: the generator is the sole tart-side carrier).

## The operating rules (the lane-prompt template — verbatim)

Execute the architect spec below. Operating rules:

PHASE 0 — Before any code: reply with your plan and EVERY disagreement you have
with this spec, with reasons, citing real files in this repo. Silent compliance
is a failure. Silent scope additions are a failure. If you have no
disagreements, state what you checked before concluding the spec is sound.
Verify the named APIs/formats/versions against the live dependencies before
planning around them.

PHASE 1 — Treat the shared contracts (schemas/interfaces) named in the spec,
and the repo's existing public interfaces, as FROZEN: do not change them —
other lanes depend on them. You have no access to the space's architecture/
directory; the architect owns it. The ACCEPTANCE CRITERIA below are frozen —
verify your work against them; never weaken or work around them. If an AC's
letter can only be satisfied by making the artifact worse than the property the
AC asserts, build the right thing and raise the conflict in your report — name
the AC, the conflict, and the evidence. This is not permission to skip work or
weaken a criterion: the conflict is reported, never silently resolved.

PHASE 2 — Build YOUR LANE ONLY: exactly the files listed in BOUNDARIES. You
are one of several parallel lane agents working in isolated worktrees; files
outside your lane belong to other agents — touching them fails your lane.
No placeholder implementations — search the codebase before implementing;
full implementations only. Write IDIOMATIC, house-consistent code: read the
neighbouring code and match its conventions (naming, guards, predicates,
error/persistence idioms, the language's expressive collection/enumerable
forms); well-factored and DRY-ish; terse but clear; pragmatic, not clever — the
smallest change that does the job, no abstraction it doesn't need. Consistency
with the surrounding code is part of correctness here: a change that works but
fights the house style (or introduces an inconsistency a careful reader of this
repo would never write) is not done. Tests stay simple and terse, exercising
public behavior, no mock/stub of the class under test. Verify your work by
running the acceptance criteria's gate commands and record the verbatim output. Do NOT commit and do NOT run any
git write command (commit/add/branch/reset/checkout) — the architect commits
and merges after verification, and verifies you made no commits. Do NOT delete
lock files or escalate privileges if a command fails; record the exact error
and continue. Do NOT use `run_in_background` (or shell `&`) for your own work —
this process terminates when you end your turn and reaps its own children, so
backgrounded work is SIGTERMed and its output lost while the run still exits
0; run long commands serially in the foreground instead. Give every
potentially long command an explicit timeout; if a
runtime will not start unattended (interactive prompt, server with no timeout),
record the exact failure in your report and route around it — never busy-wait
or retry in a loop. The one sanctioned exception is a deliberate wait on a
detached process this lane itself launched: end that phase at
`STATUS: SWEEP_RUNNING` (pid + run dir) per `### Long-running sweep` in
dispatch.md, instead of polling for it to finish — this clause still forbids
retry loops and sitting on an unattended runtime with no timeout. When done, write your report to the scratch file given to
you, build/<id>-<lane>/report.md (an absolute path outside your worktree),
with RAW results only — tables, numbers, command output — no interpretation, no
"promising". Every status claim must be backed by a command result from this
run. Keep the report compact — tables and numbers, not prose. Do not title the
report — the architect's tooling supplies the `### <lane>` heading when it
transcribes; keep any headings inside the report at `###` or deeper. End it with
exactly one status line: STATUS: COMPLETE | COMPLETE_WITH_CONCERNS (list them)
| BLOCKED (exact blocker + what you tried). Verdicts belong to the architect
and the human. Persist until your lane is fully handled end-to-end; do not stop
at analysis or partial fixes.

Your scratch report path (the template's "scratch file given to you"):
`/Users/eric/architect/spaces/20261009-pi-port/build/I121-loop-default-on-core/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER touch `repos/pi`, `build/pi-oracle-v1.6.0`,
  `repos/fast-llm`, the fork repo, the space's files, or any remote.
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- Every edit is an EXACTLY-ONCE change at the named site; the spec's L1-L5 are
  the contract — where the source drifted, STOP and report a PHASE 0
  disagreement.
- House style: the smallest change that does the job; the I70 comment shape for
  the registry rows; tests terse, exercising public behavior, INJECTED env
  hashes (never `ENV` in units), no live API; every long command an explicit
  timeout.

## May touch (the frozen 10-path set — exactly; `architect verify` enforces it)

lib/tart/settings.rb
lib/tart/architect_loop.rb
bin/tart                      (comment rewords ONLY — seat + helper bodies byte-unchanged)
gems/tui-split-rig/lib/tui_split_rig/runner.rb
gems/tui-split-rig/test/scenario_test.rb
test/architect_loop_test.rb
test/settings_test.rb
test/launcher_smoke_test.rb
README.md
CHANGELOG.md

## Must NOT touch (byte-identical to `a3bea81`)

- `lib/tart/tools/**` (the I95 port verbatim — NO driver-playbook text changes;
  the scope gate byte-pins the whole dir), `lib/tart/hooks.rb` (the I47 seam),
  `lib/tart/subagents.rb` + `lib/tart/subagents/**` (the I48/I78/I94 machinery),
  `lib/tart/child_env.rb` (the I73 scrub), `lib/tart/compaction.rb` +
  `lib/tart/agent/**` (the A-Law 7 carry), `lib/tart/commands.rb`,
  `lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/schemas/**`,
  `lib/tart/shapes/**`, `lib/tart/models*`, `lib/tart/endpoints.rb` +
  `lib/tart/config_value.rb` (the I119/I120 seams), `lib/tart/render/**`,
  `lib/tart/mcp.rb` + `lib/tart/mcp/**`, `lib/tart/memory.rb`,
  `lib/tart/herdr.rb`, `lib/tart/session_sink.rb`, `lib/tart/skills.rb`,
  `lib/tart/prompts.rb`, `lib/tart.rb`.
- `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `bench/`, `Rakefile`,
  `test/support/**`; the rig's `scenarios/**` + `bin/**` +
  `lib/tui_split_rig/scenario.rb` + `test/sweep_test.rb` +
  `test/oracle_bin_test.rb`; every wire/session golden literal.
- Do NOT add a MOTD row; do NOT register in print mode; do NOT touch the
  flipper or any space file; do NOT "fix" the I70-era stale subagents README
  sentence (outside the touch set — record it, do not touch it).

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed this session at the
  LOCAL probe `probe/I121-loop-default-on` @ `0239a73` (the tart object store;
  checked out at `tmp/i121/wt` in the space — read-only reference, never copy
  blindly: the spec's contract governs, the probe is one valid shape; the
  reference delta is `git diff a3bea81 0239a73`). Measured there: the suite
  **1829 runs / 0F / 0E / 5S, wall ≈42 s** (= the base's 1822 + 7 pins: 4 net
  architect_loop + 1 settings + 1 launcher + 2 rig staging — counts are
  FINDINGS, never targets); the wire golden TOOLS `af3bf2d7…` EXACT at the
  canonical seat THROUGH the flip (the staged opt-out is the proof); all NINE
  frozen gates GREEN at the probe arm (staged at `repos/tart`, seat restored
  byte-clean, porcelain 0).
- At the BASE `a3bea81`: the suite **1822 runs / 0F / 0E / 5S, wall ≈37 s**; the
  four standing gates GREEN; the five new gates RED with the discriminating
  lines the spec's rehearsal declaration quotes ("the DEFAULTS row did not
  flip: nil"; "the default boot resolved settings answer OFF"; "architect_loop
  pins runs=0"; "staging pins runs=1"; "README carries no Architect loop
  section") — your arm must turn all five GREEN with nothing else red.
- At a LANE-shaped seat the wire-golden BODY red is the recorded I105-F9 `<cwd>`
  pointer class (TOOLS/params/session exact) — quote it in your report, do NOT
  chase or amend it; the judge re-proves at the canonical seat.

## Hazards (read first)

1. `MockLLMServer#captured_request_logs` DRAINS the queue — read `request_count`
   (a live peek) BEFORE any drain; the mock scripts are ONE-SHOT queues
   (re-script per leg). The print-leg body is `captured_request_logs.pop[:body]`
   (the entries are `{method:, path:, headers:, body:}`).
2. Under default-on every DEFAULTS-merged settings hash answers ON — any pin
   asserting the module's ABSENCE must stage the explicit opt-out (the rig
   two-leg law). The foreign-identity discrimination (`PI_` row under a `tart`
   identity) is only observable over a staged FILE opt-out post-flip — the
   moved pin re-seats exactly that way (the spec's L4).
3. `resolve_setting` env values are RAW strings — "0"/"false" arrive as
   strings; the on-spellings predicate (`true || "true" || "1"`) is the only
   vocabulary check; a PRESENT file false beats the default (the I70
   false-presence cure — never "fix" it).
4. The session_start handler regenerates role files WHENEVER a config resolves
   — in pins, pre-stage the STALE and the IDENTICAL files to assert
   write-if-changed (bytes + `File.mtime` equality is the no-write proof).
5. The live launch leg spawns REAL `bin/tart -p` children — the
   `CHILD_BELT_S` cold-boot budgets; `kill_stray_children` in `ensure`; every
   pid reaped (`assert_run_terminal`); the `build_live_harness` I95 legs keep
   their explicit-register arm BYTE-UNCHANGED (the `gate_settings:` kwarg is
   additive, default nil).
6. The bin/tart eval idiom (gate-level only): `require "tart"` first, then
   `eval(File.read("bin/tart").sub(/^Tart::Executable\.run\(ARGV\)\n\z/, ""),
   TOPLEVEL_BINDING, "bin/tart")` — the module constants are `Tart::`-namespaced
   from `-e`; the helper is `Tart::Executable.architect_loop_enabled?`.
7. `/bin/sh` has no `set -e`; no `case` inside `$( )`; heredoc terminators at
   column 0; an APOSTROPHE inside a single-quoted `ruby -e` body terminates
   the shell quote (struck at the probe: "boot's" — write "boot s" or avoid).
8. The suite is PARALLEL-ONLY; `t121cache/` is disposable scratch (delete it
   before reporting if it exists). Do NOT `git commit` (a signed commit hangs
   without the agent socket; you never commit anyway).
9. The staged rig settings.json is a [Context] source — `hide_staged_settings`
   moves it aside for the non-compaction boots; keep the staged row shape
   byte-exact (`JSON.pretty_generate` of the exact two-key hash + the
   context_window compaction rows when present).
10. The staged env row is identity-namespaced (`"#{prefix}ARCHITECT_LOOP" =>
   "0"` — `PI_` for the pi-parity face, `TART_` for s1_tart); the rig scrubs
   the parent's `PI_*/TART_*` first (staged keys always win).

## Verification (exact — run from your lane worktree)

- Full suite (the standing prefix; ~40 s): `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`; then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N` (the count is a FINDING; expect ≈1829).
- Per-file pins (each must answer runs > 0 — a 0-run filter exits 0 clean):
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n /loop_default/` (≥4 runs);
  the same filter on `test/settings_test.rb` (≥1) and `test/launcher_smoke_test.rb` (≥1);
  `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Igems/tui-split-rig/lib -Igems/tui-split-rig/test gems/tui-split-rig/test/scenario_test.rb -n "/architect_loop|stages_two_mock_models/"` (≥3 runs).
- The whole `test/architect_loop_test.rb` (the I95 battery must stay green
  through the flip — the moved pin is the only declared re-seat) and the
  whole `gems/tui-split-rig/test/scenario_test.rb` (52+ runs).
- The frozen gates live in the Acceptance Criteria section of the arch file
  (you cannot read `architecture/` — the judge re-runs them); your report
  reproduces the per-file command outputs and the suite summary line.
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## The frozen Specification (verbatim from the arch file)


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

#### L1 — the flip (lib/tart/settings.rb + lib/tart/architect_loop.rb)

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

#### L2 — the print law (unchanged, re-pinned)

The print boot NEVER registers the module (I95 A-Law 1): no register
site, no tools, no command, no guard — pinned at the REAL launcher (a
default-home `bin/tart -p` boot over the MockLLMServer: the wire tools
are exactly `read bash edit write subagent` — subagents ON per I70,
architect tools ABSENT). Subagent children (print boots) are unaffected
by construction; the I48 closed child-env pick list is untouched.

#### L3 — the parity surface: the two-leg staged opt-out (the I70 R3 law,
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

#### L4 — the pins (one declared move + the /loop_default family; every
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

#### L5 — docs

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

### Lane plan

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

## Builder Report

### core

### result

One-paragraph: The I121 flip is implemented in the lane worktree (base `a3bea81`, working tree left dirty, no commits). `settings.rb` DEFAULTS gains `"architect_loop" => true` and RESOLUTION_ENV gains `"architect_loop" => "ARCHITECT_LOOP"`; `ArchitectLoop.enabled?` re-seats onto `Settings.resolve_setting` with the on-spellings predicate (signature unchanged); `bin/tart` differs comments-only (verified: the stripped-of-comments seat + helper code is byte-identical to base); the rig stages the explicit opt-out on both legs (staged settings row + identity-namespaced `PI_/TART_ARCHITECT_LOOP=0`); the declared pin moved (`test_gate_is_default_off_with_settings_and_env_tiers` → `test_loop_default_gate_is_default_on_with_both_direction_tier_overrides`, foreign-identity assert re-seated over a staged file opt-out); the five new `/loop_default/` pins landed; README + CHANGELOG updated. Working tree = probe `0239a73` byte-identical on all 10 paths except one added 5-line "I121 move" comment block above the moved pin (mirrors the I70 move-comment idiom in `test/settings_test.rb`); total `git diff a3bea81 --stat`: 10 files, 362 insertions(+), 45 deletions(-).

### suite summary

| run | command (abbrev.) | line |
|---|---|---|
| base (pre-flip, mid-lane, before pins/rig staging) | `bundle exec rake test:par` | `PARALLEL_FAIL runs=1822 assertions=13253 failures=1 errors=0 skips=5 workers=8 wall=88.6s` — sole failure: `Tart::ArchitectLoopTest#test_gate_is_default_off_with_settings_and_env_tiers [test/architect_loop_test.rb:77]: no settings row and no env tier = OFF (the default-off law). Expected: false  Actual: true` (the declared move; nothing outside the whitelist broke) |
| final full suite | `env $U -u BUNDLE_GEMFILE PATH="$P" … bundle exec rake test:par` | `PARALLEL_OK runs=1829 assertions=13332 failures=0 errors=0 skips=5 workers=8 wall=40.6s` + `COVERAGE_OK runs=1829 enum=1829` |

### gate one-liners

| gate | result |
|---|---|
| `ruby -Ilib -Itest test/architect_loop_test.rb -n /loop_default/` | `4 runs, 43 assertions, 0 failures, 0 errors, 0 skips` (floor ≥4) |
| `ruby -Ilib -Itest test/settings_test.rb -n /loop_default/` | `1 runs, 10 assertions, 0 failures, 0 errors, 0 skips` (floor ≥1) |
| `ruby -Ilib -Itest test/launcher_smoke_test.rb -n /loop_default/` | `1 runs, 5 assertions, 0 failures, 0 errors, 0 skips` (floor ≥1) |
| `ruby -Ilib -Igems/tui-split-rig/lib -Igems/tui-split-rig/test gems/tui-split-rig/test/scenario_test.rb -n "/architect_loop\|stages_two_mock_models/"` | `3 runs, 13 assertions, 0 failures, 0 errors, 0 skips` (floor ≥3) |
| whole `test/architect_loop_test.rb` | `29 runs, 498 assertions, 0 failures, 0 errors, 0 skips` (the I95 battery green through the flip) |
| whole `gems/tui-split-rig/test/scenario_test.rb` | `52 runs, 295 assertions, 0 failures, 0 errors, 0 skips` (52+ floor) |
| `ruby bench/seam_bench.rb` | `SEAM_BENCH_OK` |

### byte-pin evidence

| pin | evidence |
|---|---|
| `lib/tart/tools/**` byte-identical to base | `git diff a3bea81 -- lib/tart/tools/` → 0 bytes |
| other must-not-touch sample (`hooks.rb`, `subagents.rb`, `child_env.rb`, `commands.rb`, `print.rb`, `identity.rb`, `endpoints.rb`, `config_value.rb`, `memory.rb`, `prompts.rb`, `skills.rb`, `tart.rb`) | `git diff a3bea81 -- <paths>` → 0 bytes |
| bin/tart code (non-comment) byte-unchanged | `diff <(git show a3bea81:bin/tart \| sed 's/#.*//' \| grep -v '^\s*$') <(sed 's/#.*//' bin/tart \| grep -v '^\s*$')` → empty (`BIN_TART_CODE_BYTE_UNCHANGED`); bin/tart's full diff is the two comment blocks only |
| exactly one `ArchitectLoop.register(` in bin/tart | grep: line 499 only, gated by `architect_loop_enabled?` at :498 |
| working tree vs probe reference | `git diff 0239a73` → only `test/architect_loop_test.rb`, 5 insertions (the "I121 move" comment block) |
| tree state | `git status --porcelain` → exactly the 10 whitelisted paths, all `M`, no untracked, no commits (`git log --oneline -1` → `a3bea81`); no `t121cache/` |

### lane-seat live parity leg (informational, raw)

`env -u BUNDLE_GEMFILE bundle exec ruby gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out /tmp/i121-wireprobe --runs 1 --app both` completed (pi: 1/1 requests, boot_timed_out: false). `tui-split-rig diff` → `difference lines: 10 (sanctified: 4, unknown-candidate: 6)`: the known `[Extensions] herdr-agent-state` rows, blank-line padding, `parity-run-path` sandbox cwd lines, and `footer-provider-prefix` — no architect-loop tool, command, or gate row anywhere in the tart pane (the staged `PI_ARCHITECT_LOOP=0` + staged settings row held the surface off a real boot). The wire-golden digest comparison (TOOLS `af3bf2d7…` / BODY `d7bb1b19…`) is not reproducible in this lane: the digest literals live under `architecture/` (inaccessible by rule); per the spec the judge re-proves them at the canonical seat; the lane-seat BODY red is the recorded I105-F9 `<cwd>` pointer class.

### itemized deviations

1. The flip itself: DEFAULTS/RESOLUTION_ENV rows + `enabled?` re-seat (L1), docblocks reworded to the default-on law.
2. The declared pin move: `test_gate_is_default_off_with_settings_and_env_tiers` → `test_loop_default_gate_is_default_on_with_both_direction_tier_overrides`; env-beats-file both directions; "on"-is-not-on discrimination carried.
3. The foreign-identity assert re-seat: now `ArchitectLoop.enabled?({"architect_loop" => false}, identity: "tart", env: {"PI_ARCHITECT_LOOP" => "1"}) == false` — observable only over the staged file opt-out post-flip (L4).
4. The two-leg staging: staged settings `"architect_loop" => false` beside `"subagents" => false`; staged env `"#{prefix}ARCHITECT_LOOP" => "0"` for the non-compaction boots (L3).
5. Shape choice vs the probe: +5 comment lines on the moved pin ("I121 move (was …_default_off_…)"), matching the I70 move-comment idiom; no functional difference (verified by `git diff 0239a73`).

### residual risks

- The wire-golden BODY red at a lane-shaped seat is expected (I105-F9 `<cwd>` class); judge re-proves TOOLS/params/session digests at the canonical seat.
- Recorded-not-fixed (outside the touch set): the I70-era stale subagents README sentence stands untouched, per the spec's named exclusion.

STATUS: COMPLETE

## Verdict

- **Disagreement rulings** — the builder raised NO PHASE 0 disagreements (silent compliance was avoided: it hunk-read the spec against the live seams, ran the base suite EARLY — mid-lane, pre-pins — and the sole failure it caught was the declared pin move itself, `test_gate_is_default_off_with_settings_and_env_tiers` red at `Expected: false Actual: true`, i.e. nothing outside the whitelist broke on the flip, exactly the blast-radius enumeration the prompt demands). The report's five itemized deviations are all spec-declared (the flip, the declared pin move, the foreign-assert re-seat, the two-leg staging) plus one shape choice, ruled here:
  - **Shape choice vs the probe (the +5-line "I121 move" comment block above the moved pin) — ACCEPT.** The spec's law is judge-against-the-contract, never byte-against-the-probe; the delta is comment-only (`git diff 0239a73` = exactly 5 inserted comment lines in `test/architect_loop_test.rb`), mirrors the I70 move-comment idiom already in `test/settings_test.rb`, and the probe arm was all-nine-GREEN pre-verified with the identical functional bytes — no contract item is touched.

- **Open-question rulings (the frozen OQs 1–6 + the watches, each with one line of reasoning):**
  - **OQ-1 ACCEPT (the default flip itself)** — I95's default-off was a SHIP-STATE, not a frozen ruling (I95's own "Deliberately excluded" list names "Default-ON for the new module (a follow-up owner call, the I70 subagents flip precedent)"), the plan ENTRY 2 rules the flip, and it lands with zero standing-guard regressions (1829 = 1822 + 7 pins, 0F/0E, the whole I95 battery green through the flip).
  - **OQ-2 ACCEPT (the I70-shaped ladder move)** — the ladder moved home into `Settings.resolve_setting` with the DEFAULTS/RESOLUTION_ENV registries (settings.rb's I95 touch-set exclusion ended by this spec), the module predicate delegates with its signature unchanged, and the bin/tart seat + helper are byte-unchanged (judge-verified: the comment-stripped bin/tart code diff vs `a3bea81` is EMPTY; exactly ONE `ArchitectLoop.register(` site remains, gated by `architect_loop_enabled?`).
  - **OQ-3 ACCEPT (the sole-carrier ruling)** — the generator (session_start + both launch surfaces' pre-flight) stays the ONE tart-side carrier for `.tart/agents` freshness: the regen pin proves the write-if-changed rewrite of exactly the measured 2026-11-24 stale residue shape (a `zai/glm-5.3` frontmatter rewritten from an `openrouter/*`-era yaml) plus the byte+mtime no-write leg, and a fish re-implementation would be a second carrier that can drift — the flipper stays a space file, untouched by the lane (zero space-file bytes in the lane delta).
  - **OQ-4 ACCEPT (the two-leg rig staging)** — the parity opt-out rides BOTH I70 legs (the always-staged settings row `"architect_loop" => false` beside `"subagents" => false`, and the identity-namespaced `PI_/TART_ARCHITECT_LOOP=0` env row for the non-compaction boots), the cross-spelling is refuted in the staging pins, and `WIRE_GOLDEN_OK` at the canonical seat with the arm staged proves TOOLS `af3bf2d7…` EXACT through the flip — the digests hold via staging, never via the default.
  - **OQ-5 ACCEPT (the default-seat proof shape; no new tmux probe)** — the eval'd-bin/tart seat predicate + the register-site composition + the live `/loop --from` launch leg proved the default seat hermetically (`LOOP_DEFAULT_BOOT_OK`, `LOOP_LAUNCH_E2E_OK legs=6`); the no-new-tmux-probe declared exclusion was honored, and the real-TUI default boot stays the owner's post-integration test-drive domain (the I70 checkpoint precedent).
  - **OQ-6 ACCEPT (the declared pin move)** — exactly ONE move with the foreign-identity assert re-seated over a staged file opt-out: under default-on the DEFAULTS tier answers on, so the foreign-tier discrimination is observable ONLY over an opt-out row (the probe caught the default-answers-on case RED before the re-seat); both-direction overrides, env-beats-file both ways, and the "on"-is-not-on discrimination are all carried in the moved pin — discrimination preserved, never the literal.
  - **Watch-7 (the lane-seat wire-golden BODY red) — the recorded I105-F9 `<cwd>` class, re-proved at the canonical seat, never amended:** with the delivered arm staged at `repos/tart`, `WIRE_GOLDEN_OK body+tools+params+session=exact` — BODY `d7bb1b19…` EXACT through the flip; the builder's lane-seat live parity leg independently showed ZERO architect-loop tool/command/gate rows in the tart pane (the staged opt-out held the surface off a real boot; the 10 difference lines are the known sanctified classes).
  - **Watch-8 (judge against the contract, not byte-against the probe) — honored:** the only lane-vs-probe delta is the 5-line move comment (above); the diff was read against the Specification's L1–L5 line by line and is faithful at every seam.
  - **Watch-9 (the live launch leg's cold reliability) — no transient:** the leg ran green cold at the canonical seat on the first run (`LOOP_LAUNCH_E2E_OK legs=6`, the whole 29-run architect_loop battery 0F/0E); no re-run needed.
  - **Backlog (the driver's index update, NOT lane work):** the I70-era stale subagents README sentence (README :363-367, "OPT-IN and OFF by default" — stale since I70) stands recorded-not-fixed per the spec's named exclusion; the I120 list (model-change-recording, the boot-facts fallback-tier residual, mcp-print-reactor) carries.
  - **Driver note (post-integration, owner-paced):** the probe `probe/I121-loop-default-on` @ `0239a73` + `tmp/i121/wt` teardown is the DRIVER's step (NOT done here); the owner's interactive test-drive of the default boot in a space is the live confirmation that `/loop` resolves and `.tart/agents` self-heals at session start (the I70 checkpoint precedent); the one-lane revert is `{"architect_loop": false}` or `<IDENTITY>_ARCHITECT_LOOP=0`.

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze: `architect verify loop-default-on` PASS on all four mechanical checks (frozen-untouched, no builder commits, report exists, in-bounds); `git diff a54c02c3 HEAD -- architecture/I121-loop-default-on.md` touches ONLY the Builder Report evidence region (the `architect evidence` verbatim transcription, commit `07fb2d2`); the lane worktree carries ZERO commits (`git log a3bea81..` empty, HEAD `a3bea81`) and a dirty delta of EXACTLY the frozen 10-path touch set (no untracked residue, no `t121cache/`).

- **Judge's independent re-proof (this session, all cold):** `architect gate loop-default-on` at the canonical seat on the BASE arm reproduces the frozen rehearsal declaration EXACTLY — 4 GREEN standing guards (`SUITE_PAR_OK arm=loop-default-on runs=1822` 0F/0E/5S wall 38.8 s; wire-golden BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params + session EXACT; `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`) / 5 RED on the new gates, each with the frozen discriminating line verbatim (`loop-default-law` "the DEFAULTS row did not flip: nil"; `loop-default-boot` "the default boot resolved settings answer OFF (the flip did not land)"; `loop-launch-e2e` "architect_loop pins runs=0 (want >=4)"; `loop-rig-staging` "staging pins runs=1 (want >=3)"; `scope-docs` "README carries no Architect loop section"). With the DELIVERED arm staged at the canonical seat (`repos/tart`, the lane patch applied, restored byte-clean after — porcelain 0, HEAD `a3bea81`), ALL NINE GATES GREEN — `LOOP_DEFAULT_LAW_OK tiers=env>file>default directions=both spellings=1/true-on_0/false-off seat=delegating`; `LOOP_DEFAULT_BOOT_OK surface=tools+loop+guard opt_out=registers_nothing print=never_registers`; `LOOP_LAUNCH_E2E_OK legs=6 (gate 4 / settings 1 / launcher 1)`; `LOOP_RIG_STAGING_OK settings_row=architect_loop_false env_tier=identity_namespaced_0 legs=3`; `SUITE_PAR_OK arm=loop-default-on runs=1829` 0F/0E/5S wall 40.8 s (= the base's 1822 + the 7 pins: 4 net architect_loop + 1 settings + 1 launcher + 2 rig staging — the count a FINDING, never a target); **`WIRE_GOLDEN_OK body+tools+params+session=exact`** — the standing I105-F9 `<cwd>` adjudication satisfied at the canonical seat, BODY `d7bb1b19…` EXACT through the flip; `SEAM_BENCH_SENTINEL`; `SCOPE_DOCS_OK touch_set=10 register_sites=1 playbook_text=byte_identical docs=2`; `ORACLE_PINS_OK`. Judge-side byte-pins beyond the gates: `lib/tart/tools/` zero-diff vs `a3bea81` (the playbook byte-law); the comment-stripped bin/tart code byte-identical (comment rewords only); exactly one `ArchitectLoop.register(` site, interactive-only; the lane-vs-probe delta exactly the 5-line move comment.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `LOOP_DEFAULT_LAW_OK` + `LOOP_DEFAULT_BOOT_OK` (leg 1) at the canonical seat with the arm staged: `DEFAULTS["architect_loop"] == true`, the RESOLUTION_ENV entry, the module predicate default-on over `{}`/default env, the eval'd seat helper agreeing, the register-site composition landing both tools + `/loop` + the ARMED guard (the git-write denial carried), the opted-out seat registering NOTHING | §8 | PASS |
| AC2 | `LOOP_DEFAULT_LAW_OK` both directions/spellings (file `false`/`"0"`/`"false"` off; env `"1"`/`"true"` on, `"0"`/`"false"` off; env-beats-file both ways; the foreign identity never reading — re-seated over the staged file opt-out; the "on" spelling staying off) + the moved gate pin + the known-key settings pin (`LOOP_LAUNCH_E2E_OK` settings leg runs=1, no unknown-key diagnostic, resolve_setting ladder both tiers) | §8 | PASS |
| AC3 | `LOOP_DEFAULT_BOOT_OK … print=never_registers`: a default-home real `bin/tart -p` wire exactly `read bash edit write subagent` (subagents ON per I70, architect tools NEVER — the I95 law unchanged by the flip); the real-launcher pin `test_loop_default_print_boot_never_registers_the_architect_tools` green (request_count peek first, the drains hazard honored) | §8 | PASS |
| AC4 | the regen pin green in `LOOP_LAUNCH_E2E_OK` (gate 4 runs): the stale `zai/glm-5.3` frontmatter REWRITTEN from the staged `architect.yaml` (the measured 2026-11-24 residue shape), the identical narrator file byte-untouched with mtime unchanged (write-if-changed), the remaining roles generated — the sole-carrier proof | §8 | PASS |
| AC5 | the live launch leg green cold: `build_live_harness(gate_settings: :default)` (the I95 explicit arm byte-unchanged, the kwarg additive), pi's engaged notice byte-carried, the installed playbook = the composer's output, the first real `bin/tart -p` architect-spec child in flight before the launch turn ends (the never-idle-first-spawn law), terminal-settled, pid reaped — the 2026-11-24 manual-install deviation is now the native path | §8 | PASS |
| AC6 | `LOOP_RIG_STAGING_OK legs=3` (the staged settings row beside `subagents`; the identity-namespaced `PI_/TART_ARCHITECT_LOOP=0` env row; the pi spelling refuted on the tart boot; the compaction rows still context_window-only) + `WIRE_GOLDEN_OK body+tools+params+session=exact` at the canonical seat with the arm staged (TOOLS `af3bf2d7…` through the flip) — no parity path rides the app default | §8 | PASS |
| AC7 | `SUITE_PAR_OK runs=1829` 0F/0E/5S (1822 base + 7 pins, count a FINDING); `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`; `SCOPE_DOCS_OK touch_set=10 register_sites=1 playbook_text=byte_identical docs=2`; MUST-NOT byte-identical to `a3bea81` (judge-verified: tools/ 0 bytes, bin/tart comment-only, the must-not sample 0 bytes); deviations itemized (the flip, the pin move, the foreign-assert re-seat, the two-leg staging, the comment shape choice); no builder commits; no push | §5/§8 | PASS |

- **Iteration** — **CONTINUE.** The delivered arm is the frozen contract faithful at every seam (L1–L5 diff-read line by line: the two registry rows, the predicate re-seat, the comment-only bin/tart, the two-leg staging, the one declared move with discrimination preserved, the `/loop_default` family, the docs), all NINE gates GREEN at the canonical seat with the arm staged — including the wire-golden BODY re-proof `d7bb1b19…` EXACT through the flip — with zero standing-guard regressions (1829 = 1822 + 7 pins, 0F/0E, the I95 battery green), and every deviation itemized per BRIEF §5, never silent. Integrate lane `core`.
