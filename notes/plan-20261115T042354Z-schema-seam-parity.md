# Plan — schema-seam-parity (drift-unexpressible tool argument surfaces)

Operator plan 2026-11-15. Repo in scope: **tart** (repos/tart, lane base
`origin/main` @ `52566e6` = 0.2.2). Two entries, one lane each — ENTRY 2
added 2026-11-15 after the #21 owner comment (owner ruling: jetpks/
fast-llm defects are fixed in this space, not punted).

Standing context the spec needs:

- **Closes jetpks/tart#21** (grep: schema advertises `ignoreCase`, `execute`
  binds `ignore_case` — every schema-faithful call fails). Read the issue
  first: `gh issue view 21 --repo jetpks/tart` (network available; if not,
  the mechanism is fully restated in this ENTRY).
- **Builds directly on I96** (`tool-arg-crash`, 0.2.2): SafeExecute#call now
  rescues ArgumentError at the binding, consults `Schemas::Tools.validate`
  (the I43 seam), and mints a clean `{error:}` result instead of killing the
  session. This plan keeps that machinery and its pinned bytes EXACTLY.
- **Owner rulings (architect-discuss 2026-11-15, binding direction):**
  1. The wire schema literal (`PARAMETERS_SCHEMA`) is the SINGLE
     hand-maintained declaration of a tool's argument surface — it is the
     pi-parity artifact (BRIEF §8; oracle `repos/pi/packages/coding-agent/
     src/core/tools/*.ts`, e.g. grep.ts:28 declares `ignoreCase`).
  2. Drift must be UNEXPRESSIBLE: kwargs proven at BOOT at the registry
     choke point — a tool whose schema properties don't map onto its
     `execute` keywords must be unloadable, not merely failing a test.
  3. Dry contracts (`lib/tart/schemas/tools.rb`) DERIVED from the schema,
     not declared: the nine hand-written contract classes die; the three
     pinned rules (bash timeout, edit edits, web_fetch URL) are the only
     hand-written residue, layered on derived bases.
  4. The seam (`SafeExecute#call`) owns the camel→snake translation,
     mapping derived from each tool's declared schema; unknown keys keep
     the post-I96 clean-error path with pinned bytes unchanged.
  - REJECTED by the owner: dry-contracts-as-source (poorest information
    copy; descriptions would need a fourth table; dry introspection is
    version-fragile; generation risk would sit on the wire).
- **Measured drift survey (this session, at 52566e6):** the port has NO
  naming convention — grep schema camel / kwargs snake (the defect);
  web_search kwargs camel (`numResults:`, `includeText:`); web_fetch kwarg
  camel (`savePath:`); subagent snake-in-both (`timeout_ms`); edit accepts
  three nested spellings (OLD_TEXT_KEYS/NEW_TEXT_KEYS alias arrays).
  Type vocabulary across all thirteen schemas is CLOSED: string, number,
  boolean, one array-of-object (edit `edits`), nested objects
  (subagent/memory/contact_supervisor), two enums (subagent). No other
  shapes exist — the derivation is bounded.
- **Verification gate:** `bundle exec rake` in repos/tart (minitest,
  headless). Suite at base ≈1580 runs (I96-digest counts; spec re-measures).
- **Pinned-bytes discipline from I96 governs everything** (spec-digest
  `notes/spec-digest-20261114T224904Z-tool-arg-crash.md` — the spec reads
  it in full): the present-invalid wrapper prints BOUND DEFAULTS in
  "Received arguments" (D1: pre-dispatch validation was REJECTED because it
  changes those bytes); the canonical missing-case vocabulary (`- query: is
  missing` dry-canonical wrappers), pinned-rule precedence (edit `{edits:
  []}` → PINNED_EDITS_MESSAGE), KeyError belt for contract-less names, and
  the pure unknown-keyword belt must all survive byte-identical.
- **Post-landing follow-ups OUTSIDE this plan (deliberately excluded):**
  the tool-result-persistence/orphan defect — per the owner's #21 comment
  (2026-11-15): the "No result provided" placeholder is fabricated by
  fast-completions 0.7.0 (`jetpks/fast-llm` codec.rb:96
  `insert_orphan_synthetic_results`), NOT an upstream pi defect; the real
  chain is executor/gate-layer failures before SafeExecute#call leaving no
  persisted tool-result record, which the codec then papers over. The
  tart-side fix (every execution outcome incl. pre-execute/gate rejections
  lands as a persisted tool-result record — the executor-level sibling of
  the I96/#19 rescue) is OUT of ENTRY 1's scope and IS **ENTRY 2** of this
  plan; the tools-wide idiom/factoring cleanup (subagent.rb nesting,
  iteration-archaeology comment blocks) — a separate program, explicitly
  NOT coupled to this fix; an oracle-diff golden pinning tart's schema
  literals against pi's TypeBox declarations (backlog candidate; this plan
  proves INTERNAL consistency only).

## ENTRY 1 — iteration `schema-seam-parity` (repo: tart, 1 lane)

**Objective.** Kill the tool-argument-surface drift CLASS (of which #21 is
today's instance and #19/#20 was the binding-crash instance): collapse the
three hand-maintained copies of every tool's argument surface — wire
schema, `execute` kwargs, dry contracts — to ONE expressible declaration
(the schema literal) plus mechanical derivation and boot-time proof for
everything else. Grep's advertised `ignoreCase` starts working; no other
observable byte moves (BRIEF §8); the wire itself does not change at all.

**Grounds to read.**
- `gh issue view 21 --repo jetpks/tart` — the defect, mechanism, repro.
- `repos/tart/lib/tart/tools/safe_execute.rb` — the seam: `call`'s
  symbolize + I96 rescue/belt; `execute_accepts_tool_call?`; `validate_input`.
- `repos/tart/lib/tart/schemas/tools.rb` — the nine hand-written contracts,
  CONTRACTS map, PINNED_TEXTS, the edit alias arrays, `validate`/`
  pretty_arguments`.
- `repos/tart/lib/tart/tools/registry.rb` — the registration choke point
  where the boot-proof lands.
- All `repos/tart/lib/tart/tools/*.rb` execute signatures + PARAMETERS_
  SCHEMA literals (the survey above is the map; verify, don't trust).
- `repos/pi/packages/coding-agent/src/core/tools/grep.ts` (and neighbors as
  needed) — the parity oracle for wire names.
- `notes/spec-digest-20261114T224904Z-tool-arg-crash.md` — I96 facts,
  pinned-byte vocabulary, gate commands, suite counts, carry-in shas.
- `repos/tart/test/safe_execute_binding_test.rb` (the I96 7 pins — stay
  green), `test/golden_parity_test.rb`, `test/*_tool_test.rb` for the
  existing tool-call expectations that pin today's behavior.

**Acceptance direction (spec refines into frozen AC).**
1. **Boot-refusal:** the registry refuses to register a tool whose declared
   schema properties do not map (camel→snake) onto `execute`'s declared
   keywords — demonstrated by test with a deliberately-drifted fixture
   tool; drift is unloadable at every entry point.
2. **Seam translation:** incoming wire keys bind via the schema-derived
   camel→snake mapping in ONE place; `ignoreCase` works end-to-end on grep
   (schema literal unchanged); unknown keys produce the I96 belt result
   byte-identically.
3. **Wire immobility:** every tool's declared parameters JSON byte-identical
   pre/post (digest-pinned, I43/I44 wire-sha precedent).
4. **Contracts derived:** no hand-written key/type declarations remain in
   `Schemas::Tools`; the derived contracts reproduce today's validation
   outputs byte-identically for every reachable input class (I96 LEG1–LEG5
   vocabulary, pinned-rule precedence, contract-less-name belt); the three
   pinned rules remain the only hand-written residue.
5. **Kwargs idiom:** web_search/web_fetch kwargs snake-renamed
   (`numResults`→`num_results`, `includeText`→`include_text`,
   `savePath`→`save_path`), internal only; call sites and validate_input
   follow; wire unchanged.
6. **Suite green** at `bundle exec rake`; new pins additive (boot-refusal
   fixture, translation, derivation outputs, wire digest).

**Constraints.**
- Repo tart, ONE lane `core`; base `origin/main` @ `52566e6`; provision
  `--base origin/main`.
- **Zero changes to any `PARAMETERS_SCHEMA` literal** — the wire is frozen;
  the fix is entirely on the binding/validation side.
- The I96 pins in `test/safe_execute_binding_test.rb` stay green; any pin
  that cannot stay green means the design is wrong, not the pin.
- PINNED_TEXTS messages and the wrapper shapes stay byte-exact.
- No tools-wide refactoring, no comment rewrites, no "cleanup" beyond the
  seam/registry/derivation work (owner-decoupled; keep the diff honest).
- Edit's nested alias acceptance (OLD_TEXT_KEYS/NEW_TEXT_KEYS) keeps
  working; nested-key semantics are unchanged (top-level seam only).
- The five contract-less names (memory, subagent, contact_supervisor,
  architect_loop, architect_compact) must behave identically for every
  today-reachable input.
- House style: idiomatic Ruby, terse minitest on public interfaces
  (test_helper), frozen_string_literal, no new dependencies.
- Builders never commit; NO pushes — owner lands and files the PR
  (`fixes #21`).

## ENTRY 2 — iteration `orphan-result-persistence` (repos: tart +
fast-llm, 1 lane) — runs AFTER ENTRY 1 lands

**Objective.** Kill the error-swallowing chain — now formally filed as
**jetpks/tart#22** (2026-11-15T06:18Z, after this plan's write; same
mechanism, richer evidence — a live session JSONL with dangling
tool_calls at lines 291-294 and the model's next-turn thinking quoting
the placeholder). ENTRY 2 CLOSES #22. A tool call that fails in the
executor/gate layer
BEFORE SafeExecute#call leaves NO persisted tool-result record (dangling
tool_calls in the session file, nothing user-visible in the TUI); the
fast-completions request-build codec then papers over each orphan with a
synthetic `{"No result provided", is_error: true}` tool result — the model
sees a generic error, the real one is dropped. Every tool execution
outcome, including pre-execute/gate rejections, must land as a persisted
tool-result record: the executor-level sibling of the I96/#19 rescue.

**Grounds to read.**
- **jetpks/tart#22** (the formal issue — read it live:
  `gh issue view 22 --repo jetpks/tart`): the full chain with session-file
evidence, the "What I'd want to be true" guarantee, and the fix shape
(executor failure path writes `Message.tool_result(is_error: true, real
error)` — the I96 rescue generalized one layer up). The #21 owner comment
(2026-11-15, `issuecomment-6889176330`) is the original mechanism write-up
and the attribution history (the placeholder is fast-llm's codec,
initially misattributed to upstream pi).
- `repos/fast-llm` — checked out IN THIS SPACE on branch `project/pi-port`,
  synced 2026-11-15 to origin/main `ff11267` = **v0.8.0** (had been stale
  at v0.5.0-2; the live session that exhibited the defect ran 0.7.0, and
  tart's Gemfile pins 0.5.0). Inspect 0.7.0/0.8.0's
  `insert_orphan_synthetic_results`: the local 0.5.0-era code is a cited
  parity port of pi's `transform-messages.ts:143-201` (the synthetic
  pass is upstream-pi behavior too — a last-resort net). Decide with
  evidence: fast-llm-side defect (fix in-space, here) vs parity-correct
  (fix is purely tart-side persistence). Jetpks/fast-llm work is NOT
  punted out of this space.
- `repos/tart/lib/tart/agent/chat.rb:257 execute_tool_call` — the dispatch
  seam; map EVERY path from tool_call to outcome: SafeExecute#call
  (I96-covered), and every pre-execute/gate rejection that today returns
  or raises WITHOUT persisting a tool-result record (the defect class).
  Pair with `repos/tart/lib/tart/agent/session.rb` (where/how tool results
  persist) and the TUI render path for tool results.
- `notes/spec-digest-20261114T224904Z-tool-arg-crash.md` — the I96 rescue
  pattern this iteration siblings at the executor level.
- pi oracle (`repos/pi/packages/coding-agent/src`): how upstream handles
  pre-execute/gate failures — does pi persist a result record for them?
  (parity evidence either way; cite file:line).

**Acceptance direction (spec refines into frozen AC).**
1. **Persistence invariant:** for every reachable tool-execution failure
   path (pre-execute rejection, gate refusal, SafeExecute binding failure,
   tool raise, timeout), a tool-result record lands in the session
   transcript; no reachable input leaves a dangling tool_call.
2. **Real error surfaces:** the persisted record carries the true failure
   class/message (never a placeholder); the codec's synthetic "No result
   provided" becomes unreachable FROM TART SESSIONS (it stays in fast-llm
   as the last-resort net for foreign transcripts).
3. **TUI visibility:** the failure is user-visible (today nothing shows).
4. **fast-llm verdict recorded:** either no-change with evidence
   (parity-correct; fix is tart-side), or an in-space fast-llm fix with an
   explicit release/pin plan (owner lands the gem release; tart's
   fast-completions pin bump follows — note the running-live vs pinned
   version skew: 0.7.0 ran, 0.5.0 pinned).
5. **No collateral byte moves:** SafeExecute pinned bytes and ENTRY 1's
   derivation outputs stay byte-exact; wire schemas untouched.
6. **Suite green** at `bundle exec rake` in repos/tart (and fast-llm's own
   gate if one exists — check); new pins additive: a gate-rejection path
   that previously produced a dangling call now produces a persisted
   error record.

**Constraints.**
- Runs AFTER ENTRY 1 lands; base re-derived at spec time (whatever main
  is then).
- Repos tart + fast-llm, ONE lane touching both (small blast radius in
  each; one lane avoids cross-repo sequencing).
- If inspection shows fast-llm 0.7.0+ already changed part of the chain,
  record it and shrink scope accordingly.
- Owner lands: fast-llm release (if any), tart pin bump, PR; builders
  never commit, never push.
