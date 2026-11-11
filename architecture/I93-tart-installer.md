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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section tart-installer specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision tart-installer`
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
