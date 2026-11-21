# I102: kb-upstream-port

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

### The plan, the entry, the base

- Plan `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` (commit `035b874`; rev2 `9676000` re-scoped only ENTRYs 3–5 — ENTRY 1 byte-unchanged), ENTRY 1 of 5, iteration `kb-upstream-port`, ONE lane `core`, repo **tart**. Owner objective: bring the knowledge-builder space's general tool-calling robustness work upstream — fewer failed tool calls, no crashed/wedged calls, better refusal pedagogy. Owner ruling (plan, verbatim): the null-optional compaction PORTS (explicit `param: null` ≡ omitted key — intentional behavior change on the I43 validation seam); the graph tool and everything it dragged in stays in KB.
- **Base: `3e3b8a25c8cafb502b1603ce1310058cfd733b66`** = `main` (ruby 4.0.10 dev+CI pin, post-PR-#26 which carried I97–I101). The space checkout SITS at exactly that SHA; porcelain empty at spec time (verified after every measurement run; the standing Gemfile.lock self-checksum heal did NOT fire in any run this session). NO PUSH — the owner lands the PR (standing law).
- **The source: the KB fork's diff `229a986..1ddf091`** at the read-only reference checkout `/Users/eric/architect/spaces/20261110-knowledge-builder/repos/tart` (branch `project/knowledge-builder`). Fork point `229a986` = our main's ancestor (PR #25). MEASURED this session: our base's five bring-list lib files are **byte-identical to the fork point** (diff main-vs-229a986 on all five = zero lines) — the port is a clean content apply with no three-way conflicts. KB commits on the path: I10/I11/I11.5/I12/I14/I15/I17 (`a3179eb`…`a4d26b0`, merged `1ddf091`); the bring-list is the non-graph subset of I11 S5, I11.5, I15 S3, I17 S1/S2.
- No KB git history imports (never merge/cherry-pick — KB history interleaves graph everywhere); the checkout is reference-only.

### The bring-list, measured (KB diff hunks, all read this session)

- **`lib/tart/tools/read.rb` (+9)** — `all_lines.empty?` guard after the split: a zero-byte file returns `Truncate.truncate_head("")` content ("") with the truncation details, never the beyond-EOF refusal. NOTE the measured base behavior is WORSE than the plan's phrasing: at base a zero-byte read crashes in the MIME SNIFF first (`File.binread(path, 16)` → nil → `nil.getbyte` NoMethodError → the I94 class+site error envelope; probe: `{error: "NoMethodError: undefined method 'getbyte' for nil (at …/mime.rb:30…)"}`) — BOTH halves (read guard + mime nil guard) are needed; the refusal arm only becomes reachable after mime is guarded (`"".split("\n", -1)` is `[]`).
- **`lib/tart/tools/support/mime.rb` (+8)** — `detect_supported_image_mime_type(nil)` → nil (direct callers); `detect_from_file` guards `File.binread`'s nil on a zero-byte file → nil ("no image"). PRE-EXISTING DEFECT RECORDED, NOT FIXED (KB's own loud note, kept): the png branch calls `png?` WITHOUT its buffer argument (`return "image/png" if starts_with(buffer, PNG_SIGNATURE) && png? && …` — mime.rb:16 at base == KB), so a real PNG raises ArgumentError; identical at base and at the KB lane head; out of scope here (no schema/behavior change without a ruling; the adapted `mime_guard_test.rb` keeps the loud note and does not test PNG).
- **`lib/tart/tools/grep.rb` (+~95)** — the rg deadline watchdog: `DEFAULT_TIMEOUT_SECONDS = 120` + `TOOL_TIMEOUT_S` env (positive-integer parse at call time; absent/non-numeric/non-positive → default); `Process.spawn` gains `in: :close, pgroup: true`; a watchdog thread sleeps the timeout, then **time-based** TERM→(grace `KILL_GRACE_SECONDS = 2`)→liveness-probe→KILL escalation (a TERM-ignoring target must not wedge — the KB probe caught that a rescue-only chain never escalates because the TERM SEND succeeds), closes the write-end copies so blocked reads EOF; the ensure path retires the watchdog (kill if unfired; bounded join if fired), kills TERM, reaps via **bounded** `reap_rg` (WNOHANG poll within `REAP_BUDGET_SECONDS = 5`, then `Process.detach` — nil status), `err_t.join(5) || err_t.kill`; `timed_out` raises `ToolTimeout` with the teaching refusal `"TOOL_TIMEOUT: grep exceeded #{timeout}s and was killed (pattern=… path=… glob=-). Narrow the search: a smaller path, a tighter glob, or a more specific pattern."` (absent glob renders `-`). Constants as-shipped: **120 / 2 / 5** (plan: preserved as-shipped).
- **`lib/tart/tools/safe_execute.rb` (+~67)** — (a) `class ToolTimeout < StandardError` (module-level, doc'd: the raised message IS the complete teaching refusal → rendered VERBATIM, no class prefix, no site) + the belt arm `rescue ToolTimeout => e; {error: e.message}` placed AFTER the CancelledError re-raise, BEFORE the ArgumentError arm; (b) `CLI_FLAG_HINT` one-line teaching hint appended to the unknown-keyword validation wrapper when a scanned key starts with `-` (text only — no flag key is accepted anywhere); (c) `ClassMethods#optional_properties` (declared minus required, both-spelling schema read, memoized) + the **null-optional compaction**: `call` runs `compact_null_optionals(arguments.transform_keys(&:to_sym))` BEFORE the I97 translation/binding and before any validation — value-nil on a declared OPTIONAL drops; required keeps its nil (refusal unchanged); off-schema keys pass through untouched (Law 3 posture). The KB comment's graph/node_set carve-out sentence is KB-only context — NOT ported (see D6).
- **`lib/tart/tools/edit.rb` (+~20)** — (a) DESCRIPTION becomes the canonical-shape text ("Canonical shape: edit(path, edits: [{oldText, newText}, …]) … The legacy single-edit shape — top-level oldText/newText beside path — is accepted as a one-element edits[] equivalent."), 508 chars, KB bytes verbatim; (b) `normalize_arguments`' legacy fold reads the top-level pair under BOTH key spellings (`args.key?(:oldText) ? args[:oldText] : args["oldText"]`), folds into `edits[]`, strips both spellings (`args.except(:oldText, :newText, "oldText", "newText")`). Measured RED at base (probe): the wire string-key legacy shape answers `Validation failed for tool "edit": - edits: is missing …` (the symbol-only check); the symbol-key shape already folds at base.
- **Tests (bring, adapt to this tree):** `test/mime_guard_test.rb` (NEW, **6** pins), `test/grep_deadline_test.rb` (NEW, **7** pins — stuck fake rg honoring/ignoring TERM, envelope bytes, env-configurable deadline, junk/zero/negative fallback, normal greps unaffected), `test/null_compaction_test.rb` (NEW, **13** pins — the tool-wide nil≡omission equivalence battery, incl. `optional_properties` and the off-schema/required posture rails), `test/safe_execute_binding_test.rb` (+**1** pin: the CLI-flag hint line, verbatim bytes + the dash-only scoping), `test/edit_fold_test.rb` (+**2** pins: the legacy shape folds under wire string keys — executes the edit — and under symbol keys — consumed, never forwarded).
- **Leave-list (frozen, plan):** `lib/tart/tools/graph.rb` + `test/graph_tool_test.rb` (absent here — stay absent); the registry `TOOLS` "graph" entry (`registry.rb`) and `TOOLS_UNIVERSE` "graph" (`schemas/subagents.rb`); ALL sqlite3 deps (Gemfile, gemspec, lock); ALL web_fetch corpus-URN/index work (`web_fetch.rb` +136 at KB — our base already HAS the pre-KB save/savePath corpus feature; the KB delta stays out); the subagents-profiles graph test bit (`subagents_profiles_test.rb` at KB); KB's CHANGELOG bullet (we mint a FRESH upstream entry).

### Tart's seams today (line cites at base 3e3b8a2)

- `SafeExecute#call` (safe_execute.rb:147-172): transform_keys → I97 translate → validate/execute; the I43 consult order and the I96 belt bytes live here and are FROZEN elsewhere (I43/I94/I97 constraint) — the port inserts compaction at ONE point (first line) and ONE rescue arm; the signature stays `call(tool_call: nil, **arguments)`.
- The I43 dry contracts (`schemas/tools.rb`, sha `9102b439…ad47`): derived contracts use `optional(key).maybe(type)` (line 148) — **nil is already contract-VALID for optional properties**; measured: the KB null-compaction battery at base passes **12 of 13** pins (the 13th is `optional_properties`, the deliverable). The compaction is therefore a SEAM-POSITION change (nil drops BEFORE bind/validate — the equivalence becomes structural and survives any future contract tightening), NOT a refusal-text change on this tree.
- `Grep#run_rg` (grep.rb:101-136 at base): bare `Process.spawn` (no pgroup, stdin open), unbounded `Process.waitpid2`, unbounded `err_t.join`, no deadline — the wedge shape. `execute` maps "exit non-zero + no matches" to `"No matches found"` (`raise … unless exit_ok` is truthy for ANY non-zero exit — pre-existing wart, unchanged by the port, out of scope; recorded).
- `Read#execute` (read.rb:87-96): the zero-byte path falls through `split("\n", -1)` → `[]` → the beyond-EOF refusal — after the mime guard, the KB guard returns `""`.
- `Edit.normalize_arguments` (edit.rb:96-127): the legacy fold exists but reads SYMBOL keys only (edit.rb:123).
- Wire surface: the rig's s1 request declares `read, bash, edit, write` with FULL descriptions — edit's DESCRIPTION is wire-visible (see the digest tension, D4). The in-suite wire-declaration digest `d4cc39c6…7b30` (schema_seam pin 9, parameters-only) does NOT move (no PARAMETERS_SCHEMA changes — verified: the KB diff touches zero schemas).

### The defect shapes, measured RED at base (probe `/tmp/t102-defects.rb`, kept; transcripts in the AC preamble)

- zero-byte read → I94-class error envelope (mime NoMethodError) — must become `""` content.
- `Mime.detect_from_file(<zero-byte>)` → NoMethodError raise — must become nil.
- edit legacy string-key shape → `Validation failed for tool "edit": - edits: is missing` — must fold and execute.
- unknown-keyword `"-i"` → no hint line — must gain exactly one teaching line.
- nil-optional equivalence: already observably green at base through the call seam (the `.maybe` contracts) — the port makes it structural; `optional_properties` absent at base (the battery's 13th pin errors).
- the wedge: a TERM-IGNORING stuck rg at base blocks the call UNBOUNDEDLY (the ensure's `waitpid2` never returns; bounded probe `/tmp/t102-wedge-child.rb` — confirmed blocked at 10 s; base has no deadline).
- e2e/mise (environment, NOT a tree defect — see "The suite and the PATH contract" below): a mise rg SHIM first on PATH breaks e2e's hermetic child.

### The suite and the PATH contract (measured, twice+ this session)

- **Machine-state change (owner-routed residual):** rg became mise-managed on **Nov 19** (`~/.local/share/mise/shims/rg` symlink created 16:56, post-I101). In harness-spawned shells the shim is FIRST on PATH. `e2e_session_test`'s child env is exactly `{PATH, HOME(staged), PI_API_KEY, PI_API_BASE, TART_MCP_CONFIG, BUNDLE_PATH}` via `unsetenv_others` — the mise shim under a staged HOME cannot resolve trust (`mise ERROR … not trusted`, exits 1, empty stdout), and grep maps it to "No matches found". Consequence: plain `rake test` at base in shims-first shells is DETERMINISTICALLY 1F (e2e leg A); **the models_listing 2E class is NOT contention (corrected below)**. **The tree is sound:** with `*/mise/shims` entries pruned from PATH the cold suite is GREEN — measured: `1621 runs / 11742–11747 assertions / 0F / 0E / exactly 5S` (SUITE_EC=0; porcelain clean after; the assertion spread across greens is a timing-dependent retry assertion in a standing test, the I101-known variance — runs/F/E/S exact). DECISION (D8): every suite-bearing gate body embeds the PATH normalization `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` so rehearsal and judge are environment-proof. Residuals OUT of scope: the e2e child-PATH hermeticity fix, the grep `unless exit_ok` wart.
- **Suite floor:** base **1621** (= I101's integrated tip: 1611 + I101's 10 pins, landed via #26). Lane literal BY CONSTRUCTION: **1621 + 29 = 1650** (mime_guard 6 + grep_deadline 7 + null_compaction 13 + binding +1 + edit_fold +2). Exactly 5 skips held.
- **THE ORDER-FLAKE, MEASURED AND ROOT-CAUSED (supersedes the earlier "I101-transient-contention" reading of the models_listing 2E; owner-routed):** the cold suite at base (PATH contract held) intermittently reds with EXACTLY 2 errors, both `Tart::ModelsListingTest` `in_surface` tests, `NoMethodError: undefined method 'async' for ListingIdleKernel` at `render/chat.rb` `#arm_box_ticks` — measured **2 red / 5 cold runs** this session (~4m10s wall each), DETERMINISTIC under seed replay (seed 41358 red ×2; 52247/51747 green ×2). Mechanism (probe-traced this session with an out-of-tree `Subagents.current_manager=` tracer, 118 assignment events captured): **minitest 6.1.0 shuffles CLASS run order per seed** (session_succession_test observed running FIRST); `Subagents.register` (`lib/tart/subagents.rb:273`) sets the PROCESS-GLOBAL `current_manager`; `test/session_succession_test.rb` (the I101 landing, via PR #26) registers at :305/:321 and its teardown (:33-46) shuts the manager down but NEVER NILS the slot — the exact failure class `test/subagents_test.rb`'s teardown comment names ("without this reset a leaked manager arms the Chat box ticks in whichever test class runs next — order-dependent"; that file nils it at :37, child_encoding_test at :42). When the shuffle runs a registering class before `models_listing_test`, the leaked dead manager arms the box sweep against the `ListingIdleKernel` stub (no `async`). NOT fixable in this iteration: the file is outside the frozen touch set (scope gate) and outside the plan's bring/adapt lists; the one-line fix (the `subagents_test.rb:37` reset idiom in its teardown) is the owner's next-landing residue. DECISION (D9): the `suite` gate retries on a fresh shuffle (≤4 attempts) ONLY when EVERY failure/error in the attempt is exactly that adjudicated class (name prefix `Tart::ModelsListingTest#` + the `undefined method 'async'` message); any other red fails IMMEDIATELY — the exemption cannot mask the lane (the touch set touches neither the slot, that file, nor models_listing). Gate budget: explicit `timeout: 1800` (the runner default 900s cannot hold 4 attempts; single-attempt wall ~250–290s, 4 attempts + boots ≈ 1200s).
- **Standalone at base (gate literals):** safe_execute_binding **7/75**, edit_fold **13/29**, schemas **17/142**, golden_parity **10/89**, tools **24/86**, e2e_session **4/75** (0F only under the PATH contract), all 0F/0E/0S except as noted.

### Wire/session goldens, measured at base (the plan's WIRE_BODIES_OK/SESSION_GOLDEN_OK)

- **The rig wire body** (`gems/tui-split-rig`, s1_text_turn, out-dir `tmp/i102-wire`, sandbox-substituted): ONE request; **BODY0 `f65e8e305475904ba89802a7dbcd493cfa5bdb32c0b5e252898cacb0083ea4ff`** — deterministic (two runs identical); **TOOLS `7360fd1ec6419b5f9966c3067588314cdd0d29231a78346443a0002923c23707`** (matches the I47-era literal — the s1 declaration set is unchanged since).
- **The digest tension (D4):** edit's canonical-shape DESCRIPTION port CHANGES the request's tools array. Prototype-verified EXACT post-port TOOLS digest: **`af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`** (the base request's tools array with edit's description swapped for the KB 508-char text — nothing else). The plan's "WIRE_BODIES_OK … must stay green unchanged" and its mandated DESCRIPTION port interact: reconciled as D4 — MESSAGE-BODY digests byte-held (BODY0 unchanged); the ONE declaration delta is attributed, expected, and pinned old→new (any OTHER declaration drift still reds the gate).
- **SESSION_GOLDEN** (the I47 recorder-format probe, verbatim body re-run at base this session): prints `SESSION_GOLDEN_OK` with the I47 literals unedited — the port touches no recorder path; carried as-is.
- **In-suite wire-declaration digest** `d4cc39c6…7b30` (I97): parameters-only — no schema moves → invariant (suite leg).
- Tool RESULTS on the wire: the port changes no happy-path response bytes (zero-byte/nil/stuck-rg/legacy-shape/null-optional are all off the golden paths) — BODY0 is the canary.

### Frozen shas at base (whole-file, `shasum -a 256`; cross-checked against the I101 digest table — identical)

- Leave-list lib: registry.rb `68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8`; schemas/subagents.rb `1427735884a234ae15d7b100ef96412cc372c936f72e08af068dc2654199cdb7`; web_fetch.rb `594fa96e899c4723399780d96e1f9b8ae323ee8a41fc8ddb7531276e88094ce5`; web_search.rb `617e2f31e01c4f9f310b2c94afbbc8b2a39c0b89a57be13966c464bdcb21f6c4`; Gemfile `edc2e9484e7d769cc109d78d0ebc8e9923c335152c2fe40fc8085c49bd89d86d`; Gemfile.lock `00c1bae4b0ff1eb75bb48c26e9a4f9400f42e7960a43a7a6aabbdbc650e00bfd`; tart.gemspec `d6e1dc9218497f9eb5891d4ae73e234e44b02f6bfd1c7c0825d76711bf8f6bd7`.
- Frozen surfaces (I43/I94/I97 constraint, byte-intact): schemas/tools.rb `9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47`; agent/chat.rb `b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09`; agent/loop.rb `54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec`; agent/session.rb `bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0`.
- Byte-held neighbor tests: schemas_test `01ef5ff0897c6034e401ed96db9645b6ebc0d4768c8c9596d589f456b7848542`; golden_parity_test `b403e14125cb263e6d325c8588783cf18defbc18172078cf0083598c5672a41a`; tools_test `d2bcfe9b3267d0e267c8427c1ad0a7a5ab01441713433cffe4df539234af15bc`; e2e_session_test `b5b5035a0e8c6f4bbd8756b136dbc3ea20bb272fb9d281d679ed2a0a47a8174c`; web_search_tool_test `38ec4000d4effd3935918e8eb3d464975c8d1739ce23cec1c060989fae6c443c`; web_fetch_tool_test `89cd396a8b893a5c0bf04c74180a9444ce7434192f0223389e7571d6d59b90bc`; bash_tool_test `b69285d036925c6f66383bf38242894e610ade170af8af9d2d31adca4770e549`.
- Deliverable-side at base (pre-port): read.rb `d59f5d3b3ae186b0882446116523969853c2167c45a60f755a7df4e416ea4fc6`; grep.rb `10121585dbbf7332752fe5ff9f5ff175f993d217f24eff58f07c5b8fa8fd469a`; edit.rb `2f56b3e3e53c405849fd04a7adaaadf872b124c930e73d95c2d5ecf89f01b19b`; safe_execute.rb `433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec`; support/mime.rb `f0d8443ddcfb065bc63fc8efb8ed8cb73434c946ff7a5fb628bce7ec082781e0`; CHANGELOG.md `cb2d3e35a02557a8533deec2e3404c6c1546297ba2028947c24be5817d33b6df`; safe_execute_binding_test `0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357`; edit_fold_test `b73c7dc178bbf7fc162e939e8f71cdba6501435b3c0095873d2b376ae83b072a`.
- Baseline leakage greps at base: `grep -rnw graph lib test Gemfile Gemfile.lock tart.gemspec` → exactly ONE line (`lib/tart/render/edit_block.rb:344` — "edit-graph edge", a pre-existing comment); `sqlite3` → zero; `kb:src` → zero. ("Paragraph"/"grapheme" contain the substring but not the word — `-w` is the correct matcher.)

### Tooling facts this session (binding for the loop)

- The harness-spawned shell has **SSH_AUTH_SOCK unset** while the space repo signs commits (`commit.gpgsign=true`, `gpg.format=ssh`, key `~/.ssh/id_ed25519`) — plain `git commit`/`architect new|section` HANG in `ssh-keygen -Y sign`. The machine's standing agent `/Users/eric/.ssh/agent/agent.sock` (pid 72621) serves the key without prompting (measured). ALL space-repo-committing commands this session run as `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock env -u BUNDLE_GEMFILE architect …`. Recorded in the digest; the driver's own commit-bearing commands need the same prefix.
- The driver shell leaks `BUNDLE_GEMFILE` — keep the `env -u BUNDLE_GEMFILE` prefix (standing).

### Open questions (the judge ratifies; the Specification decides)

1. **OQ 1** — ratify D2: the null-optional compaction as a SEAM-POSITION change (drop-before-bind) with the equivalence battery green at base (12/13) and no refusal-text change on this tree; the owner ruling recorded in the CHANGELOG + the AC preamble's golden enumeration (empty at the call seam; schemas_test's required-param `edits: nil` pin byte-held).
2. **OQ 2** — ratify D4: the wire-battery reconciliation — BODY0 byte-held; the tools-declaration digest moves exactly `7360fd1e…` → `af3bf2d7…`, attributed to the ruled DESCRIPTION port (prototype-verified) and pinned as the lane literal.
3. **OQ 3** — ratify D5: the zero-byte read fix REQUIRES both halves (read guard + mime nil guard); the png? buffer-less call stays a loudly-recorded pre-existing defect (not fixed — no scope creep into mime's sniff semantics).
4. **OQ 4** — ratify D8: the gates' PATH contract (mise-shim prune) as the environment adjudication for the suite battery — with the tree measured green under it and the e2e/grep-wart residuals owner-routed, not silently absorbed.
5. **OQ 5** — ratify D6/D7: the adaptation rules (comment re-anchoring "I102/KB-Ixx", the graph-carve-out sentence dropped from the compaction comment and the null-battery's graph note dropped, counts held 6/7/13/+1/+2) and the fresh upstream CHANGELOG "Unreleased" entry (no graph mention).
6. **OQ 6** — ratify D9: the suite gate's one-known-retry law for the MEASURED base order-flake (the I101 session_succession teardown leak; 2 red / 5 cold runs; seed-deterministic; identity-checked exemption, any other red fatal immediately; explicit `timeout: 1800`) with the one-line tree fix owner-routed (the `subagents_test.rb:37` reset idiom added to `session_succession_test.rb`'s teardown at the owner's next landing) — the class is pre-existing at base, outside this iteration's frozen touch set, and unfixable here without violating the scope gate.

## Specification

- **Objective (BRIEF §8 discipline: robustness work itemized against the parity surface).** Port the KB fork's general tool-calling robustness work onto main, content-level: a zero-byte read returns empty content instead of an error envelope; the mime sniff is nil-tolerant; grep's rg spawn is deadline-watched (pgroup, time-based TERM→KILL, bounded reaps) with a teaching refusal instead of a wedged session; safe_execute gains the ToolTimeout verbatim arm, the CLI-flag hint, and the owner-ruled null-optional compaction; edit accepts the legacy single-edit shape under both key spellings and declares its canonical shape. The graph tool and everything it dragged in stays in KB (leave-list frozen).

- **Decision log (the Grounds' OQs, decided and why):**
  - **D1 — content-level, byte-faithful, cite-re-anchored.** The five lib files port the KB hunks verbatim in code; comments keep their full technical rationale with the KB iteration tags re-anchored to this tree's vocabulary (`I102 (KB I17 S2)` form) so upstream history reads correctly. Tests adapt per D6. No KB history imports (fork-point byte-equality measured — a clean apply).
  - **D2 — the null-optional compaction is the ruled SEAM-POSITION change (OQ 1).** `SafeExecute#call` compacts (`compact_null_optionals`) as its FIRST argument step — BEFORE the I97 rename/translation, BEFORE binding, BEFORE any contract validation: an explicit nil on a DECLARED OPTIONAL property is dropped, exactly as if the key were omitted. On THIS tree the observable equivalence already holds (the I43 derived contracts are `.maybe`-typed — nil-valid; the KB battery passes 12/13 at base), so the port's delta is structural: the equivalence stops depending on every contract keeping `.maybe`, and `optional_properties` becomes public schema-derived API (the 13th pin). What must NOT change: required-property nils keep their refusals byte-exact (compaction only drops DECLARED-OPTIONAL keys); off-schema keys — even nil ones — pass through to the existing unknown-keyword posture (the battery's posture rails); the I43 wrapper bytes, the I96 pinned bytes (camel-spelling refusals pre-translation), and the rescue order stay byte-intact (one new arm only, D3). The owner ruling ("fewer failed tool calls is the better experience") is recorded in the CHANGELOG entry; the AC preamble's golden enumeration stands (EMPTY at the call seam — no existing golden pins an explicit-nil refusal through `SafeExecute#call`; the one adjacent golden, `schemas_test`'s `edits: nil` REQUIRED-param `validate_input`-direct pin, is enumerated and byte-held — `validate_input` is below the compaction seam and `edits` is required).
  - **D3 — the grep watchdog ports as-shipped (constants, escalation shape, refusal bytes).** `DEFAULT_TIMEOUT_SECONDS = 120`, `KILL_GRACE_SECONDS = 2`, `REAP_BUDGET_SECONDS = 5`, `TOOL_TIMEOUT_S` parse rules (positive-integer-at-call-time; absent/non-numeric/non-positive → 120) — the plan's "preserved as-shipped". The escalation is TIME-based (TERM → grace → liveness probe → KILL) because a TERM-ignoring target must not wedge (the KB-probed rescue-only failure). Every wait bounded: watchdog join ≤ budget, WNOHANG reap ≤ budget then detach, err-drainer join ≤ budget then kill. `ToolTimeout` lives in safe_execute (module-level `StandardError`), raised by grep with the complete teaching refusal; the belt renders it VERBATIM (`{error: e.message}` — no class prefix, no site), placed after the CancelledError re-raise and before the ArgumentError arm (the I94/I96 order law: cancellation always propagates first). The CLI-flag hint is ONE appended line on the unknown-keyword wrapper, only when a scanned key starts with `-` (dash-only; text-only; no flag key is accepted anywhere).
  - **D4 — the wire-battery reconciliation (OQ 2).** The s1 rig's message-body digest BODY0 `f65e8e30…` is byte-held (the port moves no request-message bytes). The tools-declaration digest moves EXACTLY `7360fd1e…` → `af3bf2d7…`, the ruled canonical-shape DESCRIPTION and nothing else — the gate pins the new literal, so any additional declaration drift reds. The parameters-only in-suite digest `d4cc39c6…7b30` is invariant (no schema moves). SESSION_GOLDEN carried as-is (recorder untouched).
  - **D5 — zero-byte read needs both halves; the png wart stays loud (OQ 3).** The base crash is the mime NoMethodError (measured); the read guard alone would then hit the beyond-EOF refusal (empty split). Both port together. The pre-existing `png?` buffer-less call (mime.rb:16) is a recorded defect, NOT fixed — fixing it changes sniff semantics without a ruling; the adapted mime_guard test keeps the loud note and sniffs jpeg/gif/webp/bmp only.
  - **D6 — test adaptation rules (counts held).** The five test files keep the KB tests 1:1 in count and assertion intent: mime_guard **6**, grep_deadline **7**, null_compaction **13**, binding **+1** (7→8 runs), edit_fold **+2** (13→15 runs). Adaptations allowed: comment cite re-anchoring (D1); DROP the null-battery's graph note ("The graph tool's deeper case … lives in GraphToolTest") and any graph/KB-only context from comments (the leakage gate greps the tree); keep every literal assertion byte-faithful (envelope strings, hint line, fold outputs). No other test file is touched.
  - **D7 — the CHANGELOG entry is FRESH upstream prose.** A new `## Unreleased` section at the top of CHANGELOG.md (no version bump — the owner tags releases): describes the port in the file's existing voice — the zero-byte read/mime fix, the grep deadline watchdog (`TOOL_TIMEOUT_S`), the ToolTimeout teaching refusal, the CLI-flag hint, the null-optional compaction (with the owner ruling's shape: `param: null` ≡ omitted for optional parameters), the edit legacy-shape acceptance + canonical-shape description. NO graph mention, NO KB-space terminology (the entry speaks as upstream tart).
  - **D8 — the gates' PATH contract (OQ 4).** Every suite-bearing gate body normalizes PATH by pruning `*/mise/shims` entries before invoking bundler/rake (the Nov-19 machine-state change made the canonical suite deterministically red in shims-first shells — measured; green under the contract — measured). The e2e child-PATH hermeticity and the grep `unless exit_ok` wart are OWNER-ROUTED residuals, recorded in Grounds and the Verdict path, not absorbed into this touch set. The judge re-runs gates through `architect gate`, which executes these bodies verbatim — the contract travels with the gate.
  - **D9 — the suite gate's one-known-retry law (OQ 6; the AC6 declaration).** minitest 6.1.0 shuffles CLASS order per seed, and base `3e3b8a2` carries one measured order-dependent flake OUTSIDE the touch set: `test/session_succession_test.rb` (the I101 landing) registers into the process-global `Subagents.current_manager` and its teardown never nils it, so a shuffle running it before `test/models_listing_test.rb` leaks a dead manager into `ListingIdleKernel` (no `async`) → exactly 2E (measured 2 red / 5 cold runs; seed-deterministic — 41358 red, 52247/51747 green; mechanism traced: `Subagents.register` at subagents.rb:273, the leak documented by `test/subagents_test.rb`'s own teardown comment). The `suite` gate retries a fresh shuffle ≤4 attempts ONLY when every failure/error is exactly that class; ANY other red fails immediately, no retry — the exemption cannot mask the deliverable (the touch set touches neither the slot, that file, nor models_listing). Explicit `timeout: 1800` (4 attempts ≈ 1200s + boots; the 900s runner default cannot hold retries). The one-line tree fix (the `subagents_test.rb:37` reset idiom in `session_succession_test.rb`'s teardown) is OWNER-ROUTED, not absorbed — freezing it into this lane would violate the plan's frozen bring/leave lists and the scope gate.

- **Laws (the contract the builder implements):**
  - **L1 — read/mime zero-byte law.** `Read#execute` on a zero-byte file returns `""` (a String, never a Hash envelope) with the truncation details shape the KB guard produces; a one-byte (and any normal) file behaves byte-identically to base. `Mime.detect_supported_image_mime_type(nil)` → nil; `detect_from_file` on a zero-byte file → nil; all existing image-format sniffs behave identically (the png defect stays as-is, loudly noted in the test).
  - **L2 — the rg deadline law (grep).** rg spawns `in: :close, pgroup: true`; the watchdog enforces `tool_timeout_seconds` (TOOL_TIMEOUT_S parse rules verbatim); at the deadline the whole process GROUP is TERMed, then after `KILL_GRACE_SECONDS` probed and KILLed if alive, and the pipe write-ends are closed so blocked reads EOF; the reap family is bounded (`reap_rg` WNOHANG ≤ `REAP_BUDGET_SECONDS` then detach; err join ≤ budget then kill; watchdog retired/joined/killed appropriately on both paths); a timed-out call raises `ToolTimeout` whose message is EXACTLY `"TOOL_TIMEOUT: grep exceeded <N>s and was killed (pattern=<p> path=<path> glob=<g|->). Narrow the search: a smaller path, a tighter glob, or a more specific pattern."`; normal greps (match, no-match, limit-hit) return byte-identical results to base with the watchdog retiring quietly.
  - **L3 — the safe_execute additions.** (a) `ToolTimeout < StandardError` + the belt arm `rescue ToolTimeout => e` → `{error: e.message}` VERBATIM, ordered after `Fast::Completions::CancelledError` re-raise, before the ArgumentError byte-exact arm; (b) `cli_flag_hint(error_message)` appends `"\n#{CLI_FLAG_HINT}"` to the validation wrapper ONLY for the unknown-keyword class with a dash-prefixed scanned key (the frozen one-line text); (c) `optional_properties` (declared-properties minus required, both spellings, memoized per class) + `compact_null_optionals` as the FIRST step of `call` (value-nil ∧ declared-optional → dropped). The I43 consult order, the I96 belt bytes, the I97 translation/bijection, `call`'s signature, and every existing rescue arm are byte-intact.
  - **L4 — the edit fold law.** `normalize_arguments` folds the legacy top-level `oldText`/`newText` pair under BOTH key spellings into a one-element `edits[]` equivalent, consuming all four key spellings from the args; the recorded folded-path recovery and every existing shape behave byte-identically. The DESCRIPTION constant becomes the KB's canonical-shape text, bytes verbatim.
  - **L5 — unchanged surfaces.** No PARAMETERS_SCHEMA changes anywhere (the in-suite wire-declaration digest invariant); registry/TOOLS, schemas/subagents TOOLS_UNIVERSE, web_fetch, web_search, Gemfile, Gemfile.lock, tart.gemspec byte-intact (sha-pinned); the frozen I43/I94/I97 surfaces (schemas/tools.rb, agent/chat.rb, agent/loop.rb, agent/session.rb) byte-intact; zero `graph`/`sqlite3`/`kb:src` words in lib/test/deps beyond the one pre-existing edit_block.rb comment line; no new runtime deps; no new threads outside grep's per-call watchdog/reader threads (which die with the call); no new env keys beyond the READ-ONLY `TOOL_TIMEOUT_S`.

- **Deliverables.** Production edits (NO new lib files): `lib/tart/tools/read.rb`, `lib/tart/tools/support/mime.rb`, `lib/tart/tools/grep.rb`, `lib/tart/tools/safe_execute.rb`, `lib/tart/tools/edit.rb`. Tests: NEW `test/mime_guard_test.rb` (exactly 6 pins), NEW `test/grep_deadline_test.rb` (exactly 7 pins), NEW `test/null_compaction_test.rb` (exactly 13 pins), EDIT `test/safe_execute_binding_test.rb` (+exactly 1 pin: the CLI-flag hint; 7→8 runs), EDIT `test/edit_fold_test.rb` (+exactly 2 pins: the legacy-shape folds; 13→15 runs). EDIT `CHANGELOG.md` (the fresh `## Unreleased` entry, D7). NOTHING else.

- **Output format.** Raw facts in the lane report: the diffstat (vs base `3e3b8a2`); each new/edited test file's standalone output (`N runs, M assertions, 0 failures, 0 errors, 0 skips`); the full-suite tail under the PATH contract (`1650 runs, 0 failures, 0 errors, 5 skips`); the two-arm wedge-probe outputs (absent: WEDGE_CONFIRMED; delivered: the TOOL_TIMEOUT envelope line); the wire-battery outputs (BODY0/TOOLS digests, SESSION_GOLDEN_OK, the parameters digest); the stays-intact sha table (whole-file, 64-char, diff-checked never re-typed); the CHANGELOG diff.

- **Tool guidance (exact, tested this session).** House bar (with the PATH contract): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -); env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test` (cwd the tart checkout / lane worktree). Standalone: same prefix with `bundle exec ruby -Itest test/<file>.rb`. The rig: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/i102-wire` (out-dir under the gitignored `tmp/`). Session golden probe: `/tmp/t102-session-golden.rb` via `bundle exec ruby -Ilib` (the lane copies it to `build/I102-kb-upstream-port-core/scratch/`). Wedge probe: `/tmp/t102-wedge-child.rb` (self-cleaning: pkill's its own fake rg on timeout). `BUNDLE_GEMFILE` leaks from the driving shell — keep `env -u BUNDLE_GEMFILE`; space-repo commits need `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` (Grounds "Tooling facts").

- **Boundaries.** MAY touch (the whole touch set, no globs): the five lib files above, the five test files above, `CHANGELOG.md`, `build/I102-kb-upstream-port-core/{scratch/**, report.md}`. MUST NOT touch (byte-intact, sha-pinned in the gates): `lib/tart/tools/registry.rb`, `lib/tart/schemas/subagents.rb`, `lib/tart/tools/web_fetch.rb`, `lib/tart/tools/web_search.rb`, `Gemfile`, `Gemfile.lock`, `tart.gemspec`, `lib/tart/schemas/tools.rb` (I43), `lib/tart/agent/chat.rb` (I94/I98), `lib/tart/agent/loop.rb`, `lib/tart/agent/session.rb`, every existing test file EXCEPT the two declared edits (`test/schemas_test.rb`, `test/golden_parity_test.rb`, `test/tools_test.rb`, `test/e2e_session_test.rb`, `test/web_search_tool_test.rb`, `test/web_fetch_tool_test.rb`, `test/bash_tool_test.rb` named), `test/fixtures`. OUT OF SCOPE: any graph/sqlite3/corpus-URN bring (the KB leave-list); the png? buffer-less fix; the grep `unless exit_ok` non-zero-exit wart; the e2e child-PATH hermeticity; KB's CHANGELOG text (mint fresh); any render/wake/subagent surface (I94–I101 lands hold); version bumps. No new runtime deps; no KB history imports; the KB checkout is read-only reference.

- **Lane plan.** ONE lane, repo **tart**, base **`3e3b8a25c8cafb502b1603ce1310058cfd733b66`** (main; NO PUSH — the owner lands the PR; integration branch `project/kb-upstream-port`, cut from main per the plan's fast-forward provision). The space checkout SITS at the base SHA and is NOT the lane worktree.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/tools/read.rb
    - lib/tart/tools/support/mime.rb
    - lib/tart/tools/grep.rb
    - lib/tart/tools/safe_execute.rb
    - lib/tart/tools/edit.rb
    - test/mime_guard_test.rb
    - test/grep_deadline_test.rb
    - test/null_compaction_test.rb
    - test/safe_execute_binding_test.rb
    - test/edit_fold_test.rb
    - CHANGELOG.md
```

- **Effort.** Set at dispatch by the driver (`architect dispatch --effort`); standing role routing (architect.yaml): builder `zai/glm-5.3-flash:high`. One line of why: five surgical, pre-measured file ports with a 29-pin battery and byte-faithful adaptation rules — the work is precise transcription and discipline (counts, bytes, leave-list), not open-ended design; high reasoning guards the seam-ordering and the leakage hygiene.

## Acceptance Criteria

**AC1 — zero-byte reads are content, not crashes (read + mime, both halves).** A zero-byte file read through the tool returns `""` (a String — never an `{error:}` envelope, never the beyond-EOF refusal); `Mime.detect_supported_image_mime_type(nil)` answers nil; `detect_from_file` on a zero-byte file answers nil. One-byte and normal files, and every existing image-format sniff (jpeg/gif/webp/bmp), behave byte-identically to base. The pre-existing `png?` buffer-less call stays UNFIXED and loudly recorded in the adapted test (no sniff-semantics change). PROOF: `mime_guard_test.rb` standalone (6 pins) + the `defects` gate's delivered arm (`ZB_READ=empty`, `MIME_ZERO=nil`) with the absent arm reproducing the measured base defect (`ZB_READ=envelope` — the mime NoMethodError through the I94 class+site envelope; `MIME_ZERO=raise`).

**AC2 — the rg deadline watchdog ships as-measured (no wedged calls, teaching refusal).** rg spawns `in: :close, pgroup: true`; the deadline is `DEFAULT_TIMEOUT_SECONDS = 120` overridden per call by `TOOL_TIMEOUT_S` (positive-integer only; absent/non-numeric/non-positive fall back to 120); the escalation is TIME-based TERM → `KILL_GRACE_SECONDS = 2` → liveness probe → KILL, so a TERM-IGNORING target dies too; every wait is bounded (`REAP_BUDGET_SECONDS = 5`: WNOHANG reap then detach; err-drainer join then kill; watchdog retire/join); a timed-out call raises `ToolTimeout` rendered VERBATIM as `{error:}` with the exact teaching bytes (`TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=… path=… glob=-). Narrow the search: …`); the calling thread always returns well within timeout+10; the process group is gone after; normal greps are byte-identical to base with the watchdog retiring quietly. PROOF: `grep_deadline_test.rb` standalone (7 pins) + the `defects` gate's bounded two-arm wedge probe (absent: the call still blocked at 25 s — `WEDGE_CONFIRMED` shape; delivered: `WEDGE_RETURNED` with the `TOOL_TIMEOUT: grep exceeded 1s` envelope).

**AC3 — the safe_execute seam additions land with the owner ruling recorded, and every frozen byte holds.** (a) The `ToolTimeout` belt arm renders the raised message verbatim, ordered after the CancelledError re-raise and before the byte-exact ArgumentError arm. (b) The unknown-keyword validation wrapper gains EXACTLY ONE appended teaching line when a scanned key is dash-prefixed (`CLI-style flag; tools take named parameters — e.g. \`ignoreCase\` for case-insensitive search`), and stays hint-free otherwise; no flag key is accepted anywhere. (c) The null-optional compaction runs as `call`'s FIRST argument step — an explicit nil on a DECLARED OPTIONAL property drops before translation/binding/validation (`param: null` ≡ omitted; the owner ruling: fewer failed tool calls) — with `optional_properties` public and schema-derived. THE GOLDEN ENUMERATION (ruled, recorded): NO existing golden pins an explicit-nil refusal through the `SafeExecute#call` seam (measured; the I43 derived contracts are `.maybe`-typed, and the KB battery passes 12/13 at base); the ONE adjacent golden — `test/schemas_test.rb` `test_edit_edits_pins_are_byte_exact_for_empty_not_array_and_nil` (`validate_input("edit", {path: "f", edits: nil})`, a REQUIRED param, DIRECT `validate_input` below the compaction seam) — is enumerated and BYTE-HELD; required-property nils and off-schema keys (nil ones included) keep their refusals byte-exact. PROOF: `null_compaction_test.rb` standalone (13 pins, incl. the off-schema posture rail and `optional_properties`) + the binding file's +1 CLI-hint pin (8 runs) + the `defects` gate arms (`CLI_HINT`, `OPTPROPS`, `LEGACY_EDIT`) + `schemas` standalone 17/142 byte-held.

**AC4 — edit accepts the legacy shape under both spellings and declares its canonical shape.** The wire string-key legacy call (`path` + top-level `oldText`/`newText`) EXECUTES as a one-element `edits[]` equivalent; the symbol-key shape folds identically; all four legacy key spellings are consumed, never forwarded; every recorded folded-path recovery and existing shape keeps its bytes. The DESCRIPTION constant becomes the KB canonical-shape text (508 chars, bytes verbatim) — the ONE wire-visible declaration delta, attributed: the s1 request's message-body digest is BYTE-UNCHANGED (`f65e8e30…a4ff`) and the tools-declaration digest moves EXACTLY `7360fd1e…3707` → `af3bf2d7…49a15` (prototype-verified against the KB text; any other declaration drift reds the gate). The in-suite parameters-only digest `d4cc39c6…7b30` is invariant. PROOF: `edit_fold_test.rb` standalone (15 runs) + the `wire` gate's two arms.

**AC5 — scope, leakage, and the floor.** The production touch set is EXACTLY the five declared lib files; tests add EXACTLY the three new files (6/7/13 pins) plus the two declared edits (+1/+2 runs); `CHANGELOG.md` gains a FRESH `## Unreleased` entry describing the port in upstream voice (zero-byte read fix, grep deadline + `TOOL_TIMEOUT_S`, teaching refusal, CLI-flag hint, null-optional compaction with the ruling, edit legacy-shape + canonical description) with NO graph mention; the leave-list is PROVEN absent: zero `graph`/`sqlite3`/`kb:src` words in lib/test/Gemfile/gemspec/lock beyond the ONE pre-existing `lib/tart/render/edit_block.rb:344` comment ("edit-graph edge"); registry/TOOLS_UNIVERSE/web_fetch/web_search/Gemfile/Gemfile.lock/tart.gemspec and the I43/I94/I97 frozen surfaces byte-intact (18-file sha table); no new runtime deps. The suite floor under the gates' PATH contract: **1621 → 1650 runs / 0F / 0E / exactly 5S** (growth exactly the 29 declared pins), under the DECLARED one-known-retry law (below). PROOF: `scope` + `stays-intact` + `suite`.

**AC6 — the standing battery holds and the gates are two-armed.** The wire battery (rig s1): message-body digest byte-held both arms; the tools-declaration digest per AC4; the session-golden probe prints `SESSION_GOLDEN_OK` with the I47 literals UNEDITED (the recorder is untouched); `e2e_session` 4/75 green standalone under the PATH contract. Every deliverable-dependent gate runs BOTH arms — the absent arm (rehearsal tree, base `3e3b8a2`) RUNS the measured defect shapes (the wedge, the error-envelope zero-byte read, the mime raise, the legacy-shape refusal, the hint-less wrapper, the absent `optional_properties`); the delivered arm (lane tree) asserts every cure. **THE ONE-KNOWN-RETRY LAW (declared, D9):** minitest 6.1.0 shuffles CLASS order per seed, and the base tree carries one measured order-dependent flake OUTSIDE this iteration's touch set — `test/session_succession_test.rb` (the I101 landing) calls `Subagents.register`, whose teardown shuts the manager down but never nils the process-global `Subagents.current_manager` (the `test/subagents_test.rb` teardown's own comment names the failure class); when the shuffle runs that class before `test/models_listing_test.rb`, the leaked dead manager arms the box sweep against `ListingIdleKernel` (no `async`) and EXACTLY its two `in_surface` tests error `NoMethodError: undefined method 'async'` (measured 2 red / 5 cold suite runs at base `3e3b8a2`; deterministic under seed replay — seed 41358 red, 52247/51747 green; the lane tree inherits it untouched). The `suite` gate therefore retries on a fresh shuffle (≤4 attempts total) ONLY when EVERY failure/error in the attempt is EXACTLY that class; ANY other red is fatal immediately with no retry — the exemption cannot mask the deliverable (the touch set touches neither the slot, that test file, nor `models_listing_test.rb`). The one-line tree fix (add the `subagents_test.rb:37` reset idiom to `session_succession_test.rb`'s teardown) is OWNER-ROUTED residual, not absorbed. All 7 gates PASS at the lane tree (`architect gate kb-upstream-port`); the rehearsal stamp records the absent-arm greens at base.

```gates

---
# I102 gate battery — bespoke, 7 gates, era prefix t102 (mktemp-only
# scratch /tmp/t102*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart @ 3e3b8a2 (the checkout
# SITS at that SHA; porcelain empty; the standing Gemfile.lock heal did
# not fire this session). THE PATH CONTRACT (D8): every suite-bearing
# leg prunes */mise/shims from PATH — the Nov-19 mise rg shim breaks
# e2e's hermetic child in shims-first shells (measured); the tree is
# green under the contract (1621/0F/0E/5S, measured twice). THE
# ONE-KNOWN-RETRY LAW (D9, AC6): the suite leg retries a fresh shuffle
# (≤4 attempts) only when EVERY failure/error is exactly the base
# order-flake class (models_listing 'async' NoMethodError — the I101
# session_succession teardown leak; NOT this lane's); any other red is
# fatal immediately. /bin/sh: no set -e — every leg chains its own
# exit; sentinel echo + stdout_match; NO case inside $( ); shas
# diff-checked never re-typed; two-arm gates "<ID>_OK arm=absent|
# delivered"; the deliverable sentinel is 'Canonical shape:' in
# lib/tart/tools/edit.rb; small run-count greps anchored "^ *N runs, ".
# NEVER nohup.
- id: suite
  ac: AC5, AC6
  cwd: repos/tart
  timeout: 1800
  cmd: |-
    # GREEN at the rehearsal tree under the PATH contract (base 1621;
    # the three new pin files absent). Lane tree: ec=0, exactly
    # 1621 + 29 = 1650 when the declared files are present, 0F/0E/5S,
    # in ≤4 attempts under the D9 retry law: minitest 6 shuffles CLASS
    # order per seed and base carries one measured order-dependent
    # flake outside this lane's touch set — session_succession_test's
    # teardown never nils the process-global Subagents.current_manager
    # (the subagents_test teardown comment names the class), so a
    # shuffle running it before models_listing_test leaks a dead
    # manager into ListingIdleKernel (no 'async') → exactly its 2
    # in_surface tests error NoMethodError 'async' (measured 2 red / 5
    # cold runs at base; seed 41358 red, 52247/51747 green). A red is
    # retryable ONLY if every failure/error name is a
    # Tart::ModelsListingTest# test AND the message count matches;
    # anything else fails immediately — the exemption cannot mask this
    # lane (the touch set touches neither the slot nor that file).
    # Attempt wall ~260-290s; 4 attempts + boots ≈ 1200s < the 1800s
    # gate budget (the runner default 900s is too tight for retries).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    want=1621
    [ -f test/grep_deadline_test.rb ] && want=$((want + 29))
    try=0
    while :; do
      try=$((try + 1))
      out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test 2>&1); ec=$?
      if [ "$ec" -eq 0 ]; then
        echo "$out" | tail -3
        echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
        echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
        echo "SUITE_OK attempt=$try"
        exit 0
      fi
      names=$(printf '%s\n' "$out" | awk '/^ *[0-9]+\) (Error|Failure):$/{getline; print}')
      cnt=$(printf '%s\n' "$names" | grep -c .)
      known=$(printf '%s\n' "$names" | grep -c '^Tart::ModelsListingTest#')
      async=$(printf '%s\n' "$out" | grep -c "undefined method 'async'")
      if [ "$cnt" -le 0 ] || [ "$cnt" -ne "$known" ] || [ "$async" -lt "$cnt" ]; then
        echo "FAIL suite: rake ec=$ec (attempt $try) — NOT the adjudicated order class; no retry:"
        printf '%s\n' "$names"
        printf '%s\n' "$out" | tail -6
        exit 1
      fi
      [ "$try" -lt 4 ] || { echo "FAIL suite: adjudicated order class persisted 4 attempts"; exit 1; }
      echo "NOTE suite: attempt $try hit the adjudicated base order-flake (models_listing x$cnt); retrying on a fresh shuffle"
    done
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC3, AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (the three new files absent at
    # base; the two edited files hold their base literals 7/75 and
    # 13/29). Deliverable arm: exact counts, all 0F/0E/0S. The two
    # edited files' counts are arm-derived from the lib sentinels.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    run1() { env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "$1" 2>&1; }
    arm=absent
    grep -q 'Canonical shape:' lib/tart/tools/edit.rb && arm=delivered
    wb=7; grep -q 'CLI_FLAG_HINT' lib/tart/tools/safe_execute.rb && wb=8
    out=$(run1 test/safe_execute_binding_test.rb); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL pins: binding ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *$wb runs, " || { echo "FAIL pins: binding runs drift (want $wb)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: binding F/E/S"; exit 1; }
    we=13; [ "$arm" = delivered ] && we=15
    out=$(run1 test/edit_fold_test.rb); ec=$?
    echo "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL pins: edit_fold ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *$we runs, " || { echo "FAIL pins: edit_fold runs drift (want $we)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: edit_fold F/E/S"; exit 1; }
    if [ "$arm" = absent ]; then echo "PINS_OK arm=absent"; exit 0; fi
    for spec in "test/mime_guard_test.rb 6" "test/grep_deadline_test.rb 7" "test/null_compaction_test.rb 13"; do
      set -- $spec
      out=$(run1 "$1"); ec=$?
      echo "$out" | tail -2
      [ "$ec" -eq 0 ] || { echo "FAIL pins: $1 ec=$ec"; exit 1; }
      echo "$out" | grep -qE "^ *$2 runs, " || { echo "FAIL pins: $1 runs drift (want $2)"; exit 1; }
      echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: $1 F/E/S"; exit 1; }
    done
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: defects
  ac: AC1, AC2, AC3, AC4
  cwd: repos/tart
  cmd: |-
    # Two-arm: the absent arm RUNS the measured defect shapes; the
    # delivered arm asserts every cure. The wedge child is bounded at
    # 25 s and self-cleans its fake rg (pkill by mktempdir prefix).
    S=$(mktemp -d /tmp/t102def.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "tart"
    require "tmpdir"
    require "fileutils"
    d = Dir.mktmpdir("t102probe-")
    begin
      File.write(File.join(d, "zero.log"), "")
      File.write(File.join(d, "apple.txt"), "one\n")
      r = Tart::Tools::Read.new(cwd: d).call("path" => "zero.log")
      puts "ZB_READ=#{r.is_a?(Hash) && r.key?(:error) ? "envelope" : "empty"}"
      begin
    m = Tart::Tools::Mime.detect_from_file(File.join(d, "zero.log"))
    puts "MIME_ZERO=#{m.inspect}"
      rescue StandardError
    puts "MIME_ZERO=raise"
      end
      File.write(File.join(d, "ledger.json"), %({"phase": {"state": "running"}}\n))
      e = Tart::Tools::Edit.new(cwd: d).call("path" => "ledger.json",
    "oldText" => %("state": "running"), "newText" => %("state": "complete"))
      puts "LEGACY_EDIT=#{e.is_a?(Hash) && e.key?(:error) ? "refusal" : (File.read(File.join(d, "ledger.json")).include?("complete") ? "replaced" : "wrong")}"
      g = Tart::Tools::Grep.new(cwd: d).call("pattern" => "one", "-i" => "true")
      puts "CLI_HINT=#{g.is_a?(Hash) && g[:error].to_s.include?("CLI-style flag") ? "present" : "absent"}"
      puts "OPTPROPS=#{Tart::Tools::Edit.respond_to?(:optional_properties) ? "present" : "absent"}"
    ensure
      FileUtils.rm_rf(d)
    end
    RUBY
    cat > "$S/wedge.rb" <<'RUBY'
    require "tart"
    require "tmpdir"
    require "fileutils"
    d = Dir.mktmpdir("t102wedge-")
    File.write(File.join(d, "apple.txt"), "one\n")
    bin = File.join(d, "bin")
    FileUtils.mkdir_p(bin)
    fake = File.join(bin, "rg")
    File.write(fake, "#!/bin/bash\ntrap '' TERM\nsleep 300\n")
    File.chmod(0o755, fake)
    ENV["PATH"] = "#{bin}:#{ENV['PATH']}"
    ENV["TOOL_TIMEOUT_S"] = "1"
    r = Tart::Tools::Grep.new(cwd: d).execute(pattern: "hello")
    puts "WEDGE_RETURNED"
    puts "WEDGE_ENVELOPE=#{r.inspect[0, 120]}"
    system("pkill", "-f", "#{bin}/rg")
    FileUtils.rm_rf(d)
    RUBY
    arm=absent
    grep -q 'Canonical shape:' lib/tart/tools/edit.rb && arm=delivered
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$S/probe.rb" 2>&1); ec=$?
    [ "$ec" -eq 0 ] || { echo "FAIL defects: probe ec=$ec"; echo "$out"; exit 1; }
    echo "$out" | grep -E '^(ZB_READ|MIME_ZERO|LEGACY_EDIT|CLI_HINT|OPTPROPS)='
    # KILL not TERM for the bounded observer: at base a TERM's unwind
    # re-blocks INSIDE run_rg's own ensure waitpid2 (the defect's other
    # face) — only KILL bounds the observer deterministically.
    timeout -s KILL 25 env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$S/wedge.rb" >"$S/wedge.out" 2>&1
    wec=$?
    pkill -f 't102wedge-.*/rg' 2>/dev/null || true
    if [ "$wec" -eq 124 ] || [ "$wec" -eq 137 ]; then
      [ "$arm" = absent ] || { echo "FAIL defects: wedge persists at the delivered tree (25s)"; exit 1; }
      echo "WEDGE=blocked-25s (base defect shape confirmed)"
    else
      grep -q 'WEDGE_RETURNED' "$S/wedge.out" || { echo "FAIL defects: wedge child ec=$wec without return"; cat "$S/wedge.out"; exit 1; }
      grep -q 'TOOL_TIMEOUT: grep exceeded 1s' "$S/wedge.out" || { echo "FAIL defects: wedge envelope bytes"; cat "$S/wedge.out"; exit 1; }
      echo "WEDGE=returned"
    fi
    if [ "$arm" = absent ]; then
      echo "$out" | grep -q '^ZB_READ=envelope$' || { echo "FAIL defects: absent ZB_READ"; exit 1; }
      echo "$out" | grep -q '^MIME_ZERO=raise$' || { echo "FAIL defects: absent MIME_ZERO"; exit 1; }
      echo "$out" | grep -q '^LEGACY_EDIT=refusal$' || { echo "FAIL defects: absent LEGACY_EDIT"; exit 1; }
      echo "$out" | grep -q '^CLI_HINT=absent$' || { echo "FAIL defects: absent CLI_HINT"; exit 1; }
      echo "$out" | grep -q '^OPTPROPS=absent$' || { echo "FAIL defects: absent OPTPROPS"; exit 1; }
      echo "DEFECTS_OK arm=absent"
    else
      echo "$out" | grep -q '^ZB_READ=empty$' || { echo "FAIL defects: ZB_READ"; exit 1; }
      echo "$out" | grep -q '^MIME_ZERO=nil$' || { echo "FAIL defects: MIME_ZERO"; exit 1; }
      echo "$out" | grep -q '^LEGACY_EDIT=replaced$' || { echo "FAIL defects: LEGACY_EDIT"; exit 1; }
      echo "$out" | grep -q '^CLI_HINT=present$' || { echo "FAIL defects: CLI_HINT"; exit 1; }
      echo "$out" | grep -q '^OPTPROPS=present$' || { echo "FAIL defects: OPTPROPS"; exit 1; }
      echo "DEFECTS_OK arm=delivered"
    fi
    rm -rf "$S"
  expect:
    exit_code: 0
    stdout_match: DEFECTS_OK
- id: wire
  ac: AC4, AC6
  cwd: repos/tart
  cmd: |-
    # The rig s1 wire battery, two arms. BODY0 (message bytes,
    # sandbox-substituted) byte-held BOTH arms; TOOLS (the request's
    # declared tools array, descriptions included) = the base literal
    # at the absent arm and the ruled post-port literal at the
    # delivered arm (the canonical-shape DESCRIPTION delta and
    # nothing else); the parameters-only digest invariant both arms.
    arm=absent
    grep -q 'Canonical shape:' lib/tart/tools/edit.rb && arm=delivered
    rm -rf tmp/i102-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/i102-wire >/dev/null 2>&1
    ec=$?
    [ "$ec" -eq 0 ] || { echo "FAIL wire: rig ec=$ec"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/i102-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/i102-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    echo "$dig"
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire: parameters digest moved ($decl)"; exit 1; }
    echo "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire: request count"; exit 1; }
    echo "$dig" | grep -q 'BODY=f65e8e305475904ba89802a7dbcd493cfa5bdb32c0b5e252898cacb0083ea4ff$' || { echo "FAIL wire: message-body bytes moved"; exit 1; }
    if [ "$arm" = absent ]; then
      echo "$dig" | grep -q 'TOOLS=7360fd1ec6419b5f9966c3067588314cdd0d29231a78346443a0002923c23707$' || { echo "FAIL wire: absent-arm TOOLS literal"; exit 1; }
      echo "WIRE_OK arm=absent"
    else
      echo "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire: delivered-arm TOOLS literal (the ruled DESCRIPTION delta only)"; exit 1; }
      echo "WIRE_OK arm=delivered"
    fi
    rm -rf tmp/i102-wire
  expect:
    exit_code: 0
    stdout_match: WIRE_OK
- id: session-golden
  ac: AC6
  cwd: repos/tart
  cmd: |-
    # The I47 recorder-format probe, verbatim literals, single-arm
    # tripwire (green at base AND at the lane tree — the port touches
    # no recorder path).
    S=$(mktemp -d /tmp/t102sg.XXXXXX)
    cat > "$S/sg.rb" <<'RUBY'
    require "tart"
    require "tmpdir"
    require "json"
    require "digest"
    FakeMsg = Struct.new(:role, :attrs) do def to_h = attrs end
    VOLATILE = %w[id parentId timestamp parentSession cwd firstKeptEntryId].freeze
    normalize = lambda do |obj|
      case obj
      when Hash then obj.each_with_object({}) { |(k, v), h| h[k] = VOLATILE.include?(k) && !v.nil? ? "<#{k}>" : normalize.call(v) }
      when Array then obj.map { |v| normalize.call(v) }
      else obj
      end
    end
    digest_lines = lambda { |path| Digest::SHA256.hexdigest(File.readlines(path).map { |l| JSON.generate(normalize.call(JSON.parse(l))) }.join("\n")) }
    out = {}
    Dir.mktmpdir do |dir|
      root = File.join(dir, "agent")
      plain = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
      plain.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
      plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
      plain.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
      plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
      rec = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
      rec.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
      rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
      rec.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
      rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
      rec.append_bash_execution(Tart::Agent::Session.bash_execution_message(command: "echo hi", output: "hi", exit_code: 0, cancelled: false, truncated: false, full_output_path: nil))
      rec.append_compaction(summary: "Earlier turns summarized.", first_kept_entry_id: nil, tokens_before: 15, details: "auto")
      forked = Tart::Agent::Session::Recorder.new(cwd: dir, root: root, parent_session: rec.path)
      forked.append_message(FakeMsg.new(:user, {role: "user", content: "after the fork"}))
      out[:plain] = digest_lines.call(plain.path)
      out[:plain_context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(plain.path)))
      out[:plain_roles] = Tart::Agent::Session.context_messages(plain.path).map { |m| m[:role] }.inspect
      out[:primary] = digest_lines.call(rec.path)
      out[:forked] = digest_lines.call(forked.path)
      out[:context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(rec.path)))
      out[:fork_roles] = Tart::Agent::Session.context_messages(forked.path).map { |m| m[:role] }.inspect
    end
    want = {plain: "928183de7736e9ad59237d6eb4bf7eb0215f8933ac1e1c2c4d8cb0e61ca38728", plain_context: "d3c1574f049f9688309656a21d42100e32b0203025f77f8afbed70819cb228ee", plain_roles: "[:user, :assistant, :tool, :assistant]", primary: "cb29e42e1ba9ecc29e28ce3d833e68fbd8f17ddfa2700b02b1b6bd98b24baa29", forked: "3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d", context: "f75f99b4516b3e69f41d847bb5266d7cac897e3fd320190f588d83e26497a029", fork_roles: "[:user, :user]"}
    bad = want.keys.select { |k| out[k] != want[k] }
    abort "session bytes moved: #{bad.inspect}" unless bad.empty?
    puts "SESSION_GOLDEN_OK"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/sg.rb" 2>&1); ec=$?
    echo "$out" | tail -1
    rm -rf "$S"
    [ "$ec" -eq 0 ] || { echo "FAIL session-golden: ec=$ec"; exit 1; }
    echo "$out" | grep -q SESSION_GOLDEN_OK || { echo "FAIL session-golden: sentinel"; exit 1; }
    echo SESSION_GOLDEN_GATE_OK
  expect:
    exit_code: 0
    stdout_match: SESSION_GOLDEN_GATE_OK
- id: stays-intact
  ac: AC3, AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the checkout tree IS the declared base
    # 3e3b8a2). The regression freeze at the lane tree: the frozen
    # sha table byte-exact (the leave-list, the I43/I94/I97 frozen
    # surfaces, every existing test file this iteration declares
    # unedited); the production diff confined to the five declared
    # lib files; the tracked test diff confined to the three new
    # files + the two declared edits; the leakage greps; the
    # CHANGELOG entry.
    base=3e3b8a25c8cafb502b1603ce1310058cfd733b66
    for pair in "lib/tart/tools/registry.rb 68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8" "lib/tart/schemas/subagents.rb 1427735884a234ae15d7b100ef96412cc372c936f72e08af068dc2654199cdb7" "lib/tart/tools/web_fetch.rb 594fa96e899c4723399780d96e1f9b8ae323ee8a41fc8ddb7531276e88094ce5" "lib/tart/tools/web_search.rb 617e2f31e01c4f9f310b2c94afbbc8b2a39c0b89a57be13966c464bdcb21f6c4" "Gemfile edc2e9484e7d769cc109d78d0ebc8e9923c335152c2fe40fc8085c49bd89d86d" "Gemfile.lock 00c1bae4b0ff1eb75bb48c26e9a4f9400f42e7960a43a7a6aabbdbc650e00bfd" "tart.gemspec d6e1dc9218497f9eb5891d4ae73e234e44b02f6bfd1c7c0825d76711bf8f6bd7" "lib/tart/schemas/tools.rb 9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47" "lib/tart/agent/chat.rb b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09" "lib/tart/agent/loop.rb 54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec" "lib/tart/agent/session.rb bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0" "test/schemas_test.rb 01ef5ff0897c6034e401ed96db9645b6ebc0d4768c8c9596d589f456b7848542" "test/golden_parity_test.rb b403e14125cb263e6d325c8588783cf18defbc18172078cf0083598c5672a41a" "test/tools_test.rb d2bcfe9b3267d0e267c8427c1ad0a7a5ab01441713433cffe4df539234af15bc" "test/e2e_session_test.rb b5b5035a0e8c6f4bbd8756b136dbc3ea20bb272fb9d281d679ed2a0a47a8174c" "test/web_search_tool_test.rb 38ec4000d4effd3935918e8eb3d464975c8d1739ce23cec1c060989fae6c443c" "test/web_fetch_tool_test.rb 89cd396a8b893a5c0bf04c74180a9444ce7434192f0223389e7571d6d59b90bc" "test/bash_tool_test.rb b69285d036925c6f66383bf38242894e610ade170af8af9d2d31adca4770e549"; do
      set -- $pair
      sha=$(shasum -a 256 "$1" | cut -d" " -f1)
      [ "$sha" = "$2" ] || { echo "FAIL stays-intact: $1 drifted ($sha)"; exit 1; }
    done
    extra=$(git diff --name-only "$base" -- lib bin | grep -vE '^(lib/tart/tools/read\.rb|lib/tart/tools/support/mime\.rb|lib/tart/tools/grep\.rb|lib/tart/tools/safe_execute\.rb|lib/tart/tools/edit\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: production diff beyond the five declared files:"; echo "$extra"; exit 1; }
    extra=$(git diff --name-only "$base" -- test | grep -vE '^(test/mime_guard_test\.rb|test/grep_deadline_test\.rb|test/null_compaction_test\.rb|test/safe_execute_binding_test\.rb|test/edit_fold_test\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: test diff beyond the five declared files:"; echo "$extra"; exit 1; }
    leak=$(grep -rnw graph lib test Gemfile Gemfile.lock tart.gemspec CHANGELOG.md 2>/dev/null | grep -v 'lib/tart/render/edit_block.rb:344' || true)
    [ -z "$leak" ] || { echo "FAIL stays-intact: graph leakage:"; echo "$leak"; exit 1; }
    grep -rnq sqlite3 lib test Gemfile Gemfile.lock tart.gemspec 2>/dev/null && { echo "FAIL stays-intact: sqlite3 leakage"; exit 1; }
    grep -rn "kb:src" lib test Gemfile Gemfile.lock tart.gemspec CHANGELOG.md 2>/dev/null && { echo "FAIL stays-intact: kb:src leakage"; exit 1; }
    if grep -q 'Canonical shape:' lib/tart/tools/edit.rb; then
      head -3 CHANGELOG.md | grep -q '^## Unreleased$' || { echo "FAIL stays-intact: no fresh Unreleased section"; exit 1; }
      grep -q 'TOOL_TIMEOUT_S' CHANGELOG.md || { echo "FAIL stays-intact: Unreleased does not describe the port"; exit 1; }
      grep -qnw graph CHANGELOG.md && { echo "FAIL stays-intact: graph mention in CHANGELOG"; exit 1; }
    fi
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
- id: scope
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: the standing Gemfile.lock heal class).
    # Lane branch: every porcelain path inside the frozen touch set
    # (the Gemfile.lock exemption is OFF lane branches except the
    # itemized I85/I86 bundler heal class). The lane glob is
    # SUFFIX-TOLERANT (the I96 verdict lesson). case/esac as a
    # STATEMENT only — never inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*kb-upstream-port*)
        allow='^(lib/tart/tools/read\.rb|lib/tart/tools/support/mime\.rb|lib/tart/tools/grep\.rb|lib/tart/tools/safe_execute\.rb|lib/tart/tools/edit\.rb|test/mime_guard_test\.rb|test/grep_deadline_test\.rb|test/null_compaction_test\.rb|test/safe_execute_binding_test\.rb|test/edit_fold_test\.rb|CHANGELOG\.md)$' ;;
      *)
        allow='^(Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

## Builder Prompt

### core

## The task in one paragraph

Port the knowledge-builder fork's general tool-calling robustness work onto tart's main, CONTENT-LEVEL (plan `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` ENTRY 1; iteration `kb-upstream-port`): fewer failed tool calls, no crashed/wedged calls, better refusal pedagogy. Five production files: `read.rb` returns empty content (never an error envelope) on a zero-byte file; `support/mime.rb` is nil-tolerant (`File.binread` nil on 0 bytes); `grep.rb` gains the rg deadline watchdog (pgroup spawn, `TOOL_TIMEOUT_S`, time-based TERM→KILL escalation, bounded reaps, the `ToolTimeout` teaching refusal — no wedged sessions); `safe_execute.rb` gains the `ToolTimeout` verbatim `{error:}` belt arm, the CLI-flag hint on unknown-keyword validation errors, and the OWNER-RULED null-optional compaction (`param: null` ≡ omitted key on a DECLARED OPTIONAL — intentional behavior change on the I43 seam: fewer failed tool calls is the better experience) plus the schema-derived `optional_properties`; `edit.rb` accepts the legacy single-edit shape under BOTH key spellings and declares its canonical shape in DESCRIPTION. The graph tool and everything it dragged in STAYS in KB (leave-list frozen). Source of truth: the KB diff `229a986..1ddf091` at the READ-ONLY reference checkout — port hunks verbatim in code, never merge/cherry-pick.

## Where you work

- Repo: repos/tart — the provisioned lane worktree at base **`3e3b8a25c8cafb502b1603ce1310058cfd733b66`** (main; NO PUSH — the owner lands the PR). Lane branch `lane/I102-kb-upstream-port-core`; integration branch `project/kb-upstream-port` (already recorded in space.yaml).
- NEVER commit or stage — lane work stays uncommitted in the worktree.
- Scratch + report under `build/I102-kb-upstream-port-core/` (scratch/**, report.md). Copy `/tmp/t102-defects.rb`, `/tmp/t102-wedge-child.rb`, and `/tmp/t102-session-golden.rb` into scratch as your defect/battery references.
- The KB reference checkout (READ-ONLY, never edit, never merge, never cherry-pick): `/Users/eric/architect/spaces/20261110-knowledge-builder/repos/tart` @ `1ddf091` on branch `project/knowledge-builder`. The port source is the diff `229a986..1ddf091` (fork point `229a986` = an ancestor of our main; our base's five bring-list lib files are MEASURED byte-identical to the fork point — a clean content apply).

## Read first (grounds, in order)

1. The iteration file `architecture/I102-kb-upstream-port.md` Grounds + Specification — the bring/leave lists measured hunk-by-hunk, the tart seam anatomy with line cites, the frozen sha table (diff-check shas out of the arch file, never re-type them), decisions D1–D9 and laws L1–L5 (each binding, with its reason).
2. The KB diff itself: `git -C /Users/eric/architect/spaces/20261110-knowledge-builder/repos/tart diff 229a986..1ddf091 -- lib/tart/tools/read.rb lib/tart/tools/support/mime.rb lib/tart/tools/grep.rb lib/tart/tools/safe_execute.rb lib/tart/tools/edit.rb` plus the five test files (`test/mime_guard_test.rb`, `test/grep_deadline_test.rb`, `test/null_compaction_test.rb`, `test/safe_execute_binding_test.rb`, `test/edit_fold_test.rb`). The bring-list is the non-graph subset of KB I11 S5, I11.5, I15 S3, I17 S1/S2 — READ the hunks you are porting; the constants arrive as-shipped (120 / 2 / 5).
3. tart at base: `lib/tart/tools/safe_execute.rb:147-172` (`#call` — transform_keys → I97 translate → validate/execute; the I43 consult order and the I96 belt bytes live here, FROZEN), `lib/tart/tools/grep.rb:101-136` (`run_rg` — the bare spawn/unbounded waits you replace), `lib/tart/tools/read.rb:87-96` (the zero-byte path), `lib/tart/tools/support/mime.rb` (the sniff + the pre-existing `png?` buffer-less call at :16 — stays as-is, loudly noted), `lib/tart/tools/edit.rb:96-127` (`normalize_arguments` — the symbol-only legacy fold at :123 you widen).
4. Prior law: `architecture/I97-schema-seam-parity.md` (the translation/bijection your compaction step precedes), `architecture/I96-tool-arg-crash.md` (the belt vocabulary and the camel-spelling refusal bytes pre-translation — your rescue arm slots AFTER the CancelledError re-raise, BEFORE the ArgumentError arm), `architecture/I94-issue-fixes.md` (the class+site error envelope class), `architecture/I43-dry-rb-boundaries.md` (the derived contracts' `.maybe` typing that already makes nil contract-valid for optionals — your change is the seam POSITION, D2), `architecture/I98-orphan-result-persistence.md` (the rescue-order law: cancellation always propagates first).

## The measured defects (RED at base — re-run them yourself)

From the repo root (PATH contract below): `env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib /tmp/t102-defects.rb` — at base prints the zero-byte read ERROR ENVELOPE (mime NoMethodError through the I94 class+site shape), `Mime.detect_from_file(<zero-byte>)` RAISES, the edit legacy string-key shape REFUSES (`Validation failed for tool "edit": - edits: is missing`), the unknown-keyword `"-i"` wrapper has NO hint line, `optional_properties` is absent. The wedge: `/tmp/t102-wedge-child.rb` (a TERM-IGNORING fake rg) — at base the grep call blocks UNBOUNDEDLY (bounded observer kills it at 25 s). The delivered tree must print the cures: zero-byte read = `""` content, mime = nil, legacy edit EXECUTES, the wrapper gains EXACTLY ONE teaching line, `optional_properties` present, and the stuck rg dies at its deadline with `TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=… path=… glob=-). Narrow the search: a smaller path, a tighter glob, or a more specific pattern.` The defects gate body in the acceptance fence embeds this exact probe vocabulary — extract it from the fence and run it.

## The laws (frozen — L1–L5 of the Specification; the arch file is authoritative)

- **L1 read/mime zero-byte law.** `Read#execute` on a zero-byte file returns `""` (a String, never a Hash envelope) with the KB guard's truncation-details shape; normal files byte-identical to base. `detect_supported_image_mime_type(nil)` → nil; `detect_from_file` on zero-byte → nil; every existing image-format sniff unchanged (the `png?` buffer-less defect stays as-is, loudly noted in the adapted test — sniffs jpeg/gif/webp/bmp only).
- **L2 the rg deadline law.** rg spawns `in: :close, pgroup: true`; the watchdog enforces `tool_timeout_seconds` (`DEFAULT_TIMEOUT_SECONDS = 120`; `TOOL_TIMEOUT_S` positive-integer at call time, absent/non-numeric/non-positive → 120); at the deadline the whole process GROUP is TERMed, then after `KILL_GRACE_SECONDS = 2` probed and KILLed if alive (TIME-based — a TERM-ignoring target must not wedge); pipe write-ends closed so blocked reads EOF; every wait bounded (`REAP_BUDGET_SECONDS = 5`: WNOHANG reap then `Process.detach`; err-drainer join ≤ budget then kill; the watchdog retired/joined/killed on both paths); a timed-out call raises `ToolTimeout` whose message is EXACTLY the teaching refusal above (absent glob renders `-`); normal greps byte-identical to base with the watchdog retiring quietly.
- **L3 the safe_execute additions.** (a) `class ToolTimeout < StandardError` (module-level; the raised message IS the complete teaching refusal — rendered VERBATIM, no class prefix, no site) + the belt arm `rescue ToolTimeout => e; {error: e.message}` AFTER the CancelledError re-raise, BEFORE the byte-exact ArgumentError arm; (b) `CLI_FLAG_HINT` appended to the unknown-keyword validation wrapper ONLY when a scanned key starts with `-` (text only; no flag key is accepted anywhere) — the frozen line, verbatim: "CLI-style flag; tools take named parameters — e.g. `ignoreCase` for case-insensitive search"; (c) `optional_properties` (declared minus required, both spellings, memoized) + `compact_null_optionals` as the FIRST step of `call` (value-nil ∧ declared-optional → dropped; required nils keep their refusals byte-exact; off-schema keys — nil ones included — pass through untouched). The I43 consult order, the I96 belt bytes, the I97 translation/bijection, `call`'s signature, and every existing rescue arm are byte-intact.
- **L4 the edit fold law.** `normalize_arguments` folds the legacy top-level `oldText`/`newText` pair under BOTH key spellings into a one-element `edits[]` equivalent, consuming all four spellings; every existing shape and the folded-path recovery byte-identical. The DESCRIPTION constant becomes the KB canonical-shape text, bytes verbatim (508 chars).
- **L5 unchanged surfaces.** No PARAMETERS_SCHEMA changes anywhere; registry/TOOLS, schemas/subagents TOOLS_UNIVERSE, web_fetch, web_search, Gemfile, Gemfile.lock, tart.gemspec byte-intact (the sha table); the I43/I94/I97 frozen surfaces byte-intact; zero `graph`/`sqlite3`/`kb:src` words beyond the ONE pre-existing `lib/tart/render/edit_block.rb:344` comment; no new runtime deps; no new threads outside grep's per-call watchdog/reader threads (die with the call); no new env keys beyond the READ-ONLY `TOOL_TIMEOUT_S`.

## Deliverables

1. Production edits in EXACTLY five lib files: `read.rb`, `support/mime.rb`, `grep.rb`, `safe_execute.rb`, `edit.rb` (no new lib files).
2. NEW `test/mime_guard_test.rb` — EXACTLY 6 pins; NEW `test/grep_deadline_test.rb` — EXACTLY 7 pins; NEW `test/null_compaction_test.rb` — EXACTLY 13 pins. Adapted per D6: KB tests 1:1 in count and assertion intent, comment cites re-anchored to this tree (`I102 (KB Ixx)` form), the null-battery's graph note and any KB-only context DROPPED, every literal assertion byte-faithful.
3. EDIT `test/safe_execute_binding_test.rb` — +EXACTLY 1 pin (the CLI-flag hint line, verbatim bytes + dash-only scoping; 7→8 runs); EDIT `test/edit_fold_test.rb` — +EXACTLY 2 pins (legacy fold under wire string keys — executes — and under symbol keys — consumed, never forwarded; 13→15 runs). NO other test file touched.
4. EDIT `CHANGELOG.md` — a FRESH `## Unreleased` section at the top (D7): the port in the file's existing voice (zero-byte read fix, grep deadline + `TOOL_TIMEOUT_S`, the teaching refusal, the CLI-flag hint, the null-optional compaction WITH the owner ruling's shape `param: null` ≡ omitted for optional parameters, edit legacy-shape + canonical description). NO graph mention, NO KB-space terminology. No version bump.
5. `build/I102-kb-upstream-port-core/{scratch/**, report.md}` — the report carries: the diffstat vs base; each new/edited test file's standalone output; the full-suite tail under the PATH contract; the two-arm defect/wedge probe outputs; the wire-battery outputs (BODY0/TOOLS digests, SESSION_GOLDEN_OK, the parameters digest); the stays-intact sha table (diff-checked); the CHANGELOG diff; the PHASE 0 record; itemized deviations.

## Constraints

- MUST NOT TOUCH (byte-frozen, the stays-intact sha table in the arch file): `lib/tart/tools/registry.rb`, `lib/tart/schemas/subagents.rb`, `lib/tart/tools/web_fetch.rb`, `lib/tart/tools/web_search.rb`, `Gemfile`, `Gemfile.lock`, `tart.gemspec`, `lib/tart/schemas/tools.rb`, `lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`, `lib/tart/agent/session.rb`, and EVERY test file except the three new + two declared edits (the scope gate is suffix-tolerant on the lane branch).
- OUT OF SCOPE: any graph/sqlite3/corpus-URN bring (the frozen leave-list); the `png?` buffer-less fix; the grep `unless exit_ok` non-zero-exit wart; the e2e child-PATH hermeticity; KB's CHANGELOG text; any render/wake/subagent surface; version bumps.
- **THE PATH CONTRACT (D8 — every suite-bearing run):** `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` then `env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test`. The Nov-19 mise rg shim deterministically reds e2e's hermetic child in shims-first shells; the tree is green under the contract. `BUNDLE_GEMFILE` leaks from the driving shell — keep the `env -u` prefix everywhere bundler runs.
- **THE ORDER-FLAKE (D9 — do NOT chase it):** minitest 6 shuffles CLASS order per seed, and base carries one measured order-dependent flake OUTSIDE your touch set — `test/session_succession_test.rb`'s teardown never nils the process-global `Subagents.current_manager`, so a shuffle running it before `models_listing_test` errors exactly its 2 `in_surface` tests (`NoMethodError: undefined method 'async'`). If YOUR suite run reds with EXACTLY that class (nothing else), re-run on a fresh shuffle and move on — it is the adjudicated base defect, owner-routed, and the suite gate retries it the same way. ANY other red is yours.
- House bar: `rake test` under the PATH contract — exactly **1650 runs / 0F / 0E / exactly 5S** at the lane tree (1621 + your 29 declared pins). Standalone: `bundle exec ruby -Itest test/<file>.rb` — mime_guard 6, grep_deadline 7, null_compaction 13, safe_execute_binding 8 runs, edit_fold 15 runs, all 0F/0E/0S; schemas_test 17/142 and golden_parity 10/89 byte-held (run them).
- Wire battery: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/i102-wire` — BODY0 `f65e8e30…a4ff` BYTE-HELD; the tools-declaration digest moves EXACTLY `7360fd1e…3707` → `af3bf2d7…49a15` (the ruled canonical-shape DESCRIPTION delta and NOTHING else — D4); the parameters-only digest `d4cc39c6…7b30` invariant; the session-golden probe prints `SESSION_GOLDEN_OK` with the I47 literals unedited (copy `/tmp/t102-session-golden.rb`).
- /bin/sh discipline in any scratch script: no set -e, sentinel echo, mktemp-only scratch (`/tmp/t102*`), never nohup, NO case inside `$( )`.
- Itemize-and-defend: ANY deviation from the frozen letters above is declared in PHASE 0 with its reason BEFORE you build, or in the report if discovered mid-build.

## PHASE 0 (declare before you build)

Read decisions D1–D9 and laws L1–L5. Declare any disagreement, ambiguity, or unreachable letter NOW (with file:line evidence) — especially: D2's seam position (compaction as `call`'s FIRST argument step; the golden enumeration — NO existing golden pins an explicit-nil refusal through the call seam; `schemas_test`'s `edits: nil` REQUIRED-param pin is enumerated and byte-held), D3's constants and TIME-based escalation, D4's wire reconciliation (BODY0 held, TOOLS moves exactly the ruled delta), D5's both-halves zero-byte fix, D6's adaptation rules, D7's CHANGELOG voice. Zero declarations = you assert every letter is buildable as written.

**Builder Report.** When done, write `build/I102-kb-upstream-port-core/report.md` with: the diffstat, the standalone pin literals, the full-suite tail under the PATH contract (note any D9-class retry), the two-arm probe outputs, the wire-battery digests, the sha table, the CHANGELOG diff, the PHASE 0 record, itemized deviations, and a final STATUS line (`COMPLETE` / `COMPLETE_WITH_CONCERNS` / `BLOCKED`). Do not commit.

## Builder Report

### core

# I102 kb-upstream-port — lane `core` builder report (raw results)

Worktree: `build/I102-kb-upstream-port-core/wt`, branch `lane/I102-kb-upstream-port-core`, base `3e3b8a25c8cafb502b1603ce1310058cfd733b66`. **No commits, no staging, no git write commands** (final porcelain = exactly the 11 touch-set paths; see §9). Reference checkout read-only: `/Users/eric/architect/spaces/20261110-knowledge-builder/repos/tart` @ `1ddf091`; port applied content-level from `git diff 229a986..1ddf091`; nothing merged or cherry-picked. The standing Gemfile.lock self-checksum heal **did not fire** in any bundler run this session (porcelain monitored after every `bundle exec`).

## 0. PHASE 0 record

Declared before any code was written (full text in the builder transcript); summary with evidence:

1. **No spec-vs-reality conflict with L1–L5 / D1–D9.** Verified before building: all five bring-list files at base byte-identical to fork point `229a986` (diff-measured, zero lines each); KB hunks read hunk-by-hunk; belt rescue order at `safe_execute.rb` (CancelledError re-raise → StandardError) admits the ToolTimeout arm exactly between them; `Schemas::Tools.validate` returns nil on success (`lib/tart/schemas/tools.rb:161-175`) so the pure unknown-keyword class reaches the belt wrapper; edit_fold carries exactly 13 pins, binding exactly 7 at base; the 18-file frozen sha table and the leakage greps green at base (extracted gate bodies, absent arms run at base BEFORE the port — see §4).
2. **`contact_supervisor.rb` differs base-vs-fork-point** (our tree carries I100's `raise ArgumentError, reply["error"]` block, absent at `229a986`; base lines 158-165). The adapted null-battery's contact_supervisor pin rides the no-channel belt path, which the delta does not touch (delta read in full). No adaptation made; pin green.
3. **Wire BODY digest is run-location-sensitive** (discovered during absent-arm verification, before building): the rig's captured request record embeds the run cwd's ABSOLUTE sandbox prefix; the gate's gsub rewrites only the relative tail `tmp/i102-wire/run-1/sandbox` → `<SBX>`. Measured at base: at the space checkout `repos/tart` BODY0 = `f65e8e30…a4ff` and TOOLS = `7360fd1e…3707` byte-exact (the frozen literals); the same base tree at the lane worktree computes BODY `b2a6bad7…a710` with TOOLS still `7360fd1e…3707`. Gate bodies declare `cwd: repos/tart`, so the literals hold under `architect gate`.
4. **Sanctioned comment adaptations** (D1/D6): KB iteration tags `I17 S1/S2`, `I11.5`, `I11 S5`, `I15 S3` → `I102 (KB Ixx)` form; KB mime-guard comment's sha cite `91887e9` re-anchored to "this tree's base (3e3b8a2) and at the KB lane head (1ddf091)"; the null-battery's graph note and the safe_execute `#call` graph/node_set carve-out sentence DROPPED (mandated; also required by the leakage gate `grep -rnw graph …`).
5. **Suite wall is load-sensitive in this environment** (~261–600 s+ observed across windows; two contended windows exceeded 900/1800 s and were killed by MY bash timeouts — details §6).

Mid-build discovery (see §7 item 1 for the full proof): **the wire gate's delivered-arm BODY pin is mutually exclusive with its delivered-arm TOOLS pin as implemented.** Both supervisor updates were sent (`progress_update` ×2).

## 1. Diffstat vs base `3e3b8a2` (tracked) + untracked

```
 CHANGELOG.md                      | 16 +++++++
 lib/tart/tools/edit.rb            | 20 ++++++---
 lib/tart/tools/grep.rb            | 95 +++++++++++++++++++++++++++++++++++++--
 lib/tart/tools/read.rb            |  9 ++++
 lib/tart/tools/safe_execute.rb    | 64 +++++++++++++++++++++++++-
 lib/tart/tools/support/mime.rb    |  8 ++++
 test/edit_fold_test.rb            | 27 +++++++++++
 test/safe_execute_binding_test.rb | 18 ++++++++
 8 files changed, 247 insertions(+), 10 deletions(-)
Untracked (new): test/grep_deadline_test.rb, test/mime_guard_test.rb, test/null_compaction_test.rb
```

Per-file line deltas match the KB bring-list exactly (read +9, mime +8, grep 95, edit 20, binding +18, edit_fold +27); safe_execute is KB's 67 minus the 3 dropped graph carve-out comment lines (the mandated D6 drop). New-file line counts vs KB head: mime_guard 71 vs 70 (+1 re-anchored NOTE comment), grep_deadline 131 vs 131, null_compaction 207 vs 209 (−2 dropped graph note). Diffs of all three vs KB show ONLY the sanctioned comment adaptations — every assertion byte-faithful.

## 2. Standalone test outputs (PATH contract, `bundle exec ruby -Itest`)

```
mime_guard_test           6 runs,  11 assertions, 0 failures, 0 errors, 0 skips
grep_deadline_test        7 runs,  22 assertions, 0 failures, 0 errors, 0 skips
null_compaction_test     13 runs,  37 assertions, 0 failures, 0 errors, 0 skips
safe_execute_binding_test 8 runs,  85 assertions, 0 failures, 0 errors, 0 skips   (7→8)
edit_fold_test           15 runs,  34 assertions, 0 failures, 0 errors, 0 skips   (13→15)
schemas_test             17 runs, 142 assertions, 0 failures, 0 errors, 0 skips   (byte-held)
golden_parity_test       10 runs,  89 assertions, 0 failures, 0 errors, 0 skips   (byte-held)
e2e_session_test          4 runs,  90 assertions, 0 failures, 0 errors, 0 skips   (PATH contract)
```

(The arch's base literal for e2e reads "4/75"; this session measures 90 assertions — the same standing timing-dependent assertion-variance class the Grounds record for the full suite (11742–11747). Runs/F/E/S exact.)

## 3. Full suite under the PATH contract (D8)

```
P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test
```

- Base (absent arm, pre-port): **1621 runs, 11747 assertions, 0 failures, 0 errors, 5 skips** — green attempt 1 (scratch/suite-base-green.log).
- Lane tree (delivered): **1650 runs, 11890 assertions, 0 failures, 0 errors, 5 skips** — green attempt 1, wall 261 s, verbose (scratch/suite-delivered-verbose-green.log). Growth = exactly the 29 declared pins (6+7+13+1+2). Exactly 5 skips both arms. **No D9 order-flake hit; no retry needed in any green run** (never red at all this session).
- Stall observation (environmental, NOT a tree defect): one delivered-tree suite run was killed by my observer at 1200 s with the tree otherwise identical (scratch/suite-delivered-stalled.log), and two PRE-PORT base runs likewise exceeded 900 s/1800 s observers before any lane code existed; the same tree then ran green in 261–600 s windows. Machine load avg 3.6–4.2 (shared space). No red ever produced; the D9 retry law was never needed.

## 4. Two-arm defect/wedge probes (gate bodies extracted verbatim from the arch fence, run at cwd = tree)

Absent arm (base, pre-port):
```
ZB_READ=envelope
MIME_ZERO=raise
LEGACY_EDIT=refusal
CLI_HINT=absent
OPTPROPS=absent
WEDGE=blocked-25s (base defect shape confirmed)
DEFECTS_OK arm=absent
```
(the bounded observer's KILL of the wedged probe at 25 s is the gate's designed behavior at base)

Delivered arm (lane tree):
```
ZB_READ=empty
MIME_ZERO=nil
LEGACY_EDIT=replaced
CLI_HINT=present
OPTPROPS=present
WEDGE=returned
DEFECTS_OK arm=delivered
```

Standalone wedge envelope bytes (TERM-ignoring fake rg, `TOOL_TIMEOUT_S=1`, direct `execute`):
```
WEDGE_RETURNED
WEDGE_ENVELOPE={error: "TOOL_TIMEOUT: grep exceeded 1s and was killed (pattern=hello path=/var/folders/…/t102wedge-… glob=…
```
(The gate internally greps the full envelope and passes on `TOOL_TIMEOUT: grep exceeded 1s`; the message continues `). Narrow the search: a smaller path, a tighter glob, or a more specific pattern.` — the grep_deadline pin asserts those exact bytes.)

Other gates, both arms:
```
pins absent   7/75, 13/29          → PINS_OK arm=absent
pins delivered 8/85, 15/34, 6/11, 7/22, 13/37 → PINS_OK arm=delivered
session-golden (both arms): SESSION_GOLDEN_OK / SESSION_GOLDEN_GATE_OK (I47 literals unedited)
stays-intact: STAYS_INTACT_OK (18-file sha table diff-checked byte-exact; production diff confined to the five lib files; test diff confined to the five declared files; leakage greps clean; fresh Unreleased section present)
scope: SCOPE_OK branch=lane/I102-kb-upstream-port-core (porcelain = exactly the 11 touch-set paths)
```

## 5. Wire battery + parameters digest + session golden

Absent arm at the canonical cwd (`repos/tart` space checkout, base tree; tmp/ gitignored, removed after; porcelain verified 0 lines):
```
BODY=f65e8e305475904ba89802a7dbcd493cfa5bdb32c0b5e252898cacb0083ea4ff
NBODY=1
TOOLS=7360fd1ec6419b5f9966c3067588314cdd0d29231a78346443a0002923c23707
```
Delivered arm (lane worktree):
```
BODY=4f8f0fc5ebaa2b475b8eb74eeb95332b037cbba9ec8fbbafe0bbc453d7c29525   (see §7 item 1)
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15  ← the ruled literal, EXACT
```
Parameters-only digest (in-suite invariant, delivered tree):
```
PARAMS_DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30   (invariant, matches)
```
D4's substance proven by record-level forensics (scratch/wire_record_proof.rb, absent record captured at the checkout, delivered record at the worktree, both location-normalized):
```
C1 messages held:        true  (absent=dbc9f0395c37 delivered=dbc9f0395c37)
C2 swapped==delivered:   true  (swap=2f42b16421f6 delivered=2f42b16421f6)  — the ONLY mover is edit's description
C2b absent != swapped:   true  (absent=59819dad1a20)
tools digests: absent=7360fd1ec641 swapped=af3bf2d76ab2 delivered=af3bf2d76ab2 (absent==frozen old, delivered==frozen new)
C4b whole-record checkout digest == frozen BODY0 f65e8e30…: true
DELIVERED_BODY_AT_CHECKOUT (absent record + the single description swap, checkout cwd):
  25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
```
Session-golden probe: `SESSION_GOLDEN_OK` with the I47 literals unedited (probe copied to scratch/t102-session-golden.rb).

## 6. Stays-intact sha table (diff-checked against the arch fence by the gate; prefixes shown)

```
68e8f4fcd1f593f8… lib/tart/tools/registry.rb      1427735884a234ae… lib/tart/schemas/subagents.rb
594fa96e899c4723… lib/tart/tools/web_fetch.rb     617e2f31e01c4f9f… lib/tart/tools/web_search.rb
edc2e9484e7d769c… Gemfile                          00c1bae4b0ff1eb7… Gemfile.lock
d6e1dc9218497f9e… tart.gemspec                     9102b439887a4271… lib/tart/schemas/tools.rb
b251f05da5c18ff7… lib/tart/agent/chat.rb          54bb06cdcbf6e1a1… lib/tart/agent/loop.rb
bb2c4b71a097d8bf… lib/tart/agent/session.rb       01ef5ff0897c6034… test/schemas_test.rb
b403e14125cb263e… test/golden_parity_test.rb      d2bcfe9b3267d0e2… test/tools_test.rb
b5b5035a0e8c6f4b… test/e2e_session_test.rb        38ec4000d4effd39… test/web_search_tool_test.rb
89cd396a8b893a5c… test/web_fetch_tool_test.rb     b69285d036925c6f… test/bash_tool_test.rb
```
Deliverable-side (post-port) whole-file shas: read.rb `e4c817643e319c88…`, grep.rb `5724a6d605d70c48…`, edit.rb `31350a891995468c…`, safe_execute.rb `1bbeba35c863f882…`, mime.rb `61f0d129b084e55d…`, CHANGELOG.md `da21a0c815a8854b…`, mime_guard `b913236d1c595649…`, grep_deadline `332c3835649d3129…`, null_compaction `c6672e1b7f0c729b…`, binding `9cd2569cd72f8ca6…`, edit_fold `ae31889177260df2…`.

Leakage greps (delivered tree):
```
grep -rnw graph lib test Gemfile Gemfile.lock tart.gemspec CHANGELOG.md
  → lib/tart/render/edit_block.rb:344:  # infinite (nil here) until a path hits an edit-graph edge.   (the ONE pre-existing line)
grep -rn sqlite3 … → zero   |   grep -rn "kb:src" … → zero
```

## 7. Itemized deviations / discoveries

1. **Wire gate delivered-arm BODY pin unreachable as implemented (gate defect, architect-routed — arch file untouched).** The gate's BODY digest hashes the WHOLE request record; `body.tools` is inside it (C4b proves the frozen BODY0 is that whole-record digest). Under the ruled DESCRIPTION port, tools move `7360fd1e…` → `af3bf2d7…` (delivered-arm TOOLS matches the ruled literal EXACTLY), so the whole-record digest MUST move — measured `b2a6bad7` → `4f8f0fc5` at the fixed worktree location, and derivable `f65e8e30` → `25b2d9e9…` at the canonical checkout location. Therefore the delivered arm's two pins (`BODY=f65e8e30…` AND `TOOLS=af3bf2d7…`) are mutually exclusive for ANY tree that lands the ruled port. D4's substance is fully satisfied and pinned by §5's forensics: messages byte-held (C1), the one and only mover is the ruled description (C2), TOOLS exact. Corrective shape for the architect: pin the delivered-arm BODY as `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced` (whole-record, checkout cwd) or re-implement b() over `body["messages"]` only.
2. **BODY is also run-location-sensitive** (§0 item 3): gate literals hold at `cwd: repos/tart` (the declared gate cwd); at other checkout paths the digest differs by the embedded absolute prefix. No spec letter changes.
3. **Suite wall variance** (§3): stalls observed twice at BASE (pre-port) and once at the delivered tree under my observer timeouts; greens at 261 s / <600 s. The D9 budget (≤4 attempts, 1800 s gate timeout) accommodates greens but a contended window can exhaust a single observer. Reported for judge awareness; no tree defect implicated (the stall class predates the port).
4. **Comment-tag spelling in one grep.rb line**: `# TOOL_TIMEOUT_S (I102, KB I17 S1) read at call time…` keeps the KB line's parenthetical shape with the re-anchored tag inside it (vs the inline `I102 (KB I17 S2) — …` form used elsewhere). Within D1's latitude; noted for exactness.
5. **`fake_search_http` unused helper kept**: the KB null-battery carries an unused `def fake_search_http` (returns `FakeSearchHttp.new`); D6's adaptation list is exhaustive and does not include dropping it, so it ports verbatim.
6. **e2e assertion-count variance**: 90 vs the Grounds' 75 (§2) — the standing timing-dependent assertion-variance class; runs/F/E/S exact.
7. No other deviations: every law letter L1–L5 landed as written; constants 120/2/5 as-shipped; DESCRIPTION byte-verbatim (508 chars, `Canonical shape:` sentinel present); refusal bytes verbatim; belt arm ordered after CancelledError re-raise, before the ArgumentError arm; compaction is `call`'s FIRST argument step; both key spellings fold; no new lib files, no new deps, no new env keys beyond read-only `TOOL_TIMEOUT_S`; Gemfile.lock heal never fired; **no commits/staging anywhere**.

## 8. CHANGELOG diff

See `git diff 3e3b8a2 -- CHANGELOG.md` (16 added lines, verbatim in the worktree): fresh `## Unreleased` with `### Fixed` (zero-byte read/mime nil guard; rg deadline watchdog with `TOOL_TIMEOUT_S`, time-based TERM→grace→probe→KILL, bounded waits, the teaching refusal; edit legacy single-edit shape under both key spellings + the canonical-shape description) and `### Added` (the CLI-flag teaching line, dash-only; `param: null` ≡ omitted for optional parameters via schema-derived `optional_properties`, with the owner ruling recorded). No graph mention, no KB-space terminology, no version bump; passes the gate's greps (`^## Unreleased$` in head -3, `TOOL_TIMEOUT_S` present, zero `graph` words).

## 9. Final state

`git status --porcelain` = exactly: `M CHANGELOG.md`, `M lib/tart/tools/edit.rb`, `M lib/tart/tools/grep.rb`, `M lib/tart/tools/read.rb`, `M lib/tart/tools/safe_execute.rb`, `M lib/tart/tools/support/mime.rb`, `M test/edit_fold_test.rb`, `M test/safe_execute_binding_test.rb`, `?? test/grep_deadline_test.rb`, `?? test/mime_guard_test.rb`, `?? test/null_compaction_test.rb`. `git log 3e3b8a2..` is empty (no commits made).

STATUS: COMPLETE_WITH_CONCERNS (concerns are §7 items 1–3: the wire gate's delivered-arm BODY pin is mutually exclusive with its TOOLS pin as implemented — gate defect, architect-routed, with the exact corrective literal supplied; BODY's run-location sensitivity; suite wall variance under machine load. The port itself satisfies every frozen letter, and all deliverable-side gates pass at the lane tree.)

## Verdict

### judge (fresh session, 2026-11-20)

**Mechanical post-flight (by command).** `architect verify kb-upstream-port` 4/4 PASS (frozen sections untouched; no builder commits; scratch report present; in-bounds). Freeze diff `140c6d7..HEAD` on `architecture/I102-kb-upstream-port.md` = ONE hunk starting L515 (Builder Prompt/Builder Report appends only — Grounds/Specification/AC byte-untouched). `git -C build/I102-kb-upstream-port-core/wt log 3e3b8a2..` EMPTY. Evidence transcribed `69c98e16` (171 lines; STATUS `COMPLETE_WITH_CONCERNS`). Lane porcelain = exactly the 11 touch-set paths; diffstat matches the report §1.

**Gates, judge-run both arms (transcripts, not prose).** Cold at the integration repo (base, absent arm): **7/7 PASS** — suite `1621 runs / 0F / 0E / 5S` SUITE_OK attempt=1 (no D9 NOTE fired at judge time); pins absent 7/75 + 13/29; defects absent RUNS the defect shapes (`ZB_READ=envelope`, `MIME_ZERO=raise`, `LEGACY_EDIT=refusal`, `CLI_HINT=absent`, `OPTPROPS=absent`, `WEDGE=blocked-25s`); wire absent `BODY=f65e8e30…a4ff` / `NBODY=1` / `TOOLS=7360fd1e…3707`; session-golden, stays-intact, scope PASS. At the lane worktree (delivered arm): **6/7 PASS** — suite `1650 runs / 0F / 0E / 5S` attempt=1 (growth exactly the 29 declared pins); pins delivered 8/85, 15/34, 6/11, 7/22, 13/37 all 0F/0E/0S; defects delivered every cure incl. `WEDGE=returned`; session-golden, stays-intact, scope PASS; **wire FAIL — adjudicated below (gate-authoring defect, not a lane defect)**. Judge-run standalones at the delivered tree: `schemas_test` 17/142 exact; `e2e_session_test` 4 runs 0F/0E (90 assertions — the standing variance class; the digest's never-pin-assertion-counts law; runs/F/E/S exact). The Gemfile.lock heal never fired in any judge run (porcelain verified after).

**THE WIRE GATE'S DELIVERED-ARM BODY PIN — INVALID-as-written (reproduced first-hand).** The gate's BODY digest hashes the WHOLE request record; `body.tools` is inside it, so a tree that moves TOOLS (`7360fd1e…`→`af3bf2d7…`, the RULED D4 delta) CANNOT hold `BODY=f65e8e30…` — the delivered arm's two pins are mutually exclusive for any compliant tree. Judge reproduced at the gate's declared `cwd: repos/tart` (five lane lib files overlaid on the base checkout; checkout restored byte-identical after, porcelain empty): **`BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`, `TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15` EXACT** (the builder's corrective literal confirmed to the byte); at the worktree cwd BODY reads `4f8f0fc5…` (run-location artifact — the standing canonical-path law). D4's SUBSTANCE independently proven by judge forensics: messages byte-held both arms (loc-normalized digest `dbc9f0395c37` both); the absent record with ONLY edit's description swapped == the delivered record exactly; exactly ONE tools entry differs (`edit`). This is the established frozen-gate-authoring-defect class (I45/I48; the I99/I100 fence precedents): the pin is INVALID-as-written, never amended; the AC outcome table and the reproduced literal govern. Corrective for the next freeze: pin the delivered-arm BODY as `25b2d9e9…` at `cwd: repos/tart` (re-implementing `b()` over `body["messages"]` only would ALSO move the absent-arm literal — `f65e8e30` is the whole-record digest).

**PHASE 0 rulings (all builder declarations/deviations).**
1. §0.1 buildable-as-written — **ACCEPT**: judge diff-read confirms every L1–L5 letter landed (120/2/5 as-shipped; pgroup+`in: :close`; time-based TERM→grace→probe→KILL; bounded reaps; belt arm exactly between the CancelledError re-raise and the byte-exact I94 ArgumentError arm; frozen hint text verbatim; compaction as `call`'s first argument step; all four legacy spellings consumed; DESCRIPTION 508 chars/516 bytes == KB byte-identical).
2. §0.2 `contact_supervisor.rb` base-vs-fork-point delta, no adaptation — **ACCEPT**: the adapted pin rides the no-channel belt path the delta does not touch; delivered battery 13/13 green.
3. §0.3/§7.2 BODY run-location sensitivity — **ACCEPT**: standing canonical-path re-prove law; judge reproduced all three readings (base/checkout, base/worktree, delivered/checkout).
4. §0.4 sanctioned comment adaptations — **ACCEPT**: D1/D6 mandate (`I102 (KB Ixx)` re-anchors; sha-cite re-anchor; graph sentences dropped — the leakage gate enforces).
5. §0.5/§7.3 suite wall variance — **ACCEPT as environmental**: stalls observed at BASE pre-port as well; the D9/1800 s budget holds greens; judge runs went attempt=1 green both arms; no tree defect implicated.
6. §7.1 wire BODY/TOOLS mutual exclusion — **ACCEPT** (see the INVALID ruling above; the corrected literal is judge-confirmed).
7. §7.4 one comment-tag spelling variance in grep.rb — **ACCEPT**: D1 latitude, substance identical.
8. §7.5 unused `fake_search_http` helper kept — **ACCEPT**: D6's drop list is exhaustive; verbatim port is the conservative reading; leakage-clean.
9. §7.6 e2e 90 vs the Grounds' 75 assertions — **ACCEPT**: the never-pin-assertion-counts law; judge reproduced 4 runs/0F/0E with 90 assertions.

**Frozen OQ rulings.** OQ 1 **RATIFIED** (D2 seam position; the golden enumeration held — schemas_test's required-param pin byte-held 17/142). OQ 2 **RATIFIED in substance** (D4: messages held, TOOLS moves exactly the ruled delta and nothing else — judge-proven; the delivered-arm BODY whole-record literal is INVALID-as-written per above). OQ 3 **RATIFIED** (D5 both halves; the `png?` wart untouched and loudly noted in the adapted test). OQ 4 **RATIFIED** (D8 PATH contract traveled in every gate body; both judge arms green under it; e2e/grep-wart residuals owner-routed). OQ 5 **RATIFIED** (D6 counts 6/7/13/+1/+2 held; D7 fresh upstream `## Unreleased`, ruling recorded, no graph, no version bump). OQ 6 **RATIFIED** (D9 law frozen and correct; never needed at judge time — attempt=1 everywhere; the one-line `session_succession_test` teardown fix stays owner-routed).

**AC outcome table.**
- **AC1 PASS** — pins gate mime_guard 6/11 green; defects delivered `ZB_READ=empty`/`MIME_ZERO=nil` with the absent arm reproducing the measured base defects; diff: both halves landed, png wart untouched.
- **AC2 PASS** — pins gate grep_deadline 7/22 green (exact teaching bytes asserted); defects `WEDGE=returned` delivered vs `blocked-25s` absent; diff carries every L2 letter.
- **AC3 PASS** — pins gate null_compaction 13/37 + binding 8/85 green; defects `CLI_HINT=present`/`OPTPROPS=present`; judge-run `schemas_test` 17/142 byte-held; stays-intact holds the I43/I94/I97 surfaces and the 18-file sha table.
- **AC4 PASS** — edit_fold 15/34 green; `LEGACY_EDIT=replaced`; TOOLS = `af3bf2d7…` EXACT at the canonical cwd (judge-reproduced); parameters digest `d4cc39c6…7b30` invariant (the wire gate's decl check passed before its BODY death, and in-suite); messages byte-held + only-mover-is-edit's-description (judge forensics); DESCRIPTION byte-identical to KB. The delivered-arm BODY whole-record literal is INVALID-as-written (above) — the one unsatisfiable letter is the gate's authoring defect, not the lane's.
- **AC5 PASS** — scope: exactly the 11 declared paths; stays-intact: 18-file table byte-exact, production diff confined to the five lib files, test diff confined to the five declared files, leakage greps clean (the one pre-existing edit_block.rb line), fresh `## Unreleased` with no graph; suite 1621→1650 = exactly +29, 0F/0E/5S.
- **AC6 PASS** — session-golden green both arms (I47 literals unedited); e2e 4 runs green in-suite and standalone; the two-arm discipline held at judge time (absent 7/7 cold, delivered 6/7 with the single INVALID pin); D9 never fired — the base order-flake class remains pre-existing, outside the touch set, owner-routed.

**Decision: CONTINUE** — integrate lane `core` (the driver's). Residuals owner-routed: the `session_succession_test` teardown one-liner; e2e child-PATH hermeticity; the grep `unless exit_ok` wart; the `png?` buffer-less call; the wire-gate literal correction at the next freeze (post-integrate, a canonical-cwd wire run reads BODY=`25b2d9e9…`/TOOLS=`af3bf2d7…` — the recorded INVALID pin, not a regression).
