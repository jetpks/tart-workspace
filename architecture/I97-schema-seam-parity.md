# I97: schema-seam-parity

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Why (owner directive, cited not restated)

- Closes **jetpks/tart#21** (read this session via `gh issue view 21`,
  comments included): grep's `PARAMETERS_SCHEMA` advertises `ignoreCase`
  (grep.rb:31, the pi wire name) while `execute` binds `ignore_case:`
  (grep.rb:50) — every schema-faithful call fails (`unknown keyword:
  :ignoreCase`; post-#19 a clean error, pre-#19 session death), and the
  UNADVERTISED snake spelling binds — the failure punishes exactly the
  models that trust the schema.
- The 2026-11-15 owner comment on #21 CORRECTS the issue's "Related"
  attribution: the "No result provided" placeholder is fabricated by
  fast-completions 0.7.0 (`jetpks/fast-llm` codec.rb:96
  `insert_orphan_synthetic_results`), NOT upstream pi; the tart-side
  tool-result-persistence fix gets its OWN issue and is OUT of scope here
  (plan exclusions, verbatim honored).
- Owner rulings (architect-discuss 2026-11-15, binding; plan standing
  context): (1) the wire schema literal is the SINGLE hand-maintained
  declaration of a tool's argument surface — the pi-parity artifact
  (BRIEF §8; oracle `repos/pi/packages/coding-agent/src/core/tools/
  grep.ts` read this session: `ignoreCase` at the Type.Object, lines
  24–33); (2) drift must be UNEXPRESSIBLE — kwargs proven at BOOT at the
  registry choke point, a drifted tool must be UNLOADABLE, not merely
  failing a test; (3) dry contracts DERIVED from the schema — the nine
  hand-written classes die, the three pinned rules (bash timeout, edit
  edits, web_fetch url) are the only hand-written residue; (4) the seam
  (`SafeExecute#call`) owns the camel→snake translation, mapping derived
  from each tool's declared schema; unknown keys keep the post-I96
  clean-error path with pinned bytes unchanged. REJECTED by the owner:
  dry-contracts-as-source.
- Builds directly on **I96 tool-arg-crash** (0.2.2, in base): the seam's
  ArgumentError rescue, the seam consult, the minted belt, and the pinned
  byte vocabulary all survive EXACTLY (digest
  `notes/spec-digest-20261114T224904Z-tool-arg-crash.md`, read in full;
  its 7 pins live at base and stay green).

## Base (owner-ruled, plan standing context)

- Repo **tart**, lane base `origin/main` @ **`52566e6`** = 0.2.2 (verified
  this session: `git rev-parse HEAD origin/main` both
  `52566e6f3637900eff155607227170fe27adfe69`; the checkout `repos/tart`
  SITS on main at base — no detached base worktree needed, unlike I96).
  52566e6 is the I96 landing (merge `58f5f85`, changelog, release) plus
  the I95 driver-mode merge — the tool-arg surface at base is exactly
  I96's integrated tree.
- The checkout carries the owner's standing tolerated residue: ` M
  Gemfile.lock` (the I85/I86 bundler self-checksum heal class) and
  untracked `t90*` gate scratch — Gemfile.lock discipline lives in the
  scope gate, never in stays-intact (I96 house law, carried).

## The drift, measured at base (this session, repos/tart @ 52566e6 — verify, don't trust)

- **14 tools include SafeExecute** (`grep -rn "include SafeExecute"
  lib/`), not thirteen (the plan's "thirteen schemas" and the I96
  digest's "13 SafeExecute tools" are list-over-count errata, the I96
  PHASE 0 "13 vs 14" precedent class): read, edit, write, bash, find,
  grep, ls, web_search, web_fetch (the nine contracted) + memory,
  subagent, contact_supervisor, architect_loop, architect_compact (the
  five contract-less).
- **Schema-literal top-level keys come in BOTH spellings**: read, edit,
  write, bash, web_search, web_fetch use string keys (`"type" =>
  "object"`); grep, find, ls, memory, subagent, contact_supervisor,
  architect_loop, architect_compact use symbol keys (`type: "object"`).
  Property keys are strings in ALL fourteen. The derivation must read
  `properties`/`required` under both spellings — measured, not assumed.
- **The camel→snake bijection probe** (live, `bundle exec ruby -Ilib`):
  for every tool, snake(schema properties) vs `execute`'s keyword
  parameters (minus `:tool_call`; NO tool declares it today —
  `execute_accepts_tool_call?` is the forward-compat duck):
  - PASS at base (12): read, edit, write, bash, find, **grep** (camel
    prop `ignoreCase` maps to `ignore_case` — the binding just never
    translated it: THE defect), ls, memory, subagent,
    contact_supervisor, architect_loop, architect_compact.
  - FAIL at base (2): **web_search** (props `numResults`/`includeText`
    vs kwargs `numResults`/`includeText` — camel kwargs, the idiom
    outlier), **web_fetch** (`savePath` kwarg). Exactly the AC5 rename
    targets; post-rename all 14 pass.
- **Contract keys vs wire keys vs bound kwargs (the crux)**: today's
  hand-written contracts are keyed by each tool's BOUND names — grep's
  contract speaks `:ignore_case` (schemas/tools.rb:113) while web_search/
  web_fetch's speak `:numResults`/`:includeText`/`:savePath` (camel,
  :149/:150/:159). Required names across all nine are single-word
  lowercase (path, command, pattern, query, url, content, edits) — wire
  spelling == snake spelling, so the missing-case vocabulary is
  spelling-invariant. `Schemas::Tools.validate` is called from exactly
  three sites (verified by grep): the ToolGate consult (registry.rb:165,
  WIRE-spelling symbolized keys), the SafeExecute rescue (WIRE spelling),
  and in-body `validate_input` (BOUND kwargs).
- **Call sites that must follow the kwargs rename** (measured): the
  tools' own bodies + `validate_input(...)` shorthands; tests
  `test/web_search_tool_test.rb` (≈6 `execute(query:, numResults:/
  includeText:)` sites), `test/web_fetch_tool_test.rb` (3 `savePath:`
  sites). NO other lib callers pass these kwargs. The Exa HTTP request
  body keys (`"numResults" => count`, web_search.rb:103) are wire TO
  EXA, not kwargs — untouched.
- **I96 pins at base**: `test/safe_execute_binding_test.rb` exists, 7
  runs / 75 assertions / 0F/0E/0S standalone (measured cold this
  session). Pin 4 freezes the web_search present-invalid payload
  CAMEL: `"numResults": null, "includeText": false` — the load-bearing
  constraint on the derivation design.

## The spec-time prototypes (this session; /tmp scratch only, ZERO repo writes)

- **Derived contracts are byte-feasible on dry-validation 1.11.1**: a
  `Class.new(Dry::Validation::Contract)` with a programmatic `json do
  … end` block (iterate declared properties; string→`value(:string)`,
  number→`maybe([:integer, :float])` — the house numeric precedent,
  boolean→`maybe(:bool)`; required from the schema's `required` list;
  presence-only for rule-owned props) plus `rule(key, &body)` overlays
  (the three pinned-rule bodies as lambdas) reproduced the hand-written
  contracts' failure messages EXACTLY on a 53-case battery spanning
  every vocabulary leg (pinned strings incl. precedence cases, sum-type
  prose "must be an integer or must be a float", dotted edit paths,
  alias acceptance, validate_keys=false tolerance): **52/53 identical**.
  The single delta is grep's `:ignore_case`-spelled input (old:
  `ignore_case: must be boolean`; derived wire-keyed: tolerated extra →
  nil) — the deliberate move: the wire spelling becomes the contract's
  language.
- **The full seam prototype** (monkeypatched `SafeExecute#call` +
  `validate_input` + class-level map derivation + bijection; derived
  contracts installed): **32/34 checks green** — I96 pin-4 bytes EXACT
  (camel payload with bound defaults), LEG1 canonical missing, LEG2 belt
  with wire payload, LEG2b mixed→missing wins, LEG3 contract-less belt,
  LEG4 partial omission, bash/edit pinned precedence, edit nested alias
  acceptance through the seam, **the #21 cure** (grep `ignoreCase: true`
  finds case-mismatched text, byte-equal to the snake spelling, default
  stays case-sensitive), belt wire-spelling, wire-spelled invalid flag →
  `- ignoreCase: must be boolean`, the snake corner still REJECTED
  (wire-spoken), grep present-invalid payload `"ignoreCase": null`,
  web_fetch pinned URL rule + `"savePath": null` payload, forward and
  reverse drift fixtures raise loudly. The 2 fails are exactly
  web_search/web_fetch bijections at base (their kwargs are still camel
  — the rename is the cure; post-rename they pass).

## Spec-time measurements (this session, repos/tart @ 52566e6, cold)

- Suite at the gate command: **1580 runs / 11197 assertions / 0F / 0E /
  5S**, wall 237.7 s (the plan's ≈1580 confirmed; assertions ride the
  standing dynamic-counter band; gates pin runs + F/E/S only).
  Patched-lane literal by construction: **1589** (+ exactly the 9
  declared pins).
- Standalone at base (gate literals; counts unchanged by the re-pins —
  rows edited, no methods added/removed): `test/schemas_test.rb` **17
  runs / 0F/0E/0S**; `test/web_search_tool_test.rb` **11 / 0F/0E/0S**;
  `test/web_fetch_tool_test.rb` **13 / 0F/0E/0S**;
  `test/safe_execute_binding_test.rb` **7 / 75 / 0F/0E/0S**.
- **The wire-declaration digest** (canonical blob: the 14 tool names
  sorted, `"#{name}:" + JSON.generate(klass.parameters)` per line,
  joined "\n"): **`d4cc39c63f9363f07985550861d40f67f4711d9de8021afb
  1e69bee4f0407b30`** — the AC3 immobility pin. JSON.generate renders
  symbol-keyed literals identically to string-keyed (symbols stringify;
  property insertion order stable), so the digest is well-defined over
  the mixed-spelling base.
- Frozen-file shas at base (whole-file, shasum -a 256, diff-checked):
  `test/safe_execute_binding_test.rb`
  `0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357`;
  `lib/tart/subagents/wake_bridge.rb`
  `1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc`
  (carried EXACT from the I96 digest); `lib/tart/mcp/tool.rb`
  `2b8513d0722421318efdc8ed89b685e9fb3b5b5a1cb341c1e9633d8ae85bd2c9`;
  `lib/tart/schemas.rb`
  `ae7f04e05035e2737b9568ea30080bb03ea495750197f49e401c454459c44e51`;
  `lib/tart/tools/support/edit_diff.rb`
  `10d4f899227f052136df41db085e010ed5918504fef0b7789c8956f701051916`;
  `lib/tart/tools/support/truncate.rb`
  `bf2405210c6eb5d5b080914ac89a487030d63e883c08a87bc8230f4b77debbac`.
  (The I43 seam sha `943a6457…` for schemas/tools.rb is SUPERSEDED here
  — the file is a deliverable this iteration; its frozen-content
  obligations move to structural pins: PINNED_TEXTS bytes, the alias
  arrays, wrapper/format_path/pretty_arguments/message_text shapes.)

## Deliberately excluded (plan rulings + spec decisions — do not build)

- The tool-result-persistence/orphan defect (owner #21 comment,
  2026-11-15): its OWN issue, out of scope (plan exclusion, verbatim).
- Tools-wide idiom/factoring cleanup (subagent.rb nesting,
  iteration-archaeology comment blocks) — a separate program, explicitly
  NOT coupled; no comment rewrites beyond lines the sanctioned edits
  touch.
- The oracle-diff golden pinning tart's schema literals against pi's
  TypeBox declarations (backlog candidate; this iteration proves
  INTERNAL consistency only).
- pi's Value.Convert string→number coercion stays un-ported (the I43
  posture; the derived contracts keep `[:integer, :float]`).
- MCP tools stay out (catch-all `**arguments` binding cannot fail — I96
  D5, re-verified: `Tart::MCP::Tool` does not include SafeExecute).
- The ToolGate wrapper is NOT edited (its CONTRACTS consult works
  unchanged on the derived registry — the keys and the wire-spelling
  consult are preserved by design).
- No new dependencies; no schema-literal byte changes of any kind.

## Open questions for the judge

1. **OQ 1** — Ratify the WIRE-keyed derived contracts (the only design
   that preserves pin 4's camel payload and every web_search/web_fetch
   wrapper byte; measured 52/53 with the single deliberate grep delta)
   including its declared cost: grep's snake-spelled direct-call
   validation text now speaks the wire spelling (the ONE re-pinned row,
   schemas_test.rb:257).
2. **OQ 2** — Ratify the boot-proof boundary: a SafeExecute tool with NO
   declared schema must take ZERO execute keywords ({} == K) — the
   schema IS the surface; refuse loudly.
3. **OQ 3** — Ratify the bijection's REVERSE direction (an execute
   keyword no schema property advertises = drift = unloadable) as
   in-scope for "every entry point".
4. **OQ 4** — Ratify the `schema_contract` opt-in macro (one line in
   each of the nine contracted tool files) over a central load-list;
   the five contract-less names install nothing (KeyError belt
   preserved, I96 pin 6 stays green).
5. **OQ 5** — Ratify CONTRACTS becoming a load-populated Hash (the
   nine-class literal + `.freeze` die; each installed contract instance
   is immutable; the constant's public shape — a name→contract Hash —
   survives so ToolGate's consult is untouched).

## Specification

## Objective

Kill the tool-argument-surface drift CLASS (of which #21 is today's
instance): collapse the three hand-maintained copies of every tool's
argument surface — wire schema, `execute` kwargs, dry contracts — to ONE
expressible declaration (the `PARAMETERS_SCHEMA` literal) plus mechanical
derivation (the binding map, the dry contracts) and boot-time proof (the
registry bijection) for everything else. Grep's advertised `ignoreCase`
starts working end-to-end; the web_search/web_fetch kwargs move to the
snake idiom internally; the wire itself does not move a byte; every I96
pinned byte survives.

## Base and driver notes (owner rulings — exact)

- Base: `architect provision schema-seam-parity --base origin/main`
  (`52566e6f3637900eff155607227170fe27adfe69`). Re-read
  `git rev-parse HEAD origin/main` before freezing literals move — a
  base change is a supervisor decision (I94 lesson).
- Integration: `architect integrate --into project/schema-seam-parity`;
  the lane record's `integration_branch` must read
  `project/schema-seam-parity` (I86/I92/I96 normalization precedent).
  NO pushes; builders never commit/stage; the owner lands and files the
  PR (`fixes #21`).
- The gate command, EXACTLY, everywhere (suite + every standalone run +
  every probe): `TERM=xterm-256color COLORTERM=truecolor bundle exec …`.
- House conventions (carried verbatim, I88–I96 digests): /bin/sh no
  `set -e`; NO `case` inside `$( )`; 64-char shas diff-checked, never
  re-typed; NEVER nohup; itemize-and-defend every hunk; gates end in a
  sentinel echo + stdout_match; two-arm gates use
  `"<ID>_OK arm=absent|delivered"` with stdout_match on `"<ID>_OK"`;
  structural greps on deliverable files conditional on the deliverable
  diff being present; mktemp-only gate scratch (`/tmp/t97*` this era);
  untracked-scratch exemption `^t[0-9]`; Gemfile.lock exemption OFF lane
  branches (scope gate owns it).

## The frozen fix (S-Laws; production surface = 12 files, all in the touch set)

**Law 1 — the schema is the single declaration; the binding map is
derived.** `SafeExecute::ClassMethods` gains the class-level binding
concern, ALL derived from the tool's declared `parameters` schema (the
gem DSL reader — the same declaration the wire serializes):

- `wire_to_kwargs` — memoized per class; Hash of property name (String)
  → its snake_case Symbol. Reads `properties` under BOTH top-level key
  spellings (`schema[:properties] || schema["properties"]` — both exist
  at base, measured). snake_case = `gsub(/([A-Z])/) { "_" + $1.downcase
  }` (the exact recipe the prototype validated; `ignoreCase` →
  `:ignore_case`, `numResults` → `:num_results`, already-snake names
  identity).
- `kwargs_to_wire` — memoized inverse (snake Symbol → wire Symbol).
- `verify_schema_binding!` — Law 2.

No tool file hand-maintains any mapping, anywhere, ever again.

**Law 2 — drift is unexpressible (the boot proof).**
`verify_schema_binding!`: let P = the declared property names, K =
`execute`'s keyword parameter names (`:key`/`:keyreq` from
`instance_method(:execute).parameters`) minus `:tool_call`. RAISE
`ArgumentError` — loud, naming the tool's pi_name and BOTH direction
sets (the unmapped properties and the unadvertised keywords) — unless
`snake(P)` is collision-free (`snake(P).uniq.size == P.size`) and
set-equal to K. Boundary (declared, OQ 2): a SafeExecute tool with NO
declared schema must take ZERO keywords. `Registry.build` runs the
proof over the ENTIRE assembled loadout — builtins, the MCP merge, AND
the hooks-registered merge (memory, subagent, architect_loop,
architect_compact all flow through here — measured) — for every tool
whose class includes SafeExecute, BEFORE the ToolGate wrap (the proof
sees inner tools; MCP/custom non-SafeExecute tools skip via the
predicate). Memoize the verdict per class. A drifted tool is
unloadable: `Registry.build` raises at session construction, no
loadout, no wire declaration, no call.

**Law 3 — the seam owns the translation (ONE place).**
`SafeExecute#call` keeps its exact signature
(`def call(tool_call: nil, **arguments)`): symbolize the incoming keys
(the WIRE spelling) → rename ONLY keys present in
`self.class.wire_to_kwargs` (camel→snake; every other key passes
through UNTOUCHED — off-schema keys must still bind-or-raise exactly as
today) → set the `:tool_call` duck when accepted → `execute(**…)`. The
rescue's seam consult and the belt payload use the PRE-translation
wire-spelling symbolized hash (`received`) — the I96 bytes (LEG1–LEG5,
the belt, pin 5's payloads) are unchanged BY CONSTRUCTION: the
unknown-keyword belt still fires with byte-identical `e.message` for
off-schema keys, and the consult still sees the wire spelling.

**Law 4 — contracts are derived from the schema (the nine classes
die).** `Schemas::Tools` keeps `PINNED_TEXTS` (byte-exact), the edit
alias arrays `OLD_TEXT_KEYS`/`NEW_TEXT_KEYS`, and
`validate`/`wrapper`/`format_path`/`pretty_arguments`/`message_text`
unchanged, and gains:

- `install_derived(pi_name, tool_class)` — builds and registers a
  WIRE-KEYED dry contract from the class's declared schema:
  `Class.new(Dry::Validation::Contract)`, `config.validate_keys =
  false` inside the `json` block; iterate the declared properties —
  `string` → `value(:string)` / `maybe(:string)`, `number` →
  `maybe([:integer, :float])` (the house numeric precedent), `boolean`
  → `maybe(:bool)`; required per the schema's `required` list, all
  else optional; a prop whose shape a pinned rule OWNS declares
  PRESENCE ONLY (exactly edit's `edits` — a schema type error would
  skip the rule and steal the pinned string; today's comment is the
  law). Then overlay the pinned rules via `rule(key, &body)`.
- The three pinned rules are the ONLY hand-written residue, bodies
  carried VERBATIM from today's classes: bash `timeout` (finite,
  positive, or `PINNED_TIMEOUT_MESSAGE`), edit `edits` (array + non-
  empty or `PINNED_EDITS_MESSAGE`; per-item hash check; per-item text
  string-WHEN-PRESENT across the alias arrays; dotted
  `edits.<i>.<field>` paths), web_fetch `url` (http(s) scheme or
  `PINNED_URL_MESSAGE`).
- The nine hand-written contract classes AND the literal `CONTRACTS`
  map die. `CONTRACTS` survives as the public registry Hash, populated
  at load by the new `schema_contract` class macro (SafeExecute
  ClassMethods: asserts `pi_name` and `parameters` are declared, calls
  `Schemas::Tools.install_derived(pi_name, self)`) placed ONCE in each
  of the nine contracted tool files, immediately after
  `parameters PARAMETERS_SCHEMA.dup`: read, bash, edit, write, ls,
  grep, find, web_search, web_fetch. The five contract-less names
  (memory, subagent, contact_supervisor, architect_loop,
  architect_compact) install NOTHING — `validate` raises KeyError
  exactly as today (the I96 D3 belt; pin 6 stays green).
- The ToolGate consult (`Schemas::Tools::CONTRACTS.key?(name)` +
  `validate(name, args)` with wire-spelling keys) is NOT edited and
  keeps working identically — the registry's keys and the wire-keyed
  contracts preserve its contract by design.

**Law 5 — validate_input speaks wire.** The in-body
`validate_input(**arguments)` remaps its BOUND kwargs through
`self.class.kwargs_to_wire` before the consult, so the present-invalid
wrapper's failure paths AND the "Received arguments" payload print the
WIRE spellings WITH the bound defaults — I96 pin 4's camel bytes
byte-identical (`"numResults": null, "includeText": false`); grep's
payload prints `"ignoreCase": null` (was `"ignore_case": null` — the
declared delta: the wrapper now always speaks the schema's language).
The tools' in-body `validate_input(...)` shorthand calls keep passing
their bound locals (they follow the Law-6 renames where those rename
the locals).

**Law 6 — kwargs idiom (internal only).** web_search:
`execute(query:, numResults: nil, includeText: false)` →
`execute(query:, num_results: nil, include_text: false)`; body uses
follow (`requested = num_results || …`, `if include_text`); web_fetch:
`savePath: nil` → `save_path: nil` (`persist(url, text, save_path)`).
The Exa HTTP request body keys (`"numResults" => count`) are wire TO
EXA — UNTOUCHED. `@details` shapes already snake. The amusing corner
survives both ways: a model sending the off-schema snake spelling
still binds (Law 3 passes it through); a direct Ruby caller using the
renamed snake kwargs binds; the OLD camel kwargs raise
`unknown keyword` at the direct-`execute` boundary (tests re-pinned,
Law 8).

**Law 7 — wire immobility.** ZERO byte changes to any
`PARAMETERS_SCHEMA` literal, `description` declaration, or `parameters`
call. The canonical digest (14 names sorted,
`"#{name}:" + JSON.generate(klass.parameters)` lines joined "\n",
sha256) stays
**`d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`**
(diff-checked, never re-typed) — pinned in-suite (pin 9) AND
gate-checked (`digest`).

**Law 8 — the declared re-pins (test edits, enumerated EXHAUSTIVELY;
nothing else in an existing test file changes).**

1. `test/schemas_test.rb` :257 — the grep wrong-typed-flag row moves to
   the wire spelling: input `{pattern: "p", ignoreCase: "yes"}`,
   expectation `"ignoreCase: must be boolean"` (the pin's property —
   wrong-typed flag rejected through the wrapper — is preserved; the
   snake-spelled row :255 stays and stays nil-green via the remap).
2. `test/web_search_tool_test.rb` — the `execute(query:, numResults:/
   includeText:)` call sites (≈6) → snake kwargs.
3. `test/web_fetch_tool_test.rb` — the `execute(url:, save:,
   savePath:)` call sites (3) → `save_path:`.
4. `test/tools_test.rb` — NO edit (its `assert_wrapper_error` is
   spelling-agnostic; `execute(pattern:, ignore_case:)` sites still
   bind — grep's signature is unchanged).

`test/safe_execute_binding_test.rb` is BYTE-FROZEN (sha
`0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357`);
all 7 pins stay green UNEDITED — a pin that cannot stay green means
the design is wrong, not the pin.

## Pins (NEW `test/schema_seam_test.rb` — exactly 9, hermetic, no network, no sleeps; helpers self-contained, the I90/I94/I96 precedent)

1. `test_schema_drift_is_unloadable_at_the_binding_proof` — three
   in-file fixture classes (a `Fast::Completions::Tool` + SafeExecute
   with a drifted schema/kwargs pair in each direction, plus a
   prop-collision pair): `verify_schema_binding!` raises ArgumentError
   naming the tool and the offending names; a MATCHING fixture passes.
2. `test_schema_drift_is_unloadable_through_the_registry_choke_point` —
   a real `Tart::Hooks` with the drifted fixture `register_tool`ed:
   `Tools::Registry.build(selected: %w[read], cwd:, hooks:)` RAISES
   (the loadout-level unloadable proof); the same build without the
   fixture succeeds.
3. `test_the_fourteen_wire_tools_pass_the_binding_proof` —
   `verify_schema_binding!` green on all 14 real classes (class-level;
   no constructors needed) AND `Tools::Registry.build(selected:
   Tools::Registry::TOOL_CLASSES.keys, cwd:)` boots clean.
4. `test_grep_honors_the_advertised_ignore_case_end_to_end` — THE #21
   cure: a staged mixed-case file; `tool.call("pattern" => …, "path"
   => …, "ignoreCase" => true)` finds the case-mismatched text;
   byte-equal to the snake-spelled call; without the flag → "No
   matches found" (case-discriminating fixture; rg from PATH, the
   suite's standing grep-tool idiom).
5. `test_the_unknown_keyword_belt_keeps_the_wire_spelling` — grep
   `call("pattern" => "x", "bogus" => 1)` → the I96 belt bytes
   (`- unknown keyword: :bogus`, wire payload); the mixed
   missing+unknown case reports MISSING (the consult wins).
6. `test_wire_spelled_arguments_validate_with_wire_paths` — through
   the seam AND at `Schemas::Tools.validate`: grep
   `ignoreCase: "yes"` → `- ignoreCase: must be boolean` with
   `"ignoreCase": "yes"` payload; web_search `call("query" => 42)` →
   the EXACT I96 pin-4 camel bytes (asserted against an in-file
   constant); web_fetch `call("url" => 42)` → `- url: must be a
   string` + `"savePath": null` payload; web_fetch `ftp://` → the
   pinned URL string byte-exact.
7. `test_renamed_kwargs_speak_the_wire_spelling_in_validation` —
   direct snake execute on the renamed tools:
   `WebSearch#execute(query:, num_results: "5")` → wrapper path
   `- numResults: must be an integer or must be a float` (camel path
   from a snake call — the remap proof);
   `WebFetch#execute(url: "ftp://x", save_path: "p")` → the pinned URL
   string.
8. `test_the_contract_registry_covers_exactly_the_nine_names` —
   `Schemas::Tools::CONTRACTS.keys` == the nine sorted;
   `validate("memory", {})` raises KeyError (the contract-less belt
   class, I96 D3).
9. `test_the_wire_declarations_are_byte_immobile` — the canonical
   digest over the 14 declared schemas equals the frozen Law-7
   constant (the in-suite drift tripwire: any future wire change reds
   loudly and forces a deliberate re-pin).

Suite literal by construction: **1589** (base 1580 + exactly these 9).

## Lane plan (the frozen source of truth)

Effort at dispatch: **high** — the production diff spans 12 files
(2 renamed-kwargs tools, 7 macro lines, the seam, the schemas
derivation, the registry proof) and the byte-exactness obligations
(pin 4, the belt, PINNED_TEXTS) demand care with frozen literals.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/schemas/tools.rb
    - lib/tart/tools/safe_execute.rb
    - lib/tart/tools/registry.rb
    - lib/tart/tools/read.rb
    - lib/tart/tools/bash.rb
    - lib/tart/tools/edit.rb
    - lib/tart/tools/write.rb
    - lib/tart/tools/ls.rb
    - lib/tart/tools/grep.rb
    - lib/tart/tools/find.rb
    - lib/tart/tools/web_search.rb
    - lib/tart/tools/web_fetch.rb
    - test/schema_seam_test.rb
    - test/schemas_test.rb
    - test/web_search_tool_test.rb
    - test/web_fetch_tool_test.rb
    - build/I97-schema-seam-parity-core/scratch/**
    - build/I97-schema-seam-parity-core/report.md
```

## Verification commands (exact; tested this session at the base)

- House bar (cwd `repos/tart` → the lane worktree at judge time):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` → base
  **1580 runs / 11197 assertions / 0F / 0E / 5S**, wall ~238 s; lane
  tree **1589** (+ the 9 declared pins).
- Standalone at base (and at the lane tree — the re-pins change no
  counts): `… bundle exec ruby -Itest test/schemas_test.rb` (17 /
  0F/0E/0S); `… test/web_search_tool_test.rb` (11 / 0F/0E/0S); `…
  test/web_fetch_tool_test.rb` (13 / 0F/0E/0S); `…
  test/safe_execute_binding_test.rb` (7 / 75 / 0F/0E/0S — the I96
  battery, byte-frozen).
- The no-network cure repro (the `cure` gate transcribes it): stage a
  mixed-case file, `Grep.new(cwd:).call("pattern" => "hello", "path"
  => …, "ignoreCase" => true)` — at the lane tree it FINDS the text;
  at BASE it returns the belt error (`unknown keyword: :ignoreCase`)
  — hand-run RED evidence, transcribed in the AC preamble.
- The digest probe (the `digest` gate): `… bundle exec ruby -Ilib -e`
  the canonical blob over the 14 classes → the Law-7 constant (GREEN
  at BOTH trees — an invariant, not a deliverable arm).

## Builder Report (frozen section shape)

`STATUS:` line; PHASE 0 declarations (every spec disagreement,
itemized BEFORE building — none is a valid answer); THE DIFF ITEMIZED
(old bytes → new bytes per hunk, each hunk's law cited); SEMANTICS AS
SHIPPED (the translation decision order in the shipped words —
symbolize, rename-schema-keys-only, duck, bind; the rescue's consult/
belt order; the derivation's type map + presence-only rule); THE PINS
(per pin: name, property, why deterministic); GATE EVIDENCE (the
lane's own runs of every gate in the battery with a measured one-liner
each — an absent gate entry is REJECT-class); ARTIFACT INDEX (every
scratch file, one line each).

## Acceptance Criteria

# I97 acceptance criteria — schema-seam-parity (repo: tart; lane: core)

## AC preamble — declared states at base `52566e6f3637900eff155607227170fe27adfe69`

- Suite cold at the gate command: 1580 runs / 11197 assertions / 0F /
  0E / 5S (measured this session, wall 237.7 s). Assertions ride the
  standing dynamic-counter band; gates pin runs + F/E/S only.
- RED-at-base evidence (hand-run this session, transcribed): the #21
  repro — `Grep.new(cwd:).call("pattern" => "hello", "path" => …,
  "ignoreCase" => true)` returns
  `{error: "Validation failed for tool \"grep\":\n  - unknown keyword:
  :ignoreCase\n\nReceived arguments:\n{\n  \"pattern\": \"hello\",\n
  \"path\": \"case.txt\",\n  \"ignoreCase\": true\n}"}` while the
  UNADVERTISED snake spelling finds `case.txt:1: Hello World`. The
  bijection failures for web_search/web_fetch are static facts at base
  (camel kwargs vs camel props — the kwargs idiom outlier; measured by
  signature read + the spec-time probe).
- The I96 battery at base: `test/safe_execute_binding_test.rb` 7 runs
  / 75 assertions / 0F/0E/0S standalone; the file is BYTE-FROZEN this
  iteration (sha `0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83ae
  e7d8a0f27357`).
- Wire-declaration digest at base (canonical blob, Law 7):
  `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`.
- No declared flake classes fire in this battery's surface; a red is
  real (the suite is deterministic in the seam/schema neighborhood).

## AC1 — drift is unexpressible at boot (the registry choke point)

The class-level proof (`verify_schema_binding!`) refuses, with a loud
ArgumentError naming the tool and BOTH direction sets: a declared
schema property whose snake name is not an execute keyword (the #21
shape), an execute keyword no schema property advertises (the reverse),
and two properties colliding on one keyword. `Registry.build` runs the
proof over the entire assembled loadout (builtins + MCP merge + the
hooks-registered merge — memory/subagent/architect tools flow through
it) before the ToolGate wrap, for every SafeExecute tool; a drifted
tool is unloadable at every loadout entry point. All 14 real classes
pass post-change. Boundary declared: a SafeExecute tool with no
declared schema must take zero keywords. Carried by: pins 1–3, the
`cure`/`suite` gates, and the judge's code read.

## AC2 — the seam translation (ONE place, schema-derived; #21 cured)

Incoming wire keys bind via the schema-derived camel→snake mapping in
`SafeExecute#call` alone; ONLY schema-declared keys are renamed,
everything else passes through untouched. `ignoreCase` works end-to-end
on grep (byte-equal to the snake spelling; the schema literal
unchanged; case-discrimination proven). The rescue's consult and belt
payload use the pre-translation wire spelling: every I96 pin stays
green byte-identically (LEG1–LEG5, the belt, the mixed-case
precedence). Carried by: pins 4–6, the `cure` gate, the `i96pins`
gate.

## AC3 — wire immobility

Every tool's declared parameters JSON is byte-identical pre/post: the
canonical digest equals the frozen constant at the lane tree, pinned
in-suite (pin 9) and gate-checked (`digest` — an invariant, green at
both trees); zero diff on any schema literal in the lane diff. Carried
by: pin 9, the `digest` gate, the judge's diff read.

## AC4 — contracts derived, vocabulary byte-preserved

No hand-written key/type declarations remain in `Schemas::Tools`: the
nine contract classes and the literal CONTRACTS map are gone, replaced
by `install_derived` + the `schema_contract` macro (nine one-liners,
one per contracted tool file); the three pinned rules are the only
hand-written residue, bodies verbatim; PINNED_TEXTS byte-exact; the
alias arrays survive; `validate`/`wrapper`/`format_path`/
`pretty_arguments`/`message_text` unchanged. The derived contracts
reproduce today's validation outputs byte-identically for every
reachable input class — the full `test/schemas_test.rb` battery (pinned
strings incl. precedence, sum-type prose, dotted edit paths, alias
acceptance, validate_keys tolerance) stays green with exactly ONE
declared re-pin (:257, the wire-spelling move); the five contract-less
names keep the KeyError belt (pin 8; I96 pin 6 green); the ToolGate
consult is unedited and identical. The present-invalid wrapper keeps
printing the BOUND defaults under WIRE spellings (pin 4 exact; pin 6's
in-file constant). Carried by: pins 6–8, the `schemas` gate, the
`suite` gate, the judge's code read.

## AC5 — kwargs idiom (internal only; wire unchanged)

web_search/web_fetch kwargs snake-renamed (`numResults`→`num_results`,
`includeText`→`include_text`, `savePath`→`save_path`); the tools'
bodies and `validate_input` shorthands follow; the test call sites
follow (the enumerated re-pins); the Exa HTTP body keys stay camel;
`validate_input` paths/payloads speak the wire spelling (pin 7). No
other tool's signature changes; grep's `ignore_case` kwarg is
UNCHANGED (it already matches the derived map). Carried by: pin 7, the
`schemas` gate, the judge's diff read.

## AC6 — the measured bar, judge-cold

At the lane tree: every gate in the battery GREEN cold (absent arms
where applicable); the suite at exactly **1589 runs / 0 failures / 0
errors / 5 skips** (base 1580 + exactly the 9 declared pins); the
standalone pin file at exactly 9 runs / 0F / 0E / 0S; the I96 battery
standalone at exactly 7 / 0F / 0E / 0S; the re-pinned trio at exactly
17 / 11 / 13 runs, 0F/0E/0S each; the freeze carries a FRESH
rehearsal stamp (no `--skip-rehearse`). Carried by: the full gate
battery + the freeze record.

```gates
---
# I97 gate battery — bespoke, 8 gates, era prefix t97 (mktemp-only
# scratch /tmp/t97*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart @ 52566e6 (the
# checkout SITS at base; its tolerated owner residue = Gemfile.lock +
# t90* scratch). The lane suite literal is by construction (1580 + 9
# when the declared pin file is present). /bin/sh: no set -e — every
# leg chains its own exit; every gate ends in a sentinel echo +
# stdout_match; NO case inside $( ); shas diff-checked; two-arm gates
# use "<ID>_OK arm=absent|delivered". NEVER nohup.
- id: suite
  ac: AC1, AC4, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1580,
    # pin file absent). Lane tree: ec=0, exactly 1580 + 9 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1580
    [ -f test/schema_seam_test.rb ] && want=$((want + 9))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC3, AC4, AC5
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (pin file absent at base).
    # Deliverable arm: the new file standalone — exactly 9 runs,
    # 0F/0E, 0S (no live-keyed legs in this file).
    if [ ! -f test/schema_seam_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/schema_seam_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "9 runs, " || { echo "FAIL pins: runs literal drift (want 9)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: i96pins
  ac: AC2, AC6
  cwd: repos/tart
  cmd: |-
    # The I96 battery exists AT BASE — unconditional run, both trees:
    # exactly 7 runs / 0F / 0E / 0S (the file is byte-frozen this
    # iteration; any drift here means the design is wrong).
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/safe_execute_binding_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL i96pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "7 runs, " || { echo "FAIL i96pins: runs literal drift (want 7)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL i96pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo I96PINS_OK
  expect:
    exit_code: 0
    stdout_match: I96PINS_OK
- id: schemas
  ac: AC4, AC5
  cwd: repos/tart
  cmd: |-
    # The re-pinned trio, standalone, BOTH trees (the re-pins edit
    # rows, never counts): schemas 17, web_search 11, web_fetch 13 —
    # 0F/0E/0S each. At the lane tree these files carry the declared
    # re-pins; at rehearsal they are the base bytes (already green).
    for spec in "test/schemas_test.rb 17" "test/web_search_tool_test.rb 11" "test/web_fetch_tool_test.rb 13"; do
      set -- $spec
      out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "$1" 2>&1); ec=$?
      echo "$out" | tail -2
      [ "$ec" -eq 0 ] || { echo "FAIL schemas: $1 ec=$ec"; exit 1; }
      echo "$out" | grep -q "$2 runs, " || { echo "FAIL schemas: $1 runs literal drift (want $2)"; exit 1; }
      echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL schemas: $1 F/E/S drift"; exit 1; }
    done
    echo SCHEMAS_OK
  expect:
    exit_code: 0
    stdout_match: SCHEMAS_OK
- id: digest
  ac: AC3
  cwd: repos/tart
  cmd: |-
    # An INVARIANT, green at BOTH trees: the canonical wire blob over
    # the 14 declared schemas. Any byte movement in any PARAMETERS_
    # SCHEMA literal (or the parameters declaration) reds here.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -e '
      require "tart"
      require "digest"
      require "json"
      m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,
           "bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,
           "ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,
           "memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,
           "contact_supervisor"=>Tart::Tools::ContactSupervisor,
           "architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}
      blob = m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n")
      puts "DIGEST=#{Digest::SHA256.hexdigest(blob)}"
    ' 2>&1); ec=$?
    echo "$out" | tail -1
    [ "$ec" -eq 0 ] || { echo "FAIL digest: probe ec=$ec"; exit 1; }
    echo "$out" | grep -q "DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" || {
      sha=$(echo "$out" | grep -o "DIGEST=[0-9a-f]*" | cut -d= -f2)
      echo "FAIL digest: wire declaration moved (got $sha)"; exit 1; }
    echo WIRE_IMMUTABLE_OK
  expect:
    exit_code: 0
    stdout_match: WIRE_IMMUTABLE_OK
- id: cure
  ac: AC1, AC2
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (deliverable absent at base;
    # RED-at-base evidence hand-run and transcribed in the AC
    # preamble: the belt error for ignoreCase at base). Deliverable
    # arm: the #21 repro, no network — the advertised spelling finds
    # the case-mismatched text, the unadvertised spelling agrees
    # byte-for-byte, and the default stays case-sensitive.
    if [ ! -f test/schema_seam_test.rb ]; then echo "CURE_OK arm=absent"; exit 0; fi
    scratch=$(mktemp -d /tmp/t97cure.XXXXXX)
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -e '
      require "tart"
      d = ARGV[0]
      File.write(File.join(d, "case.txt"), "Hello World\n")
      g = Tart::Tools::Grep.new(cwd: d)
      camel = g.call("pattern" => "hello", "path" => "case.txt", "ignoreCase" => true)
      snake = g.call("pattern" => "hello", "path" => "case.txt", "ignore_case" => true)
      plain = g.call("pattern" => "hello", "path" => "case.txt")
      puts "CAMEL=#{camel.inspect}"
      puts "PARITY=#{camel == snake}"
      puts "PLAIN=#{plain.inspect}"
    ' "$scratch" 2>&1); ec=$?
    rm -rf "$scratch"
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL cure: repro raised (ec=$ec)"; exit 1; }
    echo "$out" | grep -q 'CAMEL="case.txt:1: Hello World' || { echo "FAIL cure: the advertised spelling does not work"; exit 1; }
    echo "$out" | grep -q "PARITY=true" || { echo "FAIL cure: camel/snake divergence"; exit 1; }
    echo "$out" | grep -q 'PLAIN="No matches found"' || { echo "FAIL cure: default is not case-sensitive"; exit 1; }
    echo "CURE_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: CURE_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (branch main carries only the tolerated
    # owner residue: Gemfile.lock + t90* gate scratch). Lane branch:
    # every porcelain path inside the frozen touch set (the
    # Gemfile.lock exemption is OFF lane branches; the only legitimate
    # movement there is the I85/I86 bundler heal class, itemized in
    # the report). The lane glob is SUFFIX-TOLERANT (the I96 verdict
    # lesson: lane/*name cannot match lane/I97-name-core). case/esac
    # as a STATEMENT only — never inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*schema-seam-parity*)
        allow='^(lib/tart/(schemas/tools|tools/safe_execute|tools/registry|tools/read|tools/bash|tools/edit|tools/write|tools/ls|tools/grep|tools/find|tools/web_search|tools/web_fetch)\.rb|test/(schema_seam_test|schemas_test|web_search_tool_test|web_fetch_tool_test)\.rb)$' ;;
      *)
        allow='^(lib/tart/(schemas/tools|tools/safe_execute|tools/registry|tools/read|tools/bash|tools/edit|tools/write|tools/ls|tools/grep|tools/find|tools/web_search|tools/web_fetch)\.rb|test/(schema_seam_test|schemas_test|web_search_tool_test|web_fetch_tool_test)\.rb|Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC2, AC3, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (tree == base; the checkout carries the
    # owner's Gemfile.lock residue — Gemfile.lock discipline lives in
    # the scope gate, not here). The regression freeze: the I96 pin
    # file byte-frozen; the frozen neighbors zero-diff vs base; the
    # tools/ + schemas/ diffs confined to the touch set; the
    # structural pins on the two heaviest deliverables (PINNED_TEXTS
    # bytes, the alias arrays, the wrapper helpers; the seam's call
    # signature) run UNCONDITIONALLY — the bytes they pin exist at
    # base and must survive the lane edit verbatim.
    base=52566e6f3637900eff155607227170fe27adfe69
    sha=$(shasum -a 256 test/safe_execute_binding_test.rb | cut -d' ' -f1)
    [ "$sha" = "0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357" ] || { echo "FAIL stays-intact: I96 pin file drifted ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/subagents/wake_bridge.rb | cut -d' ' -f1)
    [ "$sha" = "1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc" ] || { echo "FAIL stays-intact: wake_bridge sha drift ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/mcp/tool.rb | cut -d' ' -f1)
    [ "$sha" = "2b8513d0722421318efdc8ed89b685e9fb3b5b5a1cb341c1e9633d8ae85bd2c9" ] || { echo "FAIL stays-intact: mcp/tool.rb sha drift ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/schemas.rb | cut -d' ' -f1)
    [ "$sha" = "ae7f04e05035e2737b9568ea30080bb03ea495750197f49e401c454459c44e51" ] || { echo "FAIL stays-intact: schemas.rb sha drift ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/tools/support/edit_diff.rb | cut -d' ' -f1)
    [ "$sha" = "10d4f899227f052136df41db085e010ed5918504fef0b7789c8956f701051916" ] || { echo "FAIL stays-intact: edit_diff sha drift ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/tools/support/truncate.rb | cut -d' ' -f1)
    [ "$sha" = "bf2405210c6eb5d5b080914ac89a487030d63e883c08a87bc8230f4b77debbac" ] || { echo "FAIL stays-intact: truncate sha drift ($sha)"; exit 1; }
    git diff --quiet "$base" -- Gemfile .ruby-version lib/tart/agent lib/tart/hooks.rb lib/tart/core bin/tart lib/tart/subagents.rb lib/tart/subagents lib/tart/architect_loop.rb lib/tart/memory.rb lib/tart/tools/architect_loop.rb lib/tart/tools/architect_compact.rb lib/tart/tools/memory.rb lib/tart/tools/subagent.rb lib/tart/tools/contact_supervisor.rb lib/tart/mcp lib/tart/tools/support lib/tart/compaction.rb || {
      echo "FAIL stays-intact: frozen neighbor drift:"; git diff --stat "$base" -- Gemfile .ruby-version lib/tart/agent lib/tart/hooks.rb lib/tart/core bin/tart lib/tart/subagents.rb lib/tart/subagents lib/tart/architect_loop.rb lib/tart/memory.rb lib/tart/tools/architect_loop.rb lib/tart/tools/architect_compact.rb lib/tart/tools/memory.rb lib/tart/tools/subagent.rb lib/tart/tools/contact_supervisor.rb lib/tart/mcp lib/tart/tools/support lib/tart/compaction.rb; exit 1; }
    extra=$(git diff --name-only "$base" -- lib/tart/tools lib/tart/schemas | grep -vE '^lib/tart/(schemas/tools|tools/safe_execute|tools/registry|tools/read|tools/bash|tools/edit|tools/write|tools/ls|tools/grep|tools/find|tools/web_search|tools/web_fetch)\.rb$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: tools/schemas diff beyond the touch set:"; echo "$extra"; exit 1; }
    git diff --quiet "$base" -- test/golden_parity_test.rb test/tools_test.rb test/bash_tool_test.rb test/agent_loop_test.rb test/hooks_test.rb test/memory_test.rb test/compaction_test.rb test/fixtures || { echo "FAIL stays-intact: frozen test files drifted"; exit 1; }
    grep -q 'PINNED_URL_MESSAGE = "Invalid URL: must be an http(s) URL"' lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: PINNED_URL_MESSAGE bytes moved"; exit 1; }
    grep -q 'PINNED_TIMEOUT_MESSAGE = "Invalid timeout: must be a finite number of seconds"' lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: PINNED_TIMEOUT_MESSAGE bytes moved"; exit 1; }
    grep -q 'PINNED_EDITS_MESSAGE = "Edit tool input is invalid. edits must contain at least one replacement."' lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: PINNED_EDITS_MESSAGE bytes moved"; exit 1; }
    grep -q 'OLD_TEXT_KEYS = \[:old_text, :oldText, "oldText"\].freeze' lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: OLD_TEXT_KEYS moved"; exit 1; }
    grep -q 'NEW_TEXT_KEYS = \[:new_text, :newText, "newText"\].freeze' lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: NEW_TEXT_KEYS moved"; exit 1; }
    for fn in 'def wrapper' 'def format_path' 'def pretty_arguments' 'def message_text' 'def validate'; do
      grep -q "$fn" lib/tart/schemas/tools.rb || { echo "FAIL stays-intact: $fn absent from Schemas::Tools"; exit 1; }
    done
    grep -q 'def call(tool_call: nil, \*\*arguments)' lib/tart/tools/safe_execute.rb || { echo "FAIL stays-intact: call signature not byte-exact"; exit 1; }
    grep -q 'rescue ArgumentError' lib/tart/tools/safe_execute.rb || { echo "FAIL stays-intact: the boundary rescue is absent"; exit 1; }
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

## Builder Prompt

### core

## The task in one paragraph

Kill the tool-argument-surface drift class in tart (jetpks/tart#21 is
today's instance): make each tool's declared `PARAMETERS_SCHEMA` the
SINGLE hand-maintained declaration of its argument surface, and derive
everything else from it mechanically — the camel→snake binding
translation at the `SafeExecute#call` seam, the dry input contracts
(the nine hand-written classes in `lib/tart/schemas/tools.rb` die,
replaced by schema-derived wire-keyed contracts with only the three
pinned rules hand-written), and a boot-time bijection proof at the
`Tools::Registry.build` choke point that makes schema↔kwargs drift
UNLOADABLE. Grep's advertised `ignoreCase` starts working end-to-end;
web_search/web_fetch kwargs move to the snake idiom internally; the
wire itself does not move a byte; every I96 pinned byte survives. The
frozen contract is `architecture/I97-schema-seam-parity.md` (this
iteration's arch file) — read it IN FULL before writing code; this
prompt is a map, not a substitute.

## Ground truth you read first

1. `architecture/I97-schema-seam-parity.md` — Grounds (every measured
   fact: the 14-tool survey, the bijection roster, both schema
   top-level key spellings, the prototype results), Specification
   (the S-Laws 1–7, the pins, the lane plan), ACs (the 8-gate
   battery).
2. `notes/spec-digest-20261114T224904Z-tool-arg-crash.md` — the I96
   facts: the pinned-byte vocabulary (LEG1–LEG5, the belt, the
   consult-first order), the gate idioms, the house conventions.
3. `jetpks/tart#21` (`gh issue view 21 --repo jetpks/tart`) — the
   defect and the owner's attribution-correction comment (the
   orphan/persistence defect is OUT of scope, its own issue).
4. At the lane tree: `lib/tart/tools/safe_execute.rb`,
   `lib/tart/schemas/tools.rb`, `lib/tart/tools/registry.rb`, the
   fourteen `lib/tart/tools/*.rb`, `test/safe_execute_binding_test.rb`
   (BYTE-FROZEN — never edit), `test/schemas_test.rb`,
   `test/web_search_tool_test.rb`, `test/web_fetch_tool_test.rb`.

## What you deliver (the S-Laws, one-line each — the arch file is the authority)

- **Law 1**: `SafeExecute::ClassMethods` gains the derived binding map
  (`wire_to_kwargs`, `kwargs_to_wire`, both memoized; snake recipe
  `gsub(/([A-Z])/) { "_" + $1.downcase }`; reads `properties` under
  BOTH top-level key spellings).
- **Law 2**: `verify_schema_binding!` — the bijection (snake(props)
  collision-free and set-equal to execute's keywords minus
  `:tool_call`), loud ArgumentError naming the tool and both sets;
  `Registry.build` runs it over the whole assembled loadout (builtins
  + MCP merge + hooks merge) BEFORE the ToolGate wrap, for every
  SafeExecute tool; memoized per class.
- **Law 3**: the seam translates — symbolize (wire spelling) → rename
  ONLY schema-declared keys camel→snake → duck → bind. The rescue's
  consult and belt payload use the PRE-translation wire-spelling hash
  (`received`) — I96 bytes unchanged by construction. The call
  signature stays byte-exact: `def call(tool_call: nil, **arguments)`.
- **Law 4**: the nine contract classes and the literal CONTRACTS map
  die; `Schemas::Tools.install_derived(pi_name, tool_class)` builds a
  WIRE-KEYED dry contract (type map: string→`:string`, number→
  `[:integer, :float]`, boolean→`:bool`; required from the schema's
  `required`; presence-only for rule-owned props — exactly edit's
  `edits`); the three pinned rules overlay via `rule(key, &body)`,
  bodies VERBATIM from today's classes (bash timeout, edit edits with
  the alias arrays, web_fetch url); a `schema_contract` class macro
  (one line, after `parameters PARAMETERS_SCHEMA.dup`) in each of the
  nine contracted tool files installs it. The five contract-less
  names install nothing — KeyError belt preserved. ToolGate is NOT
  edited.
- **Law 5**: `validate_input` remaps bound kwargs → wire spelling
  before the consult — the present-invalid wrapper keeps printing the
  BOUND defaults under WIRE names (I96 pin 4's camel bytes EXACT).
- **Law 6**: kwargs renames, internal only: web_search
  `numResults:`→`num_results:`, `includeText:`→`include_text:`;
  web_fetch `savePath:`→`save_path:`; bodies + `validate_input`
  shorthands follow; the Exa HTTP body keys stay camel; no other
  signature changes (grep's `ignore_case:` is UNCHANGED).
- **Law 7**: ZERO byte changes to any schema literal / description /
  parameters declaration — the canonical digest stays
  `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`.
- **Pins**: NEW `test/schema_seam_test.rb`, exactly the 9 enumerated
  pins (arch file §Pins), hermetic, self-contained helpers, no
  network, no sleeps, frozen_string_literal, terse minitest on public
  interfaces.
- **Declared re-pins** (exhaustive — nothing else in an existing test
  changes): `test/schemas_test.rb` :257 (the grep wrong-typed-flag row
  → wire spelling, input `ignoreCase: "yes"`, expectation
  `"ignoreCase: must be boolean"`); the web tool test call sites →
  snake kwargs. `test/tools_test.rb` needs NO edit.

## Boundaries (the scope/stays-intact gates enforce them)

- Touch set (frozen): the 12 production files + 4 test files + lane
  scratch/report listed in the arch file's lanes block. NOTHING else —
  no Gemfile/gemspec changes, no new dependencies.
- `test/safe_execute_binding_test.rb` is BYTE-FROZEN (sha-pinned). If
  any of its 7 pins cannot stay green, YOUR DESIGN IS WRONG — stop and
  escalate (PHASE 0), never edit the pin.
- PINNED_TEXTS messages, the wrapper shapes, the alias arrays, and
  `validate`/`wrapper`/`format_path`/`pretty_arguments`/`message_text`
  survive byte-exact (structural greps in the stays-intact gate).
- No tools-wide refactoring, no comment rewrites beyond lines your
  sanctioned edits touch, no "cleanup" of subagent.rb nesting or
  archaeology comments (owner-decoupled program).
- Edit's nested alias acceptance semantics unchanged (top-level seam
  only); the five contract-less names behave identically for every
  today-reachable input; MCP tools untouched (catch-all binding, I96
  D5).
- House conventions (the I88–I96 set, verbatim in the arch file):
  /bin/sh no `set -e`; NO `case` inside `$( )`; NEVER nohup; builders
  never commit/stage (the git-write guard denying lane-worktree
  sessions is EXPECTED); itemize-and-defend every hunk; mktemp-only
  gate scratch `/tmp/t97*`; 64-char shas diff-checked, never re-typed;
  the Gemfile.lock exemption is OFF lane branches — if the bundler
  self-checksum heal fires, itemize it in the report (the judge
  restores + `--accept-bounds` path, I96 precedent).
- The gate command everywhere: `TERM=xterm-256color COLORTERM=truecolor
  bundle exec …`.

## How you work

- PHASE 0 first: read the arch file + the digest + the issue; declare
  EVERY spec disagreement or ambiguity BEFORE building (none is a
  valid answer); record them at the top of your report.
- Build the laws in dependency order (Law 1 → 2 → 3 → 4 → 5 → 6; Law
  7 is the invariant you never break). Run the suite after each law —
  the base battery (`test/schemas_test.rb`,
  `test/safe_execute_binding_test.rb`) is your fastest regression
  signal.
- Run the full gate battery cold before reporting (the arch file's
  ```gates block — extract each cmd, run at the lane tree); an absent
  gate entry in your report is REJECT-class.
- Write `build/I97-schema-seam-parity-core/report.md` in the frozen
  shape (STATUS / PHASE 0 / THE DIFF ITEMIZED / SEMANTICS AS SHIPPED /
  THE PINS / GATE EVIDENCE / ARTIFACT INDEX); scratch under
  `build/I97-schema-seam-parity-core/scratch/`.

## Builder Report

### core

# I97 schema-seam-parity — builder report, lane `core` (repo: tart)

PHASE 0 was performed before any code: the arch file
`architecture/I97-schema-seam-parity.md` read in full (Grounds, Specification
S-Laws 1–8, Pins, Lane plan, ACs, the 8-gate battery), the I96 digest
(`notes/spec-digest-20261114T224904Z-tool-arg-crash.md`) read in full, the
worktree verified at base (`git rev-parse HEAD` →
`52566e6f3637900eff155607227170fe27adfe69`, branch
`lane/I97-schema-seam-parity-core`, clean at session start), all 14 tool files,
`safe_execute.rb`, `schemas/tools.rb`, `registry.rb`, and the four test files
read before editing. The `jetpks/tart#21` issue was NOT fetched live (gh not
exercised this session) — the arch Grounds transcribe the defect and the
owner's 2026-11-15 attribution-correction comment; the orphan/persistence
defect stays OUT of scope per the plan ruling, verbatim honored. Pre-build
live probes (mktemp-only `/tmp/t97-probe/*`, zero repo writes): (a) the
programmatic derived-contract builder vs TODAY's nine hand-written classes on
a 21-input A/B battery — 20/21 byte-identical outputs including multi-error
ordering; the single delta is grep's wrong-typed camel `ignoreCase` (legacy
tolerated it as an unknown key; the derived wire-keyed contract rejects it) —
exactly the declared design move behind the :257 re-pin; (b) the 14-tool
schema survey — top-level keys string-spelled for read/edit/write/bash/
web_search/web_fetch, symbol-spelled for the other eight, property keys
String in all fourteen, required lists single-word lowercase (spelling-
invariant) — matches the Grounds verbatim.

## PHASE 0 — declarations (none blocking; all resolved inside the frozen spec)

1. **Measurement erratum (I96 "13 vs 14" class):** the declared web_search
   re-pin "≈6 call sites" measures EXACTLY **7**:
   `test/web_search_tool_test.rb` lines 95, 102, 117, 123, 130, 146, 192 (the
   `execute(query:, numResults:/includeText:)` kwargs only). The Exa
   HTTP-body-key asserts (`fetch("numResults")`, lines 105/111/118/119/125)
   and the wire-schema asserts (lines 202–203) stay camel — untouched, per
   Law 6. web_fetch measures exactly 3 (`savePath:` at 103/115/133) as
   declared. All re-pins preserve the gate literals (11 and 13 runs).
2. **Law 2 boundary (OQ 2) — implementation note:** the gem's `parameters`
   reader cannot distinguish a declared schema from its default
   (`{"type" => "object", "properties" => {}}`). The "no schema ⇒ zero
   keywords" boundary is enforced as the natural set-equality consequence:
   snake(P) == [] must equal K, so any execute keyword on a schema-less tool
   raises. architect_compact (declared empty schema, `execute` with no
   keywords) passes; measured, pin 3 green.
3. **Law 4 — implementation note:** the three pinned rule bodies are carried
   VERBATIM as lambdas overlaid via `rule(key, &body)`; `next` semantics are
   identical to the do-blocks they replace (verified by the A/B battery and
   the schemas/edit-fold/tools batteries, all green at base counts).
4. **Law 1 — implementation note:** `kwargs_to_wire` is snake-Symbol →
   wire-Symbol (both ends symbols) so Law 5's remap feeds the wire-keyed
   contracts and `pretty_arguments` renders the camel bytes; `wire_to_kwargs`
   stays property-String → snake-Symbol per the law's letter.
5. **Law 4/OQ 5 — implementation note:** `CONTRACTS` is an unfrozen,
   load-populated Hash. The `schema_contract` macro's assert on `parameters`
   is vacuously true (the gem reader never returns nil) — kept as a
   truthiness check per the letter of the law; the load-bearing arm is the
   `pi_name` assert.
6. **Gate-extraction refinement:** the arch's "LAST ```gates fence" rule
   (rfind) traps on the Builder Prompt's INLINE mention of ```gates (it
   occurs later in the file than the real fence). Extraction used the last
   LINE-ANCHORED fence open; result diff-checked BYTE-IDENTICAL to the spec
   session's pre-verified bodies (`diff -r /tmp/t97-gates
   /tmp/t97-gates-mine` → empty, 8/8).

## THE DIFF ITEMIZED

Full diff: `build/I97-schema-seam-parity-core/scratch/full.diff`. 15 modified
+ 1 new file; every path inside the frozen touch set. Base
`52566e6f3637900eff155607227170fe27adfe69`; nothing committed, nothing staged.

- **`lib/tart/schemas/tools.rb`** (Law 4; 246 lines changed):
  - Header doc: "one input contract per built-in tool, **mirroring** each
    tool's JSON-Schema declaration shapes" → "**DERIVED** from each tool's
    JSON-Schema declaration (I97 Law 4 …)". The NO-COERCION sentence and the
    error-vocabulary paragraphs: byte-unchanged.
  - The nine contract classes (Read, Bash, Edit, Write, Ls, Grep, Find,
    WebSearch, WebFetch) DELETED. Their three rule bodies carried VERBATIM
    (as lambdas) into `PINNED_RULES` — bash `timeout` (finite+positive or
    `PINNED_TIMEOUT_MESSAGE`), edit `edits` (array+non-empty or
    `PINNED_EDITS_MESSAGE`; per-item hash; per-item text string-WHEN-PRESENT
    across `OLD_TEXT_KEYS`/`NEW_TEXT_KEYS`; dotted `edits.<i>.<field>` paths),
    web_fetch `url` (http(s) scheme or `PINNED_URL_MESSAGE`) — provenance
    comments preserved ("replaced bash resolve_timeout's raise…",
    "the pinned scheme rule (the tool's own voice)…", "Each item's texts must
    be a string WHEN PRESENT…").
  - NEW `PRESENCE_ONLY_PROPS = {"edit" => %w[edits]}.freeze` (the old inline
    "Presence only… a schema type error would skip the rule" comment, now the
    law), NEW `PROPERTY_TYPES` (string→`:string`, number→`[:integer, :float]`
    — the house numeric precedent, boolean→`:bool`).
  - `CONTRACTS = {}` — the nine-entry literal + `.freeze` die; populated at
    load; instances immutable; the ToolGate consult reads keys only.
  - NEW `install_derived(pi_name, tool_class)` (module_function): reads
    `properties`/`required` under BOTH top-level spellings; one predicate per
    declared property (required per schema, else optional; presence-only per
    `PRESENCE_ONLY_PROPS`); `config.validate_keys = false`; unknown type
    raises a loud ArgumentError naming tool/property/type; then
    `rules.each { |rule_key, body| rule(rule_key, &body) }`; registers
    `CONTRACTS[pi_name] = contract.new`.
  - `PINNED_TEXTS`, `OLD_TEXT_KEYS`, `NEW_TEXT_KEYS`, `validate`, `wrapper`,
    `format_path`, `pretty_arguments`, `message_text`: byte-unchanged
    (stays-intact structural greps green).
- **`lib/tart/tools/safe_execute.rb`** (Laws 1, 2, 3, 5 + the macro; 98 lines):
  - `ClassMethods` gains: `declared_properties` (both-spelling `properties`
    read), `wire_to_kwargs` (memoized per class; property String → snake
    Symbol; recipe `gsub(/([A-Z])/) { "_" + $1.downcase }`), `kwargs_to_wire`
    (memoized inverse, snake Symbol → wire Symbol), `verify_schema_binding!`
    (K = `:key`/`:keyreq` of `instance_method(:execute).parameters` minus
    `:tool_call`; collision check via `snakes.tally`; both-direction set
    equality; loud ArgumentError naming `pi_name` and both direction sets;
    memoized verdict), `schema_contract` (asserts `pi_name && parameters`,
    calls `Schemas::Tools.install_derived(pi_name, self)`).
  - `call` (Law 3): signature byte-exact
    (`def call(tool_call: nil, **arguments)` — stays-intact grep green);
    `normalized[:tool_call] = …; execute(**normalized)` →
    `bound = normalized.transform_keys { |key| self.class.wire_to_kwargs[key.to_s] || key }`
    (ONLY schema-declared keys rename; off-schema keys pass through) →
    `bound[:tool_call] = tool_call if tool_call && execute_accepts_tool_call?`
    → `execute(**bound)`. The rescue block: BYTE-UNCHANGED — consults and
    renders `received = normalized.reject { |key, _value| key == :tool_call }`,
    the PRE-translation wire spelling (I96 bytes unchanged by construction).
  - `validate_input` (Law 5): remaps bound kwargs through
    `kwargs_to_wire.fetch(key, key)` before the consult — the present-invalid
    wrapper prints BOUND defaults under WIRE names (I96 pin 4 camel bytes
    exact; grep's payload now `"ignoreCase": null`, the declared delta).
  - `safe_execute`, `execute_accepts_tool_call?`, `parameters_schema`: byte-
    unchanged.
- **`lib/tart/tools/registry.rb`** (Law 2; 21 lines): `build` — the no-hooks
  exit now runs `verify_schema_bindings(loadout)` before returning; the hooks
  exit runs it AFTER the registered-tools merge and BEFORE the
  `tool_call_handlers?` return / ToolGate wrap. NEW `verify_schema_bindings`
  helper: `loadout.each_value { |tool| tool.class.verify_schema_binding! if
  tool.class.include?(SafeExecute) }` (MCP tools skip the predicate — I96 D5).
  `ToolGate` NOT edited; the `Schemas::Tools::CONTRACTS.key?(name)` consult
  untouched.
- **`lib/tart/tools/{read,bash,edit,write,ls,grep,find}.rb`** (Law 4; 2 lines
  each): one `schema_contract` line, immediately after
  `parameters PARAMETERS_SCHEMA.dup`. NOTHING else moves (Law 7: schema
  literals, descriptions, `constrained_sampling` declarations byte-unchanged).
- **`lib/tart/tools/web_search.rb`** (Laws 4, 6; 10 lines): the
  `schema_contract` line; `execute(query:, numResults: nil, includeText:
  false)` → `execute(query:, num_results: nil, include_text: false)`;
  `validate_input(query:, num_results:, include_text:)`;
  `requested = num_results || DEFAULT_NUM_RESULTS`; `… if include_text`. The
  Exa request body keys (`"numResults" => count`) and `PARAMETERS_SCHEMA`/
  `DESCRIPTION`: byte-unchanged.
- **`lib/tart/tools/web_fetch.rb`** (Laws 4, 6; 8 lines): the
  `schema_contract` line; `execute(url:, save: false, save_path: nil)`;
  `validate_input(url:, save:, save_path:)`; `persist(url, text, save_path)`.
  `PARAMETERS_SCHEMA`/`DESCRIPTION` (which advertise the WIRE name `savePath`):
  byte-unchanged.
- **`test/schema_seam_test.rb`** (NEW, 249 lines): exactly the 9 pins, in
  order; self-contained helpers; frozen_string_literal; minitest on public
  interfaces; no network (rg from PATH is the suite's standing grep-tool
  idiom), no sleeps, no skips.
- **`test/schemas_test.rb`** (Law 8.1; exactly 1 row): the grep wrong-typed-
  flag row moves to the wire spelling — input `{pattern: "p", ignoreCase:
  "yes"}`, expectation `"ignoreCase: must be boolean"`. The snake row :255
  (`ignore_case: true, literal: false, context: 2, limit: 10`) stays and
  stays nil-green (unknown keys tolerated). 17 runs preserved.
- **`test/web_search_tool_test.rb`** (Law 8.2; 7 call sites): `numResults:` →
  `num_results:`, `includeText:` → `include_text:` at the execute call sites
  only. 11 runs preserved.
- **`test/web_fetch_tool_test.rb`** (Law 8.3; 3 call sites): `savePath:` →
  `save_path:`. 13 runs preserved.
- **`test/tools_test.rb`: NOT edited** (verified green: its
  `assert_wrapper_error` is spelling-agnostic; grep's `ignore_case:` kwarg is
  unchanged per Law 6). **`test/safe_execute_binding_test.rb`: NOT edited**
  (sha diff-checked against the frozen constant; 7/75 green unedited).

## SEMANTICS AS SHIPPED

- **The seam decision order (Law 3), in the shipped words:** incoming keys
  symbolize at the WIRE spelling (`transform_keys(&:to_sym)`) → rename ONLY
  keys present in `self.class.wire_to_kwargs` (camel→snake; every other key
  passes through untouched, so off-schema keys bind-or-raise exactly as
  today) → set the `:tool_call` duck when `execute` declares it →
  `execute(**bound)`.
- **The rescue order (I96, unchanged):** `rescue ArgumentError` → consult
  `Schemas::Tools.validate(pi_name, received)` on the PRE-translation wire-
  spelling hash (a failure IS the result; KeyError → nil, the contract-less
  belt) → otherwise ONE minted wrapper with `e.message` as the single failure
  line + `pretty_arguments(received)`. Never re-raises; the green path and
  the present-invalid path (in-body validation on BOUND kwargs, remapped to
  WIRE names by Law 5) are byte-unchanged.
- **The derivation (Law 4):** wire-keyed contract per contracted tool from
  its declared schema — string→`value(:string)`/`maybe(:string)`,
  number→`maybe([:integer, :float])`, boolean→`maybe(:bool)`; required per
  the schema's `required` list, all else optional; a rule-owned prop declares
  PRESENCE ONLY (edit's `edits`) so a schema type error can never skip the
  rule and steal the pinned string; the three pinned rules overlay via
  `rule(key, &body)`, bodies verbatim. Pinned-rule failures win over schema
  prose via the unchanged `validate` scan. Contract-less names install
  nothing — `validate` raises KeyError exactly as before (I96 pin 6 green).
- **The boot proof (Law 2):** snake(P) collision-free and set-equal to K;
  loud ArgumentError naming the tool and both direction sets; run at
  `Registry.build` over the entire assembled loadout (builtins + MCP merge +
  hooks merge) at BOTH exits, before the ToolGate wrap, memoized per class.
- **Kwargs idiom (Law 6):** web_search/web_fetch speak snake internally;
  `validate_input` remaps to wire so paths/payloads stay camel; the Exa HTTP
  body keys stay camel; grep's `ignore_case:` kwarg UNCHANGED; a model
  sending the off-schema snake spelling still binds (Law 3 passthrough); the
  OLD camel kwargs raise `unknown keyword` at the direct-`execute` boundary.

## THE PINS (`test/schema_seam_test.rb`, 9 runs / 72 assertions / 0F / 0E / 0S)

1. `test_schema_drift_is_unloadable_at_the_binding_proof` — four in-file
   fixtures (prop-without-keyword, keyword-without-prop, `aB`/`a_b`
   collision, matching control); `verify_schema_binding!` raises
   ArgumentError naming the tool and the offending names; the control passes.
   Deterministic: class-level proof, no constructors, no I/O.
2. `test_schema_drift_is_unloadable_through_the_registry_choke_point` — a
   real `Tart::Hooks` with the drifted fixture `register_tool`ed;
   `Registry.build(selected: %w[read], cwd:, hooks:)` RAISES; the same build
   without the fixture boots and returns `read`. Deterministic: the proof
   fires at build time before any execution.
3. `test_the_fourteen_wire_tools_pass_the_binding_proof` —
   `verify_schema_binding!` green on all 14 real classes (class-level) AND
   `Tools::Registry.build(selected: TOOL_CLASSES.keys, cwd:)` boots with
   exactly the selected keys. Deterministic: pure construction.
4. `test_grep_honors_the_advertised_ignore_case_end_to_end` — THE #21 cure:
   staged mixed-case `case.txt`; camel `ignoreCase` finds
   `case.txt:1: Hello World`, byte-equal to the snake spelling (`assert_equal
   snake, camel`); without the flag → `"No matches found"`. Deterministic:
   rg from PATH (the suite's standing idiom), staged tmpdir.
5. `test_the_unknown_keyword_belt_keeps_the_wire_spelling` — grep
   `call("pattern" => "x", "bogus" => 1)` → the I96 belt bytes
   (`- unknown keyword: :bogus` + wire payload); the mixed missing+unknown
   case reports MISSING (`- pattern: is missing`), never "unknown keyword".
   Deterministic: fails at binding before any runtime work.
6. `test_wire_spelled_arguments_validate_with_wire_paths` — grep
   `ignoreCase: "yes"` → `- ignoreCase: must be boolean` with the
   `"ignoreCase": "yes"` payload (through the seam AND at
   `Schemas::Tools.validate`); web_search `call("query" => 42)` → the EXACT
   I96 pin-4 camel bytes (in-file constant `PRESENT_INVALID_BYTES`); web_fetch
   `call("url" => 42)` → `- url: must be a string` + `"savePath": null`
   payload; web_fetch `ftp://` → `PINNED_URL_MESSAGE` byte-exact.
   Deterministic: validation fails before any transport (the http seam is a
   bare Object that would NoMethodError loudly if ever reached).
7. `test_renamed_kwargs_speak_the_wire_spelling_in_validation` — direct snake
   execute on the renamed tools: `WebSearch#execute(query:, num_results:
   "5")` → `- numResults: must be an integer or must be a float` (camel path
   from a snake call — the Law-5 remap proof) with the camel payload;
   `WebFetch#execute(url: "ftp://…", save_path: "p")` → the pinned URL
   string. Deterministic: same never-reached-transport shape.
8. `test_the_contract_registry_covers_exactly_the_nine_names` —
   `Schemas::Tools::CONTRACTS.keys.sort` == the nine sorted;
   `validate("memory", {})` raises KeyError with the registered-belt message.
   Deterministic: pure registry reads.
9. `test_the_wire_declarations_are_byte_immobile` — the canonical digest over
   the 14 declared schemas equals the frozen Law-7 constant
   (`d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`,
   diff-checked against the arch file). Deterministic: JSON.generate over
   class-level declarations; the in-suite drift tripwire.

## GATE EVIDENCE

All 8 gates run cold at the lane tree; verbatim output in
`scratch/gates-evidence.md`. Gate bodies extracted from the last line-anchored
```gates fence, byte-identical to the spec session's pre-verified bodies
(`diff -r` empty), `sh -n` clean each.

| gate | sentinel | measured |
|------|----------|----------|
| suite | SUITE_OK (ec=0) | 1589 runs / 11277 assertions / 0F / 0E / 5S |
| pins | PINS_OK arm=delivered (ec=0) | 9 runs / 72 assertions / 0F / 0E / 0S |
| i96pins | I96PINS_OK (ec=0) | 7 runs / 75 assertions / 0F / 0E / 0S |
| schemas | SCHEMAS_OK (ec=0) | schemas 17, web_search 11, web_fetch 13 — 0F/0E/0S each |
| digest | WIRE_IMMUTABLE_OK (ec=0) | DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30 |
| cure | CURE_OK arm=delivered (ec=0) | CAMEL="case.txt:1: Hello World", PARITY=true, PLAIN="No matches found" |
| scope | SCOPE_OK branch=lane/I97-schema-seam-parity-core (ec=0) | GREEN on the restored tree; first arm RED on the Gemfile.lock heal — itemized below |
| stays-intact | STAYS_INTACT_OK (ec=0) | 6 frozen-file shas match the arch constants; frozen neighbors zero-diff; structural greps green |

**The Gemfile.lock heal, itemized (I85/I86 class, anticipated by the arch):**
base's committed `Gemfile.lock` carries `tart (0.2.0)` in its PATH and
CHECKSUMS sections while the gemspec at base is 0.2.2, so ANY `bundle exec`
rewrites exactly those two self-referential lines (0.2.0 → 0.2.2; verified
`git diff Gemfile.lock` shows only that hunk). The heal fired here during the
battery's bundle-exec legs and the scope gate's strict lane arm RED'd on it
(`FAIL scope: out-of-touch-set paths… Gemfile.lock`). The lock was restored to
the exact base bytes (read-only `git show 52566e6:Gemfile.lock > Gemfile.lock`
— no git write command) and scope re-run GREEN. It re-fires on any future
`bundle exec` in any tree whose lock still says 0.2.0 — the owner's standing
residue at base; the judge's restore + `--accept-bounds` path applies (I96
precedent). No other out-of-touch-set path ever appeared.

**Gemfile.lock final state:** base bytes restored; `git status --porcelain`
at report time shows exactly the 16 touch-set paths (15 M + 1 new test file).

## ARTIFACT INDEX

- `build/I97-schema-seam-parity-core/report.md` — this report.
- `build/I97-schema-seam-parity-core/scratch/full.diff` — the complete lane
  diff (15 modified + the new file is untracked, listed in the report above;
  `test/schema_seam_test.rb` bytes are in the worktree).
- `build/I97-schema-seam-parity-core/scratch/gates-evidence.md` — verbatim
  gate outputs, the shas table, the heal itemization, the post-scope
  porcelain listing.
- `build/I97-schema-seam-parity-core/scratch/derive.rb` — pre-build probe:
  programmatic derived contracts, 31 pinned-vocabulary checks (30/31; the
  delta was the probe's own invented multi-error expectation).
- `build/I97-schema-seam-parity-core/scratch/ab.rb` — pre-build A/B battery:
  derived vs today's nine classes on 21 multi-error inputs — 20 byte-identical,
  the single delta the declared grep `ignoreCase` move.
- `build/I97-schema-seam-parity-core/scratch/smoke.rb` — post-build smoke:
  bijection×14, CONTRACTS=9, digest, the cure, pin-4 bytes, belt, wire paths,
  renames, KeyError belt, registry boot — all green.
- `build/I97-schema-seam-parity-core/scratch/gates-extracted/` — the 8 gate
  bodies as extracted (byte-identical to the spec session's
  `/tmp/t97-gates`).

STATUS: COMPLETE_WITH_CONCERNS

## Verdict

- **Disagreement rulings** — the builder's six PHASE 0 declarations, each ruled (none was a blocking disagreement; all are measurement errata or implementation notes resolved inside the frozen spec):

  1. **Measurement erratum, web_search re-pin sites = 7 (spec said ≈6) — ACCEPT.** The frozen Law-8 letter sanctions "the `execute(query:, numResults:/includeText:)` call sites → snake kwargs" — a complete class, and 7 is its exhaustive count (judge diff-read all 7: lines 95/102/117/123/130/146/192; the Exa body-key asserts and wire-schema asserts stay camel, untouched, per Law 6). The "≈6" was the spec's own estimate marker; the gate literal (11 runs) is what was frozen, and it holds. Same class as I96's "13 vs 14" list-over-count erratum.
  2. **Law 2 boundary (OQ 2) enforced as the natural set-equality consequence (snake(P)==[] must equal K) because the gem's `parameters` reader cannot distinguish a declared schema from the default empty one — ACCEPT.** The boundary OQ 2 asked to ratify is "a SafeExecute tool with NO declared schema must take ZERO execute keywords" — the shipped enforcement makes that a theorem, not a special case: any keyword on an empty-property set is `unadvertised` and raises; it also covers the declared-empty-schema shape (architect_compact, pin 3 green). No frozen byte implicated; strictly stronger than a sentinel check.
  3. **Pinned rule bodies carried as lambdas overlaid via `rule(key, &body)`, `next` semantics identical — ACCEPT.** Law 4's letter demands `rule(key, &body)` with bodies VERBATIM; a lambda is the natural block carrier. Bodies judge-read in the diff (bash timeout, edit edits incl. the alias arrays and dotted paths, web_fetch url) — text-identical modulo the block wrapper; behavioral identity proven by the schemas gate (17/0F/0E/0S) and the I96 battery (7/75 unedited).
  4. **`kwargs_to_wire` typed snake-Symbol → wire-Symbol (both ends Symbols) — ACCEPT.** This is the spec's own letter ("memoized inverse (snake Symbol → wire Symbol)"), clarified against the wire-keyed contracts it must feed; `wire_to_kwargs` stays property-String → snake-Symbol per Law 1's letter. No deviation.
  5. **`CONTRACTS` as an unfrozen, load-populated Hash; the macro's `parameters` assert vacuously true (the reader never returns nil), kept as a truthiness check with `pi_name` the load-bearing arm — ACCEPT (OQ 5 RATIFIED).** The public shape (name→contract Hash) survives, instances are immutable, the ToolGate consult is unedited (judge diff-read), the five contract-less names install nothing (judge grep-counted 0 macro lines), and the KeyError belt holds (pin 8 + i96pins green). The vacuous-assert observation is honest engineering, not a spec move.
  6. **Gate-extraction refinement (the "LAST ```gates fence" rfind traps on the Builder Prompt's inline mention; last LINE-ANCHORED fence used, `diff -r` empty against the spec session's pre-verified bodies) — ACCEPT.** A process refinement with byte-diff proof in scratch; the judge's own cold battery (extracted by the architect tooling, not the builder's copy) independently reproduces all 8 sentinels, so nothing rides on the builder's extraction.

  **Grounds OQ 1–5 all RATIFIED** (OQ 2/5 via rulings 2/5 above): OQ 1 wire-keyed derived contracts — the only design that preserves pin 4's camel payload and every wrapper byte (judge-verified: pin 6's in-file `PRESENT_INVALID_BYTES` equality green; the single declared re-pin at schemas_test.rb:257 is the enumerated, sanctioned cost — the wrong-typed-flag property preserved, now through the wire spelling); OQ 3 the bijection's reverse direction — shipped (`unadvertised` set raised; pin 1's keyword-without-prop fixture proves it); OQ 4 the `schema_contract` opt-in macro over a central load-list — shipped exactly as specified (nine one-liners immediately after `parameters PARAMETERS_SCHEMA.dup`).

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify schema-seam-parity` 4/4 PASS; judge-confirmed `git diff 3aa575a HEAD` is append-only — the only "deletion" is the Builder Report placeholder the evidence transcription replaced); no builder commits above base `52566e6` (judge-run `git log 52566e6..` empty); nothing staged; the one stash in the shared gitdir predates the freeze (2026-11-14 16:57, on main at ancestor `531f4f5`, Gemfile.lock-only — the standing heal class, not lane work).

  | AC# | Raw result | Brief § | Verdict |
  |-----|------------|---------|---------|
  | AC1 | pins 1–3 green standalone (9/72/0F/0E/0S); `verify_schema_binding!` raises on both directions + collision naming tool and sets; `Registry.build` proof at BOTH exits over the full assembled loadout before the ToolGate wrap (judge code-read registry.rb); all 14 real classes pass; suite green | §8 (exact parity), I96 digest carry | **PASS** |
  | AC2 | cure gate judge-cold: CAMEL finds the case-mismatched text, PARITY=true, PLAIN case-sensitive; judge hand-ran the #21 repro at BASE — the belt error byte-exact as transcribed; seam translation one place, off-schema passthrough; rescue consults/renders pre-translation `normalized`; i96pins 7/75 green UNEDITED (file sha judge-checked `0db66450…`) | §8; I96 pin vocabulary | **PASS** |
  | AC3 | digest `d4cc39c6…7b30` judge-run at BOTH trees (lane wt + repos/tart base); zero schema-literal hunks in the judge-regenerated diff; pin 9 green in-suite | §8 (wire immobility) | **PASS** |
  | AC4 | nine classes + literal CONTRACTS dead (judge diff-read); PINNED_TEXTS/alias arrays/wrapper helpers byte-unchanged (stays-intact greps + judge read); schemas gate 17/0F/0E/0S with exactly the one declared re-pin; KeyError belt (pin 8); ToolGate consult unedited | §8; I43 seam contract | **PASS** |
  | AC5 | kwargs renames exactly as frozen; Exa body keys stay camel (judge grep `"numResults" => count`); grep's `ignore_case:` unchanged; pin 7 green (camel path from snake call); no other signature moved | §8 | **PASS** |
  | AC6 | judge-cold battery: 7/8 GREEN; the one RED is the pre-adjudicated I85/I86 Gemfile.lock self-checksum heal (judge-verified the delta is EXACTLY the two self-referential `tart 0.2.0→0.2.2` lines), restored to base bytes, scope re-run verbatim GREEN — 8/8 with the documented restore path; suite exactly **1589/0F/0E/5S** (base 1580 + exactly the 9 declared pins); pins file 9/0F/0E/0S; i96 battery 7/0F/0E/0S; trio 17/11/13 0F/0E/0S; freeze carries the fresh rehearsal stamp (gates_digest `bfb993f0…`, 2026-11-14T21:59:25-07:00) | §8 (measured bar) | **PASS** |

- **Iteration** — **CONTINUE** — the diff is faithful to every frozen S-Law (judge read the full 699-line diff plus the 249-line pin file against the spec): the schema literal is now the single hand-maintained declaration, the seam/binding map/contracts/proof are all derived, #21 is cured end-to-end (judge-verified RED at base and GREEN at the lane tree), the wire did not move a byte (digest invariance at both trees), and every I96 pinned byte survives unedited — drift of the #21 class is now unexpressible at boot, exactly the owner's ruling. Residuals for the owner: (1) the standing Gemfile.lock self-checksum heal at base (0.2.0 lock vs 0.2.2 gemspec) will fire on every `bundle exec` in any 0.2.0-lock tree — the integration branch carries base lock bytes (judge-restored pre-integrate); (2) #21's attribution-correction sibling (fast-completions orphan/persistence) remains its own issue, untouched here per the plan exclusion; (3) the pre-lane stash in the shared gitdir (main@531f4f5, lock-only) is attributed, not lane work.
