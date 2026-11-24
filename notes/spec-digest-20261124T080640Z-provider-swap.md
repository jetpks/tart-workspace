# Spec digest — I120 provider-swap FROZEN (2026-11-24T08:06Z)

Facts for the judge / the driver / the next spec. No narrative. (provider-swap
plan `notes/plan-20261124T072500Z-provider-swap.md` ENTRY 1 — the ONLY entry,
ordinal 120 — the I119 OQ-5 named follow-up `endpoint-follows-switch`, redesigned
owner 2026-11-24; the previous digest is
`notes/spec-digest-20261123T202854Z-env-templates.md` (I119), whose conventions
are ALL carried forward binding, beneath
`notes/spec-digest-20261123T072948Z-fd-seam-split.md` (I118).)

## The frozen iteration

- Iteration `provider-swap` (ordinal 120), arch file
  `architecture/I120-provider-swap.md`. **Freeze SHA (space.yaml):**
  **`f52ca6a0832638af8162842f9860b49ac57d16ff`** (the prompt-recording commit
  "I120: dispatched"; the sha-recording commit is `b323cce`). ONE lane `core`
  (repo tart, the frozen 13-path touch set below; base `project/pi-1.6-merge` @
  `4b67b1d` = the I119 integrated tip = local = origin; integrate lands on
  `project/pi-1.6-merge`; NO PUSH).
- Operative rehearsal stamp (nine gates cold at the base `repos/tart @
  4b67b1d`, the rehearsal seat):
  **`build/rehearse/I120-provider-swap-20261124T010601.981221.md`** = **5 GREEN /
  4 RED** (a first rehearsal at `…T010322.218772.md` gave the identical vector).
  GREEN exactly on the four standing guards + the new regression guard
  (`boot-discipline` — the I119 `env_template` battery held through the
  refactor; `suite-par` — `SUITE_PAR_OK arm=provider-swap runs=1795` 0F/0E/5S
  wall 38 s; `wire-golden` — BODY `d7bb1b19…` EXACT at the canonical seat;
  `seam-bench`; `oracle-pins`), RED exactly on the four new gates, each with the
  discriminating line quoted in the arch file's rehearsal declaration
  (`endpoints-units` "No such file -- test/endpoints_test.rb";
  `provider-swap-pins` "runs=0 below floor 4"; `swap-child-e2e` `leg1 … a=1 b=0`
  — the pinned child posted to the PARENT's server with the parent's key (the
  defect itself), leg3 `model="a-1"` (the frozen env pins), leg4 `refused=false`
  + a run dir; `scope-docs` "lib/tart/endpoints.rb missing"). The stamp's
  analyzer lines are the standing advisory-noise class ("could not locate a
  recognizable grep invocation" — the I108–I119 lineage); zero BROKEN/EMPTY.
- The delivered-arm pre-verification (the I117/I118/I119 discipline): a REFERENCE
  implementation + the full pin set was built and run this session. Probe refs,
  kept for the judge/driver (LOCAL in the tart object store, never pushed):
  branch **`probe/I120-provider-swap` @ `6154bb5`**, checked out at the worktree
  **`tmp/i120/wt`** (the space's `tmp/`, gitignored). The reference delta vs
  `4b67b1d` is EXACTLY the 13 touch-set paths (+1031/−81). All NINE gates GREEN
  at the CANONICAL seat with the probe staged (`git -C repos/tart checkout
  --detach 6154bb5`, gates run, `git -C repos/tart checkout project/pi-1.6-merge`
  — restored to `4b67b1d` byte-clean, porcelain 0). Measured there:
  `ENDPOINTS_UNITS_OK 11 runs, 37 assertions`; `PROVIDER_SWAP_PINS_OK legs=4`
  (launcher 4 / agent_loop 4 / chat 4 / subagents 4); `BOOT_DISCIPLINE_OK
  legs=5` (print 1 / launcher 7 / agent_loop 2 / chat 4 / models 1);
  `SWAP_CHILD_E2E_OK legs=4 both_directions=ok live_pair=ok spawn_refusal=ok`;
  `SCOPE_DOCS_OK touch_set=13 registry_exec_free=1 endpoint_accessor_deleted=1
  child_env_fallback_dropped=1 docs=2`; **`SUITE_PAR_OK arm=provider-swap
  runs=1822`** (0F/0E/5S wall 37.4 s = the base's 1795 + the 27 pins: 11 registry
  + 4 launcher + 4 agent_loop + 4 chat + 4 subagents); `WIRE_GOLDEN_OK
  body+tools+params+session=exact` (BODY `d7bb1b19…`); `SEAM_BENCH_SENTINEL`;
  `ORACLE_PINS_OK`. At the LANE-shaped seat (`tmp/i120/wt`) the wire-golden BODY
  reads **`5dcce923…`** (TOOLS/params/session exact) — the recorded I105-F9
  `<cwd>` class; the judge re-proves at the canonical seat, never amends. Tear
  down `tmp/i120/wt` + the probe branch POST-INTEGRATION.

## The contract (one paragraph)

A new provider-keyed registry **`Tart::Endpoints`** (`lib/tart/endpoints.rb`,
module_function, env injected, lock-free per-process per-provider client cache)
owns the endpoint resolution: `boot_facts` (bin/tart's `endpoint_facts` chain
VERBATIM, moved home, never raises, carries `api_key_error`, plus an additive
`provider:` key), `resolve_facts` (the MID-SESSION chain — block `apiKey` via
`ConfigValue.resolve!` whose `ConfigValue::Error` propagates unwrapped, else the
settings FILE tier `settings["apiKey"]` read DIRECTLY — never `resolve_setting`,
which re-reads the identity env tier — else the named refusal `No API key for
provider "<key>"`; `baseUrl` = the block's own only, else `No baseUrl for
provider "<key>"`; NEVER the identity env tier, never the boot endpoint),
`carry_facts` (the never-raise wrapper — uniformly keyless + the named error
carried, base falling to `fallback_base:`), `provide`/`seed` (the cache:
first resolution authoritative, `$VAR` resolves once per process — documented
staleness; the boot provider's seeded client is what a switch back reuses),
`clear_cache` (test seam), `Endpoints::Error`. Consumers: bin/tart
`build_chat(..., settings:, boot_provider:)` picks the boot vs carry arm and
seeds the cache; `endpoint_facts` is a one-line delegation (the I119 launcher
pins hold through it); the two `manager.endpoint` assignments are DELETED with
`Manager#endpoint`; `start_session` threads `new_session_boot_ref(surface, …,
identity:)` (the surface's RUNTIME ref — `runtime_model_ref`, NEW public — as
the boot override, else today's boot tiers); the surface's
`switch_endpoint_kwargs` gate (render/chat.rb) runs BEFORE any mutation —
cross-provider → `Endpoints.provide` threaded through `Agent::Loop#switch_model`'s
new `client:`/`endpoint:` kwargs into `Agent::Chat#swap_endpoint` (clears
`request_error`), refusal → `error_line(e.message)` + NO switch, same-provider →
no client work, degenerate surface (no `:provider` in the boot facts) → legacy
client-held switch; `Agent::Loop#current_model_pair` (NEW reader) feeds the
Manager's `parent_model_pair` LIVE read (env fallback held) and the gate's
same/cross discriminator; `child_env` DROPS the `@endpoint` fallback legs (the
scrubbed parent env tier still wins); the spawn seat refuses an EXPLICIT pin
whose key would not resolve at the child's own boot (`Endpoints.boot_facts` over
the scrubbed env — refusal on the KEY only, raise → `{error:}`, before the
run-dir mkdir). `client:` constructor kwarg UNCHANGED. Listing rider DECLINED
(`spawn_listing_fetch` byte-identical). Docs: README (endpoint-follows-model +
child law) + CHANGELOG.

## MATERIAL facts recorded (the judge must know)

- **The plan's pi line numbers were STALE in three places (re-verified against
  `build/pi-oracle-v1.6.0`; the arch file's Grounds §2 table governs):**
  `setModel` + `checkAuth` is `agent-session.ts:2659-2682` (plan :2477-2496);
  `handleModelCommand` is `interactive-mode.ts:5435-5453` (plan :5194-5213);
  `handleClearCommand` is `:7166-7176` (plan :3304 — that is the
  `app.session.new` onAction at :3303).
- **The plan's pi-parity premise for `/new` is FALSE:** pi's `/new`
  (`runtimeHost.newSession()` → `agent-session-runtime.ts:245-283` → the same
  `createRuntime` factory → `main.ts:492-599 buildSessionOptions` → `sdk.ts:191-273
  createAgentSession`) re-resolves the SAVED default through `findInitialModel`
  on a FRESH SessionManager — it does NOT keep the live current pair; a
  non-persisted switch is lost in pi too. tart's `/new` carryover (the owner's
  approved redesign) is therefore a DELIBERATE deviation from pi, itemized in
  Grounds §6-d + OQ-4 — the driver may want a plan addendum superseding the
  "pi's /new keeps the session's current model" sentence (the I119
  driver-rules-scope-at-spec-time convention).
- **The rig caught TWO probe-side defects before any frozen section cited a
  measurement** (the pre-verification discipline paying for itself): (1) the
  carry source read `current_model_ref`, whose footer fallback threads a
  `no-model`/`openai` placeholder at the FIRST startup (footer_data is unset
  until start_session assigns it) — fixed with the `runtime_model_ref` reader
  (runtime switch ONLY); (2) a trailing keyword binds a positional Hash under
  this Ruby (`m(a, b, c, identity: "x")` → the 4th positional is
  `{identity: "x"}`) — `new_session_boot_ref`'s `identity:` is a KEYWORD; the
  positional slip crashed the interactive boot (`identity.upcase` on a Hash).
  Both are builder hazards in the frozen Specification; the wire-golden gate is
  the proof the boot path survived the refactor (BODY `d7bb1b19…` EXACT).
- **The spawn pre-flight must mirror the CHILD's boot chain, not the
  mid-session chain:** the first probe shape (settings-only) refused children
  the explicit parent env tier legitimately feeds (3 subagents pin errors). The
  frozen shape: `ChildEnv.scrub(@env.to_h)` → `Shapes::ResolvedSettings.from_load(Settings.load(cwd:),
  identity:, env: scrubbed)` → `Endpoints.boot_facts(catalog, ModelRef, …,
  env: scrubbed)` → `raise facts[:api_key_error]` / `Endpoints::Error` on a nil
  KEY only (the child's boot never refuses a base — it falls to the settings
  view). The inherited arm never validates (I78 Law 4 held).
- **The surface gate's engagement law:** the refusal fires only on a
  launcher-wired surface that can NAME the current provider — the threaded boot
  facts' `:provider` (production `boot_facts` always carries it) or a live agent
  pair answering `current_model_pair`; `@agent` may be a bare stub (respond_to?
  guards). Degenerate constructions — no `@endpoint`/`@models`, or the
  pre-I120 three-key facts shape — keep the legacy client-held switch (every
  existing chat_test switch pin passes byte-identically; zero re-seating there).
- **Ruby/env traps struck at the probe (all frozen as builder hazards):**
  `Fast::Completions::Client.new(base_url: nil)` RAISES
  (`URI::InvalidURIError`) — refused carry arms thread `fallback_base:`;
  `MockLLMServer` scripts are ONE-SHOT queues (re-script per leg) and
  `captured_request_logs` DRAINS (peek `request_count` first — the standing
  hazard); the registry cache is process-global (`Endpoints.clear_cache` in
  setup/teardown of every registry-touching pin); `Agent::Loop` exposes no
  `chat` reader (assert on the injected chat object).
- **The suite count is a FINDING:** 1795 at the base (rehearsal, twice) / 1822
  at the probe arm (+27 pins). suite-par is count-agnostic by construction
  (0F/0E + coverage runs==enum + wall ≤150 s; prints the count).
- **Declared re-seats (exactly two):** the I119
  `test_env_template_children_inherit_the_parent_resolved_endpoint_key` flips
  to `test_env_template_child_env_omits_the_parent_endpoint_fallback` (the I49
  §3b/I48 P0-4 supersession — the omission law); the I119 agent_loop HELD pin
  re-seats COMMENT-ONLY (its asserts hold byte-identically as the loop seam's
  nil-means-keep contract — the fix lives at the surface gate).

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT. The
  socket is load-bearing for EVERY `git commit` in `repos/tart` and its
  worktrees (`commit.gpgsign=true` + `gpg.format=ssh`; the I119 finding holds).
- CLI sequence (exact): `architect new provider-swap` (scaffold) →
  `architect section provider-swap grounds --from tmp/i120/grounds.md`
  (`f04c4c44`) → `… specification --from tmp/i120/SPEC-head.md` (`3ebb4da3`;
  the ```lanes fence with `  touch:` at TWO spaces and items at FOUR parsed
  clean) → `… acceptance-criteria --from tmp/i120/AC-full.md` (`f68e0d67`) →
  `… prompt --from tmp/i120/prompt-record.md` (REPLACE — the `### core` + body
  form; commit `f52ca6a0`, the freeze SHA) → `architect rehearse provider-swap
  --color never` ×2 (`…T010322.218772.md`, then the operative
  `…T010601.981221.md` after the prompt commit) → `architect freeze
  provider-swap` (sha-recording `b323cce`).
- The canonical-seat re-prove recipe (used for every probe-arm gate): `git -C
  repos/tart checkout --detach 6154bb5` → run the nine `tmp/i120/gates120/*.cmd`
  bodies with `sh` from `repos/tart` → `git -C repos/tart checkout
  project/pi-1.6-merge` (byte-exact; the gates' own scratch `tmp/t120-wire`/
  `t120cache` cleaned — none survived at the canonical seat).
- The nine gate bodies live at `tmp/i120/gates120/<id>.cmd` (sh -n clean; each
  cold-verified at BOTH arms): `endpoints-units`, `provider-swap-pins`,
  `swap-child-e2e`, `boot-discipline`, `suite-par`, `wire-golden`, `seam-bench`,
  `scope-docs`, `oracle-pins`. The fence was assembled by
  `tmp/i120/build-ac-fence.rb` (ROUND_TRIP_OK gates=9 sha256=311190cb605a79a3…)
  from the `.cmd` files; `suite-par`/`wire-golden`/`seam-bench`/`oracle-pins`
  were extracted from the I119 arch file's fence with the era swaps only
  (`t119cache`→`t120cache`, `T119_CACHE`→`T120_CACHE`, `tmp/t119-wire`→
  `tmp/t120-wire`, `/tmp/t119{tm,sg}.XXXXXX`→`/tmp/t120{tm,sg}.XXXXXX`) + the
  arm-label swap (`arm=env-templates`→`arm=provider-swap`) + new headers. FENCE
  AUTHORING TRAP (struck twice): a multi-line body must prefix EVERY line with
  the 4-space indent (string interpolation prefixes only the first line), and
  the round-trip proof must split at the exact `"  expect:\n"` line — the
  probe bodies contain their own `expect`-bearing text and deeper-indented
  heredocs.
- The tart suite prefix: unchanged from I119 (`P=`/`U=` scrubs + `env $U -u
  BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake test:par`; cache `t120cache/`, era-swapped, disposable). Single-file
  legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<f>.rb -n
  /provider_swap/` (every leg asserts runs > 0; floors launcher 4 / agent_loop
  3 / chat 4 / subagents 4; `endpoints_test.rb` whole-file floor 10; the
  `boot-discipline` legs re-run the I119 filters `/env_template/` print 1 /
  launcher 7 / agent_loop 2 / chat 3 + `/env_template_load/` models 1).
- The real-child cross-provider probe: the `swap-child-e2e` gate body
  (`tmp/i120/gates120/swap-child-e2e.cmd`) — two MockLLMServers, a staged
  three-provider catalog HOME (alpha/beta/gamma-keyless), era-tolerant
  (`m.endpoint = {...} if m.respond_to?(:endpoint=)` — the BASE assigns the
  parent's boot facts and reproduces the defect; the arm skips the deleted
  accessor), four legs (both directions, live pair via a REAL parent loop
  switched with `switch_model`, spawn refusal). Mock-script one-shotness:
  re-script per leg.
- The rig debug recipe (used at the probe): `TM=$(mktemp -d …); env $H $V -u
  BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig
  run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t120dbg` —
  `ec=1` unknown-candidate (read `tmp/t120dbg/report.md`), `ec=2` rig failure
  (tart's capture EMPTY = the boot crashed — reproduce with a manual tmux pane
  and read the pane's stderr redirect).

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart — the frozen 13-path set): `lib/tart/endpoints.rb`
  (NEW), `bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/agent/loop.rb`,
  `lib/tart/render/chat.rb`, `lib/tart/subagents/manager.rb`, `README.md`,
  `CHANGELOG.md`, `test/endpoints_test.rb` (NEW), `test/launcher_smoke_test.rb`,
  `test/agent_loop_test.rb`, `test/chat_test.rb`, `test/subagents_test.rb`. At
  the probe: +1031/−81.
- Discovered seams (read, not touched): the full endpoint-consumer census is
  the arch file's Grounds §3 with the corrected line numbers at `4b67b1d`
  (bin/tart :305/:330/:479-481/:566-567/:707-712/:928-941/:951-967;
  agent/chat.rb :36/:169/:198-207/:218-223; agent/loop.rb :317-344;
  render/chat.rb :1692-1695/:2793-2812/:2822-2840/:2972-3010/:879; manager.rb
  :182/:189-265/:526-535/:737-820/:757-762/:840-844; settings.rb :49-52/:179-189).
- Discovered — `Shapes::ResolvedSettings.from_load(..., env:)` takes an
  INJECTABLE env tier (shapes/settings.rb:73) — the spawn pre-flight builds the
  child's resolved view with `env: scrubbed` (no new Settings helper needed;
  `settings.rb` stays byte-identical).
- Discovered — `resolve_setting("apiKey", …)` INCLUDES the identity env tier
  (`RESOLUTION_ENV`), which is why the registry's settings tier reads
  `settings["apiKey"]` off the merged hash DIRECTLY (the trap law's mechanical
  expression).
- Discovered — `Dir.home` (and therefore `Agent::Session.default_root`) reads
  `ENV["HOME"]` at CALL time: a probe/test stages the child's catalog by
  setting ENV["HOME"] in-process (the swap-child-e2e recipe).
- Discovered — `Agent::Loop` has NO public `chat` reader (attr_readers:
  context_window/thinking_level/recorder only) — pins assert on the injected
  chat object.
- Discovered — the trailing-keyword→positional-Hash binding under Ruby 4.0.10
  (`m(1,2,3, identity: "x")` binds the 4th positional as `{identity: "x"}`):
  keyword-taking helpers must be called keyword-form; a positional slip is a
  RUNTIME crash at the call site, not an ArgumentError.
- Untouched: repos/pi, build/pi-oracle-v1.6.0, repos/fast-llm, the fork repo,
  the standing branch, every remote ref. NOTHING was pushed this session.

## House conventions the next spec must honor (deltas; the I119 list carries)

- The pre-verify-the-delivered-arm discipline stays BINDING (probe branch
  `probe/I<NN>-<name>`, all gates GREEN at the canonical seat with the probe
  staged, seat restored byte-clean, probe sha cited in the frozen sections,
  teardown POST-INTEGRATION) — this session it caught two boot-path defects the
  1822-green suite missed (the suite never drives the real interactive boot;
  the RIG does).
- The wire-golden gate is the boot-path regression net for any bin/tart
  refactor: run it at the probe arm BEFORE freezing (a BODY red alone is the
  `<cwd>` class; an `ec=2` (empty capture) means the boot CRASHED — debug with
  a manual tmux pane).
- Gates: authoring unchanged (separate `.cmd` bodies, `sh -n`, cold at BOTH
  arms, fence by script with round-trip proof — mind the every-line indent and
  the exact `"  expect:\n"` split); the era-swap recipe gained the arm-label
  token; the count stays a FINDING; every name-filtered leg asserts runs > 0
  with a FLOOR; one stable token per iteration (`provider_swap` here).
- Registry-state hygiene: any new process-global lib cache ships with a
  documented `clear_cache` test seam and setup/teardown discipline in every
  touching pin.
- Era-tolerant gate probes: `respond_to?(:endpoint=)`-style guards let one
  probe body reproduce the BASE defect and prove the ARM cure (used by
  `swap-child-e2e`).
- The next spec's integrate lands on `project/pi-1.6-merge` (unchanged).

## Decisions taken (one-line reasons)

- D-registry-shape: `boot_facts` (verbatim boot chain) + `resolve_facts`
  (raising mid-session chain) + `carry_facts` (never-raise wrapper) +
  `provide`/`seed` (cache) — one seam, each consumer arm maps to exactly one
  entry point; the I119 discipline and the switch refusal both reuse named
  errors without new surfaces.
- D-env-tier-boot-only: `<IDENTITY>_API_KEY`/`_API_BASE` govern only the
  provider the launcher booted — letting them follow a switch sends the boot
  provider's key to another provider (the trap being fixed); the settings FILE
  tier is read directly off the merged hash for the same reason.
- D-cache-per-provider: first resolution is the process-lifetime authority
  (the gem client is immutable; a `$VAR` key resolving once per process is the
  documented staleness — the pi composed-model-cache trade); the boot seed
  makes switch-back reuse the boot client.
- D-gate-engagement: the switch gate fires only when the surface can NAME the
  current provider — the pre-I120 test constructions (three-key endpoint
  facts) keep the legacy client-held switch, so zero existing switch pins
  re-seat; production always engages (boot_facts carries `provider:`).
- D-carry-source: `runtime_model_ref` (the runtime switch ONLY) — the footer
  fallback threads a placeholder at the first startup (probe-proven).
- D-new-deviation: `/new` keeps the CURRENT pair at every start_session call
  (startup/new/resume, one seam) — the owner-approved redesign; pi re-resolves
  the saved default (the plan's parity premise was false — itemized, OQ-4).
- D-spawn-pre-flight: mirror the CHILD's boot chain over the scrubbed env,
  refusal on the KEY only — the child's own boot is the authority; a
  settings-only chain refuses children the env tier legitimately feeds
  (probe-proven).
- D-listing-rider-declined: `spawn_listing_fetch` stays byte-identical — its
  per-field fallback tier is deliberate I71/I119 surface with standing pins;
  consolidation changes semantics and closes zero defects (recorded menu-only
  residual: the listing's fallback still names the boot facts for a keyless
  switched block).
- D-refusal-message: provider-named (`No API key for provider "X"`) — the
  registry is provider-keyed; pi's provider/model form is itemized
  near-parity.
- D-re-seats-minimal: exactly two (the I119 subagents inheritance pin flips
  to the omission law; the agent_loop HELD pin re-comments comment-only) — the
  gate's engagement law kept every other existing switch pin green.

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the boot-only identity env tier (incl. the
   settings-FILE-tier direct read).
2. OQ-2 (frozen): ratify the process-lifetime per-provider client cache (the
   `$VAR`-once staleness; switch-back reuse).
3. OQ-3 (frozen): ratify the gate's engagement law (launcher-wired surfaces
   only; degenerate constructions keep the legacy switch).
4. OQ-4 (frozen): ratify the `/new` carryover shape (the deliberate pi
   deviation — see the MATERIAL facts; the driver may addendum the plan's
   stale parity sentence).
5. OQ-5 (frozen): ratify the spawn pre-flight (child-boot-chain mirror,
   KEY-only refusal, inherited arm never validates).
6. OQ-6 (frozen): ratify the declined listing rider + its recorded menu-only
   residual.
7. OQ-7 (frozen): ratify the two declared re-seats.
8. Watch: the lane-seat wire-golden BODY red is the recorded `<cwd>` class
   (probe read `5dcce923…` at `tmp/i120/wt`, `d7bb1b19…` at `repos/tart`).
9. Watch: judge the lane against the CONTRACT, not byte-against the probe
   (`probe/I120-provider-swap` @ `6154bb5` is one valid shape; the reference
   delta is `git diff 4b67b1d 6154bb5`).
10. Backlog candidates for the driver's index update at verdict-landed (NOT
    lane work): `model-change-recording` (pi appendModelChange + resume
    restore — the session-format follow-up); the listing's boot-facts
    fallback-tier residual (menu-only); `mcp-print-reactor` stands.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`tmp/i120/prompt-core.md`**
  (289 lines, 33,370 bytes; built by `tmp/i120/build-prompt.rb`): the lane
  header composed fresh (the one-lane intro + base + oracle + the
  do-not-touch rulings), the dispatch.md "Lane-prompt template" operating rules
  VERBATIM (`tmp/i120/phase-rules.md` — extracted from the 9.9.3
  architect-discuss skill's dispatch.md :533-591, byte-identical to I119's
  extraction; inserted by concatenation, never interpolated), the scratch
  report path `build/I120-provider-swap-core/report.md`, the ground rules
  (guard law), the frozen 13-path may-touch list, the must-not list (incl. the
  declined rider + the model_change recording as do-not-do), the measured
  spec-time facts (probe 1822, the `<cwd>` seat class `5dcce923…`, the base
  REDs), the ten hazards, the exact verification commands, + the frozen
  Specification extracted from the arch file verbatim (headings downshifted
  one level; the ```lanes fence included). The record form `### core` + body at
  `tmp/i120/prompt-record.md` was recorded via `architect section provider-swap
  prompt --from tmp/i120/prompt-record.md` (REPLACE; commit `f52ca6a0`, the
  freeze SHA). The recorded `### core` subsection re-extracted and
  byte-compared against the scratch: IDENTICAL (the extraction boundary is the
  `"## Builder Report"` heading — the prompt body itself contains `## `
  headings, so naive `^## ` splits truncate; compare with the
  `## Builder Report` anchor).
- Section scratch sources: `tmp/i120/grounds.md`,
  `tmp/i120/SPEC-head.md` (Specification + the ```lanes fence),
  `tmp/i120/AC-prose.md` + the nine gate bodies at `tmp/i120/gates120/*.cmd`
  (cold-verified at the base — 5G/4R — and at the probe arm — 9G at the
  canonical seat) → assembled into the ```gates fence by
  `tmp/i120/build-ac-fence.rb` (ROUND_TRIP_OK gates=9) → `tmp/i120/AC-full.md`.
- Post-landing: the driver provisions (no `--base` needed — the integration
  branch IS the checked-out branch at `4b67b1d`), copies the prompt to
  `build/I120-provider-swap-core/prompt.md`, dispatches lane `core` as a TART
  SUBAGENT (effort HIGH) into `build/I120-provider-swap-core/wt`, judges +
  merges `--into project/pi-1.6-merge`. The judge may diff the lane against the
  probe `probe/I120-provider-swap` @ `6154bb5` (LOCAL, at `tmp/i120/wt`) — the
  pre-verified arm; tear the worktree + the probe branch down
  post-integration.
