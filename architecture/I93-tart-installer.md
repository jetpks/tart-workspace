# I93: tart-installer

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I93 grounds — tart-installer

Plan: `notes/plan-20261111T054348Z-tart-installer.md` (committed `0a7d230`),
ENTRY 1 of 1 — the only entry. ONE repo (`repos/space-architect`), ONE lane
(`core`). Everything below was re-verified against the checked-out sources
this session (2026-11-11).

## G1 — the incident (why now)

2026-11-10: a tart-driven architect loop in
`~/architect/spaces/20261110-knowledge-builder` spawned the RETIRED
`architect-coordinator` role agent (space memory
`pi-port-tart-architect-roots-refresh-20261110`). Root cause: tart's
discovery roots carried coordinator-era content — `~/.tart/agents/` held
`architect-coordinator.md` + Oct-18 playbooks, and tart's only user skill
source was the stale `~/.claude/skills` — because NO gem installer knows
tart: `SkillInstaller::PROVIDERS` is `%w[claude codex opencode pi]`
(`lib/space_architect/skill_installer.rb:9`) and install-agents hardcodes
the pi agents dir. A manual refresh was applied same-day; this iteration
makes the refresh a first-class gem command so it cannot drift again.

## G2 — tart discovery facts (READ-ONLY grounds from `repos/tart`; that repo is never touched)

- Skills: user `<root>/skills` where root = `Agent::Session.default_root`,
  project `<cwd>/.tart/skills` — `repos/tart/lib/tart/skills.rb:55-61`
  (`load_from_dir(File.join(root, "skills"), "user")`, then
  `File.expand_path(".tart/skills", cwd)` in the project merge).
- Agents: user `<root>/agents`, project `<cwd>/.tart/agents` —
  `repos/tart/lib/tart/subagents/profiles.rb:23` (`PROJECT_DIR =
  File.join(".tart", "agents")`) and :31-36 (user tier
  `File.join(root, "agents")`).
- `default_root` = `File.join(Dir.home, ".tart")`
  (`repos/tart/lib/tart/agent/session.rb:72-74`) — **tart has NO env seam
  for its root.** Ruby's `Dir.home` reads `ENV["HOME"]`, so staging `HOME`
  stages tart's root exactly — that is the whole test seam, and it is the
  same seam the claude provider already uses
  (`Space::Core::XDG.home(env:)` = `env.fetch("HOME", Dir.home)`,
  space-cadet 9.2.0 `space_core/xdg.rb:17`). **Do NOT invent a
  `TART_*` env override** — plan constraint, and there is nothing in tart
  to honor it.
- Architecture frame: BRIEF §6 (extension ruling 2026-10-13,
  build-in-natively) — tart's architect surfaces are native; the gem's
  installer is catching up. The playbook text has ONE owner: the installed
  architect-loop extension renders it (`AgentInstaller::RENDER_SCRIPT`).
  tart gets the SAME render — no tart-specific playbook text, ever.

## G3 — the current installer seams (repos/space-architect @ `2c5ce379d6a9b0718d05e1d02dbf935d51d77969`, main, clean)

- `lib/space_architect/skill_installer.rb` — `PROVIDERS =
  %w[claude codex opencode pi].freeze` (:9); `dest_root` per-provider arms
  (:18-37) — the **claude arm is the exact template for tart**:
  `base = project ? Pathname.new(cwd) : Pathname.new(Space::Core::XDG.home(env: env))`
  then `base.join(".claude", "skills")`. `install` (:39),
  conflict/force/dry-run in `install_skill` (:68-90),
  `same_content?` (:92). Unknown-provider error template:
  `Unknown provider '#{provider}'. Expected one of: #{PROVIDERS.join(', ')}`
  (:34, :54) — adding `"tart"` to PROVIDERS grows the message
  automatically.
- `lib/space_architect/agent_installer.rb` — `install(env:, force:,
  dry_run:, dest: nil, extension_dir: nil)` (:53); `dest ||=` existing
  lib-level `dest:` seam (:61); `remove_stale_coordinator(dest, ...)` is
  ALREADY dest-relative (:70-77) — zero changes needed there;
  `default_dest` (:79-81) = `PI_AGENTS_DIR` env or
  `<PI_CODING_AGENT_DIR|~/.pi/agent>/agents`; `RENDER_SCRIPT` (:23-38)
  renders all four roles from the installed extension via node — provider-
  independent by construction (it knows nothing about dest).
- `lib/space_architect/cli/architect.rb` — InstallSkills :1175-1199
  (`--provider` default pi, pass-through), InstallExtensions :1201-1217,
  InstallAgents :1220-1243 (**no `--provider` option**; desc :1221
  hardcodes `~/.pi/agent/agents`; the say line :1233 hardcodes
  `role playbooks for pi`), Install one-shot :1245-1271 (skills →
  extension → agents, ordering comment :1244-1248; `--provider` desc
  :1248 is skills-worded but passes through to all three steps).
- Error path: `handle_errors` rescues `Space::Core::Error` → message +
  `exit_code: 1` (space-cadet `space_core/cli/helpers.rb:64-73`);
  `Space::Architect::CLI.call` returns the exit code (`cli.rb:26-41`).
- Help: dry-cli usage renders `desc` + option descs —
  `bundle exec exe/architect install-agents --help` verified live this
  session (prints the hardcoded `~/.pi/agent/agents` desc today).
- `Install#call` needs no space.yaml (verified live: the install commands
  run standalone from any cwd; `project_config` is
  `Space::Core::Config.load`, env-driven).

## G4 — the test seams to extend (all staged-HOME hermetic)

- `test/test_helper.rb:103-112` — `temp_env`: mktmpdir root +
  `{HOME, XDG_CONFIG_HOME, XDG_STATE_HOME}` env hash; `invoke(*argv)`
  (:73-78) drives the CLI in-process returning `[out, err]`;
  `with_env(vars)` (:89-101) stages process ENV.
- `test/skill_installer_test.rb` — dest_root pins per provider
  (global/project), install/idempotence/conflict/force/dry-run pins, all
  against `temp_env`. The tart pins are mechanical copies with the claude
  arm's staging.
- `test/agent_installer_test.rb` — STUB_EXTENSION (:42-52): a minimal
  importable `.ts` (resolveConfig + renderAgentFile) rendered for real by
  node through the actual RENDER_SCRIPT pipeline; env pins
  `PI_AGENTS_DIR`/`PI_CODING_AGENT_DIR`/`SPACE_ARCHITECT_GLOBAL_CONFIG`.
  The suite ALREADY runs node (v24.18.0 on PATH this session).
- `test/architect_cli_test.rb` — the `invoke`+`with_env` CLI-level pin
  pattern (e.g. :1301 variant-promote). No existing CLI test covers the
  install commands — C-pins are the first; the stub extension is
  duplicated there with a provenance comment (the
  `strip_ac1_placeholder!` "Duplicated from … test_helper.rb is outside
  this lane's declared touch set" precedent).
- `test/help_test.rb` pins command NAMES only (:33-36), never descs — desc
  updates do not touch it.

## G5 — spec-time measurements (the judge's calibration literals)

- Base: `repos/space-architect` @ `2c5ce37` (= plan base, main, tree
  clean before AND after the suite run — no residue).
- Suite: `bundle exec rake` → **693 runs, 3520 assertions, 0 failures,
  0 errors, 0 skips**, wall ~99 s (measured this session).
- Live base behavior (measured, staged HOME): `install-skills --provider
  tart --dry-run` → `Unknown provider 'tart'. Expected one of: claude,
  codex, opencode, pi`, exit 1. `install-skills --provider pi --dry-run`
  → `Would install skills for pi → ~/.pi/agent/skills` + per-skill lines
  (terminal.path renders the staged-HOME prefix as `~`).
- `RENDER_SCRIPT` region sha256 (extraction frozen in the stays-intact
  gate): `a3a62d75e6fff8a7b121f835f99d7531792684ad35b2348b97ec02f087c017b9`.
- `Space::Core::XDG.home(env: {"HOME"=>"/tmp/x"})` → `/tmp/x` (probed) —
  the staged-HOME seam for the tart arms.

## G6 — landing frame

Integration branch **`project/tart-installer`** on `repos/space-architect`
— NOT the space-wide `project/pi-port`; the driver verifies the lane
record's `integration_branch` reads `project/tart-installer` (the I86/I92
normalization precedent). The loop stops at the integrated branch + a PR
body in `build/land/`; NO pushes, no PR filing — the owner pushes, lands,
tags the release, then runs `architect install --provider tart` on this
machine (the plan's post-landing follow-ups).

## Open questions (for the judge)

1. **No version bump in-lane** — `lib/space_architect/version.rb` is
   frozen untouched (9.9.1); the plan's tag-driven release is the owner's
   post-landing follow-up and house history bumps versions in separate
   release commits (`79320f0 bump to 9.9.1`). If the judge wants the bump
   in the PR, that is a ruling, not a lane change.
2. **The tart one-shot still requires the installed pi extension** for
   the playbook render (the render pipeline is untouched — one owner of
   the text). The extension STEP is skipped, not the dependency: on a
   pi-less machine `install --provider tart` fails at the agents step
   with the existing loud error naming `architect install-extensions`.
   Spec freezes this as intended (the incident machine has pi + the
   extension; the plan's constraint "the playbook render pipeline is
   untouched" leaves no alternative).
3. **`install-skills --project` for tart** lands at `<cwd>/.tart/skills`
   (tart's project discovery root, G2). pi's project arm lands at
   `<cwd>/skills` today (pinned by `test_dest_root_pi_project`) — an
   existing pi-side quirk this iteration does NOT touch (out of scope,
   regression-frozen).

## Specification

# I93 specification — tart-installer

**Objective.** `tart` becomes a first-class installer target: one
`architect install --provider tart` refreshes everything tart reads —
`~/.tart/skills` and `~/.tart/agents` — with the same idempotence, force,
dry-run, and stale-coordinator-cleanup semantics the pi target has
(BRIEF §6 frame: tart's architect surfaces are native; the gem catches
up). The retired coordinator must not be resurrectable by any tart
install path. Plan ENTRY 1 acceptance directions 1–5, frozen below.

**Repo + base.** `repos/space-architect` @
`2c5ce379d6a9b0718d05e1d02dbf935d51d77969` (`main`, clean). Verification
gate: `bundle exec rake` (default task = full minitest suite), zero
failures — measured base: **693 runs / 3520 assertions / 0F / 0E / 0S**,
~99 s.

## The contract

### L1 — SkillInstaller: the tart arm (`lib/space_architect/skill_installer.rb`)

- `PROVIDERS` becomes `%w[claude codex opencode pi tart].freeze`. The
  unknown-provider error TEMPLATE is untouched — the vocabulary it prints
  grows to `claude, codex, opencode, pi, tart` automatically.
- `dest_root` gains exactly one arm, shaped on the claude arm:

  ```ruby
  when "tart"
    base = project ? Pathname.new(cwd) : Pathname.new(Space::Core::XDG.home(env: env))
    base.join(".tart", "skills")
  ```

  Global → `<HOME>/.tart/skills`; `--project` → `<cwd>/.tart/skills`.
  **The tart arm reads NO env override** — tart has no root env seam
  (Grounds G2); `HOME` via `XDG.home(env:)` is the whole seam, exactly
  like claude. `PI_CODING_AGENT_DIR` must NOT influence the tart dest.
- `install`, `install_skill`, `same_content?`, `source_skills`: untouched
  — conflict/force/dry-run/idempotence semantics reach tart unchanged.

### L2 — AgentInstaller: provider parameter (`lib/space_architect/agent_installer.rb`)

- New constant `PROVIDERS = %w[pi tart].freeze`. `install` gains a
  `provider: "pi"` keyword (full signature: `install(env: ENV,
  provider: "pi", force: false, dry_run: false, dest: nil,
  extension_dir: nil)`). The provider is validated FIRST — before the
  extension lookup and before any render — raising
  `Space::Core::Error, "Unknown provider '#{provider}'. Expected one of: #{PROVIDERS.join(', ')}"`
  (same template as SkillInstaller).
- `default_dest` gains the provider: `"pi"` → the EXISTING expression
  byte-for-byte (`PI_AGENTS_DIR` env, else `<PI_CODING_AGENT_DIR|~/.pi/agent>/agents`);
  `"tart"` → `Pathname.new(Space::Core::XDG.home(env: env)).join(".tart", "agents")`.
  The tart arm ignores `PI_AGENTS_DIR`/`PI_CODING_AGENT_DIR` entirely
  (tart has no env seam). An explicit `dest:` still wins over the
  provider-derived default (the existing test seam).
- `RENDER_SCRIPT`, `render_via_node`, `remove_stale_coordinator`,
  `write_agent`, `locate_extension`: **byte-untouched** — one render, two
  dest roots; the stale-coordinator removal is already dest-relative, so
  tart gets it for free. The render source stays the installed pi
  extension for BOTH providers (tart has no extension of its own; the
  missing-extension error naming `architect install-extensions` is the
  intended failure on a pi-less machine — Grounds open question 2).
- The module header comment is updated to tell the truth for both
  targets (pi `~/.pi/agent/agents`, tart `~/.tart/agents`).

### L3 — CLI InstallSkills (`cli/architect.rb`)

- Command desc UNCHANGED (already provider-neutral). The `--provider`
  option desc becomes EXACTLY:
  `Skill install target: claude | codex | opencode | pi | tart (default: pi)`
- Everything else pass-through; the existing say-line shape
  (`<verb> skills for <provider> → <path>`) already prints the provider.

### L4 — CLI InstallAgents (`cli/architect.rb`)

- New option: `option :provider, default: "pi", desc: "Playbook install target: pi | tart (default: pi)"`
  (placed before `:force`), passed through as `provider:`.
- The say line's hardcoded `for pi` becomes `for #{provider}` — pi
  output byte-preserved by the default.
- Desc becomes EXACTLY:
  `Install the role playbooks (architect-spec/builder/judge/narrator) to the provider's agents dir (~/.pi/agent/agents for pi, ~/.tart/agents for tart), rendered from the installed architect-loop extension, and remove a stale architect-coordinator.md`
- The class comment above is updated for both targets (it still says
  "Role playbooks to ~/.pi/agent/agents" today).

### L5 — CLI Install one-shot (`cli/architect.rb`)

- Provider validated FIRST, before any step runs (no partial side
  effects):
  - `pi` or `tart` → proceed.
  - any other SkillInstaller provider (`claude`, `codex`, `opencode`) →
    `Space::Core::Error` with EXACTLY this template:
    `#{provider} is a skills-only provider — architect install runs the full stack (skills, extension, playbooks) for pi or tart; for skills only, run: architect install-skills --provider #{provider}`
  - anything else → `Space::Core::Error, "Unknown provider '#{provider}'. architect install supports: pi, tart"`.
- `--provider pi` (default): **byte-preserved output and behavior** —
  skills → extension → agents, the existing say lines untouched.
- `--provider tart`: tart skills, then the extension step is SKIPPED
  (tart has no pi extension; its surfaces are native) with EXACTLY one
  say line in its place —
  `extension: skipped (tart's architect surfaces are native — no pi extension step)`
  — then tart agents (provider passed through). Output order: skills
  block, skip line, playbooks block. The string `Extensions source` NEVER
  appears in tart output. The ordering comment above the class is updated
  to state the tart skip.
- Desc becomes EXACTLY:
  `Install everything for this machine: skills, the architect-loop extension (pi only), then the role playbooks (--provider pi|tart, default pi)`
- The `--provider` option desc becomes EXACTLY:
  `Full-stack install target: pi | tart (default: pi; skills-only providers are rejected — use install-skills for those)`

### L6 — the 15 new test pins (EXACTLY these; suite grows 693 → **708 runs**)

Additive-only edits to the three named test files (zero deleted lines).
House style: `# frozen_string_literal: true`, the existing `temp_env` /
`invoke` / `with_env` seams, no new deps, no sleeps.

`test/skill_installer_test.rb` (+7):

1. `test_dest_root_tart_global` — dest == `<tmp>/home/.tart/skills`;
   merge a bogus `PI_CODING_AGENT_DIR` into the env and assert the tart
   dest is UNAFFECTED (the no-env-seam property).
2. `test_dest_root_tart_project` — dest == `<cwd>/.tart/skills`.
3. `test_install_tart_copies_all_skills` — all five skills `:installed`,
   `SKILL.md` on disk (mirror the claude pin's shape).
4. `test_install_tart_rerun_is_unchanged` — second install all
   `:unchanged`.
5. `test_install_tart_conflict_raises_without_force_and_force_updates` —
   tampered dest raises `Space::Core::Error` matching /Refusing to
   overwrite/; `force: true` → `:updated`, content restored.
6. `test_install_tart_dry_run_reports_without_writing` — fresh dest:
   `:would_install`, nothing on disk; tampered dest: `:conflict` without
   force, `:would_update` with force, tampered bytes survive.
7. `test_unknown_provider_message_lists_tart` — the raised message
   includes the exact substring `claude, codex, opencode, pi, tart`.

`test/agent_installer_test.rb` (+4):

8. `test_tart_provider_installs_the_four_playbooks_to_dot_tart_and_removes_a_stale_coordinator`
   — `install(env:, provider: "tart", extension_dir: @ext_dir)`; dest_root
   == `Pathname.new(File.join(@tmp[:root], "home", ".tart", "agents"))`
   (the helper env's `PI_AGENTS_DIR`/`PI_CODING_AGENT_DIR` stay SET —
   the passing test proves the tart arm ignores them); the four
   `architect-<role>.md` `:installed` with the stub-rendered bytes; a
   planted `architect-coordinator.md` reported `:removed` and gone.
9. `test_tart_playbooks_are_byte_identical_to_the_pi_render` — install
   both providers (same stub extension, same env); for each role,
   `File.read` of the pi dest == `File.read` of the tart dest.
10. `test_tart_dry_run_reports_the_stale_coordinator_removal_without_deleting`
    — `dry_run: true` reports `:would_remove`; the file's bytes survive.
11. `test_unknown_agent_provider_raises_naming_pi_and_tart` —
    `provider: "bogus"` raises `Space::Core::Error` matching
    /Unknown provider 'bogus'. Expected one of: pi, tart/.

`test/architect_cli_test.rb` (+4) — `invoke` + `with_env`; the stub
extension is DUPLICATED into this file with a provenance comment
(`Duplicated from agent_installer_test.rb — test/test_helper.rb is
outside this lane's declared touch set`), staged at
`<PI_CODING_AGENT_DIR>/git/gate.local/stub/pi-extensions/architect-loop.ts`,
with `SPACE_ARCHITECT_GLOBAL_CONFIG` pointed at a written temp yaml (node
runs for real — the suite already depends on it):

12. `test_install_skills_provider_tart_cli` — `invoke("install-skills",
    "--provider", "tart")`; out matches /skills for tart/ and the staged
    skills exist under `<HOME>/.tart/skills`.
13. `test_install_agents_provider_tart_cli` — stale coordinator planted;
    `invoke("install-agents", "--provider", "tart")`; out matches
    /role playbooks for tart/; the four playbooks exist under
    `<HOME>/.tart/agents`; the coordinator file is gone.
14. `test_install_provider_tart_skips_the_extension_step` —
    `invoke("install", "--provider", "tart")`; out contains the skills
    line naming `.tart/skills`, then the frozen skip line, then the
    playbooks line naming `.tart/agents` (assert the ORDER via string
    indices); out NEVER contains `Extensions source`; skills and
    playbooks on disk.
15. `test_install_rejects_a_skills_only_provider` —
    `invoke("install", "--provider", "claude")`; err matches the frozen
    skills-only message for `claude`; `<HOME>/.claude` does NOT exist
    (validation precedes every side effect).

### L7 — docs

`docs/reference/project.md` MAY be updated (in the touch set): the
install-skills provider row lists all five providers with default `pi`
(its current `claude` default is stale drift) and the example comment
gains `tart`. Not AC-gated beyond scope.

### L8 — boundaries

- **Must NOT change:** `lib/space_architect/extension_installer.rb`; the
  bundled `skill/` tree; `lib/space_architect/version.rb` (no version
  bump — the tag-driven release is the owner's post-landing follow-up);
  `test/extension_installer_test.rb`; `test/help_test.rb`;
  `space-architect.gemspec`; `Gemfile`; `Gemfile.lock` (no new deps);
  anything under `repos/tart` (read-only grounds). `RENDER_SCRIPT` bytes
  frozen (the gate sha-pins the region).
- The playbook render pipeline is untouched — one render, two dest
  roots. No tart-specific playbook text, ever.
- No env-var overrides invented for tart's home (it has none).
- No refactors beyond the contract; house style (frozen_string_literal,
  terminal seams, dry pastel); the three touched test files are
  additive-only.

## Lane plan

ONE lane, `core`, repo `space-architect`. Touch set below (the fenced
block is the frozen source of truth). Effort at dispatch: **medium** — a
mechanical provider-arm addition with frozen strings and named pins;
judgment confined to pin placement and house style.

```lanes
- name: core
  repo: space-architect
  touch:
    - lib/space_architect/skill_installer.rb
    - lib/space_architect/agent_installer.rb
    - lib/space_architect/cli/architect.rb
    - test/skill_installer_test.rb
    - test/agent_installer_test.rb
    - test/architect_cli_test.rb
    - docs/reference/project.md
    - build/I93-tart-installer-core/scratch/**
    - build/I93-tart-installer-core/report.md
    - build/land/space-architect-pr-body-*.md
```

## Verification commands (exact; all tested this session)

- House bar (cwd `repos/space-architect`): `bundle exec rake` →
  `708 runs, …, 0 failures, 0 errors, 0 skips` (693 base + exactly the
  15 declared pins).
- Live CLI smoke (staged HOME; node on PATH):
  `HOME=<tmp> bundle exec exe/architect install-skills --provider tart`
  then `--dry-run` / `--force` / `--project` variants;
  `install-agents --provider tart` against a stub extension staged under
  `<PI_CODING_AGENT_DIR>/git/<host>/<owner>/pi-extensions/architect-loop.ts`
  with `SPACE_ARCHITECT_GLOBAL_CONFIG` set;
  `install --provider tart`; `install --provider claude` (expect the
  frozen rejection, exit 1, zero side effects).
- Truth: `bundle exec exe/architect install-agents --help`,
  `install --help`, `install-skills --help`.

## Landing

The integrator merges the lane onto **`project/tart-installer`** on
`repos/space-architect` (created from `2c5ce37`) — NOT the space-wide
`project/pi-port`; the driver verifies the lane record's
`integration_branch` reads `project/tart-installer` (the I86/I92
normalization precedent). The lane also writes the PR body to
`build/land/space-architect-pr-body-<UTC>.md`: what/why (the 2026-11-10
coordinator-relapse incident), the one-render-two-dests design, the
15-pin test growth, the measured suite line, and the owner's
post-landing steps (push, PR, tag-driven release, then
`architect install --provider tart` on this machine). NO pushes, no PR
filing by the loop.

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
`architect rehearse tart-installer` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze tart-installer` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse tart-installer` — before the freeze, while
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
subsection per lane. A copy is written to build/I93-tart-installer-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section tart-installer prompt --append --lane <lane> --from build/I93-tart-installer-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I93-tart-installer-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence tart-installer --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section tart-installer verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify tart-installer`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
