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

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **9 gates — 4 standing carried from
the I121 frozen fence with era swaps only (`suite-par`, `wire-golden`,
`seam-bench`, `oracle-pins`; the arm label swaps to
`arm=mcp-streamable-http`, the cache/wire scratch era-swaps
`t121*`→`t122*`) + 5 new** (the transport's own discriminators + the
never-raise law + the byte-held bar + the scope/docs guard). The carried
gates keep their standing semantics: suite-par is count-agnostic (0F/0E +
coverage runs==enum + wall ≤150 s; the count is a FINDING — **1829**
measured at the base, **1845** at the probe arm, never a target),
wire-golden pins BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + the params digest
`d4cc39c6…` + the session golden EXACT at the canonical seat (the
lane-seat BODY red is the recorded I105-F9 `<cwd>` class — re-prove at
the canonical seat, never amend), seam-bench the `SEAM_BENCH_SENTINEL`,
oracle-pins the environment-static guard.

**The designed-RED vector (5, every one verified RED-for-the-right-reason
at the base `82eec00` by direct cold runs this session):**
`mcp-http-pins` ("No such file or directory -- test/mcp_http_test.rb" —
the transport pin file is declared-new), `mcp-http-e2e` ("fixture server
did not boot" — the fixture is declared-new), `boot-never-raise` ("the
owners exact http entry (the recorded crash): the raw ConfigError crash
is still on stderr" — the owner's recorded crash reproduced cold at the
base, the entry's root defect), `stdio-held` ("the declared re-seat (url
entries load as http) is missing"), `scope-docs` ("the load seats moved
(2 explicit boots + the lenient build_tools default = 3)"). The four
standing gates are GREEN at the base. At the PRE-VERIFIED probe arm
(`probe/I122-mcp-streamable-http` @ `2119a43`, the canonical seat staged):
all NINE GREEN — `MCP_HTTP_PINS_OK transport=13 launcher=3
stdio_held=25+17`, `MCP_HTTP_E2E_OK boot=sync_wrapped_seat tools=2
round_trip=ok`, `BOOT_NEVER_RAISE_OK legs=6 classes=5+control
crash=absent`, `STDIO_HELD_OK stdio_jsonrpc_tool=byte_identical
declared_moves=1 dead_string=absent`, `SCOPE_DOCS_OK touch_set=13
seats=3+2 must_not=byte_identical docs=2+help dead_string=absent`,
`SUITE_PAR_OK arm=mcp-streamable-http runs=1845` (0F/0E/5S wall 39 s),
`WIRE_GOLDEN_OK body+tools+params+session=exact` (the (D) arm does not
disturb the wire), `SEAM_BENCH_SENTINEL`, `ORACLE_PINS_OK`.

**AC1. The Streamable HTTP transport connects and serves tools at the
boot-shaped reactor seat.** A configured http server (the loopback
fixture, NEVER the production gateway) connects through the real
`build_tools` helper inside ONE Sync-wrapped host-reactor seat with the
staged config: its tools list (`mcp__<server>__echo`/`__sleep` — the
sanitized wire names) and a call round-trip through the loadout both
succeed (the `mcp-http-e2e` gate: `MCP_HTTP_E2E_OK … round_trip=ok`);
the transport's own pins prove the SSE reply arm, the session +
`MCP-Protocol-Version` headers on every POST after initialize, the
401/404 named taxonomy, the header `$VAR` resolution at connect (the
resolved value rides the request; the unresolvable value is the named
`MCP server "<name>" header "<KEY>"` connect failure), the GET-stream
server-request round trip, and close's best-effort session DELETE.
The boot-seat CONNECT DEFERRAL is the ratified scope split (the driver's
plan addendum re-baselining ENTRY 3, the supervisor-relayed owner ruling
2026-11-24): every bare boot (interactive, print, subagent children)
warn-and-skips at the NAMED reactor-seat line, both transports — the
pre-existing I107 D2 class, renamed/extended to `mcp-boot-reactor`, the
named follow-up entry; the (A) session-Sync variant is DEAD by
measurement (`Core::Loop#run`'s `Async do` blocking-wrapper contract
breaks under an ambient scheduler: instant session exit, empty capture,
wire-golden ec=2 — Grounds §5), so the deferral is the ruling, never a
silent gap. Backed by `mcp-http-pins` (legs a+b) + `mcp-http-e2e`.

**AC2. A bad mcp.json NEVER crashes a boot — every failure class is a
named skip/warn, the good servers still load.** At the REAL launcher
(`bin/tart -p`, staged HOME + staged TART_MCP_CONFIG): the owner's exact
http entry, malformed JSON, a bad root shape, the legacy `sse` type, and
a per-server schema failure each complete the run with the NAMED
diagnostic on stderr (`tart: <path>: <pi's exact string>`, the
models.error warn seat) and NO raw ConfigError backtrace; a missing file
stays no-servers-no-diagnostics (byte-held); an unreadable file is a
diagnostic (an Errno crash today). The INTERACTIVE seat consumes the
same lenient loader and surfaces the diagnostics as command rows (the
models.error row seat — source-pinned, the models precedent is the
behavioral analog); `build_tools`' default kwarg is the lenient loader
(the default-kwarg landmine — a Ruby default-kwarg raise escapes the
method's own rescue, the print-boot crash measured at the base — is
dead). The lenient walk's FIRST diagnostic is byte-equal to
`Config.load`'s raise message (the same traversal), and a bad server
never takes its good siblings down (both arms load). Backed by
`boot-never-raise` (declared-RED at the base: the owner's crash
reproduced) + `mcp-http-pins` (the loader legs) + `scope-docs` (the
seat greps).

**AC3. stdio is byte-held.** `lib/tart/mcp/stdio.rb`,
`lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb`, and
`test/support/mcp_echo_server.rb` are byte-identical to the base; the
existing stdio pins hold with EXACTLY ONE declared move
(`test_url_entries_are_rejected_stdio_only` →
`test_url_entries_load_as_streamable_http` — the url arm now loads, url
winning over command, pi's dispatch); the dead port-specific string
`streamable HTTP transport is not supported (stdio only)` is ABSENT
from lib and pins; the I119 env law and the I73 scrub composition are
untouched by construction (the stdio branch of the dispatch is
byte-held). Backed by `stdio-held` + `mcp-http-pins` (legs c+d — the
full stdio/schema pin files).

**AC4. The fail-fast contracts re-frozen with the new composition.**
`Mcp::Config.load` and `Mcp::Config.validate_server!` keep their raise
contracts BYTE-HELD: first failure in parsed insertion order, pi's exact
strings, the `"#{path}: "` prefix on load — and the schema's http arm
carries pi's exact v1.6.0 strings in pi's order (`legacy SSE transport
is not supported; use the streamable HTTP URL`; `url must be an http or
https URL`; `headers must map names to strings`; `needs either
"command" (stdio) or "url" (streamable HTTP)`), with the stdio-field
traversal byte-held for EVERY entry (the itemized pi divergence: a junk
stdio field on an http entry rejects with the stdio string — the I43
first-failure order preserved). The never-raise lives ONLY at the boot
seats (the lenient loader); no other boundary raises where it did not,
and the schema module stays ConfigError-free. Backed by `mcp-http-pins`
(the schema/loader legs) + `stdio-held`.

**AC5. The standing guards hold; the deviations are itemized.**
`suite-par` (count-agnostic; 1845 at the probe = 1829 + 16 pins, a
FINDING), `wire-golden` (BODY `d7bb1b19…` + TOOLS `af3bf2d7…` EXACT at
the canonical seat — no default boot gains or loses a tool),
`seam-bench`, `oracle-pins` all GREEN at the delivered arm. The
deviation/parity notes itemize, never silently: the four transport cuts
(OAuth, reconnect/resumption, answer-then-close SSE consumption,
id/retry), the stdio-field traversal divergence, the ratified boot-seat
deferral (`mcp-boot-reactor`, with the (A)-is-dead measurement as its
grounds), the one declared pin move, and the touch set (13 paths
exactly). Backed by all nine gates + `scope-docs`.

```gates
- id: mcp-http-pins
  ac: AC1
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I122 AC1/AC3/AC4 — the Streamable HTTP pins (the mcp_streamable token,
    # one stable filter for the iteration; every leg asserts runs > 0 with a
    # FLOOR, never an equality; the counts are FINDINGS). Legs:
    #   a. test/mcp_http_test.rb -n /mcp_streamable/ (the transport + schema
    #      http arm + the never-raising loader; floor 13)
    #   b. test/launcher_smoke_test.rb -n /mcp_streamable/ (the real-boot
    #      never-raise + seat classes; floor 3)
    #   c. test/mcp_test.rb FULL (the stdio bar — byte-held pins, the ONE
    #      declared move inside; floor 25)
    #   d. test/schemas_test.rb FULL (the schema table incl. the moved rows;
    #      floor 17)
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    run_leg() {
      file=$1; name=$2; floor=$3
      if [ "$name" = "-" ]; then
        out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor \
          bundle exec ruby -Ilib -Itest "$file" 2>&1)
      else
        out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor \
          bundle exec ruby -Ilib -Itest "$file" -n "$name" 2>&1)
      fi
      ec=$?
      [ "$ec" -eq 0 ] || { echo "FAIL mcp-http-pins: $file ($name) ec=$ec"; printf '%s\n' "$out" | tail -6; exit 1; }
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs,.*$/\1/p' | tail -1)
      [ -n "$runs" ] || { echo "FAIL mcp-http-pins: no runs literal in $file ($name)"; exit 1; }
      [ "$runs" -ge "$floor" ] || { echo "FAIL mcp-http-pins: $file ($name) runs=$runs below floor $floor"; exit 1; }
      echo "LEG_OK file=$file runs=$runs floor=$floor"
    }
    run_leg test/mcp_http_test.rb /mcp_streamable/ 13
    run_leg test/launcher_smoke_test.rb /mcp_streamable/ 3
    run_leg test/mcp_test.rb - 25
    run_leg test/schemas_test.rb - 17
    echo "MCP_HTTP_PINS_OK transport=13 launcher=3 stdio_held=25+17"
  expect:
    exit_code: 0
    stdout_match: MCP_HTTP_PINS_OK
- id: mcp-http-e2e
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |
    # I122 AC1 — the BOOT-SHAPED SEAT connect proof, hermetic (the loopback
    # fixture HTTP echo server, NEVER the production gateway): the eval'd
    # bin/tart (the footer-window idiom, minus its run line) builds the REAL
    # boot loadout through the REAL build_tools helper inside ONE Sync-wrapped
    # host-reactor seat (the shape the mcp-boot-reactor follow-up lands at
    # the boot; today the bare boots warn-and-skip at the reactor seat) with
    # the staged TART_MCP_CONFIG — the Streamable HTTP server's tools merge
    # into the loadout, then a call round-trips through the boot helper. The
    # fixture server is a real subprocess on 127.0.0.1.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    S=$(mktemp -d /tmp/t122e2e.XXXXXX)
    cat > "$S/e2e.rb" <<'RUBY'
    require "tmpdir"
    src = File.read("bin/tart").sub(/^Tart::Executable\.run\(ARGV\)\n\z/, "")
    eval(src, TOPLEVEL_BINDING, "bin/tart")
    require "open3"
    stdin, stdout, _err, thr = Open3.popen3({"MCP_HTTP_ECHO_LOG" => "#{Dir.pwd}/tmp/t122e2e-requests.jsonl"},
                                            RbConfig.ruby, "test/support/mcp_http_echo_server.rb")
    port = stdout.gets.to_s.delete_prefix("PORT=").strip.to_i
    abort "fixture server did not boot" unless port.positive?
    dir = Dir.mktmpdir("t122-e2e-")
    config = File.join(dir, "mcp.json")
    File.write(config, JSON.generate({mcpServers: {"prod-mcp-gw" =>
      {type: "http", url: "http://127.0.0.1:#{port}/mcp"}}}))
    ENV["TART_MCP_CONFIG"] = config
    tool_names = nil
    called = nil
    begin
      Sync do
        Tart::TUI.run(headless: true, viewport: :fullscreen) do |_session|
          tools = Tart::Executable.build_tools(dir, {}, identity: Tart::Identity::DEFAULT,
                                                           session_env: {}, hooks: nil)
          tool_names = tools.keys.grep(/^mcp__/).sort
          called = tools["mcp__prod_mcp_gw__echo"]&.execute("message" => "boot-round-trip")
          raise Interrupt
        end
      end
    rescue Interrupt
      nil
    end
    Process.kill("TERM", thr.pid)
    abort "E2E_FAIL no mcp tools on the interactive boot loadout (got #{tool_names.inspect})" if tool_names.empty?
    abort "E2E_FAIL the boot seat did not list the echo tool (got #{tool_names.inspect})" unless
      tool_names == %w[mcp__prod_mcp_gw__echo mcp__prod_mcp_gw__sleep]
    abort "E2E_FAIL the call round-trip failed (got #{called.inspect})" unless called == "echo: boot-round-trip"
    puts "E2E_OK tools=#{tool_names.join(',')} call=#{called}"
    RUBY
    rm -f tmp/t122e2e-requests.jsonl
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$S/e2e.rb" 2>&1)
    ec=$?
    rm -rf "$S" tmp/t122e2e-requests.jsonl
    printf '%s\n' "$out" | grep -v 'IO::Buffer'
    [ "$ec" -eq 0 ] || { echo "FAIL mcp-http-e2e: ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -q '^E2E_OK tools=mcp__prod_mcp_gw__echo,mcp__prod_mcp_gw__sleep call=echo: boot-round-trip$' || { echo "FAIL mcp-http-e2e: sentinel"; exit 1; }
    echo "MCP_HTTP_E2E_OK boot=sync_wrapped_seat tools=2 round_trip=ok"
  expect:
    exit_code: 0
    stdout_match: MCP_HTTP_E2E_OK
- id: boot-never-raise
  ac: AC2
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I122 AC2 — the never-raise law at the REAL boots, cold, per failure
    # class (the models.json law; NO live LLM endpoint — the staged
    # TART_API_BASE is a closed loopback port, so the run's LLM request fails
    # AFTER the boot; the discriminator is the stderr shape: the raw
    # ConfigError backtrace is the recorded crash, the named warn row is the
    # law). Classes: the owner's exact http entry (the recorded crash),
    # malformed JSON, a bad root shape, the legacy sse transport, a
    # per-server schema failure. A POSITIVE control (absent config) proves
    # the harness itself.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    S=$(mktemp -d /tmp/t122nr.XXXXXX)
    mkdir -p "$S/home"
    fail() { echo "FAIL boot-never-raise: $1"; exit 1; }
    run_boot() {
      label=$1; config=$2; want=$3
      TART_MCP_CONFIG="$config" TART_API_KEY=gate-key TART_API_BASE=http://127.0.0.1:9 \
        env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor \
        bundle exec ruby bin/tart -p "hi" > "$S/out" 2> "$S/err"
      ec=$?
      if grep -q "Tart::Mcp::Config::ConfigError\|Tart::Mcp::Config.load" "$S/err"; then
        fail "$label: the raw ConfigError crash is still on stderr"
      fi
      if [ "$want" != "-" ] && ! grep -q "$want" "$S/err"; then
        fail "$label: the named warn line is missing (stderr: $(tail -3 "$S/err"))"
      fi
      echo "LEG_OK class=$label exit=$ec warn=$want"
    }
    cat > "$S/http.json" <<'EOF'
    {"mcpServers": {"prod-mcp-gw": {"type": "http", "url": "http://127.0.0.1:9/mcp"}}}
    EOF
    cat > "$S/malformed.json" <<'EOF'
    {"mcpServers": {"x"
    EOF
    cat > "$S/root.json" <<'EOF'
    [1, 2]
    EOF
    cat > "$S/sse.json" <<'EOF'
    {"mcpServers": {"x": {"type": "sse", "url": "https://e/mcp"}}}
    EOF
    cat > "$S/schema.json" <<'EOF'
    {"mcpServers": {"x": {"cwd": 3}}}
    EOF
    run_boot "the owners exact http entry (the recorded crash)" \
      "$S/http.json" 'tart: mcp server "prod-mcp-gw" failed to connect: MCP HTTP start runs on the host reactor'
    run_boot "malformed json" "$S/malformed.json" "tart: $S/malformed.json: "
    run_boot "bad root shape" "$S/root.json" 'expected an object with an "mcpServers" object'
    run_boot "legacy sse transport" "$S/sse.json" "legacy SSE transport is not supported; use the streamable HTTP URL"
    run_boot "per-server schema failure" "$S/schema.json" 'server "x": cwd must be a string'
    run_boot "absent config (the control)" "$S/absent.json" "-"
    rm -rf "$S"
    echo "BOOT_NEVER_RAISE_OK legs=6 classes=5+control crash=absent"
  expect:
    exit_code: 0
    stdout_match: BOOT_NEVER_RAISE_OK
- id: stdio-held
  ac: AC3
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I122 AC3 — stdio byte-held: the stdio seam's lib files are
    # byte-identical to the base `82eec00` (the transport work touches the
    # NEW http transport, the dispatch in mcp.rb, and the one-line client
    # hook — never the stdio transport, the JSON-RPC vocabulary, or the tool
    # wrapper), and the frozen stdio pin names all survive (no deletions,
    # only the ONE declared re-seat).
    BASE=82eec00
    fail() { echo "FAIL stdio-held: $1"; exit 1; }
    git diff --quiet "$BASE" -- lib/tart/mcp/stdio.rb lib/tart/mcp/jsonrpc.rb lib/tart/mcp/tool.rb \
      || fail "a stdio-seam lib file moved vs $BASE (stdio.rb / jsonrpc.rb / tool.rb are byte-held)"
    [ "$(grep -c '^    def test_' test/mcp_test.rb)" -ge 24 ] || fail "the stdio pin file lost test methods"
    for pin in test_client_initialize_list_and_call_round_trip \
      test_close_reaps_the_child_process \
      test_request_timeout_is_a_failure_typed_by_the_timeout_error \
      test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins \
      test_transport_passes_child_stderr_through \
      test_registry_skips_a_server_that_fails_to_connect \
      test_registry_without_mcp_servers_never_connects_anything \
      test_first_invalid_server_in_insertion_order_wins \
      test_tool_name_sanitizes_and_hashes_like_pi; do
      grep -q "def $pin" test/mcp_test.rb || fail "the stdio pin $pin is gone"
    done
    grep -q 'def test_url_entries_load_as_streamable_http' test/mcp_test.rb \
      || fail "the declared re-seat (url entries load as http) is missing"
    if grep -q 'test_url_entries_are_rejected_stdio_only' test/mcp_test.rb; then
      fail "the dead stdio-only rejection pin still exists"
    fi
    grep -q 'streamable HTTP transport is not supported' test/mcp_test.rb test/schemas_test.rb lib/tart/schemas/mcp.rb lib/tart/mcp/config.rb \
      && fail "the dead port-specific error string survives in a pin or the lib"
    echo "STDIO_HELD_OK stdio_jsonrpc_tool=byte_identical pins=survive declared_moves=1 dead_string=absent"
  expect:
    exit_code: 0
    stdout_match: STDIO_HELD_OK
- id: scope-docs
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I122 AC5/AC6 — scope + the static laws + docs, judged from the tree
    # itself. (a) the lane's delta vs the base `82eec00` (tracked diff +
    # untracked files, the disposable t<N>cache/ scratch excluded) is INSIDE
    # the frozen touch set; (b) the MUST-NOT files are byte-identical to the
    # base (the stdio fixture, the I73 scrub construction, the I119 resolver,
    # the tools/agent/render/subagents/settings/endpoints seams, the gem
    # lock/spec, the rig); (c) the seat laws: exactly TWO explicit boot load
    # seats + the lenient build_tools default, the interactive diagnostics
    # rows + the print warns, ONE Sync-wrapped TUI.run; (d) docs: the README
    # MCP section (both transports + the never-raise law) + the CHANGELOG
    # Unreleased entries + the bin/tart help sentence.
    BASE=82eec00
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    touch_set="lib/tart/mcp/http.rb lib/tart/mcp.rb lib/tart/mcp/client.rb lib/tart/mcp/config.rb lib/tart/schemas/mcp.rb bin/tart test/mcp_http_test.rb test/support/mcp_http_echo_server.rb test/mcp_test.rb test/schemas_test.rb test/launcher_smoke_test.rb README.md CHANGELOG.md"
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
    git diff --quiet "$BASE" -- lib/tart/mcp/stdio.rb lib/tart/mcp/jsonrpc.rb lib/tart/mcp/tool.rb test/support/mcp_echo_server.rb lib/tart/config_value.rb lib/tart/child_env.rb lib/tart/tools lib/tart/agent lib/tart/render lib/tart/subagents.rb lib/tart/subagents lib/tart/settings.rb lib/tart/models.rb lib/tart/models lib/tart/endpoints.rb lib/tart/print.rb lib/tart/identity.rb lib/tart/core lib/tart/tui.rb lib/tart/session_sink.rb lib/tart/architect_loop.rb lib/tart/skills.rb lib/tart/prompts.rb lib/tart/hooks.rb lib/tart/memory.rb lib/tart/herdr.rb lib/tart.rb lib/tart/schemas.rb lib/tart/schemas/models.rb lib/tart/schemas/tools.rb lib/tart/schemas/settings.rb lib/tart/schemas/subagents.rb lib/tart/shapes Gemfile Gemfile.lock tart.gemspec bench Rakefile test/flow_test.rb test/support/parallel_runner.rb test/support/mock_llm_server.rb test/support/mock_ingest_server.rb gems || fail "a MUST-NOT file moved vs $BASE"
    [ "$(grep -c 'Mcp::Config\.load_with_diagnostics(mcp_config_path)' bin/tart)" = "3" ] \
      || fail "the load seats moved (2 explicit boots + the lenient build_tools default = 3)"
    grep -q 'Mcp::Config.load_with_diagnostics(mcp_config_path).servers' bin/tart \
      || fail "the build_tools default is not the lenient loader (the landmine law)"
    grep -q 'mcp.diagnostics.each { |d| surface.command_line(d) }' bin/tart \
      || fail "the interactive diagnostics rows seat is missing"
    grep -q 'mcp.diagnostics.each { |d| warn "tart: #{d}" }' bin/tart \
      || fail "the print diagnostics warn seat is missing"
    grep -q 'streamable HTTP transport is not supported' bin/tart README.md lib/tart/schemas/mcp.rb \
      && fail "the dead port-specific error string survives"
    grep -q 'Streamable HTTP' README.md || fail "README does not document the HTTP transport"
    grep -q '"type": "http", "url"' README.md || fail "README carries no http arm example"
    grep -q 'never crashes a boot' README.md || fail "README does not document the never-raise law"
    grep -q 'sse' README.md || fail "README does not document the sse rejection"
    awk '/^## Unreleased/{u=1} /^## [0-9]/{u=0} u' CHANGELOG.md | grep -q 'Streamable HTTP MCP servers' \
      || fail "CHANGELOG Unreleased carries no streamable-http entry"
    awk '/^## Unreleased/{u=1} /^## [0-9]/{u=0} u' CHANGELOG.md | grep -q 'never crashes a boot' \
      || fail "CHANGELOG Unreleased carries no never-raise entry"
    grep -q 'streamable HTTP entries a url' bin/tart || fail "the help sentence does not name the http arm"
    echo "SCOPE_DOCS_OK touch_set=13 seats=3+2 must_not=byte_identical docs=2+help dead_string=absent"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC7 (carried) — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t122cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t122cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T122_CACHE:-$PWD/t122cache}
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
    echo "SUITE_PAR_OK arm=mcp-streamable-http runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: wire-golden
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC7 (carried) — carried from I118's frozen fence byte-for-byte apart from the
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
    TM=$(mktemp -d /tmp/t122tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t122-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t122-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t122-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t122-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t122-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t122sg.XXXXXX)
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
  ac: AC5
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
- id: oracle-pins
  ac: AC5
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

# I122 mcp-streamable-http — lane `core` (repo tart)

You are the builder for ONE lane of iteration `mcp-streamable-http`: port
the Streamable HTTP MCP transport (pi's own oracle
`packages/mcp/src/transports/streamable-http.ts` — a NEW
`lib/tart/mcp/http.rb` speaking the Stdio-compatible interface) + the
never-raise boot law for mcp.json (the models.json law: a NEW
`Mcp::Config.load_with_diagnostics` consumed by BOTH boots, the fail-fast
`Config.load`/`validate_server!` raise contracts byte-held) + the schema's
http arm (pi's exact v1.6.0 strings) + the url-wins dispatch with header
`$VAR` resolution (the I119 grammar inside the existing connect wall). The
owner's recorded crash — a `~/.tart/mcp.json` declaring a streamable-HTTP
server killing the boot with a raw ConfigError — dies at BOTH seats: the
interactive bare load AND the print boot's `build_tools` default kwarg (a
Ruby default-kwarg raise escapes the method's own rescue — measured).
The boot-seat CONNECT is DEFERRED by the ratified scope split (the
driver's plan addendum 2, 2026-11-24): every bare boot warn-and-skips at
the NAMED reactor-seat line, both transports — the `mcp-boot-reactor`
named follow-up; do NOT wrap the interactive boot in Sync/Async (the
variant is DEAD by measurement: `Core::Loop#run`'s blocking `Async`
wrapper breaks under an ambient scheduler — instant exit, empty screen),
and do NOT touch `lib/tart/core/loop.rb`. The lane worktree is cut at
`project/pi-1.6-merge` @ `82eec00` (the I121 integrated tip); your
deliverable is the WORKING-TREE state of that worktree. fast-llm stays
FROZEN at 0.10.0; pi is the READ-ONLY oracle; the owner's real
`~/.tart/mcp.json` is NEVER read or modified — every gate and pin stages
its own config (staged HOME + TART_MCP_CONFIG); NO live gateway calls
(the loopback fixture only).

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
`/Users/eric/architect/spaces/20261009-pi-port/build/I122-mcp-streamable-http-core/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER touch `repos/pi`, `build/pi-oracle-v1.6.0`,
  `repos/fast-llm`, the fork repo, the space's files, or any remote.
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- Every edit is an EXACTLY-ONCE change at the named site; the spec's L1-L5 are
  the contract — where the source drifted, STOP and report a PHASE 0
  disagreement.
- House style: the smallest change that does the job; tests terse, exercising
  public behavior, INJECTED env hashes (never `ENV` in units), no live API, no
  wall-clock asserts beyond generous belts; every long command an explicit
  timeout.

## May touch (the frozen 13-path set — exactly; `architect verify` enforces it)

lib/tart/mcp/http.rb            (NEW — the transport)
lib/tart/mcp.rb                 (the dispatch + the header resolution)
lib/tart/mcp/client.rb          (ONE line: the set_protocol_version hook call)
lib/tart/mcp/config.rb           (load_with_diagnostics + the http normalize)
lib/tart/schemas/mcp.rb          (the http arm + the sse/needs-either rules)
bin/tart                        (the two lenient boot seats + the default kwarg + the help sentence)
test/mcp_http_test.rb           (NEW — the transport pins, the `mcp_streamable` token)
test/support/mcp_http_echo_server.rb (NEW — the loopback fixture)
test/mcp_test.rb                (the ONE declared pin move)
test/schemas_test.rb            (the re-seated rows + the http accept row)
test/launcher_smoke_test.rb     (+3 never-raise/seat pins, the token in every name)
README.md
CHANGELOG.md

## Must NOT touch (byte-identical to `82eec00`)

- `lib/tart/mcp/stdio.rb` (the I107 transport + the I73 scrub construction),
  `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb`,
  `test/support/mcp_echo_server.rb` (the stdio fixture) — the stdio seam is
  BYTE-HELD (AC3).
- `lib/tart/core/**` (the kernel — the (A)-kill grounds; NEVER wrap the boot
  in Sync/Async), `lib/tart/tui.rb`, `lib/tart/config_value.rb` (the I119
  resolver), `lib/tart/child_env.rb` (the I73 scrub), `lib/tart/tools/**`,
  `lib/tart/agent/**`, `lib/tart/render/**`, `lib/tart/subagents.rb` +
  `lib/tart/subagents/**`, `lib/tart/settings.rb`, `lib/tart/models*`,
  `lib/tart/endpoints.rb`, `lib/tart/print.rb`, `lib/tart/identity.rb`,
  `lib/tart/hooks.rb`, `lib/tart/memory.rb`, `lib/tart/herdr.rb`,
  `lib/tart/session_sink.rb`, `lib/tart/skills.rb`, `lib/tart/prompts.rb`,
  `lib/tart/architect_loop.rb`, `lib/tart.rb`, `lib/tart/schemas.rb`,
  `lib/tart/schemas/{models,tools,settings,subagents}.rb`, `lib/tart/shapes/**`.
- `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `bench/`, `Rakefile`,
  `test/flow_test.rb`, `test/support/{parallel_runner,mock_llm_server,
  mock_ingest_server}.rb`; `gems/**`; every wire/session golden literal.
- Do NOT touch the owner's real `~/.tart/mcp.json`; do NOT call the production
  gateway; do NOT "fix" the boot-seat reactor (the named follow-up); do NOT
  port the OAuth flow or the reconnect machinery (the itemized cuts).

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed this session at the
  LOCAL probe `probe/I122-mcp-streamable-http` @ `2119a43` (the tart object
  store; checked out at `tmp/i122/wt` in the space — read-only reference,
  never copy blindly: the spec's contract governs, the probe is one valid
  shape; the reference delta is `git diff 82eec00 2119a43`). Measured there:
  the suite **1845 runs / 0F / 0E / 5S, wall ≈39 s** (= the base's 1829 + 16
  pins: 13 transport + 3 launcher — counts are FINDINGS, never targets); the
  wire golden BODY `d7bb1b19…` + TOOLS `af3bf2d7…` EXACT at the canonical
  seat (the (D) arm does not disturb the wire); all NINE frozen gates GREEN at
  the probe arm (staged at `repos/tart`, seat restored byte-clean, porcelain 0).
- At the BASE `82eec00`: the suite **1829 runs / 0F / 0E / 5S**; the four
  standing gates GREEN; the five new gates RED with the discriminating lines
  the spec's rehearsal declaration quotes ("No such file or directory --
  test/mcp_http_test.rb"; "fixture server did not boot"; "the owners exact
  http entry (the recorded crash): the raw ConfigError crash is still on
  stderr"; "the declared re-seat (url entries load as http) is missing"; "the
  load seats moved (2 explicit boots + the lenient build_tools default =
  3)") — your arm must turn all five GREEN with nothing else red.
- At a LANE-shaped seat the wire-golden BODY red is the recorded I105-F9 `<cwd>`
  pointer class (TOOLS/params/session exact) — quote it in your report, do NOT
  chase or amend it; the judge re-proves at the canonical seat.

## Hazards (read first)

1. `Mcp.tools_for` takes a bare Hash POSITIONALLY (`test/flow_test.rb:201`) —
   NEVER add a keyword parameter to it; the `env:` lives on `server_tools`
   only. `tools_for` callers pass the NORMALIZED config (symbol keys —
   `{url:, headers:}` for the http arm), the raw JSON shape is
   `Config.load`'s input, not its output.
2. A Ruby DEFAULT-KWARG raise escapes the method's own rescue (measured) —
   that is why `build_tools`' default must be the LENIENT loader; a raising
   default is the print-boot crash the entry kills.
3. `MockLLMServer#captured_request_logs` DRAINS the queue — read
   `request_count` first; the mock scripts are ONE-SHOT queues (re-script per
   leg in loops).
4. Net::HTTP response bodies must be consumed INSIDE the `http.request`
   block (`read_body` after the block raises "read_body called twice" —
   measured); the SSE reply is consumed until the request's answer arrives,
   then the block returns and the connection closes (the itemized cut).
5. `Async::Queue` is a `Thread::Queue` delegate — `pop(timeout:)` parks the
   native thread and needs NO scheduler (measured) — but the transports'
   long-lived reader tasks still require the reactor seat (the I107 D2 law;
   both transports raise the same message shape off-reactor). Do NOT make
   the transport "work" off-reactor — the deferral is the ratified contract.
6. The interactive TUI must NEVER run under an ambient scheduler:
   `Core::Loop#run`'s `Async do` blocking-wrapper contract breaks (measured —
   instant session exit, empty capture, wire-golden ec=2). No Sync/Async wrap
   at any boot; no touch of `lib/tart/core/**`.
7. The fixture HTTP echo server binds 127.0.0.1 ONLY with a free port,
   prints "PORT=…/READY" on stdout for the parent, and shuts down on TERM —
   kill it in `teardown` (`Process.kill("TERM", pid)` + detach); never
   `close_write` its stdin at boot (its shutdown gate reads stdin).
8. Tool wire names are SANITIZED: a server named `prod-mcp-gw` yields
   `mcp__prod_mcp_gw__<tool>` (the I45 sanitize law — assert the sanitized
   names, not the raw ones).
9. `/bin/sh` has no `set -e`; no `case` inside `$( )`; heredoc terminators at
   column 0; an APOSTROPHE inside a single-quoted `ruby -e` body terminates
   the shell quote (`sh -n` catches it).
10. The suite is PARALLEL-ONLY; `t122cache/` is disposable scratch (delete
    it before reporting if it exists). Do NOT `git commit` (a signed commit
    hangs without the agent socket; you never commit anyway). The bin/tart
    eval idiom (gate-level only): `require "tart"` first, then
    `eval(File.read("bin/tart").sub(/^Tart::Executable\.run\(ARGV\)\n\z/, ""),
    TOPLEVEL_BINDING, "bin/tart")`.

## Verification (exact — run from your lane worktree)

- Full suite (the standing prefix; ~40 s): `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`; `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`; then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N` (the count is a FINDING; expect ≈1845).
- Per-file pins (each must answer runs > 0 — a 0-run filter is a FAIL):
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb -n /mcp_streamable/` (≥13 runs);
  the same filter on `test/launcher_smoke_test.rb` (≥3 runs);
  the WHOLE `test/mcp_test.rb` (≥25 runs, the stdio byte-held bar) and the WHOLE
  `test/schemas_test.rb` (≥17 runs).
- The frozen gates live in the Acceptance Criteria section of the arch file
  (you cannot read `architecture/` — the judge re-runs them); your report
  reproduces the per-file command outputs and the suite summary line.
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

## The frozen Specification (verbatim from the arch file)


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

#### L1 — the Streamable HTTP transport (NEW lib/tart/mcp/http.rb)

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

#### L2 — the dispatch + the header resolution (lib/tart/mcp.rb)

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

#### L3 — the schema http arm + the normalization (lib/tart/schemas/mcp.rb,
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

#### L4 — the never-raise boot law (lib/tart/mcp/config.rb + bin/tart)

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

#### L5 — the pins (the `mcp_streamable` token) + the docs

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

### Lane plan

- ONE lane `core` (repo tart). Base `82eec00`; integrate `--into
  project/pi-1.6-merge`; NO PUSH. The lane worktree is provisioned from the
  frozen lane plan; the builder delivers the working tree; the judge runs
  the frozen gates at the lane seat (the wire-golden BODY red is the
  recorded `<cwd>` class — re-prove at the canonical seat) and merges.

## Effort call

- Effort HIGH, one builder, single lane. The transport is a self-contained
  port with a pre-verified reference arm; the pins are hermetic and
  fixture-driven. No cross-lane coordination.

## Builder Report

### core

### Verification outputs (verbatim)

Full suite (`bundle exec rake test:par`, 8 workers, from the lane worktree):

```
test:par: jobs=8 files=92 tests=1845 scratch=/var/folders/.../t84par-20261124-95850-4nrp9y
worker=0 files=83 shard=231 runs=231 seed=12345 ec=0 ok
worker=1 files=83 shard=231 runs=231 seed=12346 ec=0 ok
worker=2 files=81 shard=231 runs=231 seed=12347 ec=0 ok
worker=3 files=80 shard=231 runs=231 seed=12348 ec=0 ok
worker=4 files=82 shard=231 runs=231 seed=12349 ec=0 ok
worker=5 files=82 shard=230 runs=230 seed=12350 ec=0 ok
worker=6 files=86 shard=230 runs=230 seed=12351 ec=0 ok
worker=7 files=85 shard=230 runs=230 seed=12352 ec=0 ok
COVERAGE_OK runs=1845 enum=1845
PARALLEL_OK runs=1845 assertions=13477 failures=0 errors=0 skips=5 workers=8 wall=39.9s
```

Per-file pins:

```
test/mcp_http_test.rb -n /mcp_streamable/
  13 runs, 72 assertions, 0 failures, 0 errors, 0 skips
test/launcher_smoke_test.rb -n /mcp_streamable/
  3 runs, 38 assertions, 0 failures, 0 errors, 0 skips
test/mcp_test.rb (whole)
  25 runs, 127 assertions, 0 failures, 0 errors, 0 skips
test/schemas_test.rb (whole)
  17 runs, 145 assertions, 0 failures, 0 errors, 0 skips
```

Bench: `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.

Base comparison: base 82eec00 = 1829 runs / 0F / 0E / 5S; delivered arm = 1845 runs / 0F / 0E / 5S (+16 = 13 mcp_http + 3 launcher). Matches the probe's measured count exactly.

### The transport's kept/cut table vs pi's streamable-http.ts

Oracle: `build/pi-oracle-v1.6.0/packages/mcp/src/transports/streamable-http.ts`. Port: `lib/tart/mcp/http.rb` (475 lines, NEW).

| pi (file:line) | tart (lib/tart/mcp/http.rb:line) | kept/cut |
|---|---|---|
| `consumeSseStream` :41-127 — CRLF/LF/lone-CR line ends, `:` comments, data/event fields, event-byte cap | `SseParser` :373-450 (`feed`/`finish`/`consume_lines`/`process_line`/`dispatch`) | KEPT (the byte-cap message `MCP SSE event exceeds N bytes` exact) |
| `McpHttpError` :159-169 | `HttpError` :55-64 (status + body) | KEPT |
| `McpAuthRequiredError` :171-179 "MCP server requires authentication" | `AuthRequiredError` :68-72 | KEPT (www-authenticate header dropped — no OAuth) |
| `McpSessionExpiredError` :181-186 "MCP session expired" | `SessionExpiredError` :75-79 (404 only while holding a session — `check_response` :279) | KEPT |
| `describeHttpFailure` :234-239 — 500-char snippet cap | `describe_http_failure` :255-260 (`ERROR_MESSAGE_BODY_CHARS = 500` :43) | KEPT |
| `start` :275-280 (already-started / closed errors) | `start` :120-128 | KEPT + the I107 seat law (`Async::Task.current?` else `ArgumentError "MCP HTTP start runs on the host reactor (Sync-wrapped scenario or tool task)"` :123-124, same shape as `Stdio#start`) |
| `setProtocolVersion` :281-283 | `set_protocol_version` :114-115 | KEPT |
| `send` :285-323 — one POST, accept `application/json, text/event-stream`, status checked inline, notifications discarded (2xx), `notifications/initialized` opens the GET stream :302, 202/204 → "MCP server accepted request X without a response" :306, JSON body (cap "MCP JSON response exceeds N bytes" :312), SSE reply :318, unsupported type :322 | `send` :138-172 (`apply_headers` :206-214 carries the configured headers + `Mcp-Session-Id` :210 + `MCP-Protocol-Version` :211; the branch order mirrors pi's) | KEPT |
| SSE reply consumed to stream END in a background task (`consumeResponseStream` :440-477) | `consume_response_stream` :295-303 — consumed INLINE until THIS request's answer arrives, then send returns (the connection closes behind it) | DIVERGENT (the ratified answer-then-close cut; stream-ends-first → `MCP response stream failed: stream ended without a response` :301, pi's :472 message) |
| reconnect/backoff/Last-Event-ID resumption (:440-477, :487-513, `StreamCursor`, `isRetryable`, `reconnectDelay`) | absent; itemized in the docblock :43-46; `id`/`retry` SSE fields dropped (SseParser `process_line` comment :441-443) | CUT (itemized) |
| GET stream (`startGetStream` :480-486, `runGetStream` :487-513, `openSseStream` :515-533): opens once after `notifications/initialized`, 405 = quiet stop, non-SSE → `Unsupported MCP GET response content type: <type or "missing">` :531 | `start_get_stream` :305-329 — transient host-reactor task (`@task.async(transient: true)` :313); 405 quiet :316; the non-SSE message exact :323; a drop is NOT reconnected | KEPT minus the reconnect (the cut) |
| `close` :325-348 — abort, best-effort DELETE `AbortSignal.timeout(1_000)` :336, `emitClose` | `close` :174-190 — stop the GET task (`stop_tasks` :454-466, the `Task#stop`/`wait` idiom), the bounded DELETE (`CLOSE_DELETE_TIMEOUT_S = 1` :44), `emit_close` :189 | KEPT |
| `headers`/`buildHeaders` :375-386 (auth-provider token arm :385) | `apply_headers` :206-214 — no token arm | CUT (the OAuth arm; `oauth` fields kept-unchecked) |
| `authorizedFetch`/401-step-up retry :348-373 | absent — a 401 is the named `AuthRequiredError`, no retry | CUT (itemized) |
| fetch injection (`options.fetch` :260-263) | Net::HTTP only (`perform` :196-203, open/read timeouts from `request_timeout_ms`, default the client's 30 000 ms :41) | CUT (no fetch injection) |

`lib/tart/mcp/client.rb` — ONE change, the post-handshake hook at client.rb:301-305:
`transport.set_protocol_version(@protocol_version) if transport.respond_to?(:set_protocol_version)` with the pi `client.ts:242` citation comment (`transport.setProtocolVersion?.(result.protocolVersion)` — verified in the oracle client.ts). Nothing else in the client moved; the diff against base is 6 lines.

### The schema http arm vs pi's config.ts

Oracle: `build/pi-oracle-v1.6.0/packages/mcp/src/config.ts` `validateMcpServerConfig` :114-142, `validateHttpFields` :152-157, `validateStdioFields` :159-167.

`tart/lib/tart/schemas/mcp.rb` per-server order: must-be-an-object → the sse-type rejection (`type == "sse"` → `server "x": legacy SSE transport is not supported; use the streamable HTTP URL`, pi config.ts:126-127, checked before the arm dispatch) → the stdio-field checks args → env → cwd (BYTE-HELD for every entry, the I43 first-failure traversal; the itemized divergence: pi checks fields per arm via `validateStdioFields` :134, tart runs them on every entry so a junk stdio field on an http entry rejects with the stdio string) → the arm dispatch: `http_entry?` (a String `url` with type nil/"http"/"streamable-http", url wins over command — pi :130-131) checks `server "x": url must be an http or https URL` (pi :153) then `server "x": headers must map names to strings` (pi :154); `stdio_entry?` completes the stdio arm; anything else is `server "x" needs either "command" (stdio) or "url" (streamable HTTP)` (pi :141). The dead string `streamable HTTP transport is not supported (stdio only)` is deleted from lib (launcher smoke pin asserts the absence in bin/tart; the schema no longer emits it). `normalize_server` returns `{url:, headers:}` for the http arm, the stdio shape byte-held. `Config.load` / `validate_server!` raise contracts byte-held (`"#{path}: "` prefix, first failure in insertion order).

### The never-raise boot law — seat wiring

- `lib/tart/mcp/config.rb`: NEW `LoadResult` (Struct servers/diagnostics) + `load_with_diagnostics(path = DEFAULT_PATH)` — missing file → `({}, [])`; malformed JSON / unreadable (SystemCallError) / bad root shape → `({}, ["#{path}: …"])`; per-server failure → skip + `"#{path}: <pi's exact string>"`, good servers (both arms) load. `Config.load` and `validate_server!` byte-held.
- Interactive boot (bin/tart ~:433): `mcp = Mcp::Config.load_with_diagnostics(mcp_config_path)`; `mcp_servers = mcp.servers`; diagnostics ride `surface.command_line(d)` at the models.error row seat (bin/tart ~:667).
- Print boot (bin/tart ~:290-292): the lenient load + `mcp.diagnostics.each { |d| warn "tart: #{d}" }` at the models.error warn seat; `mcp_servers: mcp.servers` passed explicitly to build_tools (bin/tart ~:359).
- `build_tools` default kwarg (bin/tart ~:1041): `Mcp::Config.load_with_diagnostics(mcp_config_path).servers` — the lenient loader (the default-kwarg landmine dies; the citation comment records the measured escape). The dead `rescue Mcp::Config::ConfigError` in the body stays (untouched).
- Help sentence (bin/tart ~:164-169): the MCP servers paragraph names both arms + the never-raise law.

Launcher smoke pins (3, all `mcp_streamable`-tokened) prove: exit 0 + the answer + the named stderr line for four config classes (malformed / root shape / per-server / legacy sse); the owner's exact http-entry shape (`prod-mcp-gw`, `type: "http"`) → exit 0 + `tart: mcp server "prod-mcp-gw" failed to connect: MCP HTTP start runs on the host reactor` + no `mcp__` tool on the wire; the boot-seats source shape (3 load seats, both diagnostic rows, the lenient default, the dead string gone).

### Pins added/moved

- NEW `test/mcp_http_test.rb`: 13 test methods, every name carrying `mcp_streamable` — round trip; SSE arm (unrelated event then the answer); session + protocol-version headers on every POST after initialize; unreachable server warn shape; 401/404 taxonomy; header `$VAR` resolution (resolved value rides the request; unresolvable = the named connect failure via `server_tools` AND the `tools_for` warn); GET-stream server-request round trip (ping answered by POST); close's DELETE + the off-reactor seat error; the schema http arm table (ftp url / bad headers / sse / unknown type / url+command+type-stdio / url+command → url wins); the stdio byte-held rows; the never-raising loader over every failure class with good servers loading; first-diagnostic == the raise. Fixture: NEW `test/support/mcp_http_echo_server.rb` (loopback-only TCPServer, free port, `PORT=…/READY` handshake, TERM shutdown, the log file for the header pins, `MCP_HTTP_ECHO_{SSE,GET_STREAM,STATUS,LATE_404}` toggles).
- `test/mcp_test.rb`: the ONE declared move — `test_url_entries_are_rejected_stdio_only` → `test_url_entries_load_as_streamable_http` (url wins over command; asserts `{url:, headers: nil}`). Every other pin byte-held (25 runs, whole file green).
- `test/schemas_test.rb`: the url-rejection table row re-seats to the sse row + the ftp row; the accept table gains the http-arm normalization row.
- `test/launcher_smoke_test.rb`: +3 pins (above).
- Docs: README MCP section rewritten (both transports + the example, the headers/env `$VAR` law, the never-raise law, the named `mcp-boot-reactor` deferral); the bin/tart help sentence; CHANGELOG Unreleased (Added: the transport; Changed: the never-raise law + the named deferral).

### Deviations / notes

- The cuts (itemized in the transport docblock, lib/tart/mcp/http.rb:43-50): OAuth auth provider, reconnect/backoff/Last-Event-ID (both streams), the answer-then-close background SSE consumption, the `id`/`retry` SSE fields, fetch injection. All spec-ratified.
- The stdio-field traversal divergence (a junk stdio field on an http entry rejects with the stdio string where pi ignores it) — spec-mandated, itemized in the schema comment.
- The boot-seat CONNECT deferral: every bare boot warn-and-skips at the NAMED reactor-seat line, both transports; NO Sync/Async wrap anywhere; `lib/tart/core/**` untouched (the `mcp-boot-reactor` follow-up).
- One probe-cosmetics fix: the probe CHANGELOG's duplicated "The the" at the Changed entry — fixed to "The boot-seat reactor deferral".
- Byte-held files verified untouched (`git status --porcelain` lists ONLY the 13 declared paths; `lib/tart/mcp/{stdio,jsonrpc,tool}.rb`, `test/support/mcp_echo_server.rb`, `lib/tart/core/**` absent from the diff).
- Pre-existing, not this lane's: `test/schemas_test.rb:303` emits a Minitest `assert_nil` deprecation warning (an untouched settings row, present at base).
- No commits, no staging, no git write verbs; working tree left dirty. No `t122cache/` present at report time.

STATUS: COMPLETE

## Verdict

### Post-flight (mechanical, judge-run)

`architect verify mcp-streamable-http` 4/4 PASS (frozen sections untouched —
`git diff c5f18e8 HEAD -- architecture/I122-mcp-streamable-http.md` empty until
the evidence append; no builder commits — the lane's `git -C wt log 82eec00..
HEAD` is empty, the dirty 13-path worktree IS the delivery; scratch report
present; in-bounds). `architect evidence` transcribed 95 lines (`d0d9e88`).
Cold gates at the canonical seat `repos/tart @ 82eec00` (base, unmodified):
**4 GREEN / 5 RED — the frozen rehearsal vector reproduced EXACTLY, each new
gate red with its declared discriminating line** (`mcp-http-pins` "No such
file or directory -- test/mcp_http_test.rb"; `mcp-http-e2e` "fixture server
did not boot"; `boot-never-raise` "the raw ConfigError crash is still on
stderr" — the owner's recorded crash, reproduced; `stdio-held` "the declared
re-seat (url entries load as http) is missing"; `scope-docs` "the load seats
moved (2 explicit boots + the lenient build_tools default = 3)"). With the
DELIVERED arm staged at the canonical seat (the I121 discipline — the 13
frozen touch-set paths copied from the lane worktree, uncommitted):
**ALL NINE GREEN** — `MCP_HTTP_PINS_OK transport=13 launcher=3
stdio_held=25+17`, `MCP_HTTP_E2E_OK boot=sync_wrapped_seat tools=2
round_trip=ok` (the sanitized wire names `mcp__prod_mcp_gw__echo/sleep`
asserted), `BOOT_NEVER_RAISE_OK legs=6 classes=5+control crash=absent` (the
owner's exact `prod-mcp-gw`/`type: "http"` entry → exit 0-equivalent named
stderr row, no ConfigError backtrace), `STDIO_HELD_OK
stdio_jsonrpc_tool=byte_identical declared_moves=1 dead_string=absent`,
`SCOPE_DOCS_OK touch_set=13 seats=3+2 must_not=byte_identical docs=2+help
dead_string=absent`, `SUITE_PAR_OK arm=mcp-streamable-http runs=1845`
(0F/0E/5S wall 40 s = base 1829 + 16 pins, a FINDING, never a target),
`WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…` + TOOLS
`af3bf2d7…` — the (D) arm does not disturb the wire; the standing I105-F9
`<cwd>` lane-seat adjudication satisfied at the canonical seat, never
amended), `SEAM_BENCH_SENTINEL`, `ORACLE_PINS_OK`. Differential: the lane is
**byte-identical to the pre-verified probe arm `probe/I122-mcp-streamable-http`
@ `2119a43` on all 13 paths except one declared 2-line CHANGELOG cosmetic
fix** (the probe's duplicated "The the" — judged against the CONTRACT, not
byte-against the probe, and the contract-faithful arm happens to be the
probe's exact shape).

- **Disagreement rulings** — the builder raised **NO PHASE 0 disagreements**
  (the report's deviations section itemizes only spec-ratified cuts, and its
  verification outputs — full suite, per-file pins, bench — show the
  named-API checks the template demands; no AC-conflict was declared).
  Nothing to ACCEPT/REJECT/MODIFY. The five declared deviations are each
  ruled on below as OQ ratifications, not disagreements: the four transport
  cuts + the answer-then-close SSE divergence (OQ-2, spec-ratified, grounded
  in the measured Net::HTTP consume-inside-the-block law), the stdio-field
  traversal divergence (OQ-3, spec-mandated to keep AC3's byte-held letter),
  the boot-seat connect deferral (OQ-4, the (D) scope split, grounded in the
  (A)-is-dead measurement), the ONE declared pin move (OQ-3), and the
  probe-cosmetics CHANGELOG fix (accepted — docs-only, the deviation notes
  carry it).

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze
  (`architect verify` PASS; the evidence commit `d0d9e88` appends Builder
  Report only).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 — the transport connects + serves tools at the boot-shaped seat; the deferral named | `MCP_HTTP_PINS_OK transport=13` + `MCP_HTTP_E2E_OK boot=sync_wrapped_seat tools=2 round_trip=ok` | §2 (the stdio + Streamable HTTP transport promise), §7.3 | **PASS** |
| AC2 — a bad mcp.json NEVER crashes a boot; every class a named skip/warn; good servers load | `BOOT_NEVER_RAISE_OK legs=6 classes=5+control crash=absent` (owner's exact entry included); loader + seat legs in `MCP_HTTP_PINS_OK`; `SCOPE_DOCS_OK seats=3+2` (the lenient default kwarg lands) | §7.4 (print boots), the models.json never-raise law | **PASS** |
| AC3 — stdio byte-held; ONE declared move; the dead string absent | `STDIO_HELD_OK stdio_jsonrpc_tool=byte_identical declared_moves=1 dead_string=absent`; `MCP_HTTP_PINS_OK stdio_held=25+17` | §2, §8 | **PASS** |
| AC4 — the fail-fast contracts byte-held; pi's exact http-arm strings in pi's order | schema/loader legs in `MCP_HTTP_PINS_OK` (13 transport pins incl. the http-arm table); `STDIO_HELD_OK` | §2 | **PASS** |
| AC5 — standing guards hold; deviations itemized | `SUITE_PAR_OK runs=1845`, `WIRE_GOLDEN_OK body+tools+params+session=exact`, `SEAM_BENCH_SENTINEL`, `ORACLE_PINS_OK`, `SCOPE_DOCS_OK touch_set=13`; the cuts itemized in the transport docblock + deviation notes | §5 (deviations itemized, never silent), §8 | **PASS** |

- **OQ rulings (the frozen digest's five, each ACCEPT):**
  - **OQ-1 ACCEPT** — the never-raise composition: `Config.load`/
    `validate_server!` keep their byte-held fail-fast raise contracts (the
    whole `test/mcp_test.rb` 25 green, `test/schemas_test.rb` 17 green), the
    lenient loader + the models.error seats own the never-raise at BOTH
    boots, and the first-diagnostic byte-equality to load's raise is pinned —
    the boundary never raises where it did not.
  - **OQ-2 ACCEPT** — the transport cuts (OAuth, reconnect/backoff/
    Last-Event-ID, answer-then-close SSE consumption, id/retry, fetch
    injection) are itemized in the docblock and the deviation notes; pi's
    kept strings are exact (the 401/404 taxonomy, the 202/204
    accepted-without-a-response, the content-type dispatch, both byte-cap
    messages — all pinned); the answer-then-close divergence is measured
    grounds (Net::HTTP cannot hand a body to a background task), never
    silent.
  - **OQ-3 ACCEPT** — the schema http arm: pi's exact v1.6.0 strings in pi's
    order (the legacy-SSE rejection, url-then-headers, needs-either),
    url-wins-over-command, the ONE declared pin move + the re-seated
    schemas rows, and the byte-held stdio-field traversal whose one itemized
    pi divergence (junk stdio fields on an http entry) is the price of
    AC3's byte-held letter — every existing pin holds byte-exact.
  - **OQ-4 ACCEPT** — the (D) scope split (driver addendum 2 @ `31d7f28`,
    the supervisor-relayed owner ruling): the boot-seat connect deferral
    with the NAMED reactor-seat warn at every bare boot, both transports
    (the launcher pin asserts the owner's exact entry warn-and-skips with
    `MCP HTTP start runs on the host reactor` and no `mcp__` tool on the
    wire); NO Sync/Async wrap anywhere; `lib/tart/core/**` untouched; the
    (A)-is-dead `Core::Loop#run` measurement (instant session exit, empty
    capture, wire-golden ec=2 under an ambient scheduler) is its grounds —
    never a silent gap. The follow-up is NAMED: `mcp-boot-reactor`.
  - **OQ-5 ACCEPT** — the interactive proof shape: the Sync-wrapped
    boot-shaped seat (the eval'd real `build_tools` + the loopback fixture,
    NEVER the production gateway), not the real TUI boot — which the exact
    wire digests prove was never disturbed.
  - The two premise falsifications the digest recorded are RATIFIED as
    grounds: the plan's interactive-connect premise was FALSE (no reactor at
    the `TUI.run` seat — the re-based AC(1) is the driver's addendum 2
    shape, not the plan's original (1)); the print-boot default-kwarg
    landmine was real (a Ruby default-kwarg raise escapes the method's own
    rescue — the lenient default kills it, `SCOPE_DOCS_OK seats=3+2` proves
    the seat). The original AC(5)'s "mcp-print-reactor relationship ruled"
    is satisfied by the (D) ruling + the backlog rename below.

- **Iteration** — **CONTINUE** — the diff is faithful to the frozen
  Specification's intent (the pi-oracle-ported transport with the ratified
  cuts itemized, the never-raise law at both boots with the fail-fast
  boundary byte-held, stdio byte-held with exactly the one declared move),
  all nine gates GREEN at the canonical seat with the delivered arm staged,
  byte-identical to the pre-verified probe arm, and the owner's recorded
  crash is dead by direct measurement — integrate.

- **Plan closure** — this is the provider-swap plan's FINAL entry (3 of 3);
  **the plan CLOSES at this verdict-landed** (verdict recorded, lane
  integrated onto `project/pi-1.6-merge`, NO PUSH). The driver's post-loop
  steps stand: the owner's PR (base `main`, head `project/pi-1.6-merge`), the
  backlog index update (`mcp-print-reactor` renamed/extended to
  `mcp-boot-reactor` — all boots, both transports, the Thread::Queue-safe
  await measurement riding its grounds), the probe teardown
  (`probe/I122-mcp-streamable-http` @ `2119a43` + `tmp/i122/wt` — left
  standing for the driver, NOT torn down here), and the owner's live
  confirmation: their real `~/.tart/mcp.json` booting WITHOUT the crash and
  the named warn row naming `prod-mcp-gw` (the tools arrive one entry later,
  when `mcp-boot-reactor` lands).
