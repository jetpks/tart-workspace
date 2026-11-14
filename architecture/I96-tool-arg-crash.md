# I96: tool-arg-crash

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I96 grounds — tool-arg-crash (repo: tart; lane: core)

## Why (owner directive, cited not restated)

Operator plan `notes/plan-20261114T222218Z-tool-arg-crash.md` — ONE
ENTRY, this iteration, ONE lane (`core`). Close **jetpks/tart#19**
(`gh issue view 19`, OPEN, no comments): a tool call that **omits a
required keyword** (e.g. `web_search` with `{}`) raises
`ArgumentError: missing keyword: :query` at the `execute(**normalized)`
binding in `SafeExecute#call` — BEFORE the in-body `safe_execute`
rescue or `validate_input` can run — and the escaped exception kills
the whole agent session (rc 1, empty reply; in `-p` mode no
diagnosis). This violates SafeExecute's own documented contract
(safe_execute.rb:5-8: "every execution failure comes back to the
model as an {error: message} result … never as a loop crash") —
BRIEF §4 ("Safety by schema-gating") and §7 item 2 (all §3 tools
functional). The contrast proving it is an ordering defect, not a
missing feature: the SAME tool called with a present-but-invalid
argument (`query: 42`) correctly returns the structured I43
validation result. This is provider hardening: no input-shape defect
in a provider response may take down a running session.

## Base (owner-ruled, plan standing context)

`origin/main` @ **`a381e9e8785c9d7c17a170e35d4ce1245d989efa`**
("lane driver-mode: integrate (#18)" — the I95 landing, post-0.2.1).
The space checkout `repos/tart` sits at `0e56007` whose TREE is
byte-identical to a381e9e (measured: `git diff a381e9e 0e56007` —
empty). All probes below ran in a detached worktree
`tmp/t96-spec/base-wt` @ a381e9e (registered in repos/tart), ruby
4.0.9, frozen_string_literal era.

## The defect, measured at base (this session, at tmp/t96-spec/base-wt)

Every measurement below is a live probe output, not a reading:

1. **The missing-keyword class (the issue's repro), ALL EIGHT
   contract tools** — `tool.call` with no args RAISES
   `ArgumentError: missing keyword` for `bash` (:command), `edit`
   (:path, :edits), `read` (:path), `write` (:path, :content),
   `grep` (:pattern), `find` (:pattern), `web_fetch` (:url),
   `web_search` (:query). **The issue's affected-surface table lists
   six tools — grep and find ALSO declare required `pattern:` and
   crash identically; the affected surface is EIGHT.** Partial
   omission measured too: `edit.call("path" => …)` (edits absent)
   raises `missing keyword: :edits`; `write`/`edit` with nothing
   raise `missing keywords: :path, :content` / `:path, :edits`
   (plural form).
2. **The sibling class at the SAME boundary — unknown keywords**: a
   provider sending an EXTRA key also kills the session:
   `web_search.call("query" => "x", "bogus" => 1)` RAISES
   `ArgumentError: unknown keyword: :bogus`; same for
   `bash` + `zzz`. The I43 contracts run `config.validate_keys =
   false` (schemas/tools.rb) — extras are invisible to the schema,
   then fatal at the binding. Measured: `Schemas::Tools.validate
   ("bash", {command: "echo hi", zzz: 1})` → `nil` (passes).
3. **Ruby's binding precedence** (measured, ruby 4.0.9): when a call
   has BOTH a missing required key AND an unknown key, the error is
   `missing keyword:` (missing wins); pure extras give
   `unknown keyword:`.
4. **The canonical vocabulary for the missing case already exists** —
   measured: `Schemas::Tools.validate("web_search", {})` →
   `{error: "Validation failed for tool \"web_search\":\n  - query:
   is missing\n\nReceived arguments:\n{}"}`; `write` {} lists BOTH
   `- path: is missing` and `- content: is missing`. Pinned-rule
   precedence preserved: `validate("edit", {edits: []})` → the
   pinned `Edit tool input is invalid. edits must contain at least
   one replacement.` (PINNED_TEXTS win, same as the in-body path).
5. **The present-invalid path's frozen bytes (the no-regression
   boundary)** — measured: `web_search.call("query" => 42)` returns
   `Validation failed for tool "web_search":\n  - query: must be a
   string\n\nReceived arguments:\n{\n  "query": 42,\n  "numResults":
   null,\n  "includeText": false\n}` — the "Received arguments"
   payload carries the BOUND DEFAULTS (in-body `validate_input` is
   called with execute's bound kwargs). Any fix that moves
   validation to PRE-dispatch would print only the sent keys and
   CHANGE these pinned bytes. This measured fact is the core of the
   fix-shape ruling (D1 below).
6. **Which tools can hit which class** — all 13 SafeExecute tools
   (bash, edit, read, write, ls, grep, find, web_search, web_fetch,
   memory, subagent, contact_supervisor, architect_loop,
   architect_compact — grep `include SafeExecute`) open `execute`
   with `safe_execute do` IMMEDIATELY (edit's `@details = nil`
   precedes it and cannot raise ArgumentError) — so a
   `rescue ArgumentError` at the `call` boundary can only fire for
   BINDING failures; every in-body ArgumentError (pi's golden five,
   I94 D4 byte-exact carve-out) is consumed by the in-body
   `rescue StandardError` and never reaches `call`. The five
   contract-LESS tools (memory, subagent, contact_supervisor,
   architect_loop, architect_compact — no entry in
   Schemas::Tools::CONTRACTS, no in-body validate_input) declare NO
   required kwargs (missing-key cannot fire) but CAN hit
   unknown-key; for them `Schemas::Tools.validate` RAISES
   `KeyError: no input contract registered for tool …` (measured) —
   the belt must not let that escape.
7. **Not affected**: `Tart::MCP::Tool#call` (mcp/tool.rb:78-80) has
   its own `call` that splats into `execute(**arguments)` where
   execute declares a `**arguments` CATCH-ALL — the binding can
   never fail for missing or unknown keys. Out of scope, verified.
   Also out of scope: `tool.call({})` (a positional Hash) raises
   `wrong number of arguments` — a Ruby caller-contract error, not
   a provider input-shape defect (the executor rides kwargs;
   measured for the record).
8. **pi's own behavior** (oracle read, repos/pi
   packages/ai/src/utils/validation.ts:300-330): pi validates tool
   arguments BEFORE dispatch (TypeBox Value.Check; missing required
   keys fail with the wrapper) — exactly what the frozen shape
   reproduces through the I43 seam. pi's schemas do NOT set
   `additionalProperties: false` — extras pass validation and JS
   destructuring silently ignores them. tart cannot silently ignore
   (splat binding is fatal), so the frozen fix returns a
   validation-shaped error for extras instead — an ITEMIZED
   deviation (D4), the base behavior being a session-kill either way.

## Fix shape (the plan's delegated call — frozen here, ONE shape)

- **D1 — rescue `ArgumentError` at the `call` boundary** (the
  issue's sanctioned Shape 1). REJECTED: pre-dispatch
  `Schemas::Tools.validate` in `call` (sanctioned Shape 2) — it
  would run validation on the RAW arguments instead of the bound
  kwargs and CHANGE the frozen present-invalid wrapper bytes
  (measurement 5: the "Received arguments" payload loses the bound
  defaults), violating the plan's byte-unchanged constraint; and it
  leaves the unknown-keyword class (measurement 2) still crashing.
  The rescue shape closes the WHOLE binding-failure family in one
  additive seam and touches no green path.
- **D2 — the rescue consults the I43 seam first**: on rescue, run
  the existing validation on the raw symbolized arguments (minus the
  `:tool_call` duck); if it returns a failure, THAT failure is the
  result. The missing-required case thereby gets dry's canonical
  `…: is missing` wrapper — the SAME vocabulary path and detail-text
  family as the present-invalid case (measurement 4), zero minted
  strings for the headline case, pinned-rule precedence intact.
- **D3 — belt for the two cases validation cannot speak for**:
  pure unknown-keyword (validate returns nil) and contract-less
  names (validate raises KeyError → belted to nil). The result is
  ONE minted string in the SAME wrapper vocabulary with the
  ArgumentError's own message as the single failure line:
  `Validation failed for tool "<pi_name>":\n  - <e.message>\n\n
  Received arguments:\n<pretty>` (pretty = the seam's own
  JSON.pretty_generate-with-inspect-fallback shape). This is the
  plan-sanctioned NEW-string allowance ("reuse the I43 validation
  vocabulary shape"); the rescue NEVER re-raises and introduces no
  new raise path.
- **D4 — extras ERROR rather than pi's silent ignore** (itemized
  deviation, §5.1 discipline): loud self-correction for the model
  over silent drop; the alternative (slicing arguments to execute's
  accepted keywords) changes dispatch semantics for every call and
  silently masks wire-schema↔execute-signature drift. Judge OQ 1.

## Spec-time measurements (this session, at tmp/t96-spec/base-wt @ a381e9e)

- Suite cold at the exact gate command
  (`TERM=xterm-256color COLORTERM=truecolor bundle exec rake`):
  **1573 runs / 11108 assertions / 0 failures / 0 errors / 5 skips**,
  wall 235.2 s, ec=0 — the plan's expected ≈1573 confirmed by
  measurement. Assertions ride the standing dynamic-counter band —
  gates pin runs + F/E/S only (I84/I87 precedent).
- Patched literal by construction: **1580** (1573 + the lane's
  exactly-7 declared pins).
- Carried frozen shas, MEASURED at this base this session (identical
  to the I94/I95 records — diff-checked, not retyped): bin/tart
  on_event rail region
  **`69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`**
  (sed range `/# I48: the subagents completion wake arrives as a
  synthetic Proc/,/^        end$/p`);
  `lib/tart/subagents/wake_bridge.rb`
  **`1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc`**.
  NEW this iteration (the seam this fix must NOT touch):
  `lib/tart/schemas/tools.rb`
  **`943a645712401678d94761b788748eadfed9728fa4e63ba038b636126c07e4f5`**.
- Gate runner facts (carried): space-architect 9.9.1
  `DEFAULT_GATE_TIMEOUT` 900 s; gates run at the lane worktree
  (judge remap `cwd: repos/tart` → the lane worktree). Installed gem
  9.9.1 is fine — no 9.9.2-only CLI behavior in scope (plan).

## Deliberately excluded (plan rulings + spec decisions — do not build)

- Pre-dispatch validation as the fix shape (D1) — measured
  frozen-bytes hazard + leaves the unknown-key class open.
- Dropping unknown keys / porting pi's silent-ignore semantics (D4) —
  itemized deviation, NOT built; the rescue returns the error
  result.
- `Tart::MCP::Tool` (catch-all binding, cannot fail — verified),
  the positional-Hash call contract, pi's `Value.Convert` numeric
  coercion (the standing I43 no-coercion ruling).
- Everything on the plan's do-not-change list: the I47 Hooks seam,
  the I48 wake contract + KernelBridge landing rail (bin/tart :458
  region — sha-pinned above), drain semantics, settled
  wire/session/screen digests, the I94 fixes (wake_bridge, edit
  metadata guard, surface warn), the I95 driver-mode module and its
  default-off gate, the `architect dispatch` path. The in-body
  `safe_execute` rescue semantics for body errors stay as-is
  (S4). No new dependencies; Gemfile/Gemfile.lock untouched
  (the I85/I86 bundler self-checksum heal class remains the ONLY
  legitimate lane-tree Gemfile.lock movement, itemize-and-defend).
- No change to any wire schema (`parameters` declarations), no
  change to `Schemas::Tools` contracts or vocabulary internals.

## Open questions for the judge

1. **D4** — extras return a validation-shaped ERROR (frozen) vs pi's
   execute-and-ignore: ratify the loud shape or rule a change.
2. **D3** — the minted belt string's exact wording (shape frozen:
   wrapper vocabulary + `e.message` as the single failure line):
   ratify or re-word.
3. **D6-adjacent** — the belt's KeyError-nil path means a FUTURE
   required-kwarg tool without a registered contract would get the
   minted `missing keyword: …` line rather than dry prose — the
   belt is name-agnostic by design. Ratify.
4. **Surface breadth** — the issue's table lists 6 tools; the fix is
   seam-level and coverage includes grep/find (8 contract tools)
   plus the contract-less belt pin (memory). Ratify the breadth.

## Specification

# I96 specification — tool-arg-crash (repo: tart; lane: core)

## Objective

One lane cures jetpks/tart#19: the binding-failure class at
`SafeExecute#call` (missing required keyword; the sibling unknown
keyword) returns the structured I43 validation result to the model —
never an escaped exception — and the session continues; the model can
self-correct next turn. The valid-call path and the
present-but-invalid path are BYTE-UNCHANGED (the wrapper keeps its
bound defaults; pi's golden error strings untouched). BRIEF §4
(schema-gated safety), §7 item 2.

## Base and driver notes (owner rulings — exact)

- Base: `architect provision tool-arg-crash --base origin/main`
  (`a381e9e8785c9d7c17a170e35d4ce1245d989efa`). Re-read
  `git rev-parse HEAD origin/main` before freeze-time literals move —
  a base change is a supervisor decision (I94 lesson).
- Integration: `architect integrate --into project/tool-arg-crash`;
  the lane record's `integration_branch` reads `project/
  tool-arg-crash` (I86/I92 normalization precedent — the driver
  verifies). NO pushes; the owner lands and files the PR
  (`fixes #19`) and queues the patch release.
- The gate command, EXACTLY, everywhere (suite + every standalone
  test-file run + every probe): `TERM=xterm-256color
  COLORTERM=truecolor bundle exec …`.
- House conventions (carried verbatim, I88–I95 digests): /bin/sh no
  `set -e` in gates; **NO `case` inside `$( )` in any gate** (bash
  3.2 as /bin/sh); **64-char shas are diff-checked against the
  measured value, never re-typed**; NEVER nohup a gate or suite run;
  builders never commit/stage (the git-write guard denying
  lane-worktree sessions is expected); itemize-and-defend every
  hunk; gates end in a sentinel echo + stdout_match; mktemp-only
  gate scratch (`/tmp/t96*` this era); untracked-scratch exemption
  `^t[0-9]`; the Gemfile.lock exemption is OFF lane branches (the
  only legitimate lane-tree Gemfile.lock movement is the I85/I86
  bundler self-checksum heal class — itemize-and-defend +
  `--accept-bounds`, never silent).

## The frozen fix (S-Laws — all production change is ONE file,
`lib/tart/tools/safe_execute.rb`)

- **S1 — the boundary rescue.** `SafeExecute#call` gains
  `rescue ArgumentError` AFTER the `execute(**normalized)` dispatch:
  the ONLY rescue at the `call` level, returning a Hash `{error: …}`
  — it never re-raises and introduces no new raise path. Nothing
  else in `call` changes: the signature
  `def call(tool_call: nil, **arguments)` stays byte-exact, the
  `transform_keys(&:to_sym)` normalization, the
  `:tool_call`-only-when-`execute_accepts_tool_call?` duck, and the
  `execute(**normalized)` splat all stay as-is (the gem executor's
  dispatch contract is untouched).
- **S2 — the I43 seam consult (canonical case).** Inside the rescue,
  the existing validation runs on the RAW SYMBOLIZED arguments minus
  the `:tool_call` duck (i.e. `Schemas::Tools.validate(
  self.class.pi_name, …)` via the `validate_input` idiom or
  directly — builder's choice, same seam); **if it returns a
  failure, that failure IS the call's result.** The missing-required
  case thereby returns dry's canonical wrapper
  (`Validation failed for tool "<name>":\n  - <key>: is missing\n\n
  Received arguments:\n{…}`) — the same vocabulary path,
  detail-text family, and pinned-rule precedence as the
  present-invalid case. The seam file `lib/tart/schemas/tools.rb`
  is BYTE-UNTOUCHED (sha-pinned).
- **S3 — the belt (validate-nil / contract-less).** When validation
  passes (the pure unknown-keyword class) or the tool name has no
  registered contract (`KeyError` belted to nil), the result is ONE
  minted string in the SAME wrapper vocabulary, the ArgumentError's
  own message as the single failure line:
  `Validation failed for tool "<pi_name>":\n  - <e.message>\n\n
  Received arguments:\n<pretty>` — `<pretty>` rendered exactly as
  the seam renders it (JSON.pretty_generate with the
  JSON::GeneratorError → inspect fallback). This is the ONLY new
  string minted this iteration (the plan's sanctioned
  vocabulary-shape allowance). Ruby's binding precedence makes the
  mixed missing+unknown case report MISSING (measured) — S2 wins
  there, consistent.
- **S4 — the frozen neighbors inside the same file.** The in-body
  `safe_execute` rescue semantics stay AS-IS for body errors: the
  I94 D4 carve-out (`ArgumentError` → byte-exact `e.message`; other
  `StandardError` → class + first backtrace line) and the
  `Fast::Completions::CancelledError` re-raise first are untouched;
  `validate_input` keeps running IN-BODY with the BOUND kwargs (the
  present-invalid wrapper keeps printing the bound defaults). No
  test, golden, or frozen error string changes anywhere else.
- **S5 — why this shape (D1, recorded per plan).** Pre-dispatch
  validation was REJECTED on measured evidence: it would re-route
  the present-invalid case through raw arguments and change the
  pinned "Received arguments" bytes (Grounds measurement 5), and it
  leaves unknown-keyword crashing. The rescue closes the whole
  binding-failure family with an additive, green-path-neutral seam.

## Pins (NEW `test/safe_execute_binding_test.rb` — exactly 7, hermetic, no network, no sleeps; helpers self-contained in the file, the I90/I94 precedent — the reference files' helpers are class-private)

1. `test_missing_required_argument_returns_the_validation_error` —
   THE issue repro, literal: `Tart::Tools::WebSearch.new(cwd: …,
   env: {…EXA_API_KEY…}, http: <stub>)` called with NO arguments
   returns a Hash whose `:error` EQUALS the canonical wrapper bytes
   `Validation failed for tool "web_search":\n  - query: is
   missing\n\nReceived arguments:\n{}` — never raises (the transport
   stub is never reached).
2. `test_every_required_keyword_tool_returns_validation_error_when_required_args_omitted`
   — one pin, seven tools (bash, edit, read, write, grep, find,
   web_fetch), each `call` with NO arguments returns `{error:}`
   matching `^Validation failed for tool "<name>":` and naming
   EVERY required key with `is missing` (write/edit assert BOTH
   keys' lines).
3. `test_partial_omission_names_only_the_missing_key` —
   `edit.call("path" => <tmp path>)` (edits absent) → the wrapper
   lists ONLY `- edits: is missing`; and `write` with only `content`
   → ONLY `- path: is missing`.
4. `test_present_but_invalid_is_byte_unchanged` —
   `web_search.call("query" => 42)` returns the EXACT today bytes
   (wrapper + `- query: must be a string` + the "Received arguments"
   payload carrying `"numResults": null` and `"includeText":
   false`) — pins D1's no-regression boundary at the seam.
5. `test_unknown_keyword_returns_validation_shaped_error_never_raises`
   — `bash.call("command" => "echo hi", "zzz" => 1)` → `{error:}`
   matching the wrapper with `- unknown keyword: :zzz` as the
   failure line and BOTH keys in the received payload; plus the
   mixed case `web_search.call("bogus" => 1)` → the CANONICAL
   `- query: is missing` wrapper (S2 wins, Ruby precedence
   measured).
6. `test_contractless_tool_belt_never_raises` —
   `Tart::Tools::Memory.call("bogus" => 1)` (no registered contract,
   KeyError class) → `{error:}` in the wrapper vocabulary with
   `unknown keyword: :bogus` — the belt swallows the KeyError; no
   escape.
7. `test_the_agent_session_survives_a_missing_arg_tool_call` — the
   #19 observable at the loop level, hermetic over
   `MockLLMServer` + the kernel idiom (self-contained port of the
   agent-loop test harness — `TestChat.build(@server, tools:)`,
   `Core::Loop`, a scripted session): script round 1 =
   `tool_calls: [{id: "call_1", name: "bash", arguments: {}}]`,
   round 2 = a plain message; run the agent; assert the run
   COMPLETES (result roles `%i[user assistant tool assistant]`,
   the round-2 content), and the second captured request carries a
   tool message for `call_1` whose content matches
   `Validation failed for tool "bash"` and `- command: is missing`.
   Deterministic by construction (no timing).

## Lane plan (the frozen source of truth)

Effort at dispatch: **high** — the production diff is small but
P7's reactor harness is a real port (the I94 W3/W4 class of
intricacy), and the byte-exact string pins demand care with
frozen literals.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/tools/safe_execute.rb
    - test/safe_execute_binding_test.rb
    - build/I96-tool-arg-crash-core/scratch/**
    - build/I96-tool-arg-crash-core/report.md
```

## Verification commands (exact; tested this session at the base)

- House bar (cwd `repos/tart` → the lane worktree at judge time):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` → base
  **1573 runs / 11108 assertions / 0F / 0E / 5S**, wall ~235 s;
  lane tree **1580** (+ the 7 declared pins).
- Standalone: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Itest test/safe_execute_binding_test.rb` (7 runs / 0F / 0E /
  0S at the lane tree).
- The no-network repro (the `repro` gate transcribes it):
  construct WebSearch with a stub transport, `p tool.call` — at the
  lane tree it prints the `{error:}` Hash and exits 0; at BASE it
  raises `ArgumentError: missing keyword: :query` (hand-run RED
  evidence in the AC preamble).
- Regression focus files at base: `test/golden_parity_test.rb`
  (10/89), `test/schemas_test.rb`, `test/tools_test.rb`,
  `test/web_search_tool_test.rb`, `test/bash_tool_test.rb`,
  `test/agent_loop_test.rb` — all carried by the suite gate.

## Builder Report (frozen section shape)

`STATUS:` line; PHASE 0 declarations (every spec disagreement,
itemized BEFORE building — none is a valid answer); THE DIFF
ITEMIZED (old bytes → new bytes per hunk, each hunk's law cited);
SEMANTICS AS SHIPPED (the rescue's decision order in the shipped
words — validate-first, belt second — and the exact minted string);
THE PINS (per pin: name, property, why deterministic); GATE
EVIDENCE (the lane's own runs of every gate in the battery with a
measured one-liner each — an absent gate entry is REJECT-class);
ARTIFACT INDEX (every scratch file, one line each).

## Acceptance Criteria

# I96 acceptance criteria — tool-arg-crash (repo: tart; lane: core)

Property-level, each AC independently judgeable. The frozen ```gates
block below (5 bespoke gates, era prefix t96, mktemp-only scratch —
no repo-local gate residue) is the mechanical bar; every AC names
its carriers. Judge-time remap: `cwd: repos/tart` → the lane
worktree.

## AC preamble — declared states at base `a381e9e8785c9d7c17a170e35d4ce1245d989efa`

- **The repro is RED at base by design** (hand-run this session at
  `tmp/t96-spec/base-wt` @ a381e9e, transcribed in Grounds): all
  EIGHT contract tools raise `ArgumentError: missing keyword…` on
  no-arg `call`; `web_search` + `"bogus" => 1` raises
  `unknown keyword: :bogus`. The `repro` and `pins` gates are
  content-conditional: at a tree WITHOUT the deliverable (the
  rehearsal checkout sits at base) they GREEN their absent arm —
  an arm-switch PASS, not a deliverable PASS; the deliverable legs
  are judged at the lane tree.
- **Suite literals**: base **1573 runs / 11108 assertions / 0F / 0E
  / 5S** (measured this session, wall 235 s); lane tree **1580**
  (1573 + the exactly-7 declared pins). Assertions ride the standing
  dynamic-counter band — gates pin runs + F/E/S only.
- **No declared flake classes at this base** (the I94 re-base
  ruling carried: a TOCTOU-signature or chat-interrupt red is
  REAL).
- **Owner residue at the space checkout** (tolerated OFF lane
  branches only, measured this session): MODIFIED tracked
  `Gemfile.lock` + untracked `t90*/` scratch families. Lane trees
  cut clean from origin/main; on a lane branch the ONLY legitimate
  Gemfile.lock movement is the I85/I86 bundler self-checksum heal
  class — itemize-and-defend + `--accept-bounds`, never silent.

## AC1 — a missing required argument returns the structured validation error (issue #19's headline)

For every SafeExecute tool with required execute keywords (bash,
edit, read, write, grep, find, web_fetch, web_search), a `call`
omitting any required keyword returns a Hash `{error:}` whose
message is the I43 validation vocabulary — `Validation failed for
tool "<name>":` + one `- <key>: is missing` line per missing key +
the received-arguments payload — and NEVER raises; partial omission
names only the missing key(s). The web_search no-arg pin equals the
issue's literal repro byte-for-byte. Carried by: pins 1–3, gates
`repro` (deliverable arm), `pins`.

## AC2 — the sibling unknown-keyword class is closed; the belt never raises

A `call` carrying an unknown keyword returns `{error:}` in the SAME
wrapper vocabulary with the ArgumentError's message as the failure
line (minted string, D3); the mixed missing+unknown case returns the
canonical `is missing` wrapper (S2 wins — Ruby's binding precedence,
measured). For contract-less tool names (no Schemas::Tools entry)
the KeyError is belted — the rescue returns a result and introduces
no new raise path for ANY SafeExecute tool. Carried by: pins 5–6,
gate `repro` (deliverable arm, leg 2).

## AC3 — the valid and present-but-invalid paths are byte-unchanged

`web_search.call("query" => 42)` returns today's exact bytes
(wrapper + `must be a string` + the received-arguments payload WITH
the bound defaults `"numResults": null`, `"includeText": false`);
`validate_input` keeps running in-body on bound kwargs; pi's golden
error strings (golden_parity) and every frozen validation-string
expectation in the existing suite are untouched (the frozen test
files are zero-diff, gate `stays-intact`); the full suite is green.
Carried by: pin 4, gate `suite`, `stays-intact`.

## AC4 — the session survives (the #19 observable, loop level)

A scripted agent session whose model emits a tool call with EMPTY
arguments (bash `{}`) over the hermetic MockLLMServer COMPLETES: the
run finishes with the round-2 assistant message, and the second
captured request carries the tool result for that call id whose
content is the validation error — the model can self-correct next
turn. No unhandled-exception path remains for this class.
Carried by: pin 7, gate `pins`.

## AC5 — frozen shape and scope discipline

The production diff is exactly ONE file (`lib/tart/tools/
safe_execute.rb`, additive rescue + belt per S1–S3) plus ONE new
test file; the signature `def call(tool_call: nil, **arguments)` is
byte-exact; the in-body rescue order (CancelledError first, the I94
D4 carve-out) is intact; `lib/tart/schemas/tools.rb` (sha-pinned),
every OTHER tool file, bin/tart (rail sha-pinned), wake_bridge
(sha-pinned), the I95 driver-mode module + its gate, hooks seam,
drain semantics, and Gemfile/Gemfile.lock/.ruby-version are
byte-untouched; no new dependencies. Carried by: gates `scope`,
`stays-intact`.

## AC6 — the measured bar, judge-cold

At the lane tree: every gate in the battery GREEN cold (absent arms
where applicable); the suite at exactly **1580 runs / 0 failures /
0 errors / 5 skips**; the standalone pin file at exactly 7 runs /
0F / 0E / 0S; the freeze carries a FRESH rehearsal stamp (no
`--skip-rehearse`). Carried by: gates `suite`, `pins`, `repro`,
`scope`, `stays-intact` + the freeze record.

```gates
---
# I96 gate battery — bespoke, 5 gates, era prefix t96 (mktemp-only
# scratch /tmp/t96*; no repo-local gate residue). Base literals
# frozen from this session's measurements at a detached worktree @
# a381e9e; the lane suite literal is by construction (1573 + 7 when
# the declared pin file is present). /bin/sh: no set -e — every leg
# chains its own exit; every gate ends in a sentinel echo +
# stdout_match; NO case inside $( ); shas diff-checked. NEVER nohup.
- id: suite
  ac: AC3, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1573,
    # pin file absent). Lane tree: ec=0, exactly 1573 + 7 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1573
    [ -f test/safe_execute_binding_test.rb ] && want=$((want + 7))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (pin file absent at base).
    # Deliverable arm: the new file standalone — exactly 7 runs,
    # 0F/0E, 0S (no live-keyed legs in this file).
    if [ ! -f test/safe_execute_binding_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/safe_execute_binding_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "7 runs, " || { echo "FAIL pins: runs literal drift (want 7)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: repro
  ac: AC1, AC2
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (deliverable absent at base;
    # RED-at-base evidence hand-run and transcribed in the AC
    # preamble). Deliverable arm: the issue's no-network repro —
    # missing-key leg prints the canonical validation error for
    # {error:}; unknown-key leg prints the belt wrapper. Any raise
    # exits nonzero and fails the gate.
    if [ ! -f test/safe_execute_binding_test.rb ]; then echo "REPRO_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -e '
      require "tart"
      ws = Tart::Tools::WebSearch.new(cwd: Dir.pwd, env: {"EXA_API_KEY" => "gate-key"}, http: Object.new)
      r1 = ws.call
      puts "LEG1 #{r1[:error]}"
      r2 = Tart::Tools::Bash.new(cwd: Dir.pwd, env: {}).call("command" => "echo hi", "zzz" => 1)
      puts "LEG2 #{r2[:error]}"
    ' 2>&1); ec=$?
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL repro: a leg raised (ec=$ec)"; exit 1; }
    echo "$out" | grep -q 'LEG1 Validation failed for tool "web_search":' || { echo "FAIL repro: leg1 not the canonical wrapper"; exit 1; }
    echo "$out" | grep -q -- '- query: is missing' || { echo "FAIL repro: leg1 missing the is-missing line"; exit 1; }
    echo "$out" | grep -q 'LEG2 Validation failed for tool "bash":' || { echo "FAIL repro: leg2 not the belt wrapper"; exit 1; }
    echo "$out" | grep -q -- '- unknown keyword: :zzz' || { echo "FAIL repro: leg2 missing the unknown-keyword line"; exit 1; }
    echo "REPRO_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: REPRO_OK
- id: scope
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (branch main carries only the tolerated
    # owner residue: Gemfile.lock + t90* gate scratch). Lane branch:
    # every porcelain path inside the frozen touch set (the
    # Gemfile.lock exemption is OFF lane branches; the only legitimate
    # movement there is the I85/I86 bundler heal class, itemized in
    # the report). The ^t[0-9] exemption is the standing gate-scratch
    # idiom. case/esac as a STATEMENT only — never inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*tool-arg-crash)
        allow='^(lib/tart/tools/safe_execute\.rb|test/safe_execute_binding_test\.rb)$' ;;
      *)
        allow='^(lib/tart/tools/safe_execute\.rb|test/safe_execute_binding_test\.rb|Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC3, AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (tree == base; the checkout carries the
    # owner's plan-declared Gemfile.lock residue — Gemfile.lock
    # discipline lives in the scope gate, not here). The regression
    # freeze: the I43 seam sha-pinned; the frozen neighbors zero-diff
    # vs base (Gemfile/.ruby-version included, Gemfile.lock
    # deliberately not); tools/ diff confined to safe_execute.rb; the
    # structural pins on the deliverable file itself (signature
    # byte-exact, rescue order intact) run only when the deliverable
    # diff is present.
    base=a381e9e8785c9d7c17a170e35d4ce1245d989efa
    delivered=no
    git diff --quiet "$base" -- lib/tart/tools/safe_execute.rb || delivered=yes
    echo "943a645712401678d94761b788748eadfed9728fa4e63ba038b636126c07e4f5  lib/tart/schemas/tools.rb" | shasum -a 256 -c - >/dev/null || { echo "FAIL stays-intact: I43 seam (schemas/tools.rb) drifted"; exit 1; }
    sha=$(sed -n '/# I48: the subagents completion wake arrives as a synthetic Proc/,/^        end$/p' bin/tart | shasum -a 256 | cut -d' ' -f1)
    [ "$sha" = "69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4" ] || { echo "FAIL stays-intact: on_event rail sha drift ($sha)"; exit 1; }
    sha=$(shasum -a 256 lib/tart/subagents/wake_bridge.rb | cut -d' ' -f1)
    [ "$sha" = "1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc" ] || { echo "FAIL stays-intact: wake_bridge sha drift ($sha)"; exit 1; }
    git diff --quiet "$base" -- Gemfile .ruby-version lib/tart/agent lib/tart/hooks.rb lib/tart/core lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/tools/architect_compact.rb bin/tart lib/tart/subagents.rb lib/tart/subagents || { echo "FAIL stays-intact: frozen neighbor drift:"; git diff --stat "$base" -- Gemfile .ruby-version lib/tart/agent lib/tart/hooks.rb lib/tart/core lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/tools/architect_compact.rb bin/tart lib/tart/subagents.rb lib/tart/subagents; exit 1; }
    extra=$(git diff --name-only "$base" -- lib/tart/tools | grep -v '^lib/tart/tools/safe_execute\.rb$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: tools/ diff beyond safe_execute.rb:"; echo "$extra"; exit 1; }
    git diff --quiet "$base" -- test/golden_parity_test.rb test/schemas_test.rb test/tools_test.rb test/web_search_tool_test.rb test/bash_tool_test.rb test/agent_loop_test.rb test/fixtures || { echo "FAIL stays-intact: frozen test files drifted"; exit 1; }
    if [ "$delivered" = yes ]; then
      grep -q 'def call(tool_call: nil, \*\*arguments)' lib/tart/tools/safe_execute.rb || { echo "FAIL stays-intact: call signature not byte-exact"; exit 1; }
      canc=$(grep -n 'rescue Fast::Completions::CancelledError' lib/tart/tools/safe_execute.rb | head -1 | cut -d: -f1)
      std=$(grep -n 'rescue StandardError' lib/tart/tools/safe_execute.rb | head -1 | cut -d: -f1)
      [ -n "$canc" ] && [ -n "$std" ] && [ "$canc" -lt "$std" ] || { echo "FAIL stays-intact: in-body rescue order changed (CancelledError must precede StandardError)"; exit 1; }
      grep -q 'rescue ArgumentError' lib/tart/tools/safe_execute.rb || { echo "FAIL stays-intact: the boundary rescue is absent"; exit 1; }
    fi
    echo "STAYS_INTACT_OK delivered=$delivered"
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

## Builder Prompt

### core

## The task in one paragraph

Close jetpks/tart#19 in the tart repo (lane worktree, base
`a381e9e8785c9d7c17a170e35d4ce1245d989efa` = origin/main): today a
tool call that omits a required keyword (or sends an unknown one)
raises `ArgumentError` at the `execute(**normalized)` binding in
`SafeExecute#call` — before the in-body `safe_execute` rescue or
`validate_input` can run — and the escaped exception kills the whole
agent session. You will add ONE boundary rescue in
`lib/tart/tools/safe_execute.rb` (the only production edit) that
returns the structured I43 validation result instead, and pin the
cured behavior in ONE new test file. The frozen contract is
`architecture/I96-tool-arg-crash.md` — Grounds (the measured defect
+ fix-shape rulings D1–D4), Specification (S-Laws S1–S5, the 7
pins, the lane plan), Acceptance Criteria (6 ACs + the 5-gate
battery). Read it in full before writing a line; PHASE 0 any
disagreement BEFORE building.

## What you deliver

1. **`lib/tart/tools/safe_execute.rb`** — per S1–S5, additive only:
   - `call` gains `rescue ArgumentError` after the `execute(**normalized)`
     dispatch. The rescue ALWAYS returns a Hash `{error: …}` — never
     re-raises, never introduces a new raise path. The signature
     `def call(tool_call: nil, **arguments)` stays byte-exact; the
     normalization, the `:tool_call` duck idiom, and the splat stay
     as-is.
   - Inside the rescue: run the I43 validation on the raw SYMBOLIZED
     arguments MINUS the `:tool_call` duck (`Schemas::Tools.validate`
     via the `validate_input` idiom or directly — your choice, same
     seam); if it returns a failure, THAT failure is the result (the
     missing-required case gets dry's canonical `- query: is missing`
     wrapper — measured in Grounds §measurement-4). Belt the
     `KeyError` (contract-less tool names: memory, subagent,
     contact_supervisor, architect_loop, architect_compact) to nil.
   - Belt string (validate-nil / KeyError case) — the ONLY minted
     string, in the SAME wrapper vocabulary:
     `Validation failed for tool "<pi_name>":\n  - <e.message>\n\nReceived arguments:\n<pretty>`
     where `<pretty>` is the seam's own rendering
     (JSON.pretty_generate with the JSON::GeneratorError → inspect
     fallback). A spec-time prototype produced EXACTLY these bytes —
     Grounds D3; verify yours match the `repro` gate's greps.
   - DO NOT touch: the in-body `safe_execute` rescue semantics (the
     I94 D4 carve-out and the CancelledError-first order), the
     in-body `validate_input` calls in the tools, the
     `lib/tart/schemas/tools.rb` seam (sha-frozen
     `943a645712401678d94761b788748eadfed9728fa4e63ba038b636126c07e4f5`),
     any other tool file, bin/tart, anything on the plan's
     do-not-change list.
2. **NEW `test/safe_execute_binding_test.rb`** — EXACTLY the 7 pins
   of the Specification, hermetic (no network, no sleeps, no
   live-keyed legs; 0 skips), helpers SELF-CONTAINED in the file (the
   reference files' helpers are class-private — the I90/I94
   precedent; port the agent-loop harness idiom: `MockLLMServer` +
   `TestChat.build` + `Core::Loop` + a scripted session for pin 7).
   Constructors measured at base: WebSearch(cwd:, env:, http:),
   Bash(cwd:, env:), Read/Grep/Find/Write/Edit(cwd:),
   WebFetch(cwd:, env:), Memory(cwd:).
3. **Scratch + report** at `build/I96-tool-arg-crash-core/`
   (`scratch/**` + `report.md` in the frozen report shape — STATUS,
   PHASE 0 declarations, THE DIFF ITEMIZED with each hunk's law
   cited, SEMANTICS AS SHIPPED, THE PINS, GATE EVIDENCE (your own
   run of every gate, a measured one-liner each — an absent gate
   entry is REJECT-class), ARTIFACT INDEX).

## Boundaries (the scope/stays-intact gates enforce them)

- Touch set (frozen): `lib/tart/tools/safe_execute.rb`,
  `test/safe_execute_binding_test.rb`,
  `build/I96-tool-arg-crash-core/**`. NOTHING else — Gemfile/
  Gemfile.lock/.ruby-version stay zero-diff (any bundler
  self-checksum heal movement is itemize-and-defend, never silent).
- Gate command, EXACTLY: `TERM=xterm-256color COLORTERM=truecolor
  bundle exec …` (bare rake fails theme tests false). House laws:
  /bin/sh gates, no `set -e`, NO `case` inside `$( )`, shas
  diff-checked never re-typed, NEVER nohup, mktemp-only gate scratch
  (`/tmp/t96*`), builders NEVER commit or stage (the git-write guard
  denying your session is expected), itemize-and-defend every hunk.
- The suite bar at your tree: **1580 runs / 0F / 0E / 5S** (base
  1573 + your exactly-7 pins); the standalone pin file: 7 runs /
  0F/0E/0S. No new skips, no new dependencies, no frozen error
  string changed anywhere.

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I96-tool-arg-crash-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence tool-arg-crash --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section tool-arg-crash verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify tool-arg-crash`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
