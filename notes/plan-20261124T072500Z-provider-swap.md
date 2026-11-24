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

## ENTRY 2 — iteration loop-default-on (repo: tart, 1 lane `core`)

**Objective.** Make the I95 driver-mode surface an official, default part of
tart. The 2026-11-24 provider-swap launch exposed the gap that keeps
tripping the owner's tart sessions: tart ALREADY ports the full
architect-loop extension (`lib/tart/architect_loop.rb` — I95: the `/loop`
user command AND the `architect_loop` tool, the driver-playbook install,
`.tart/agents` generation, spawn-contract validation, the builder guard),
but it registers ONLY when the settings row `architect_loop` / the
`<IDENTITY>_ARCHITECT_LOOP` env tier is on — **default OFF** (bin/tart:500,
`architect_loop_enabled?` :739). On every default boot the tool is absent,
so an architect session in tart cannot launch the loop natively and must
install the playbook by hand (the 2026-11-24 deviation). Flip the default
ON — the exact shape of I70 `subagents-default-on` (the standing
precedent): the settings row and env tier become overrides ("1"/"true"
on, "0"/"false" off), a default boot registers the `/loop` command + the
`architect_loop`/`architect_compact` tools + the builder guard, and the
generated role agent files under `<spaceRoot>/.tart/agents/` regenerate
write-if-changed from `architect.yaml` at session start. The print boot
never registers (unchanged — driver mode is the launching interactive
session's concept). Read the I95 arch file first: its gate-off was a
ship-state, not a frozen ruling; the I70 arch file is the flip pattern.

**Grounds to read.** `architecture/I95-loop-parity.md` (the gate's frozen
semantics, owner ruling 3 — tart never reads/writes `.pi/agents`),
`architecture/I70-subagents-default-on.md` (the default-flip precedent),
`notes/spec-digest-20261123T202854Z-env-templates.md` (binding conventions),
`lib/tart/architect_loop.rb` (register/gate/generator/driver_playbook),
`bin/tart:494-505` + `:733-745` (the gate + register seat),
`lib/tart/settings.rb` (the settings-row tiers),
`lib/tart/tools/architect_loop.rb` + `lib/tart/tools/architect_compact.rb`.
Also the SPACE-side residue the spec should rule on (NOT repo code): the
z.ai window flipper `bin/model-window.fish` (a space file) rewrites
`architect.yaml` + `.pi/agents/architect-*.md` only — pi-era targets; tart
reads `.tart/agents`, whose generator regenerates from `architect.yaml` at
session start (write-if-changed). At plan time the generated `.tart/agents`
frontmatter is STALE (says `zai/*` while `architect.yaml` says
`openrouter/*` post-`b1d1ffe`) precisely because no gate-on session has
regenerated it. The spec decides whether the flipper grows a `.tart/agents`
leg (a space-file edit the driver/owner executes) or the generator's
session-start rewrite is declared the sole tart-side carrier — frozen
either way.

**Acceptance direction.** (1) A DEFAULT boot (no settings row, no env)
registers the loop surface: `/loop` resolves, the `architect_loop` tool is
 callable, the builder guard arms — proven hermetically at the default
seat. (2) The settings row and env tier override BOTH directions ("0"/
"false" disables; "1"/"true" enables) — pinned. (3) The print boot never
registers — pinned. (4) The role agent files regenerate from
`architect.yaml` write-if-changed on a gate-on session start — pinned
against a staged yaml. (5) `/loop --from <plan>` on a default interactive
boot installs the driver playbook and driving begins in-turn (an
end-to-end hermetic launch pin — the 2026-11-24 manual-install deviation
becomes the native path). (6) The standing guards hold; deviations
itemized (the default flip itself, ruled here).

**Constraints.** Repo tart only; base = ENTRY 1's integrated tip on
`project/pi-1.6-merge`; NO PUSH. No driver-playbook TEXT changes (the I95
port stands verbatim — this entry only flips the gate). fast-llm frozen.
House laws per the I119 digest. The flipper space-file edit (if the spec
rules that way) is executed by the driver/owner OUTSIDE the lane and noted
in the spec digest — the lane never commits space files.

## ENTRY 3 — iteration mcp-streamable-http (repo: tart, 1 lane `core`)

**Objective.** Fix the owner's recorded crash (space-root `mcp-for-later.md`,
verbatim backtrace): a `~/.tart/mcp.json` declaring a Streamable HTTP MCP
server kills the INTERACTIVE BOOT with a raw ConfigError —
`Tart::Mcp::Config.load: ~/.tart/mcp.json: server "prod-mcp-gw": streamable
HTTP transport is not supported (stdio only) (Tart::Mcp::Config::ConfigError)`
raised at bin/tart:422 (`mcp_servers = Mcp::Config.load(mcp_config_path)` — a
BARE call in the interactive boot; the `build_tools` seat :1004-1008 already
rescues ConfigError, the boot does not). The owner runs a production
streamable-HTTP gateway ("prod-mcp-gw") — this is a needed transport, not
a theoretical one. TWO defects, one entry: (a) tart's MCP layer supports
stdio only, while BRIEF §2 promised "ruby_llm's built-in client (stdio +
Streamable HTTP + custom transports)" — port the Streamable HTTP transport
against pi's own oracle (`repos/pi/packages/mcp/src/transports/
streamable-http.ts`, `createDefaultTransport` at
`packages/coding-agent/src/extensions/mcp/runtime.ts:98`); (b) the boot law:
an unparseable/unsupported `mcp.json` must NEVER crash the interactive
boot — the models.json never-raise law applies (load returns diagnostics,
the boot proceeds, the bad server is skipped with the named warning row;
pi's connect-failure warn-and-skip precedent is already in `mcp.rb`).

**Grounds to read.** `mcp-for-later.md` (space root — the verbatim
backtrace), BRIEF §2 (the transport promise),
`notes/spec-digest-20261123T202854Z-env-templates.md` (binding conventions;
its MCP facts: `Mcp.server_tools` resolves env VALUES inside the connect
rescue; `mcp/stdio.rb:134-156` spawn_child; the I73 scrub law),
`lib/tart/mcp/config.rb` (the raise at :48, `Schemas::Mcp`, the OQ-3
fail-fast contract — the spec must rule how the never-raise boot law
composes with the frozen fail-fast contract), `lib/tart/mcp/{client,
jsonrpc,stdio,tool}.rb`, `lib/tart/mcp.rb` (server_tools, the connect
rescue, `Mcp.tools_for` — NEVER gains a keyword param,
test/flow_test.rb:201), `bin/tart:422` + `:1004-1008`, pi's
`packages/mcp/src/transports/streamable-http.ts` + `runtime.ts:98-124` +
its config schema (the `type: "http"`/`url` server arm + headers), and the
I119 arch file's MCP section. RELATED, NAMED, DEFAULT OUT OF SCOPE: the
`mcp-print-reactor` backlog defect (I119-discovered: print mode and
subagent children never CONNECT stdio servers — `Stdio#start` requires the
host reactor, mcp/stdio.rb:79-80). The streamable-HTTP transport may NOT
share that constraint (async HTTP on the reactor, no subprocess) — the
spec measures and rules whether print-mode HTTP connection rides free,
is folded, or stays deferred; frozen either way, never silent.

**Acceptance direction.** (1) A `mcp.json` with a Streamable HTTP server
connects on the interactive boot: tools list, call round-trip — proven
hermetically (a local HTTP MCP echo server; NO live gateway calls in
gates). (2) The interactive boot NEVER crashes on any mcp.json failure
class — malformed JSON, schema failure, unsupported transport, unreachable
server — each becomes a named skip/warn and the boot completes with the
remaining servers' tools (the models.json law, pinned per class).
(3) stdio behavior byte-held (existing MCP pins unchanged). (4) The
`Config.load`/`server_tools`/schema seams' fail-fast CONTRACTS re-frozen
explicitly with the new composition (validate_server! keeps pi's exact
strings; the boot seat owns the never-raise). (5) The standing guards hold;
the mcp-print-reactor relationship ruled and recorded in the deviation
notes.

**Constraints.** Repo tart only; base = ENTRY 2's integrated tip on
`project/pi-1.6-merge`; NO PUSH. fast-llm frozen (the transport is tart's
own mcp layer, not the gem). Hermetic gates only — a local HTTP echo
server, never the production gateway. The owner's `~/.tart/mcp.json` is
real and load-bearing — the lane never reads or modifies it; gates stage
their own configs. House laws per the I119 digest (gate authoring, SSH
socket, one name-filter token — `mcp_streamable` suggested).

## Driver ruling 2026-11-24 (plan addendum — supersedes a plan premise, at spec time)

**The ENTRY 1 parity premise for `/new` is FALSE.** The plan claims "pi's
`/new` is a clear-only (handleClearCommand) that keeps the session's current
model." Verified against the v1.6.0 oracle: `handleClearCommand`
(interactive-mode.ts:6926-6940) calls `runtimeHost.newSession()`, which is
`AgentSessionRuntime#newSession` (agent-session-runtime.ts:226-265) — a FULL
runtime recreation through `createRuntime({cwd, agentDir, sessionManager,
sessionStartEvent})` with no model carry: the fresh session's model
re-resolves through the boot tiers (the saved default), so in pi a
non-persisted `/model` switch IS discarded on `/new`.

**Ruling:** the ENTRY 1 `/new` current-pair carryover is RETAINED unchanged —
as the OWNER's explicit 2026-11-24 decision-list approval (the behavior the
owner wants), reclassified from a parity claim to a **sanctioned deviation**
in the BRIEF §5 sense: itemized in the iteration's deviation/parity notes
(AC8's letter covers it), never silent, and defensible on its own grounds
(a mid-session switch the user just made is better-aimed than a stale saved
default). The frozen AC stands verbatim; the judge rules the spec's OQ on it
with this addendum as context. No other ENTRY 1 premise is affected.

## Driver ruling 2026-11-24, second addendum — ENTRY 3 re-baselined (at spec time, after cold measurement)

**The ENTRY 3 interactive-connect premise is FALSE, and option (A) (fold the
boot-seat `Sync` wrap into this entry) is dead as drafted.** The spec
measured at the canonical seat: the INTERACTIVE boot has never connected ANY
MCP server since I107 (no reactor at the `TUI.run` seat;
`Stdio#start`'s seat guard → warn-and-skip), and a `Sync`-wrapped boot
breaks the session itself — `Core::Loop#run` (core/loop.rb:111) uses a
blocking `Async` run wrapper that, under an ambient scheduler, spawns a
child task and returns immediately → instant session exit, zero frames
(wire-golden ec=2, reproduced cold). Fixing the boot's reactor seat is
kernel reactor-management re-seating — its own iteration.

**Ruling (D), the scope split — ENTRY 3's frozen shape:** this entry lands
(a) the Streamable HTTP transport (pi-oracle-ported; hermetic local echo
server only) and (b) the never-raise boot law at BOTH boots (the print
boot's default-kwarg crash included — the owner's recorded backtrace
becomes a named warn, never a boot death). The interactive-boot CONNECT is
DEFERRED as the named follow-up entry **mcp-boot-reactor** (the kernel
reactor seat OR the MCP-private-thread shape — the spec's measurement that
the Client's await path is Thread::Queue-safe scheduler-free rides its
grounds; the old `mcp-print-reactor` backlog item is absorbed into it:
all boots, both transports). The original AC(1) ("connects on the
interactive boot") is re-based to the transport-connects-at-a-hosted-seat
property; the deferral is carried by the named reactor-seat warn at every
boot — itemized in the deviation notes, never silent. Pre-verified probe
arm: `probe/I122-mcp-streamable-http` @ `2119a43` — all nine gates GREEN at
the canonical seat (suite 1845/0F/0E/5S = base 1829 + 16 pins; wire-golden
BODY `d7bb1b19…` + TOOLS `af3bf2d7…` EXACT — the (D) arm does not disturb
the wire).

**Superseded by this addendum:** the original ENTRY 3 acceptance-direction
items (1) and (5) as written; the "fold" half of the plan's mcp-print-reactor
deferral note. Items (2), (3), (4) and all constraints stand verbatim.
