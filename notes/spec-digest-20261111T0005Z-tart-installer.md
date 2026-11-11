# Spec digest — I93 tart-installer (2026-11-11T~00:00Z)

Facts for the next spec / the judge / the driver. No narrative.

## The frozen iteration

- Iteration: `tart-installer` (ordinal 93), arch file
  `architecture/I93-tart-installer.md`, freeze SHA
  **`e65cbe3fac55d5bd4a38f322f605cb4b064e9ad9`** (the Builder Prompt
  commit; freeze-record commit `41fa496` "I93: record freeze sha",
  working tree clean after).
- Plan: `notes/plan-20261111T054348Z-tart-installer.md` (`0a7d230`),
  ENTRY 1 of 1 — the ONLY entry. ONE lane `core`, repo
  **space-architect**, base `2c5ce379d6a9b0718d05e1d02dbf935d51d77969`
  (main, clean; tree still clean after a full suite run — no residue).
- space.yaml: verdict pending; lane record `integration_branch` is
  EMPTY in the frozen record — **the driver sets/verifies it reads
  `project/tart-installer`** (NOT the space-wide `project/pi-port`;
  the I86/I92 normalization precedent). No pushes, no PR filing — the
  owner pushes, lands, tags, then runs `architect install --provider
  tart`.
- Touch set: `lib/space_architect/{skill_installer,agent_installer}.rb`,
  `lib/space_architect/cli/architect.rb`,
  `test/{skill_installer,agent_installer,architect_cli}_test.rb`,
  `docs/reference/project.md` (optional refresh),
  `build/I93-tart-installer-core/{scratch/**,report.md}`,
  `build/land/space-architect-pr-body-*.md`.
- Arch file: Grounds (G1–G6 + 3 open questions) / Specification
  (L1–L8 + lanes block + verification + landing) / AC (6 ACs +
  declared-states preamble) + a frozen 9-gate bespoke ```gates block
  (era prefix t93, mktemp-only scratch).

## The rehearsal vector (the fresh stamp)

Rehearsal `build/rehearse/I93-tart-installer-20261110T230552.671030.md`:
**2 GREEN / 7 RED** — exactly the frozen preamble. GREEN: `scope`,
`stays-intact` (vacuous at base, verified). RED ×7, each on its
DECLARED leg (verified line-by-line in the transcript): `suite` (693
vs the patched literal 708), `skills-tart-live` (`Unknown provider
'tart'` — measured at spec time too), `agents-tart-live` (dry-cli
"called with arguments --provider tart"), `one-shot-tart-live`
(unknown provider at the skills step), `one-shot-reject` (base
PROCEEDS for claude: creates `$H/.claude`, then dies instantly on the
gate's fake-pi shim `pi install … failed (exit 1)` — NO network, NO
real user dirs; the frozen rejection message absent), `help-truth`
(pi-only descs), `pr-body` (glob absent). The static-analyzer notes
("unresolved shell variable", "no path operand") are the known
grep-analyzer limits vs pipelines + mktemp paths (I91/I92 precedent) —
informational.

## Spec-time measurements the judge relies on (made this session, 2026-11-11)

- Suite at base: `bundle exec rake` → **693 runs, 3520 assertions, 0
  failures, 0 errors, 0 skips**, wall ~99 s (ruby 4.0.9, space-cadet
  9.2.0). Patched literal frozen by construction: **708 runs** = 693 +
  exactly the 15 named pins (Specification L6 enumerates all 15 by
  name).
- Live base CLI (staged HOME): `install-skills --provider tart
  --dry-run` → `Unknown provider 'tart'. Expected one of: claude,
  codex, opencode, pi`, ec 1; pi dry-run prints `Would install skills
  for pi → ~/.pi/agent/skills` (terminal.path renders the staged-HOME
  prefix as `~`). The install commands run standalone from any cwd —
  no space.yaml needed (`project_config` = `Space::Core::Config.load`).
- `RENDER_SCRIPT` region sha256
  (`sed -n '/RENDER_SCRIPT = <<~JS/,/^      JS$/p'
  lib/space_architect/agent_installer.rb | shasum -a 256`):
  **`a3a62d75e6fff8a7b121f835f99d7531792684ad35b2348b97ec02f087c017b9`**.
- node v24.18.0 on PATH (the agent render pipeline runs it for real —
  the suite's agent_installer_test already does, and four live gates
  stage a stub extension + render through it).
- `Space::Core::XDG.home(env:)` = `env.fetch("HOME", Dir.home)`
  (space-cadet 9.2.0 `space_core/xdg.rb:17`) — probed: `{"HOME"=>
  "/tmp/x"}` → `/tmp/x`. Ruby's `Dir.home` reads `ENV["HOME"]`, so the
  staged-HOME seam matches tart's own runtime root resolution
  (`repos/tart/lib/tart/agent/session.rb:72-74` hardcodes
  `File.join(Dir.home, ".tart")` — no tart env seam exists; none
  invented).

## The frozen decisions (one-line reasons)

- **tart skills arm = the claude arm's shape**
  (`base.join(".tart", "skills")`; project → `<cwd>/.tart/skills`) —
  tart's discovery roots (repos/tart skills.rb:55-61,
  profiles.rb:23,31-36) and the plan's no-env-override constraint.
- **AgentInstaller gains `provider: "pi"` validated FIRST** against
  `PROVIDERS = %w[pi tart]` — fail before the extension lookup/render;
  the tart arm ignores `PI_AGENTS_DIR`/`PI_CODING_AGENT_DIR`; explicit
  `dest:` still wins (the existing test seam).
- **One render, two dest roots** — RENDER_SCRIPT/render_via_node/
  remove_stale_coordinator byte-untouched (sha-pinned); the render
  source stays the installed pi extension for BOTH providers (tart has
  no extension; the missing-extension error naming
  `install-extensions` is the intended pi-less-machine failure —
  Grounds OQ 2).
- **One-shot tart SKIPS the extension step** with exactly one frozen
  say line (`extension: skipped (tart's architect surfaces are native
  — no pi extension step)`), order skills → skip → playbooks; pi
  byte-preserved.
- **One-shot validation BEFORE any side effect**, two frozen messages:
  skills-only (`#{provider} is a skills-only provider — architect
  install runs the full stack (skills, extension, playbooks) for pi or
  tart; for skills only, run: architect install-skills --provider
  #{provider}`) and unknown (`Unknown provider '#{provider}'.
  architect install supports: pi, tart`).
- **Five frozen desc/option strings** (L3/L4/L5) — the `--provider`
  option on install-agents is new; the InstallAgents say line's
  hardcoded `for pi` becomes `for #{provider}` (pi output
  byte-preserved by the default).
- **Suite growth exactly +15 named pins, additive-only** on the three
  touched test files (gate counts deleted lines == 0); no 16th pin.
- **No version bump in-lane** — version.rb sha-frozen at 9.9.1; the
  tag-driven release is the owner's post-landing follow-up (house
  history: separate bump commits, e.g. `79320f0`).
- **`install-skills --project` for pi lands at `<cwd>/skills`** today
  (pinned by `test_dest_root_pi_project`) — a pre-existing pi-side
  quirk, regression-frozen OUT of scope (Grounds OQ 3).

## Verification commands actually used (exact, tested this session)

- House bar (cwd `repos/space-architect`): `bundle exec rake` →
  693/3520/0/0/0 at base (~99 s).
- Live CLI: `HOME=$(mktemp -d) bundle exec exe/architect
  install-skills --provider tart --dry-run` (ec 1 at base, unknown
  provider); `… install-agents --help` / `install --help` /
  `install-skills --help` (dry-cli usage renders desc + option descs).
- Sections: `architect section tart-installer grounds|specification|
  acceptance-criteria --from tmp/t93-spec/<file> -m "…"`; prompt
  `architect section tart-installer prompt --append --lane core --from
  build/I93-tart-installer/prompt.md -m "…"` (commit `e65cbe3`).
- Rehearse: `architect rehearse tart-installer --color never`
  (foreground, ~5 min — the suite gate runs the full rake).
- Freeze: `architect freeze tart-installer --color never` (exit 0 on
  the fresh rehearsal stamp; NO --skip-rehearse).

## House conventions the next spec must honor

- Carried verbatim (I88–I92 digests): /bin/sh no `set -e`; NEVER
  nohup; builders never commit/stage (the git-write guard denying
  lane-worktree sessions is expected); itemize-and-defend; gates end
  in sentinel echo + stdout_match; mktemp-only gate scratch.
- New this spec: live CLI gates stage EVERYTHING — mktemp HOME +
  XDG_CONFIG_HOME, a stub `architect-loop.ts` under
  `<PI_CODING_AGENT_DIR>/git/<host>/<owner>/pi-extensions/`,
  `SPACE_ARCHITECT_GLOBAL_CONFIG` at a written temp yaml, and a
  **fake instant-fail `pi` shim first on PATH** so a base-tree run
  that reaches the extension step dies fast with zero network and
  zero real-user-dir writes (the one-shot-reject gate's declared-RED
  leg depends on it). `BUNDLE_GEMFILE="$PWD/Gemfile"` before any
  subshell `cd` out of the repo (the --project leg).
- space-architect specifics: CLI test seam = `invoke(*argv)` +
  `with_env` from test/test_helper.rb (in-process, `[out, err]`);
  `terminal.path` renders the staged-HOME prefix as `~` in say lines;
  error path = `handle_errors` → message + exit_code 1; per-command
  `--help` works standalone (`bundle exec exe/architect <cmd>
  --help`, ec 0).
- Suite-literal gates re-freeze on test growth (growth = exactly the
  declared new pins — the pin NAMES are frozen in Specification L6).

## Lane + Builder Prompt provenance

- ONE lane: `core` (repo space-architect; touch set per the frozen
  lanes block above).
- Scratch prompt assembled by this run at
  **`build/I93-tart-installer/prompt.md`**; recorded into the arch
  file Builder Prompt section in commit `e65cbe3`. The driver copies
  it to `build/I93-tart-installer-core/prompt.md` for dispatch (the
  I91/I92 pattern).
- Section scratch sources: `tmp/t93-spec/{grounds,specification,
  acceptance}.md` (assembled here, committed via `architect section`;
  the arch file is authoritative).

## Known unknowns / open items for the judge

1. **No version bump in-lane** (Grounds OQ 1) — version.rb frozen at
   9.9.1; if the judge wants the bump in the PR, that's a ruling, not
   a lane change.
2. **The tart one-shot still requires the installed pi extension** for
   the playbook render (Grounds OQ 2) — the extension STEP is skipped,
   not the dependency; on a pi-less machine the agents step fails loud
   naming `install-extensions`. Frozen as intended (the plan's
   "render pipeline untouched" constraint leaves no alternative).
3. **pi `--project` skills land at `<cwd>/skills`** (not
   `<cwd>/.pi/skills`) — pre-existing pinned quirk, regression-frozen
   out of scope (Grounds OQ 3).
4. The patched suite literal (708) is frozen by CONSTRUCTION (named
   pins), not measured — if the builder's pins land at a different
   count, the suite gate REDs and the builder must reconcile to the
   frozen pin list, not amend the gate.
5. `docs/reference/project.md` was stale at base (documented
   install-skills default `claude` where the CLI default is `pi`) —
   the lane MAY refresh it (in the touch set); AC-gated only by scope.
6. The lane record's `integration_branch` is EMPTY in the frozen
   record — the driver sets/verifies `project/tart-installer` (I86/I92
   normalization precedent).
