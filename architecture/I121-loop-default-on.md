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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section loop-default-on specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision loop-default-on`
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
