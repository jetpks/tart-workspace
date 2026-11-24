# I120: provider-swap

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

**The charter.** `notes/plan-20261124T072500Z-provider-swap.md` (ENTRY 1, the only entry; repo tart; ONE lane `core`). Eliminate "the endpoint" as a session-lifetime fact: one **provider-keyed client/endpoint registry** in `lib/` (`Tart::Endpoints`), sitting beside `Models` at the lib boundary, resolving the boot facts, the mid-session `/model` switch, the `/new` carryover, and the subagent spawn seat — the I119 OQ-5 named follow-up `endpoint-follows-switch`, **redesigned** per the owner's 2026-11-24 ruling (owner-approved) from a "refresh the cached endpoint" fix into the registry seam. BRIEF §8 governs; BRIEF §5 governs the itemized deviations (below). Base = the I119 integrated tip `4b67b1d` on `project/pi-1.6-merge` (= local = origin); integrate lands there; **NO PUSH** (the owner lands PRs). Binding digests: `notes/spec-digest-20261123T202854Z-env-templates.md` (I119) beneath `notes/spec-digest-20261123T072948Z-fd-seam-split.md` (I118).

**§1 The defect family, re-verified at `4b67b1d` this session (all one root cause — the endpoint-immutable gem client is built ONCE at boot and every consumer inherits that boot fact).** The gem: `Fast::Completions::Client` carries one `base_url`/`api_key`, attr_readers only (client.rb:70-103 per the I119 digest), built once in `build_chat` (bin/tart:928-941 from `endpoint_facts` :951-967). `Models::Config#resolve` is CORRECT against the two-slash ref and must not be touched (verified empirically 2026-11-23; the plan's ruling). The five defects:

1. **The reported 400.** `/model openrouter/z-ai/glm-5.3` → `apply_model_selection` (render/chat.rb:2972) → `Agent::Loop#switch_model` (loop.rb:317) → `Agent::Chat#apply_facts` (:169) rebuilds the WIRE MODEL ONLY; `@client` is boot-frozen, so the next request posts the openrouter id to api.z.ai with the zai key → 400. The provider metadata is even documented as "metadata … same-model replay comparison only" (agent/chat.rb:40).
2. **Subagent cross-provider children broken in BOTH directions.** `child_env` (manager.rb:737, the API_KEY/API_BASE picks at :757-762) ALWAYS writes `<IDENTITY>2_API_KEY`/`_API_BASE` from the scrubbed parent env tier `||` the Manager's `@endpoint` — the parent's BOOT facts, always present in production (bin/tart:330 print, :479-481 interactive). The child boots `bin/tart -p` (identity `pi`/`tart`) whose `endpoint_facts` env tier therefore WINS over the child's pinned provider's catalog block: an openrouter-pinned child under a zai parent posts the openrouter id to api.z.ai with the zai key (the same 400); a zai-pinned child under an openrouter parent gets openrouter's endpoint with a zai id (401/404). The fallback tier DEFEATS the correct block resolution the child would otherwise perform at its own boot. Measured cold this session: the `swap-child-e2e` gate's leg1 at the BASE posts the pinned beta id to the PARENT's server with the parent's key (`leg1 ... a=1 b=0`).
3. **Unpinned children inherit the frozen BOOT pair.** `parent_model_pair` (manager.rb:840-844) reads the manager's boot-captured process env, so an unpinned child of a parent that switched mid-session spawns on the BOOT pair, not the current one. Measured cold: the gate's leg3 at the BASE spawns the child on the env-pinned `a-1` while the live loop is on `b-1`.
4. **`/new` reverts the model.** `start_session` re-resolves `Models.resolve_boot_model` from boot tiers (bin/tart:566 — env > models.json default > settings), so a non-persisted `/model` switch is silently discarded on `/new` (and `surface.new_session` never clears `@runtime_model`, so the footer's ✓ marker lies against the reverted wire — render/chat.rb:879).
5. `Manager#endpoint` (manager.rb:182) is a boot-pinned copy assigned at bin/tart:330 (print boot) and :479-481 (interactive) — nothing can refresh it mid-session.

**§2 The oracle, re-verified line by line at `build/pi-oracle-v1.6.0` (the plan's line numbers are STALE in three places; these govern).**

| pi letter | v1.6.0 oracle (`packages/coding-agent/src/...`) | what it says |
|---|---|---|
| `setModel` + `checkAuth` | `core/agent-session.ts:2659-2682` (the plan says :2477-2496) | `if (!(await this._modelRuntime.checkAuth(model.provider))) throw new Error(\`No API key for ${model.provider}/${model.id}\`)` — the refusal precedes EVERY mutation; then `this.agent.state.model = model`, `appendModelChange` (the recording — OUT OF SCOPE, the named follow-up), persist, `setThinkingLevel`, `_emitModelSelect` |
| the UI catch | `modes/interactive/interactive-mode.ts:5435-5453` (the plan says :5194-5213) | `handleModelCommand`: exact match → `session.setModel` in a try → `this.showError(error.message)` on catch — the switch never half-applies |
| `/new` | `:7166-7176` `handleClearCommand` (the plan cites :3304 — that is the `app.session.new` onAction at :3303) → `runtimeHost.newSession()` → `core/agent-session-runtime.ts:245-283` | a FRESH SessionManager + a fresh runtime through the SAME factory |
| what the fresh runtime boots on | `main.ts:492-599` `buildSessionOptions` + `core/sdk.ts:191-273` `createAgentSession` | CLI flag > scopedModels (`enabledModels`) > `findInitialModel` (the SAVED settings default) — **see §6: pi's /new re-resolves the DEFAULT, it does not keep the live current pair** |
| Model carries api | `core/provider-composer.ts:288-297` | the composed Model carries `api` — the per-model endpoint decoupling this registry ports in spirit |
| the auth resolve | `core/provider-composer.ts:455-484` | `resolveConfigValueOrThrow(rawKey, \`API key for provider "${providerId}"\`, env)` at USE; `check` (:443-461) treats a configured-but-unresolvable key as NOT configured |
| `model_change` recording | `agent-session.ts:2665` `appendModelChange` + restore `sdk.ts:219-227` | OUT OF SCOPE — the named follow-up `model-change-recording` (read only to know what is deliberately not done) |

**§3 The tart seams at `4b67b1d`, re-verified (the endpoint-consumer census post-I119 — every site that caches or inherits the boot endpoint).** `bin/tart`: `require_api_key` :707-712 (unchanged — aborts only on a nil boot key); `build_chat` :928-941 (the client + `Agent::Chat.new(..., endpoint:, request_error:)`); `endpoint_facts` :951-967 (env tier → block `ConfigValue.resolve!` → settings view; the carried `api_key_error`); the print Manager thread :330; the interactive surface thread :457-461 + Manager thread :479-481; `start_session`'s boot re-resolution :566-567; `build_surface` :892-893 (threads `endpoint:` — the listing fallback tier). `lib/tart/agent/chat.rb`: `attr_reader :client, :model_id, :provider_key, :endpoint` :36; `summary_chat` :198-207 (shares `@client` + `@request_error`); `step` :218-223 (raises `@request_error` after the `complete?` guard, before the stream); `apply_facts` :169. `lib/tart/agent/loop.rb`: `switch_model` :317-344 (no client seam, no pair reader). `lib/tart/render/chat.rb`: `apply_model_selection` :2972-3010 (mutates `@runtime_model`/`@thinking_level`/status, then `switch_model` + `set_thinking_level`); the existing per-provider block resolution precedent `listing_endpoint_parts` :2822-2840 + `spawn_listing_fetch` :2793-2812 (I119: the block key resolves at menu open; failure row `listing_failed!`); `error_line` :1692-1695 (the "Error: <message>" row — the surface a switch refusal draws). `lib/tart/subagents/manager.rb`: `attr_accessor :endpoint` :182; `spawn_run` :189-265 (the I81 depth check, `Profiles.resolve`, the model tier + I78 Law 4 validation at :210-218, the run-dir mkdir AFTER the resolution); `child_env` :737-820 (the closed pick list — I73 scrub source, the endpoint fallback at :757-762); `parent_model_pair` :840-844 (the frozen env read); `current_session_path`/`parent_session_id` :526-535 (the `@agent` callable resolution idiom). `lib/tart/settings.rb`: `resolve_setting` :179-189 (env > file > default — the settings view's `apiKey` INCLUDES the identity env tier, which is why the registry's file tier must read `settings["apiKey"]` DIRECTLY); `DEFAULTS` :49-52 (`"apiKey" => nil`, `"apiBase"` the fireworks base — always present in the merged hash). `lib/tart/identity.rb`: `env_key` :53-55. The `client:` constructor kwarg on `Agent::Chat` is UNCHANGED (extensive test injection — `TestChat.build`, `agent_on_kernel_with_chat`, the rig).

**§4 The registry design (frozen; `lib/tart/endpoints.rb`, NEW — measured at the probe `6154bb5`).** `Tart::Endpoints`, module_function, env injected, a lock-free per-process client cache (the I107 census law keeps Mutexes out of lib/):

- `boot_facts(models, ref, identity:, resolved:, env: ENV) -> {provider:, api_key:, api_base:, api_key_error:}` — today's `endpoint_facts` chain VERBATIM, moved home: env tier first (the launcher pin), the block key resolving at the use seam (I119 carried-error law), the settings view third; NEVER raises. The `provider:` key is ADDITIVE (the /new carryover's boot-provider marker; the surface's gate discriminator).
- `resolve_facts(provider_key, models:, settings: nil, env: ENV) -> {api_key:, api_base:}` — the MID-SESSION chain: the block's `apiKey` via `ConfigValue.resolve!` (a `ConfigValue::Error` propagates UNWRAPPED — it is already the named I119 failure; NEVER falls through to settings) → else the settings FILE tier `settings["apiKey"]` (read DIRECTLY off the merged hash — never `resolve_setting`, which re-reads the identity env tier) → else `Endpoints::Error` `No API key for provider "<key>"`; `baseUrl` = the block's own only → `No baseUrl for provider "<key>"`. NEVER the identity env tier, never the boot endpoint.
- `carry_facts(provider_key, models:, settings: nil, fallback_base: nil, env: ENV)` — the never-raise wrapper (the I119 keyless-client + carried-error discipline at the boot-like `/new` seat); a refused arm is uniformly keyless with the base falling to `fallback_base` (the gem's Client cannot CONSTRUCT on a nil base; inert — `request_error` raises before any wire I/O).
- `provide(provider_key, models:, settings: nil, env: ENV) -> {client:, api_key:, api_base:}` — the cache's get-or-build: a hit returns the cached triple (the process-lifetime authority; a `$VAR` key resolves ONCE per process — the documented staleness, the pi composed-model-cache trade); a miss resolves (may raise — the switch's named refusal) and seeds.
- `seed(provider_key, api_key:, api_base:)` — the boot seat: equal facts reuse (a `/new` re-boot never churns clients); the boot chain is the authority for its own provider.
- `Endpoints::Error < StandardError` — the named refusal family. pi's `setModel` names `provider/model`; the registry is provider-keyed so the message names the provider — **itemized near-parity deviation**.
- `clear_cache` — the documented TEST seam (no production caller). The Ruby trap the probe struck: a trailing keyword binds a positional Hash under this Ruby (`m(1,2,3, identity: "x")` → `identity == {identity: "x"}`) — the launcher helper takes `identity:` as a KEYWORD and every caller passes it keyword-form (the rig caught the positional slip cold at the probe).

**§5 The consumer seams (every site that cached the boot fact derives instead).**

- **boot `build_chat`**: `build_chat(models, boot, identity:, resolved:, env: ENV, settings: nil, boot_provider: nil)` — `boot_provider` nil (the process boot, print) or the PROCESS-boot provider (threaded by bin/tart's interactive boot) decides the arm: the boot chain when the ref's provider IS the boot provider (the launcher pin governs its own provider for the process lifetime, `/new` included), `Endpoints.carry_facts` when a `/new` carries a DIFFERENT provider; then `Endpoints.seed(...).fetch(:client)` (the boot client IS the cache entry) + `Agent::Chat.new(..., request_error: facts[:api_key_error])` — the I119 discipline preserved verbatim.
- **the `/model` switch** (`apply_model_selection` + the new `switch_endpoint_kwargs` gate at render/chat.rb:2964-2987): the gate runs BEFORE ANY MUTATION (pi's throw precedes the assignment); a CROSS-PROVIDER target resolves `Endpoints.provide` (the boot provider's cache entry makes a switch BACK reuse the boot client — the pin rides home); a `ConfigValue::Error`/`Endpoints::Error` → `error_line(e.message)` + NO switch (no `@runtime_model`/`@thinking_level`/loop mutation — pinned); SAME provider = no client work; the gate engages only on a launcher-wired surface that can NAME the current provider (the threaded boot facts' `:provider`, or the live agent pair) — a degenerate construction without them (every pre-I120 test surface) keeps the legacy client-held switch. The threaded kwargs ride `Loop#switch_model`'s new `client:`/`endpoint:` — **the `client:` constructor kwarg on `Agent::Chat` is UNCHANGED**; `Agent::Loop#switch_model` gains `client: nil, endpoint: nil` (nil = keep the current client — the frozen nil-contract every injected-client test speaks) and `Agent::Chat` gains `swap_endpoint(client:, endpoint: {}, request_error: nil)` (replaces `@client`/`@endpoint`, CLEARS `@request_error`; `Agent::Loop#current_model_pair` — the LIVE pair reader `[provider, model_id, level]` — is the Manager's and the gate's read).
- **subagent child boot**: `child_env` DROPS the `@endpoint` fallback tier (the scrubbed parent env tier still propagates and still wins — a legitimate user override); the child process resolves its own pinned provider through the same registry at its own boot (`child_env` already threads `<IDENTITY>_MODEL`/`_PROVIDER` pins + HOME — no new plumbing).
- **unpinned children**: `parent_model_pair` reads the LIVE pair first (the `@agent` callable's `current_model_pair`, the `current_session_path` idiom — a stub/plain object is tolerated via `respond_to?`), the env read as the fallback (print parents pass no agent; byte-held there).
- **the spawn refusal**: `spawn_run`, EXPLICIT pin only (the call `model:` or the profile's `model:`; the inherited arm never validates — I78 Law 4), resolves the CHILD's own boot chain (`Endpoints.boot_facts` over the SAME scrubbed env tier `child_env` picks, the same catalog the I78 validation just loaded, `Settings.load(cwd:)`'s view over the scrubbed env) and REFUSES on the KEY only (the child's boot never refuses on a base — it falls to the settings view, today's law): `raise facts[:api_key_error]` / `Endpoints::Error` — the raise rides the existing raise → `{error:}` tool-result path (SafeExecute), BEFORE the run-dir mkdir (no child process, no artifacts).
- **compaction**: `summary_chat` inherits the CURRENT client + `request_error` by construction; the swap seam clears/replaces both.
- **`/new` carryover**: `start_session` threads `new_session_boot_ref(surface, models, settings, identity:)` — the surface's RUNTIME model (`runtime_model_ref` — a NEW public reader returning `@runtime_model` ONLY; the probe proved `current_model_ref`'s footer fallback threads a `no-model` placeholder at the first startup — footer_data is not yet assigned) as the boot override when set, else today's boot tiers; `build_chat(..., boot_provider:)` picks the arm. The carryover applies at EVERY `start_session` call (startup/new/resume — one seam, no per-reason branching); `resume` after a switch keeps the switched pair (tart records no `model_change` — the named follow-up).
- **`Manager#endpoint` accessor + its two bin/tart assignment sites are DELETED** (nothing left to refresh).
- **NOT consolidated (the optional rider, declined)**: `spawn_listing_fetch`/`listing_endpoint_parts` stay byte-identical — the listing's per-field fallback tier (block → threaded boot facts) is deliberate I71/I119 surface with standing pins, it already resolves the CURRENT provider's block correctly, and consolidation would change the fallback semantics while closing zero defects of this family. Recorded residual: after a cross-provider switch the listing's fallback tier still names the BOOT facts when the switched block declares no key/base of its own (menu-only, pre-existing).

**§6 The deviations, itemized (BRIEF §5 — never silent).** (a) **The I49 §3b/I48 P0-4 child-env fallback tier is SUPERSEDED**: I48's P0-4 introduced the `||` fallback for hermetic-gate convergence; I49's sanctioned pick list carried it; it actively defeats the child's own block resolution (§1-2) — the registry redesign removes it, the re-seated pin documents the flip. (b) **`Manager#endpoint` is DELETED** (I48/I49's accessor had two refresh sites; a per-provider registry leaves nothing to refresh). (c) **The identity env tier is BOOT-ONLY** (the launcher's pin for the provider it booted; pi re-resolves auth per request — the gem's immutable client makes the process-lifetime per-provider cache the coarsest faithful shape, and the env tier following a switch is the trap being fixed). (d) **`/new` keeps the CURRENT pair — a deliberate improvement over pi**: pi's `/new` re-resolves the SAVED default through `findInitialModel` (§2) — the plan's "pi's /new keeps the session's current model" premise is STALE; the owner-approved redesign threads the surface's current ref regardless (persisted and non-persisted alike), itemized here as the deviation it is. (e) **The refusal message names the provider, not provider/model** (pi's `setModel` throw names both; the registry is provider-keyed). (f) The spawn refusal is a tart-native fail-fast (pi-subagents has no parent-side pre-flight; the child's own first-request failure is the same named law one process later).

**§7 The I73 composition (verified byte-held at the probe).** `child_env`'s scrub source (`ChildEnv.scrub(@env.to_h)`), the closed pick list, the locale laws, the `unsetenv_others` spawn — all untouched; the ONLY change is the dropped `|| @endpoint&.dig(...)` legs of the two API_KEY/API_BASE picks. The e2e battery (which stages `PI_API_KEY`/`PI_API_BASE` in the parent env — the tier that still wins) passes byte-identically.

**§8 Test + gate idioms (verified at the probe `6154bb5`; the standing I119 hazards all compose).** `MockLLMServer#captured_request_logs` DRAINS — every count is a `request_count` PEEK before the leg's drain, and the mock scripts are ONE-SHOT queues (a scripted answer is consumed by the request that reads it — re-script per leg). The registry is process-global state: `Endpoints.clear_cache` in setup/teardown of every registry-touching pin (the suite runs files in one process — cross-test cache pollution is the hazard). The surface gate needs a production-shaped construction: boot facts WITH `:provider` + a catalog + the settings hash (`with_chat` gained `settings:`). `Mcp.tools_for` keeps its bare-Hash positional signature (untouched). `Agent::Loop` exposes no `chat` reader (the loop is catalog-free and receives clients) — pins assert on the injected chat object. The suite is PARALLEL-ONLY (`rake test:par`); every name-filtered leg asserts runs > 0.

**§9 The probe arm (pre-verified this session; LOCAL, never pushed).** `probe/I120-provider-swap` @ `6154bb5` in the tart object store, checked out at `tmp/i120/wt`. The reference delta vs `4b67b1d` is EXACTLY the 13-path touch set (+1031/−81). Measured at the CANONICAL seat (`repos/tart` detached at `6154bb5`, restored to `project/pi-1.6-merge` @ `4b67b1d` byte-clean after): all NINE gates GREEN — `ENDPOINTS_UNITS_OK 11 runs, 37 assertions`; `PROVIDER_SWAP_PINS_OK legs=4` (launcher 4, agent_loop 4, chat 4, subagents 4); `BOOT_DISCIPLINE_OK legs=5` (print 1, launcher 7, agent_loop 2, chat 4, models 1 — the I119 carried battery held); `SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok`; `SUITE_PAR_OK arm=provider-swap runs=1822` (0F/0E/5S wall 37.4 s = the base's 1795 + 27 new pins: 11 registry + 4 launcher + 4 loop + 4 chat + 4 subagents); `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…` — the rig caught TWO probe-side defects cold before this measurement: the footer-placeholder carryover and a trailing-keyword-into-positional-Hash slip, both fixed in the probe); `SEAM_BENCH_SENTINEL`; `SCOPE_DOCS_OK`; `ORACLE_PINS_OK`. At the LANE-shaped seat (`tmp/i120/wt`) the wire-golden BODY reads `5dcce923…` (TOOLS/params/session exact) — the recorded I105-F9 `<cwd>` pointer class; the judge re-proves at the canonical seat, never amends. At the BASE (`repos/tart` @ `4b67b1d`): the four standing guards + boot-discipline GREEN (`SUITE_PAR_OK runs=1795`), the four new gates RED with clean discriminating lines (`endpoints-units`: "No such file -- test/endpoints_test.rb"; `provider-swap-pins`: "runs=0 below floor 4"; `swap-child-e2e`: `leg1 ... a=1 b=0` — the pinned child posted to the PARENT's server with the parent's key — plus leg3 `model="a-1"` — the unpinned child followed the frozen env pins — and leg4 `refused=false` + a run dir created; `scope-docs`: "lib/tart/endpoints.rb missing").

**§10 Open questions for the judge (frozen).**
- **OQ-1** Ratify the boot-only identity env tier: `<IDENTITY>_API_KEY`/`_API_BASE` govern ONLY the provider the launcher booted (the boot chain; a `/new` that carries the boot provider keeps them — the pin rides home through the cache); the mid-session chain never reads them; the settings FILE tier is read directly off the merged hash, never through `resolve_setting` (which would re-read the env tier).
- **OQ-2** Ratify the process-lifetime per-provider client cache (first resolution authoritative; a `$VAR` key resolves once per process — the documented staleness; a switch back to the boot provider reuses the boot client).
- **OQ-3** Ratify the gate's engagement law: the switch refusal fires only on a launcher-wired surface that can NAME the current provider (boot facts with `:provider` or a live agent pair); degenerate test constructions (no boot facts, or the pre-I120 three-key facts shape) keep the legacy client-held switch — production boots always engage.
- **OQ-4** Ratify the `/new` carryover shape (a deliberate deviation from pi, §6-d): the surface's RUNTIME ref threads at every `start_session` call (startup/new/resume); no switch → today's boot tiers, byte-identical.
- **OQ-5** Ratify the spawn-refusal pre-flight mirroring the CHILD's boot chain (env tier → block → settings over the scrubbed parent env; refusal on the KEY only — never the base), and that the inherited arm never validates (I78 Law 4 held).
- **OQ-6** Ratify the declined listing rider (§5, last bullet): `spawn_listing_fetch` stays byte-identical; the listing's boot-facts fallback tier after a cross-provider switch is a recorded menu-only residual, not a lane defect.
- **OQ-7** Ratify the declared re-seats: the I119 subagents pin (the parent-resolved-key inheritance) flips to the omission law (the I49 supersession); the I119 agent_loop HELD pin re-seats comment-only (its asserts hold byte-identically as the loop seam's nil-means-keep contract — the defect's fix lives at the surface gate).

## Specification

- **Objective.** Eliminate "the endpoint" as a session-lifetime fact: one provider-keyed client/endpoint registry (`Tart::Endpoints`, `lib/tart/endpoints.rb`, NEW) resolves the boot facts, the mid-session `/model` switch, the `/new` carryover, and the subagent spawn seat, so a mid-session switch to a different provider routes subsequent requests (and compaction, and unpinned children) to the target provider's endpoint with its key, a pinned child resolves its own provider at its own boot, `/new` keeps the current model pair, and every consumer that cached the boot fact derives instead (BRIEF §8: parity flows through FEATURES; the deviations are itemized, never silent). `Models::Config#resolve` is untouched (verified correct 2026-11-23); fast-llm stays FROZEN at 0.10.0 (the endpoint-immutable client is worked WITH — one client per provider — never around).

- **Output format.** The builder's report (`build/I120-provider-swap-core/report.md`) quotes RAW results only: the nine gate outputs from ITS OWN seat (verbatim sentinel lines + every leg line), the suite tail (`PARALLEL_OK`/`COVERAGE_OK` verbatim), the per-file `provider_swap` pin counts, any lane-seat red itemized against the recorded classes (the wire-golden `<cwd>` pointer — BODY `5dcce923…` at the probe's lane-shaped seat), the PHASE 0 section, a STATUS line. No commits (the CLI owns commits; the worktree arrives dirty).

- **Tool guidance (exact; cold-verified at the base `4b67b1d` and at the probe arm `6154bb5` this session).** Working dir `repos/tart` (the lane worktree at provision time). The suite prefix per the I119 digest: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`; run `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (parallel-only; ~38 s at the probe arm; the `t120cache/` scratch dir is disposable — delete it before reporting if it exists). Single-file legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /provider_swap/` (assert runs > 0 — a 0-run filter exits 0 clean). `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`. The frozen gates are in the Acceptance Criteria section (run them from your seat; the five new ones must be GREEN at your arm; `wire-golden` may red at the lane seat on the recorded `<cwd>` class — quote it, do not chase it). NO `bundle config set`; no gem/lock changes. Every long command an explicit timeout. Run `Endpoints.clear_cache` in the setup/teardown of every registry-touching pin (the suite runs files in one process — the cache is the cross-test pollution hazard).

### §A The registry — `Tart::Endpoints` (`lib/tart/endpoints.rb`, NEW; module_function, env injected, lock-free per-process client cache)

- **API (frozen — six module functions + one error class):**
  - `Endpoints.boot_facts(models, ref, identity:, resolved:, env: ENV) -> {provider:, api_key:, api_base:, api_key_error:}` — bin/tart's `endpoint_facts` chain moved home VERBATIM (env tier first; the block key `ConfigValue.resolve!` at the use seam with `rescue ConfigValue::Error => e` → `api_key_error`; the settings view third; base: env tier || block || resolved view). NEVER raises. The `provider:` key is additive.
  - `Endpoints.resolve_facts(provider_key, models:, settings: nil, env: ENV) -> {api_key:, api_base:}` — the MID-SESSION chain, RAISES on refusal: the block's `apiKey` non-nil → `ConfigValue.resolve!` (its `ConfigValue::Error` propagates UNWRAPPED — the named I119 failure, never a fall-through); else the settings FILE tier `settings["apiKey"]` read DIRECTLY off the merged hash (NEVER `Settings.resolve_setting` — it re-reads the identity env tier); else `raise Endpoints::Error, "No API key for provider \"#{provider_key}\""`. Base: the block's `base_url` ONLY (nil/empty → `raise Endpoints::Error, "No baseUrl for provider \"#{provider_key}\""`). NEVER the identity env tier, never the boot endpoint, never the settings view's base.
  - `Endpoints.carry_facts(provider_key, models:, settings: nil, fallback_base: nil, env: ENV) -> {provider:, api_key:, api_base:, api_key_error:}` — the never-raise wrapper over `resolve_facts` (`rescue ConfigValue::Error, Endpoints::Error`): a refused arm is UNIFORMLY keyless, the base falling to the block's own || `fallback_base` (the gem's Client cannot construct on nil — inert, `request_error` raises before any wire I/O), the named error carried.
  - `Endpoints.provide(provider_key, models:, settings: nil, env: ENV) -> {client:, api_key:, api_base:}` — cache hit → the cached triple (the process-lifetime authority — the `$VAR`-resolves-once staleness, documented in-file); miss → `resolve_facts` → `seed`.
  - `Endpoints.seed(provider_key, api_key:, api_base:) -> {client:, api_key:, api_base:}` — the boot seat: an existing entry with the SAME key+base is reused; differing facts REPLACE (the boot chain is the authority for its own provider). Client: `Fast::Completions::Client.new(base_url:, api_key:, timeout: 120)`.
  - `Endpoints.clear_cache` — the documented TEST seam (no production caller).
  - `Endpoints::Error < StandardError` — the named refusal (pi's `setModel` throw family; provider-named — the itemized near-parity deviation, Grounds §6-e).
- **The cache law:** a plain Hash keyed by provider (lock-free — the write seats are boot + the reactor-surface switch; the I107 census law). The boot provider's client is seeded at boot, so a switch back to it is always a cache hit (the launcher pin rides home).

### §B bin/tart — the launcher seams

- **`endpoint_facts(models, boot, identity:, resolved:, env: ENV)`** becomes a ONE-LINE delegation to `Endpoints.boot_facts` (the I119 launcher pins hold byte-for-byte through it; the chain lives in the registry now).
- **`build_chat(models, boot, identity:, resolved:, env: ENV, settings: nil, boot_provider: nil)`** — the arm pick: `boot_provider` nil (the process boot; print) or the ref's provider == `boot_provider` → `Endpoints.boot_facts`; else → `Endpoints.carry_facts(boot.provider, models:, settings:, fallback_base: resolved.api_base, env:)`. The client comes from `Endpoints.seed(boot.provider, ...)` — the boot client IS the cache entry. `Agent::Chat.new(client:, model_id:, provider_key:, endpoint:, request_error: facts[:api_key_error])` — the I119 discipline verbatim.
- **The interactive boot** computes `boot_provider = Models.resolve_boot_model(models, settings, identity:).provider` before `build_surface`; `build_surface` gains `settings: nil` (the merged settings hash, threaded to the surface); the two `manager.endpoint =` assignment sites (print :330, interactive :479-481) are DELETED.
- **`new_session_boot_ref(surface, models, settings, identity:)`** (NEW top-level helper, launcher-testable): the surface's `runtime_model_ref` when set (a `Shapes::ModelRef.new(provider:, id:)` of it), else `Models.resolve_boot_model(models, settings, identity:)`. **`identity:` is a KEYWORD** (the probe struck the trailing-keyword-into-positional-Hash trap — the rig caught it cold; pass it keyword-form everywhere).
- **`start_session`** threads `boot = new_session_boot_ref(surface, models, settings, identity:)` and `chat = build_chat(models, boot, identity:, resolved:, settings:, boot_provider:)` — the carryover applies at every start_session call (startup/new/resume; no per-reason branching).

### §C The agent seams (`lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`)

- **`Agent::Chat#swap_endpoint(client:, endpoint: {}, request_error: nil)`** (NEW) — replaces `@client`/`@endpoint` and CLEARS `@request_error` (a resolvable swap retires the old failure; an unresolvable target never reaches the seam — the gate refuses first). `summary_chat` needs NO change (it reads `@client`/`@request_error`/`@endpoint` at construction — a compaction after the swap sees the swapped pair). The `client:` CONSTRUCTOR kwarg is UNCHANGED.
- **`Agent::Loop#switch_model(...)` gains `client: nil, endpoint: nil`** — nil = keep the current client (the frozen nil-contract: every injected-client test, the same-provider switch); non-nil → `@chat.swap_endpoint(client:, endpoint: endpoint || {})` BEFORE `apply_facts` (the new pair is never served on the old endpoint). The existing kwargs are untouched.
- **`Agent::Loop#current_model_pair -> [provider, model_id, thinking_level]`** (NEW reader) — the LIVE pair (the Manager's inherited arm; the surface gate's same/cross discriminator). The loop stays catalog-free.

### §D The surface seams (`lib/tart/render/chat.rb`)

- **The constructor gains `settings: nil`** → `@settings` (the merged settings hash — the FILE tier the gate reads; nil = a degenerate construction, the gate stays disengaged).
- **`switch_endpoint_kwargs(entry)`** (NEW private) — the gate, BEFORE any mutation: returns `{}` unless `@endpoint && @models`; the current provider = the live agent pair when the agent answers `current_model_pair`, else `@endpoint[:provider]`; `{}` when the current provider is UNKNOWABLE (the degenerate arm — the legacy client-held switch) or the target is SAME-provider; else `Endpoints.provide(entry.provider, models: @models, settings: @settings, env: @env)` → `{client:, endpoint: {provider:, api_key:, api_base:}}`. `rescue ConfigValue::Error, Endpoints::Error => e` → `error_line(e.message)` + redraw + `nil` (the refusal marker).
- **`apply_model_selection`**: `swap = switch_endpoint_kwargs(entry)` runs FIRST; `return if swap.nil?` (the refusal: NO switch — nothing mutates); the existing mutations follow byte-identically, with `**swap` threaded onto `@agent&.switch_model(...)` LAST.
- **`runtime_model_ref`** (NEW public) — `@runtime_model` ONLY (never the footer fallback: a fresh boot's footer_data is unset when the first `start_session` runs — the probe's footer-placeholder defect, caught by the rig).
- **NOT TAKEN (the optional rider, declined — Grounds OQ-6):** `spawn_listing_fetch`/`listing_endpoint_parts` stay byte-identical.

### §E The subagents seams (`lib/tart/subagents/manager.rb`)

- **`child_env`**: the two API_KEY/API_BASE picks DROP the `|| @endpoint&.dig(...)` legs (the scrubbed parent env tier still propagates and still wins). Everything else in the closed pick list is byte-identical (I73/I80 laws compose untouched — Grounds §7).
- **`parent_model_pair`**: the LIVE read first — `loop = @agent.respond_to?(:call) ? @agent.call : @agent; pair = loop&.current_model_pair if loop&.respond_to?(:current_model_pair); return pair if pair && pair[0] && pair[1]` — else today's env read (byte-held: print parents pass no agent; bare test Managers).
- **The spawn refusal** (in `spawn_run`, after the model tier + I78 validation, BEFORE `apply_bridge`/the run-dir mkdir): EXPLICIT pin only (`source` non-nil): `scrubbed = ChildEnv.scrub(@env.to_h)`; `child_resolved = Shapes::ResolvedSettings.from_load(Settings.load(cwd: @cwd), identity: @identity, env: scrubbed)`; `facts = Endpoints.boot_facts(catalog, Shapes::ModelRef.new(provider:, id: model_id.to_s), identity:, resolved: child_resolved, env: scrubbed)`; `raise facts.fetch(:api_key_error) if facts[:api_key_error]`; `raise Endpoints::Error, "No API key for provider \"#{provider}\"" if facts[:api_key].nil?`. The raise rides the existing raise → `{error:}` tool-result path (SafeExecute). The inherited arm NEVER validates (I78 Law 4 held).
- **`attr_accessor :endpoint` and `@endpoint` are DELETED** (the two bin/tart assignment sites with them).

### §F Tests (the pin inventory; every new consumer test name carries `provider_swap` — the stable name-filter token; injected env hashes, never `ENV` in units; `Endpoints.clear_cache` in setup/teardown of every registry-touching pin; no live API)

- **NEW `test/endpoints_test.rb`** (11 methods at the probe; floor 10): the mid-session chain (block literal / `$VAR` resolved / `$VAR` unresolvable → the exact I119 string, no settings fall-through / `!command` cut + canary / the settings FILE tier / the ENV-TIER EXCLUSION negative — a set `TART_API_KEY` never feeds a non-boot provider / the two named refusals) + the cache (forth-and-back reuse, `$VAR`-once-per-process, distinct providers, `clear_cache`) + `seed` reuse/replace + `boot_facts` chain + `carry_facts` never-raise (key refusal and base refusal, uniformly keyless).
- **`test/launcher_smoke_test.rb`** (+4): the boot arm (env tier wins; the boot client IS the registry's cached entry — `assert_same`); the carry arm (a carried beta ref under an alpha `boot_provider:` resolves beta's block key/base — never the launcher pin); the carry never-raise (an unresolvable carried `$VAR` → keyless + `request_error` carried); `new_session_boot_ref` (the runtime ref rides; no runtime switch → boot tiers; nil surface → boot tiers).
- **`test/agent_loop_test.rb`** (+4; the HELD pin re-seats COMMENT-ONLY — its asserts hold byte-identically as the nil-means-keep contract): `switch_model(client:)` threads the swap + clears `request_error`; the TWO-SERVER reroute (boot on A, switch to B, the next request lands on B with B's key and A sees NOTHING); `current_model_pair` before/after a switch; `summary_chat` after a swap (the compaction request carries the swapped client + key — AC6).
- **`test/chat_test.rb`** (+4; `with_chat` gains `settings:`): the cross-provider gate threads the registry client + endpoint facts (a recording stub); the refusal (an unresolvable gamma → the `Error: No API key for provider "gamma"` row, NO runtime-model/thinking/loop mutation); same-provider → no client kwarg; the degenerate surface (three-key boot facts) → the legacy switch.
- **`test/subagents_test.rb`** (+4; the I119 inheritance pin RE-SEATS to the omission law — the declared flip, Grounds §6-a): the spawn refusal (a keyless pinned provider → `Endpoints::Error`, the named message, NO run dir); the env-tier positive (an explicit parent env key satisfies the pre-flight — no refusal); the LIVE pair (a stub agent answering `current_model_pair` beats the boot env pins); the env fallback holds without an agent.
- **`test/env_template_children_inherit_the_parent_resolved_endpoint_key`** RE-SEATS as `test_env_template_child_env_omits_the_parent_endpoint_fallback` (the child env OMITS the key/base when the parent has none — the I49 supersession pinned as the new law).
- **UNTOUCHED, must stay green:** every other test file (the I119 `env_template` battery verbatim — the `boot-discipline` gate re-runs its legs: print 1, launcher 7, agent_loop 2, chat 4, models 1), `test/subagents_e2e_test.rb`, `test/flow_test.rb`, `test/support/*`.

### §G Docs (frozen content; the gate greps the tokens)

- **`README.md`** — the catalog section gains the endpoint-follows-model paragraph (frozen tokens: "The endpoint FOLLOWS the model", "BOOT-ONLY", the switch refusal naming the error row, `/new` keeping the current pair, compaction riding the current client); the Subagents section gains the child resolution paragraph (frozen token: "boot endpoint facts never ride the child env" — the pinned child resolves its own block, the explicit parent env tier still wins, an unpinned child inherits the parent's CURRENT pair).
- **`CHANGELOG.md`** — a new first bullet under `## Unreleased` → `### Changed` carrying `Tart::Endpoints`, the four consumer behaviors, the `Manager#endpoint` deletion, the I49 supersession, and the `model_change` follow-up.
- **`bin/tart` help** — UNTOUCHED this iteration (the boot chain's user-facing contract did not change; no new flags).

- **Boundaries.**
  - **May touch (the frozen 13-path set — exactly):** `lib/tart/endpoints.rb` (NEW), `bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`, `lib/tart/render/chat.rb`, `lib/tart/subagents/manager.rb`, `README.md`, `CHANGELOG.md`, `test/endpoints_test.rb` (NEW), `test/launcher_smoke_test.rb`, `test/agent_loop_test.rb`, `test/chat_test.rb`, `test/subagents_test.rb`.
  - **Must NOT touch (byte-identical to `4b67b1d`):** `lib/tart/models.rb` (incl. `Config#resolve` — verified correct, DO NOT TOUCH), `lib/tart/config_value.rb` (the I119 resolver — consumed, never modified), `lib/tart/settings.rb`, `lib/tart/subagents.rb` + `profiles.rb` + `supervisor*.rb`, `lib/tart/mcp.rb` + `lib/tart/mcp/*` (the I73 scrub construction included), `lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/child_env.rb`, `lib/tart/render/model_menu.rb`, `lib/tart/models/vendored.rb` + `listing.rb`, `lib/tart/schemas/*`, `lib/tart/shapes/*`, `lib/tart/tools/*`, `lib/tart.rb`, `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions, `test/mcp_test.rb`, `test/models_test.rb`, `test/print_test.rb`, `test/subagents_e2e_test.rb`, `test/support/*`, every wire/session golden literal, and anything under `repos/pi` or `build/pi-oracle-v1.6.0` (read-only oracles). NO `bundle config set`.
  - **Out of scope:** `model_change` recording + resume restore (the named follow-up); `mcp-print-reactor` (the standing backlog candidate); `baseUrl` template expansion; the openrouter `thinkingFormat` compat (`Models.dialect_for`'s DEFAULT_DIALECT arm — untouched); the `/model` menu's live listing (the rider DECLINED — §D); the listing's boot-facts fallback tier after a switch (the recorded menu-only residual, Grounds OQ-6); the empty-string `<IDENTITY>_API_KEY` env-tier asymmetry (I119 OQ-6, untouched).
  - **Hazards (read first):** (1) `MockLLMServer#captured_request_logs` DRAINS — read `request_count` (a live peek) BEFORE any drain, and the mock scripts are ONE-SHOT queues — re-script per leg. (2) The registry's cache is PROCESS-GLOBAL: `Endpoints.clear_cache` in setup/teardown of every registry-touching pin, or cross-test pollution flares inside a file. (3) A trailing keyword binds a positional Hash under this Ruby (`m(a, b, c, identity: "x")` → the 4th positional is `{identity: "x"}`) — `new_session_boot_ref` takes `identity:` as a KEYWORD; pass it keyword-form (the probe's rig run caught the positional slip). (4) `Fast::Completions::Client.new(base_url: nil)` RAISES (`URI::InvalidURIError`) — the never-raise arms must thread a fallback base (the refused carry arm is uniformly keyless with `fallback_base:`). (5) The surface gate MUST NOT consult `current_model_ref` for the carryover — the footer fallback threads a `no-model` placeholder at the first startup (footer_data unset); `runtime_model_ref` is the only safe source (the probe's first rig run caught it). (6) `Agent::Loop` exposes no `chat` reader — assert on the injected chat object. (7) Do NOT add a keyword parameter to `Mcp.tools_for` (the bare-Hash positional caller at `test/flow_test.rb:201`). (8) `/bin/sh` gates: no `case` inside `$( )`; heredoc terminators at column 0. (9) No wall-clock asserts; the suite is PARALLEL-ONLY; `t120cache/` is disposable scratch. (10) The spawn refusal mirrors the CHILD's boot chain (env tier → block → settings over the SCRUBBED env — `Settings.load`'s view built with `env: scrubbed`), refusal on the KEY only — a settings-only chain refuses children the env tier legitimately feeds (the probe hit it).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/endpoints.rb
    - bin/tart
    - lib/tart/agent/chat.rb
    - lib/tart/agent/loop.rb
    - lib/tart/render/chat.rb
    - lib/tart/subagents/manager.rb
    - README.md
    - CHANGELOG.md
    - test/endpoints_test.rb
    - test/launcher_smoke_test.rb
    - test/agent_loop_test.rb
    - test/chat_test.rb
    - test/subagents_test.rb
```

- **Effort.** HIGH (set at dispatch): a fully-specified contract with a pre-verified reference arm (`probe/I120-provider-swap` @ `6154bb5`, all nine gates GREEN at the canonical seat), but six production files of exactly-once seam edits, two declared re-seats, a 27-pin battery across five test files, and a process-global cache whose hygiene the gates police — no novel design work.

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
`architect rehearse provider-swap` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze provider-swap` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse provider-swap` — before the freeze, while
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
subsection per lane. A copy is written to build/I120-provider-swap-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section provider-swap prompt --append --lane <lane> --from build/I120-provider-swap-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I120-provider-swap-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence provider-swap --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section provider-swap verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify provider-swap`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
