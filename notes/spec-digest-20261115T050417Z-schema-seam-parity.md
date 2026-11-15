# Spec digest — I97 schema-seam-parity (2026-11-15T05:04Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `schema-seam-parity` (ordinal 97), arch file
  `architecture/I97-schema-seam-parity.md`, freeze SHA
  **`3aa575a83a945ba45d705820c49c9e3c355241d5`** (the prompt commit —
  the last contract-touching; freeze-record commit `30d4143` "I97:
  record freeze sha"). Plan:
  `notes/plan-20261115T042354Z-schema-seam-parity.md` (HEAD `ec13e0a`
  — read from disk, matches the plan text verbatim incl. the amended
  #21 attribution exclusion), ENTRY 1 of 1 — the ONLY entry. ONE lane
  `core`, repo **tart**, base **`52566e6f3637900eff155607227170fe27adf
  e69`** = origin/main (0.2.2, the I96 landing + release). Closes
  jetpks/tart#21.
- Prior spec attempt audit: NO scaffold existed (space.yaml had no
  entry, no digest, no build/ residue) — this session started clean;
  `architect new schema-seam-parity` created the file (commit
  `2789bc1`).
- Touch set (frozen in space.yaml, 12 production + 4 test + lane
  scratch/report): `lib/tart/{schemas/tools, tools/safe_execute,
  tools/registry, tools/read, tools/bash, tools/edit, tools/write,
  tools/ls, tools/grep, tools/find, tools/web_search,
  tools/web_fetch}.rb`; `test/{schema_seam_test (NEW),
  schemas_test, web_search_tool_test, web_fetch_tool_test}.rb`;
  `build/I97-schema-seam-parity-core/{scratch/**, report.md}`.
- Driver: `architect provision schema-seam-parity --base origin/main`;
  integrate `architect integrate --into project/schema-seam-parity`
  (the lane record's `integration_branch` must read
  `project/schema-seam-parity`). NO pushes; owner lands + files the PR
  (`fixes #21`). The stale space-level `integration_branch:
  project/tool-arg-crash` in space.yaml is I96's known-cosmetic
  residue — the integrator rewrites it (same class, I96 digest note).
- space.yaml: verdict pending; rehearsal stamp `2026-11-14T21:59:25
  -07:00` (local) = 2026-11-15T04:59:25Z, gates_digest
  `bfb993f0ac3d6a5181a79a561110dc99f7e6d38e7f374fea7f001013a1806239`.

## The rehearsal vector (the fresh stamp)

`build/rehearse/I97-schema-seam-parity-20261114T215925.690361.md`:
**8 GREEN / 0 RED / 0 BROKEN** (suite 1580, pins absent-arm, i96pins
7/75, schemas 17/11/13, digest invariant, cure absent-arm, scope
branch=main, stays-intact). Static-analyzer notes ("no path operand
(pipeline/stdin search)", "unsupported flag(s): v") are the known
informational limits (I91–I96 precedent). All 8 gate bodies were
pre-verified cold BEFORE `architect rehearse` (the I95/I96 law:
extract from the LAST ```gates fence via python3 rfind — no yaml
module on this box, hand-rolled parser — `sh -n` each, then run at
repos/tart @ base; all 8 GREEN pre-rehearsal).

## Spec-time measurements (this session, at repos/tart @ 52566e6 — the checkout SITS at base; no detached worktree needed, unlike I96)

- Suite cold at the gate command: **1580 runs / 11197 assertions /
  0F / 0E / 5S**, wall 237.7 s (assertions float ±11 across runs —
  the standing dynamic-counter band; gates pin runs + F/E/S only).
  Lane literal by construction: **1589** (+ exactly the 9 declared
  pins in `test/schema_seam_test.rb`).
- Standalone at base (gate literals; re-pins change no counts):
  schemas_test **17**/0F/0E/0S, web_search_tool_test **11**,
  web_fetch_tool_test **13**, safe_execute_binding_test **7/75/0F/0E/
  0S**.
- **14 tools include SafeExecute** (not 13 — the plan and the I96
  digest both say "thirteen/13"; list-over-count erratum, recorded).
  Schema-literal top-level keys come in BOTH spellings (string for
  read/edit/write/bash/web_search/web_fetch; symbol for the other
  eight) — derivation reads `properties`/`required` under both.
- Bijection at base: 12/14 PASS; web_search + web_fetch FAIL exactly
  on camel kwargs (the AC5 rename targets); grep PASSES (camel prop,
  snake kwarg — the defect was the missing TRANSLATION, not the
  bijection).
- RED-at-base repro (hand-run, transcribed in the AC preamble):
  `Grep#call("ignoreCase" => true)` → the I96 belt error
  (`unknown keyword: :ignoreCase`); the snake spelling works.
- **Wire-declaration digest** (canonical: 14 names sorted,
  `"#{name}:" + JSON.generate(klass.parameters)` joined "\n", sha256):
  `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`
  — green at base AND invariant at the lane tree (the `digest` gate).
- Frozen-file shas at base (whole-file): safe_execute_binding_test.rb
  `0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357`;
  wake_bridge.rb `1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b1158
  46b145930768fc` (carried EXACT from I96); mcp/tool.rb `2b8513d07224
  2131e8efdc8ed89b685e9fb3b5b5a1cb341c1e9633d8ae85bd2c9`; schemas.rb
  `ae7f04e05035e2737b9568ea30080bb03ea495750197f49e401c454459c44e51`;
  support/edit_diff.rb `10d4f899227f052136df41db085e010ed5918504fef0
  b7789c8956f701051916`; support/truncate.rb `bf2405210c6eb5d5b08091
  4ac89a487030d63e883c08a87bc8230f4b77debbac`. The I43 seam sha
  `943a6457…` (schemas/tools.rb) is SUPERSEDED — that file is a
  deliverable; its frozen obligations moved to structural greps
  (PINNED_TEXTS bytes, alias arrays, the five helper defs).
- Prototypes (in /tmp, ZERO repo writes; reverted/nothing applied):
  (1) programmatic dry-contract derivation on dry-validation 1.11.1 —
  52/53 byte-identical vs the hand-written classes on a 53-case
  battery (the single delta: grep's snake-spelled input, the
  deliberate wire-spelling move); `Class.new(Dry::Validation::
  Contract)` + programmatic `json do … end` + `rule(key, &lambda)`
  overlays ALL work. (2) the full seam (translate + remap + bijection,
  monkeypatched) — 32/34 checks green (pin-4 camel bytes, LEG1–LEG5,
  pinned precedence, alias acceptance, the cure, drift fixtures
  raise); the 2 fails = web_search/web_fetch bijections at base (the
  rename cures them).

## Repo seams this iteration touches or discovered

- `SafeExecute#call` (the seam) + `SafeExecute::ClassMethods` (gains
  the derived binding map + `verify_schema_binding!` + the
  `schema_contract` macro) — lib/tart/tools/safe_execute.rb.
- `Schemas::Tools` (the I43 seam): nine contract classes die;
  `install_derived` + load-populated CONTRACTS; PINNED_TEXTS/aliases/
  helpers byte-preserved — lib/tart/schemas/tools.rb.
- `Tools::Registry.build` (the boot choke: builtins + MCP merge +
  hooks merge ALL flow through; memory.rb:55 / subagents.rb:247 /
  architect_loop.rb:645-646 register via hooks) — proof fires over
  the assembled loadout pre-ToolGate-wrap.
- `ToolGate#call`'s CONTRACTS consult (registry.rb:164-165) — NOT
  edited, preserved by design (wire-keyed contracts + same keys).
- web_search/web_fetch kwargs (internal idiom); the Exa HTTP body
  keys are wire-to-Exa, untouched (web_search.rb:103).
- `parameters_schema` readers (compaction.rb:232, mcp/tool.rb) —
  untouched.
- Discovered: `Tart::MCP::Tool` does NOT include SafeExecute
  (catch-all binding; I96 D5 re-verified — boot-proof skips it).

## House conventions the next spec must honor

- Carried (I88–I96 digests): /bin/sh no `set -e`; NEVER nohup;
  builders never commit/stage; itemize-and-defend; sentinel echo +
  stdout_match; two-arm `"<ID>_OK arm=absent|delivered"` with
  stdout_match on `"<ID>_OK"`; NO `case` inside `$( )`; mktemp-only
  gate scratch (`/tmp/t97*` this era); untracked-scratch exemption
  `^t[0-9]`; 64-char shas diff-checked never re-typed; Gemfile.lock
  exemption OFF lane branches (scope gate owns it); structural greps
  on deliverable files conditional on the deliverable diff unless the
  pinned bytes exist at base; gate-extraction regexes target the LAST
  ```gates fence; lane-branch scope globs SUFFIX-TOLERANT
  (`lane/*schema-seam-parity*` — the I96 verdict lesson, applied).
- NEW this session: (1) **no pyyaml on this box** — gate extraction
  needs a hand-rolled parser (or `pip3 install pyyaml` if networked);
  (2) an INVARIANT gate (green at base AND lane, e.g. the wire
  digest) needs NO absent-arm — only deliverable-dependent gates take
  two arms; (3) when the checkout SITS at base on main, no detached
  base worktree is needed — but re-verify `git rev-parse HEAD
  origin/main` before every literal freeze; (4) minitest standalone
  summaries: grep `"N runs, "` from the full output (tail -2|head -1
  catches a blank line).

## Decisions taken (one-line reasons)

- D1 **wire-keyed derived contracts** (not snake-keyed) — the only
  design that preserves I96 pin 4's camel payload and every
  web_search/web_fetch wrapper byte (measured 52/53; the alternative
  breaks pin 4 by construction); cost: ONE declared re-pin
  (schemas_test.rb:257, grep's wrong-typed-flag row moves to the wire
  spelling).
- D2 `validate_input` REMAPS bound kwargs → wire before the consult —
  keeps the present-invalid payload on BOUND defaults under WIRE
  names (pin 4) with zero per-tool edits beyond the renames.
- D3 the seam rescue keeps the PRE-translation wire-spelling
  `received` — I96 LEG1–LEG5/belt bytes unchanged by construction.
- D4 bijection BOTH directions + collision-free, at `Registry.build`
  over the assembled loadout, memoized — "the schema IS the surface"
  (owner ruling 2); boundary declared: schema-less SafeExecute tool ⇒
  zero kwargs.
- D5 `schema_contract` opt-in macro (one line per contracted tool
  file) over a central load-list — locality, no second hand-list; the
  five contract-less names install nothing (KeyError belt, I96 pin 6).
- D6 kwargs renames confined to web_search/web_fetch internals + test
  call sites; grep's `ignore_case` kwarg UNCHANGED (already correct).
- D7 the wire digest pinned in-suite (pin 9) AND as an invariant
  gate — the drift tripwire complements the boot proof (any future
  wire change reds loudly and forces a deliberate re-pin).
- D8 all 9 new pins in ONE new self-contained file
  (`test/schema_seam_test.rb`); the I96 file byte-frozen (sha-pinned
  in stays-intact).

## Known unknowns / open questions for the judge

1. OQ 1 — ratify the wire-keyed derived contracts incl. the grep
   snake-corner text move (the one re-pin).
2. OQ 2 — ratify the boot-proof boundary (no schema ⇒ no kwargs).
3. OQ 3 — ratify the bijection's reverse direction as in-scope.
4. OQ 4 — ratify the `schema_contract` macro shape over a load-list.
5. OQ 5 — ratify CONTRACTS as a load-populated (unfrozen) Hash with
   immutable contract instances; ToolGate's consult untouched.
6. Note: the plan's "thirteen schemas" is 14 tools (measured; the
   I96 digest's "13" same erratum class) — recorded, no action.
7. Note for the builder+judge: suite assertions float ±11 across
  identical runs (dynamic-counter band) — only runs + F/E/S are
  pinned (standing law, re-observed this session: 11197 then 11186).

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I97-schema-seam-parity/prompt-core.md`**; recorded into the
  arch file Builder Prompt section via `architect section
  schema-seam-parity prompt --append --lane core --from …` (commit
  `3aa575a8`; the CLI prepends the `### core` heading — the scratch
  carries none). The driver copies it to
  `build/I97-schema-seam-parity-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t97-spec/{grounds, specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  bytes at `3aa575a8` are the contract).
- Spec-time probe scripts (reference only, outside the repo):
  `/tmp/t97-survey.rb`, `/tmp/t97-derive-probe.rb`,
  `/tmp/t97-bijection.rb`, `/tmp/t97-seam-probe.rb`;
  pre-verified gate bodies at `/tmp/t97-gates/*.sh`.
