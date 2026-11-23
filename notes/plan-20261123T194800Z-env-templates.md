# Plan — env-templates (pi's `$ENV` config-value templates for tart: models.json `apiKey` + mcp.json `env` values, resolved at use, named failure — closes I46 OQ-3)

Operator plan 2026-11-23 (owner rulings this session: `!command` CUT — a deliberate
hold pending the owner's RCE review, not a "never"; `baseUrl` templates NOT
planned). Repo in scope: **tart** only. ONE ENTRY, one lane. NO PUSH (the owner
lands PRs).

## Standing context (the spec reads this; binding)

**The owner fact that motivates the entry:** the owner's pi `models.json` stores
the Fireworks key as `"$FIREWORKS_API_KEY"`; pi expands it, tart sends the
literal template as a bearer token (401). I46 (zai-provider) parked this as
**OQ-3** ("$ENV/`!command` apiKey expansion if the owner copies pi's templated
catalogs") — see `architecture/I46-zai-provider.md` Grounds OQ-3 (:282-289),
Verdict ruling (:1275-1277) and backlog list (:1352). The README documents the
non-expansion (`repos/tart/README.md` ~L114-117: "`apiKey` values are passed
through verbatim — `$ENV` references are NOT expanded"). This entry is the
owner demand that OQ-3 was waiting for. BRIEF §8 (parity flows through
FEATURES) governs; BRIEF §5 oracle discipline (deviations itemized, never
silent) governs the one deviation (`!command`).

**The reference implementation (pi, the oracle — read, never touch):**
`repos/pi/packages/coding-agent/src/core/resolve-config-value.ts` — the
template grammar `parseConfigValueTemplate` (:29-76: `$VAR` with the name =
`[A-Za-z_][A-Za-z0-9_]*` longest-prefix; `${VAR}` ONLY when the braced text is a
full valid name, else the whole `${...}` is literal; an unclosed `${` is a
literal `$`; `$$` → literal `$`; `$!` → literal `!`; a `$` before anything
else is a literal `$`; **there is NO `${VAR:-default}` form** — it is literal
by the braced-name rule), `resolveEnvConfigValue` (:82-84: `env[name] ||
process.env[name] || undefined` — **an EMPTY-STRING env var counts as unset**),
`resolveTemplate` (:89-104: any unresolved part ⇒ undefined),
`resolveConfigValueOrThrow` (:229-249: the exact failure strings — `Failed to
resolve {description} from environment variable: NAME` / `... from environment
variables: A, B`). Call sites that fix WHICH fields resolve and WHEN:
`packages/coding-agent/src/core/provider-composer.ts:465-469` (the provider
`apiKey`, at the auth provider's `resolve` = **use time**, description
`API key for provider "<id>"`) and
`packages/coding-agent/src/extensions/mcp/runtime.ts:107-113` (MCP server
`env` values at connect, description `MCP server "<name>" env "<KEY>"`).
pi does **not** expand `baseUrl` and does **not** expand anything in
settings.json (verified: no call sites). Portable test table:
`repos/pi/packages/coding-agent/test/resolve-config-value.test.ts` (template-arm
cases port as the unit battery; its command-arm cases become "unsupported"
pins). The spec RE-VERIFIES every line number above against the checkout
before citing it — facts the spec re-verifies, never trusts.

**tart seams (verified by the driver this session; the spec re-verifies):**
- `lib/tart/models.rb` `Models.load` (:88-108): JSONC parse →
  `Schemas::Models.validate` → `build_providers` (:266-277;
  `Shapes::Provider.new(api_key: provider["apiKey"], …)`). The loader NEVER
  raises (the never-raise boot law) and the catalog is never mutated
  (`Shapes::Model#to_h` DECLARED == the parsed entry — the shapes unit pin;
  `lib/tart/models/vendored.rb`'s "read-only tier" law). **⇒ resolution cannot
  happen at load; it happens where the value is USED.**
- The apiKey consumers (the seams): `bin/tart:932-938` `endpoint_facts` —
  `api_key: ENV[<IDENTITY>_API_KEY] || provider&.api_key || resolved.api_key`,
  threaded into `Agent::Chat` (:453) — the chat wire + print mode;
  `lib/tart/subagents/manager.rb:176` — children inherit the parent's
  RESOLVED endpoint facts; `lib/tart/render/chat.rb:2805-2815`
  `listing_endpoint_parts` — the `/model` live listing's key (same
  `block_key || endpoint` arithmetic); the compaction summary chat
  (`install_summary_chat_seam`) — the spec confirms its key source; and the
  mid-session `/model` switch (I46's `switch_model` threading precedent) — the
  resolved key must follow the CURRENT model's provider on every consumer.
- The MCP env consumer: `lib/tart/mcp/config.rb:31-56` `Config.load` →
  `normalize_server` (:69: `{command:, args:, env:, cwd:}`) →
  `lib/tart/mcp.rb:61` → `lib/tart/mcp/stdio.rb:134-150` `spawn_child`
  (`Process.spawn(base, …)` over an EXPLICIT `base` env — **I73 child-env-scrub
  law** (`architecture/I73-child-env-scrub.md`): the child's env is an explicit
  tart-built allowlist + the configured server env, NEVER the inherited parent
  env). Resolution reads the PARENT process `ENV` and composes with the scrub
  — it must not reintroduce inheritance.
- Tests that pin today's behavior and must stay green untouched where not
  extended: `test/models_test.rb`, `test/shapes_test.rb`,
  `test/settings_test.rb`, `test/launcher_smoke_test.rb`,
  `test/env_hermeticity_test.rb`, the MCP tests, the wire-golden and
  session-golden batteries (the zero-change bar). Hermetic mock: the repo's
  existing mock server (the I04/I05 hermetic stack) — reuse, never hand-roll.
- Docs that flip: `repos/tart/README.md` (~L114-117), the `bin/tart` help
  "Environment" section (:161-175 — optional one line), `CHANGELOG.md`
  ("Unreleased" → "Added").

**CLI facts (load-bearing — from the I118 digest
`notes/spec-digest-20261123T072948Z-fd-seam-split.md`, whose other conventions
carry forward binding):** run the architect CLI as `unset BUNDLE_GEMFILE;
export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT
(signed commits HANG without the socket). `architect new` may time out at
120 s yet CREATE the iteration — re-check before retrying. The ` ```lanes `
fence: `  touch:` at TWO spaces, items at FOUR (a four-space `touch:` raises
"mapping values are not allowed"). Freeze only on a fresh rehearsal stamp.
Gate house rules: suite count is a FINDING (count-agnostic `suite-par`:
0F/0E + runs>0 + wall cap); wire-golden via the normalized digester, lane-seat
`<cwd>`/s16/s9 classes re-proved at the canonical seat, never amended; assert
runs>0 on every name-filtered minitest leg (a 0-run filter exits cleanly — the
vacuous-green hazard); `/bin/sh`: no `case` inside `$( )`; heredoc terminators
at column 0; multi-line-tolerant greps; mechanical re-derivation beats
hand-typed sha tables. The suite gate re-creates a disposable `t119cache/`
scratch dir — delete `t*cache` before integrate if the bounds check balks.

**Routing (from `architect.yaml`; the driver pins each spawn):** spec
`zai/glm-5.3` · high; builder `zai/glm-5.3-flash` · high; judge `zai/glm-5.3` ·
high; narrator `zai/glm-5.3-flash` · low. Driver spawns roles as tart
subagents (the I118 precedent) — never `architect dispatch` (owner
instruction this session).

**Base / integration branch:** the lane roots at
`repos/tart` `project/pi-1.6-merge` @ `c8d2d70` (= local = origin; the
I110–I118 lineage; `main` @ `ccb9e7b` is its ancestor, so provision's sync is a
no-op). Integrate lands on `project/pi-1.6-merge`. NO PUSH.

**Post-landing follow-ups (outside the loop, named so they are not lost):**
(1) the owner lands the PR; (2) `!command` values — the owner is thinking
about the RCE surface; revisit ONLY on an explicit owner ruling, as its own
entry (a named tart message, never a silent send, is what this entry leaves
behind); (3) `baseUrl` templates — not planned (pi does not expand it;
`<IDENTITY>_API_BASE` covers it); (4) the ARCHITECT.md index closes I46 OQ-3
(the driver's index update at verdict-landed, not the lane's).

## ENTRY 1 — iteration `env-templates` (repo: tart, 1 lane `core`)

**Objective.** Port pi's `$ENV` template resolution for config values into
tart, for exactly the two fields in tart's carried subset that pi expands:
**models.json `providers.<id>.apiKey`** and **mcp.json `mcpServers.<name>.env.<KEY>`
values** — so a pi-copied catalog with `"$FIREWORKS_API_KEY"` works in tart
instead of sending the literal template as a credential. Resolution happens
**at use** (never at load — the catalog stays byte-untouched), and an
unresolvable template is a **named failure that never falls through** to
another key. BRIEF §8 (parity through features) + §5 (the one deviation
itemized). Closes I46 OQ-3. Routing for this ENTRY: spec `zai/glm-5.3`·high,
builder `zai/glm-5.3-flash`·high, judge `zai/glm-5.3`·high.

**Grounds to read.** (1) This plan's standing context in full. (2)
`architecture/I46-zai-provider.md` (OQ-3 Grounds/Verdict/backlog + the
`switch_model` compat-threading precedent in its Specification). (3)
`architecture/I73-child-env-scrub.md` (the child-env law resolution must
compose with). (4) `architecture/I60-error-transcript.md` (the interactive
error surface a named failure rides). (5) The pi reference files and line
ranges in the standing context, plus `repos/pi/packages/coding-agent/test/resolve-config-value.test.ts`.
(6) The tart seams listed in the standing context, and every reader of
`api_key`/`endpoint` under `lib/tart` and `bin/tart` (grep — enumerate the
consumers in the Specification; a missed consumer is a defect). (7) The latest
`notes/spec-digest-*.md` (I118) for the CLI/gate conventions carried above.
(8) `repos/tart/README.md` and `CHANGELOG.md`.

**Acceptance direction (the spec refines into frozen AC — properties, not
pre-written gates).**
- *Grammar, pi-exact template arm:* `$VAR` (longest valid name), `${VAR}`
  (only a full valid braced name; `${VAR:-x}` and invalid braced text are
  literal), unclosed `${` → literal `$`, `$$` → `$`, `$!` → `!`, stray `$`
  literal. A value with no `$` resolves to itself byte-exact. Unit battery
  ported from pi's test table (template-arm cases); every case asserted on an
  injected env hash, never `ENV` directly in units.
- *Fields — exactly two:* models.json `apiKey` and mcp.json server `env`
  VALUES. Nothing else expands — not `baseUrl`, not `name`s, not model ids,
  not map keys, not `command`/`args`, not settings.json — each pinned
  negative (a `$VAR` in those places stays literal).
- *Use-time resolution, catalog untouched:* `Models.load` output and
  `MCP::Config.load` output are byte-identical with and without templates in
  the file (the shapes/to_h pins hold; the loader never raises on an
  unresolvable template — a catalog with unset vars LOADS exactly like
  today's).
- *Every consumer sees the resolved value:* the chat wire, print mode, the
  `/model` live listing, subagents' inherited endpoint, the compaction
  summary chat, and after a mid-session `/model` switch to another provider —
  proven on the hermetic mock (the mock receives `Authorization: Bearer
  <resolved>`), never on a live API.
- *Named failure, never fall-through:* a template naming an unset OR
  empty-string variable fails the operation with pi's exact string shape
  (`Failed to resolve API key for provider "<id>" from environment variable: <NAME>`
  — plural form for multiple names; `Failed to resolve MCP server "<name>"
  env "<KEY>" from environment variable: <NAME>`), on the surface that
  consumer already uses for a bad key (print → exit 1 + stderr; interactive →
  the I60 transcript error path; MCP → the connect-failure surface). It does
  NOT send the literal template and does NOT fall through to settings'
  `apiKey` or any other provider's key — pinned.
- *`!command` — CUT (owner ruling 2026-11-23, a deliberate hold):* a leading
  `!` value is neither executed nor sent as a credential — it fails with its
  own named tart message (the spec fixes the string; it names the
  `!command` form, says it is not supported, and points at `$ENV` or
  `<IDENTITY>_API_KEY`). Pinned with a canary: `!touch <canary>` must leave
  the canary uncreated and spawn no child process.
- *Precedence unchanged otherwise:* `<IDENTITY>_API_KEY` env still wins
  before the provider's raw key is consulted; a literal key rides verbatim
  (today's bytes).
- *Zero-change bar for non-templated configs:* wire-goldens (BODY/TOOLS
  digests) EXACT, session-goldens EXACT, the full suite 0F/0E with the count a
  FINDING, the hermeticity tests green — the standing gate bodies carried from
  the I118 frozen fence (suite-par, wire-golden) plus the new legs.
- *Docs:* the README paragraph flips to describe the supported grammar and
  the two fields; CHANGELOG "Unreleased → Added"; (`bin/tart` help line
  optional — the spec decides and freezes whichever it chooses).

**Constraints.** Repo: tart only (pi is read-only oracle). Lane `core` touch
set (the spec freezes the exact list; indicative): a new pure resolver
`lib/tart/config_value.rb` (pure functions, env injected), the consumer seams
(`bin/tart` `endpoint_facts`, `lib/tart/render/chat.rb`
`listing_endpoint_parts`, `lib/tart/mcp/stdio.rb` `spawn_child` and/or
`lib/tart/mcp/config.rb`/`mcp.rb`, the summary-chat seam, `switch_model`
threading, `lib/tart/subagents/manager.rb` ONLY if the inherited endpoint
needs threading it does not already have — verify first, then touch), tests
(`test/config_value_test.rb` new; additions to the models/MCP/launcher/
hermeticity tests), `README.md`, `CHANGELOG.md`, optionally `bin/tart` help
text. MUST NOT change: `lib/tart/schemas/*` (the catalog schema does not
change — a template is a plain string), `lib/tart/settings.rb` (settings.json
is out of scope; the env→settings→default chain is unchanged),
`lib/tart/models/vendored.rb`, `Gemfile`/`Gemfile.lock`/gem versions, any
file under `repos/pi`. MUST NOT delete or move: the existing README sentence
is REWRITTEN in place, not removed without replacement; the I73 scrub
construction in `spawn_child` is extended, never replaced. Out of scope:
`baseUrl` templates, settings.json, `headers`/`oauth` (outside the carried
subset), `${VAR:-default}`, any network/exec/caching at resolution
(templates are pure and cheap; `!command` is cut — nothing to cache), any
MOTD/menu hint beyond the named failure. House style: port pi's semantics
verbatim with line citations in why-comments (the I46/I27 idiom); the
smallest change that does the job; no abstraction the seam does not need;
tests terse, exercising public behavior, injected env, no live API; every
long command an explicit timeout. Verification gate (exact, from
ARCHITECT.md): `bundle install --quiet && bundle exec rake` under the
standing suite prefix (the I118 digest), plus
`bundle exec ruby bench/seam_bench.rb`. NO PUSH by anyone.

## Addendum — driver ruling 2026-11-23 (scope, at spec time)

**Correction to the standing context.** Its sentence "the resolved key must
follow the CURRENT model's provider on every consumer … after a mid-session
`/model` switch" presupposed an endpoint-follows-the-switch behavior tart does
NOT have. Verified by the spec and by the driver at `c8d2d70`: the gem
`Fast::Completions::Client` takes one `base_url`/`api_key` in `initialize`
(attr_readers only, fixed `@path`), is constructed once in `bin/tart`
`build_chat`, `Agent::Chat` exposes `attr_reader :client` with no writer, and
`Agent::Loop#switch_model` → `Agent::Chat#apply_facts` swaps only the model id
+ provider metadata — so the wire, the compaction summary chat, and the
subagents Manager (endpoint written at boot) all keep the BOOT provider's
endpoint across a `/model` switch, for literal keys too. Pre-existing since
I52; unrelated to templates.

**Ruling (OPTION A — smallest change, the zero-change bar):** this entry does
NOT change the switch's endpoint behavior. Resolution happens at the boot seam
BEFORE `build_chat`, so the Client only ever receives RESOLVED keys; after a
`/model` switch the wire still carries the boot provider's resolved key + base
URL (pinned as pre-existing behavior HELD); the one consumer that reads the
switched provider's block — the `/model` live listing — resolves that
provider's template at menu open (unresolvable → the existing listing failure
row). An unresolvable boot key proceeds through interactive boot (the
never-raise law) and fails the FIRST request on the I60 path with pi's exact
message; print mode fails on its first request → exit 1 + stderr. Touch set:
`lib/tart/config_value.rb` (new), `bin/tart`, `render/chat.rb`, `mcp.rb`,
`agent/chat.rb` (request_error kwarg only), README, CHANGELOG, tests —
`manager.rb`, `stdio.rb`, `loop.rb`, schemas, settings, vendored, Gemfile*
untouched. "switch_model threading" is withdrawn from the indicative touch set.

**Named follow-up (recorded, not lost):** `endpoint-follows-switch` — the
parity gap vs pi's per-request provider re-resolution — is a candidate entry
for its own iteration (real wire risk: a mid-session client swap with
in-flight cancellation; the I46 `switch_model` spy pins to re-seat). The driver
adds it to the ARCHITECT.md backlog at verdict-landed.
