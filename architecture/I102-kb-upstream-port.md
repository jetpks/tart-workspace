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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section kb-upstream-port specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision kb-upstream-port`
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
`architect rehearse kb-upstream-port` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze kb-upstream-port` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse kb-upstream-port` — before the freeze, while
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
subsection per lane. A copy is written to build/I102-kb-upstream-port-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section kb-upstream-port prompt --append --lane <lane> --from build/I102-kb-upstream-port-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I102-kb-upstream-port-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence kb-upstream-port --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section kb-upstream-port verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify kb-upstream-port`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
