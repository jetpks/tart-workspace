# Spec digest — I96 tool-arg-crash (2026-11-14T22:49Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `tool-arg-crash` (ordinal 96), arch file
  `architecture/I96-tool-arg-crash.md`, freeze SHA
  **`3a6bad073fdf8095ed5f71974862b613d66cf54a`** (the last
  contract-touching commit; freeze-record commit `e430f2c` "I96:
  record freeze sha"). Plan:
  `notes/plan-20261114T222218Z-tool-arg-crash.md`, ENTRY 1 of 1 —
  the ONLY entry. ONE lane `core`, repo **tart**, base
  `a381e9e8785c9d7c17a170e35d4ce1245d989efa` = origin/main (the
  I95 landing, post-0.2.1). Closes jetpks/tart#19.
- Touch set (frozen in space.yaml): `lib/tart/tools/safe_execute.rb`
  (the ONLY production file), NEW `test/safe_execute_binding_test.rb`
  (exactly 7 pins), `build/I96-tool-arg-crash-core/{scratch/**,
  report.md}`.
- Driver: `architect provision tool-arg-crash --base origin/main`;
  integrate `architect integrate --into project/tool-arg-crash`
  (lane record's `integration_branch` must read
  `project/tool-arg-crash`). NO pushes; owner lands + files the PR
  (`fixes #19`) + queues the patch release. The stale space-level
  `integration_branch: project/loop-parity` in space.yaml is I95's
  known-cosmetic residue — the integrator rewrites it.
- space.yaml: verdict pending; rehearsal stamp
  `2026-11-14T15:44:35-07:00` (local), gates_digest
  `efc49e31da1b720df9e9f845766db1ca7aece4248fae888253f2b0c78e906ecb`.

## The rehearsal vector (the fresh stamp)

`build/rehearse/I96-tool-arg-crash-20261114T154435.521648.md`:
**5 GREEN / 0 RED / 0 BROKEN** (suite 1573 / pins / repro / scope /
stays-intact). The checkout `repos/tart` sits on branch
`project/loop-parity` @ `0e56007` whose TREE is byte-identical to
the base a381e9e (measured: empty diff) — every gate GREENs its
absent arm and the suite pins the base literal 1573. Static-analyzer
notes ("unsupported flag(s): v", "could not locate a recognizable
grep invocation") are the known informational limits (I91–I95
precedent). The deliverable legs' RED-at-base evidence is hand-run
and transcribed in the Grounds + AC preamble (all 8 contract tools
RAISE on no-arg call; unknown-key raises).

## Spec-time measurements (this session, 2026-11-14, at the detached worktree `tmp/t96-spec/base-wt` @ a381e9e — registered in repos/tart, KEPT for the judge; it now carries its own ` M Gemfile.lock` bundler-heal residue from the rake runs, scratch-only)

- Suite cold at the gate command: **1573 runs / 11108 assertions /
  0F / 0E / 5S**, wall 235.2 s, ec=0 — the plan's ≈1573 confirmed.
  Assertions ride the standing dynamic-counter band; gates pin runs
  + F/E/S only. Patched lane literal by construction: **1580**.
- THE DEFECT, all live-probed at base: ALL EIGHT contract tools
  (bash, edit, read, write, grep, find, web_fetch, web_search — the
  issue's table of 6 MISSES grep/find) RAISE `ArgumentError:
  missing keyword…` on no-arg `call`; partial omission raises the
  single/plural missing-keyword forms. SIBLING CLASS: unknown keys
  raise `unknown keyword:` at the same binding (web_search+bogus,
  bash+zzz); `Schemas::Tools.validate` passes extras
  (`validate_keys = false` → nil). Ruby 4.0.9 binding precedence
  measured: mixed missing+unknown → MISSING wins.
- The canonical missing-case vocabulary measured:
  `validate("web_search", {})` → `- query: is missing` wrapper;
  write {} → both lines; pinned-rule precedence holds (edit
  `{edits: []}` → PINNED_EDITS_MESSAGE). KeyError raised for
  contract-less names (memory/subagent/contact_supervisor/
  architect_loop/architect_compact — none in CONTRACTS, none with
  required kwargs).
- THE FIX-SHAPE DECIDING FACT: today's present-invalid wrapper
  prints the BOUND DEFAULTS in "Received arguments"
  (web_search `query: 42` → `"numResults": null, "includeText":
  false`) because in-body `validate_input` receives execute's bound
  kwargs — pre-dispatch validation would CHANGE those pinned bytes
  (Grounds D1).
- A spec-time PROTOTYPE of the frozen S-Laws (patched into the
  scratch worktree, run, REVERTED) produced exactly the frozen
  expectations: LEG1 canonical `- query: is missing`; LEG2 belt
  `- unknown keyword: :zzz` with both keys in the payload; LEG3
  KeyError belt for memory; LEG4 partial omission names only the
  missing key; LEG5 present-invalid UNCHANGED with defaults.
- Carried shas MEASURED at base (identical to I94/I95 records):
  bin/tart on_event rail region
  `69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`;
  `lib/tart/subagents/wake_bridge.rb`
  `1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc`.
  NEW this iteration: `lib/tart/schemas/tools.rb`
  `943a645712401678d94761b788748eadfed9728fa4e63ba038b636126c07e4f5`.
- Constructors measured (pin authoring): WebSearch(cwd:, env:, http:),
  Bash(cwd:, env:), Read/Grep/Find/Write/Edit(cwd:),
  WebFetch(cwd:, env:), Memory(cwd:). `Tart::MCP::Tool#call` has a
  `**arguments` catch-all — binding cannot fail; out of scope.
  `tool.call({})` positional-hash → wrong-number-of-arguments
  (caller-contract, excluded).

## Verification commands actually used (exact, tested this session)

- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`.
- Gate-block pre-verification (the I95 law): extract each gate cmd
  via python3 from the acceptance scratch (`text.rfind("```gates")`
  — NOT `re.search` from the top: the AC PREAMBLE prose mentions
  ```gates and traps the first match, a real defect caught this
  session), write each body to /tmp, `sh -n` for parse, then run
  cold under /bin/sh at the rehearsal tree BEFORE `architect
  rehearse` (all 5 legs GREEN pre-rehearsal; the stays-intact
  first-run RED — the owner's standing uncommitted Gemfile.lock —
  was fixed by moving Gemfile.lock discipline entirely into the
  scope gate).
- Sections: `architect section tool-arg-crash
  grounds|specification|acceptance-criteria --from tmp/t96-spec/
  <file> -m "…"`; prompt `architect section tool-arg-crash prompt
  --append --lane core --from build/I96-tool-arg-crash/
  prompt-core.md -m "…"` (scratch carries NO `###` heading).
- Rehearse/freeze: `architect rehearse tool-arg-crash --color never`
  (~4 min), `architect freeze tool-arg-crash --color never` (ec=0 on
  the fresh stamp; no --skip-rehearse).

## House conventions the next spec must honor

- Carried (I88–I95 digests): /bin/sh no `set -e`; NEVER nohup;
  builders never commit/stage; itemize-and-defend; gates end in
  sentinel echo + stdout_match; mktemp-only gate scratch (`/tmp/
  t96*` this era); untracked-scratch exemption `^t[0-9]`; no `case`
  inside `$( )`; 64-char shas diff-checked never re-typed;
  Gemfile.lock exemption OFF lane branches (scope gate owns it).
- NEW this session: (1) **stays-intact must NOT zero-diff
  Gemfile.lock at the owner's checkout** — the standing uncommitted
  2+/2− heal residue fails such a leg cold; scope-gate discipline
  (lane allow-list excludes it) is the correct home; (2) two-arm
  gates use `"<ID>_OK arm=absent|delivered"` sentinels with the
  stdout_match on `"<ID>_OK"` (a bare absent sentinel like
  `REPRO_ABSENT_ARM_OK` does NOT substring-match `REPRO_OK` — caught
  at pre-verification); (3) structural greps on a DELIVERABLE file
  (signature byte-exact, rescue order) must be conditional on the
  deliverable diff being present (`git diff --quiet <base> -- <file>
  || delivered=yes`) or they RED at the base-sitting rehearsal tree;
  (4) gate-extraction regexes must target the LAST ```gates fence.
- The checkout `repos/tart` may sit on an integration branch
  (`project/loop-parity` @ 0e56007, tree == a381e9e) — rehearsal
  GREENs there; re-read `git rev-parse HEAD origin/main` before
  freezing literals; a base change is a supervisor decision.

## Decisions taken (one-line reasons)

- D1 **rescue ArgumentError at the `call` boundary** (the issue's
  Shape 1) — pre-dispatch validate REJECTED on measured evidence
  (it would change the pinned present-invalid wrapper bytes by
  dropping the bound defaults) and leaves the unknown-key class
  crashing; the rescue closes the whole binding-failure family
  additively with zero green-path change.
- D2 the rescue consults the I43 seam FIRST — the missing case gets
  dry's canonical `- key: is missing` wrapper through the existing
  seam (same vocabulary path/family as present-invalid, pinned-rule
  precedence intact, zero minted strings for the headline case).
- D3 belt for validate-nil (unknown-keyword) + KeyError
  (contract-less names): ONE minted string in the same wrapper
  vocabulary with `e.message` as the single failure line — the
  plan-sanctioned NEW-string allowance; the rescue never re-raises.
- D4 extras return a validation-shaped ERROR, not pi's
  execute-and-ignore — itemized deviation (loud self-correction over
  silent drop; slicing args would change dispatch semantics and mask
  schema↔signature drift); judge OQ 1.
- D5 MCP tool out of scope (catch-all `**arguments` binding cannot
  fail — verified).
- D6 affected surface = the 8 contract tools (the issue's table
  under-lists by missing grep/find) + the contract-less belt (the
  same rescue covers unknown-key for all 13 SafeExecute tools).
- D7 exactly 7 pins in ONE new self-contained file (the loop-level
  pin 7 ports the agent-loop harness idiom — MockLLMServer +
  TestChat.build + Core::Loop; reference helpers are class-private,
  I90/I94 precedent); suite literal 1580 by construction.
- D8 the base worktree `tmp/t96-spec/base-wt` (registered, detached
  @ a381e9e) is KEPT for the judge (the I94 base-wt2 precedent).

## Known unknowns / open items for the judge

1. OQ 1 (D4): extras → validation-shaped error vs pi's silent
   ignore — ratify the loud shape or rule a change.
2. OQ 2 (D3): the minted belt string's wording (shape frozen;
   ratify or re-word).
3. OQ 3: the belt is name-agnostic — a FUTURE required-kwarg tool
   without a registered contract gets the minted `missing keyword`
   line, not dry prose. Ratify.
4. OQ 4: surface breadth (8 tools + belt pin on memory vs the
   issue's 6-tool table). Ratify.
5. Note for the judge: `pins` standalone expects ` 0 failures, 0
   errors, 0 skips` with the leading space (minitest summary
   format) — verified against the format at base; if minitest's
   summary rendering ever differs, the gate REDs loudly (no false
   green).

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I96-tool-arg-crash/prompt-core.md`**; recorded into the
  arch file Builder Prompt section (commit `3a6bad07`; verified the
  arch file carries the `### core` heading prepended by the CLI —
  the scratch carries none). The driver copies it to
  `build/I96-tool-arg-crash-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t96-spec/{grounds,specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  arch bytes at `3a6bad0` are the contract).
- Base worktree kept for the judge: `tmp/t96-spec/base-wt`
  (detached @ a381e9e, registered in repos/tart).
