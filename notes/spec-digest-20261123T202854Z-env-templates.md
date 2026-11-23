# Spec digest — I119 env-templates FROZEN (2026-11-23T20:28Z)

Facts for the judge / the driver / the next spec. No narrative. (env-templates
plan `notes/plan-20261123T194800Z-env-templates.md` ENTRY 1 — the ONLY entry,
ordinal 119 — plus the driver's addendum "driver ruling 2026-11-23 (scope, at
spec time)" at space commit `d5f0ea2`; the previous digest is
`notes/spec-digest-20261123T072948Z-fd-seam-split.md` (I118), whose conventions
are ALL carried forward binding.)

## The frozen iteration

- Iteration `env-templates` (ordinal 119), arch file
  `architecture/I119-env-templates.md`. **Freeze SHA (space.yaml):**
  **`6664116ab6e7bd4d2cc855c959b8ab2ec2f5b5f7`** (the prompt-recording commit
  "I119: dispatched"; the sha-recording commit is `8433a56`). ONE lane `core`
  (repo tart, the frozen 15-path touch set below; base `project/pi-1.6-merge` @
  `c8d2d70` = local = origin, `main` @ `ccb9e7b` its ancestor — provision's
  sync is a no-op; integrate lands on `project/pi-1.6-merge`; NO PUSH).
- Operative rehearsal stamp (twelve gates cold at the base `repos/tart @
  c8d2d70`, the rehearsal seat): **`build/rehearse/
  I119-env-templates-20261123T132807.022100.md`** = **4 GREEN / 8 RED** (a first
  rehearsal at `…T132525.025526.md` gave the identical vector). GREEN exactly
  on the four standing guards (`suite-par` — `SUITE_PAR_OK arm=env-templates
  runs=1765` 0F/0E/5S wall 36.8 s at the base; `wire-golden` — BODY
  `d7bb1b19…` + TOOLS `af3bf2d7…` + SESSION_GOLDEN_OK EXACT at the canonical
  seat; `seam-bench`; `oracle-pins`), RED exactly on the eight new gates, each
  with the discriminating line quoted in the arch file's rehearsal declaration
  (`resolver-units` "no minitest summary (ec=1) … test/config_value_test.rb";
  `env-template-pins` "test/launcher_smoke_test.rb runs=0 below floor 5";
  `mcp-env-pins` "runs=0 below floor 4"; `loader-pins` "test/models_test.rb
  runs=0"; `precedence-pins` "runs=0 below floor 2"; `wire-resolved`
  `auth="Bearer $FIREWORKS_API_KEY"` — the owner's exact defect; `named-failure`
  "leg1 exit=0 … requests reached the mock: 4"; `scope-docs`
  "lib/tart/config_value.rb missing"). The stamp's analyzer lines are the
  standing advisory-noise class ("not analyzed: … could not locate a
  recognizable grep invocation" — the I108–I118 lineage); zero scope
  asymmetry; no BROKEN/EMPTY.
- The delivered-arm pre-verification (the I117/I118 discipline): a REFERENCE
  implementation + the full pin set was built and run this session. Probe refs,
  kept for the judge/driver (LOCAL in the tart object store, never pushed):
  branch **`probe/I119-env-templates` @ `bbf5549`**, checked out at the
  worktree **`tmp/i119/wt`** (the space's `tmp/`, gitignored). All TWELVE gates
  GREEN at the canonical seat with the probe staged (`git -C repos/tart checkout
  --detach bbf5549`, gates run, `git -C repos/tart checkout project/pi-1.6-merge`
  — restored to `c8d2d70` byte-clean, porcelain 0). Measured there:
  `RESOLVER_UNITS_OK 9 runs, 71 assertions`; `LOADER_PINS_OK legs=2`;
  `ENV_TEMPLATE_PINS_OK legs=5` (launcher 7 / print 1 / agent_loop 2 / chat 4 /
  subagents 1); `MCP_ENV_PINS_OK 5 runs`; `PRECEDENCE_PINS_OK 2 runs`;
  `WIRE_RESOLVED_OK exit=0 auth=Bearer resolved-secret requests=1`;
  `NAMED_FAILURE_OK legs=5 chat_requests=0 mcp_child=never_spawned canary=absent`;
  `SCOPE_DOCS_OK touch_set=15 resolver_exec_free=1 loaders_resolve_free=1 docs=3`;
  **`SUITE_PAR_OK runs=1795`** (0F/0E/5S, wall 38.4 s = the base's 1765 + the 30
  pins); `WIRE_GOLDEN_OK body+tools+params+session=exact`; `SEAM_BENCH_OK`;
  `ORACLE_PINS_OK`. At the LANE-shaped seat (`tmp/i119/wt`) the wire-golden BODY
  reads `36913c87…` (TOOLS exact) — the recorded I105-F9 `<cwd>` class.
  **Probe blemish (recorded, not fixed):** the probe commit carries TWO stray
  `t119cache/*.par-c1.{log,ec}` scratch files (a hung-signing `git add -A`
  captured them before the amend); the reference delta is
  `git -C repos/tart diff c8d2d70 bbf5549 -- . ':!t119cache'` = EXACTLY the 15
  touch-set paths (+979/−20). Tear down `tmp/i119/wt` + the probe branch
  POST-INTEGRATION (the I118 `build/wt18` precedent).

## The contract (one paragraph)

A new pure resolver `Tart::ConfigValue` (`lib/tart/config_value.rb`, env
injected, five module functions + `Error`/`UnresolvedError`/
`CommandConfigValueError`) ports pi's `resolve-config-value.ts` template arm
verbatim (`:28-78` parse, `:88-90` empty-is-unset, `:101-113` any-missing ⇒ nil,
`:229-251` the two exact failure strings) and CUTS the `!command` arm (owner
ruling: `resolve` → nil, `resolve!` → tart's frozen message `Failed to resolve
{description}: "!command" values are not supported — use a "$VAR" or "${VAR}"
reference or the <IDENTITY>_API_KEY environment override`). Resolution lives
ONLY where the raw value is consulted: `bin/tart` `endpoint_facts(…, env:)`
gains `api_key_error:` (a `rescue ConfigValue::Error` at the boot seam — never
raise at boot) and `build_chat` threads `request_error:` into `Agent::Chat`
(ONE new kwarg: `step` raises it after the `complete?` guard, before the stream;
`summary_chat` inherits it) so the FIRST request fails on the I60 path
(interactive: the error row; print: `error_exit` → the bare message + exit 1);
`render/chat.rb` gains `env:` and `listing_endpoint_parts` resolves the CURRENT
provider block's key (`resolve!`; `spawn_listing_fetch` rescues →
`listing_failed!`, no fetch); `mcp.rb` `server_tools(…, env: ENV)` resolves the
server's env VALUES before `Stdio.new` inside a `begin … rescue
ConfigValue::Error => e; Failure(e) end` (the connect-failure warn carries the
named message). `tools_for` keeps its signature. `switch_model`/`loop.rb`,
`subagents/manager.rb`, `mcp/stdio.rb` (the I73 scrub), `mcp/config.rb`,
`models.rb`, `schemas/*`, `settings.rb`, `vendored.rb`: UNTOUCHED. Docs: the
README sentence at :114-117 rewritten in place + one MCP sentence; CHANGELOG
Unreleased→Added; ONE bin/tart help sentence (frozen verbatim).

## MATERIAL facts recorded (the judge must know)

- **The plan's pi line numbers were stale in three places (re-verified against
  BOTH checkouts; the arch file's Grounds §2 table governs):** `parseConfigValueTemplate`
  is `:28-78` (plan `:29-76`); `resolveEnvConfigValue` is `:88-90` (plan
  `:82-84` — that range is `parseConfigValueReference`'s command arm `:80-86`);
  `resolveTemplate` is `:101-113` (plan `:89-104`). The call-site numbers the
  plan quotes are the RETIRED v1.1.0 clone's (`repos/pi` @ `abe508e1b`:
  provider-composer `:467`, mcp/runtime `:107`/`:113`); the STANDING v1.6.0
  oracle (`build/pi-oracle-v1.6.0` @ `faac58588`) reads provider-composer
  `:462-484` (the `resolveConfigValueOrThrow` at `:472`) and mcp/runtime
  `:100-124` (env at `:113-116`). `resolve-config-value.ts` and its test file
  are byte-identical in both checkouts (sha256 `0f53dad47fe5d5d8837c022b7951ccd3bd5a9b577bd662f0986272110e83bcc7`).
  The tart seam numbers were stale too: `Models.load` `:94-113` (plan `:88-108`),
  `build_providers` `:296-312` with `api_key:` at `:301` (plan `:266-277`),
  `Mcp::Config.load` `:30-53` (plan `:31-56`), `spawn_child` `:134-156` (plan
  `:134-150`), `listing_endpoint_parts` `:2805-2817` (plan `:2805-2815`).
- **Oracle-verified grammar table** (a node probe importing the v1.6.0 module
  with an injected env; `tmp/i119/oracle-grammar{,2}.mjs` → `.out`, 50 cases):
  the full table is in the arch file's Grounds §2; the probe's reference
  resolver matched the oracle on every case. JS `$` without `m` == Ruby `\z`
  (probed: `"FOO\n"` → false) — no port divergence.
- **The `/model` switch fact (ruling A, supervisor this session — plan addendum
  `d5f0ea2`):** the gem `Fast::Completions::Client` is immutable (one
  `base_url`/`api_key`; `client.rb:70-103`, Bearer `:223-236`), built ONCE in
  `build_chat` (bin/tart `:922-927`); `Agent::Chat` has `attr_reader :client`
  only; `Loop#switch_model` (`loop.rb:317-344`) → `apply_facts` swaps the wire
  MODEL + provider metadata only. So across a switch the wire, the summary chat
  and subagent children keep the BOOT provider's endpoint — for literal keys
  too; pre-existing since I52. NOT fixed here; PINNED AS HELD
  (`test/agent_loop_test.rb` + the listing's switched-block pin). The plan's
  sentence "the resolved key must follow the CURRENT model's provider on every
  consumer" was the driver's premise error — the addendum supersedes it; the
  only consumer that reads the switched provider's block is the `/model`
  listing.
- **DISCOVERED pre-existing defect (OUT OF SCOPE; candidate entry
  `mcp-print-reactor`):** MCP servers NEVER connect in PRINT MODE —
  `bin/tart:341-346` builds the tools (`build_tools` → `Mcp.tools_for` →
  `Client#connect` → `Stdio#start`) outside any reactor and I107's
  `Stdio#start` (`mcp/stdio.rb:79-80`) raises `ArgumentError "MCP stdio start
  runs on the host reactor (Sync-wrapped scenario or tool task)"` → Failure →
  `tools_for` warns and skips. Measured cold at the base with a VALID echo
  server + literal env: exit 0, that stderr line, wire tools
  `[read, bash, edit, write, subagent]`. Also hits every subagent child (the
  child harness is `bin/tart -p`). No print-mode test stages an MCP server —
  nothing caught it. The I119 resolution precedes the spawn, so the NAMED line
  is what print prints for an unresolvable MCP env value (the `named-failure`
  gate's leg 5) even while valid servers fail for the unrelated reason.
- **The single-source env law (OQ-1):** the resolver reads the injected hash
  ONLY (pi's `process.env` fall-through at `:89` serves its own
  credential-scoped injection); every seam passes `ENV` by default; a partial
  hash can never leak the ambient environment into a test (pinned in the units
  + the probe).
- **Ruby traps struck at the probe (all recorded as builder hazards):** (a)
  adding a keyword param to `Mcp.tools_for` breaks `test/flow_test.rb:201`
  (a bare-Hash positional call binds as keywords → ArgumentError) — the `env:`
  lives on `server_tools` only; (b) `MockLLMServer#captured_request_logs` DRAINS
  the queue — read `request_count` first; (c) a `to_sym`'d env name looked up
  in a String-keyed hash is nil (the first reference run answered nil for
  every `$VAR`); (d) `summary_chat.step` returns nil when the conversation is
  complete — add a user message before asserting its raise.
- **The suite count is a FINDING:** 1765 at the base (rehearsal, twice) / 1795
  at the probe arm (+30 pins: 9 + 7 + 1 + 2 + 4 + 5 + 1 + 1). suite-par is
  count-agnostic by construction (0F/0E + coverage runs==enum + wall ≤150 s;
  prints the count).
- **Owner fact (names only):** `~/.pi/agent/models.json` carries exactly one
  `"$FIREWORKS_API_KEY"` apiKey; `~/.tart/models.json` carries none.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT. **The
  socket is load-bearing for EVERY `git commit` in `repos/tart` too** —
  `commit.gpgsign=true` + `gpg.format=ssh`: a scratch-worktree `git commit`
  without the socket HUNG for 120 s (no commit landed, the index stayed
  staged); the retry with the socket committed in <1 s.
- CLI sequence (exact): `architect new env-templates` (scaffold `d457972`, 0.5 s
  — no timeout this time) → `architect section env-templates grounds --from
  tmp/i119/grounds.md` (`3426c999`) → `… specification --from
  tmp/i119/SPEC-head.md` (`8e63de81`; the ```lanes fence with `  touch:` at
  TWO spaces and items at FOUR parsed clean) → `… acceptance-criteria --from
  tmp/i119/AC-full.md` (`9a2b3ec3`) → `… prompt --from
  tmp/i119/prompt-record.md` (REPLACE — the `### core` + body form; commit
  `6664116`, the freeze SHA) → `architect rehearse env-templates --color never`
  ×2 (`…T132525.025526.md`, then the operative `…T132807.022100.md` after the
  prompt commit; 1m05 s then 28 s with the suite cache hit) → `architect freeze
  env-templates` (sha-recording `8433a56`).
- The canonical-seat re-prove recipe (used for every probe-arm gate): `git -C
  repos/tart checkout --detach bbf5549` → run the twelve `tmp/i119/gates119/*.cmd`
  bodies with `sh` from `repos/tart` → `git -C repos/tart checkout
  project/pi-1.6-merge` (byte-exact; the checkout was clean; the gates' own
  scratch `tmp/t119-wire`/`t119cache` cleaned — none survived at the canonical
  seat).
- The twelve gate bodies live at `tmp/i119/gates119/<id>.cmd` (sh -n clean;
  each cold-verified at BOTH arms): `resolver-units`, `loader-pins`,
  `env-template-pins`, `wire-resolved`, `named-failure`, `mcp-env-pins`,
  `precedence-pins`, `suite-par`, `wire-golden`, `seam-bench`, `scope-docs`,
  `oracle-pins`. The fence was assembled by `tmp/i119/build-ac-fence.rb`
  (round-trip-proven gates=12, bytes exact) from the `.cmd` files; `suite-par`/
  `wire-golden`/`oracle-pins` were extracted from the I118 arch file's fence
  (`tmp/i119/i118-gates-fence.txt`) with the era swaps only (`t118cache`→
  `t119cache`, `T118_CACHE`→`T119_CACHE`, `tmp/t117-wire`→`tmp/t119-wire`,
  `/tmp/t117{tm,sg}.XXXXXX`→`/tmp/t119{tm,sg}.XXXXXX`) + new headers.
- The tart suite prefix: unchanged from I118 (`P=`/`U=` scrubs + `env $U -u
  BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake test:par`; cache `t119cache/`, era-swapped, disposable). Single-file
  legs: `env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest test/<f>.rb -n
  /env_template/` (every leg asserts runs > 0).
- The oracle grammar probe: `cd build/pi-oracle-v1.6.0 && node
  /Users/eric/architect/spaces/20261009-pi-port/tmp/i119/oracle-grammar.mjs`
  (Node 24.18.0 strips the `.ts` import natively; the import path must be
  ABSOLUTE — relative resolves against the script's own directory). Output
  saved at `tmp/i119/oracle-grammar.out` (57 lines) + `oracle-grammar2.out`.
- The MCP-print-mode defect probe: `/tmp/t119-mcp-print-probe.rb` shape (a
  staged HOME + a valid echo-server mcp.json + `Open3.capture3` over the real
  `bin/tart -p`) — reproducible from the `named-failure` gate's leg-5 code.

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart — the frozen 15-path set): `lib/tart/config_value.rb`
  (NEW), `bin/tart`, `lib/tart/agent/chat.rb`, `lib/tart/render/chat.rb`,
  `lib/tart/mcp.rb`, `README.md`, `CHANGELOG.md`, `test/config_value_test.rb`
  (NEW), `test/launcher_smoke_test.rb`, `test/print_test.rb`,
  `test/agent_loop_test.rb`, `test/chat_test.rb`, `test/mcp_test.rb`,
  `test/subagents_test.rb`, `test/models_test.rb`. At the probe: +979/−20.
- Discovered seams (read, not touched): the full `api_key`/endpoint consumer
  enumeration is the arch file's Grounds §3 (loaders `models.rb:94-113`/
  `:296-312`, `mcp/config.rb:30-53`; `bin/tart` `require_api_key :701-706`,
  `endpoint_facts :932-938`, `build_chat :922-927`, the surface thread
  `:453-454`, the Manager thread `:473-475` + print `:324`; `agent/chat.rb`
  `:36/:45-62/:163-182/:192-201/:212-242`; `render/chat.rb` `:2785-2795`/
  `:2805-2817`/`:2836-2837`; `subagents/manager.rb:737-761`; `mcp.rb:40-52`/
  `:58-68`; `mcp/stdio.rb:134-156`; `models/listing.rb:97`;
  `render/model_menu.rb:174-177/:409-411`; the gem client `:70-103/:223-236`).
- Discovered — `Mcp.tools_for` has a bare-Hash positional caller
  (`test/flow_test.rb:201`): no keyword parameter may ever be added to it.
- Discovered — the render layer reads NO env today (zero `ENV` in
  `render/chat.rb`); the listing seam's `env:` kwarg is its first (injected,
  default `ENV`).
- Discovered — `MockLLMServer#captured_request_logs` drains the request queue
  (`request_logs`/`@requests`), so `request_count` reads 0 afterwards.
- Discovered — print-mode MCP never connects (above).
- Untouched: repos/pi, build/pi-oracle-v1.6.0, repos/fast-llm, the fork repo,
  the standing branch, every remote ref. NOTHING was pushed this session.

## House conventions the next spec must honor (deltas; the I118 list carries)

- The driver rules scope at spec time: when a plan's standing context
  presupposes a behavior the checkout lacks, verify, ask (`need_decision`), and
  freeze the ruling in BOTH the arch file (Grounds §4 + an OQ) and the plan
  addendum — the plan's sentence is superseded, not silently reinterpreted.
- Pre-verify the delivered arm: a reference implementation + the pin set at a
  LOCAL probe branch (`probe/I<NN>-<name>`), all gates GREEN at the canonical
  seat with the probe staged, the seat restored byte-clean; cite the probe sha
  in the frozen sections; tear down POST-INTEGRATION. Run `git commit` in any
  tart worktree WITH the agent socket exported.
- The wire-golden normalized digester (`<ORACLE_PKG>` + BODY `d7bb1b19…`) +
  the lane-seat `<cwd>`/s16/s9 classes: re-prove at the canonical seat, never
  amend. The fork-override legs stay GIT-SECTION CONDITIONAL (inert at this
  lineage — the lock has no GIT section).
- Gates: the suite count is a FINDING (count-agnostic `suite-par`); every
  name-filtered minitest leg asserts runs > 0 with a FLOOR, never an equality;
  one stable name-filter token per iteration (`env_template` here) shared by
  the pins and the gates; multi-line-tolerant greps; heredoc terminators at
  column 0; no `case` inside `$( )` (`/bin/sh`); gate bodies authored as
  separate `.cmd` files, `sh -n` checked, cold-run at BOTH arms, then
  assembled into the fence by a script with a round-trip proof.
- The judge-time remap: gates with `cwd: repos/tart` run in the lane worktree;
  absolute space paths (the oracle pins, the `S=/Users/eric/...` roots) pass
  through unchanged.
- Ruby env-injection idiom: seams take `env: ENV` (keyword) and default to the
  process env; units NEVER touch `ENV` (the one negative pin sets/deletes a
  uniquely-named key in `ensure`); `rescue` at the boot seam converts a
  raising resolver into a carried error instance (the never-raise boot law);
  tests obtain the instance with `assert_raises`.
- The next spec's integrate lands on `project/pi-1.6-merge` (unchanged).

## Decisions taken (one-line reasons)

- D-single-source: the resolver reads the injected hash only — pi's
  `process.env` fall-through serves its test injection; tart's seams inject
  `ENV`, so one source is observably identical and hermetic.
- D-request-error: the unresolvable boot key is CARRIED (`request_error:` on
  `Agent::Chat`) and raised by the first request — raising at boot crashes the
  TUI and breaks the never-raise law; pi fails the request too.
- D-listing-surface: an unresolvable listing key draws the existing
  `listing_failed!` row with NO fetch — the row is fixed text; a message row is
  a menu redesign (out of scope).
- D-command-message: tart's own `!command` string (pi's `from shell command:`
  form replaced; the command text not echoed) — the owner's RCE hold; BRIEF §5
  itemized deviation.
- D-switch-held: the endpoint is boot-fixed across `/model` — pre-existing,
  pinned as HELD, NOT fixed here (ruling A; smallest change, zero-change bar);
  `endpoint-follows-switch` is the named follow-up.
- D-mcp-at-connect: the MCP env resolution lives in `Mcp.server_tools` BEFORE
  `Stdio.new` (pi's `createDefaultTransport` analog) — `spawn_child`'s I73
  scrub construction stays byte-untouched, the law composes by construction.
- D-tools-for-signature: `Mcp.tools_for` keeps its signature — a bare-Hash
  positional caller exists; `env:` lives on `server_tools` only.
- D-no-async-battery: the pty battery-sweep gate is NOT carried (the plan
  names exactly suite-par + wire-golden as the standing gate bodies; the
  zero-change bar is the suite + the wire/session goldens + the seam bench).
- D-help-required: the bin/tart help sentence is REQUIRED and frozen verbatim
  (the plan left it to the spec; one sentence, both fields, greppable tokens).
- D-probe-local: the reference arm is a LOCAL probe branch with two stray
  scratch files left in it (not amended — the frozen sections cite `bbf5549`).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the single-source env law.
2. OQ-2 (frozen): ratify the unresolvable-boot-key shape (boot proceeds; the
   first request raises via `request_error:`; print exit 1 + stderr).
3. OQ-3 (frozen): ratify the listing's failure surface (`listing_failed!`, no
   fetch, the named message not rendered).
4. OQ-4 (frozen): ratify the `!command` message text (tart's own).
5. OQ-5 (frozen): ratify ruling A — the endpoint is boot-fixed across `/model`,
   HELD and pinned; do not fail the lane for it; `endpoint-follows-switch` is
   the follow-up.
6. OQ-6 (frozen): ratify leaving the `<IDENTITY>_API_KEY=""` asymmetry
   untouched (Ruby truthiness keeps an empty env KEY as an empty key; a template
   ref to an empty variable is unresolvable — pi `:89`).
7. Watch: the lane-seat wire-golden BODY red is the recorded `<cwd>` class —
   the judge re-proves at the canonical seat (the probe read `36913c87…` at the
   worktree, `d7bb1b19…` at `repos/tart`).
8. Watch: the `named-failure` gate's leg 5 (MCP) prints the NAMED line at the
   delivered arm even though print-mode MCP never connects for unrelated servers
   (the pre-existing `mcp-print-reactor` defect) — not a lane defect.
9. Watch: the probe commit's two stray `t119cache/*` files — judge the lane
   against the contract, not byte-against the probe; the reference delta is
   `git diff c8d2d70 bbf5549 -- . ':!t119cache'`.
10. Backlog candidates for the driver's index update at verdict-landed (NOT
    lane work): `endpoint-follows-switch` (ruling A's named follow-up);
    `mcp-print-reactor` (print-mode MCP never connects since I107); the
    ARCHITECT.md index closes I46 OQ-3.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`tmp/i119/prompt-core.md`**
  (267 lines, sha256
  `1d7e3b887631dcffbbe088ef6cf2f8866a3d82a7b3fae024032a71d009d08855`; built by
  `tmp/i119/build-prompt.rb`): the lane header composed fresh (the one-lane
  intro + base + oracle), the dispatch.md "Lane-prompt template" operating rules
  VERBATIM (extracted to `tmp/i119/phase-rules.md` — PHASE 0/1/2 + the report
  contract; inserted by concatenation, never interpolated), the scratch report
  path `build/I119-env-templates-core/report.md`, the ground rules (guard law),
  the frozen 15-path may-touch list, the must-not list (incl. the switch and
  the MCP reactor defect as do-not-fix), the measured spec-time facts (probe
  1795, the `<cwd>` seat class, the base REDs), the ten hazards, the exact
  verification commands, + the frozen Specification section extracted from the
  arch file verbatim (headings downshifted one level; the ```lanes fence
  included). The record form `### core` + body at `tmp/i119/prompt-record.md`
  was recorded via `architect section env-templates prompt --from
  tmp/i119/prompt-record.md` (REPLACE; commit `6664116`, the freeze SHA). The
  recorded `### core` subsection re-extracted and byte-compared against the
  scratch: IDENTICAL modulo the writer's one trailing blank line (rstrip-equal).
  The driver's prompt copy to `build/I119-env-templates-core/prompt.md` is
  the driver's step (dispatch.md "prompt copy") — NOT executed here.
- Section scratch sources: `tmp/i119/grounds.md`, `tmp/i119/SPEC-head.md`
  (Specification + the ```lanes fence), `tmp/i119/AC-prose.md` + the twelve
  gate bodies at `tmp/i119/gates119/*.cmd` (cold-verified at the base — 4G/8R —
  and at the probe arm — 12G at the canonical seat) → assembled into the
  ```gates fence by `tmp/i119/build-ac-fence.rb` (round-trip-proven
  gates=12) → `tmp/i119/AC-full.md`.
- Post-landing: the driver provisions (no `--base` needed — the integration
  branch IS the checked-out branch at `c8d2d70`), copies the prompt, dispatches
  lane `core` as a TART SUBAGENT (effort HIGH) into
  `build/I119-env-templates-core/wt`, judges + merges `--into
  project/pi-1.6-merge`. The judge may diff the lane against the probe
  `probe/I119-env-templates` @ `bbf5549` (LOCAL, at `tmp/i119/wt`) — the
  pre-verified arm; tear the worktree + the probe branch down
  post-integration.
