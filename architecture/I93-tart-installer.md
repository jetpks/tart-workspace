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

# I93 acceptance criteria — tart-installer

Property-level, each independently judgeable. The frozen ```gates
block below (9 bespoke gates, era prefix t93, mktemp-only scratch — no
repo-local gate residue) is the runnable floor. Calibration: the base
literals (suite 693/3520/0F/0E/0S; base SHA; RENDER_SCRIPT sha) are
exactness-frozen from THIS session's measurements; the patched suite
literal (708 runs) is exactness-frozen by construction — growth is
exactly the 15 named pins, no more, no fewer.

## AC preamble — declared states at base `2c5ce379d6a9b0718d05e1d02dbf935d51d77969`

- Base: `repos/space-architect` @ `2c5ce37` (main, tree clean before
  AND after a full `bundle exec rake`; suite **693 runs / 3520
  assertions / 0 failures / 0 errors / 0 skips**, wall ~99 s — measured
  this session). node v24.18.0 on PATH (the agent render pipeline runs
  it for real, in-suite and in gates).
- `scope`, `stays-intact` — GREEN-expected at base (clean tree; all
  no-diff/assertion legs vacuously true).
- `suite` — declared **RED at base**: the gate greps the PATCHED
  literal `708 runs`; base prints 693.
- `skills-tart-live`, `agents-tart-live`, `one-shot-tart-live`,
  `one-shot-reject`, `help-truth`, `pr-body` — declared **RED at
  base**, each on its declared leg: `install-skills --provider tart`
  errors `Unknown provider 'tart'` (measured this session);
  `install-agents --provider tart` dies on the unknown dry-cli option;
  `install --provider tart` dies at the skills step;
  `install --provider claude` at base PROCEEDS (creates `.claude`
  skills under the staged HOME, then fails at the extension step
  against the gate's instant-fail fake `pi` shim — the gate's frozen
  rejection message is absent and `$H/.claude` exists); the `--help`
  output carries the pi-only descs; no `build/land/` PR body exists.
- Expected rehearsal vector at base: **2 GREEN / 7 RED**, every RED on
  its declared absent/drifted-deliverable leg.
- No carried flake preamble: the suite showed zero flake classes this
  session and in recent history; the live CLI gates are deterministic
  (staged HOME, stub extension, fake-pi shim — no network, no timing
  bets).

## AC1 — tart skills install (plan direction 1)

`architect install-skills --provider tart` installs the five bundled
skills to `<HOME>/.tart/skills`; `--project` installs to
`<cwd>/.tart/skills`. Idempotent rerun (all `:unchanged`), conflict
refusal without `--force` (`Space::Core::Error` matching /Refusing to
overwrite/), `--force` update, and dry-run (`:would_install` /
`:unchanged` / `:conflict` / `:would_update`, zero writes) byte-match
the existing providers' semantics — the shared `install_skill` code
path, never a tart fork of it. The tart arm reads NO env override
(`PI_CODING_AGENT_DIR` must not move it); the unknown-provider error
lists the grown vocabulary `claude, codex, opencode, pi, tart`.
Carried by: pins 1–7 + 12 (Specification L6), gates `skills-tart-live`,
`suite`.

## AC2 — tart playbook install (plan direction 2)

`architect install-agents --provider tart` renders the four role
playbooks from the installed architect-loop extension to
`<HOME>/.tart/agents` — bytes IDENTICAL to the pi render from the same
extension (one render, two dest roots; RENDER_SCRIPT sha-frozen) — and
removes a stale `architect-coordinator.md` found there (dry-run reports
`:would_remove`, never deletes). The tart arm ignores
`PI_AGENTS_DIR`/`PI_CODING_AGENT_DIR`; `--provider pi` (default)
behavior is byte-preserved; an unknown provider raises
`Unknown provider '<p>'. Expected one of: pi, tart` BEFORE any render.
Carried by: pins 8–11 + 13, gate `agents-tart-live`, `suite`.

## AC3 — the tart one-shot (plan direction 3)

`architect install --provider tart` performs tart skills, prints exactly
one skip line — the frozen
`extension: skipped (tart's architect surfaces are native — no pi extension step)`
— in place of the extension step, then tart agents; the string
`Extensions source` never appears; output order is skills → skip →
playbooks. `--provider pi` output and behavior byte-preserved. The
one-shot validates the provider BEFORE any side effect: skills-only
providers (`claude`/`codex`/`opencode`) die with the frozen message
naming `install-skills` (Specification L5); anything else dies with
`Unknown provider '<p>'. architect install supports: pi, tart`. Both
exit nonzero with zero filesystem side effects. Carried by: pins 14–15,
gates `one-shot-tart-live`, `one-shot-reject`.

## AC4 — help tells the truth for both targets (plan direction 4)

The five frozen desc strings (Specification L3/L4/L5) ship byte-exact;
`install-agents --help` names BOTH `~/.pi/agent/agents` and
`~/.tart/agents` and shows the new `--provider` option;
`install --help` carries `(pi only)` for the extension step;
`install-skills --help` names all five providers. No shared desc
hardcodes a pi-only path. The class comments above InstallAgents and
Install are updated to match. Presence-grep is a tripwire here — the
property is the frozen strings themselves, judgeable by reading the
diff. Carried by: gate `help-truth`.

## AC5 — regression: everything else byte-frozen (plan direction 5)

`bundle exec rake` at the lane tree: exit 0 and exactly **708 runs**
(693 base + exactly the 15 declared pins), `0 failures, 0 errors,
0 skips`. The diff contains ZERO changes to:
`lib/space_architect/extension_installer.rb`, the bundled `skill/`
tree, `lib/space_architect/version.rb` (no version bump — release is
the owner's post-landing tag), `test/extension_installer_test.rb`,
`test/help_test.rb`, `space-architect.gemspec`, `Gemfile`,
`Gemfile.lock`. `RENDER_SCRIPT` bytes unchanged (sha-pinned). The three
touched test files are ADDITIVE-ONLY (zero deleted lines each). Nothing
outside the frozen touch set is modified or created in the repo tree.
Carried by: gates `suite`, `scope`, `stays-intact`.

## AC6 — landing artifacts

The lane writes the PR body to `build/land/space-architect-pr-body-*.md`
(space tree): what/why (the 2026-11-10 tart coordinator-relapse
incident), the one-render-two-dest-roots design, the 15-pin growth and
measured suite line, and the owner's post-landing steps (push,
PR, tag-driven release, then `architect install --provider tart` on
this machine). The lane record's `integration_branch` is
`project/tart-installer` (driver-set, I86/I92 normalization precedent).
NO pushes, no PR filing. Carried by: gate `pr-body` (existence +
content floor; the judge reads the body for the rest).

```gates
---
# I93 gate battery — bespoke, 9 gates, era prefix t93 (mktemp-only
# scratch; no repo-local gate residue). Base literals frozen from this
# session's measurements at repos/space-architect @ 2c5ce37; the
# patched suite literal (708 runs) is frozen by construction (693 base
# + exactly the 15 declared pins). /bin/sh: no set -e — every leg
# chains its own exit; every gate ends in a sentinel echo +
# stdout_match. Judge-time remap: cwd repos/space-architect → the lane
# worktree; ../.. from either resolves to the space root. Seven gates
# are declared RED at base — see the preamble. Live gates stage HOME
# in mktemp, render through a stub extension via node, and shim a
# fake instant-fail `pi` — no network, no real user dirs touched.
- id: suite
  ac: AC5
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (greps the patched literal 708; base prints
    # 693 — preamble). The lane suite: ec=0 and exactly 708 runs
    # (693 base + exactly the 15 declared pins), 0F/0E/0S.
    out=$(bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    echo "$out" | grep -q "708 runs, " || { echo "FAIL suite: runs literal drift (want '708 runs' = 693 base + 15 declared pins; base is 693)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL suite: nonzero F/E/S"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: scope
  ac: AC5
  cwd: repos/space-architect
  cmd: |-
    # GREEN at base (clean tree). Every modified/untracked path in the
    # tree under test is inside the frozen touch set (lane work is
    # UNCOMMITTED at the lane tree — porcelain shows it).
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(lib/space_architect/skill_installer\.rb|lib/space_architect/agent_installer\.rb|lib/space_architect/cli/architect\.rb|test/skill_installer_test\.rb|test/agent_installer_test\.rb|test/architect_cli_test\.rb|docs/reference/project\.md)$' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths:"; echo "$bad"; exit 1; fi
    echo SCOPE_OK
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC5
  cwd: repos/space-architect
  cmd: |-
    # GREEN at base (every no-diff leg vacuously true). The
    # regression freeze: extension installer, bundled skills, version,
    # deps, and the untouched test files carry ZERO diff; RENDER_SCRIPT
    # bytes sha-pinned; the three touched test files are additive-only.
    base=2c5ce379d6a9b0718d05e1d02dbf935d51d77969
    git diff --quiet "$base" -- lib/space_architect/extension_installer.rb skill lib/space_architect/version.rb test/extension_installer_test.rb test/help_test.rb space-architect.gemspec Gemfile Gemfile.lock || { echo "FAIL stays-intact: frozen-path diff:"; git diff --stat "$base" -- lib/space_architect/extension_installer.rb skill lib/space_architect/version.rb test/extension_installer_test.rb test/help_test.rb space-architect.gemspec Gemfile Gemfile.lock; exit 1; }
    sha=$(sed -n '/RENDER_SCRIPT = <<~JS/,/^      JS$/p' lib/space_architect/agent_installer.rb | shasum -a 256 | cut -d' ' -f1)
    [ "$sha" = "a3a62d75e6fff8a7b121f835f99d7531792684ad35b2348b97ec02f087c017b9" ] || { echo "FAIL stays-intact: RENDER_SCRIPT bytes drifted (sha $sha)"; exit 1; }
    for f in test/skill_installer_test.rb test/agent_installer_test.rb test/architect_cli_test.rb; do
      del=$(git diff "$base" -- "$f" | grep -c '^-[^-]' || true)
      [ "$del" = "0" ] || { echo "FAIL stays-intact: $f deletes $del line(s) — test pins are additive-only"; exit 1; }
    done
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
- id: skills-tart-live
  ac: AC1
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (first command errors 'Unknown provider
    # tart' — measured this session). Live CLI: tart skills global /
    # project / dry-run / conflict / force / unknown-vocabulary, all
    # against a staged mktemp HOME.
    H=$(mktemp -d /tmp/t93skills.XXXXXX); P=$(mktemp -d /tmp/t93proj.XXXXXX)
    export HOME="$H" XDG_CONFIG_HOME="$H/xdg" BUNDLE_GEMFILE="$PWD/Gemfile"
    bundle exec exe/architect install-skills --provider tart > "$H/out1" 2>&1 || { echo "FAIL skills-tart: install ec"; cat "$H/out1"; rm -rf "$H" "$P"; exit 1; }
    grep -q "skills for tart" "$H/out1" || { echo "FAIL skills-tart: say line"; cat "$H/out1"; rm -rf "$H" "$P"; exit 1; }
    for s in architect architect-discuss architect-action architect-status architect-research; do
      [ -f "$H/.tart/skills/$s/SKILL.md" ] || { echo "FAIL skills-tart: missing $s"; rm -rf "$H" "$P"; exit 1; }
    done
    bundle exec exe/architect install-skills --provider tart > "$H/out2" 2>&1
    [ "$(grep -c unchanged "$H/out2")" = "5" ] || { echo "FAIL skills-tart: rerun not idempotent"; cat "$H/out2"; rm -rf "$H" "$P"; exit 1; }
    echo tampered > "$H/.tart/skills/architect/SKILL.md"
    bundle exec exe/architect install-skills --provider tart --dry-run > "$H/out3" 2>&1
    grep -q conflict "$H/out3" && [ "$(cat "$H/.tart/skills/architect/SKILL.md")" = tampered ] || { echo "FAIL skills-tart: dry-run conflict semantics"; cat "$H/out3"; rm -rf "$H" "$P"; exit 1; }
    bundle exec exe/architect install-skills --provider tart --force > "$H/out4" 2>&1
    grep -q updated "$H/out4" && [ "$(cat "$H/.tart/skills/architect/SKILL.md")" != tampered ] || { echo "FAIL skills-tart: force update"; cat "$H/out4"; rm -rf "$H" "$P"; exit 1; }
    (cd "$P" && bundle exec exe/architect install-skills --provider tart --project > "$H/out5" 2>&1)
    [ -f "$P/.tart/skills/architect/SKILL.md" ] || { echo "FAIL skills-tart: project variant dest"; cat "$H/out5"; rm -rf "$H" "$P"; exit 1; }
    out=$(bundle exec exe/architect install-skills --provider bogus 2>&1); ec=$?
    [ "$ec" -ne 0 ] && echo "$out" | grep -q "claude, codex, opencode, pi, tart" || { echo "FAIL skills-tart: unknown-provider vocabulary"; echo "$out"; rm -rf "$H" "$P"; exit 1; }
    rm -rf "$H" "$P"
    echo SKILLS_TART_OK
  expect:
    exit_code: 0
    stdout_match: SKILLS_TART_OK
- id: agents-tart-live
  ac: AC2
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (install-agents has no --provider option —
    # dry-cli error). Live CLI: tart playbooks render to ~/.tart/agents,
    # byte-identical to the pi render, stale coordinator removed,
    # dry-run reports without deleting. Stub extension staged under the
    # pi git-install layout; node renders for real.
    H=$(mktemp -d /tmp/t93agents.XXXXXX)
    export HOME="$H" XDG_CONFIG_HOME="$H/xdg" PI_CODING_AGENT_DIR="$H/.pi/agent" SPACE_ARCHITECT_GLOBAL_CONFIG="$H/architect.yaml"
    printf 'version: 1\nroles: {}\n' > "$H/architect.yaml"
    mkdir -p "$H/.pi/agent/git/gate.local/stub/pi-extensions" "$H/.tart/agents"
    cat > "$H/.pi/agent/git/gate.local/stub/pi-extensions/architect-loop.ts" <<'TS'
    import * as fs from "node:fs";
    export function resolveConfig(_startDir: string, _options: object): { roles: Record<string, { model: string }> } | null {
      return fs.existsSync(process.env.SPACE_ARCHITECT_GLOBAL_CONFIG || "")
        ? { roles: { spec: { model: "prov/x" }, builder: { model: "prov/x" },
                     judge: { model: "prov/x" }, narrator: { model: "prov/x" } } }
        : null;
    }
    export function renderAgentFile(role: string, config: { roles: Record<string, { model: string }> }): string {
      return `---\nname: architect-${role}\nmodel: ${config.roles[role].model}\n---\nplaybook body for ${role}`;
    }
    TS
    echo stale > "$H/.tart/agents/architect-coordinator.md"
    bundle exec exe/architect install-agents --provider tart > "$H/out1" 2>&1 || { echo "FAIL agents-tart: install ec"; cat "$H/out1"; rm -rf "$H"; exit 1; }
    grep -q "role playbooks for tart" "$H/out1" || { echo "FAIL agents-tart: say line"; cat "$H/out1"; rm -rf "$H"; exit 1; }
    for r in spec builder judge narrator; do
      [ -f "$H/.tart/agents/architect-$r.md" ] || { echo "FAIL agents-tart: missing architect-$r.md"; rm -rf "$H"; exit 1; }
    done
    [ ! -e "$H/.tart/agents/architect-coordinator.md" ] || { echo "FAIL agents-tart: stale coordinator survived"; rm -rf "$H"; exit 1; }
    grep -q "playbook body for spec" "$H/.tart/agents/architect-spec.md" || { echo "FAIL agents-tart: render content"; rm -rf "$H"; exit 1; }
    bundle exec exe/architect install-agents --provider pi > "$H/out2" 2>&1 || { echo "FAIL agents-tart: pi render ec"; cat "$H/out2"; rm -rf "$H"; exit 1; }
    diff -r "$H/.pi/agent/agents" "$H/.tart/agents" > /dev/null || { echo "FAIL agents-tart: tart render not byte-identical to pi render"; diff -r "$H/.pi/agent/agents" "$H/.tart/agents"; rm -rf "$H"; exit 1; }
    echo stale2 > "$H/.tart/agents/architect-coordinator.md"
    bundle exec exe/architect install-agents --provider tart --dry-run > "$H/out3" 2>&1
    grep -q would_remove "$H/out3" && [ "$(cat "$H/.tart/agents/architect-coordinator.md")" = stale2 ] || { echo "FAIL agents-tart: dry-run removal semantics"; cat "$H/out3"; rm -rf "$H"; exit 1; }
    rm -rf "$H"
    echo AGENTS_TART_OK
  expect:
    exit_code: 0
    stdout_match: AGENTS_TART_OK
- id: one-shot-tart-live
  ac: AC3
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (install --provider tart dies at the skills
    # step: unknown provider). The tart one-shot: skills → frozen skip
    # line → playbooks, in order, NO extension step output.
    H=$(mktemp -d /tmp/t93oneshot.XXXXXX)
    export HOME="$H" XDG_CONFIG_HOME="$H/xdg" PI_CODING_AGENT_DIR="$H/.pi/agent" SPACE_ARCHITECT_GLOBAL_CONFIG="$H/architect.yaml"
    printf 'version: 1\nroles: {}\n' > "$H/architect.yaml"
    mkdir -p "$H/.pi/agent/git/gate.local/stub/pi-extensions"
    cat > "$H/.pi/agent/git/gate.local/stub/pi-extensions/architect-loop.ts" <<'TS'
    import * as fs from "node:fs";
    export function resolveConfig(_startDir: string, _options: object): { roles: Record<string, { model: string }> } | null {
      return fs.existsSync(process.env.SPACE_ARCHITECT_GLOBAL_CONFIG || "")
        ? { roles: { spec: { model: "prov/x" }, builder: { model: "prov/x" },
                     judge: { model: "prov/x" }, narrator: { model: "prov/x" } } }
        : null;
    }
    export function renderAgentFile(role: string, config: { roles: Record<string, { model: string }> }): string {
      return `---\nname: architect-${role}\nmodel: ${config.roles[role].model}\n---\nplaybook body for ${role}`;
    }
    TS
    bundle exec exe/architect install --provider tart > "$H/out" 2>&1 || { echo "FAIL one-shot-tart: ec"; cat "$H/out"; rm -rf "$H"; exit 1; }
    grep -qF "extension: skipped (tart's architect surfaces are native — no pi extension step)" "$H/out" || { echo "FAIL one-shot-tart: frozen skip line absent"; cat "$H/out"; rm -rf "$H"; exit 1; }
    grep -q "Extensions source" "$H/out" && { echo "FAIL one-shot-tart: extension step ran"; cat "$H/out"; rm -rf "$H"; exit 1; }
    s=$(grep -nF "skills →" "$H/out" | head -1 | cut -d: -f1)
    e=$(grep -nF "extension: skipped" "$H/out" | head -1 | cut -d: -f1)
    a=$(grep -nF "role playbooks →" "$H/out" | head -1 | cut -d: -f1)
    [ -n "$s" ] && [ -n "$e" ] && [ -n "$a" ] && [ "$s" -lt "$e" ] && [ "$e" -lt "$a" ] || { echo "FAIL one-shot-tart: output order (skills=$s skip=$e agents=$a)"; cat "$H/out"; rm -rf "$H"; exit 1; }
    grep -qF ".tart/skills" "$H/out" && grep -qF ".tart/agents" "$H/out" || { echo "FAIL one-shot-tart: tart dests absent from output"; cat "$H/out"; rm -rf "$H"; exit 1; }
    [ -f "$H/.tart/skills/architect/SKILL.md" ] && [ -f "$H/.tart/agents/architect-spec.md" ] || { echo "FAIL one-shot-tart: files missing on disk"; rm -rf "$H"; exit 1; }
    rm -rf "$H"
    echo ONE_SHOT_TART_OK
  expect:
    exit_code: 0
    stdout_match: ONE_SHOT_TART_OK
- id: one-shot-reject
  ac: AC3
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (no validation exists: --provider claude
    # PROCEEDS — creates $H/.claude, then dies at the extension step
    # against the fake-pi shim; --provider bogus dies with the
    # SkillInstaller message, not the frozen one-shot message). The
    # fake `pi` (instant exit 1) keeps the base leg fast, hermetic,
    # and network-free at rehearsal AND judge time.
    H=$(mktemp -d /tmp/t93reject.XXXXXX)
    mkdir -p "$H/bin"; printf '#!/bin/sh\nexit 1\n' > "$H/bin/pi"; chmod +x "$H/bin/pi"
    export HOME="$H" XDG_CONFIG_HOME="$H/xdg" PATH="$H/bin:$PATH"
    out=$(bundle exec exe/architect install --provider claude 2>&1); ec=$?
    [ "$ec" -ne 0 ] || { echo "FAIL one-shot-reject: claude accepted (ec=0)"; echo "$out"; rm -rf "$H"; exit 1; }
    echo "$out" | grep -qF "claude is a skills-only provider — architect install runs the full stack (skills, extension, playbooks) for pi or tart; for skills only, run: architect install-skills --provider claude" || { echo "FAIL one-shot-reject: frozen skills-only message absent"; echo "$out"; rm -rf "$H"; exit 1; }
    [ ! -e "$H/.claude" ] || { echo "FAIL one-shot-reject: side effects before validation"; rm -rf "$H"; exit 1; }
    out=$(bundle exec exe/architect install --provider bogus 2>&1); ec=$?
    [ "$ec" -ne 0 ] && echo "$out" | grep -qF "Unknown provider 'bogus'. architect install supports: pi, tart" || { echo "FAIL one-shot-reject: frozen unknown message absent"; echo "$out"; rm -rf "$H"; exit 1; }
    rm -rf "$H"
    echo ONE_SHOT_REJECT_OK
  expect:
    exit_code: 0
    stdout_match: ONE_SHOT_REJECT_OK
- id: help-truth
  ac: AC4
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (pi-only descs — measured this session).
    # The frozen desc strings, live through dry-cli usage rendering.
    H=$(mktemp -d /tmp/t93help.XXXXXX); export HOME="$H"
    bundle exec exe/architect install-agents --help > "$H/h1" 2>&1
    grep -qF "~/.tart/agents" "$H/h1" && grep -qF "~/.pi/agent/agents" "$H/h1" && grep -qF -- "--provider=VALUE" "$H/h1" || { echo "FAIL help-truth: install-agents help"; cat "$H/h1"; rm -rf "$H"; exit 1; }
    bundle exec exe/architect install --help > "$H/h2" 2>&1
    grep -qF "(pi only)" "$H/h2" && grep -qF "Full-stack install target: pi | tart" "$H/h2" || { echo "FAIL help-truth: install help"; cat "$H/h2"; rm -rf "$H"; exit 1; }
    bundle exec exe/architect install-skills --help > "$H/h3" 2>&1
    grep -qF "claude | codex | opencode | pi | tart" "$H/h3" || { echo "FAIL help-truth: install-skills help"; cat "$H/h3"; rm -rf "$H"; exit 1; }
    rm -rf "$H"
    echo HELP_TRUTH_OK
  expect:
    exit_code: 0
    stdout_match: HELP_TRUTH_OK
- id: pr-body
  ac: AC6
  cwd: repos/space-architect
  cmd: |-
    # DECLARED RED AT BASE (no PR body exists). Existence + the frozen
    # content floor; the judge reads the body for the rest of AC6.
    SPACEROOT=$(cd ../.. && pwd)
    f=$(ls "$SPACEROOT"/build/land/space-architect-pr-body-*.md 2>/dev/null | head -1)
    [ -n "$f" ] || { echo "FAIL pr-body: no build/land/space-architect-pr-body-*.md (declared at base)"; exit 1; }
    grep -qF "install --provider tart" "$f" || { echo "FAIL pr-body: does not name the command"; exit 1; }
    grep -qi "coordinator" "$f" || { echo "FAIL pr-body: incident absent"; exit 1; }
    echo PR_BODY_OK
  expect:
    exit_code: 0
    stdout_match: PR_BODY_OK
```

## Builder Prompt

### core

# I93 tart-installer — lane `core` builder prompt

You are the builder for lane **core** of iteration **I93 tart-installer**
(space `20261009-pi-port`). Your contract is the FROZEN file
`architecture/I93-tart-installer.md` — Grounds, Specification (L1–L8),
Acceptance Criteria (AC1–AC6 + the 9-gate frozen battery). Read it first;
it is self-contained. Anything not in the contract is not the task.

## The task in one paragraph

`tart` becomes a first-class installer target in the space-architect gem
(repo `repos/space-architect`, base `2c5ce37`, main). One
`architect install --provider tart` refreshes everything tart reads —
`~/.tart/skills` and `~/.tart/agents` — with the pi target's exact
idempotence/force/dry-run/stale-coordinator semantics. One render
pipeline, two dest roots; no tart-specific playbook text; no invented
env overrides (tart has no root env seam — `HOME` staging is the whole
seam, exactly like the claude provider arm).

## What you deliver

1. The L1–L5 code changes in `lib/space_architect/skill_installer.rb`,
   `lib/space_architect/agent_installer.rb`,
   `lib/space_architect/cli/architect.rb` — with the FROZEN strings
   (vocabulary, error templates, skip line, five desc strings) byte-exact
   as the Specification freezes them.
2. EXACTLY the 15 named test pins (Specification L6) — additive-only
   edits to `test/skill_installer_test.rb` (+7),
   `test/agent_installer_test.rb` (+4), `test/architect_cli_test.rb`
   (+4, stub extension duplicated with the provenance comment). The suite
   grows 693 → **708 runs**, 0F/0E/0S. No 16th pin; no deleted lines in
   those three files.
3. Optional: `docs/reference/project.md` install-skills section refresh
   (in the touch set; not required).
4. The PR body at `build/land/space-architect-pr-body-<UTC>.md` (AC6
   content floor + the owner post-landing steps).
5. Your scratch + report: `build/I93-tart-installer-core/scratch/**`
   and `build/I93-tart-installer-core/report.md` (raw evidence: command
   output, the measured suite line, the live-gate results you re-ran).

## Boundaries (L8 — the scope/stays-intact gates enforce them)

- NEVER touch: `extension_installer.rb`, the bundled `skill/` tree,
  `version.rb` (no bump), `extension_installer_test.rb`, `help_test.rb`,
  the gemspec, `Gemfile`, `Gemfile.lock`, anything under `repos/tart`.
- `RENDER_SCRIPT` bytes are sha-frozen; `remove_stale_coordinator` and
  the render pipeline are untouched.
- No new deps, no sleeps, no new env vars. House style:
  `# frozen_string_literal: true`, the existing terminal/pastel seams.
- **Never commit, stage, or push anything.** Your work stays
  uncommitted at the lane tree (the no-commit protocol; the integrator
  owns commits). The git-write guard denying you is expected behavior.

## Verification (run all of it; the judge re-runs it cold)

- `cd repos/space-architect && bundle exec rake` →
  `708 runs, …, 0 failures, 0 errors, 0 skips`.
- The frozen gate battery is in the arch file's ```gates block. You can
  run any gate body by hand from the repo root; the live gates stage
  their own mktemp HOME, a stub extension, and a fake `pi` — they never
  touch the real `~/.tart`, `~/.pi`, or the network.
- Base behavior was measured at spec time; the 7 declared-RED gates go
  GREEN by your hand, the 2 declared-GREEN gates stay GREEN.

## Discipline

- PHASE 0 first: read the contract; if anything in it contradicts the
  checked-out sources, STOP and itemize the disagreement in your report
  rather than improvising (itemize-and-defend).
- Where the contract freezes a string, the string wins over your taste.
- Where the contract is silent (pin placement within a file, helper
  names, constant names beyond the frozen ones), house style decides;
  record judgment calls in the report.
- End the report with a STATUS line: `STATUS: DELIVERED` + the measured
  suite line, or `STATUS: BLOCKED` + the exact blocker.

## Builder Report

### core

# I93 tart-installer — lane `core` builder report

Repo: `repos/space-architect` lane worktree `build/I93-tart-installer-core/wt`
(@ `2c5ce379d6a9b0718d05e1d02dbf935d51d77969`, main, clean at start). Work
uncommitted at the lane tree (no-commit protocol; `git status --porcelain`
shows exactly the 7 touch-set files, nothing staged).

## PHASE 0 — contract vs checked-out sources

Zero disagreements. Every Grounds claim verified before coding:

- `SkillInstaller::PROVIDERS = %w[claude codex opencode pi].freeze` at
  `skill_installer.rb:9`; claude arm shape matches the L1 template (:18-20).
- `AgentInstaller.install(env: ENV, force:, dry_run:, dest:, extension_dir:)`
  at :53; `dest ||=` :61; `remove_stale_coordinator` dest-relative; `default_dest`
  :79-81; `RENDER_SCRIPT` :23-38 (sha `a3a62d75e6fff8a7b121f835f99d7531792684ad35b2348b97ec02f087c017b9`,
  re-hashed post-change — unchanged).
- CLI InstallSkills/InstallExtensions/InstallAgents/Install sections match
  Grounds G3 (pi-only `install-agents` say line, no `--provider` option, Install
  ordering comment, `Extensions source` only in InstallExtensions/one-shot pi arm).
- `test_helper.rb` seams at :73-112 (`invoke` :73-78, `with_env` :89-101,
  `temp_env` :103-112); STUB_EXTENSION + env pins in `agent_installer_test.rb`;
  `help_test.rb` pins command names only; `docs/reference/project.md:69` carried
  the stale `claude` default.
- space-cadet 9.2.0: `XDG.home(env:)` = `env.fetch("HOME", Dir.home)`;
  `handle_errors` rescues `Space::Core::Error` → message + `exit_code: 1`;
  `terminal.error` writes stderr (so pin 15's `err` assertion is correct);
  `project_config` = `Space::Core::Config.load` (env-driven, per-command memo).
- Probed live: dry-cli 1.4.1 renders descs UNWRAPPED on one line — the frozen
  help grep substrings survive intact (verified in `scratch/help-truth.txt`).

## Delivered

L1–L5 (byte-exact frozen strings), the 15 named pins, L7 docs refresh, PR body.

- `lib/space_architect/skill_installer.rb`: PROVIDERS + `tart`; one dest_root
  arm shaped exactly on the L1 template (`<HOME>/.tart/skills` global,
  `<cwd>/.tart/skills` project; no env override). `install`/`install_skill`/
  `same_content?`/`source_skills` untouched.
- `lib/space_architect/agent_installer.rb`: `PROVIDERS = %w[pi tart].freeze`;
  `provider: "pi"` keyword validated first (`validate_provider!`, same error
  template as SkillInstaller); `default_dest(env, provider)` — `pi` arm is the
  existing expression, `tart` arm is
  `Pathname.new(Space::Core::XDG.home(env: env)).join(".tart", "agents")`;
  header comment updated for both targets (one render, two dest roots).
- `lib/space_architect/cli/architect.rb`: InstallSkills `--provider` desc →
  `Skill install target: claude | codex | opencode | pi | tart (default: pi)`;
  InstallAgents new `--provider` option before `:force` + frozen desc +
  `for #{provider}` say line + both-targets class comment; Install — validation
  before every step (`validate_install_provider!`), frozen skills-only +
  unknown-provider messages, tart skip line
  `extension: skipped (tart's architect surfaces are native — no pi extension step)`
  in place of the extension step, provider passed through to both installers,
  frozen desc + option desc, ordering comment states the tart skip.
- Tests: +7 / +4 / +4 pins exactly as L6 names them; all three files
  additive-only (verified: `git diff 2c5ce37 -- <file> | grep -c '^-[^-]'` = 0
  for each). Stub extension duplicated into `architect_cli_test.rb` with the
  contract's provenance comment verbatim.
- `docs/reference/project.md`: provider row → default `pi`, lists all five
  targets; example comment gains tart.
- PR body: `build/land/space-architect-pr-body-20261111T063206Z.md` (space
  tree): incident, one-render-two-dests, 15-pin growth, measured suite line,
  owner post-landing steps, integration branch `project/tart-installer`.

## Measured suite line (the judge's calibration literal)

```
708 runs, 3591 assertions, 0 failures, 0 errors, 0 skips
```

`bundle exec rake`, exit 0, wall 98.38 s (`scratch/rake-full.log`). Base was
693 runs / 3520 assertions — growth is exactly the 15 declared pins.

## Frozen gate battery (run by hand from the repo root, bodies verbatim via
`scratch/run_gates.rb` — YAML-extracted, no transcription; log:
`scratch/gates-run.log`)

| Gate | Declared at base | Measured now |
|---|---|---|
| suite (AC5) | RED (708 literal) | GREEN — ec 0, `SUITE_OK` |
| scope (AC5) | GREEN | GREEN — `SCOPE_OK` |
| stays-intact (AC5) | GREEN | GREEN — `STAYS_INTACT_OK`, RENDER_SCRIPT sha matches |
| skills-tart-live (AC1) | RED | RED — see defect D1 below (legs 1–6 pass; leg 7 is the mechanics defect; leg 8 proven green by hand) |
| agents-tart-live (AC2) | RED | GREEN — `AGENTS_TART_OK` |
| one-shot-tart-live (AC3) | RED | GREEN — `ONE_SHOT_TART_OK` |
| one-shot-reject (AC3) | RED | GREEN — `ONE_SHOT_REJECT_OK` |
| help-truth (AC4) | RED | GREEN — `HELP_TRUTH_OK` |
| pr-body (AC6) | RED | RED — see defect D2 below (passes verbatim from the canonical repo cwd; body exists) |

Battery vector: 7 GREEN / 2 RED; every RED on a gate-body mechanics/path leg,
every gate's asserted property proven green by hand (below).

## PHASE-0-style itemized disagreements (supervisor ruling: itemize and defend)

### D1 — `skills-tart-live` leg 7 cannot pass as written (gate mechanics, not code)

Gate body leg: `(cd "$P" && bundle exec exe/architect install-skills --provider
tart --project > "$H/out5" 2>&1)` where `$P` is a mktemp dir. Bundler resolves
the relative executable path against the process cwd; from `$P` it exits 127
(`bundler: command not found: exe/architect`) for ANY repo content. Reproduced
three ways; even `bundle exec "$PWD/exe/architect"` from `$P` 127s (resolves
inside `$P`). At base rehearsal this leg never executed — the gate died on leg
1 (the declared RED), so the defect was invisible at spec time.

Defense that the asserted property holds on this branch (raw):

```
$ cd $T && HOME=$T/home bundle exec ruby $REPO/exe/architect install-skills --provider tart --project
Installed skills for tart → /private/tmp/t93projleg2.LfdrzU/.tart/skills
  architect-action: installed … (all five skills)
ec=0
$ ls $T/.tart/skills → architect architect-action architect-discuss architect-research architect-status  # PROJECT_DEST_OK
```

Carried in-suite by pins `test_dest_root_tart_project` and
`test_install_skills_provider_tart_cli`. Proposed one-line gate patch (owner's
to apply): capture `REPO=$(pwd)` before the subshell and invoke
`bundle exec "$REPO/exe/architect"` (or `bundle exec ruby "$REPO/exe/architect"`)
inside it. Gate leg 8 (unknown vocabulary) proven green by hand:

```
$ HOME=$T bundle exec exe/architect install-skills --provider bogus; echo $?
Unknown provider 'bogus'. Expected one of: claude, codex, opencode, pi, tart
1
```

### D2 — `pr-body` `SPACEROOT` resolution is wrong under the lane-worktree remap

Gate body: `SPACEROOT=$(cd ../.. && pwd)`. From canonical
`repos/space-architect`, `../..` = space root (verified: the gate body passes
verbatim from there — it finds the file). From the lane worktree
`build/I93-tart-installer-core/wt`, `../..` = `build/` — the preamble's
invariant "`../..` from either resolves to the space root" is false for the
wt nesting (`build/<iter>-<lane>/wt` is three levels down; every lane worktree
in this space, I33→I93, nests the same way). Raw:

```
SPACEROOT (from repos/space-architect) = /Users/eric/architect/spaces/20261009-pi-port
  → ls $SPACEROOT/build/land/space-architect-pr-body-*.md
  → …/build/land/space-architect-pr-body-20261111T063206Z.md   (found)
SPACEROOT2 (from wt) = /Users/eric/architect/spaces/20261009-pi-port/build
  → build/build/land/…                                          (absent)
```

The deliverable exists at the true space root:
`build/land/space-architect-pr-body-20261111T063206Z.md` (gate's content floor
greps pass: names `install --provider tart`, contains "coordinator"). Proposed
gate patch under the wt remap: `SPACEROOT=$(cd ../../.. && pwd)` or remap-aware
resolution.

## Judgment calls (contract-silent; house style decided)

1. Pin placement groups by concern (the existing files' organization): the two
   tart dest_root pins sit at the ends of the global/project dest_root
   sections; the four tart install pins after `test_install_overwrites_with_force`;
   the unknown-provider message pin after `test_install_unknown_provider_raises`;
   the tart dry-run pin closes the dry-run section; agent-installer and CLI tart
   pins form labeled `tart — I93` blocks (CLI block mirrors the file's
   `# ── I05: …` section-comment style).
2. `AgentInstaller.default_dest` uses an explicit `when "tart"` with the pi
   expression as `else` — keeps the pi expression literally byte-for-byte;
   validation already guarantees the input, so no dead else-raise.
3. `validate_provider!` mirrors SkillInstaller's private method name/shape;
   `validate_install_provider!` lives as a private method on the Install
   command class and reuses `AgentInstaller::PROVIDERS` /
   `SkillInstaller::PROVIDERS` rather than introducing new constants (the only
   frozen new constant is `AgentInstaller::PROVIDERS`).
4. CLI pins stage the stub under `<HOME>/.pi/agent/git/gate.local/stub/pi-extensions/`
   with `PI_CODING_AGENT_DIR` pointing there — byte-mirrors the gates' layout
   (contract allows any `<PI_CODING_AGENT_DIR>/git/gate.local/stub/…`).
5. Docs provider row uses `\|`-escaped pipes to keep the table intact while
   matching the frozen desc vocabulary.

## Residual risks

- D1/D2 (above) — judge-side gate runs in the lane worktree will show the same
  two REDs until the architect/integrator applies the proposed one-line gate
  patches; all asserted properties are green on the branch (evidence above).
- Node version drift across machines is inherent to the render pipeline
  (pre-existing; suite already depended on node before this lane).
- The 15-pin suite-literal growth (708) is exactness-frozen; any future pin
  added to these three files without re-freezing the literal will trip the
  `suite` gate (pre-existing property of the contract, noted for the judge).

Scratch evidence: `scratch/rake-full.log`, `scratch/gates-run.log`,
`scratch/gate-results.txt`, `scratch/run_gates.rb`, `scratch/help-truth.txt`,
`scratch/lane.diff`.

STATUS: DELIVERED — `bundle exec rake` → `708 runs, 3591 assertions, 0 failures, 0 errors, 0 skips` (exit 0, wall 98.38 s)

## Verdict

# I93 tart-installer — Verdict

**Disagreement rulings** — the builder declared ZERO PHASE 0 contract
disagreements (every Grounds claim re-verified against the checked-out
sources before coding; judge spot-confirmed the load-bearing ones:
`PROVIDERS` at skill_installer.rb:9, the claude-arm template,
`remove_stale_coordinator` dest-relative, the test seams). Two
gate-body defects were itemized-and-defended in the lane report and
owner-ruled (2026-11-11); the judge re-ruled each on independently
reproduced evidence:

- **D1 — `skills-tart-live` leg 7 (project variant): ACCEPT.**
  Judge reproduced verbatim from the lane tree: `(cd $P && bundle exec
  exe/architect …)` exits 127 (`bundler: command not found:
  exe/architect`) for ANY repo content — Bundler resolves the relative
  executable path against the process cwd; at base rehearsal the gate
  died on leg 1, so the leg was never exercised at spec time. The
  asserted property is proven green by hand on the branch: the
  absolute-path form installs all five skills to `$P/.tart/skills`
  (ec=0, SKILL.md on disk), and leg 8's unknown-provider vocabulary
  (`claude, codex, opencode, pi, tart`, ec=1) is byte-exact. Carried
  in-suite by pins `test_dest_root_tart_project` +
  `test_install_skills_provider_tart_cli`. Frozen gate text stands
  unamended (the I92 `deterministic-leg` precedent: gate-stays-frozen,
  defect recorded, AC ruled on intent); the proposed one-line patch
  (capture the repo path before the subshell) is a re-freeze candidate
  for any future battery reusing this shape.
- **D2 — `pr-body` `SPACEROOT=$(cd ../.. && pwd)`: ACCEPT.** From the
  lane worktree `build/I93-tart-installer-core/wt`, `../..` resolves to
  `build/`, not the space root — the gate preamble's "from either"
  invariant is false under the judge-time worktree remap (the wt nests
  three deep, as every lane worktree in this space does). The
  deliverable exists at the true space root
  (`build/land/space-architect-pr-body-20261111T063206Z.md`) and passes
  the gate's content floor verbatim (names `install --provider tart`;
  names the coordinator incident); the judge read the body in full for
  the rest of AC6. Frozen text stands unamended; the proposed
  remap-aware resolution is a re-freeze candidate.

**Acceptance Criteria integrity** — `architect verify tart-installer`:
4/4 PASS (frozen sections untouched since freeze `e65cbe3` — the only
post-freeze arch-file commit is evidence `6a63a6b`, appending the
Builder Report; no builder commits past base `2c5ce37` in the lane
worktree; report exists; in-bounds). Cold gate battery at the lane
worktree (`architect gate tart-installer core`): **7/9 GREEN** —
`suite` (708 runs / 3591 assertions / 0F/0E/0S, exit 0), `scope`,
`stays-intact` (RENDER_SCRIPT sha `a3a62d75…c017b9` matches; the three
test files additive-only), `agents-tart-live`, `one-shot-tart-live`,
`one-shot-reject`, `help-truth`; the 2 REDs are exactly D1/D2 above,
both gate-body mechanics, both asserted properties independently
proven green by the judge.

Judge read the full diff against the Specification's intent: L1's tart
arm is byte-shaped on the frozen template; L2 validates the provider
FIRST and keeps the pi dest expression byte-for-byte with
RENDER_SCRIPT untouched; L3/L4/L5's five frozen desc strings, the skip
line, both rejection messages, and the say-line shapes are byte-exact;
all 15 named pins exist (grep-verified), the suite grew exactly 693 →
708; `docs/reference/project.md`'s stale `claude` default is corrected
per L7. No 16th pin, no strays.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | skills-tart-live legs 1–6 + 8 GREEN cold at the lane tree; leg-7 property hand-proven (D1); pins 1–7, 12 in the 708 suite | §6 | PASS |
| AC2 | agents-tart-live GREEN cold: four playbooks → `~/.tart/agents`, byte-identical to the pi render, stale coordinator removed, dry-run reports without deleting; pins 8–11, 13 | §6 | PASS |
| AC3 | one-shot-tart-live + one-shot-reject GREEN cold: skills → frozen skip line → playbooks in order, `Extensions source` absent; skills-only/unknown rejections exit nonzero with zero side effects; pins 14–15 | §6 | PASS |
| AC4 | help-truth GREEN cold; the five frozen desc strings verified byte-exact in the diff read | §6 | PASS |
| AC5 | suite 708/3591/0F/0E/0S cold at the lane tree; SCOPE_OK; STAYS_INTACT_OK (frozen paths zero-diff, RENDER_SCRIPT sha pinned, test files additive-only) | §6 | PASS |
| AC6 | PR body at `build/land/space-architect-pr-body-20261111T063206Z.md` — incident, one-render-two-dests, 15-pin growth, measured suite line, owner post-landing steps; lane `integration_branch` normalized to `project/tart-installer` (D2 covers the gate-leg) | §6 | PASS |

- **Iteration** — **CONTINUE** — the diff is byte-faithful to the
  frozen L1–L8 contract (one render, two dest roots; frozen strings
  exact; suite 693 → 708 with exactly the 15 declared pins; regression
  freeze clean), both cold-gate REDs are owner-ruled gate-body defects
  whose asserted properties the judge independently proved green, and
  the landing artifacts (PR body + `project/tart-installer` branch
  target) are in place. Residuals: the two gate-body defects are
  re-freeze candidates (never amend frozen text); the tag-driven
  release + `architect install --provider tart` on this machine are
  the owner's post-landing steps (no pushes, no PR filing by the
  loop).
