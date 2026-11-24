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

**AC1. The registry is the one resolution seam, and the identity env tier is boot-only.** `Tart::Endpoints` (`lib/tart/endpoints.rb`) exposes the frozen API (§A): `boot_facts` (today's bin/tart chain VERBATIM, never raises, the carried `api_key_error`), `resolve_facts` (the mid-session chain — the block's `apiKey` via `ConfigValue.resolve!` at the use seam, its `ConfigValue::Error` propagating unwrapped with pi's exact strings and never falling through; else the settings FILE tier read directly off the merged hash, never `resolve_setting`; else the named `No API key for provider "<key>"` refusal; `baseUrl` = the block's own only, else `No baseUrl for provider "<key>"`), `carry_facts` (the never-raise wrapper — a refused arm uniformly keyless, the base falling to the fallback, the named error carried), `provide`/`seed` (the per-provider process-lifetime client cache — first resolution authoritative, the `$VAR`-resolves-once staleness documented in-file; the boot provider's seeded client is what a switch back reuses), and `clear_cache` (the test seam). The mid-session chain NEVER reads the identity env tier: a set `<IDENTITY>_API_KEY` (the boot provider's launcher pin) never feeds a different provider — pinned by the trap-negative unit. The file carries no exec surface and no lock. Backed by `endpoints-units` (declared-RED at the base — the file does not exist).

**AC2. A cross-provider `/model` switch routes the wire to the target provider; a refusal never half-applies.** On a launcher-wired surface the gate (`switch_endpoint_kwargs`) runs BEFORE any mutation: a cross-provider target resolves through `Endpoints.provide` and threads the registry's client + facts through `Loop#switch_model`'s new `client:`/`endpoint:` kwargs into `Chat#swap_endpoint` — the next request lands on the TARGET provider's endpoint carrying ITS key (the two-server pin: boot on A, switch to B, B sees the request with B's key, A sees NOTHING), compaction follows (AC6), and a switch BACK reuses the cached client (the launcher pin rides home). A same-provider switch threads NO client (no rebuild). An unresolvable target key/base at switch time = `error_line(<the named error>)` and NO switch: no `@runtime_model`, no thinking-level, no loop-seam mutation (pi's `setModel` throws before the assignment; the UI catches and shows — agent-session.ts:2659-2662, interactive-mode.ts:5435-5453). The degenerate construction (no boot facts, or the pre-I120 three-key facts shape — no `:provider`) keeps the legacy client-held switch. The `client:` constructor kwarg on `Agent::Chat` is unchanged (the injected-client battery holds); `switch_model`'s nil-client is the frozen keep-current contract (the re-seated I119 HELD pin's asserts hold byte-identically). Backed by `provider-swap-pins` (declared-RED at the base — runs=0) legs agent_loop + chat.

**AC3. Subagent children resolve their own provider; an unpinned child inherits the LIVE pair; a bad pin refuses the spawn.** `child_env`'s API_KEY/API_BASE picks drop the `@endpoint` fallback tier (the scrubbed parent env tier still propagates and still wins — the I49 §3b/I48 P0-4 supersession, the declared re-seat pinning the omission law): a child PINNED to a different provider resolves that provider's models.json block through the same registry at its OWN boot — proven hermetically in BOTH directions by real `bin/tart -p` children against two local servers (the pinned-beta child's request lands on B with `Bearer beta-key`, A sees zero; the pinned-alpha child symmetric). An UNPINNED child inherits the parent's CURRENT pair — the `@agent` callable's `Agent::Loop#current_model_pair` live read, proven across a mid-session switch (env pins alpha, the live loop on beta → the child boots beta; at the base the child followed the frozen env pins). A child pinned (call `model:` or profile `model:`) to a provider whose key would not resolve at the child's own boot REFUSES the spawn with the named error (the pre-flight mirrors the child's boot chain over the scrubbed env; refusal on the KEY only) — the raise rides the existing raise → `{error:}` tool-result path and NO run dir is created. The inherited arm never validates (I78 Law 4 held); `Manager#endpoint` and its two bin/tart assignment sites are DELETED; the I73 scrub construction and the closed pick list are otherwise byte-identical. Backed by `swap-child-e2e` (declared-RED at the base: `leg1 ... a=1 b=0` — the pinned child posted to the PARENT's server with the parent's key; leg3 `model="a-1"`; leg4 `refused=false` + a run dir) + `provider-swap-pins` leg subagents.

**AC4. `/new` keeps the current model pair.** `start_session` threads the surface's RUNTIME model ref as the boot override when one is set (persisted and non-persisted switches alike — a deliberate, itemized deviation from pi, whose `/new` re-resolves the SAVED default; Grounds §6-d), else today's boot tiers byte-identically. The carried provider resolves through the MID-SESSION chain when it differs from the process-boot provider (never the identity env tier — the launcher pin governs its own provider only, `/new` included) and through the BOOT chain when it is the boot provider; an unresolvable carried key/base boots KEYLESS with the named error carried (the I119 never-raise discipline at the `/new` seat — `/new` never crashes the session). The carry source is `runtime_model_ref` (the runtime switch ONLY — the footer fallback would thread a `no-model` placeholder at the first startup; the probe's rig run caught that defect cold). Backed by `provider-swap-pins` leg launcher (the boot arm, the carry arm, the carry never-raise, `new_session_boot_ref`).

**AC5. The I119 boot discipline is regression-pinned.** The carried `env_template` battery stays green under the refactor: `endpoint_facts` is a one-line delegation to `Endpoints.boot_facts` and every I119 launcher pin holds byte-for-byte through it; `require_api_key` is untouched; the never-raise boot law holds (the keyless client + carried `request_error`, the first request failing by name — the I60 trace); the loaders still never resolve (the raw template rides `Models.load` output); the print-mode first-request failure (exit 1 + stderr) holds. Backed by `boot-discipline` (GREEN at the base AND at the arm — the regression guard: print 1, launcher 7, agent_loop 2, chat 4, models 1).

**AC6. Compaction follows the swap.** A `summary_chat` built AFTER a cross-provider switch inherits the CURRENT client — its request lands on the target provider with the target's key — and the swap seam CLEARS a boot-carried `request_error` (a resolvable swap retires the old failure). Backed by `provider-swap-pins` (the agent_loop summary pin).

**AC7. The standing zero-change bar.** The full suite is 0F/0E under the frozen measurement prefix with the count a FINDING (1795 at the base; 1822 at the probe arm = +27 pins), the wire golden (BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params `d4cc39c6…`) and the seven session goldens EXACT, the seam bench OK. Lane-seat wire-golden BODY reds are the RECORDED I105-F9 `<cwd>` pointer class (probe: BODY `5dcce923…` at the lane-shaped seat, `d7bb1b19…` exact at the canonical seat) — the judge re-proves at the canonical seat, never amends. Backed by `suite-par`, `wire-golden`, `seam-bench` (all GREEN at the base — standing guards).

**AC8. Scope, deviations itemized, docs, and process.** The lane's delta vs `4b67b1d` is inside the frozen 13-path touch set; the MUST-NOT files are byte-identical (`models.rb` incl. `Config#resolve`, `config_value.rb`, `settings.rb`, the MCP seam incl. the I73 scrub construction, the listing transport, `subagents.rb`/`profiles.rb`, `print.rb`, the e2e/flow/support test files); the deletion laws are structural (no `attr_accessor :endpoint`/`@endpoint` in manager.rb, no `*.endpoint` assignment in bin/tart, no `@endpoint&.dig` in the child env); the registry references live only at its consumers (the loaders/reference nothing); the README carries the endpoint-follows-model paragraph + the boot-only env tier + the child resolution law; the CHANGELOG `Unreleased → Changed` entry exists; pi (the retired clone and the promoted oracle worktree) is untouched. The deviations are itemized in the arch file (the I49 child-env supersession, the `Manager#endpoint` deletion, the boot-only env tier, the `/new` current-pair carry as a deliberate pi deviation, the provider-named refusal message) — never silent. No builder commits (`architect verify`); no push. Backed by `scope-docs` (declared-RED at the base: the registry missing) + `oracle-pins` (GREEN at the base — the standing environment-static guard).

### Rehearsal declaration (pre-freeze, this session)

The nine gates were cold-verified at BOTH arms this session. At the PROBE arm (`probe/I120-provider-swap` @ `6154bb5`, staged at the canonical seat `repos/tart`, restored to `project/pi-1.6-merge` @ `4b67b1d` byte-clean after): all nine GREEN — `ENDPOINTS_UNITS_OK 11 runs, 37 assertions`; `PROVIDER_SWAP_PINS_OK legs=4` (launcher 4, agent_loop 4, chat 4, subagents 4); `BOOT_DISCIPLINE_OK legs=5`; `SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok`; `SCOPE_DOCS_OK touch_set=13 registry_exec_free=1 endpoint_accessor_deleted=1 child_env_fallback_dropped=1 docs=2`; `SUITE_PAR_OK arm=provider-swap runs=1822` (0F/0E/5S, wall 37.4 s); `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…`); `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`. At the BASE (`repos/tart` @ `4b67b1d`, the rehearsal seat): the four standing guards + `boot-discipline` GREEN (`SUITE_PAR_OK runs=1795` 0F/0E/5S wall 38 s; wire-golden BODY `d7bb1b19…` EXACT at the canonical seat) and the four new gates DECLARED-RED with clean discriminating lines, each measured this session: `endpoints-units` → "No such file or directory -- test/endpoints_test.rb"; `provider-swap-pins` → "test/launcher_smoke_test.rb runs=0 below floor 4"; `swap-child-e2e` → `SWAP_CHILD_E2E_FAIL leg1 state=completed a=1 b=0 | leg2 ... a=0 b=1 | leg3 ... model="a-1" | leg4 refused=false dirs=[...]` (the pinned child posted to the PARENT's server with the parent's key — the defect itself; the unpinned child followed the frozen env pins; the bad pin spawned a run dir); `scope-docs` → "lib/tart/endpoints.rb missing". At the LANE-shaped seat (`tmp/i120/wt`) the wire-golden BODY reads `5dcce923…` (TOOLS/params/session exact) — the recorded `<cwd>` class. RED discriminates; GREEN at the base is the standing guard property; BROKEN is advisory only.

```gates
- id: endpoints-units
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I120 AC1 — the provider-keyed registry's unit battery: the mid-session
    # chain (block apiKey via ConfigValue at the use seam -> the settings FILE
    # tier -> the named refusal; baseUrl = the block's own only), the BOOT-ONLY
    # identity env tier (never read for a non-boot provider — the trap this
    # registry closes), the never-raise boot/carry facts, and the per-provider
    # in-process client cache. The whole file runs (no name filter); runs is a
    # FINDING with a floor (>= 10 test methods), never a target.
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/endpoints_test.rb 2>&1); ec=$?
    line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
    [ -n "$line" ] || { echo "FAIL endpoints-units: no minitest summary (ec=$ec)"; printf '%s\n' "$out" | tail -5; exit 1; }
    printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || { echo "FAIL endpoints-units: not green ($line)"; exit 1; }
    runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
    [ "$runs" -ge 10 ] || { echo "FAIL endpoints-units: runs=$runs below the floor 10"; exit 1; }
    echo "ENDPOINTS_UNITS_OK $line (runs a FINDING; floor 10)"
  expect:
    exit_code: 0
    stdout_match: ENDPOINTS_UNITS_OK
- id: provider-swap-pins
  ac: AC2
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC2/AC3/AC5/AC6 — the consumer pins by NAME FILTER: every new
    # consumer test carries `provider_swap` in its name; each file must answer
    # runs > 0 (the vacuous-green hazard is asserted against explicitly) and
    # 0F/0E. Floors are minimums; the counts are FINDINGS.
    # Legs: launcher (build_chat boot/carry arms + the /new boot-ref helper),
    # agent_loop (the client: threading, the two-server reroute, the live-pair
    # reader, compaction-on-the-swapped-client), chat (the surface gate:
    # cross-provider threads the registry client, refusal = error row + NO
    # partial switch, same-provider = no client, degenerate surface = legacy),
    # subagents (the spawn refusal, the env-tier pre-flight satisfaction, the
    # LIVE parent pair, the env fallback).
    fail() { echo "FAIL provider-swap-pins: $1"; exit 1; }
    leg() {
      out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$1" -n /provider_swap/ 2>&1); ec=$?
      line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
      [ -n "$line" ] || { fail "$1 produced no minitest summary (ec=$ec): $(printf '%s\n' "$out" | tail -3 | tr '\n' ' ')"; }
      runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
      [ "$runs" -ge "$2" ] || fail "$1 runs=$runs below floor $2 ($line) — the provider_swap filter must answer > 0"
      printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || fail "$1 not green ($line)"
      echo "LEG_OK $1 $line"
    }
    leg test/launcher_smoke_test.rb 4
    leg test/agent_loop_test.rb 3
    leg test/chat_test.rb 4
    leg test/subagents_test.rb 4
    echo "PROVIDER_SWAP_PINS_OK legs=4 (runs are FINDINGS)"
  expect:
    exit_code: 0
    stdout_match: PROVIDER_SWAP_PINS_OK
- id: swap-child-e2e
  ac: AC3
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC4 — the REAL-child cross-provider proofs (hermetic, two local
    # MockLLMServers, a staged three-provider catalog — alpha -> A, beta -> B,
    # gamma keyless): a child PINNED to a different provider resolves that
    # provider's block at its OWN boot, in BOTH directions; an UNPINNED child
    # inherits the parent's LIVE pair (proven across a mid-session switch);
    # a pinned child whose key would not resolve REFUSES the spawn with the
    # named error (no child process).
    # Era tolerance: the pre-I120 Manager exposed endpoint= — the probe
    # assigns the parent's BOOT facts there when the base API exists (the
    # production wiring this iteration deletes), so the BASE reproduces the
    # defect (the child posts the pinned id to the PARENT's server with the
    # parent's key) and the arm proves the cure.
    S=$(mktemp -d /tmp/t120ce.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "fileutils"
    require "json"
    require "tmpdir"
    require "open3"
    require File.expand_path("test/support/mock_llm_server", Dir.pwd)
    require "tart"
    
    failures = []
    server_a = MockLLMServer.new.start
    server_b = MockLLMServer.new.start
    server_a.script([{type: :stream, content: "from a"}])
    server_b.script([{type: :stream, content: "from b"}])
    saved_home = ENV["HOME"]
    home = Dir.mktmpdir("i120-child-")
    cwd = Dir.mktmpdir("i120-cwd-")
    begin
      ENV["HOME"] = home
      FileUtils.mkdir_p(File.join(home, ".tart"))
      File.write(File.join(home, ".tart", "models.json"), JSON.generate(
        "default" => "alpha/a-1",
        "providers" => {
          "alpha" => {"baseUrl" => server_a.url, "apiKey" => "alpha-key", "models" => [{"id" => "a-1"}]},
          "beta" => {"baseUrl" => server_b.url, "apiKey" => "beta-key", "models" => [{"id" => "b-1"}]},
          "gamma" => {"baseUrl" => "http://gamma.invalid/v1", "models" => [{"id" => "g-1"}]}
        }))
      env = {"PATH" => ENV.fetch("PATH"), "HOME" => home}
      manager = lambda do |extra_env = {}, agent = nil|
        Tart::Subagents::Manager.new(cwd: cwd, home: File.join(home, "subagents"), identity: "pi",
          env: env.merge(extra_env), hooks: Tart::Hooks.new, root: File.join(home, ".tart"), agent: agent)
      end
    
      # NOTE: captured_request_logs DRAINS the queue — every count is a
      # request_count PEEK read BEFORE the leg's drain (the I119 hazard law).
      # Leg 1 — cross-provider child, A-parent shape -> pinned B: the request
      # lands on B carrying B's key; A sees NOTHING.
      m = manager.call
      m.endpoint = {api_key: "alpha-key", api_base: server_a.url} if m.respond_to?(:endpoint=)
      a0 = server_a.request_count
      b0 = server_b.request_count
      run = m.spawn_run(agent: "worker", task: "t", async: false, model: "beta/b-1", timeout_ms: 0, tool_timeout_ms: 0)
      failures << "leg1 state=#{run[:state]} a=#{server_a.request_count - a0} b=#{server_b.request_count - b0}" unless
        run[:state] == :completed && server_a.request_count == a0 && server_b.request_count == b0 + 1
      log = server_b.captured_request_logs.first
      failures << "leg1 auth=#{log && log[:headers]['authorization'].inspect}" unless
        log && log[:headers]["authorization"] == "Bearer beta-key"
      failures << "leg1 model=#{log && log[:body]['model'].inspect}" unless log && log[:body]["model"] == "b-1"
    
      # The mock scripts are ONE-SHOT queues (a scripted answer is consumed by
      # the request that reads it) — every leg re-scripts its server.
      server_a.script([{type: :stream, content: "from a"}])
      server_b.script([{type: :stream, content: "from b"}])
    
      # Leg 2 — the reverse: a B-parent shape -> pinned A.
      m2 = manager.call
      m2.endpoint = {api_key: "beta-key", api_base: server_b.url} if m2.respond_to?(:endpoint=)
      a1 = server_a.request_count
      b1 = server_b.request_count
      run2 = m2.spawn_run(agent: "worker", task: "t", async: false, model: "alpha/a-1", timeout_ms: 0, tool_timeout_ms: 0)
      failures << "leg2 state=#{run2[:state]} a=#{server_a.request_count - a1} b=#{server_b.request_count - b1}" unless
        run2[:state] == :completed && server_b.request_count == b1 && server_a.request_count == a1 + 1
      log2 = server_a.captured_request_logs.first
      failures << "leg2 auth=#{log2 && log2[:headers]['authorization'].inspect}" unless
        log2 && log2[:headers]["authorization"] == "Bearer alpha-key"
    
      # Leg 3 — the LIVE pair: an unpinned child of a parent whose ENV pins say
      # alpha but whose LOOP switched to beta mid-session spawns on the CURRENT
      # pair (the request lands on B), not the frozen boot pins.
      parent_chat = Tart::Agent::Chat.new(client: Fast::Completions::Client.new(base_url: server_a.url,
        api_key: "alpha-key", timeout: 10), model_id: "a-1", provider_key: "alpha")
      parent_loop = Tart::Agent::Loop.new(chat: parent_chat, tools: {})
      parent_loop.switch_model("b-1", provider: "beta", model_reasoning: false)
      # The manager env pins the BOOT pair (alpha) with NO key/base tier — the
      # live pair must beat the pins, and the child resolves the CARRIED
      # provider's own block (no env override to mask it).
      m3 = manager.call({"PI_MODEL" => "a-1", "PI_PROVIDER" => "alpha"}, parent_loop)
      server_b.script([{type: :stream, content: "from b"}])
      b2 = server_b.request_count
      run3 = m3.spawn_run(agent: "worker", task: "t", async: false, timeout_ms: 0, tool_timeout_ms: 0)
      failures << "leg3 state=#{run3[:state]} a=#{server_a.request_count - a1} b=#{server_b.request_count - b2}" unless
        run3[:state] == :completed && server_b.request_count == b2 + 1
      log3 = server_b.captured_request_logs.last
      failures << "leg3 model=#{log3 && log3[:body]['model'].inspect} auth=#{log3 && log3[:headers]['authorization'].inspect}" unless
        log3 && log3[:body]["model"] == "b-1" && log3[:headers]["authorization"] == "Bearer beta-key"
    
      # Leg 4 — the spawn refusal: a child pinned to the KEYLESS gamma refuses
      # the spawn with the named error; NO run dir, NO child process.
      m4 = manager.call
      before = Dir.children(m4.home)
      refused = false
      begin
        m4.spawn_run(agent: "worker", task: "t", async: false, model: "gamma/g-1", timeout_ms: 0, tool_timeout_ms: 0)
      rescue Tart::Endpoints::Error => e
        refused = e.message == 'No API key for provider "gamma"'
        failures << "leg4 message=#{e.message.inspect}" unless refused
      end
      failures << "leg4 refused=#{refused} dirs=#{Dir.children(m4.home) - before}" unless
        refused && (Dir.children(m4.home) - before).empty?
    rescue StandardError => e
      failures << "probe raised: #{e.class}: #{e.message} (#{e.backtrace&.first(2)&.join(' | ')})"
    ensure
      ENV["HOME"] = saved_home
      server_a.stop
      server_b.stop
      FileUtils.rm_rf(home)
      FileUtils.rm_rf(cwd)
    end
    abort "SWAP_CHILD_E2E_FAIL #{failures.join(' | ')}" unless failures.empty?
    puts "SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/probe.rb" 2>&1); ec=$?
    rm -rf "$S"
    printf '%s\n' "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL swap-child-e2e: probe ec=$ec (see the failure lines above — the base-arm shape: the pinned child posts to the PARENT's server with the parent's key)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'SWAP_CHILD_E2E_OK legs=4' || { echo "FAIL swap-child-e2e: sentinel missing"; exit 1; }
    echo "SWAP_CHILD_E2E_SENTINEL"
  expect:
    exit_code: 0
    stdout_match: SWAP_CHILD_E2E_SENTINEL
- id: boot-discipline
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I120 AC5 — the I119 boot discipline REGRESSION-PINNED at the touched
    # files: the env_template filters (the carried pin battery) must stay green
    # under the registry refactor — the request_error boot law (keyless client
    # + carried named error, first request fails by name), require_api_key, the
    # never-raise boot, the endpoint_facts delegation (the I119 launcher pins
    # hold byte-for-byte through it), and the re-seated HELD pin (nil-client
    # semantics). Legs: print, launcher, agent_loop, chat + the loader pin
    # (models.rb byte-untouched — the raw template still rides load output).
    # Floors are the I119 counts (minimums; the files may only grow).
    fail() { echo "FAIL boot-discipline: $1"; exit 1; }
    leg() {
      out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$1" -n "$2" 2>&1); ec=$?
      line=$(printf '%s\n' "$out" | grep -E '^[0-9]+ runs, [0-9]+ assertions, [0-9]+ failures, [0-9]+ errors' | tail -1)
      [ -n "$line" ] || { fail "$1 $2 produced no minitest summary (ec=$ec)"; }
      runs=$(printf '%s\n' "$line" | sed -n 's/^\([0-9]*\) runs.*/\1/p')
      [ "$runs" -ge "$3" ] || fail "$1 $2 runs=$runs below floor $3 ($line)"
      printf '%s\n' "$line" | grep -q ', 0 failures, 0 errors,' || fail "$1 $2 not green ($line)"
      echo "LEG_OK $1 $line"
    }
    leg test/print_test.rb /env_template/ 1
    leg test/launcher_smoke_test.rb /env_template/ 7
    leg test/agent_loop_test.rb /env_template/ 2
    leg test/chat_test.rb /env_template/ 3
    leg test/models_test.rb /env_template_load/ 1
    echo "BOOT_DISCIPLINE_OK legs=5 (the I119 carried battery held)"
  expect:
    exit_code: 0
    stdout_match: BOOT_DISCIPLINE_OK
- id: suite-par
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC7 — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t120cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t120cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T120_CACHE:-$PWD/t120cache}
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
    echo "SUITE_PAR_OK arm=provider-swap runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: wire-golden
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I120 AC7 — carried from I118's frozen fence byte-for-byte apart from the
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
    TM=$(mktemp -d /tmp/t120tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t120-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t120-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t120-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t120-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t120-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t120sg.XXXXXX)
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
    # I120 AC8 — scope + the static laws + docs, judged from the tree itself.
    # (a) the lane's delta vs the base `4b67b1d` (tracked diff + untracked files,
    #     the disposable t<N>cache/ scratch excluded) is INSIDE the frozen touch
    #     set; (b) the MUST-NOT files are byte-identical to the base (the
    #     catalog loader incl. Config#resolve — verified correct 2026-11-23 and
    #     untouched; the I119 resolver; settings; the MCP seam; the I73 scrub
    #     construction; the listing transport); (c) the deletion laws: the
    #     Manager#endpoint accessor is GONE (attr + both bin/tart assignments);
    #     the child-env @endpoint fallback tier is GONE; (d) the registry has
    #     no exec surface; the loaders/listing reference no registry;
    # (e) docs: the README's endpoint-follows-model paragraph + the child
    #     resolution law; the CHANGELOG Unreleased entry.
    BASE=4b67b1d
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    touch_set="lib/tart/endpoints.rb bin/tart lib/tart/agent/chat.rb lib/tart/agent/loop.rb lib/tart/render/chat.rb lib/tart/subagents/manager.rb README.md CHANGELOG.md test/endpoints_test.rb test/launcher_smoke_test.rb test/agent_loop_test.rb test/chat_test.rb test/subagents_test.rb"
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
    git diff --quiet "$BASE" -- lib/tart/models.rb lib/tart/models/vendored.rb lib/tart/models/listing.rb lib/tart/config_value.rb lib/tart/settings.rb lib/tart/subagents.rb lib/tart/subagents/profiles.rb lib/tart/subagents/supervisor.rb lib/tart/mcp.rb lib/tart/mcp/stdio.rb lib/tart/mcp/config.rb lib/tart/print.rb lib/tart/identity.rb lib/tart/child_env.rb lib/tart/render/model_menu.rb lib/tart/schemas lib/tart/shapes lib/tart/tools lib/tart.rb Gemfile Gemfile.lock tart.gemspec test/mcp_test.rb test/models_test.rb test/print_test.rb test/support test/subagents_e2e_test.rb || fail "a MUST-NOT file moved vs $BASE"
    [ -f lib/tart/endpoints.rb ] || fail "lib/tart/endpoints.rb missing"
    grep -q 'attr_accessor :endpoint' lib/tart/subagents/manager.rb && fail "Manager#endpoint survives (the accessor is deleted)"
    grep -q '@endpoint' lib/tart/subagents/manager.rb && fail "the Manager's @endpoint copy survives"
    grep -qE '(manager&\.endpoint|subagents_manager\.endpoint|manager\.endpoint =)' bin/tart && fail "a bin/tart endpoint assignment survives"
    grep -q '@endpoint&.dig' lib/tart/subagents/manager.rb && fail "the child-env @endpoint fallback tier survives"
    if grep -v '^[[:space:]]*#' lib/tart/endpoints.rb | grep -nE '(^|[^a-zA-Z_.])(system|exec|spawn|popen)[[:space:]]*\(|`|Open3|Process\.spawn|IO\.popen' ; then fail "the registry carries an exec surface"; fi
    grep -q 'Endpoints' lib/tart/models.rb lib/tart/config_value.rb lib/tart/mcp.rb && fail "a loader/resolver references the registry (resolution lives at the consumers)"
    grep -q 'The endpoint FOLLOWS the model' README.md || fail "README does not document the endpoint-follows-model law"
    grep -q 'BOOT-ONLY' README.md || fail "README does not name the boot-only env tier"
    grep -q "boot endpoint facts never ride the child env" README.md || fail "README does not document the child resolution law"
    awk '/^## Unreleased/{u=1} /^## [0-9]/{u=0} u' CHANGELOG.md | grep -q 'Tart::Endpoints' || fail "CHANGELOG Unreleased carries no provider-swap entry"
    echo "SCOPE_DOCS_OK touch_set=13 registry_exec_free=1 endpoint_accessor_deleted=1 child_env_fallback_dropped=1 docs=2"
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

# I120 provider-swap — lane `core` (repo tart)

You are the builder for ONE lane of iteration `provider-swap`: eliminate "the
endpoint" as a session-lifetime fact — one provider-keyed client/endpoint
registry (`Tart::Endpoints`, `lib/tart/endpoints.rb`, NEW) resolves the boot
facts, the mid-session `/model` switch, the `/new` carryover, and the subagent
spawn seat, so a cross-provider switch routes the wire (and compaction, and
unpinned children) to the target provider with its key, a pinned child
resolves its own provider at its own boot, `/new` keeps the current model
pair, and every consumer that cached the boot fact derives instead. The lane
worktree is cut at `project/pi-1.6-merge` @ `4b67b1d` (the I119 integrated
tip); your deliverable is the WORKING-TREE state of that worktree: the
registry, the six consumer seams, the pin battery, the docs. pi is the
READ-ONLY oracle (`build/pi-oracle-v1.6.0` v1.6.0, `repos/pi` v1.1.0 retired —
both read-only); `Models::Config#resolve` is verified correct and must not be
touched; fast-llm stays FROZEN at 0.10.0.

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
`/Users/eric/architect/spaces/20261009-pi-port/build/I120-provider-swap-core/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER touch `repos/pi`, `build/pi-oracle-v1.6.0`,
  `repos/fast-llm`, the fork repo, or any remote.
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- Every seam edit is an EXACTLY-ONCE change at the named site; the spec's §A-§G
  are the contract — where the source drifted, STOP and report a PHASE 0
  disagreement.
- House style: the smallest change that does the job; pi line citations in
  why-comments where the letter names them (the I46/I27 idiom); tests terse,
  exercising public behavior, INJECTED env hashes (never `ENV` in units), no
  live API; every long command an explicit timeout.

## May touch (the frozen 13-path set — exactly; `architect verify` enforces it)

lib/tart/endpoints.rb   (NEW)
bin/tart
lib/tart/agent/chat.rb
lib/tart/agent/loop.rb
lib/tart/render/chat.rb
lib/tart/subagents/manager.rb
README.md
CHANGELOG.md
test/endpoints_test.rb  (NEW)
test/launcher_smoke_test.rb
test/agent_loop_test.rb
test/chat_test.rb
test/subagents_test.rb

## Must NOT touch (byte-identical to `4b67b1d`)

- `lib/tart/models.rb` (incl. `Config#resolve` — verified correct 2026-11-23, DO NOT
  TOUCH), `lib/tart/config_value.rb` (the I119 resolver — consumed, never modified),
  `lib/tart/settings.rb`, `lib/tart/subagents.rb` + `profiles.rb` + `supervisor*.rb`,
  `lib/tart/mcp.rb` + `lib/tart/mcp/*` (the I73 scrub construction included),
  `lib/tart/print.rb`, `lib/tart/identity.rb`, `lib/tart/child_env.rb`,
  `lib/tart/render/model_menu.rb`, `lib/tart/models/vendored.rb` + `listing.rb`,
  `lib/tart/schemas/*`, `lib/tart/shapes/*`, `lib/tart/tools/*`, `lib/tart.rb`
  (`endpoints.rb` is `require_relative`d from its consumers — the I73 idiom).
- `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `test/mcp_test.rb`,
  `test/models_test.rb`, `test/print_test.rb`, `test/subagents_e2e_test.rb`,
  `test/flow_test.rb`, `test/support/*`; every wire/session golden literal.
- Do NOT record `model_change` session entries (the named follow-up — deliberately
  not done); do NOT consolidate the `/model` listing onto the registry (the rider is
  DECLINED — `spawn_listing_fetch`/`listing_endpoint_parts` stay byte-identical); do
  NOT touch the openrouter `thinkingFormat` compat or the pre-existing print-mode MCP
  reactor defect (record, do not touch).

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed this session at the
  LOCAL probe `probe/I120-provider-swap` @ `6154bb5` (the tart object store; checked
  out at `tmp/i120/wt` in the space — read-only reference, never copy blindly: the
  spec's contract governs, the probe is one valid shape). Measured there: the suite
  **1822 runs / 0F / 0E / 5S, wall ≈38 s** (= the base's 1795 + 27 pins: 11 registry +
  4 launcher + 4 agent_loop + 4 chat + 4 subagents — the counts are FINDINGS, never
  targets); the wire golden BODY `d7bb1b19…` EXACT at the canonical seat; all NINE
  frozen gates GREEN at the probe arm (staged at `repos/tart`, seat restored
  byte-clean).
- At the LANE seat the wire-golden gate reads RED on the recorded I105-F9 `<cwd>`
  pointer class (BODY `5dcce923…` at the probe's worktree seat, TOOLS/params/session
  exact) — quote it in your report, do NOT chase or amend it; the judge re-proves at
  the canonical seat.
- At the BASE `4b67b1d` the four new gates are RED with the discriminating lines the
  spec's rehearsal declaration quotes (the pinned child posting to the PARENT's
  server with the parent's key is the defect itself) — your arm must turn them GREEN
  with nothing else red; `boot-discipline` is GREEN at BOTH arms (the I119 battery
  must hold through your refactor).

## Hazards (read first — every one struck at the probe)

1. `MockLLMServer#captured_request_logs` DRAINS the queue — read `request_count` (a
   live peek) BEFORE any drain; the mock scripts are ONE-SHOT queues (a scripted
   answer is consumed by the request that reads it — re-script per leg).
2. The registry's cache is PROCESS-GLOBAL — `Tart::Endpoints.clear_cache` in the
   setup/teardown of every registry-touching pin, or cross-test pollution flares
   inside a file (the suite runs files in one process).
3. A trailing keyword binds a positional Hash under this Ruby (`m(a, b, c, identity:
   "x")` → the 4th positional is `{identity: "x"}`) — `new_session_boot_ref` takes
   `identity:` as a KEYWORD; pass it keyword-form everywhere (the probe's rig run
   caught the positional slip cold).
4. `Fast::Completions::Client.new(base_url: nil)` RAISES (`URI::InvalidURIError`) — the
   never-raise arms must thread a fallback base (the refused carry arm is uniformly
   keyless with `fallback_base:`).
5. The `/new` carry source MUST be `runtime_model_ref` (the runtime switch ONLY) —
   `current_model_ref`'s footer fallback threads a `no-model` placeholder at the
   first startup (footer_data is not yet assigned; the probe's first rig run caught
   it).
6. `Agent::Loop` exposes no `chat` reader (the loop is catalog-free and receives
   clients) — assert on the injected chat object.
7. The spawn refusal mirrors the CHILD's boot chain (env tier → block → settings over
   the SCRUBBED env — `Settings.load`'s view built with `env: scrubbed`), refusal on
   the KEY only — a settings-only chain refuses children the env tier legitimately
   feeds (the probe hit it).
8. Do NOT add a keyword parameter to `Mcp.tools_for` (`test/flow_test.rb:201` passes
   a bare Hash positionally).
9. `/bin/sh` has no `set -e`; no `case` inside `$( )`; heredoc terminators at column 0.
10. No wall-clock asserts; the suite is PARALLEL-ONLY; `t120cache/` is disposable
    scratch (delete it before reporting if it exists). Do NOT run `bundle config set`;
    do NOT `git commit` (a signed commit hangs without the agent socket; you never
    commit anyway).

## Verification (exact — run from your lane worktree)

- Full suite (the standing prefix; ~40 s): `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`; then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N`.
- Per-file pins (each must answer runs > 0 — a 0-run filter exits 0 clean): `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /provider_swap/` for launcher_smoke/agent_loop/chat/subagents; the whole `test/endpoints_test.rb` (no filter); the I119 regression filters `-n /env_template/` on print/launcher/agent_loop/chat and `-n /env_template_load/` on models (the `boot-discipline` legs).
- The frozen gates live in the Acceptance Criteria section of the arch file (you cannot read `architecture/` — their bodies are reproduced in the Specification's "Tool guidance" and the pin inventory; the judge re-runs them). Run the nine gate bodies from YOUR seat after the build; the five new ones GREEN; quote every sentinel + leg line verbatim in the report.
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## The frozen Specification (verbatim from the arch file)


- **Objective.** Eliminate "the endpoint" as a session-lifetime fact: one provider-keyed client/endpoint registry (`Tart::Endpoints`, `lib/tart/endpoints.rb`, NEW) resolves the boot facts, the mid-session `/model` switch, the `/new` carryover, and the subagent spawn seat, so a mid-session switch to a different provider routes subsequent requests (and compaction, and unpinned children) to the target provider's endpoint with its key, a pinned child resolves its own provider at its own boot, `/new` keeps the current model pair, and every consumer that cached the boot fact derives instead (BRIEF §8: parity flows through FEATURES; the deviations are itemized, never silent). `Models::Config#resolve` is untouched (verified correct 2026-11-23); fast-llm stays FROZEN at 0.10.0 (the endpoint-immutable client is worked WITH — one client per provider — never around).

- **Output format.** The builder's report (`build/I120-provider-swap-core/report.md`) quotes RAW results only: the nine gate outputs from ITS OWN seat (verbatim sentinel lines + every leg line), the suite tail (`PARALLEL_OK`/`COVERAGE_OK` verbatim), the per-file `provider_swap` pin counts, any lane-seat red itemized against the recorded classes (the wire-golden `<cwd>` pointer — BODY `5dcce923…` at the probe's lane-shaped seat), the PHASE 0 section, a STATUS line. No commits (the CLI owns commits; the worktree arrives dirty).

- **Tool guidance (exact; cold-verified at the base `4b67b1d` and at the probe arm `6154bb5` this session).** Working dir `repos/tart` (the lane worktree at provision time). The suite prefix per the I119 digest: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`; run `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (parallel-only; ~38 s at the probe arm; the `t120cache/` scratch dir is disposable — delete it before reporting if it exists). Single-file legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<file>.rb -n /provider_swap/` (assert runs > 0 — a 0-run filter exits 0 clean). `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`. The frozen gates are in the Acceptance Criteria section (run them from your seat; the five new ones must be GREEN at your arm; `wire-golden` may red at the lane seat on the recorded `<cwd>` class — quote it, do not chase it). NO `bundle config set`; no gem/lock changes. Every long command an explicit timeout. Run `Endpoints.clear_cache` in the setup/teardown of every registry-touching pin (the suite runs files in one process — the cache is the cross-test pollution hazard).

#### §A The registry — `Tart::Endpoints` (`lib/tart/endpoints.rb`, NEW; module_function, env injected, lock-free per-process client cache)

- **API (frozen — six module functions + one error class):**
  - `Endpoints.boot_facts(models, ref, identity:, resolved:, env: ENV) -> {provider:, api_key:, api_base:, api_key_error:}` — bin/tart's `endpoint_facts` chain moved home VERBATIM (env tier first; the block key `ConfigValue.resolve!` at the use seam with `rescue ConfigValue::Error => e` → `api_key_error`; the settings view third; base: env tier || block || resolved view). NEVER raises. The `provider:` key is additive.
  - `Endpoints.resolve_facts(provider_key, models:, settings: nil, env: ENV) -> {api_key:, api_base:}` — the MID-SESSION chain, RAISES on refusal: the block's `apiKey` non-nil → `ConfigValue.resolve!` (its `ConfigValue::Error` propagates UNWRAPPED — the named I119 failure, never a fall-through); else the settings FILE tier `settings["apiKey"]` read DIRECTLY off the merged hash (NEVER `Settings.resolve_setting` — it re-reads the identity env tier); else `raise Endpoints::Error, "No API key for provider \"#{provider_key}\""`. Base: the block's `base_url` ONLY (nil/empty → `raise Endpoints::Error, "No baseUrl for provider \"#{provider_key}\""`). NEVER the identity env tier, never the boot endpoint, never the settings view's base.
  - `Endpoints.carry_facts(provider_key, models:, settings: nil, fallback_base: nil, env: ENV) -> {provider:, api_key:, api_base:, api_key_error:}` — the never-raise wrapper over `resolve_facts` (`rescue ConfigValue::Error, Endpoints::Error`): a refused arm is UNIFORMLY keyless, the base falling to the block's own || `fallback_base` (the gem's Client cannot construct on nil — inert, `request_error` raises before any wire I/O), the named error carried.
  - `Endpoints.provide(provider_key, models:, settings: nil, env: ENV) -> {client:, api_key:, api_base:}` — cache hit → the cached triple (the process-lifetime authority — the `$VAR`-resolves-once staleness, documented in-file); miss → `resolve_facts` → `seed`.
  - `Endpoints.seed(provider_key, api_key:, api_base:) -> {client:, api_key:, api_base:}` — the boot seat: an existing entry with the SAME key+base is reused; differing facts REPLACE (the boot chain is the authority for its own provider). Client: `Fast::Completions::Client.new(base_url:, api_key:, timeout: 120)`.
  - `Endpoints.clear_cache` — the documented TEST seam (no production caller).
  - `Endpoints::Error < StandardError` — the named refusal (pi's `setModel` throw family; provider-named — the itemized near-parity deviation, Grounds §6-e).
- **The cache law:** a plain Hash keyed by provider (lock-free — the write seats are boot + the reactor-surface switch; the I107 census law). The boot provider's client is seeded at boot, so a switch back to it is always a cache hit (the launcher pin rides home).

#### §B bin/tart — the launcher seams

- **`endpoint_facts(models, boot, identity:, resolved:, env: ENV)`** becomes a ONE-LINE delegation to `Endpoints.boot_facts` (the I119 launcher pins hold byte-for-byte through it; the chain lives in the registry now).
- **`build_chat(models, boot, identity:, resolved:, env: ENV, settings: nil, boot_provider: nil)`** — the arm pick: `boot_provider` nil (the process boot; print) or the ref's provider == `boot_provider` → `Endpoints.boot_facts`; else → `Endpoints.carry_facts(boot.provider, models:, settings:, fallback_base: resolved.api_base, env:)`. The client comes from `Endpoints.seed(boot.provider, ...)` — the boot client IS the cache entry. `Agent::Chat.new(client:, model_id:, provider_key:, endpoint:, request_error: facts[:api_key_error])` — the I119 discipline verbatim.
- **The interactive boot** computes `boot_provider = Models.resolve_boot_model(models, settings, identity:).provider` before `build_surface`; `build_surface` gains `settings: nil` (the merged settings hash, threaded to the surface); the two `manager.endpoint =` assignment sites (print :330, interactive :479-481) are DELETED.
- **`new_session_boot_ref(surface, models, settings, identity:)`** (NEW top-level helper, launcher-testable): the surface's `runtime_model_ref` when set (a `Shapes::ModelRef.new(provider:, id:)` of it), else `Models.resolve_boot_model(models, settings, identity:)`. **`identity:` is a KEYWORD** (the probe struck the trailing-keyword-into-positional-Hash trap — the rig caught it cold; pass it keyword-form everywhere).
- **`start_session`** threads `boot = new_session_boot_ref(surface, models, settings, identity:)` and `chat = build_chat(models, boot, identity:, resolved:, settings:, boot_provider:)` — the carryover applies at every start_session call (startup/new/resume; no per-reason branching).

#### §C The agent seams (`lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`)

- **`Agent::Chat#swap_endpoint(client:, endpoint: {}, request_error: nil)`** (NEW) — replaces `@client`/`@endpoint` and CLEARS `@request_error` (a resolvable swap retires the old failure; an unresolvable target never reaches the seam — the gate refuses first). `summary_chat` needs NO change (it reads `@client`/`@request_error`/`@endpoint` at construction — a compaction after the swap sees the swapped pair). The `client:` CONSTRUCTOR kwarg is UNCHANGED.
- **`Agent::Loop#switch_model(...)` gains `client: nil, endpoint: nil`** — nil = keep the current client (the frozen nil-contract: every injected-client test, the same-provider switch); non-nil → `@chat.swap_endpoint(client:, endpoint: endpoint || {})` BEFORE `apply_facts` (the new pair is never served on the old endpoint). The existing kwargs are untouched.
- **`Agent::Loop#current_model_pair -> [provider, model_id, thinking_level]`** (NEW reader) — the LIVE pair (the Manager's inherited arm; the surface gate's same/cross discriminator). The loop stays catalog-free.

#### §D The surface seams (`lib/tart/render/chat.rb`)

- **The constructor gains `settings: nil`** → `@settings` (the merged settings hash — the FILE tier the gate reads; nil = a degenerate construction, the gate stays disengaged).
- **`switch_endpoint_kwargs(entry)`** (NEW private) — the gate, BEFORE any mutation: returns `{}` unless `@endpoint && @models`; the current provider = the live agent pair when the agent answers `current_model_pair`, else `@endpoint[:provider]`; `{}` when the current provider is UNKNOWABLE (the degenerate arm — the legacy client-held switch) or the target is SAME-provider; else `Endpoints.provide(entry.provider, models: @models, settings: @settings, env: @env)` → `{client:, endpoint: {provider:, api_key:, api_base:}}`. `rescue ConfigValue::Error, Endpoints::Error => e` → `error_line(e.message)` + redraw + `nil` (the refusal marker).
- **`apply_model_selection`**: `swap = switch_endpoint_kwargs(entry)` runs FIRST; `return if swap.nil?` (the refusal: NO switch — nothing mutates); the existing mutations follow byte-identically, with `**swap` threaded onto `@agent&.switch_model(...)` LAST.
- **`runtime_model_ref`** (NEW public) — `@runtime_model` ONLY (never the footer fallback: a fresh boot's footer_data is unset when the first `start_session` runs — the probe's footer-placeholder defect, caught by the rig).
- **NOT TAKEN (the optional rider, declined — Grounds OQ-6):** `spawn_listing_fetch`/`listing_endpoint_parts` stay byte-identical.

#### §E The subagents seams (`lib/tart/subagents/manager.rb`)

- **`child_env`**: the two API_KEY/API_BASE picks DROP the `|| @endpoint&.dig(...)` legs (the scrubbed parent env tier still propagates and still wins). Everything else in the closed pick list is byte-identical (I73/I80 laws compose untouched — Grounds §7).
- **`parent_model_pair`**: the LIVE read first — `loop = @agent.respond_to?(:call) ? @agent.call : @agent; pair = loop&.current_model_pair if loop&.respond_to?(:current_model_pair); return pair if pair && pair[0] && pair[1]` — else today's env read (byte-held: print parents pass no agent; bare test Managers).
- **The spawn refusal** (in `spawn_run`, after the model tier + I78 validation, BEFORE `apply_bridge`/the run-dir mkdir): EXPLICIT pin only (`source` non-nil): `scrubbed = ChildEnv.scrub(@env.to_h)`; `child_resolved = Shapes::ResolvedSettings.from_load(Settings.load(cwd: @cwd), identity: @identity, env: scrubbed)`; `facts = Endpoints.boot_facts(catalog, Shapes::ModelRef.new(provider:, id: model_id.to_s), identity:, resolved: child_resolved, env: scrubbed)`; `raise facts.fetch(:api_key_error) if facts[:api_key_error]`; `raise Endpoints::Error, "No API key for provider \"#{provider}\"" if facts[:api_key].nil?`. The raise rides the existing raise → `{error:}` tool-result path (SafeExecute). The inherited arm NEVER validates (I78 Law 4 held).
- **`attr_accessor :endpoint` and `@endpoint` are DELETED** (the two bin/tart assignment sites with them).

#### §F Tests (the pin inventory; every new consumer test name carries `provider_swap` — the stable name-filter token; injected env hashes, never `ENV` in units; `Endpoints.clear_cache` in setup/teardown of every registry-touching pin; no live API)

- **NEW `test/endpoints_test.rb`** (11 methods at the probe; floor 10): the mid-session chain (block literal / `$VAR` resolved / `$VAR` unresolvable → the exact I119 string, no settings fall-through / `!command` cut + canary / the settings FILE tier / the ENV-TIER EXCLUSION negative — a set `TART_API_KEY` never feeds a non-boot provider / the two named refusals) + the cache (forth-and-back reuse, `$VAR`-once-per-process, distinct providers, `clear_cache`) + `seed` reuse/replace + `boot_facts` chain + `carry_facts` never-raise (key refusal and base refusal, uniformly keyless).
- **`test/launcher_smoke_test.rb`** (+4): the boot arm (env tier wins; the boot client IS the registry's cached entry — `assert_same`); the carry arm (a carried beta ref under an alpha `boot_provider:` resolves beta's block key/base — never the launcher pin); the carry never-raise (an unresolvable carried `$VAR` → keyless + `request_error` carried); `new_session_boot_ref` (the runtime ref rides; no runtime switch → boot tiers; nil surface → boot tiers).
- **`test/agent_loop_test.rb`** (+4; the HELD pin re-seats COMMENT-ONLY — its asserts hold byte-identically as the nil-means-keep contract): `switch_model(client:)` threads the swap + clears `request_error`; the TWO-SERVER reroute (boot on A, switch to B, the next request lands on B with B's key and A sees NOTHING); `current_model_pair` before/after a switch; `summary_chat` after a swap (the compaction request carries the swapped client + key — AC6).
- **`test/chat_test.rb`** (+4; `with_chat` gains `settings:`): the cross-provider gate threads the registry client + endpoint facts (a recording stub); the refusal (an unresolvable gamma → the `Error: No API key for provider "gamma"` row, NO runtime-model/thinking/loop mutation); same-provider → no client kwarg; the degenerate surface (three-key boot facts) → the legacy switch.
- **`test/subagents_test.rb`** (+4; the I119 inheritance pin RE-SEATS to the omission law — the declared flip, Grounds §6-a): the spawn refusal (a keyless pinned provider → `Endpoints::Error`, the named message, NO run dir); the env-tier positive (an explicit parent env key satisfies the pre-flight — no refusal); the LIVE pair (a stub agent answering `current_model_pair` beats the boot env pins); the env fallback holds without an agent.
- **`test/env_template_children_inherit_the_parent_resolved_endpoint_key`** RE-SEATS as `test_env_template_child_env_omits_the_parent_endpoint_fallback` (the child env OMITS the key/base when the parent has none — the I49 supersession pinned as the new law).
- **UNTOUCHED, must stay green:** every other test file (the I119 `env_template` battery verbatim — the `boot-discipline` gate re-runs its legs: print 1, launcher 7, agent_loop 2, chat 4, models 1), `test/subagents_e2e_test.rb`, `test/flow_test.rb`, `test/support/*`.

#### §G Docs (frozen content; the gate greps the tokens)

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

## Builder Report

### core

### PHASE 0

Plan: apply the frozen §A–§G contract at the lane seat — `lib/tart/endpoints.rb` (NEW, the `Tart::Endpoints` registry), the six consumer seams (`bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`, `lib/tart/render/chat.rb`, `lib/tart/subagents/manager.rb`), the docs (README/CHANGELOG), and the 27-pin battery across the five test files; then run the per-file pins, the full parallel suite, `bench/seam_bench.rb`, and the nine gate bodies from this seat.

Disagreements: NONE. Verified before concluding the spec is sound:

- Named APIs live-verified: `Fast::Completions::Client.new(base_url:, api_key:, timeout:)` (fast-completions 0.10.0 `lib/fast/completions/client.rb:70`; `Async::HTTP::Endpoint.parse(base_url)` at construction — the nil-base raise hazard is real); `ConfigValue.resolve!(config, description, env:)` with `UnresolvedError`/`CommandConfigValueError` (`lib/tart/config_value.rb:75-86`); `Shapes::ResolvedSettings.from_load(settings_or_result, identity:, env:)` (`lib/tart/shapes/settings.rb:76`); `Settings.load(cwd:)` → `Result(settings:, diagnostics:)` (`lib/tart/settings.rb:148`); `Models::Config#provider(key)` (`lib/tart/models.rb:47`); `ChildEnv.scrub(env)` (`lib/tart/child_env.rb:46`); `Render::Chat#error_line` (`lib/tart/render/chat.rb:1685`).
- The reference arm `tmp/i120/wt` @ `6154bb5` (`probe/I120-provider-swap`) diffs vs `4b67b1d` in EXACTLY the 13 touch-set paths (+1031/−81); every other file byte-identical between the probe tree and this lane worktree. Every hunk hunk-read and checked against the §A–§G letter before adoption; the registry API is the frozen six module_functions + `Endpoints::Error`; the spawn refusal sits after the model tier/I78 validation and before `apply_bridge`; `**swap` threads LAST on `switch_model`; the listing rider (`spawn_listing_fetch`/`listing_endpoint_parts`) untouched.
- Nine gate bodies found readable at `tmp/i120/gates120/*.cmd` (all run verbatim below).
- Note (not a disagreement): the lane prompt's prose says boot-discipline "chat 4" while the frozen gate body floors `test/chat_test.rb /env_template/` at 3 — floors are minimums, counts are findings; the gate body was run verbatim and the measured count recorded.

Implementation delta: the 13 touch paths exactly (11 modified + 2 untracked); one cosmetic deviation from the probe reference — a mis-indented comment continuation block in `lib/tart/agent/loop.rb` re-indented to 6 spaces (comment-only; no code byte differs).

### Gate: suite-par (AC7)

```
ARM=lane/I120-provider-swap-core want=FINDING
CACHE_MISS key=4b67b1d4a1a78bc4fd6ce57d2cbe24462206ce01.1a1dad7f8ca5fa45.par-c1
COVERAGE_OK runs=1822 enum=1822
PARALLEL_OK runs=1822 assertions=13250 failures=0 errors=0 skips=5 workers=8 wall=37.2s
PARALLEL_LEG runner_wall=37s (budget 150s)
SUITE_PAR_OK arm=provider-swap runs=1822 finding=never-a-target parallel_wall=37s
```

Standing-prefix direct run (independent of the gate's cache) gave the identical vector:
`PARALLEL_OK runs=1822 assertions=13250 failures=0 errors=0 skips=5 workers=8 wall=37.7s` / `COVERAGE_OK runs=1822 enum=1822` (= base 1795 + 27 new pins).

### Gate: endpoints-units (AC1)

```
ENDPOINTS_UNITS_OK 11 runs, 37 assertions, 0 failures, 0 errors, 0 skips (runs a FINDING; floor 10)
```

### Gate: provider-swap-pins (AC2/AC3/AC5/AC6)

```
LEG_OK test/launcher_smoke_test.rb 4 runs, 15 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/agent_loop_test.rb 4 runs, 13 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/chat_test.rb 4 runs, 16 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/subagents_test.rb 4 runs, 11 assertions, 0 failures, 0 errors, 0 skips
PROVIDER_SWAP_PINS_OK legs=4 (runs are FINDINGS)
```

Per-file `provider_swap` filter counts (each > 0, 0F/0E): launcher 4 / agent_loop 4 / chat 4 / subagents 4; whole `test/endpoints_test.rb` = 11 runs.

### Gate: boot-discipline (AC5 — the I119 battery held)

```
LEG_OK test/print_test.rb 1 runs, 6 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/launcher_smoke_test.rb 7 runs, 27 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/agent_loop_test.rb 2 runs, 11 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/chat_test.rb 4 runs, 9 assertions, 0 failures, 0 errors, 0 skips
LEG_OK test/models_test.rb 1 runs, 7 assertions, 0 failures, 0 errors, 0 skips
BOOT_DISCIPLINE_OK legs=5 (the I119 carried battery held)
```

### Gate: swap-child-e2e (AC4 — real-child cross-provider proofs)

```
SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok
SWAP_CHILD_E2E_SENTINEL
```

### Gate: scope-docs (AC8)

```
SCOPE_DOCS_OK touch_set=13 registry_exec_free=1 endpoint_accessor_deleted=1 child_env_fallback_dropped=1 docs=2
```

### Gate: seam-bench

```
SEAM_BENCH_OK
SEAM_BENCH_SENTINEL
```

### Gate: oracle-pins

```
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
```

### Gate: wire-golden (AC7) — RED at this lane seat, the pre-declared class

```
BODY=1d7c5738aef3afdaac47fb04809ed53c48aa9addb32c4c5eccb90f41621ca25a
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
```

Itemized against the recorded classes: NBODY=1 EXACT, TOOLS literal `af3bf2d7…` EXACT, params digest `d4cc39c6…` EXACT (re-run standalone), session-golden probe run standalone at this seat → `SESSION_GOLDEN_OK` (all seven session literals exact). Only the BODY digest deviates — the recorded I105-F9 `<cwd>` pointer class (the probe's lane-shaped seat recorded `5dcce923…`; canonical seat `d7bb1b19…`). Class evidence from this seat: the raw request body carries the lane worktree path (`/Users/eric/architect/spaces/20261009-pi-port/build/I120-provider-swap-core/wt/tmp/t120-wire/run-1/sandbox/tart`), i.e. the body bytes are seat-pointer-derived; not chased, not amended — the judge re-proves at the canonical seat.

### Worktree state

```
 M CHANGELOG.md                                 M test/agent_loop_test.rb
 M README.md                                    M test/chat_test.rb
 M bin/tart                                     M test/launcher_smoke_test.rb
 M lib/tart/agent/chat.rb                       M test/subagents_test.rb
 M lib/tart/agent/loop.rb                       ?? lib/tart/endpoints.rb
 M lib/tart/render/chat.rb                      ?? test/endpoints_test.rb
 M lib/tart/subagents/manager.rb
11 files changed, 659 insertions(+), 81 deletions(-)   (+ 2 untracked NEW files)
```

Dirty, uncommitted, nothing staged; `t120cache/` deleted; no commits made (git log untouched).

STATUS: COMPLETE

## Verdict

- **Disagreement rulings** — the builder raised NO PHASE 0 disagreements (silent compliance was avoided: it live-verified every named API against the real dependencies and hunk-read the probe reference against §A–§G before concluding the spec sound). One NOTE was raised, ruled here:
  - **NOTE (boot-discipline chat leg: lane-prompt prose says "chat 4", the frozen gate body floors `/env_template/` on chat_test at 3) — ACCEPT.** Floors are minimums and counts are findings (the standing gate law); the gate body was run VERBATIM and the measured leg is `chat 4 runs, 9 assertions` — both the floor and the prose count are satisfied by the measurement. No conflict exists in practice; the builder's handling (run the gate body, record the measured count) is exactly right.

- **Open-question rulings (OQ-1…OQ-7, each with one line of reasoning):**
  - **OQ-1 ACCEPT** — the boot-only identity env tier is the trap-closing property itself: letting `<IDENTITY>_API_KEY` follow a switch sends the boot provider's key to another provider's endpoint (the reported 400 family), and the direct `settings["apiKey"]` file-tier read is the mechanical expression of the same law (`resolve_setting` re-reads the env tier) — proven by the trap-negative pin (`never_reads_the_identity_env_tier`) and the byte-exact boot path (wire-golden BODY `d7bb1b19…` at the canonical seat).
  - **OQ-2 ACCEPT** — with fast-llm FROZEN at 0.10.0 the client is endpoint-immutable, so one client per provider with a process-lifetime cache is the coarsest faithful shape; the `$VAR`-resolves-once staleness is documented in-file and is the pi composed-model-cache trade, and the boot seed makes switch-back reuse the boot client (the launcher pin rides home — pinned).
  - **OQ-3 ACCEPT** — the engagement law keeps every pre-I120 degenerate test construction on the legacy client-held switch (zero unnecessary re-seats, the entire existing chat_test switch battery green byte-identically) while every production boot engages (boot_facts always carries `provider:`); the alternative would re-seat a standing pin family for no defect closed.
  - **OQ-4 ACCEPT (with the plan addendum a50c1f5 as context)** — the plan's pi-parity premise for `/new` is FALSE (pi's `AgentSessionRuntime#newSession` is a full runtime recreation that re-resolves the SAVED default; a non-persisted switch is lost in pi too), so the current-pair carryover is an OWNER-SANCTIONED DEVIATION, not parity; it is itemized (Grounds §6-d, README, CHANGELOG) and defensible on its own grounds (a mid-session switch the user just made is better-aimed than a stale saved default). Ratified as the BRIEF §5 sanctioned-deviation class — never silent.
  - **OQ-5 ACCEPT** — the spawn pre-flight mirrors the CHILD's own boot chain over the scrubbed env (the probe proved a settings-only chain wrongly refuses children the explicit env tier legitimately feeds), refusal on the KEY only (the child's boot never refuses a base), before the run-dir mkdir (leg4: no run dir), and the inherited arm never validates (I78 Law 4 held — pinned).
  - **OQ-6 ACCEPT** — declining the listing rider is right: `spawn_listing_fetch`'s per-field fallback tier is deliberate I71/I119 surface with standing pins, consolidation would change fallback semantics while closing zero defects of this family; the post-switch boot-facts fallback residual is recorded (menu-only, pre-existing).
  - **OQ-7 ACCEPT** — exactly two re-seats, both declared and both pinned: the I119 subagents inheritance pin flips to the omission law (the I49 §3b/I48 P0-4 fallback tier actively DEFEATED the child's own block resolution — the supersession is the defect fix, not scope drift), and the agent_loop HELD pin re-seats comment-only (its asserts hold byte-identically as the loop seam's nil-means-keep contract; the fix lives at the surface gate).

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze: `architect verify provider-swap` PASS on all four mechanical checks (frozen-untouched, no builder commits, report exists, in-bounds); `git diff f52ca6a HEAD -- architecture/I120-provider-swap.md` is EMPTY; the lane worktree carries ZERO commits (`git log 4b67b1d..` empty) and a dirty delta of EXACTLY the frozen 13-path touch set.

- **Judge's independent re-proof (this session):** cold `architect gate provider-swap` at the canonical seat on the BASE arm reproduces the frozen rehearsal declaration exactly (5 GREEN standing guards / 4 RED on the new gates with the declared discriminating lines — `swap-child-e2e` leg1 `a=1 b=0`, the defect itself). With the DELIVERED arm staged at the canonical seat (`repos/tart`), ALL NINE gates GREEN — `ENDPOINTS_UNITS_OK 11 runs, 37 assertions`; `PROVIDER_SWAP_PINS_OK legs=4` (launcher 4/agent_loop 4/chat 4/subagents 4); `SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok`; `BOOT_DISCIPLINE_OK legs=5`; `SUITE_PAR_OK runs=1822` 0F/0E/5S (= base 1795 + 27 pins); **`WIRE_GOLDEN_OK body+tools+params+session=exact` with BODY `d7bb1b19…` EXACT** — the standing I105-F9 `<cwd>` adjudication satisfied: the lane-seat red (`1d7c5738…`, TOOLS/params/session exact) is confirmed the recorded pointer class (the builder's class evidence: the raw body carries the lane worktree path), re-proved at the canonical seat, never amended. Seat restored byte-clean (porcelain 0, HEAD `4b67b1d`). The lane diff read against §A–§G is faithful at every seam (registry API verbatim, the arm pick, the gate-before-mutation law, the child-boot-chain spawn pre-flight, the two declared re-seats, the declined rider byte-held). One cosmetic residual noted, non-blocking: `lib/tart/agent/loop.rb`'s `current_model_pair` block and the following `run` comment header carry a probe-inherited mis-indentation (whitespace/comment-only, no semantic byte; the builder partially re-indented; the pre-verified probe reference carries the same wart) — recorded for a later polish sweep, not a gate or contract item.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `ENDPOINTS_UNITS_OK 11 runs, 37 assertions, 0F/0E` (lane seat + canonical seat staged); registry API = §A verbatim, no exec surface, no lock, trap-negative pin present | §8 | PASS |
| AC2 | `PROVIDER_SWAP_PINS_OK` agent_loop 4 + chat 4 legs green; two-server reroute (B sees B's key, A sees NOTHING), refusal = error row + NO mutation, same-provider no client, degenerate surface legacy switch; `client:` constructor kwarg unchanged | §8 | PASS |
| AC3 | `SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok` (both seats, real `bin/tart -p` children); `SCOPE_DOCS_OK … endpoint_accessor_deleted=1 child_env_fallback_dropped=1`; I73 scrub byte-held; I78 Law 4 held | §5/§7/§8 | PASS |
| AC4 | `PROVIDER_SWAP_PINS_OK` launcher 4 legs green (boot arm `assert_same` the cached entry, carry arm, carry never-raise, `new_session_boot_ref`); `runtime_model_ref` the only carry source; owner-sanctioned deviation itemized (addendum a50c1f5) | §5/§8 | PASS |
| AC5 | `BOOT_DISCIPLINE_OK legs=5` (print 1, launcher 7, agent_loop 2, chat 4, models 1) GREEN at base AND arm — the I119 battery held through the refactor | §8 | PASS |
| AC6 | `test_provider_swap_summary_chat_uses_the_swapped_client` green — the compaction request carries the swapped client + `Bearer beta-key`, the boot-carried `request_error` cleared by the swap | §8 | PASS |
| AC7 | `SUITE_PAR_OK runs=1822` 0F/0E/5S (both seats); `WIRE_GOLDEN_OK body+tools+params+session=exact` at the canonical seat with the arm staged (BODY `d7bb1b19…` — the re-proof); lane-seat red itemized as the recorded `<cwd>` class; `SEAM_BENCH_SENTINEL` | §8 | PASS |
| AC8 | `SCOPE_DOCS_OK touch_set=13 … docs=2`; `ORACLE_PINS_OK`; MUST-NOT byte-identical to `4b67b1d`; deviations itemized (§6 a–f, incl. the addendum-ratified `/new` deviation); no builder commits; no push | §5/§8 | PASS |

- **Iteration** — **CONTINUE.** The delivered arm is the frozen contract faithful at every seam (§A–§G diff-read line by line), all NINE gates GREEN at the canonical seat with the arm staged — including the wire-golden BODY re-proof exact — with zero standing-guard regressions (1822 = 1795 + 27 pins, 0F/0E), and every deviation itemized per BRIEF §5, never silent. Integrate lane `core`.
