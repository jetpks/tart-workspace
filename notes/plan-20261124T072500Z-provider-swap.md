# Plan — provider-swap (the endpoint follows the model: one provider-keyed resolution for boot, /model switch, and subagent children)

Operator plan 2026-11-24. Repo: **tart only** (one ENTRY, one lane `core`). This
executes the I119 D-switch-held/OQ-5 named follow-up `endpoint-follows-switch`,
**redesigned** per the owner's 2026-11-24 ruling from a "refresh the cached
endpoint" fix into a **provider-keyed resolution seam** (pi's Model-carries-api
decoupling, port-shaped) that also fixes the subagent cross-provider case the
owner uses daily.

Standing context the spec needs:

- **Builds on I119 (env-templates).** Its digest
  `notes/spec-digest-20261123T202854Z-env-templates.md` is BINDING house
  context (conventions, gate commands, Ruby hazards, the verified-commands
  list). The I119 arch file `architecture/I119-env-templates.md` Grounds §3
  carries the full endpoint-consumer enumeration. The I118 digest list carries
  beneath it.
- **Supersessions, owner-ruled 2026-11-24, explicit:** (a) I119 ruling A / OQ-5
  (the endpoint is boot-fixed across `/model`, HELD) — now FIXED; (b) the
  I49 §3b child-env pick-list shape (the `@endpoint` fallback tier) —
  superseded; both are itemized deviations, never silent drift (BRIEF §5
  discipline).
- **Post-landing follow-ups, deliberately OUTSIDE this loop** (name them so
  they are not lost): (1) `model-change-recording` — the port records NO
  model-change session entries today (pi `appendModelChange`,
  session-manager.ts:1230 + restore :425) so resumed sessions boot on the
  default model, not the recorded pair; its own future entry (session-format
  work with branch/fork edge cases, NOT endpoint-seam work); (2)
  `mcp-print-reactor` backlog candidate stands untouched; (3) landing the
  open PRs is the owner's.

## ENTRY 1 — iteration provider-swap (repo: tart, 1 lane `core`)

**Objective.** Eliminate "the endpoint" as a session-lifetime fact. Today the
HTTP client (base URL + key) is built ONCE at boot in `build_chat`
(bin/tart:933 from `endpoint_facts` :932-938) from the BOOT provider's block,
and every other consumer caches or inherits that boot fact. The defect family
(all one root cause, all verified in the owner's live setup 2026-11-23):

1. **The reported 400.** Boot zai/glm-5.3, `/model openrouter/z-ai/glm-5.3` →
   `Models::Config#resolve` returns the CORRECT openrouter entry (id
   `z-ai/glm-5.3` — the two-slash reference parses cleanly on the canonical
   `"provider/id"` tier; **verified empirically; `resolve` is CORRECT and must
   not be touched**) → `apply_model_selection` (render/chat.rb ~:2960-3010) →
   `Agent::Loop#switch_model` (loop.rb:317) → `Agent::Chat#apply_facts` —
   which rebuilds the WIRE MODEL ONLY. `@client` is boot-frozen (the gem
   client is endpoint-immutable, client.rb:70-103 per the I119 digest), so
   the next request posts `model: "z-ai/glm-5.3"` to api.z.ai with the zai
   key → 400 invalid model. Same provider metadata is even documented as
   "metadata … same-model replay comparison only" (agent/chat.rb:166).
2. **Subagent cross-provider children are broken in BOTH directions.**
   `child_env` (subagents/manager.rb:758-762) ALWAYS writes
   `<IDENTITY>2_API_KEY`/`_API_BASE` from the scrubbed parent env tier `||`
   the Manager's `@endpoint` — the parent's BOOT provider facts, always
   present. The child process boots `bin/tart` (identity `tart2`) whose
   `endpoint_facts` env tier therefore WINS over the child's pinned
   provider's catalog block: an openrouter-pinned child under a zai parent
   posts the openrouter id to api.z.ai with the zai key (the same 400); a
   zai-pinned child under an openrouter parent gets openrouter's endpoint
   with a zai id (401/404). The fallback tier actively DEFEATS the correct
   block resolution the child would otherwise perform at its own boot.
3. **Unpinned children inherit the frozen BOOT pair.** `parent_model_pair`
   (manager.rb:840-844) reads the manager's boot-captured process env, so an
   unpinned child of a parent that switched mid-session spawns on the BOOT
   model, not the current one (pi's children follow the parent's current
   model).
4. **`/new` reverts the model.** `start_session` re-resolves
   `Models.resolve_boot_model` from boot tiers (env > models.json default >
   settings; bin/tart ~:530-575), so a non-persisted `/model` switch is
   silently discarded on `/new`. pi's `/new` is a clear-only
   (handleClearCommand, interactive-mode.ts:3304) that keeps the session's
   current model.
5. `Manager#endpoint` (manager.rb:182) is a boot-pinned copy assigned at
   bin/tart:330 (boot) and :478-481 (`/new`).

**The redesign (owner-approved 2026-11-24):** one **provider-keyed client/endpoint
registry** in `lib/` (naming is the spec's; e.g. `Tart::Endpoints`), sitting
beside `Models` at the lib boundary:

- `resolve(provider_key)` → the provider's client + facts, or a NAMED error.
  Resolution chain: block `apiKey` via `ConfigValue.resolve!` → else the
  settings-view key → else refusal; `baseUrl` = the block's own only, no
  base = refusal. The **identity env tier
  (`<IDENTITY>_API_KEY`/`_API_BASE`) stays BOOT-ONLY** — it is a launcher
  pin, and letting it follow a switch would send the boot provider's key to
  another provider (the trap being fixed). No boot-endpoint fallback for a
  different provider either. Per-provider **in-process client cache**
  (switch-forth-and-back reuses; a `$VAR` key resolves once per process —
  document the staleness, same as pi's composed-model caching).
- Consumers — every site that caches today derives instead:
  - **boot `build_chat`**: registry; the I119 `request_error` discipline is
    PRESERVED verbatim (keyless client + carried error, first request fails
    by name; never-raise boot law).
  - **`/model` switch**: registry by `entry.provider`; refusal at switch time
    = an error row and NO switch (pi parity: `setModel` throws on missing
    auth, agent-session.ts:2477-2496 + checkAuth; the UI catches and
    `showError`s, interactive-mode.ts:5194-5213 — the switch never
    half-applies). Same-provider switch = no client rebuild.
  - **subagent child boot**: the child process resolves its own pinned
    provider through the same chain at its own boot; `child_env` DROPS the
    `@endpoint` fallback tier (the explicit parent-env tier still propagates
    and still wins — a legitimate user override). The child loads the same
    `~/.tart/models.json` catalog, so block resolution works there.
  - **unpinned children**: LIVE parent pair — the Manager's `agent:` callable
    plus a current-pair reader on `Agent::Loop` replace the frozen-env read.
  - **compaction `summary_chat`**: inherits the Chat's current client —
    unchanged by construction; the swap seam must also clear/replace
    `request_error`.
  - `Manager#endpoint` accessor and its two assignment sites are DELETED
    (nothing left to refresh).
- **Seam shapes (exact kwargs are the spec's to freeze; the direction is
  frozen):** `Agent::Loop#switch_model` gains an endpoint/client-carrying
  kwarg (nil = keep the current client); `Agent::Chat` gains the swap seam;
  the `client:` constructor kwarg is UNCHANGED (extensive test injection);
  `bin/tart`'s `endpoint_facts` collapses into registry calls.
- **`/new` carryover:** `start_session` threads the surface's current model
  ref as the boot override when present (else today's boot tiers).
- **Child spawn refusal:** a child pinned (call `model:` or profile `model:`)
  to a provider whose key does not resolve refuses the spawn with the named
  error (the raise → `{error:}` tool-result path) — the same named-failure
  law as I119, at the spawn seat.
- **Layering holds:** the registry sits at the lib boundary; the agent loop
  stays catalog-free (it receives clients); the surface/launcher and the
  child boot consult the registry. The Manager already loads the catalog per
  spawn for pin validation (I78 Law 4), so the subagents lane gains no new
  dependency class.

**Grounds to read.** Exact paths, before writing a word:

- `architecture/I119-env-templates.md` — Grounds §3 (the endpoint-consumer
  enumeration with file:line), the `request_error` contract, OQ-5/ruling A.
- `notes/spec-digest-20261123T202854Z-env-templates.md` — binding
  conventions: the verified CLI/command list (SSH socket for every tart
  commit; `unset BUNDLE_GEMFILE`), the gate-authoring laws, the Ruby
  hazards, the pre-verified probe-branch convention.
- `architecture/I49-subagents-profiles-intercom.md` — the §3b child-env
  shape being superseded (itemize the deviation with rationale);
  `architecture/I73-child-env-scrub.md` — the scrub law that composes.
- Source seams: `lib/tart/models.rb` (`Config#resolve` — verified correct,
  DO NOT TOUCH), `lib/tart/agent/chat.rb` (`apply_facts`, `summary_chat`,
  the `endpoint` reader, `request_error`), `lib/tart/agent/loop.rb`
  (:317 `switch_model`), `lib/tart/render/chat.rb`
  (`apply_model_selection` ~:2960-3010; `listing_endpoint_parts`
  :2805-2817 — the existing per-provider block resolution precedent the
  registry consolidates), `lib/tart/subagents/manager.rb` (`child_env`
  :737-761, `parent_model_pair` :840-844, `endpoint` :182, `spawn_run`
  :189-265, the model tier + I78 Law 4 validation), `bin/tart`
  (`endpoint_facts` :932-938, `build_chat` :922-938, `start_session`
  ~:530-575, the two `manager.endpoint` sites :330/:478-481,
  `require_api_key`, `session_env_readers`), `lib/tart/config_value.rb`,
  `lib/tart/identity.rb`, `lib/tart/settings.rb` (the settings-view key
  tier).
- pi oracle `build/pi-oracle-v1.6.0`: `agent-session.ts` setModel + checkAuth
  (:2477-2496), `interactive-mode.ts` handleModelCommand (:5194-5213) and
  `/new` (:3304), `provider-composer.ts` :297 (Model carries `api` — the
  decoupling being ported in spirit), `model-resolver.ts`. Session
  `model_change` recording is OUT OF SCOPE (the named follow-up) — read
  only to know what is deliberately not done.

**Acceptance direction (spec refines into frozen ACs).** The properties the
finished iteration must have:

1. A mid-session `/model` switch to a DIFFERENT provider routes subsequent
   requests to the target provider's endpoint with its key — proven
   hermetically (two local servers, catalog with two provider blocks;
   boot on A, switch to B, assert the next request lands on B carrying B's
   key). A same-provider switch does not rebuild the client.
2. An unresolvable target key/base at switch time = refusal with an error
   row and NO partial switch (no model/status/loop mutation).
3. A subagent child pinned to a different provider resolves that provider's
   block at its own boot (hermetic child test; both directions); an
   unpinned child inherits the parent's CURRENT pair (live read, proven
   across a mid-session switch).
4. `/new` keeps the current model pair (persisted and non-persisted
   switches alike).
5. Boot discipline unchanged: I119 `request_error` at boot,
   `require_api_key`, the never-raise boot law — regression-pinned.
6. Compaction (`summary_chat`) uses the current provider's client after a
   switch.
7. The standing guards hold at the canonical seat: suite-par
   (count-agnostic), wire-golden (the canonical-seat law + the
   recorded `<cwd>` lane-seat class), seam-bench, oracle-pins. New pins
   under one stable name-filter token (`provider_swap` suggested), every
   name-filtered leg asserting runs > 0 with a floor.
8. The deviations are itemized: the I49 §3b child-env supersession, the
   `Manager#endpoint` deletion, the boot-only identity env tier — in the
   arch file's deviation/parity notes, never silent (BRIEF §5).

**Constraints.**

- Repo **tart only**; lane `core`; base = the integrated tip `4b67b1d` on
  `project/pi-1.6-merge` (the I119 landing); integrate lands there; **NO
  PUSH** (the owner lands PRs).
- **fast-llm FROZEN** at 0.10.0 — no gem changes; the endpoint-immutable
  client is worked WITH (the registry builds clients per provider), never
  around (no per-request override hacks).
- `Models::Config#resolve` unchanged (verified correct against the
  two-slash ref, 2026-11-23).
- The identity env tier (`<IDENTITY>_API_KEY`/`_API_BASE`) stays boot-only.
- The openrouter `thinkingFormat: "openrouter"` compat (DEFAULT_DIALECT arm
  in `Models.dialect_for`) is untouched — it works live and is not this
  iteration's business.
- OUT OF SCOPE: `model_change` recording + resume restore (named follow-up);
  `mcp-print-reactor`; `baseUrl` template expansion; the `/model` menu's
  live listing (`spawn_listing_fetch` may consolidate onto the registry as
  an optional rider ONLY if it does not grow the touch set materially —
  spec's call, frozen in the Specification if taken).
- House laws: hermetic gates only (no network, no live provider calls);
  gates authored as separate `.cmd` files, `sh -n` checked, cold-run at BOTH
  arms, fence assembled by script with round-trip proof; extract the
  standing gate bodies (suite-par, wire-golden, seam-bench, oracle-pins)
  from the I119 arch file's fence with era swaps per the digest recipe;
  the wire-golden BODY literal is the canonical-seat `d7bb1b19…` with the
  recorded lane-seat `<cwd>` class; every tart `git commit` with the SSH
  agent socket exported; the suite count is a FINDING (count-agnostic
  suite-par); `MockLLMServer#captured_request_logs` drains — read
  `request_count` first; `Mcp.tools_for` may never gain a keyword param
  (bare-Hash positional caller, test/flow_test.rb:201).
- Pre-verify the delivered arm per the I119 convention: a LOCAL probe branch
  (`probe/I120-provider-swap`), all gates GREEN at the canonical seat with
  the probe staged, seat restored byte-clean, probe sha cited in the frozen
  sections, teardown POST-INTEGRATION.

**Routing.** From `architect.yaml` at spawn time (the z.ai peak-window
flipper owns the provider prefix; at plan time the window is OPEN — all
roles `openrouter/z-ai/*`, committed `b1d1ffe`). Standing pins: spec
`openrouter/z-ai/glm-5.3:high`, builder `openrouter/z-ai/glm-5.3-flash:high`,
judge `openrouter/z-ai/glm-5.3:high`, narrator
`openrouter/z-ai/glm-5.3-flash:low`. If the window flips mid-plan, the
flipper's commit governs the next spawns — in-flight children keep their
spawn-time provider (accepted tail cost per the flipper's own header).
