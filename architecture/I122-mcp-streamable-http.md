# I122: mcp-streamable-http

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I122 grounds — mcp-streamable-http (lane `core` repo tart)

## Standing frame (facts, cited)

**The charter.** `notes/plan-20261124T072500Z-provider-swap.md` ENTRY 3 of 3
(the FINAL entry; repo tart; ONE lane `core`) + the driver's plan addendum
re-baselining ENTRY 3 (the supervisor-relayed owner ruling 2026-11-24, at
spec time — see §7; cite it as written). Fix the owner's recorded crash
(space-root `mcp-for-later.md`, the verbatim backtrace): a `~/.tart/mcp.json`
declaring a Streamable HTTP MCP server kills the INTERACTIVE BOOT with a raw
ConfigError — `Tart::Mcp::Config.load: ~/.tart/mcp.json: server "prod-mcp-gw":
streamable HTTP transport is not supported (stdio only)
(Tart::Mcp::Config::ConfigError)` at the boot's bare `Mcp::Config.load` call.
TWO defects, one entry: (a) tart's MCP layer speaks stdio only while BRIEF §2
promised "ruby_llm's built-in client (stdio + Streamable HTTP + custom
transports)" — port the Streamable HTTP transport against pi's own oracle
(`build/pi-oracle-v1.6.0/packages/mcp/src/transports/streamable-http.ts`);
(b) the boot law: an unparseable/unsupported mcp.json must NEVER crash a boot
(the models.json never-raise law). NO PUSH; the owner lands PRs; fast-llm
FROZEN (the transport is tart's own mcp layer).

**Binding digests.** `notes/spec-digest-20261123T202854Z-env-templates.md`
(I119: gate authoring, SSH socket, the MCP env law at connect, the I73 scrub
law, `Mcp.tools_for` never gains a keyword — test/flow_test.rb:201's bare-Hash
positional caller) + `notes/spec-digest-20261124T080640Z-provider-swap.md`
(I120, carried) + `notes/spec-digest-20261124T082727Z-loop-default-on.md`
(I121: the operative conventions — the probe discipline, the era-swap recipe,
the apostrophe-in-`ruby -e` shell hazard, the canonical-seat re-prove).

**The recorded crash, verified cold at the base `82eec00` this session.** The
owner's exact config (`{"type": "http", "url": …}`) against the REAL
launcher: the raise is `lib/tart/mcp/config.rb:48` (the
`raise ConfigError, "#{path}: #{first_failure}"` after `Schemas::Mcp.call`),
reproduced in BOTH boots — the plan recorded the interactive seat
(bin/tart:422, the bare `mcp_servers = Mcp::Config.load(mcp_config_path)`
before the TUI runs); the spec DISCOVERED the print seat: `build_tools`'
default kwarg `mcp_servers: Mcp::Config.load(mcp_config_path)` (bin/tart:1020)
raises OUTSIDE the method's own `rescue Mcp::Config::ConfigError` — a Ruby
default-kwarg expression raises BEFORE the body begins, so the method's rescue
never catches it (verified with a 3-line `ruby -e`; measured cold: `bin/tart
-p` dies with the raw ConfigError backtrace at `print_mode:350 ← run:268` for
BOTH the http class and the malformed-JSON class). **The never-raise law
must cover BOTH boots.**

## The seams (measured at `82eec00` this session)

- `lib/tart/mcp/config.rb` — `Config.load` :30-53 (the fail-fast raise, the
  OQ-3 first-failure contract, the `"#{path}: "` prefix), `validate_server!`
  (the per-server hook, pi's exact strings), `normalize_server` :68-70
  (the stdio shape `{command:, args:, env:, cwd:}`). The url arm is the
  port-specific error the entry deletes.
- `lib/tart/schemas/mcp.rb` — the B3 contract: servers in parsed insertion
  order; within a server must-be-an-object → args → env → cwd → url →
  command, every failure text pi's exact string; `first_failure_text` feeds
  the raise.
- `lib/tart/mcp.rb` — `tools_for` :40-52 (the connect-failure surface: `warn
  "tart: mcp server \"#{name}\" failed to connect: #{err.message}"` + skip;
  its signature is FROZEN — `test/flow_test.rb:201` passes a bare Hash
  positionally), `server_tools` :58-68 (the I119 env-VALUE resolution inside
  the `rescue ConfigValue::Error → Failure` connect wall; the single
  `Stdio.new` production call site), `build_tools` (the cleanup guard).
- `lib/tart/mcp/client.rb` — the transport-agnostic JSON-RPC client
  (state machine, initialize handshake, tools/list pagination, tools/call;
  the 30 s default deadline via the per-request `Async::Queue`
  `pop(timeout:)`; `connect` rescues StandardError → `Failure(e)`, a failed
  connect closes the transport).
- `lib/tart/mcp/stdio.rb` — the I107 T6/V2 shape: reader/writer/stderr as
  HOST-REACTOR transient tasks; `start` RAISES `ArgumentError "MCP stdio
  start runs on the host reactor (Sync-wrapped scenario or tool task)"`
  off-reactor (:79-80, the I107 D2 deviation — structurally forced: a
  transient `Sync` waits all tasks at block exit, so it cannot host
  long-lived transport tasks); `spawn_child` :134-156 (the I73 scrub
  construction — byte-held law); the single-writer mailbox.
- `lib/tart/mcp/jsonrpc.rb` — the message vocabulary (`parse_message`,
  `response?`/`request?`/`notification?`, `ERROR_CODES` incl.
  `internal_error` −32603); `lib/tart/mcp/tool.rb` — the loadout wrapper
  (`mcp__<server>__<tool>`, sanitize + 64-char cap + hash suffix — a
  `prod-mcp-gw` server yields `mcp__prod_mcp_gw__<tool>`), the 20 KB
  middle-truncation, `isError` → `{error:}`.
- `bin/tart` — the interactive seat :422 (bare load), the print seat :350
  (via the build_tools default), `build_tools` :1020-1028 (the dead rescue),
  `session_tools_for` (the `/new` rebuild path, passes `mcp_servers:`
  explicitly), the models never-raise precedent (:286 print `warn "tart:
  #{models.error}"`; :650 interactive `surface.command_line(models.error)`)
  — the two seats the MCP diagnostics mirror.
- pi's oracle, the transport letter: `packages/mcp/src/transports/
  streamable-http.ts` (consumeSseStream :39-113 — CRLF/LF/lone-CR lines,
  `:` comments, data/event/id/retry fields, the event-byte cap;
  McpHttpError/McpAuthRequiredError :133-165 — "MCP server requires
  authentication" / "MCP session expired"; describeHttpFailure :189-192 —
  `MCP HTTP request failed with status N: <500-char snippet>`;
  send :249-296 — accept `application/json, text/event-stream`, the 202/204
  `accepted request X without a response`, the JSON/SSE/unsupported
  dispatch, `MCP JSON response exceeds N bytes`; the GET stream
  :357-390 + openSseStream :392-407 — 405 = no stream,
  `Unsupported MCP GET response content type: …`; the close DELETE
  :298-315; the session/protocol headers :309-317). The config arm:
  `packages/mcp/src/config.ts` — validateMcpServerConfig :102-121 (the sse
  rejection :103-104 `legacy SSE transport is not supported; use the
  streamable HTTP URL`; the url arm :107-113 — a String `url` with type
  nil/"http"/"streamable-http", url WINS over command;
  validateHttpFields :152-154 — `url must be an http or https URL`, then
  `headers must map names to strings`; the command arm :114-117 with
  validateStdioFields :159-167 — args/env/cwd, today's exact tart strings;
  `needs either "command" (stdio) or "url" (streamable HTTP)` :120).
  `packages/coding-agent/src/extensions/mcp/runtime.ts` —
  createDefaultTransport :98-124 (the url arm instantiates
  StreamableHttpTransport with `resolveHeadersOrThrow(config.headers,
  \`MCP server "${name}"\`)` :109 — the header description composes to
  `MCP server "<name>" header "<KEY>"` (resolve-config-value.ts :271-283)).
  `packages/mcp/src/client.ts:242` — `transport.setProtocolVersion?.(…)`
  after initialize (the MCP-Protocol-Version header source).
- `test/mcp_test.rb` :376-380 — the url-rejection pin (the declared move);
  `test/schemas_test.rb` :174 the same string in the frozen table;
  `test/support/mcp_echo_server.rb` — the stdio fixture (byte-held).

## §3 The never-raise composition (the frozen contracts re-seated)

The OQ-3 fail-fast contract stays BYTE-HELD on `Config.load` and
`validate_server!`: both still raise `ConfigError` with pi's exact strings,
first failure in parsed insertion order, the `"#{path}: "` prefix — direct
callers (tests, tooling) keep the frozen raise surface. The NEVER-RAISE law
moves to the BOOT SEAT, exactly the models.json law: a new additive loader
`Mcp::Config.load_with_diagnostics(path) → LoadResult{servers:, diagnostics:}`
never raises for any file-content class — a missing file is no servers + no
diagnostics (byte-held); malformed JSON / a bad root shape / an unreadable
file (an Errno crash today, now a diagnostic) yield NO servers + ONE named
diagnostic; a per-server validation failure yields that server SKIPPED + one
diagnostic `"#{path}: <pi's exact string>"` while the GOOD servers (stdio AND
http) still load. The lenient walk's FIRST diagnostic is byte-equal to
`Config.load`'s raise message on the same file (the same traversal; pinned).
Both boots consume the lenient loader: interactive — `mcp.diagnostics.each {
|d| surface.command_line(d) }` (the models.error row seat); print — `mcp
.diagnostics.each { |d| warn "tart: #{d}" }` (the models.error warn seat);
`build_tools`' default kwarg becomes the lenient loader too (the default-kwarg
landmine dies; every boot caller passes `mcp_servers:` explicitly so the
diagnostics are never silently dropped).

## §4 The Streamable HTTP transport (the port, pi's letter, the cuts)

NEW `lib/tart/mcp/http.rb` — `Tart::Mcp::Http`, the Stdio-compatible
transport interface (`start`/`send`/`close`/`closed?`, `on_message`/
`on_error`/`on_close`, plus `set_protocol_version` — the client calls it
post-handshake guarded by `respond_to?`, the pi client.ts:242 shape; Stdio
gains nothing, byte-held). The port: one POST per message with accept
`application/json, text/event-stream`; the session id rides `Mcp-Session-Id`
(captured from the initialize response, sent on every later request); the
negotiated version rides `MCP-Protocol-Version`; non-request messages are
acknowledged and discarded, and `notifications/initialized` opens the GET
stream; requests answered 202/204 raise `MCP server accepted request X
without a response`; a JSON reply parses inline (array or single, each item
through `JsonRpc.parse_message`; over `max_message_bytes` → `MCP JSON
response exceeds N bytes`); an SSE reply is consumed by the incremental
framer (the consumeSseStream port: CRLF/LF/lone-CR, `:` comments, data/event
fields, the event-byte cap `MCP SSE event exceeds N bytes`) UNTIL THIS
REQUEST'S ANSWER ARRIVES, then send returns (the connection closes behind
it); a stream that ends first raises pi's exact `MCP response stream failed:
stream ended without a response` through the client's send-failure wall;
an unsupported content type raises `Unsupported MCP response content type:
<type or "missing">`; the status checks raise the named taxonomy —
`AuthRequiredError` "MCP server requires authentication" (401),
`SessionExpiredError` "MCP session expired" (404 holding a session id),
`HttpError` "MCP HTTP request failed with status N: <500-char snippet>";
close stops the GET-stream task then sends the best-effort session DELETE
(bounded 1 s); `start` requires the host reactor (the Stdio seat law's
message shape, HTTP) — off-reactor callers fail as a warn-and-skip connect
(the §7 deferral class). Net::HTTP is the one client (no fetch injection).

**The cuts, itemized (BRIEF §5, never silent):** (1) the OAuth auth provider
— tart speaks plain configured headers; a 401 is the named AuthRequiredError;
`oauth` fields are kept-unchecked like any unknown field. (2) The
reconnect/backoff/Last-Event-ID resumption machinery — a broken/ended stream
fails its request with pi's no-resumption message; the GET stream opens ONCE
(405 = the server offers none, quiet stop) and is NOT reconnected on drop.
(3) The POST response stream is consumed until the request's answer, then
closed — pi consumes to stream end in a background task; trailing events
after the answer are dropped with the connection (request/response
workloads are unaffected). (4) `id`/`retry` SSE fields serve only the cut
resumption machinery. The dispatch: `server_tools` builds `Http.new(url:,
headers:)` when `config[:url]` is present (url wins, pi's
createDefaultTransport), resolving the header VALUES with the I119 grammar
inside the existing connect wall — an unresolvable value is THIS server's
connect failure, the named `MCP server "<name>" header "<KEY>"` message on
the existing warn surface (pi's resolveHeadersOrThrow description,
resolve-config-value.ts:271-283); else `Stdio.new` byte-held (the I73
composition untouched).

**The schema http arm** (`lib/tart/schemas/mcp.rb`): the frozen per-server
order gains the arm — must-be-an-object → the sse-type rejection (pi's exact
legacy string) → the stdio-field checks args → env → cwd (byte-held, EVERY
entry — the I43 first-failure traversal preserved so every existing pin
holds; the one itemized divergence from pi: a junk stdio field on an http
entry rejects with the stdio string where pi checks fields per arm) → the
arm dispatch: a String `url` with type nil/"http"/"streamable-http" checks
`url must be an http or https URL` then `headers must map names to strings`
(pi's exact strings, pi's order); a String `command` with type nil/"stdio"
completes the stdio arm; anything else is pi's needs-either. `url` WINS over
command (pi config.ts:107-118); `type: "sse"` is the named legacy rejection;
an unknown `type` value is the needs-either rejection (pi). The dead
port-specific string `streamable HTTP transport is not supported (stdio
only)` is DELETED from lib and re-seated in the pins (the declared move —
`test_url_entries_are_rejected_stdio_only` → `test_url_entries_load_as_
streamable_http`; the schemas_test table row re-seated to the sse/ftp rows).
`normalize_server` returns `{url:, headers:}` for the http arm.

## §5 The reactor-seat discovery + the (A) kill (measured, the ruling's basis)

**MCP is dead at EVERY boot seat, stdio included, since I107 — the
interactive arm included.** Measured cold at the base: `TUI.run`'s block runs
with NO reactor (`Async::Task.current?` = nil, `Fiber.scheduler` = nil —
headless verified; no reactor creation anywhere in bin/tart, tui.rb, or the
ratatui_ruby gem), so `Stdio#start`'s seat ArgumentError → connect Failure →
warn-and-skip: an interactive-boot-shaped run with a VALID stdio echo config
yields `tart: mcp server "echo" failed to connect: MCP stdio start runs on
the host reactor…` and NO tools. I119 §7 recorded print + subagent
children; the interactive arm was assumed working — it is not. The plan's
AC(1) premise ("connects on the interactive boot") was therefore
unsatisfiable without a boot-seat reactor fix.

**The (A) fix shape — a session-lifetime `Sync` around bin/tart's `TUI.run`
call — was built, measured, and KILLED.** Headless it connects stdio AND the
http transport end-to-end (list + call round-trip measured). But at the REAL
interactive boot (wire-golden, the rig boots the real TUI, canonical seat
with the probe staged): tart completed=false requests=0/1
boot_settle=30216ms, EMPTY capture, rig ec=2 (pi leg fine). Root cause
traced: `Core::Loop#run` (lib/tart/core/loop.rb:111) uses `Async do |root|
… end` as a BLOCKING run wrapper — with no ambient scheduler Kernel#Async
CREATES a reactor and blocks to completion; under the outer Sync it spawns a
child task and RETURNS IMMEDIATELY, so kernel.run falls through, the
session_shutdown emit fires, and the TUI exits instantly having rendered
nothing (traced end-to-end: in-sync → block enter → before-build-tools →
after-tui inside 6 s, zero frames). Fixing the boot seat therefore means
re-seating the I107 kernel's own reactor management (or an MCP-private
reactor thread — the Client's await path measured scheduler-free-safe:
`Async::Queue` is a `Thread::Queue` delegate; `pop(timeout:)` parks the
native thread and returns nil at the deadline with NO scheduler — measured).

**The ratified scope split (the supervisor-relayed owner ruling 2026-11-24,
the driver's plan addendum re-baselining ENTRY 3 — cite it as written):**
THIS entry lands the transport + the never-raise law (the owner's crash
fully fixed at both boots); the boot-seat CONNECT deferral is the named
follow-up — the `mcp-print-reactor` backlog is renamed/extended to
**`mcp-boot-reactor`** (interactive + print + subagent children, both
transports, one seat fix; the Thread::Queue-safe await measurement rides its
grounds). The deferral's observable is the NAMED reactor-seat warn at every
bare boot — never silent; the transport is proven at the Sync-wrapped
boot-shaped seat (the mcp-http-e2e gate: the eval'd real `build_tools`
inside ONE Sync with the staged config — list + call round-trip).

## §6 The delivered arm (pre-verified this session; LOCAL, never pushed)

`probe/I122-mcp-streamable-http` @ **`2119a43`** in the tart object store
(the reference implementation + the full pin set, checked out at
`tmp/i122/wt`). Measured: all NINE gates GREEN at the CANONICAL seat
(`repos/tart` detached at `2119a43`, restored to `project/pi-1.6-merge` @
`82eec00` byte-clean after) — `MCP_HTTP_PINS_OK transport=13 launcher=3
stdio_held=25+17`; `MCP_HTTP_E2E_OK boot=sync_wrapped_seat tools=2
round_trip=ok`; `BOOT_NEVER_RAISE_OK legs=6 classes=5+control crash=absent`;
`STDIO_HELD_OK stdio_jsonrpc_tool=byte_identical declared_moves=1
dead_string=absent`; `SCOPE_DOCS_OK touch_set=13 seats=3+2
must_not=byte_identical`; `SUITE_PAR_OK arm=mcp-streamable-http runs=1845`
(0F/0E/5S wall 39 s = the base's 1829 + 16 pins: 13 transport + 3 launcher);
`WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…` + TOOLS
`af3bf2d7…` EXACT — the (D) arm does not disturb the wire); `SEAM_BENCH_OK`;
`ORACLE_PINS_OK`. At the BASE (`82eec00`, the rehearsal seat) the five new
gates are DECLARED-RED with clean discriminating lines, each measured cold:
`mcp-http-pins` → "No such file or directory -- test/mcp_http_test.rb";
`mcp-http-e2e` → "fixture server did not boot"; `boot-never-raise` → "the
owners exact http entry (the recorded crash): the raw ConfigError crash is
still on stderr" (the owner's crash reproduced); `stdio-held` → "the
declared re-seat (url entries load as http) is missing"; `scope-docs` →
"the load seats moved (2 explicit boots + the lenient build_tools default =
3)". The wire-golden lane-seat BODY red stays the recorded I105-F9 `<cwd>`
class — re-prove at the canonical seat, never amend.

## §7 Deliberately excluded (do not build)

The boot-seat reactor fix in ANY shape (`mcp-boot-reactor`, the named
follow-up — the kernel Kernel#Async re-seat or the MCP-private thread); the
OAuth flow (`/login`, auth providers, the oauth config fields — kept
unchecked); the reconnect/backoff/Last-Event-ID machinery (both streams);
print-mode or subagent-children connects (the deferral); MCP resources,
prompts, sampling, elicitation (out of the port's scope since I07/I45 —
tools only); `Mcp.tools_for` signature changes (the flow_test.rb:201 law);
any touch of the owner's real `~/.tart/mcp.json` (gates stage their own
configs via staged HOME/TART_MCP_CONFIG — the smoke_env idiom); the
MCP_ECHO stdio fixture; models.json, settings, the rig; live gateway calls
of any kind (the loopback fixture only).

## Open questions for the judge

1. **OQ-1 (frozen).** Ratify the never-raise composition: the fail-fast
   raise contract stays byte-held on `Config.load`/`validate_server!`, the
   boot seats own the never-raise via the lenient loader + the
   models.json-law seats (rows interactively, warns in print), and the
   lenient walk's first diagnostic is byte-equal to the raise.
2. **OQ-2 (frozen).** Ratify the transport cuts (OAuth, reconnect/resumption,
   the answer-then-close SSE consumption, id/retry) — itemized, never
   silent; the kept strings are pi's exact literals.
3. **OQ-3 (frozen).** Ratify the schema http arm: the byte-held stdio-field
   traversal for EVERY entry (the one itemized pi divergence: junk stdio
   fields on an http entry reject with the stdio string), the sse/unknown
   -type rejections, url-wins-over-command, and the one declared pin move.
4. **OQ-4 (frozen).** Ratify the scope split (the supervisor-relayed owner
   ruling, the driver's addendum): the boot-seat connect DEFERRAL with the
   named reactor-seat warn at every bare boot — the mcp-boot-reactor
   follow-up — including the (A)-is-dead measurement as its grounds.
5. **OQ-5 (frozen).** Ratify the interactive proof shape: the Sync-wrapped
   boot-shaped seat (the eval'd real build_tools + the fixture server) as
   AC(1)'s proof, not the real TUI boot (the wire-golden kill).
6. **Watch.** The suite count is a FINDING (1829 base / 1845 probe). The
   lane-seat wire-golden BODY red is the recorded `<cwd>` class. The
   fixture HTTP echo server is NEW test support (loopback-only; hermetic).

## Specification

# I122 specification — mcp-streamable-http (lane `core` repo tart)

## Objective

Fix the owner's recorded crash and close the BRIEF §2 transport promise: a
`~/.tart/mcp.json` declaring a Streamable HTTP MCP server (the owner's
production gateway "prod-mcp-gw") must CONNECT and serve tools, and a bad
mcp.json must NEVER crash a boot. TWO deliverables, one lane: (a) the
Streamable HTTP transport ported against pi's own oracle — a NEW
`lib/tart/mcp/http.rb` speaking the Stdio-compatible interface, the schema's
http arm with pi's exact strings, the header `$VAR` resolution composing the
I119 law, and the `url`-wins dispatch in `Mcp.server_tools`; (b) the
never-raise boot law in the models.json shape — a NEW never-raising
`Mcp::Config.load_with_diagnostics` consumed by BOTH boots (the interactive
rows, the print warns), the fail-fast `Config.load`/`validate_server!`
contracts re-frozen byte-held, and the `build_tools` default-kwarg landmine
(a Ruby default-kwarg raise escapes the method's own rescue — the print-boot
crash, measured) killed. The boot-seat CONNECT deferral is RATIFIED scope
(the supervisor-relayed owner ruling 2026-11-24, the driver's plan addendum
re-baselining ENTRY 3): every bare boot warn-and-skips at the NAMED
reactor-seat line (interactive, print, subagent children, both transports —
the pre-existing I107 D2 class, now named `mcp-boot-reactor`, the follow-up
entry); the transport is proven at the Sync-wrapped boot-shaped seat. Nothing
else moves.

## Base, lanes, and driver notes (exact)

- Lane `core`: repo **tart**, base **`82eec00`** (the I121 integrated tip on
  `project/pi-1.6-merge`; local = the branch = the checked-out tip;
  integrate lands on `project/pi-1.6-merge`; **NO PUSH** — the owner lands
  PRs). Provision needs no `--base` (the integration branch IS the
  checked-out branch). Scratch: `build/I122-mcp-streamable-http-core/`
  (prompt copy + scratch/** + report.md).
- The delivered arm is PRE-VERIFIED (the I117–I121 discipline): the
  reference implementation + the full pin set lives at the LOCAL probe
  branch **`probe/I122-mcp-streamable-http` @ `2119a43`** (worktree
  `tmp/i122/wt`, the space's gitignored tmp/); all NINE gates GREEN at the
  CANONICAL seat with the probe staged (seat restored byte-clean, porcelain
  0); teardown POST-INTEGRATION. Judge the lane against THIS contract, not
  byte-against the probe (the reference delta is
  `git diff 82eec00 2119a43`).
- Standing routing (`architect.yaml`): the flipper's commit governs at spawn
  time; no plan-level pins.

## The contract (one lane, five laws)

### L1 — the Streamable HTTP transport (NEW lib/tart/mcp/http.rb)

- `Tart::Mcp::Http` ports pi's `packages/mcp/src/transports/streamable-http.ts`
  onto the Stdio-compatible interface: `start` (requires the host reactor —
  the I107 D2 seat law, the HTTP message shape: `MCP HTTP start runs on the
  host reactor (Sync-wrapped scenario or tool task)`), `send(message)`,
  `close`, `closed?`, the `on_message`/`on_error`/`on_close` accessors, and
  `set_protocol_version(version)` (the pi client.ts:242 optional hook; the
  client calls it post-handshake guarded by `respond_to?` — Stdio gains
  nothing).
- `send` performs ONE POST per message with accept
  `application/json, text/event-stream` + content-type `application/json` +
  the configured headers + `Mcp-Session-Id` (captured from the initialize
  response) + `MCP-Protocol-Version` (the negotiated version): the status is
  checked inline (the named taxonomy, pi's exact messages — 401 →
  `AuthRequiredError` "MCP server requires authentication"; 404 holding a
  session → `SessionExpiredError` "MCP session expired"; else `HttpError`
  `MCP HTTP request failed with status N: <snippet>` with the 500-char
  snippet cap); non-request messages are acknowledged and discarded
  (2xx), and `notifications/initialized` opens the GET stream; requests
  answered 202/204 raise `MCP server accepted request X without a response`;
  a JSON reply parses inline (each item through `JsonRpc.parse_message`;
  over cap → `MCP JSON response exceeds N bytes`); an SSE reply is consumed
  by the incremental framer (the consumeSseStream port: CRLF/LF/lone-CR
  line ends, `:` comments, data/event fields, the event-byte cap message
  `MCP SSE event exceeds N bytes`) UNTIL THIS REQUEST'S ANSWER ARRIVES, then
  send returns; a stream that ends first raises `MCP response stream failed:
  stream ended without a response`; an unsupported content type raises
  `Unsupported MCP response content type: <type or "missing">`. Net::HTTP is
  the one client (open/read timeouts from `request_timeout_ms`, default the
  client's 30 s); no fetch injection.
- The GET stream: opens ONCE after `notifications/initialized` as a
  transient host-reactor task; 405 = the server offers none (quiet stop);
  non-SSE → `Unsupported MCP GET response content type: <type or "missing">`;
  events flow to `on_message`; a drop is NOT reconnected (the cut). `close`:
  stop the GET task (the Task#stop/wait idiom), then the best-effort session
  DELETE (bounded 1 s), then `emit_close`.
- The cuts, ITEMIZED in the code docblock (BRIEF §5, never silent): the
  OAuth auth provider (plain configured headers; a 401 is the named error;
  `oauth` fields kept-unchecked), the reconnect/backoff/Last-Event-ID
  resumption (both streams), the answer-then-close SSE consumption (pi
  consumes to stream end in the background; trailing events drop with the
  connection), and the `id`/`retry` SSE fields.
- `lib/tart/mcp/client.rb` gains ONLY the post-handshake
  `transport.set_protocol_version(@protocol_version) if
  transport.respond_to?(:set_protocol_version)` (with the citation comment)
  — nothing else in the client moves.

### L2 — the dispatch + the header resolution (lib/tart/mcp.rb)

- `server_tools` (signature byte-held: `name, config, used:, env: ENV`)
  builds the transport by arm: `config[:url]` present → `Http.new(url:,
  headers:)` with the header VALUES resolved by the I119 grammar inside the
  EXISTING `begin … rescue ConfigValue::Error → Failure(e)` connect wall —
  the description is pi's composed string `MCP server "<name>" header
  "<KEY>"` (runtime.ts:109 + resolve-config-value.ts:271-283); an
  unresolvable (or `!command`) value is THIS server's connect failure, the
  named message on the existing warn surface, nothing opened; else
  `Stdio.new(command:, args:, env: resolved_env, cwd:)` BYTE-HELD (the I119
  env law and the I73 scrub composition untouched). `tools_for` keeps its
  signature BYTE-IDENTICAL (the flow_test.rb:201 bare-Hash law) and its
  warn line carries the named messages for both arms.
- The module docblock rewords to the two-transport shape; `require_relative
  "mcp/http"` joins the require list.

### L3 — the schema http arm + the normalization (lib/tart/schemas/mcp.rb,
     lib/tart/mcp/config.rb)

- The per-server rule, frozen order: must-be-an-object → the sse-type
  rejection (pi's exact `server "x": legacy SSE transport is not supported;
  use the streamable HTTP URL`, checked before the arm dispatch) → the
  stdio-field checks args → env → cwd (BYTE-HELD for EVERY entry — the I43
  first-failure traversal; the one itemized pi divergence: a junk stdio
  field on an http entry rejects with the stdio string) → the arm dispatch:
  a String `url` with type nil/"http"/"streamable-http" checks
  `server "x": url must be an http or https URL` then
  `server "x": headers must map names to strings` (pi's exact strings,
  pi's order); a String `command` with type nil/"stdio" completes the stdio
  arm; anything else is `server "x" needs either "command" (stdio) or "url"
  (streamable HTTP)`. `url` WINS over command; an unknown `type` value is
  the needs-either rejection. The dead port-specific string
  `streamable HTTP transport is not supported (stdio only)` is DELETED
  from lib.
- `normalize_server` returns `{url:, headers:}` for the http arm (the arm
  predicates `http_entry?`/`stdio_entry?` shared with the rule); the stdio
  shape is byte-held. `Config.load` and `validate_server!` keep their
  fail-fast raise contracts BYTE-HELD (first failure in parsed insertion
  order, pi's exact strings, the `"#{path}: "` prefix on load).

### L4 — the never-raise boot law (lib/tart/mcp/config.rb + bin/tart)

- NEW `Mcp::Config.load_with_diagnostics(path = DEFAULT_PATH) →
  LoadResult{servers:, diagnostics:}` — NEVER raises for any file-content
  class: missing file → `({}, [])` (byte-held); malformed JSON / bad root
  shape / unreadable file → `({}, ["#{path}: …"])`; per-server failure → the
  server SKIPPED + `"#{path}: <pi's exact string>"` while the good servers
  (both arms) load. The FIRST diagnostic is byte-equal to `Config.load`'s
  raise message on the same file (pinned).
- The interactive boot (bin/tart ~:422): `mcp = Mcp::Config
  .load_with_diagnostics(mcp_config_path); mcp_servers = mcp.servers`, and
  `mcp.diagnostics.each { |d| surface.command_line(d) }` at the
  models.error row seat (~:650). The print boot (~:286): the lenient load +
  `mcp.diagnostics.each { |d| warn "tart: #{d}" }` at the models.error warn
  seat, `mcp_servers: mcp.servers` passed explicitly to build_tools.
  `build_tools`' default kwarg becomes the lenient loader
  (`.servers`) — the default-kwarg landmine dies; the dead
  `rescue Mcp::Config::ConfigError` in its body may stay. NO other bin/tart
  change beyond the help sentence (the MCP servers paragraph names both
  arms + the never-raise law).

### L5 — the pins (the `mcp_streamable` token) + the docs

- NEW `test/mcp_http_test.rb` (≥ 13 test methods, every name carrying the
  token): the connect/list/call round trip over the fixture server; the SSE
  reply arm (an unrelated event first, then the answer); the session +
  protocol-version headers on every POST after initialize; the unreachable
  server (the frozen warn shape); the 401/404 named taxonomy; the header
  `$VAR` resolution at connect (the resolved VALUE rides the request; the
  unresolvable VALUE is the named connect failure via server_tools AND the
  tools_for warn); the GET-stream server-request round trip (the fixture's
  ping answered by POST); close's best-effort DELETE + the off-reactor seat
  error; the schema http arm acceptance + pi's exact strings (the ftp url,
  bad headers, sse, unknown type, url+command+type-stdio); the stdio
  byte-held rows; the never-raising loader over EVERY failure class (bad +
  good + http servers mixed; malformed; root shape; missing; unreadable)
  with the good servers loading; the first-diagnostic == the raise.
- NEW `test/support/mcp_http_echo_server.rb` — the loopback-only fixture
  (initialize/tools/list/call, `Mcp-Session-Id`, 202 for notifications,
  405 GET (or the on-demand GET stream + a server ping), 204 DELETE, the
  on-demand SSE reply + 401/404 injection + the request log for the header
  pins). Hermetic: 127.0.0.1 + a free port; NEVER the production gateway.
- `test/mcp_test.rb`: the ONE declared move —
  `test_url_entries_are_rejected_stdio_only` →
  `test_url_entries_load_as_streamable_http` (url wins over command); every
  other pin byte-held. `test/schemas_test.rb`: the url-rejection table row
  re-seats to the sse/ftp rows + the accept table gains the http-arm
  normalization row. `test/launcher_smoke_test.rb` (+3, the token in every
  name): the REAL `bin/tart -p` never-raise over the four config classes
  (exit 0 + the answer + the named stderr line per class); the owner's
  exact http-entry shape → exit 0 + the named reactor-seat warn + no
  `mcp__` tool on the wire (the deferral's observable); the boot-seats
  source-shape pin (the lenient seats, the rows, the warn seat, the dead
  string gone).
- Docs: the README MCP section rewrites (both transports + the example, the
  headers/env `$VAR` law, the never-raise law, the named deferral +
  `mcp-boot-reactor`); the bin/tart help sentence; the CHANGELOG Unreleased
  entries (Added: the transport; Changed: the never-raise law + the named
  deferral).

## Frozen expectations (do not redesign)

- The interactive TUI boot keeps its bare (scheduler-less) shape — the
  Sync-wrap variant is DEAD (measured: `Core::Loop#run`'s `Async do`
  blocking-wrapper contract + an ambient scheduler = instant session exit,
  empty screen, wire-golden ec=2; Grounds §5). Do NOT wrap the boot in
  `Sync`/`Async`, and do NOT touch `lib/tart/core/loop.rb`.
- The deferral's observable at every bare boot is the NAMED seat warn
  (`tart: mcp server "<name>" failed to connect: MCP <stdio|HTTP> start
  runs on the host reactor (Sync-wrapped scenario or tool task)`) —
  interactive, print, subagent children alike, both transports — never
  silent, never a crash.
- The wire digests hold (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`) — no default
  boot gains or loses a tool.
- `Mcp.tools_for` never gains a keyword; `MockLLMServer#captured_request_logs`
  DRAINS the queue (read `request_count` first); the suite is PARALLEL-ONLY;
  the suite count is a FINDING.

## Named exclusions (Constraints, itemized)

- The boot-seat reactor fix in ANY shape — the `mcp-boot-reactor` follow-up
  (the kernel Kernel#Async re-seat or the MCP-private reactor thread; the
  Client await path is Thread::Queue-safe scheduler-free — measured, rides
  the follow-up's grounds).
- The OAuth flow (`/login`, auth providers, the `oauth` fields — kept
  unchecked); the reconnect/backoff/Last-Event-ID machinery; print-mode or
  subagent-children connects; MCP resources/prompts/sampling/elicitation.
- `lib/tart/mcp/stdio.rb`, `mcp/jsonrpc.rb`, `mcp/tool.rb`,
  `test/support/mcp_echo_server.rb`: byte-identical to the base.
- The owner's real `~/.tart/mcp.json`: never read, never modified (the
  gates stage their own configs via staged HOME + TART_MCP_CONFIG — the
  smoke_env idiom).
- Live gateway calls of any kind; models.json/settings/rig changes;
  fast-llm/gem/lock/spec changes; NO `bundle config set`.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/mcp/http.rb
    - lib/tart/mcp.rb
    - lib/tart/mcp/client.rb
    - lib/tart/mcp/config.rb
    - lib/tart/schemas/mcp.rb
    - bin/tart
    - test/mcp_http_test.rb
    - test/support/mcp_http_echo_server.rb
    - test/mcp_test.rb
    - test/schemas_test.rb
    - test/launcher_smoke_test.rb
    - README.md
    - CHANGELOG.md
```

## Output format

- Deliverable: the WORKING-TREE state of the lane worktree (the guard
  denies git writes; no builder commits). Report at
  `build/I122-mcp-streamable-http-core/report.md` (the scratch copy the
  driver reads).
- The Builder Report itemizes: the transport's kept/cut table vs pi's
  streamable-http.ts (with the file:line citations), the schema arm's
  check order vs pi's config.ts, the never-raise seat wiring, every pin
  added/moved (the declared move named), the measured gate outputs at the
  delivered arm, and every deviation (the cuts, the stdio-field traversal
  divergence, the deferral).

## Tool guidance

- Verification (exact, from the probe): `P=$(printf '%s' "$PATH" | tr ':'
  '\n' | grep -v '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' |
  cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u
  /' | tr '\n' ' '); env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` (cache `t122cache/`,
  disposable). Single-file legs: `env -u BUNDLE_GEMFILE bundle exec ruby
  -Ilib -Itest test/<file> -n /mcp_streamable/`.
- `architect gate` reads the frozen gate bodies at the freeze commit; the
  gates with `cwd: repos/tart` run in the lane worktree (the judge-time
  remap); absolute space paths (the oracle pins) pass unchanged.

## Boundaries

- May touch (the frozen 13-path set — exactly): the ```lanes list above.
- Must NOT touch (byte-identical to `82eec00`): `lib/tart/mcp/stdio.rb`,
  `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb`,
  `test/support/mcp_echo_server.rb`, `lib/tart/config_value.rb`,
  `lib/tart/child_env.rb`, `lib/tart/tools`, `lib/tart/agent`, `lib/tart
  /render`, `lib/tart/subagents.rb`, `lib/tart/subagents`,
  `lib/tart/settings.rb`, `lib/tart/models.rb`, `lib/tart/models`,
  `lib/tart/endpoints.rb`, `lib/tart/print.rb`, `lib/tart/identity.rb`,
  `lib/tart/core`, `lib/tart/tui.rb`, `lib/tart/session_sink.rb`,
  `lib/tart/architect_loop.rb`, `lib/tart/skills.rb`, `lib/tart/prompts.rb`,
  `lib/tart/hooks.rb`, `lib/tart/memory.rb`, `lib/tart/herdr.rb`,
  `lib/tart.rb`, `lib/tart/schemas.rb`, `lib/tart/schemas/models.rb`,
  `lib/tart/schemas/tools.rb`, `lib/tart/schemas/settings.rb`,
  `lib/tart/schemas/subagents.rb`, `lib/tart/shapes`, `Gemfile`,
  `Gemfile.lock`, `tart.gemspec`, `bench`, `Rakefile`, `test/flow_test.rb`,
  `test/support/parallel_runner.rb`, `test/support/mock_llm_server.rb`,
  `test/support/mock_ingest_server.rb`, `gems/**`, and anything under
  `repos/pi` or `build/pi-oracle-v1.6.0` (read-only oracles).
- Hazards (read first): (1) `Mcp.tools_for` takes a bare Hash positionally —
  adding a keyword breaks `test/flow_test.rb:201` (the `env:` lives on
  `server_tools` only). (2) A Ruby DEFAULT-KWARG raise escapes the method's
  own rescue (measured) — that is why the lenient loader must be the
  default, never a raising one. (3) `MockLLMServer#captured_request_logs`
  DRAINS the queue — read `request_count` FIRST. (4) Net::HTTP response
  bodies must be consumed INSIDE the `http.request` block (read_body after
  the block raises `read_body called twice` — measured); the SSE reply is
  consumed until the request's answer, then the connection closes. (5)
  `Async::Queue` is a `Thread::Queue` delegate — `pop(timeout:)` parks the
  native thread and needs NO scheduler (measured) — but the transports'
  long-lived tasks still require the reactor seat (the D2 law). (6) The
  interactive TUI must NEVER run under an ambient scheduler —
  `Core::Loop#run`'s `Async do` blocking-wrapper contract breaks (measured:
  instant exit, empty screen). (7) An apostrophe inside a single-quoted
  `ruby -e` body terminates the shell quote (`sh -n` catches it). (8) No
  `case` inside `$( )` in /bin/sh gates; heredoc terminators at column 0.
  (9) The fixture server binds 127.0.0.1 ONLY (hermetic); kill it with TERM
  in teardown. (10) The suite is PARALLEL-ONLY; `t122cache/` is disposable
  scratch; no wall-clock asserts beyond generous belts.

## Lane plan

- ONE lane `core` (repo tart). Base `82eec00`; integrate `--into
  project/pi-1.6-merge`; NO PUSH. The lane worktree is provisioned from the
  frozen lane plan; the builder delivers the working tree; the judge runs
  the frozen gates at the lane seat (the wire-golden BODY red is the
  recorded `<cwd>` class — re-prove at the canonical seat) and merges.

## Effort call

- Effort HIGH, one builder, single lane. The transport is a self-contained
  port with a pre-verified reference arm; the pins are hermetic and
  fixture-driven. No cross-lane coordination.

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
`architect rehearse mcp-streamable-http` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze mcp-streamable-http` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse mcp-streamable-http` — before the freeze, while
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
subsection per lane. A copy is written to build/I122-mcp-streamable-http-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section mcp-streamable-http prompt --append --lane <lane> --from build/I122-mcp-streamable-http-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I122-mcp-streamable-http-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence mcp-streamable-http --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section mcp-streamable-http verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify mcp-streamable-http`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
