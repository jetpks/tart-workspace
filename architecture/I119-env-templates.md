# I119: env-templates

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

**The charter.** `notes/plan-20261123T194800Z-env-templates.md` (ENTRY 1, the only entry; repo tart; ONE lane `core`) + its addendum "driver ruling 2026-11-23 (scope, at spec time)" (commit `d5f0ea2`). Port pi's `$ENV` template resolution for config values into tart for exactly the two carried fields pi expands — models.json `providers.<id>.apiKey` and mcp.json `mcpServers.<name>.env.<KEY>` values — resolved AT USE (never at load; the catalog stays byte-untouched), with an unresolvable template a NAMED failure that never falls through to another key. BRIEF §8 (parity flows through FEATURES) governs; BRIEF §5 oracle discipline governs the ONE itemized deviation (the `!command` cut — owner ruling 2026-11-23, a deliberate hold pending the owner's RCE review). Closes I46 OQ-3 (`architecture/I46-zai-provider.md` Grounds :282-289, Verdict :1275-1277 "OQ-3 $ENV apiKey unexpanded — ACCEPT … expansion is new behavior outside the touch set", backlog :1352). NO PUSH; the owner lands PRs.

**§1 The owner fact, re-verified this session (names only, no secret values read).** `~/.pi/agent/models.json` carries exactly ONE apiKey template, `"$FIREWORKS_API_KEY"`; the owner's `~/.tart/models.json` carries none (the README told them not to — `repos/tart/README.md:114-117`: "`apiKey` values are passed through verbatim — `$ENV` references are NOT expanded"). The defect reproduced cold at the base `c8d2d70` with the real `bin/tart -p` against the hermetic `MockLLMServer` and a pi-copied catalog: the mock received `authorization: Bearer $FIREWORKS_API_KEY` (the literal template as the credential — the 401 the owner reported).

**§2 The oracle, re-verified line by line against the checkout (the plan's line numbers corrected).** `packages/coding-agent/src/core/resolve-config-value.ts` is BYTE-IDENTICAL in the retired `repos/pi` clone (v1.1.0 @ `abe508e1b`) and the standing oracle worktree `build/pi-oracle-v1.6.0` (@ `faac58588`, 287 lines, sha256 `0f53dad47fe5d5d8837c022b7951ccd3bd5a9b577bd662f0986272110e83bcc7`); the plan cites it as `repos/pi/...` and those line numbers hold in BOTH checkouts for this file and for `test/resolve-config-value.test.ts` (121 lines, identical). The call-site files DIFFER between the checkouts (I114's repin moved them) — the v1.6.0 oracle numbers govern, the plan's are the v1.1.0 clone's:

| pi letter | v1.6.0 oracle (`build/pi-oracle-v1.6.0/packages/coding-agent/src/...`) | what it says |
|---|---|---|
| name regexes | `core/resolve-config-value.ts:11-12` | `ENV_VAR_NAME_RE = /^[A-Za-z_][A-Za-z0-9_]*$/` (a FULL valid name), `ENV_VAR_NAME_PREFIX_RE = /^[A-Za-z_][A-Za-z0-9_]*/` (the bare form's longest prefix). JS `$` without `m` matches only at the end of input (probed: `"FOO\n"` → false) ≡ Ruby `\z` — no port divergence |
| `parseConfigValueTemplate` | `:28-78` (the plan says :29-76) | `$$`/`$!` → literal `$`/`!` (:42-46); `${` — the FIRST `}` after it: unclosed → literal `$` (:50-54), the braced text a full valid name → an env part, else the WHOLE `${...}` is literal (:56-61) — there is NO `${VAR:-default}` form; a bare `$VAR` takes the longest valid-name prefix (:66-71); a `$` before anything else is a literal `$` (:73-74) |
| `parseConfigValueReference` | `:80-86` | a leading `!` is a command value (:81-83) — the CUT arm |
| `resolveEnvConfigValue` | `:88-90` (the plan says :82-84 — that range is the command arm above) | `env?.[name] \|\| process.env[name] \|\| undefined` — an EMPTY-STRING env value counts as unset |
| `getTemplateEnvVarNames` | `:92-99` | deduped, first-seen order |
| `resolveTemplate` | `:101-113` (the plan says :89-104) | any unresolved part ⇒ undefined |
| `getConfigValueEnvVarNames` | `:121-123` | `[]` for a command value |
| `getMissingConfigValueEnvVarNames` | `:126-128` | the names whose value is undefined (empty included) |
| `resolveConfigValueOrThrow` | `:229-251` | command arm :236-238 `Failed to resolve ${description} from shell command: ${cmd}`; ONE missing name :242-244 `Failed to resolve ${description} from environment variable: ${name}`; more :245-247 `... from environment variables: ${names.join(", ")}` (the MISSING names only — resolved names are excluded); the :250 fall-through is unreachable |
| the provider apiKey call site | `core/provider-composer.ts:462-484` (the plan says :465-469 = v1.1.0 `:467`) | the auth provider's `resolve` — USE time; `resolveConfigValueOrThrow(rawKey, \`API key for provider "${providerId}"\`, env)` at :472; `check` (:443-461) treats a configured key whose names do not resolve as NOT configured |
| the MCP env call site | `extensions/mcp/runtime.ts:100-124` (the plan says :107-113 = v1.1.0 `:107`/`:113`) | `createDefaultTransport` at connect: `env[key] = resolveConfigValueOrThrow(value, \`MCP server "${name}" env "${key}"\`)` (:113-116) |
| baseUrl / settings.json | — | pi expands NEITHER: grep of every `resolveConfigValue*` call site under `packages/coding-agent/src` (4 files: resolve-config-value, auth-storage, provider-composer, mcp/runtime) — headers and `oauth.clientSecret` are the only other callers (outside tart's carried subset) |

Oracle-verified expectations (a node probe importing the v1.6.0 module directly with an injected env, `tmp/i119/oracle-grammar.mjs`, output in the digest): `"${TEST_CONFIG_LEFT"` (unclosed) → the WHOLE string literal; `"${TEST_CONFIG_LEFT:-x}"`, `"${1DIGIT}"`, `"${}"`, `"${ }"`, `"${L }"`, `"${ L}"` → literal; `"$1"`, `"$-"`, `"$ "`, `"a$"` → literal; `"${TEST_CONFIG_LEFT}}"` → `"left}"`; `"$EMPTY"` / `"${EMPTY}"` / `"$L$EMPTY"` → undefined; `"$TE ST"` → undefined (name `TE`); `"a$b"` → undefined (name `b`); `"$MISSING$ALSO$L"` → `... from environment variables: MISSING, ALSO` (resolved names excluded); `"$MISSING$ALSO$MISSING"` → `MISSING, ALSO` (deduped). The reference implementation at the probe arm matches the oracle on all 50 cases.

**§3 The tart seams at `c8d2d70`, re-verified (every reader of the provider `api_key` / the endpoint facts under `lib/tart` + `bin/tart`, by grep — the consumer enumeration the Specification resolves):**

*Loaders (never resolve — stay byte-untouched):* `lib/tart/models.rb:94-113` `Models.load` (JSONC parse → `Schemas::Models.validate` → `build_providers`; the `rescue StandardError` never-raise at :111-112 — the plan's :88-108 is stale) → `build_providers` `:296-312` (`Shapes::Provider.new(api_key: provider["apiKey"], …)` at :301 — the plan's :266-277 is stale); the attribute `lib/tart/shapes/model.rb:72`; the schema field list `lib/tart/schemas/models.rb:56`. `lib/tart/mcp/config.rb:30-53` `Config.load` → `normalize_server` `:68-70` (`{command:, args:, env:, cwd:}` — the raw env hash; the plan's :31-56 is slightly off); the env rule `lib/tart/schemas/mcp.rb:38-41` (a String→String map — a template is a plain string; the schema does not change).

*The chat-wire key source:* `bin/tart:932-938` `endpoint_facts` — `api_key: ENV[<IDENTITY>_API_KEY] || provider&.api_key || resolved.api_key`; consumed by `build_chat` `:922-927` (`Fast::Completions::Client.new(base_url:, api_key:, timeout: 120)` + `Agent::Chat.new(..., endpoint:)`), by the interactive surface `:453-454` (`build_surface(..., endpoint: endpoint_facts(...))`), and by the subagents Manager `:473-475` (interactive) / `:324` (print: `manager&.endpoint = chat.endpoint`). `require_api_key` `:701-706` reads the same chain and aborts only on a nil key (a template is non-nil — the gate stays unchanged).

*The wire consumer:* `lib/tart/agent/chat.rb` — `attr_reader :client` `:36` (NO writer); `initialize` `:45-62`; `step` `:212-242` (the stream at :216; the gem posts to a fixed `@path` with a fixed `@api_key` — `fast-completions-0.10.0/lib/fast/completions/client.rb:70-103`, the Bearer at :223-236); `summary_chat` `:192-201` shares `@client` (the compaction summary chat's key source = the boot-resolved key — no change needed); `apply_facts` `:163-182` rebuilds the wire MODEL only.

*The `/model` live listing:* `lib/tart/render/chat.rb:2805-2817` `listing_endpoint_parts` — `block_key` (the CURRENT model ref's provider block) `||` the threaded boot endpoint key `:2810-2812`; `spawn_listing_fetch` `:2785-2795`; the failure arm `merge_listing` `:2836-2837` → `@menu.listing_failed!` (`lib/tart/render/model_menu.rb:174-177`) drawing the fixed row `"(live listing unavailable)"` `:409-411`; the GET's Bearer at `lib/tart/models/listing.rb:97`. The render layer reads NO env today (grep: zero `ENV` in `render/chat.rb`).

*The subagents child env:* `lib/tart/subagents/manager.rb:737-761` `child_env` — `api_key = source[key.("API_KEY")] || @endpoint&.dig(:api_key)` (:758-759): the child gets the launcher-threaded endpoint key as `<IDENTITY>_API_KEY` — whatever `endpoint_facts` resolved; NO threading change needed.

*The MCP connect seam:* `lib/tart/mcp.rb:40-52` `tools_for` (the connect-failure surface: `warn "tart: mcp server \\"#{name}\\" failed to connect: #{err.message}"` at :46 + skip) → `server_tools` `:58-68` (`Client.new` → `client.connect(Stdio.new(command:, args:, env: config[:env], cwd:))`; `Client#connect` `lib/tart/mcp/client.rb:65-81` rescues StandardError → `Failure(e)`). `lib/tart/mcp/stdio.rb:134-156` `spawn_child` — the I73 scrub construction at :146-147 (`base = ChildEnv.scrub(ENV.to_h); base.merge!(@env) if @env`) + `unsetenv_others: true` (:148). ONE production caller of `Stdio.new` (mcp.rb:60); `tools_for` callers: `lib/tart/tools/registry.rb:88` (both boots via `build_tools`).

*Settings (out of scope, literal):* `lib/tart/settings.rb:51/:97` + `:172-186` `resolve_setting` (env tier → file → default); `lib/tart/shapes/settings.rb:49/:83`; `lib/tart/schemas/settings.rb:71`. The settings view's `apiKey` is the LAST tier of `endpoint_facts` (reached only when the provider block declares none).

*NOT consumers (checked):* `lib/tart/tools/web_search.rb` / `web_fetch.rb` read `EXA_API_KEY` (a tool's own env read); the bash tool's five-key session-env scrub reads `<IDENTITY>_API_KEY` only as an env NAME to scrub; `lib/tart/models/vendored.rb` matches by the block's `baseUrl` (a literal).

**§4 The `/model` switch fact and the ruling (supervisor, this session — plan addendum `d5f0ea2`).** `apply_model_selection` (`render/chat.rb:2946-2988`) → `Agent::Loop#switch_model` (`agent/loop.rb:317-344`) → `Agent::Chat#apply_facts` swaps ONLY the wire model id + provider metadata; the `Fast::Completions::Client` is constructed once in `build_chat` and is immutable (one `base_url`/`api_key`, attr_readers only). So across a `/model` switch to another provider the wire, the compaction summary chat (shared `@client`) and subagent children (Manager `@endpoint` written at boot) all keep the BOOT provider's endpoint — for literal keys too. PRE-EXISTING since I52 (I27's ruby_llm-era `Chat#with_model` swapped the same wire provider on a single-endpoint config), unrelated to templates. RULING A (OPTION A of the spec's question): this entry does NOT change the switch's endpoint behavior; the switch leg is PINNED AS HELD; the one consumer that reads the switched provider's block (the listing) resolves that block at menu open. The gap vs pi's per-request provider re-resolution (pi `setModel` → `getApiKeyAndHeaders(model)` per request) is the named follow-up `endpoint-follows-switch` (the driver's backlog entry at verdict-landed). The I46 `switch_model` compat-threading precedent (I46 Specification :217-243, :383-386) is therefore NOT used here.

**§5 The surfaces a named failure rides (re-verified).** Print: `lib/tart/print.rb:108` `return error_exit(agent, stderr) if agent.last_error || agent.interrupted?` → `:166-170` `stderr.write("#{error.message}\n")` + `EXIT_ERROR` (= 1) — the surface a 400/401 uses today (`test/print_test.rb:183-191`). Interactive: the loop's `rescue StandardError => e` around `@chat.step` (`agent/loop.rb:752-757`) → `record_terminal_error` `:767-775` → `synthesize_failure_message` `:791-800` (the I60 pi-shaped failure assistant, `finish_reason "error"` + `error_message`, recorded + rendered live and on replay — `architecture/I60-error-transcript.md` Specification D1/D2; the surface renders whatever the loop emits, so a loop-level pin is the proof). MCP: the connect-failure warn (§3). The listing: `listing_failed!` (the muted row a failed fetch draws). pi's own shape: the auth provider's `resolve` throws INSIDE the stream → pi's catch-all encodes the failure in the final assistant (`errorMessage`) → print-mode prints the bare message + exit 1 (`modes/print-mode.ts:155`, `:172-173`) — the same "fail the request" family, so the never-raise boot law holds (interactive boots with an unresolvable key; the FIRST prompt shows the named row).

**§6 The I73 composition (read before touching the MCP seam).** `architecture/I73-child-env-scrub.md` THE LAW + seam (d): the MCP child's env is `Tart::ChildEnv.scrub(ENV.to_h)` with the config env merged on top (config wins), spawned with `unsetenv_others: true` — NEVER the inherited parent env. The resolution in this entry composes where `mcp.rb` hands the configured env to `Stdio.new`: the RESOLVED hash rides where the raw one did; `spawn_child` is UNTOUCHED (byte-identical), so the scrub construction is not even extended — the law is preserved by construction. A referenced variable (e.g. `FIREWORKS_API_KEY`) is NOT a template in the child's env unless the config names it; the child's base env is the scrubbed PARENT env exactly as today.

**§7 Discovered this session (pre-existing, OUT OF SCOPE — recorded so it is not lost).** MCP servers NEVER connect in PRINT MODE at the base: `bin/tart:341-346` builds the tools (`build_tools` → `Mcp.tools_for` → `Client#connect` → `Stdio#start`) OUTSIDE any reactor, and I107's `Stdio#start` (`mcp/stdio.rb:79-80`) raises `ArgumentError "MCP stdio start runs on the host reactor (Sync-wrapped scenario or tool task)"` → `connect` rescues → Failure → `tools_for` warns and SKIPS. Measured cold with a VALID echo-server config and a literal env: exit 0, stderr = that line, wire tools `[read, bash, edit, write, subagent]` — no `mcp__echo__*`. Also hits every subagent CHILD (the child harness is `bin/tart -p`). Candidate entry `mcp-print-reactor` (the driver's backlog); NOT fixed here. Consequence for I119: the env-value resolution in `server_tools` precedes the spawn, so the NAMED failure is what print mode prints for an unresolvable MCP env value even while valid servers fail for the unrelated reactor reason (the frozen `named-failure` gate's leg 5 asserts exactly that line).

**§8 Test + gate idioms available (verified at the base).** The hermetic mock records `authorization` per request (`test/support/mock_llm_server.rb:221-256`, `captured_request_logs` — which DRAINS the queue: read `request_count` BEFORE draining). The real-launcher subprocess idiom: `Open3.capture3(explicit_env_hash, RbConfig.ruby, "bin/tart", "-p", …)` with a staged HOME (`launcher_smoke_test.rb` `smoke_env`/`wire_env`), `launcher` (eval of bin/tart minus its run line) for the in-process `endpoint_facts` seam. `Shapes::ResolvedSettings.from_load(settings, identity:, env:)` injects the settings env tier. The render surface is env-free today → the listing seam takes an injected `env:` (default `ENV`). `Mcp.tools_for` keeps its signature (a bare-Hash positional caller exists at `test/flow_test.rb:201` — adding a keyword param there raises ArgumentError: caught at the probe); the `env:` injection lives on `server_tools(name, config, used:, env: ENV)`. The I73 env-dump child fixture pattern for MCP child-env proofs. The suite is PARALLEL-ONLY (`rake test:par`, 8 workers, the I84 runner); every name-filtered minitest leg asserts runs > 0.

**§9 The probe arm (pre-verified this session; LOCAL, never pushed).** `probe/I119-env-templates` @ `bbf5549` in the tart object store (the reference implementation + the full pin set, checked out at `tmp/i119/wt`). Measured: all TWELVE gates GREEN at the canonical seat with the probe staged (`repos/tart` detached at `bbf5549`, restored to `project/pi-1.6-merge` @ `c8d2d70` byte-clean after) — `SUITE_PAR_OK runs=1795` (1765 + the 30 new pins: 9 units + 7 launcher + 1 print + 2 loop + 4 chat + 5 mcp + 1 subagents + 1 models), 0F/0E/5S wall 38.4 s; `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…`); `SEAM_BENCH_OK`; `ORACLE_PINS_OK`; `WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1`; `NAMED_FAILURE_OK legs=5`; `SCOPE_DOCS_OK touch_set=15`; every pin leg green. At the LANE-shaped seat (`tmp/i119/wt`) the wire-golden BODY reads `36913c87…` — the recorded I105-F9 `<cwd>` pointer class (TOOLS exact) — the judge re-proves at the canonical seat, never amends. At the base `c8d2d70` the eight new gates are RED with discriminating lines (`resolver-units`: no such file; `env-template-pins`/`mcp-env-pins`/`loader-pins`/`precedence-pins`: runs=0; `wire-resolved`: `auth="Bearer $FIREWORKS_API_KEY"`; `named-failure`: legs 1-4 exit 0 with the literal sent, 4 requests; `scope-docs`: `lib/tart/config_value.rb missing`) and the four standing guards GREEN.

**§10 Open questions for the judge (frozen).**
- **OQ-1** Ratify the SINGLE-SOURCE env law: the resolver reads the injected hash and nothing else (pi's `process.env` fall-through at :89 serves its own credential-scoped injection; tart's seams inject the process `ENV`, so one source is observably identical at every seam and a partial hash can never leak the ambient environment into a test).
- **OQ-2** Ratify the unresolvable-boot-key shape: interactive boot PROCEEDS (the never-raise law) and the FIRST request raises the named error through the I60 failure trace via the `request_error:` kwarg on `Agent::Chat` (the gem client is built keyless — nothing can reach the wire); print fails its first request → exit 1 + stderr. pi's letter throws inside the stream (the same request-time family); the alternative (raising at boot) crashes the TUI.
- **OQ-3** Ratify the listing's surface: an unresolvable block template draws the EXISTING muted failure row (`listing_failed!`) with NO fetch — the named message is not rendered there (the row is fixed text; a message row is a menu redesign, out of scope per the plan).
- **OQ-4** Ratify the `!command` message text (tart's own — the entry's one itemized deviation from pi's `from shell command:` string): it names the form, says it is not supported, and points at `$VAR`/`${VAR}` or `<IDENTITY>_API_KEY`; it does NOT echo the command text.
- **OQ-5** Ratify the switch ruling (A): the endpoint is boot-fixed across `/model` — pre-existing, HELD and pinned, NOT fixed here; `endpoint-follows-switch` is the named follow-up. Do not fail the lane for it.
- **OQ-6** Ratify the pre-existing `<IDENTITY>_API_KEY=""` asymmetry left untouched: today an empty-string env KEY wins as an empty key (Ruby truthiness — no Authorization header) while a template ref to an empty variable is unresolvable (pi :89); the env tier's precedence is "unchanged otherwise" by the plan's letter.

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section env-templates specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision env-templates`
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
`architect rehearse env-templates` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze env-templates` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse env-templates` — before the freeze, while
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
subsection per lane. A copy is written to build/I119-env-templates-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section env-templates prompt --append --lane <lane> --from build/I119-env-templates-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I119-env-templates-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence env-templates --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section env-templates verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify env-templates`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
