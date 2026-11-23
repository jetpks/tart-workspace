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

- **Objective.** Port pi's `$ENV` template resolution for config values into tart for exactly the two carried fields pi expands — models.json `providers.<id>.apiKey` and mcp.json `mcpServers.<name>.env.<KEY>` values — so a pi-copied catalog with `"$FIREWORKS_API_KEY"` works in tart instead of sending the literal template as a credential (BRIEF §8: parity flows through FEATURES; the owner's daily driver is the oracle). Resolution happens AT USE, never at load (the catalog stays byte-untouched); an unresolvable template is a NAMED failure with pi's exact strings that never falls through to another key; the `!command` arm is CUT (owner ruling 2026-11-23 — BRIEF §5: the one itemized deviation). A new pure resolver `lib/tart/config_value.rb` (env injected) + the four consumer seams, nothing else. Closes I46 OQ-3.

- **Output format.** The builder's report (`build/I119-env-templates-core/report.md`) quotes RAW results only: the twelve gate outputs from ITS OWN seat (verbatim sentinel lines + every leg line), the suite tail (`PARALLEL_OK`/`COVERAGE_OK` lines verbatim), the per-file `env_template` pin counts, any lane-seat red itemized against the recorded classes (the wire-golden `<cwd>` pointer), the PHASE 0 section, a STATUS line. No commits (the CLI owns commits; the worktree arrives dirty).

- **Tool guidance (exact; cold-verified at the base `c8d2d70` and at the probe arm `bbf5549` this session).** Working dir `repos/tart` (the lane worktree at provision time). The suite prefix per the I118 digest: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`; run `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (parallel-only; ~38 s at the probe arm; the `t119cache/` scratch dir is disposable — delete it before reporting if it exists). Single-file legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /env_template/` (assert runs > 0 — a 0-run filter exits 0 clean). `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`. The frozen gates are in the Acceptance Criteria section (run them from your seat; the eight new ones must be GREEN at your arm; `wire-golden` may red at the lane seat on the recorded `<cwd>` class — quote it, do not chase it). NO `bundle config set`; no gem/lock changes. Every long command an explicit timeout.

### §A The resolver — `Tart::ConfigValue` (`lib/tart/config_value.rb`, NEW; module_function, pure, env injected)

- **API (frozen — five module functions + three error classes):**
  - `ConfigValue.command?(config) -> Boolean` — pi `parseConfigValueReference` :80-83: `config.start_with!("!")`. Nothing else is the form (`"$!literal"` is an escape).
  - `ConfigValue.env_var_names(config) -> [String]` — pi :92-99 + :121-123: the template's env names, deduped, first-seen order; `[]` for a command value.
  - `ConfigValue.resolve(config, env:) -> String | nil` — pi `resolveConfigValueUncached` :221-227 MINUS the command arm: the resolved String, or nil when any name is unset OR empty (:89, :101-113). A command value answers nil — NEVER executes anything. A value with no `$` resolves to itself byte-exact.
  - `ConfigValue.resolve!(config, description, env:) -> String` — pi `resolveConfigValueOrThrow` :229-251: `resolve`, then raises — `ConfigValue::UnresolvedError` with pi's EXACT strings: ONE missing name `Failed to resolve #{description} from environment variable: #{name}`; more `Failed to resolve #{description} from environment variables: #{names.join(", ")}` (the MISSING names only — resolved names excluded — deduped, first-seen; pi :126-128, :242-247); a command value raises `ConfigValue::CommandConfigValueError` with tart's named message (below). The :250 fall-through `Failed to resolve #{description}` is unreachable — include or omit (no observable difference).
  - `ConfigValue::Error < StandardError` (the rescue family), `UnresolvedError < Error`, `CommandConfigValueError < Error`.
- **The grammar (pi `parseConfigValueTemplate` :28-78, ported letter for letter; every case below is oracle-verified — Grounds §2):** `$VAR` → the name is the longest `[A-Za-z_][A-Za-z0-9_]*` prefix of what follows (`/\A[A-Za-z_][A-Za-z0-9_]*/`, :66-71); `${VAR}` resolves ONLY when the braced text is a FULL valid name (`/\A[A-Za-z_][A-Za-z0-9_]*\z/`, :48-64) — `${VAR:-default}`, `${1DIGIT}`, `${}`, `${ }`, `${L }`, `${ L}` are LITERAL; an unclosed `${` is a literal `$` followed by the rest (so `"${L"` stays `"${L"`); `$$` → `$` and `$!` → `!` (:42-46); a `$` before anything else is a literal `$` (:73-74 — `"$1"`, `"$-"`, `"$ "`, `"a$"`, `"$"`); `"${L}}"` → `"left}"`; `"$L$"` → `"left$"`. The internal shape (a flat Array of String literals + env names) is the builder's; the observable table is the contract. Why-comments cite the pi line numbers (the I46/I27 idiom).
- **The env law (Grounds OQ-1):** the injected hash is the ONLY source — `env[name]` nil or empty ⇒ unresolvable. Never `ENV` inside the resolver; the consumer seams pass `ENV` (default).
- **The `!command` cut — tart's message, frozen byte-exact:**
  `Failed to resolve {description}: "!command" values are not supported — use a "$VAR" or "${VAR}" reference or the <IDENTITY>_API_KEY environment override`
  (an em dash; the command text is NOT echoed). `resolve` on a command value answers nil WITHOUT executing — no `system`/`exec`/`spawn`/`popen`/backtick/`Open3` anywhere in the file (the `scope-docs` gate greps non-comment lines).
- **Port note (verified):** JS `$` without `m` matches only at end-of-input (probed: `"FOO\n"` → false) ≡ Ruby `\z`; no divergence. A Symbol-vs-String env-key slip (a `to_sym`'d name looked up in a String-keyed hash reads nil) is the one implementation trap — the probe hit it; every unit asserts on a String-keyed hash.

### §B The consumer seams — resolution where the RAW value is consulted, nowhere else

- **B1 `bin/tart` `endpoint_facts(models, boot, identity:, resolved:, env: ENV)` → `{api_key:, api_base:, api_key_error:}` (Grounds §3):** `key = env[<IDENTITY>_API_KEY]` (the env tier wins BEFORE the block is consulted — unchanged); when that is nil and the provider block declares an apiKey, the BLOCK's raw value resolves HERE: `begin key = ConfigValue.resolve!(provider.api_key, "API key for provider \\"#{boot.provider}\\"", env:) rescue ConfigValue::Error => e; error = e end` — an unresolvable template or a `!command` value yields `api_key: nil` + `api_key_error: <the named error>` and does NOT fall through to `resolved.api_key` (settings' apiKey is reached ONLY when the block declares none — today's chain, unchanged, and is itself never expanded). `api_base` unchanged (`env[<IDENTITY>_API_BASE] || provider&.base_url || resolved.api_base` — `baseUrl` NEVER expands). `require_api_key` (:701-706) is UNTOUCHED (a template is a non-nil configured key; pi's `check` treats an unresolvable one as not-configured, but tart's boot gate only aborts on nil — the failure moves to the request, B2).
- **B2 `build_chat(models, boot, identity:, resolved:, env: ENV)` (bin/tart :922-927):** the client is built with `endpoint[:api_key]` (nil when unresolvable — the gem sends no Authorization; NOTHING can reach the wire because of B3) and `Agent::Chat.new(client:, model_id:, provider_key:, endpoint:, request_error: endpoint[:api_key_error])`. All three existing `endpoint_facts` call sites (print `:300`, the surface `:453-454`, the subagents Manager `:473-475` + print `:324` via `chat.endpoint`) read the resolved hash unchanged — the surface's fallback tier and the Manager's child env (`manager.rb:758-759`, UNTOUCHED) therefore carry the resolved key.
- **B3 `lib/tart/agent/chat.rb` — the ONE kwarg:** `initialize(..., request_error: nil)` stored as `@request_error`; `step` raises it right AFTER the `return nil if complete?` guard and BEFORE `@client.stream` (no request, no key needed ⇒ no raise — pi resolves per request); `summary_chat` passes `request_error: @request_error` (the compaction summary chat fails the same way). The raise lands in the loop's existing `rescue StandardError` (`agent/loop.rb:752-757`) → `record_terminal_error` → the I60 failure trace: interactive = the error row; print = `error_exit` → `stderr.write(message)`, exit 1. `lib/tart/agent/loop.rb` UNTOUCHED.
- **B4 `lib/tart/render/chat.rb` — the `/model` live listing:** `initialize(..., env: ENV)` → `@env` (the surface's ONLY env read; the launcher need not pass it). In `listing_endpoint_parts` (:2805-2817) the BLOCK key resolves at this use: `key = block_key.nil? ? @endpoint&.fetch(:api_key, nil) : ConfigValue.resolve!(block_key, "API key for provider \\"#{current_model_ref.provider}\\"", env: @env)` — the threaded boot endpoint key is reached ONLY when the block declares none and is NEVER re-resolved (a resolved secret may hold `$`). `spawn_listing_fetch` gains `rescue ConfigValue::Error` → `@menu&.listing_failed!` + `signal_state_change` + `@kernel.request_draw` (the same landing as `merge_listing`'s failure arm) — NO fetch, never the literal, never the boot key substituting (Grounds OQ-3). `lib/tart/models/listing.rb` and `model_menu.rb` UNTOUCHED.
- **B5 `lib/tart/mcp.rb` — `server_tools(name, config, used:, env: ENV)`:** before `Stdio.new`, the server's env VALUES resolve — `config[:env]&.to_h { |k, v| [k, ConfigValue.resolve!(v, "MCP server \\"#{name}\\" env \\"#{k}\\"", env:)] }` — inside a `begin … rescue ConfigValue::Error => e; Failure(e) end` around the connect (the FIRST failing key names the failure); the resolved hash rides to `Stdio.new(env:)` exactly where the raw one did. `tools_for(servers)` keeps its signature BYTE-IDENTICAL (Grounds §8 — a bare-Hash positional caller exists at `test/flow_test.rb:201`; adding a keyword there breaks it) and its warn line carries the named message (`tart: mcp server "<name>" failed to connect: Failed to resolve MCP server "<name>" env "<KEY>" from environment variable: <NAME>`). `config[:command]`/`args`/`cwd` NEVER expand (a literal `$VAR` command fails to spawn — the ENOENT/"connection closed" failure surface, today's). `lib/tart/mcp/stdio.rb` (the I73 scrub construction at :146-147) and `lib/tart/mcp/config.rb` are UNTOUCHED — the law composes by construction (Grounds §6).

### §C The `/model` switch leg — HELD, not changed (Grounds §4, ruling A)

After a `/model` switch to another provider: the wire keeps the BOOT provider's endpoint and its RESOLVED key (the Client is immutable; the switch swaps the wire model + provider metadata only — pre-existing since I52, unrelated to templates); the summary chat and subagent children likewise; the listing resolves the SWITCHED provider's block at the next menu open (B4). PIN this explicitly as held (`test/agent_loop_test.rb` + `test/chat_test.rb` below) so the judge can tell "held" from "changed". `switch_model` threading is NOT in this entry; `endpoint-follows-switch` is the named follow-up.

### §D Tests (the pin inventory; every new consumer test name carries `env_template` — the stable name-filter token; injected env hashes, never `ENV` in units; no live API)

- **NEW `test/config_value_test.rb`** (≥ 8 test methods; the whole file is the gate's leg): pi's own table (template arm) + the §A edge table + the two-source negative (a name present in the real `ENV` resolves to nil through `env: {}` — set/delete a uniquely-named key in `ensure`) + `env_var_names` dedupe + the `resolve!` string shapes (singular, plural, resolved-names-excluded, the MCP description, empty-counts-as-missing) + the `!command` cut (`resolve` → nil and `resolve!` → the tart message, a `!touch <canary>` leaves the canary uncreated). Floor 8 methods; the count is a FINDING.
- **`test/launcher_smoke_test.rb`** (+7): in-process `endpoint_facts` via `launcher` on a staged catalog (`stage_templated_catalog`) with an INJECTED env — resolved / unresolvable (unset AND empty) carries the named error and never the settings apiKey (a staged `{"apiKey" => ...}` view) / the `!command` error + canary / `env_template_precedence`: the env tier wins before the template is consulted, a literal key rides verbatim (`"sk-$$literal"` → `"sk-$literal"`), `baseUrl` stays literal, a block WITHOUT apiKey falls to the settings view's apiKey verbatim (never expanded); two real-launcher subprocess legs through an explicit env (no `<IDENTITY>_API_KEY`): the mock receives `authorization: Bearer resolved-secret`; the unresolvable boot → exit 1, stdout empty, stderr == pi's line + `\n`, `request_count == 0`.
- **`test/print_test.rb`** (+1): `Print.run` over a keyless chat carrying `request_error` → `EXIT_ERROR`, stderr == the message line, `request_count == 0`.
- **`test/agent_loop_test.rb`** (+2): the named error rides the I60 trace (`finish_reason "error"`, `error_message` == the plural string, `agent_end[:error]`, `request_count == 0`; the summary chat raises the SAME instance); the switch HELD pin (boot-resolved key on the wire after `switch_model` to another provider; the wire model swapped).
- **`test/chat_test.rb`** (+4; the `with_chat` helper gains `env:`): the listing resolves the block's template (the GET's `authorization == "Bearer resolved-list-key"`, ONE fetch); an unresolvable block key → the failure row, ZERO fetches, the boot endpoint key never substitutes; a `!command` block key → the failure row, canary uncreated; after a switch to another provider → the switched block resolves.
- **`test/mcp_test.rb`** (+5 incl. one `env_template_load`): a pure-Ruby fixture server reports its OWN env value through a tool result (`tok-resolved-token`); unresolvable (unset + empty) → `Failure(UnresolvedError)` with the exact message, canary uncreated, and the `tools_for` warn line byte-exact; `!command` → `Failure(CommandConfigValueError)`, canary uncreated; a literal `$VAR` command never expands (a wrapper script named in the env would have connected); `Config.load` output carries the raw template.
- **`test/subagents_test.rb`** (+1): a Manager whose env lacks `<IDENTITY>_API_KEY`/`API_BASE` with `endpoint = {api_key: "boot-resolved-key", api_base: server.url}` → the child env carries the resolved key and the child's OWN request reaches the mock with `Authorization: Bearer boot-resolved-key`.
- **`test/models_test.rb`** (+1 `env_template_load`): a catalog with `apiKey`/`baseUrl`/`name`/model `id`/`name` all templated LOADS clean and every field — `provider.api_key`, `provider.to_h[:api_key]`, `base_url`, `name`, `entry.id` — carries the raw template byte-exactly.
- **UNTOUCHED, must stay green:** `test/shapes_test.rb`, `test/settings_test.rb`, `test/env_hermeticity_test.rb`, `test/models_listing_test.rb`, `test/flow_test.rb`, `test/support/*`.

### §E Docs (frozen content; the gate greps the tokens)

- **`README.md`** — the sentence at :114-117 ("`apiKey` values are passed through verbatim — `$ENV` references are NOT expanded; use a literal key or the `<IDENTITY>_API_KEY` environment override") is REWRITTEN IN PLACE (never removed without replacement): the paragraph states `"$VAR"` and `"${VAR}"` resolve when the key is USED (never at load; a pi-copied `"apiKey": "$FIREWORKS_API_KEY"` works), the escapes (`$$`, `$!`) and the literal forms (`"${VAR:-default}"`, an unclosed `${`, a stray `$`), the named failure string and "never sends the template or falls back to another key", `"!command"` not supported (neither run nor sent), and that precedence is otherwise unchanged (`<IDENTITY>_API_KEY` wins; `baseUrl`, names, model ids and `settings.json` never expand). The MCP section (:249-251) gains one sentence: the server's `env` VALUES expand with the same grammar at connect; an unset or empty variable fails that server's connection by name.
- **`CHANGELOG.md`** — a new first bullet under `## Unreleased` → `### Added` (the section exists at :84) carrying the grammar, the two fields, at-use, the named failure, the `!command` cut, "closes I46 OQ-3".
- **`bin/tart` help** — ONE sentence appended to the "Models:" paragraph (after "…still override)." at :139-140), frozen text: `An apiKey may reference the environment instead of holding a literal: "$VAR" or "${VAR}" resolve when the key is used (pi's grammar; an unset or empty variable fails the request by name; "!command" keys are not supported) — mcp.json server "env" values resolve the same way.` (the `<<~USAGE` heredoc interpolates `#{}` only — `${VAR}` is literal there).

- **Boundaries.**
  - **May touch (the frozen 15-path set — exactly):** `lib/tart/config_value.rb` (NEW), `bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/render/chat.rb`, `lib/tart/mcp.rb`, `README.md`, `CHANGELOG.md`, `test/config_value_test.rb` (NEW), `test/launcher_smoke_test.rb`, `test/print_test.rb`, `test/agent_loop_test.rb`, `test/chat_test.rb`, `test/mcp_test.rb`, `test/subagents_test.rb`, `test/models_test.rb`.
  - **Must NOT touch (byte-identical to `c8d2d70`):** `lib/tart/schemas/*` (the catalog schema does not change — a template is a plain string), `lib/tart/settings.rb` (settings.json is out of scope; the env→settings→default chain is unchanged), `lib/tart/models.rb` + `lib/tart/models/vendored.rb` + `lib/tart/models/listing.rb` (the loaders/listing transport never resolve), `lib/tart/mcp/stdio.rb` + `lib/tart/mcp/config.rb` + `lib/tart/mcp/client.rb` + `lib/tart/render/model_menu.rb` (the I73 scrub construction is untouched — not even extended; the failure row is fixed text), `lib/tart/agent/loop.rb`, `lib/tart/subagents/*`, `lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/tools/*`, `lib/tart.rb` (the module is `require_relative`d from its consumers — the I73 `child_env.rb` idiom), `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions, `test/shapes_test.rb`, `test/settings_test.rb`, `test/env_hermeticity_test.rb`, `test/models_listing_test.rb`, `test/flow_test.rb`, `test/support/*`, every wire/session golden literal, and anything under `repos/pi` or `build/pi-oracle-v1.6.0` (read-only oracles). NO `bundle config set`.
  - **Out of scope:** `baseUrl` templates; settings.json; `headers`/`oauth` (outside the carried subset); `${VAR:-default}`; any network/exec/caching at resolution (templates are pure and cheap; `!command` is cut — nothing to cache); any MOTD/menu hint beyond the named failure (the listing's row stays fixed text); the endpoint-follows-the-switch behavior (ruling A — §C); the pre-existing print-mode MCP reactor defect (Grounds §7); the empty-string `<IDENTITY>_API_KEY` env-tier asymmetry (Grounds OQ-6).
  - **Hazards (read first):** (1) do NOT add a keyword parameter to `Mcp.tools_for` — `test/flow_test.rb:201` passes a bare Hash positionally and Ruby binds it as keywords (ArgumentError; the probe hit it) — the `env:` lives on `server_tools` only. (2) `MockLLMServer#captured_request_logs` DRAINS the queue — read `request_count` BEFORE draining. (3) A `to_sym`'d env name read against a String-keyed env hash is nil — every unit asserts on a String-keyed hash. (4) `ConfigValue.resolve!` RAISES — to hold the instance at the boot seam use `rescue ConfigValue::Error => e` (bin/tart) and in tests `assert_raises(...) { … }` returns it. (5) `summary_chat.step` returns nil without a request when the conversation is complete — add a user message before asserting its raise. (6) The old README sentence must be GONE (the gate greps its absence) and the new tokens PRESENT (`"$VAR"`, `${VAR}`, `!command`, `mcp.json`). (7) The heredoc `<<~USAGE` in bin/tart interpolates — write `"${VAR}"` literally (no `#{`). (8) `/bin/sh` gates: no `case` inside `$( )`; heredoc terminators at column 0 of the gate body. (9) No wall-clock asserts; the suite is PARALLEL-ONLY; `t119cache/` is disposable scratch.

## Lane plan

ONE lane `core` (repo tart). The lane roots at `project/pi-1.6-merge` @ `c8d2d70` (= local = origin; `main` @ `ccb9e7b` is its ancestor, so provision's sync is a no-op) and delivers the resolver + the four consumer seams + the pins + the docs as its WORKING-TREE state, verified by the twelve frozen gates. Integrate lands on `project/pi-1.6-merge`. NO PUSH.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/config_value.rb
    - bin/tart
    - lib/tart/agent/chat.rb
    - lib/tart/render/chat.rb
    - lib/tart/mcp.rb
    - README.md
    - CHANGELOG.md
    - test/config_value_test.rb
    - test/launcher_smoke_test.rb
    - test/print_test.rb
    - test/agent_loop_test.rb
    - test/chat_test.rb
    - test/mcp_test.rb
    - test/subagents_test.rb
    - test/models_test.rb
```

- **Effort.** HIGH (set at dispatch): a fully-specified contract with a pre-verified reference arm, but eight files of exactly-once seam edits, a 50-case grammar port, and a 30-pin battery across seven test files must land byte-consistent with the house idioms; no novel design work.

## Acceptance Criteria

**AC1. The grammar is pi's, the resolver is pure, and the `!command` arm is cut.** `Tart::ConfigValue` ports `parseConfigValueTemplate`/`resolveTemplate`/`resolveConfigValueOrThrow` letter for letter (resolve-config-value.ts :28-78, :88-90, :101-113, :229-251): `$VAR` takes the longest valid name, `${VAR}` resolves only as a full valid braced name (every other braced text, `${VAR:-x}` included, is literal), an unclosed `${` is a literal `$`, `$$` → `$`, `$!` → `!`, a stray `$` is literal, a value with no `$` resolves to itself byte-exact, and an unset OR EMPTY-STRING variable is unresolvable (Grounds §2's oracle-verified table). Every function takes the env as an injected hash and reads nothing else. A leading-`!` value is never executed and never sent: `resolve` answers nil, `resolve!` raises tart's frozen named message (§A), and `!touch <canary>` leaves the canary uncreated with no child process. The file carries no exec surface. Backed by `resolver-units` (declared-RED at the base — the file does not exist).

**AC2. Exactly two fields expand; the loaders never resolve.** models.json `providers.<id>.apiKey` and mcp.json `mcpServers.<name>.env.<KEY>` VALUES are the only fields that ever resolve; `Models.load` and `MCP::Config.load` output is byte-identical with and without templates in the file — the typed attributes AND the `to_h` emission carry the raw template, a catalog naming unset variables LOADS exactly like today's (the never-raise boot law; the shapes/to_h pins hold untouched), and `baseUrl`, provider/model `name`s, model `id`s, env map KEYs, `command`/`args`, and settings.json's `apiKey` never expand (a `$VAR` there stays literal). No schema changes; `lib/tart/models.rb`, `mcp/config.rb`, `schemas/*`, `settings.rb`, `vendored.rb` byte-identical to the base. Backed by `loader-pins` (declared-RED at the base — runs=0) + the static legs of `scope-docs`.

**AC3. Resolution at use; every consumer sees the resolved value.** The provider block's apiKey resolves where the raw value is consulted (B1), never at load; the client only ever receives RESOLVED keys. The chat wire, print mode, the `/model` live listing (the CURRENT provider's block at menu open), subagent children (the Manager's inherited endpoint), and the compaction summary chat all carry the resolved key — proven on the hermetic mock (`Authorization: Bearer <resolved>`, never a live API). After a mid-session `/model` switch to another provider the wire keeps the BOOT provider's endpoint and resolved key (ruling A — pre-existing behavior, PINNED AS HELD, not changed) while the listing resolves the SWITCHED provider's block. Backed by `env-template-pins` (declared-RED at the base — runs=0) + `wire-resolved` (declared-RED at the base: the mock received `Bearer $FIREWORKS_API_KEY`).

**AC4. A named failure that never falls through.** A template naming an unset OR empty-string variable fails the OPERATION with pi's exact strings (`Failed to resolve API key for provider "<id>" from environment variable: <NAME>` — the plural `variables:` form for more than one MISSING name, deduped first-seen; `Failed to resolve MCP server "<name>" env "<KEY>" from environment variable: <NAME>`), on the surface that consumer already uses for a bad key: print → exit 1 + the bare message on stderr, nothing on stdout; interactive → the I60 error-transcript failure trace (the first request raises; boot proceeds); MCP → the connect-failure warn + skip; the listing → the existing failure row, no fetch. It does NOT send the literal template, does NOT fall through to settings.json's `apiKey` or any other provider's key, and spawns no child. A `!command` value fails with tart's frozen named message on the same surfaces, unexecuted. Backed by `named-failure` (declared-RED at the base: exit 0 with the literal sent, 4 requests reached the mock) + the pins of `env-template-pins`.

**AC5. MCP env values resolve at connect and compose with the I73 scrub.** `server_tools` resolves the server's env VALUES before the transport exists (pi runtime.ts:113-116); the child process receives the resolved value (a fixture server reports its own env through a tool result); an unresolvable or `!command` value is THAT server's connect failure (`Failure` carrying the named message; the `tools_for` warn line byte-exact; no child spawned — a `touch <canary>` command leaves the canary uncreated); `command`/`args` never expand. `lib/tart/mcp/stdio.rb` (the I73 `spawn_child` scrub construction) and `mcp/config.rb` are byte-identical to the base — the law composes by construction. Backed by `mcp-env-pins` (declared-RED at the base — runs=0).

**AC6. Precedence unchanged otherwise.** `<IDENTITY>_API_KEY` wins before the provider's key is consulted (an unresolvable template is never even looked at); a literal key rides verbatim (today's bytes, `$$` escapes included); settings.json's `apiKey` is reached only when the block declares none and is itself never expanded; `baseUrl` stays literal. Backed by `precedence-pins` (declared-RED at the base — runs=0).

**AC7. The zero-change bar for non-templated configs.** The full suite is 0F/0E under the frozen measurement prefix with the count a FINDING (1765 at the base; 1795 at the probe arm = +30 pins), the wire golden (BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params `d4cc39c6…`) and the seven session goldens EXACT, the seam bench OK. Lane-seat wire-golden reds are the RECORDED I105-F9 `<cwd>` pointer class (probe: BODY `36913c87…` at the lane-shaped seat, exact at the canonical seat) — the judge re-proves at the canonical seat, never amends. Backed by `suite-par`, `wire-golden`, `seam-bench` (all GREEN at the base — standing guards).

**AC8. Scope, docs, and process.** The lane's delta vs `c8d2d70` is inside the frozen 15-path touch set; the MUST-NOT files are byte-identical; the resolver has no exec surface and the loaders reference no resolver (static legs); the README's non-expansion sentence is replaced by the grammar paragraph (both fields, the named failure, `!command`), the CHANGELOG `Unreleased → Added` entry exists, the bin/tart help sentence exists; pi (the retired clone and the promoted oracle worktree) is untouched. No builder commits (`architect verify`); no push. Backed by `scope-docs` (declared-RED at the base: the resolver is missing, the old README sentence survives) + `oracle-pins` (GREEN at the base — the standing environment-static guard).

### Rehearsal declaration (pre-freeze, this session)

The twelve gates were cold-verified at BOTH arms this session. At the PROBE arm (`probe/I119-env-templates` @ `bbf5549`, staged at the canonical seat `repos/tart`, restored to `project/pi-1.6-merge` @ `c8d2d70` byte-clean after): all twelve GREEN — `RESOLVER_UNITS_OK 9 runs, 71 assertions`, `LOADER_PINS_OK legs=2` (models 1, mcp 1), `ENV_TEMPLATE_PINS_OK legs=5` (launcher 7, print 1, agent_loop 2, chat 4, subagents 1), `MCP_ENV_PINS_OK 5 runs`, `PRECEDENCE_PINS_OK 2 runs`, `WIRE_RESOLVED_SENTINEL` (`WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1`), `NAMED_FAILURE_SENTINEL` (`NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent`), `SCOPE_DOCS_OK touch_set=15 resolver_exec_free=1 loaders_resolve_free=1 docs=3`, `SUITE_PAR_OK arm=env-templates runs=1795` (0F/0E/5S, wall 38.4 s), `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…`), `SEAM_BENCH_SENTINEL`, `ORACLE_PINS_OK`. At the BASE (`repos/tart` @ `c8d2d70`, the rehearsal seat): the four standing guards GREEN (`suite-par` count-agnostic by construction, `wire-golden`, `seam-bench`, `oracle-pins`) and the eight new gates DECLARED-RED with clean discriminating lines, each measured this session: `resolver-units` → "no minitest summary (ec=1) … No such file or directory -- test/config_value_test.rb"; `env-template-pins` → "test/launcher_smoke_test.rb runs=0 below floor 5"; `mcp-env-pins` → "runs=0 below floor 4"; `loader-pins` → "test/models_test.rb runs=0"; `precedence-pins` → "runs=0 below floor 2"; `wire-resolved` → `auth="Bearer $FIREWORKS_API_KEY"` (the owner's exact defect); `named-failure` → "leg1 exit=0 … requests reached the mock: 4"; `scope-docs` → "lib/tart/config_value.rb missing". At the LANE-shaped seat (`tmp/i119/wt`) the wire-golden BODY reads `36913c87…` (TOOLS exact) — the recorded `<cwd>` class. RED discriminates; GREEN at the base is the standing guard property; BROKEN is advisory only.

```gates
- id: resolver-units
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I119 AC1 — the pure resolver's unit battery (pi's test table, template arm,
    # + the parser-letter edges), every case on an INJECTED env hash. The whole
    # file runs (no name filter); runs is a FINDING with a floor (>= 8 test
    # methods), never a target.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/config_value_test.rb 2>&1); ec=$?
    line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
    [ -n "$line" ] || { echo "FAIL resolver-units: no minitest summary (ec=$ec)"; printf '%s\n' "$out" | tail -5; exit 1; }
    printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || { echo "FAIL resolver-units: not green ($line)"; exit 1; }
    runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
    [ "$runs" -ge 8 ] || { echo "FAIL resolver-units: runs=$runs below the floor 8"; exit 1; }
    echo "RESOLVER_UNITS_OK $line (runs a FINDING; floor 8)"
  expect:
    exit_code: 0
    stdout_match: RESOLVER_UNITS_OK
- id: loader-pins
  ac: AC2
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I119 AC2 — the loaders never resolve: `Models.load` and `MCP::Config.load`
    # output carries the raw template byte-exactly (a catalog with unset vars
    # LOADS like today's). Name filter `env_template_load` (runs > 0 asserted).
    fail() { echo "FAIL loader-pins: $1"; exit 1; }
    leg() {
      out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$1" -n /env_template_load/ 2>&1); ec=$?
      line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
      [ -n "$line" ] || fail "$1 produced no minitest summary (ec=$ec)"
      runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
      [ "$runs" -ge 1 ] || fail "$1 runs=$runs — the env_template_load filter must answer > 0"
      printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || fail "$1 not green ($line)"
      echo "LEG_OK $1 $line"
    }
    leg test/models_test.rb
    leg test/mcp_test.rb
    echo "LOADER_PINS_OK legs=2"
  expect:
    exit_code: 0
    stdout_match: LOADER_PINS_OK
- id: env-template-pins
  ac: AC3
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I119 AC3/AC4 — the consumer pins by NAME FILTER: every new consumer test
    # carries `env_template` in its name; each file must answer runs > 0 (a
    # 0-run filter exits 0 clean — the vacuous-green hazard is asserted against
    # explicitly) and 0F/0E. Floors are minimums; the counts are FINDINGS.
    # Legs: launcher (in-process endpoint_facts + real-launcher subprocess pins),
    # print (the first request fails named: exit 1 + stderr), agent_loop (the
    # I60 failure trace carries the named error; the switch keeps the BOOT
    # endpoint + resolved key — pre-existing behavior HELD), chat (the /model
    # listing resolves the current provider's block; unresolvable/!command =
    # the failure row, no fetch), subagents (children inherit the resolved key).
    fail() { echo "FAIL env-template-pins: $1"; exit 1; }
    leg() {
      out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$1" -n /env_template/ 2>&1); ec=$?
      line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
      [ -n "$line" ] || { fail "$1 produced no minitest summary (ec=$ec): $(printf '%s\n' "$out" | tail -3 | tr '\n' ' ')"; }
      runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
      [ "$runs" -ge "$2" ] || fail "$1 runs=$runs below floor $2 ($line) — the env_template filter must answer > 0"
      printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || fail "$1 not green ($line)"
      echo "LEG_OK $1 $line"
    }
    leg test/launcher_smoke_test.rb 5
    leg test/print_test.rb 1
    leg test/agent_loop_test.rb 2
    leg test/chat_test.rb 3
    leg test/subagents_test.rb 1
    echo "ENV_TEMPLATE_PINS_OK legs=5 (runs are FINDINGS)"
  expect:
    exit_code: 0
    stdout_match: ENV_TEMPLATE_PINS_OK
- id: wire-resolved
  ac: AC3
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I119 AC3 — the REAL `bin/tart -p` against the hermetic MockLLMServer with a
    # pi-copied templated catalog: the mock receives `Authorization: Bearer
    # <resolved>`, never the literal template. Staged HOME (hermetic), NO
    # <IDENTITY>_API_KEY env tier (the catalog's apiKey is the ONLY key source),
    # the child env is an EXPLICIT hash (Open3 env form — nothing ambient leaks).
    # RED at the base: the literal `$FIREWORKS_API_KEY` rides the header.
    S=$(mktemp -d /tmp/t119wr.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "open3"
    require "tmpdir"
    require "fileutils"
    require "json"
    require File.expand_path("test/support/mock_llm_server", Dir.pwd)
    server = MockLLMServer.new.start
    server.script([{type: :message, content: "templated answer"}])
    begin
      Dir.mktmpdir do |home|
        FileUtils.mkdir_p(File.join(home, ".tart"))
        File.write(File.join(home, ".tart", "models.json"), JSON.generate(
          "default" => "mock/mock-1",
          "providers" => {"mock" => {"baseUrl" => server.url, "apiKey" => "$FIREWORKS_API_KEY",
            "models" => [{"id" => "mock-1"}]}}))
        env = {"PATH" => ENV.fetch("PATH", nil), "HOME" => home, "TART_IDENTITY" => "pi",
          "FIREWORKS_API_KEY" => "resolved-secret", "TART_MCP_CONFIG" => File.join(home, "absent.json")}.compact
        stdout, stderr, status = Open3.capture3(env, RbConfig.ruby, "bin/tart", "-p", "say the magic word")
        count = server.request_count # read BEFORE the drain below (captured_request_logs drains the queue)
        log = server.captured_request_logs.first
        auth = log && log[:headers]["authorization"]
        unless status.exitstatus == 0 && stdout.include?("templated answer") && auth == "Bearer resolved-secret" && count == 1
          abort "WIRE_RESOLVED_FAIL exit=#{status.exitstatus} stdout=#{stdout.inspect} " \
            "stderr=#{stderr.inspect[0, 300]} requests=#{count} auth=#{auth.inspect}"
        end
        puts "WIRE_RESOLVED_OK exit=0 auth=#{auth} requests=#{count}"
      end
    ensure
      server.stop
    end
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/probe.rb" 2>&1); ec=$?
    rm -rf "$S"
    printf '%s\n' "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL wire-resolved: probe ec=$ec (the mock did not receive the RESOLVED key)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1' || { echo "FAIL wire-resolved: sentinel missing"; exit 1; }
    echo "WIRE_RESOLVED_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: WIRE_RESOLVED_SENTINEL
- id: named-failure
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I119 AC4 — the named failure on each consumer's existing bad-key surface,
    # through the REAL launcher (subprocess, explicit env, staged HOME).
    # Leg 1 unset variable: print exit 1 + stderr == pi's exact line, NO request
    #   reaches the mock, NO fall-through to settings.json's apiKey (staged).
    # Leg 2 EMPTY-STRING variable: counts as unset (pi resolve-config-value.ts:89).
    # Leg 3 `!command`: never executed (the canary stays uncreated), never sent
    #   (no request), tart's named message.
    # Leg 4 two missing names: the plural form, deduped, first-seen order.
    # Leg 5 MCP env value unresolvable: the connect-failure surface (the warn
    #   line on stderr), the chat proceeds (exit 0, literal key), the server
    #   command NEVER spawns (a `touch <canary>` command — canary absent; the
    #   in-process Sync-wrapped mcp pins carry the connect-path spawn proof).
    # NOTE (pre-existing, OUT OF SCOPE): at the base `c8d2d70` print-mode MCP
    #   servers never connect at all (bin/tart builds tools outside a reactor;
    #   I107's Stdio#start raises) — the I119 resolution precedes that check, so
    #   the NAMED line is what the delivered arm prints here.
    S=$(mktemp -d /tmp/t119nf.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "open3"
    require "tmpdir"
    require "fileutils"
    require "json"
    require File.expand_path("test/support/mock_llm_server", Dir.pwd)
    server = MockLLMServer.new.start
    server.script([{type: :message, content: "answer"}])
    canary_dir = Dir.mktmpdir("t119nf-")
    canary = File.join(canary_dir, "canary")
    failures = []
    line = ->(names) { "Failed to resolve API key for provider \"mock\" from environment variable#{'s' if names.size > 1}: #{names.join(', ')}\n" }
    boot = lambda do |home, extra|
      env = {"PATH" => ENV.fetch("PATH", nil), "HOME" => home, "TART_IDENTITY" => "pi",
        "TART_MCP_CONFIG" => File.join(home, "absent.json")}.merge(extra).compact
      Open3.capture3(env, RbConfig.ruby, "bin/tart", "-p", "say the magic word")
    end
    catalog = lambda do |key|
      JSON.generate("default" => "mock/mock-1",
        "providers" => {"mock" => {"baseUrl" => server.url, "apiKey" => key, "models" => [{"id" => "mock-1"}]}})
    end
    command_line = "Failed to resolve API key for provider \"mock\": \"!command\" values are not supported — " \
      "use a \"$VAR\" or \"${VAR}\" reference or the <IDENTITY>_API_KEY environment override\n"
    begin
      Dir.mktmpdir do |home|
        FileUtils.mkdir_p(File.join(home, ".tart"))
        File.write(File.join(home, ".tart", "settings.json"), JSON.generate("apiKey" => "settings-key-must-not-fall-through"))
        models = File.join(home, ".tart", "models.json")
        File.write(models, catalog.call("$FIREWORKS_API_KEY"))
        stdout, stderr, status = boot.call(home, {})
        failures << "leg1 exit=#{status.exitstatus} stdout=#{stdout.inspect} stderr=#{stderr.inspect}" unless
          status.exitstatus == 1 && stdout.empty? && stderr == line.call(["FIREWORKS_API_KEY"])
        stdout, stderr, status = boot.call(home, {"FIREWORKS_API_KEY" => ""})
        failures << "leg2 exit=#{status.exitstatus} stderr=#{stderr.inspect}" unless
          status.exitstatus == 1 && stderr == line.call(["FIREWORKS_API_KEY"])
        File.write(models, catalog.call("!touch #{canary}"))
        stdout, stderr, status = boot.call(home, {})
        failures << "leg3 exit=#{status.exitstatus} stderr=#{stderr.inspect} canary=#{File.exist?(canary)}" unless
          status.exitstatus == 1 && stderr == command_line && !File.exist?(canary)
        File.write(models, catalog.call("$A_KEY$B_KEY$A_KEY"))
        stdout, stderr, status = boot.call(home, {})
        failures << "leg4 exit=#{status.exitstatus} stderr=#{stderr.inspect}" unless
          status.exitstatus == 1 && stderr == line.call(["A_KEY", "B_KEY"])
        failures << "requests reached the mock: #{server.request_count}" unless server.request_count == 0
        # Leg 5 — MCP: the chat key is a literal; the server env names a missing var.
        File.write(models, catalog.call("k"))
        File.write(File.join(home, "mcp.json"), JSON.generate("mcpServers" => {"probe" =>
          {"command" => "touch", "args" => [canary], "env" => {"TOKEN" => "$MCP_MISSING"}}}))
        stdout, stderr, status = boot.call(home, {"TART_MCP_CONFIG" => File.join(home, "mcp.json")})
        want = "tart: mcp server \"probe\" failed to connect: " \
          "Failed to resolve MCP server \"probe\" env \"TOKEN\" from environment variable: MCP_MISSING\n"
        failures << "leg5 exit=#{status.exitstatus} stdout=#{stdout.inspect} stderr=#{stderr.inspect} canary=#{File.exist?(canary)}" unless
          status.exitstatus == 0 && stdout == "answer\n" && stderr == want && !File.exist?(canary)
        failures << "leg5 requests=#{server.request_count}" unless server.request_count == 1
      end
    ensure
      server.stop
      FileUtils.rm_rf(canary_dir)
    end
    abort "NAMED_FAILURE_FAIL #{failures.join(' | ')}" unless failures.empty?
    puts "NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/probe.rb" 2>&1); ec=$?
    rm -rf "$S"
    printf '%s\n' "$out" | tail -4
    [ "$ec" -eq 0 ] || { echo "FAIL named-failure: probe ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -q 'NAMED_FAILURE_OK legs=5' || { echo "FAIL named-failure: sentinel missing"; exit 1; }
    echo "NAMED_FAILURE_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: NAMED_FAILURE_SENTINEL
- id: mcp-env-pins
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I119 AC5 — the MCP env-value pins (name filter `env_template`; runs > 0
    # asserted): a templated server env value resolves at CONNECT and reaches the
    # child (the env-dump child fixture pattern); an unresolvable value and a
    # `!command` value are the connect-failure surface (Failure carrying the named
    # message; no child spawned — the canary); a literal `command` never expands;
    # `MCP::Config.load` output carries the raw template (the loader untouched).
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/mcp_test.rb -n /env_template/ 2>&1); ec=$?
    line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
    [ -n "$line" ] || { echo "FAIL mcp-env-pins: no minitest summary (ec=$ec)"; printf '%s\n' "$out" | tail -5; exit 1; }
    runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
    [ "$runs" -ge 4 ] || { echo "FAIL mcp-env-pins: runs=$runs below floor 4 ($line)"; exit 1; }
    printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || { echo "FAIL mcp-env-pins: not green ($line)"; exit 1; }
    echo "MCP_ENV_PINS_OK $line"
  expect:
    exit_code: 0
    stdout_match: MCP_ENV_PINS_OK
- id: precedence-pins
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I119 AC6 — precedence unchanged otherwise: the <IDENTITY>_API_KEY env tier
    # wins BEFORE the provider's raw key is consulted; a literal key rides
    # verbatim (today's bytes); settings.json's apiKey is reached ONLY when the
    # provider block declares none (and is itself never expanded); baseUrl and
    # the other catalog fields stay literal. Name filter `env_template_precedence`
    # (runs > 0 asserted).
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/launcher_smoke_test.rb -n /env_template_precedence/ 2>&1); ec=$?
    line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
    [ -n "$line" ] || { echo "FAIL precedence-pins: no minitest summary (ec=$ec)"; printf '%s\n' "$out" | tail -5; exit 1; }
    runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
    [ "$runs" -ge 2 ] || { echo "FAIL precedence-pins: runs=$runs below floor 2 ($line)"; exit 1; }
    printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || { echo "FAIL precedence-pins: not green ($line)"; exit 1; }
    echo "PRECEDENCE_PINS_OK $line"
  expect:
    exit_code: 0
    stdout_match: PRECEDENCE_PINS_OK
- id: suite-par
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I119 AC7 — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t119cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t119cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T119_CACHE:-$PWD/t119cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
    if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
      echo "CACHE_HIT key=$ck_k"
      pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
    else
      echo "CACHE_MISS key=$ck_k"
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
      pec=$?
      echo "$pec" > "$ck_e"
      pout=$(cat "$ck_t")
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=env-templates runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: wire-golden
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I119 AC7 — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t117 -> t119 out-dirs) and this header. Lane-seat BODY reds are
    # the recorded I105-F9 <cwd> pointer class — re-prove at the canonical seat,
    # never amend.
    # Carried from I114's frozen fence, AMENDED per the I114 verdict's
    # STANDING FIX (the pointer-derived-literal class, third strike:
    # I107/J1 base-root-pin, I102 BODY absolute-prefix, I114
    # oracle-package-dir): the body digester now PATH-NORMALIZES the
    # running oracle's package dir out of the <docs> triple before
    # hashing, resolving the pointer through tart's OWN
    # SystemPrompt.pi_package_dir on the rig's DEFAULT oracle — the
    # literal survives every future repin that moves the oracle install
    # path (proved by the alt-install-path simulation at freeze time).
    # The normalized literal d7bb1b19 (measured cold twice at 72f8598,
    # two different out dirs) SUPERSEDES the raw 1497b893 docket literal;
    # the <cwd> seat pointer stays the I105-F9 same-path-swap
    # adjudication (unchanged). TOOLS/params/session literals unchanged.
    # Private-tmux prefix + BOTH rail kill switches + HERDR_*/detection
    # scrubs.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    # I118 amendment: the override is set ONLY when the lock carries a GIT
    # section (the standing base at rehearsal); at the delivered arm the
    # published lock makes bundler ignore it anyway — never setting it is
    # the fork-independence proof.
    if grep -q "^GIT" Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t119tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t119-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t119-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t119-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t119-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t119-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t119sg.XXXXXX)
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
    sgout=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/sg.rb" 2>&1); sgec=$?
    rm -rf "$S"
    printf '%s\n' "$sgout" | tail -2
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden probe ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q 'SESSION_GOLDEN_OK' || { echo "FAIL wire-golden: session sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: seam-bench
  ac: AC7
  cwd: repos/tart
  timeout: 120
  cmd: |
    # ARCHITECT.md's per-repo verification gate, second leg: the seam bench.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL seam-bench: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | tail -1 | grep -q '^SEAM_BENCH_OK' || { echo "FAIL seam-bench: no SEAM_BENCH_OK"; exit 1; }
    echo "SEAM_BENCH_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SEAM_BENCH_SENTINEL
- id: scope-docs
  ac: AC8
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I119 AC8 — scope + the static laws + docs, judged from the tree itself.
    # (a) the lane's delta vs the base `c8d2d70` (tracked diff + untracked files,
    #     the disposable t<N>cache/ scratch excluded) is INSIDE the frozen touch
    #     set — `architect verify` enforces the same bound from the lanes block;
    #     this gate is the judge's cold re-proof;
    # (b) the headline MUST-NOT files are byte-identical to the base;
    # (c) the resolver has NO exec surface (the `!command` cut is structural:
    #     no system/exec/spawn/popen/backtick/Open3 in non-comment lines);
    # (d) the loaders never resolve (no ConfigValue reference in models.rb /
    #     mcp/config.rb — resolution lives at the consumers only);
    # (e) docs: the README's non-expansion sentence is REPLACED by the grammar
    #     paragraph (both fields, `!command` named), CHANGELOG Unreleased→Added
    #     carries the entry, the bin/tart help carries the one sentence.
    BASE=c8d2d70
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    touch_set="lib/tart/config_value.rb bin/tart lib/tart/agent/chat.rb lib/tart/render/chat.rb lib/tart/mcp.rb README.md CHANGELOG.md test/config_value_test.rb test/launcher_smoke_test.rb test/print_test.rb test/agent_loop_test.rb test/chat_test.rb test/mcp_test.rb test/subagents_test.rb test/models_test.rb"
    delta=$(git diff --name-only "$BASE" -- .)
    delta="$delta $(git status --porcelain | grep '^??' | cut -c4-)"
    outside=""
    for f in $delta; do
      case "$f" in t[0-9]*cache/*) continue ;; esac
      found=0
      for t in $touch_set; do [ "$f" = "$t" ] && found=1; done
      [ "$found" = 1 ] || outside="$outside $f"
    done
    [ -z "$outside" ] || fail "delta outside the frozen touch set:$outside"
    git diff --quiet "$BASE" -- lib/tart/schemas lib/tart/settings.rb lib/tart/models.rb lib/tart/models/vendored.rb lib/tart/mcp/stdio.rb lib/tart/mcp/config.rb lib/tart/subagents lib/tart/agent/loop.rb lib/tart/print.rb Gemfile Gemfile.lock tart.gemspec test/shapes_test.rb test/settings_test.rb test/env_hermeticity_test.rb || fail "a MUST-NOT file moved vs $BASE"
    [ -f lib/tart/config_value.rb ] || fail "lib/tart/config_value.rb missing"
    if grep -v '^[[:space:]]*#' lib/tart/config_value.rb | grep -nE '(^|[^a-zA-Z_.])(system|exec|spawn|popen)[[:space:]]*\(|`|Open3|Process\.spawn|IO\.popen' ; then fail "the resolver carries an exec surface"; fi
    if grep -n 'ConfigValue' lib/tart/models.rb lib/tart/mcp/config.rb; then fail "a loader references the resolver (resolution must live at the consumers)"; fi
    grep -q 'references are NOT expanded' README.md && fail "the old README non-expansion sentence survives (rewrite in place)"
    grep -q '"\$VAR"' README.md || fail "README does not document the \$VAR form"
    grep -q '\${VAR}' README.md || fail "README does not document the \${VAR} form"
    grep -q '!command' README.md || fail "README does not name the !command cut"
    grep -q 'mcp.json' README.md || fail "README does not name the second field"
    awk '/^## Unreleased/{u=1} /^## 0\.2\.2/{u=0} u' CHANGELOG.md | grep -q '"\$VAR"' || fail "CHANGELOG Unreleased carries no env-template entry"
    grep -q '\${VAR}' bin/tart || fail "the bin/tart help sentence is missing"
    echo "SCOPE_DOCS_OK touch_set=$(echo $touch_set | wc -w | tr -d ' ') resolver_exec_free=1 loaders_resolve_free=1 docs=3"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: oracle-pins
  ac: AC8
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I119 AC8 — carried verbatim from I118's frozen fence (the standing
    # environment-static guard: pi is the read-only oracle).
    # The retirement + promotion guard (GREEN at base, judge re-proves): the
    # retired v1.1.0 pin NEVER moved and its I67-built dist is BYTE-STABLE
    # (retirement != deletion — the worktree-oracle law), the promoted
    # oracle-v1.6.0 branch == tag v1.6.0 and is LOCAL-ONLY (never pushed),
    # the worktree sits ON that branch and its built cli.js boots 1.6.0, and
    # repos/pi local main stays at the I67 freeze. All paths absolute (the
    # FORK-precedent law — this gate runs from any seat incl. the
    # lane-worktree remap).
    S=/Users/eric/architect/spaces/20261009-pi-port
    PI=$S/repos/pi
    WT=$S/build/pi-oracle-v1.6.0
    CAN=$WT/packages/coding-agent/dist/bundle/cli.js
    RET=$PI/packages/coding-agent/dist/bundle/cli.js
    fail() { echo "FAIL oracle-pins: $1"; exit 1; }
    [ "$(git -C "$PI" branch --show-current)" = "oracle-v1.1.0" ] || fail "repos/pi HEAD moved off the retired pin branch"
    [ "$(git -C "$PI" rev-parse HEAD)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "retired pinned HEAD moved"
    [ "$(git -C "$PI" rev-parse oracle-v1.1.0)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "oracle-v1.1.0 branch moved"
    [ -z "$(git -C "$PI" status --porcelain -uno)" ] || fail "repos/pi tracked tree dirty"
    [ "$(git -C "$PI" rev-parse main)" = "f1b2e77f5b13b2a199b1052cb79c235451afe7d7" ] || fail "repos/pi local main moved (I67 froze f1b2e77f)"
    [ "$(git -C "$PI" rev-parse oracle-v1.6.0)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "promoted branch != tag v1.6.0"
    git -C "$PI" branch -r | grep -q 'oracle-v1.6.0' && fail "promoted branch exists on a remote (pushed!)"
    [ "$(git -C "$WT" rev-parse HEAD)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "the candidate worktree moved off oracle-v1.6.0"
    [ -x "$CAN" ] || fail "promoted cli.js missing/not executable (rebuild IN THE WORKTREE ONLY: npm ci && npm run build at build/pi-oracle-v1.6.0 — NEVER in repos/pi)"
    v=$(env -u PI_PACKAGE_DIR node "$CAN" --version 2>/dev/null)
    [ "$v" = "1.6.0" ] || fail "promoted cli.js --version said '$v' (PI_PACKAGE_DIR hazard: I67 — strip it)"
    [ -x "$RET" ] || fail "the retired v1.1.0 dist cli.js is GONE (retirement is byte-stable, never deletion)"
    rv=$(env -u PI_PACKAGE_DIR node "$RET" --version 2>/dev/null)
    [ "$rv" = "1.1.0" ] || fail "the retired dist no longer boots 1.1.0 (said '$rv')"
    n=$(find "$PI/packages/coding-agent/dist" -type f | wc -l | tr -d ' ')
    [ "$n" = "1070" ] || fail "retired dist file census moved: $n != 1070"
    d=$(find "$PI/packages/coding-agent/dist" -type f -exec shasum -a 256 {} + | sort -k2 | shasum -a 256 | cut -d' ' -f1)
    [ "$d" = "c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411" ] || fail "retired dist BYTES moved (tree digest $d)"
    echo "ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1"
  expect:
    exit_code: 0
    stdout_match: ORACLE_PINS_OK
```

## Builder Prompt

### core

# I119 env-templates — lane `core` (repo tart)

You are the builder for ONE lane of iteration `env-templates`: port pi's `$ENV`
template resolution for config values into tart for exactly two fields —
models.json `providers.<id>.apiKey` and mcp.json server `env` VALUES — resolved
AT USE (never at load), with an unresolvable template a NAMED failure that never
falls through to another key, and the `!command` arm CUT (owner ruling). The lane
worktree is cut at `project/pi-1.6-merge` @ `c8d2d70`; your deliverable is the
WORKING-TREE state of that worktree: a new pure resolver `lib/tart/config_value.rb`,
the four consumer seams, the pin battery, the docs. pi is the READ-ONLY oracle
(`repos/pi` v1.1.0 and `build/pi-oracle-v1.6.0` v1.6.0 — the resolve-config-value.ts
file is byte-identical in both; cite its line numbers in why-comments).

## The operating rules (the lane-prompt template — verbatim)

Execute the architect spec below. Operating rules:

PHASE 0 — Before any code: reply with your plan and EVERY disagreement you have
with this spec, with reasons, citing real files in this repo. Silent compliance
is a failure. Silent scope additions are a failure. If you have no
disagreements, state what you checked before concluding the spec is sound.
Verify the named APIs/formats/versions against the live dependencies before
planning around them.

PHASE 1 — Treat the shared contracts (schemas/interfaces) named in the spec,
and the repo's existing public interfaces, as FROZEN: do not change them —
other lanes depend on them. You have no access to the space's architecture/
directory; the architect owns it. The ACCEPTANCE CRITERIA below are frozen —
verify your work against them; never weaken or work around them. If an AC's
letter can only be satisfied by making the artifact worse than the property the
AC asserts, build the right thing and raise the conflict in your report — name
the AC, the conflict, and the evidence. This is not permission to skip work or
weaken a criterion: the conflict is reported, never silently resolved.

PHASE 2 — Build YOUR LANE ONLY: exactly the files listed in BOUNDARIES. You
are one of several parallel lane agents working in isolated worktrees; files
outside your lane belong to other agents — touching them fails your lane.
No placeholder implementations — search the codebase before implementing;
full implementations only. Write IDIOMATIC, house-consistent code: read the
neighbouring code and match its conventions (naming, guards, predicates,
error/persistence idioms, the language's expressive collection/enumerable
forms); well-factored and DRY-ish; terse but clear; pragmatic, not clever — the
smallest change that does the job, no abstraction it doesn't need. Consistency
with the surrounding code is part of correctness here: a change that works but
fights the house style (or introduces an inconsistency a careful reader of this
repo would never write) is not done. Tests stay simple and terse, exercising
public behavior, no mock/stub of the class under test. Verify your work by
running the acceptance criteria's gate commands and record the verbatim output. Do NOT commit and do NOT run any
git write command (commit/add/branch/reset/checkout) — the architect commits
and merges after verification, and verifies you made no commits. Do NOT delete
lock files or escalate privileges if a command fails; record the exact error
and continue. Do NOT use `run_in_background` (or shell `&`) for your own work —
this process terminates when you end your turn and reaps its own children, so
backgrounded work is SIGTERMed and its output lost while the run still exits
0; run long commands serially in the foreground instead. Give every
potentially long command an explicit timeout; if a
runtime will not start unattended (interactive prompt, server with no timeout),
record the exact failure in your report and route around it — never busy-wait
or retry in a loop. The one sanctioned exception is a deliberate wait on a
detached process this lane itself launched: end that phase at
`STATUS: SWEEP_RUNNING` (pid + run dir) per `### Long-running sweep` in
dispatch.md, instead of polling for it to finish — this clause still forbids
retry loops and sitting on an unattended runtime with no timeout. When done, write your report to the scratch file given to
you, build/<id>-<lane>/report.md (an absolute path outside your worktree),
with RAW results only — tables, numbers, command output — no interpretation, no
"promising". Every status claim must be backed by a command result from this
run. Keep the report compact — tables and numbers, not prose. Do not title the
report — the architect's tooling supplies the `### <lane>` heading when it
transcribes; keep any headings inside the report at `###` or deeper. End it with
exactly one status line: STATUS: COMPLETE | COMPLETE_WITH_CONCERNS (list them)
| BLOCKED (exact blocker + what you tried). Verdicts belong to the architect
and the human. Persist until your lane is fully handled end-to-end; do not stop
at analysis or partial fixes.

Your scratch report path (the template's "scratch file given to you"):
`/Users/eric/architect/spaces/20261009-pi-port/build/I119-env-templates-core/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER touch `repos/pi`, `build/pi-oracle-v1.6.0`,
  `repos/fast-llm`, the fork repo, or any remote.
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- Every seam edit is an EXACTLY-ONCE change at the named line ranges; a count ≠ 1
  means the source drifted — STOP and report a PHASE 0 disagreement.
- House style: port pi's semantics verbatim with line citations in why-comments
  (the I46/I27 idiom); the smallest change that does the job; no abstraction the
  seam does not need; tests terse, exercising public behavior, INJECTED env hashes
  (never `ENV` in units), no live API; every long command an explicit timeout.

## May touch (the frozen 15-path set — exactly; `architect verify` enforces it)

lib/tart/config_value.rb   (NEW)
bin/tart
lib/tart/agent/chat.rb
lib/tart/render/chat.rb
lib/tart/mcp.rb
README.md
CHANGELOG.md
test/config_value_test.rb  (NEW)
test/launcher_smoke_test.rb
test/print_test.rb
test/agent_loop_test.rb
test/chat_test.rb
test/mcp_test.rb
test/subagents_test.rb
test/models_test.rb

## Must NOT touch (byte-identical to `c8d2d70`)

- `lib/tart/schemas/*`, `lib/tart/settings.rb`, `lib/tart/models.rb`,
  `lib/tart/models/vendored.rb`, `lib/tart/models/listing.rb` — the loaders and the
  listing transport NEVER resolve (a template is a plain string; the catalog stays
  byte-untouched).
- `lib/tart/mcp/stdio.rb` (the I73 scrub construction in `spawn_child` is untouched
  — not even extended), `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`,
  `lib/tart/render/model_menu.rb` (the failure row stays fixed text).
- `lib/tart/agent/loop.rb`, `lib/tart/subagents/*`, `lib/tart/print.rb`,
  `lib/tart/identity.rb`, `lib/tart/tools/*`, `lib/tart.rb` (the new module is
  `require_relative`d from its consumers — the I73 `child_env.rb` idiom).
- `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `test/shapes_test.rb`,
  `test/settings_test.rb`, `test/env_hermeticity_test.rb`, `test/models_listing_test.rb`,
  `test/flow_test.rb`, `test/support/*`; every wire/session golden literal.
- Do NOT change the `/model` switch's endpoint behavior (the endpoint is boot-fixed
  across a switch — pre-existing, HELD and pinned here; the named follow-up is
  `endpoint-follows-switch`). Do NOT fix the pre-existing print-mode MCP reactor
  defect (`bin/tart` builds tools outside a reactor; I107's `Stdio#start` raises) —
  record it, do not touch it.

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed this session at the
  LOCAL probe `probe/I119-env-templates` @ `bbf5549` (the tart object store; checked
  out at `tmp/i119/wt` in the space — read-only reference, never copy blindly: the
  spec's contract governs, the probe is one valid shape). Measured there: the suite
  **1795 runs / 0F / 0E / 5S, wall ≈38 s** (= the base's 1765 + 30 pins: 9 units +
  7 launcher + 1 print + 2 agent_loop + 4 chat + 5 mcp + 1 subagents + 1 models —
  the counts are FINDINGS, never targets); the wire golden BODY `d7bb1b19…` EXACT at
  the canonical seat; all twelve frozen gates GREEN at the probe arm.
- At the LANE seat the wire-golden gate reads RED on the recorded I105-F9 `<cwd>`
  pointer class (BODY `36913c87…` at the probe's worktree seat, TOOLS exact) — quote
  it in your report, do NOT chase or amend it; the judge re-proves at the canonical seat.
- At the BASE `c8d2d70` the eight new gates are RED (the spec's rehearsal declaration
  quotes each line) — your arm must turn them GREEN with nothing else red.

## Hazards (read first — every one struck at the probe)

1. Do NOT add a keyword parameter to `Mcp.tools_for` — `test/flow_test.rb:201` passes a
   bare Hash positionally and Ruby binds it as keywords (ArgumentError). The `env:`
   injection lives on `Mcp.server_tools(name, config, used:, env: ENV)` ONLY.
2. `MockLLMServer#captured_request_logs` DRAINS the queue — read `request_count` BEFORE
   draining it.
3. A `to_sym`'d env name read against a String-keyed env hash is nil — look names up
   with String keys; every unit asserts on a String-keyed hash.
4. `ConfigValue.resolve!` RAISES — at the boot seam hold the instance with `rescue
   ConfigValue::Error => e`; in tests `assert_raises(...) { … }` returns the instance.
5. `summary_chat.step` returns nil without a request when the conversation is complete —
   add a user message before asserting its raise.
6. The old README sentence ("references are NOT expanded") must be GONE (the gate greps
   its absence) and the new tokens PRESENT (`"$VAR"`, `${VAR}`, `!command`, `mcp.json`).
7. The `<<~USAGE` heredoc in bin/tart interpolates `` only — write `"${VAR}"`
   literally there.
8. `/bin/sh` has no `set -e`; no `case` inside `$( )`; heredoc terminators at column 0.
9. No wall-clock asserts anywhere; the suite is PARALLEL-ONLY; `t119cache/` is disposable
   scratch (delete it before reporting if it exists).
10. Do NOT run `bundle config set`; do NOT `git commit` (even in scratch) — a signed
   commit hangs without the agent socket; you never commit anyway.

## Verification (exact — run from your lane worktree)

- Full suite (the standing prefix; ~40 s): `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`; then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N`.
- Per-file pins (each must answer runs > 0 — a 0-run filter exits 0 clean): `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /env_template/` for launcher_smoke/print/agent_loop/chat/subagents/mcp; `-n /env_template_load/` for models + mcp; the whole `test/config_value_test.rb` (no filter).
- The frozen gates live in the Acceptance Criteria section of the arch file (you cannot read `architecture/` — their bodies are reproduced in the Specification's "Tool guidance" and the pin inventory; the judge re-runs them). Run the twelve gate bodies from YOUR seat after the build; all new ones GREEN; quote every sentinel + leg line verbatim in the report.
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## The frozen Specification (verbatim from the arch file)


- **Objective.** Port pi's `$ENV` template resolution for config values into tart for exactly the two carried fields pi expands — models.json `providers.<id>.apiKey` and mcp.json `mcpServers.<name>.env.<KEY>` values — so a pi-copied catalog with `"$FIREWORKS_API_KEY"` works in tart instead of sending the literal template as a credential (BRIEF §8: parity flows through FEATURES; the owner's daily driver is the oracle). Resolution happens AT USE, never at load (the catalog stays byte-untouched); an unresolvable template is a NAMED failure with pi's exact strings that never falls through to another key; the `!command` arm is CUT (owner ruling 2026-11-23 — BRIEF §5: the one itemized deviation). A new pure resolver `lib/tart/config_value.rb` (env injected) + the four consumer seams, nothing else. Closes I46 OQ-3.

- **Output format.** The builder's report (`build/I119-env-templates-core/report.md`) quotes RAW results only: the twelve gate outputs from ITS OWN seat (verbatim sentinel lines + every leg line), the suite tail (`PARALLEL_OK`/`COVERAGE_OK` lines verbatim), the per-file `env_template` pin counts, any lane-seat red itemized against the recorded classes (the wire-golden `<cwd>` pointer), the PHASE 0 section, a STATUS line. No commits (the CLI owns commits; the worktree arrives dirty).

- **Tool guidance (exact; cold-verified at the base `c8d2d70` and at the probe arm `bbf5549` this session).** Working dir `repos/tart` (the lane worktree at provision time). The suite prefix per the I118 digest: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`; run `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (parallel-only; ~38 s at the probe arm; the `t119cache/` scratch dir is disposable — delete it before reporting if it exists). Single-file legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /env_template/` (assert runs > 0 — a 0-run filter exits 0 clean). `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`. The frozen gates are in the Acceptance Criteria section (run them from your seat; the eight new ones must be GREEN at your arm; `wire-golden` may red at the lane seat on the recorded `<cwd>` class — quote it, do not chase it). NO `bundle config set`; no gem/lock changes. Every long command an explicit timeout.

#### §A The resolver — `Tart::ConfigValue` (`lib/tart/config_value.rb`, NEW; module_function, pure, env injected)

- **API (frozen — five module functions + three error classes):**
  - `ConfigValue.command?(config) -> Boolean` — pi `parseConfigValueReference` :80-83: `config.start_with!("!")`. Nothing else is the form (`"$!literal"` is an escape).
  - `ConfigValue.env_var_names(config) -> [String]` — pi :92-99 + :121-123: the template's env names, deduped, first-seen order; `[]` for a command value.
  - `ConfigValue.resolve(config, env:) -> String | nil` — pi `resolveConfigValueUncached` :221-227 MINUS the command arm: the resolved String, or nil when any name is unset OR empty (:89, :101-113). A command value answers nil — NEVER executes anything. A value with no `$` resolves to itself byte-exact.
  - `ConfigValue.resolve!(config, description, env:) -> String` — pi `resolveConfigValueOrThrow` :229-251: `resolve`, then raises — `ConfigValue::UnresolvedError` with pi's EXACT strings: ONE missing name `Failed to resolve #{description} from environment variable: #{name}`; more `Failed to resolve #{description} from environment variables: #{names.join(", ")}` (the MISSING names only — resolved names excluded — deduped, first-seen; pi :126-128, :242-247); a command value raises `ConfigValue::CommandConfigValueError` with tart's named message (below). The :250 fall-through `Failed to resolve #{description}` is unreachable — include or omit (no observable difference).
  - `ConfigValue::Error < StandardError` (the rescue family), `UnresolvedError < Error`, `CommandConfigValueError < Error`.
- **The grammar (pi `parseConfigValueTemplate` :28-78, ported letter for letter; every case below is oracle-verified — Grounds §2):** `$VAR` → the name is the longest `[A-Za-z_][A-Za-z0-9_]*` prefix of what follows (`/\A[A-Za-z_][A-Za-z0-9_]*/`, :66-71); `${VAR}` resolves ONLY when the braced text is a FULL valid name (`/\A[A-Za-z_][A-Za-z0-9_]*\z/`, :48-64) — `${VAR:-default}`, `${1DIGIT}`, `${}`, `${ }`, `${L }`, `${ L}` are LITERAL; an unclosed `${` is a literal `$` followed by the rest (so `"${L"` stays `"${L"`); `$$` → `$` and `$!` → `!` (:42-46); a `$` before anything else is a literal `$` (:73-74 — `"$1"`, `"$-"`, `"$ "`, `"a$"`, `"$"`); `"${L}}"` → `"left}"`; `"$L$"` → `"left$"`. The internal shape (a flat Array of String literals + env names) is the builder's; the observable table is the contract. Why-comments cite the pi line numbers (the I46/I27 idiom).
- **The env law (Grounds OQ-1):** the injected hash is the ONLY source — `env[name]` nil or empty ⇒ unresolvable. Never `ENV` inside the resolver; the consumer seams pass `ENV` (default).
- **The `!command` cut — tart's message, frozen byte-exact:**
  `Failed to resolve {description}: "!command" values are not supported — use a "$VAR" or "${VAR}" reference or the <IDENTITY>_API_KEY environment override`
  (an em dash; the command text is NOT echoed). `resolve` on a command value answers nil WITHOUT executing — no `system`/`exec`/`spawn`/`popen`/backtick/`Open3` anywhere in the file (the `scope-docs` gate greps non-comment lines).
- **Port note (verified):** JS `$` without `m` matches only at end-of-input (probed: `"FOO\n"` → false) ≡ Ruby `\z`; no divergence. A Symbol-vs-String env-key slip (a `to_sym`'d name looked up in a String-keyed hash reads nil) is the one implementation trap — the probe hit it; every unit asserts on a String-keyed hash.

#### §B The consumer seams — resolution where the RAW value is consulted, nowhere else

- **B1 `bin/tart` `endpoint_facts(models, boot, identity:, resolved:, env: ENV)` → `{api_key:, api_base:, api_key_error:}` (Grounds §3):** `key = env[<IDENTITY>_API_KEY]` (the env tier wins BEFORE the block is consulted — unchanged); when that is nil and the provider block declares an apiKey, the BLOCK's raw value resolves HERE: `begin key = ConfigValue.resolve!(provider.api_key, "API key for provider \\"#{boot.provider}\\"", env:) rescue ConfigValue::Error => e; error = e end` — an unresolvable template or a `!command` value yields `api_key: nil` + `api_key_error: <the named error>` and does NOT fall through to `resolved.api_key` (settings' apiKey is reached ONLY when the block declares none — today's chain, unchanged, and is itself never expanded). `api_base` unchanged (`env[<IDENTITY>_API_BASE] || provider&.base_url || resolved.api_base` — `baseUrl` NEVER expands). `require_api_key` (:701-706) is UNTOUCHED (a template is a non-nil configured key; pi's `check` treats an unresolvable one as not-configured, but tart's boot gate only aborts on nil — the failure moves to the request, B2).
- **B2 `build_chat(models, boot, identity:, resolved:, env: ENV)` (bin/tart :922-927):** the client is built with `endpoint[:api_key]` (nil when unresolvable — the gem sends no Authorization; NOTHING can reach the wire because of B3) and `Agent::Chat.new(client:, model_id:, provider_key:, endpoint:, request_error: endpoint[:api_key_error])`. All three existing `endpoint_facts` call sites (print `:300`, the surface `:453-454`, the subagents Manager `:473-475` + print `:324` via `chat.endpoint`) read the resolved hash unchanged — the surface's fallback tier and the Manager's child env (`manager.rb:758-759`, UNTOUCHED) therefore carry the resolved key.
- **B3 `lib/tart/agent/chat.rb` — the ONE kwarg:** `initialize(..., request_error: nil)` stored as `@request_error`; `step` raises it right AFTER the `return nil if complete?` guard and BEFORE `@client.stream` (no request, no key needed ⇒ no raise — pi resolves per request); `summary_chat` passes `request_error: @request_error` (the compaction summary chat fails the same way). The raise lands in the loop's existing `rescue StandardError` (`agent/loop.rb:752-757`) → `record_terminal_error` → the I60 failure trace: interactive = the error row; print = `error_exit` → `stderr.write(message)`, exit 1. `lib/tart/agent/loop.rb` UNTOUCHED.
- **B4 `lib/tart/render/chat.rb` — the `/model` live listing:** `initialize(..., env: ENV)` → `@env` (the surface's ONLY env read; the launcher need not pass it). In `listing_endpoint_parts` (:2805-2817) the BLOCK key resolves at this use: `key = block_key.nil? ? @endpoint&.fetch(:api_key, nil) : ConfigValue.resolve!(block_key, "API key for provider \\"#{current_model_ref.provider}\\"", env: @env)` — the threaded boot endpoint key is reached ONLY when the block declares none and is NEVER re-resolved (a resolved secret may hold `$`). `spawn_listing_fetch` gains `rescue ConfigValue::Error` → `@menu&.listing_failed!` + `signal_state_change` + `@kernel.request_draw` (the same landing as `merge_listing`'s failure arm) — NO fetch, never the literal, never the boot key substituting (Grounds OQ-3). `lib/tart/models/listing.rb` and `model_menu.rb` UNTOUCHED.
- **B5 `lib/tart/mcp.rb` — `server_tools(name, config, used:, env: ENV)`:** before `Stdio.new`, the server's env VALUES resolve — `config[:env]&.to_h { |k, v| [k, ConfigValue.resolve!(v, "MCP server \\"#{name}\\" env \\"#{k}\\"", env:)] }` — inside a `begin … rescue ConfigValue::Error => e; Failure(e) end` around the connect (the FIRST failing key names the failure); the resolved hash rides to `Stdio.new(env:)` exactly where the raw one did. `tools_for(servers)` keeps its signature BYTE-IDENTICAL (Grounds §8 — a bare-Hash positional caller exists at `test/flow_test.rb:201`; adding a keyword there breaks it) and its warn line carries the named message (`tart: mcp server "<name>" failed to connect: Failed to resolve MCP server "<name>" env "<KEY>" from environment variable: <NAME>`). `config[:command]`/`args`/`cwd` NEVER expand (a literal `$VAR` command fails to spawn — the ENOENT/"connection closed" failure surface, today's). `lib/tart/mcp/stdio.rb` (the I73 scrub construction at :146-147) and `lib/tart/mcp/config.rb` are UNTOUCHED — the law composes by construction (Grounds §6).

#### §C The `/model` switch leg — HELD, not changed (Grounds §4, ruling A)

After a `/model` switch to another provider: the wire keeps the BOOT provider's endpoint and its RESOLVED key (the Client is immutable; the switch swaps the wire model + provider metadata only — pre-existing since I52, unrelated to templates); the summary chat and subagent children likewise; the listing resolves the SWITCHED provider's block at the next menu open (B4). PIN this explicitly as held (`test/agent_loop_test.rb` + `test/chat_test.rb` below) so the judge can tell "held" from "changed". `switch_model` threading is NOT in this entry; `endpoint-follows-switch` is the named follow-up.

#### §D Tests (the pin inventory; every new consumer test name carries `env_template` — the stable name-filter token; injected env hashes, never `ENV` in units; no live API)

- **NEW `test/config_value_test.rb`** (≥ 8 test methods; the whole file is the gate's leg): pi's own table (template arm) + the §A edge table + the two-source negative (a name present in the real `ENV` resolves to nil through `env: {}` — set/delete a uniquely-named key in `ensure`) + `env_var_names` dedupe + the `resolve!` string shapes (singular, plural, resolved-names-excluded, the MCP description, empty-counts-as-missing) + the `!command` cut (`resolve` → nil and `resolve!` → the tart message, a `!touch <canary>` leaves the canary uncreated). Floor 8 methods; the count is a FINDING.
- **`test/launcher_smoke_test.rb`** (+7): in-process `endpoint_facts` via `launcher` on a staged catalog (`stage_templated_catalog`) with an INJECTED env — resolved / unresolvable (unset AND empty) carries the named error and never the settings apiKey (a staged `{"apiKey" => ...}` view) / the `!command` error + canary / `env_template_precedence`: the env tier wins before the template is consulted, a literal key rides verbatim (`"sk-$$literal"` → `"sk-$literal"`), `baseUrl` stays literal, a block WITHOUT apiKey falls to the settings view's apiKey verbatim (never expanded); two real-launcher subprocess legs through an explicit env (no `<IDENTITY>_API_KEY`): the mock receives `authorization: Bearer resolved-secret`; the unresolvable boot → exit 1, stdout empty, stderr == pi's line + `\n`, `request_count == 0`.
- **`test/print_test.rb`** (+1): `Print.run` over a keyless chat carrying `request_error` → `EXIT_ERROR`, stderr == the message line, `request_count == 0`.
- **`test/agent_loop_test.rb`** (+2): the named error rides the I60 trace (`finish_reason "error"`, `error_message` == the plural string, `agent_end[:error]`, `request_count == 0`; the summary chat raises the SAME instance); the switch HELD pin (boot-resolved key on the wire after `switch_model` to another provider; the wire model swapped).
- **`test/chat_test.rb`** (+4; the `with_chat` helper gains `env:`): the listing resolves the block's template (the GET's `authorization == "Bearer resolved-list-key"`, ONE fetch); an unresolvable block key → the failure row, ZERO fetches, the boot endpoint key never substitutes; a `!command` block key → the failure row, canary uncreated; after a switch to another provider → the switched block resolves.
- **`test/mcp_test.rb`** (+5 incl. one `env_template_load`): a pure-Ruby fixture server reports its OWN env value through a tool result (`tok-resolved-token`); unresolvable (unset + empty) → `Failure(UnresolvedError)` with the exact message, canary uncreated, and the `tools_for` warn line byte-exact; `!command` → `Failure(CommandConfigValueError)`, canary uncreated; a literal `$VAR` command never expands (a wrapper script named in the env would have connected); `Config.load` output carries the raw template.
- **`test/subagents_test.rb`** (+1): a Manager whose env lacks `<IDENTITY>_API_KEY`/`API_BASE` with `endpoint = {api_key: "boot-resolved-key", api_base: server.url}` → the child env carries the resolved key and the child's OWN request reaches the mock with `Authorization: Bearer boot-resolved-key`.
- **`test/models_test.rb`** (+1 `env_template_load`): a catalog with `apiKey`/`baseUrl`/`name`/model `id`/`name` all templated LOADS clean and every field — `provider.api_key`, `provider.to_h[:api_key]`, `base_url`, `name`, `entry.id` — carries the raw template byte-exactly.
- **UNTOUCHED, must stay green:** `test/shapes_test.rb`, `test/settings_test.rb`, `test/env_hermeticity_test.rb`, `test/models_listing_test.rb`, `test/flow_test.rb`, `test/support/*`.

#### §E Docs (frozen content; the gate greps the tokens)

- **`README.md`** — the sentence at :114-117 ("`apiKey` values are passed through verbatim — `$ENV` references are NOT expanded; use a literal key or the `<IDENTITY>_API_KEY` environment override") is REWRITTEN IN PLACE (never removed without replacement): the paragraph states `"$VAR"` and `"${VAR}"` resolve when the key is USED (never at load; a pi-copied `"apiKey": "$FIREWORKS_API_KEY"` works), the escapes (`$$`, `$!`) and the literal forms (`"${VAR:-default}"`, an unclosed `${`, a stray `$`), the named failure string and "never sends the template or falls back to another key", `"!command"` not supported (neither run nor sent), and that precedence is otherwise unchanged (`<IDENTITY>_API_KEY` wins; `baseUrl`, names, model ids and `settings.json` never expand). The MCP section (:249-251) gains one sentence: the server's `env` VALUES expand with the same grammar at connect; an unset or empty variable fails that server's connection by name.
- **`CHANGELOG.md`** — a new first bullet under `## Unreleased` → `### Added` (the section exists at :84) carrying the grammar, the two fields, at-use, the named failure, the `!command` cut, "closes I46 OQ-3".
- **`bin/tart` help** — ONE sentence appended to the "Models:" paragraph (after "…still override)." at :139-140), frozen text: `An apiKey may reference the environment instead of holding a literal: "$VAR" or "${VAR}" resolve when the key is used (pi's grammar; an unset or empty variable fails the request by name; "!command" keys are not supported) — mcp.json server "env" values resolve the same way.` (the `<<~USAGE` heredoc interpolates `#{}` only — `${VAR}` is literal there).

- **Boundaries.**
  - **May touch (the frozen 15-path set — exactly):** `lib/tart/config_value.rb` (NEW), `bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/render/chat.rb`, `lib/tart/mcp.rb`, `README.md`, `CHANGELOG.md`, `test/config_value_test.rb` (NEW), `test/launcher_smoke_test.rb`, `test/print_test.rb`, `test/agent_loop_test.rb`, `test/chat_test.rb`, `test/mcp_test.rb`, `test/subagents_test.rb`, `test/models_test.rb`.
  - **Must NOT touch (byte-identical to `c8d2d70`):** `lib/tart/schemas/*` (the catalog schema does not change — a template is a plain string), `lib/tart/settings.rb` (settings.json is out of scope; the env→settings→default chain is unchanged), `lib/tart/models.rb` + `lib/tart/models/vendored.rb` + `lib/tart/models/listing.rb` (the loaders/listing transport never resolve), `lib/tart/mcp/stdio.rb` + `lib/tart/mcp/config.rb` + `lib/tart/mcp/client.rb` + `lib/tart/render/model_menu.rb` (the I73 scrub construction is untouched — not even extended; the failure row is fixed text), `lib/tart/agent/loop.rb`, `lib/tart/subagents/*`, `lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/tools/*`, `lib/tart.rb` (the module is `require_relative`d from its consumers — the I73 `child_env.rb` idiom), `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions, `test/shapes_test.rb`, `test/settings_test.rb`, `test/env_hermeticity_test.rb`, `test/models_listing_test.rb`, `test/flow_test.rb`, `test/support/*`, every wire/session golden literal, and anything under `repos/pi` or `build/pi-oracle-v1.6.0` (read-only oracles). NO `bundle config set`.
  - **Out of scope:** `baseUrl` templates; settings.json; `headers`/`oauth` (outside the carried subset); `${VAR:-default}`; any network/exec/caching at resolution (templates are pure and cheap; `!command` is cut — nothing to cache); any MOTD/menu hint beyond the named failure (the listing's row stays fixed text); the endpoint-follows-the-switch behavior (ruling A — §C); the pre-existing print-mode MCP reactor defect (Grounds §7); the empty-string `<IDENTITY>_API_KEY` env-tier asymmetry (Grounds OQ-6).
  - **Hazards (read first):** (1) do NOT add a keyword parameter to `Mcp.tools_for` — `test/flow_test.rb:201` passes a bare Hash positionally and Ruby binds it as keywords (ArgumentError; the probe hit it) — the `env:` lives on `server_tools` only. (2) `MockLLMServer#captured_request_logs` DRAINS the queue — read `request_count` BEFORE draining. (3) A `to_sym`'d env name read against a String-keyed env hash is nil — every unit asserts on a String-keyed hash. (4) `ConfigValue.resolve!` RAISES — to hold the instance at the boot seam use `rescue ConfigValue::Error => e` (bin/tart) and in tests `assert_raises(...) { … }` returns it. (5) `summary_chat.step` returns nil without a request when the conversation is complete — add a user message before asserting its raise. (6) The old README sentence must be GONE (the gate greps its absence) and the new tokens PRESENT (`"$VAR"`, `${VAR}`, `!command`, `mcp.json`). (7) The heredoc `<<~USAGE` in bin/tart interpolates — write `"${VAR}"` literally (no `#{`). (8) `/bin/sh` gates: no `case` inside `$( )`; heredoc terminators at column 0 of the gate body. (9) No wall-clock asserts; the suite is PARALLEL-ONLY; `t119cache/` is disposable scratch.

### Lane plan

ONE lane `core` (repo tart). The lane roots at `project/pi-1.6-merge` @ `c8d2d70` (= local = origin; `main` @ `ccb9e7b` is its ancestor, so provision's sync is a no-op) and delivers the resolver + the four consumer seams + the pins + the docs as its WORKING-TREE state, verified by the twelve frozen gates. Integrate lands on `project/pi-1.6-merge`. NO PUSH.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/config_value.rb
    - bin/tart
    - lib/tart/agent/chat.rb
    - lib/tart/render/chat.rb
    - lib/tart/mcp.rb
    - README.md
    - CHANGELOG.md
    - test/config_value_test.rb
    - test/launcher_smoke_test.rb
    - test/print_test.rb
    - test/agent_loop_test.rb
    - test/chat_test.rb
    - test/mcp_test.rb
    - test/subagents_test.rb
    - test/models_test.rb
```

- **Effort.** HIGH (set at dispatch): a fully-specified contract with a pre-verified reference arm, but eight files of exactly-once seam edits, a 50-case grammar port, and a 30-pin battery across seven test files must land byte-consistent with the house idioms; no novel design work.

## Builder Report

### core

### PHASE 0

Plan: NEW pure resolver `lib/tart/config_value.rb` (`Tart::ConfigValue`, module_function, env injected — the pi `resolve-config-value.ts` template arm verbatim, `!command` arm cut) + the four consumer seams (bin/tart `endpoint_facts`/`build_chat`/USAGE; `Agent::Chat#request_error`; `Render::Chat` `env:`/listing block-key resolution/`spawn_listing_fetch` rescue; `Mcp.server_tools` env resolution) + the 30-pin battery across 7 test files + 3 docs.

Checked before concluding the spec is sound: pi oracle byte-identical in `repos/pi` and `build/pi-oracle-v1.6.0` (`diff` empty; all §A line cites match the file); pi MCP citation `runtime.ts:112-113` real; every seam anchor in this worktree matches the exactly-once ranges (`build_chat` :922, `endpoint_facts` :932, `require_api_key` :701-706, call sites :300/:453-454/:473-475/:324, `Render::Chat#initialize`, `listing_endpoint_parts`, `spawn_listing_fetch`, `Mcp.server_tools`); doc anchors (README :115 sentence, MCP :250-251, CHANGELOG `### Added` :84, bin/tart "still override)." :140 inside interpolating `<<~USAGE`); frozen helper signatures exist (`Shapes::ResolvedSettings.from_load(env:)`, `Models.resolve_boot_model(env:)`, `Models.load(root:)`); all test helpers used by the battery exist; the twelve gate bodies recovered verbatim at `tmp/i119/gates119/`.

Disagreement (1): the pre-verified probe arm (`tmp/i119/wt` @ `bbf5549`) returns **Symbols** from `ConfigValue.env_var_names` (its unit asserts `%i[...]`), but the spec's frozen API letter says `env_var_names(config) -> [String]`. Per the lane rule "the spec's contract governs, the probe is one valid shape", I implemented String returns end-to-end (env parts carry String names internally; the to_sym lookup hazard disappears structurally). Unit asserts `%w[...]`. No other disagreements; no silent scope additions.

### Delta (raw)

HEAD stays `c8d2d70`; `git log c8d2d70..HEAD` = 0 commits. Working tree dirty:
13 modified (bin/tart, lib/tart/agent/chat.rb, lib/tart/mcp.rb, lib/tart/render/chat.rb, README.md, CHANGELOG.md, test/{agent_loop,chat,launcher_smoke,mcp,models,print,subagents}_test.rb) + 2 new (lib/tart/config_value.rb, test/config_value_test.rb) — exactly the frozen 15-path touch set. `t119cache/`, `tmp/t119-wire/` deleted before reporting. MUST-NOT files byte-identical to base (scope-docs gate leg (b) green).

### Suite tail (verbatim)

```
COVERAGE_OK runs=1795 enum=1795
PARALLEL_OK runs=1795 assertions=13105 failures=0 errors=0 skips=5 workers=8 wall=84.3s
```
1795 = base 1765 + 30 pins (9 units + 7 launcher + 1 print + 2 agent_loop + 4 chat + 5 mcp + 1 subagents + 1 models). Measurement prefix per the spec (mise-shim PATH scrub + TART_* scrub minus the exempt pair).

### The twelve gates (each .cmd run from the lane seat; verbatim sentinels + leg lines)

| gate | result |
|---|---|
| resolver-units | `RESOLVER_UNITS_OK 9 runs, 71 assertions, 0 failures, 0 errors, 0 skips (runs a FINDING; floor 8)` |
| precedence-pins | `PRECEDENCE_PINS_OK 2 runs, 7 assertions, 0 failures, 0 errors, 0 skips` |
| loader-pins | `LEG_OK test/models_test.rb 1 runs, 7 assertions, 0 failures, 0 errors, 0 skips` / `LEG_OK test/mcp_test.rb 1 runs, 2 assertions, 0 failures, 0 errors, 0 skips` / `LOADER_PINS_OK legs=2` |
| mcp-env-pins | `MCP_ENV_PINS_OK 5 runs, 19 assertions, 0 failures, 0 errors, 0 skips` |
| env-template-pins | `LEG_OK test/launcher_smoke_test.rb 7 runs, 27 assertions, 0 failures, 0 errors, 0 skips` / `LEG_OK test/print_test.rb 1 runs, 6 assertions, 0 failures, 0 errors, 0 skips` / `LEG_OK test/agent_loop_test.rb 2 runs, 11 assertions, 0 failures, 0 errors, 0 skips` / `LEG_OK test/chat_test.rb 4 runs, 9 assertions, 0 failures, 0 errors, 0 skips` / `LEG_OK test/subagents_test.rb 1 runs, 4 assertions, 0 failures, 0 errors, 0 skips` / `ENV_TEMPLATE_PINS_OK legs=5 (runs are FINDINGS)` |
| scope-docs | `SCOPE_DOCS_OK touch_set=15 resolver_exec_free=1 loaders_resolve_free=1 docs=3` |
| oracle-pins | `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1` |
| seam-bench | `SEAM_BENCH_OK` + `SEAM_BENCH_SENTINEL` (ec=0) |
| wire-resolved | `WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1` + `WIRE_RESOLVED_SENTINEL` |
| named-failure | `NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent` + `NAMED_FAILURE_SENTINEL` |
| suite-par | `ARM=lane/I119-env-templates-core want=FINDING` / `CACHE_MISS key=c8d2d709a2da15247de3d7b2e036e5d615af95b2.379f1fce2089c926.par-c1` / `COVERAGE_OK runs=1795 enum=1795` / `PARALLEL_OK runs=1795 assertions=13105 failures=0 errors=0 skips=5 workers=8 wall=39.1s` / `PARALLEL_LEG runner_wall=39s (budget 150s)` / `SUITE_PAR_OK arm=env-templates runs=1795 finding=never-a-target parallel_wall=39s` |
| wire-golden | RED at this seat — see below |

### Per-file `env_template` pin counts (each > 0)

| file | filter | runs |
|---|---|---|
| test/config_value_test.rb | (whole file) | 9 |
| test/launcher_smoke_test.rb | /env_template/ | 7 |
| test/print_test.rb | /env_template/ | 1 |
| test/agent_loop_test.rb | /env_template/ | 2 |
| test/chat_test.rb | /env_template/ | 4 |
| test/subagents_test.rb | /env_template/ | 1 |
| test/mcp_test.rb | /env_template/ | 5 |
| test/models_test.rb | /env_template_load/ | 1 |
| test/mcp_test.rb | /env_template_load/ | 1 |
| test/launcher_smoke_test.rb | /env_template_precedence/ | 2 |

### Lane-seat red (recorded class — quoted, NOT chased)

`wire-golden` gate ec=1 at the lane seat, verbatim output:
```
BODY=294355296b7f9f3f7915529816774633fc6d634e8613438e6d24d4a9bd89a084
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
```
This is the recorded I105-F9 `<cwd>` pointer class the spec declared for lane seats (probe's worktree seat measured BODY `36913c87…`; this lane seat's absolute path differs, so the path-derived BODY digest differs again; the spec directs: quote, do not chase, the judge re-proves at the canonical seat where `d7bb1b19…` holds). Stable legs re-proven separately at this seat: `NBODY=1`; `TOOLS=af3bf2d7…` EXACT; parameters digest `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30` EXACT; `SESSION_GOLDEN_OK` (sgec=0, gate body lines 57-99 executed verbatim).

### Status of declared HELD/defect items

- `/model` switch endpoint: HELD, pinned (`test_env_template_switch_keeps_the_boot_endpoint_and_resolved_key_held`, and the chat listing switch pin) — boot-resolved key + boot endpoint ride the wire after a switch; the listing resolves the switched provider's block.
- Print-mode MCP reactor defect (bin/tart builds tools outside a reactor): NOT touched; recorded (named-failure gate NOTE — its leg 5 proves the NAMED resolve line precedes that check).

STATUS: COMPLETE_WITH_CONCERNS (1: `ConfigValue.env_var_names` returns `[String]` per the spec's frozen API letter, deliberately diverging from the pre-verified probe arm's Symbol returns — spec governs over probe; no gate or seam observes the difference, but the delivered arm is not byte-identical to the probe file. 2: wire-golden BODY red at this lane seat = the spec-declared I105-F9 `<cwd>` pointer class; all stable legs exact — judge re-proves the `d7bb1b19…` body at the canonical seat.)

## Verdict

**CONTINUE.** Judged cold in a fresh session from `architect verify` (4/4 PASS), the
transcribed evidence (`a47ae19`, 70 lines verbatim), two cold `architect gate` runs (the
lane seat and the CANONICAL seat with the delivered arm staged byte-identical), a base-seat
discrimination re-proof, a line-by-line read of the actual diff against the frozen
Specification, and an independent differential fuzz of the delivered resolver against the
pi v1.6.0 oracle — never on builder faith.

### Mechanical post-flight

- `git diff 6664116 HEAD -- architecture/I119-env-templates.md`: EMPTY before evidence;
  ONE hunk after (`@@ -988,11 +988,78 @@`, Builder Report only — the HTML template comment
  replaced by the verbatim report). The frozen region (Grounds → Acceptance Criteria, up to
  `## Builder Prompt`) hashes `e2df79d5…` at the freeze `6664116` AND at HEAD — byte-identical.
  `architect verify env-templates` 4/4 PASS before the evidence and again before this verdict.
- Lane worktree `build/I119-env-templates-core/wt` on `lane/I119-env-templates-core`:
  `git log c8d2d70..HEAD` EMPTY (zero builder commits); porcelain = 13 modified + 2 untracked
  NEW = exactly the frozen 15-path touch set; no `.bundle/config` in the lane (the lock carries
  no GIT section, so the gates' fork override never fires). The only other tree state was the
  gate's own `t119cache/` suite cache, created by MY gate run and deleted before integrate.
- Evidence: the first `architect evidence` wrote the file but its commit hung on the ssh
  commit signing (no agent socket in the judge shell — 120 s timeout, nothing committed);
  re-run with the owner's agent socket → `a47ae19` "Transcribed 70 lines", replace-in-place,
  ONE commit. The committed `### core` block is byte-identical to
  `build/I119-env-templates-core/report.md` (70 lines, rstrip-equal).
- Standing branch `project/pi-1.6-merge` @ `c8d2d70` = `origin/project/pi-1.6-merge` (a
  FF-able integration target); `main`/`origin/main` @ `ccb9e7b`; nothing pushed anywhere.
  The canonical seat `repos/tart` was clean before my re-proof and restored clean after
  (HEAD, porcelain, and `.bundle/config` sha `7430c0b3…` all unchanged).

### Gate battery (cold, this session)

- **Lane seat** (`architect gate env-templates core`, 13:49:26→13:50:38): **11 PASS / 1
  FAIL** — `wire-golden` RED with EXACTLY the recorded I105-F9 `<cwd>` pointer class (BODY
  `29435529…`, the same digest the builder quoted from this seat; `NBODY=1`; TOOLS
  `af3bf2d7…` exact). Every other sentinel reproduced to the assertion count:
  `RESOLVER_UNITS_OK 9 runs, 71 assertions`; `LOADER_PINS_OK legs=2` (models 1/7, mcp 1/2);
  `ENV_TEMPLATE_PINS_OK legs=5` (launcher 7/27, print 1/6, agent_loop 2/11, chat 4/9,
  subagents 1/4); `WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1`;
  `NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent`;
  `MCP_ENV_PINS_OK 5 runs, 19 assertions`; `PRECEDENCE_PINS_OK 2 runs, 7 assertions`;
  `SUITE_PAR_OK arm=env-templates runs=1795` (CACHE_MISS, cold; `PARALLEL_OK runs=1795
  assertions=13105 failures=0 errors=0 skips=5 workers=8 wall=38.9s`, `COVERAGE_OK
  runs=1795 enum=1795`); `SEAM_BENCH_OK`; `SCOPE_DOCS_OK touch_set=15 resolver_exec_free=1
  loaders_resolve_free=1 docs=3`; `ORACLE_PINS_OK`.
- **Canonical seat** (the delivered arm staged at `repos/tart` by `git apply` of the lane's
  13-file diff + the 2 new files; all 15 files `cmp`-identical to the lane worktree, `git diff
  HEAD` identical, porcelain identical; `architect gate env-templates`, 13:53:44→13:54:54):
  **12/12 PASS, exit 0** — `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY
  `d7bb1b19…` EXACT, TOOLS `af3bf2d7…`, params `d4cc39c6…`, `SESSION_GOLDEN_OK`),
  `SUITE_PAR_OK arm=env-templates runs=1795` (CACHE_MISS, cold, wall 38.2 s), and every new
  gate's sentinel identical to the lane seat's. Nothing was amended; the lane-seat red was
  re-proved, never chased.
- **Base seat** (`repos/tart` @ `c8d2d70`, clean — the discrimination re-proof): the eight
  new gates RED with the frozen declaration's discriminating lines — `resolver-units`
  (LoadError: no `test/config_value_test.rb`), `loader-pins` (models runs=0),
  `env-template-pins` (launcher runs=0 below floor 5), `wire-resolved`
  (`auth="Bearer $FIREWORKS_API_KEY"` — the owner's exact defect, reproduced cold by me),
  `named-failure` (legs 1-4 exit 0 with the literal sent; "requests reached the mock: 4"; leg
  5 the pre-existing I107 reactor line of Grounds §7), `mcp-env-pins` / `precedence-pins`
  (runs=0), `scope-docs` (`lib/tart/config_value.rb missing`); the four standing guards
  `wire-golden` / `seam-bench` / `oracle-pins` GREEN in the same run. `suite-par` at the base
  is the one wrinkle: it timed out once inside the gate (600 s), then ran GREEN on THREE
  immediate re-runs under the frozen prefix — `PARALLEL_OK runs=1765 assertions=12890
  failures=0 errors=0 skips=5 workers=8` at 36.2 s / 38.2 s / 37.6 s, `COVERAGE_OK
  runs=1765 enum=1765` (the base count the spec recorded; 1795 − 30 pins). The base tree
  carries none of the lane's code, so the stall is not attributable to this lane; it is
  recorded below as a finding.

### Independent substance

- **Differential fuzz, delivered resolver vs the oracle.** The delivered
  `lib/tart/config_value.rb` was driven against pi v1.6.0's
  `resolve-config-value.ts` itself (node 24, type-stripped import of the
  `build/pi-oracle-v1.6.0` module) on **19,323 cases** — every string over
  `{$ { } L a ! _}` to length 4 and over `{$ { } L !}` to length 6 (22,330 exhaustive),
  the §A edge table, and 2,000 seeded random strings over an 18-token alphabet, minus
  `!`-leading strings (the cut arm is never handed to the oracle, which would execute
  them) — comparing `resolve`, `resolve!` (the value or the EXACT throw message), and
  `env_var_names`: **0 mismatches**. A first pass showed 220 "mismatches" that were my own
  harness leaking the shell's `_=/usr/bin/env` through the oracle's `process.env`
  fall-through — the precise OQ-1 deviation — and they vanished with a scrubbed node env.
  This matters because the builder restructured the parser vs the pre-verified probe.
- **The diff against the Specification, read in full.** B1: `endpoint_facts(…, env:)`
  resolves the block's raw key only when the env tier is nil and the block declares a key;
  an unresolvable template or `!command` yields `api_key: nil` + `api_key_error` and never
  reaches `resolved.api_key`; the empty-string env tier still wins (OQ-6 held);
  `require_api_key` untouched. B2: `build_chat` builds the client from the resolved hash and
  threads `request_error:`; the three other `endpoint_facts` call sites are untouched lines
  that now read the resolved hash. B3: the one kwarg; `step` raises AFTER `return nil if
  complete?` and BEFORE `@client.stream`; `summary_chat` passes it; `loop.rb` untouched.
  B4: `env:` injected, the BLOCK key resolves at `listing_endpoint_parts` inside
  `spawn_listing_fetch`'s new `rescue ConfigValue::Error` → the existing failure row, no
  fetch; the boot key is reached only when the block declares none. B5: `server_tools(…,
  env:)` resolves the env VALUES inside the connect's `begin/rescue → Failure(e)`;
  `tools_for` signature byte-identical; `stdio.rb` / `mcp/config.rb` untouched. The docs:
  the README sentence rewritten in place with every frozen token, the CHANGELOG
  `Unreleased → Added` first bullet, the one `bin/tart` USAGE sentence (frozen text, the
  interpolating heredoc handled). The 30 pins are exactly the §D inventory, every consumer
  test name carrying `env_template` (7+1+2+4+5+1+1 consumer pins + 9 unit methods).
- **Delivered arm vs the pre-verified probe `bbf5549`:** 10 of 15 files byte-identical; the
  5 that differ carry the disagreement below (Symbol→String names and the `[tag, value]`
  internal shape the spec leaves to the builder — fuzz-equivalent) plus comment edits only.
- `ConfigValue` is referenced at exactly the four consumer seams + its own file; `Chat.new`
  exists in exactly two places (both carry `request_error`); the endpoint's `api_key` has
  exactly three readers (build_chat, the listing, the Manager's untouched `child_env`).

### PHASE 0 disagreement ruling

- **(1) `ConfigValue.env_var_names` returns `[String]`, not the probe's Symbols — ACCEPT.**
  The frozen §A letter says `-> [String]`, pi's `getTemplateEnvVarNames` returns `string[]`
  (resolve-config-value.ts :92-99), and the lane rule puts the contract above the probe ("the
  probe is one valid shape"); the builder's implementation is the faithful port, pinned with
  `%w[...]`, and the fuzz proves it oracle-equal. No BRIEF tension.

### Open-question rulings

- **OQ-1 ACCEPT** — single-source env: at every seam the injected hash IS the process `ENV`,
  so pi's `process.env` fall-through (:89) is observably unreachable; the unit
  `test_the_injected_hash_is_the_only_source` pins that a partial hash never leaks the
  ambient environment, and my fuzz located the deviation's exact boundary.
- **OQ-2 ACCEPT** — boot proceeds, the FIRST request raises by name through the I60 trace
  (pin: `finish_reason "error"`, the exact plural string, `agent_end[:error]`,
  `request_count == 0`; the summary chat raises the same instance); print → exit 1 + the
  bare stderr line with `request_count == 0` (the frozen gate, real launcher). The client is
  built keyless AND the raise precedes `@client.stream` — nothing can reach the wire.
- **OQ-3 ACCEPT** — the listing's unresolvable block key draws the existing muted row with
  ZERO fetches and the boot key never substituting (pins); a message row is a menu redesign
  outside the plan.
- **OQ-4 ACCEPT** — the `!command` message names the form, says it is unsupported, points
  at `$VAR`/`${VAR}`/`<IDENTITY>_API_KEY`, and echoes no command text; frozen byte-exact in
  §A and asserted through the real launcher (gate leg 3) with the canary absent.
- **OQ-5 ACCEPT** — ruling A (driver addendum `d5f0ea2`): the boot-fixed endpoint across
  `/model` is pre-existing since I52, pinned AS HELD on the wire and distinguished from the
  listing's switched-block resolution; `endpoint-follows-switch` stays the named follow-up.
  Not a lane failure.
- **OQ-6 ACCEPT** — the empty-string `<IDENTITY>_API_KEY` asymmetry is untouched by the
  plan's letter (AC6 "unchanged otherwise"). The template half is pinned (the launcher's
  empty-variable leg, gate leg 2); the env-tier half I probed myself on the delivered arm —
  `env: {"PI_API_KEY" => ""}` over a templated block → `api_key: ""`, `api_key_error: nil`
  (today's chain, held; the template never consulted).

### Acceptance Criteria integrity

Frozen sections unchanged since the freeze (`architect verify env-templates` (a) PASS;
region sha `e2df79d5…` identical at `6664116` and HEAD). Every gate below ran from the
FREEZE commit's text (`run_gates` reads `freeze_sha:file`).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `RESOLVER_UNITS_OK 9 runs, 71 assertions, 0 failures, 0 errors` at both seats; `resolver_exec_free=1` (static); fuzz vs the v1.6.0 oracle 19,323 cases / 0 mismatches; `resolve("!touch …")` → nil, `resolve!` → the frozen message, canary absent | BRIEF §8 (parity through features), §5 (the one itemized cut) | PASS |
| AC2 | `LOADER_PINS_OK legs=2` (models 1/7, mcp 1/2); the typed attribute AND `to_h` carry the raw template, `baseUrl`/names/ids/env keys/command literal; loaders + `schemas/*` outside the delta (15-path set) → byte-identical | BRIEF §8 | PASS |
| AC3 | `WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1` (real `bin/tart -p`, both seats); `ENV_TEMPLATE_PINS_OK legs=5` (launcher 7, print 1, agent_loop 2, chat 4, subagents 1 — the child wire carries `Bearer boot-resolved-key`); the switch HELD pin + the switched-block listing pin | BRIEF §8; ruling A | PASS |
| AC4 | `NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent` (unset / empty / `!command` / plural deduped `A_KEY, B_KEY` / the MCP warn line byte-exact); the I60 trace pin; print `EXIT_ERROR` + the exact stderr line, no settings fall-through | BRIEF §5 (the cut), §8 | PASS |
| AC5 | `MCP_ENV_PINS_OK 5 runs, 19 assertions` — the fixture child reports its OWN resolved value (`tok-resolved-token`); unresolvable + `!command` → `Failure` with the named message, canary absent, `tools_for` warn byte-exact; a literal `$VAR` command never expands (with a connecting control); `stdio.rb`/`mcp/config.rb` byte-identical | BRIEF §7.3, §8; I73 THE LAW | PASS |
| AC6 | `PRECEDENCE_PINS_OK 2 runs, 7 assertions` — the env tier wins before the template is consulted (`api_key_error` nil), `sk-$$literal` → `sk-$literal`, settings `apiKey` verbatim and only when the block declares none, `baseUrl` `$BASE` literal | plan letter "unchanged otherwise" | PASS |
| AC7 | Cold at both seats: `PARALLEL_OK runs=1795 assertions=13105 failures=0 errors=0 skips=5` (38.9 s lane / 38.2 s canonical, COVERAGE 1795=1795; 1795 = 1765 + 30, a FINDING); `WIRE_GOLDEN_OK body+tools+params+session=exact` at the canonical seat (BODY `d7bb1b19…`), the lane-seat red the recorded `<cwd>` class; `SEAM_BENCH_OK`; base count 1765/0F/0E ×3 | BRIEF §1/§3.3 zero-change bar | PASS |
| AC8 | `SCOPE_DOCS_OK touch_set=15 resolver_exec_free=1 loaders_resolve_free=1 docs=3` (both seats); `ORACLE_PINS_OK` (both seats); delta = the frozen 15 paths exactly; zero builder commits; nothing pushed; pi (retired + promoted) untouched | BRIEF §5 oracle discipline | PASS |

### Findings (non-blocking, for the driver)

- **A one-off suite stall at the BASE.** Inside my base-seat `architect gate` run the
  standing `suite-par` exceeded its 600 s timeout (CACHE_MISS), then passed three times in a
  row (36-38 s, 1765/0F/0E). The partial log lived in the disposable `t119cache/`, which I
  had deleted before recognizing the stall, so the stuck worker is unidentified. The base tree
  has none of this lane's code and the delivered arm's suite was cold-GREEN twice (plus the
  builder's two runs) — recorded as a possible intermittent in the standing suite, not a
  lane defect.
- `lib/tart/mcp.rb`'s new comment cites pi `runtime.ts:112-113`; in the v1.6.0 oracle the
  env resolve call sits at `:114-115` (the block `:113-116` the frozen B5/Grounds letter
  carries). Comment-only; no behavior and no gate reads it.
- The builder's "no other disagreements" holds as to SPEC deviations; the delivered arm also
  differs from the probe in three comment-only spots (that cite, a two-line comment in
  `render/chat.rb`, a comment in `subagents_test.rb`) and in the internal parse shape —
  immaterial, and the fuzz covers the shape.
- Tooling: `architect evidence`'s commit blocks on ssh commit signing when the shell has no
  agent socket (`SSH_AUTH_SOCK`); the owner's `~/.ssh/agent/agent.sock` carries the signing
  key. Idempotent on re-run; no duplicate subsection.

**The delivered arm is the frozen letter at every seam, oracle-equal on 19,323 cases, green
12/12 at the canonical seat, and red-where-declared at the base; its one disagreement is
the spec's own API letter. CONTINUE.**

```rulings
ac_rulings:
  - ac: AC1
    ruling: PASS
    note: "RESOLVER_UNITS_OK 9/71 at both seats; judge fuzz vs pi v1.6.0 oracle 19323 cases, 0 mismatches; !command cut pinned with canary"
  - ac: AC2
    ruling: PASS
    note: "LOADER_PINS_OK legs=2; loaders + schemas byte-identical (15-path delta)"
  - ac: AC3
    ruling: PASS
    note: "WIRE_RESOLVED_OK auth=Bearer resolved-secret; ENV_TEMPLATE_PINS_OK legs=5; switch HELD pin"
  - ac: AC4
    ruling: PASS
    note: "NAMED_FAILURE_OK legs=5 chat_requests=0 canary=absent; I60 trace pin; print exit 1 + exact stderr"
  - ac: AC5
    ruling: PASS
    note: "MCP_ENV_PINS_OK 5 runs/19 assertions; stdio.rb + mcp/config.rb byte-identical"
  - ac: AC6
    ruling: PASS
    note: "PRECEDENCE_PINS_OK 2 runs/7 assertions"
  - ac: AC7
    ruling: PASS
    note: "suite-par cold 1795/0F/0E at both seats (1765+30); WIRE_GOLDEN_OK at the canonical seat (BODY d7bb1b19); seam-bench OK"
  - ac: AC8
    ruling: PASS
    note: "SCOPE_DOCS_OK touch_set=15; ORACLE_PINS_OK; zero builder commits; no push"
phase0_resolutions:
  - topic: "env_var_names returns [String] per the frozen API letter, not the probe's Symbols"
    lane: core
    resolution: ACCEPT
```
