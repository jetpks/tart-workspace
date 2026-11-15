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
`architect rehearse schema-seam-parity` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze schema-seam-parity` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse schema-seam-parity` — before the freeze, while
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
subsection per lane. A copy is written to build/I97-schema-seam-parity-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section schema-seam-parity prompt --append --lane <lane> --from build/I97-schema-seam-parity-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I97-schema-seam-parity-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence schema-seam-parity --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section schema-seam-parity verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify schema-seam-parity`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
