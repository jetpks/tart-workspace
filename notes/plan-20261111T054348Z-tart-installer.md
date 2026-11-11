# Plan — tart-installer (tart support in the space-architect installers)

Operator plan 2026-11-11. One ENTRY, one repo (`repos/space-architect`), one
lane (`core`). Base: `repos/space-architect` @ `main` **`2c5ce37`** (pulled
this session; tree clean). Integration branch: **`project/tart-installer`** on
`repos/space-architect` — NOT the space-wide `project/pi-port`; the driver
must verify the lane record's `integration_branch` reads `project/tart-installer`
(the I92 normalization precedent).

Standing context the spec needs:

- **The incident (why now).** 2026-11-10: a tart-driven architect loop in
  `~/architect/spaces/20261110-knowledge-builder` spawned the RETIRED
  `architect-coordinator` role agent. Root cause: tart's discovery roots were
  coordinator-era — `~/.tart/agents/` carried `architect-coordinator.md` +
  Oct-18 playbooks, and tart's only user skill source was
  `~/.claude/skills/` (Oct-17 skills incl. retired `architect-plan`/
  `architect-vocabulary`), because NO gem installer knows tart: skill
  providers are `claude codex opencode pi`; install-agents hardcodes
  `~/.pi/agent/agents`. A manual refresh was applied same-day (skills
  re-installed to `~/.tart/skills`, playbooks mirrored from a verified-fresh
  extension render, coordinator file deleted, `~/.claude/skills` nuked) —
  this entry makes the refresh a first-class gem command so it cannot drift
  again.
- **Tart discovery facts (read-only grounds from `repos/tart`, do not touch
  that repo).** Skills: user `<root>/skills` where root =
  `Agent::Session.default_root` = `~/.tart` (`lib/tart/skills.rb:11-15,55-61`),
  project `<cwd>/.tart/skills`; agents: user `<root>/agents`, project
  `<cwd>/.tart/agents` (`lib/tart/subagents/profiles.rb:10,31-36`). Tart has
  NO env seam for its root (`lib/tart/agent/session.rb:72-74` hardcodes
  `~/.tart`) — so the tart provider hardcodes the home exactly like the
  claude provider does; do NOT invent an env override.
- **Architecture frame:** BRIEF §6 (extension ruling 2026-10-13,
  build-in-natively) — tart's architect surfaces are native; the gem's
  installer is catching up to that reality. The playbook text has ONE owner:
  the installed architect-loop extension renders it
  (`AgentInstaller::RENDER_SCRIPT`). tart gets the SAME render — no
  tart-specific playbook text, ever.
- **Post-landing follow-ups (deliberately outside the loop):** tag-driven
  release (annotated `vX.Y.Z` on main → GitHub Action → rubygems); the owner
  then runs `architect install --provider tart` on this machine. No pushes,
  no PR filing by the loop — the owner pushes and lands.

## ENTRY 1 — iteration tart-installer (repo: repos/space-architect, 1 lane: core)

**Objective.** `tart` becomes a first-class installer target so a single
`architect install --provider tart` refreshes everything tart reads — its
skills root and its role-playbook root — with the same idempotence, force,
dry-run, and stale-coordinator-cleanup semantics the pi target has. The
retired coordinator must not be resurrectable by any tart install path.

**Grounds to read.**

- `repos/space-architect/lib/space_architect/skill_installer.rb` — PROVIDERS,
  `dest_root` per-provider arms, `install`, conflict/force/dry-run flow.
- `repos/space-architect/lib/space_architect/agent_installer.rb` — `install`
  (note the existing lib-level `dest:` param), `default_dest`,
  `remove_stale_coordinator` (already dest-relative), RENDER_SCRIPT.
- `repos/space-architect/lib/space_architect/cli/architect.rb` :1175-1295 —
  InstallSkills / InstallExtensions / InstallAgents / Install commands, their
  descs (several hardcode `~/.pi/agent/agents`), and the one-shot's ordering
  comment (install-agents renders from the extension the prior step
  installs).
- `repos/space-architect/test/skill_installer_test.rb`,
  `test/agent_installer_test.rb`, `test/help_test.rb` (+ any CLI tests
  covering install surfaces) — the staged-HOME test patterns to extend.
- `repos/tart` facts cited above (read-only).

**Acceptance direction (spec refines into frozen AC).**

1. `architect install-skills --provider tart` installs the bundled skill set
   to `~/.tart/skills`; `--project` variant installs to `<cwd>/.tart/skills`;
   force/conflict/dry-run semantics byte-match the existing providers'
   behavior. Unknown-provider errors list tart in the vocabulary.
2. `architect install-agents --provider tart` renders the four role playbooks
   from the installed extension to `~/.tart/agents` — bytes identical to the
   pi render (same source, same global routing) — and removes a stale
   `architect-coordinator.md` found there. `--provider pi` (default) behavior
   unchanged.
3. `architect install --provider tart` performs tart skills then tart agents
   and SKIPS the extension step (tart has no pi extension; its surfaces are
   native). `--provider pi` output and behavior byte-preserved. The one-shot
   rejects provider values that are not full-stack targets (pi, tart) with a
   clear error naming `install-skills` for skills-only providers — exact
   wording is the spec's to freeze.
4. Command descriptions/help text tell the truth for both targets (no
   hardcoded pi-only paths in shared descs).
5. Regression: all existing provider arms (claude/codex/opencode/pi) and the
   extension installer are untouched in behavior; existing tests stay green
   unchanged except where desc strings they pin are deliberately updated.

**Constraints.**

- Verification gate: `bundle exec rake` in `repos/space-architect` (default
  task = the full minitest suite), zero failures.
- House style: frozen_string_literal comments, dry pastel outputs via the
  existing terminal seams, no new deps.
- Files that must not change: `extension_installer.rb`; anything under
  `repos/tart` (read-only grounds); the bundled `skill/` tree.
- The playbook render pipeline is untouched — one render, two dest roots.
- No env-var overrides invented for tart's home (it has none).
- Landing is the owner's: the loop stops at an integrated
  `project/tart-installer` branch + PR body in `build/land/`; no pushes.
