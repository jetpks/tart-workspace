# Spec digest — I122 mcp-streamable-http FROZEN (2026-11-24T09:06Z)

Facts for the judge / the driver / the next spec. No narrative.
(provider-swap plan `notes/plan-20261124T072500Z-provider-swap.md` ENTRY 3 of
3 — the FINAL entry, ordinal 122 — PLUS the driver's plan addendum 2
`31d7f28` ("ENTRY 3 re-baselined — interactive-connect premise FALSE,
(A dead …), (D) scope split ratified, mcp-boot-reactor follow-up named"),
which SUPERSEDES the original ENTRY 3 acceptance-direction items (1) and (5)
as written and the "fold" half of the mcp-print-reactor deferral note; items
(2), (3), (4) and all constraints stand verbatim. The previous digest is
`notes/spec-digest-20261124T082727Z-loop-default-on.md` (I121), whose
conventions are ALL carried forward binding, beneath
`notes/spec-digest-20261124T080640Z-provider-swap.md` (I120) and
`notes/spec-digest-20261123T202854Z-env-templates.md` (I119).)

## The frozen iteration

- Iteration `mcp-streamable-http` (ordinal 122), arch file
  `architecture/I122-mcp-streamable-http.md`. **Freeze SHA (space.yaml):**
  **`c5f18e803e9a58d463075c5590b00793512f9e36`** (the prompt-recording commit
  "I122: dispatched" `c5f18e8`; the sha-recording commit is `fe484f8`). ONE
  lane `core` (repo tart, the frozen 13-path touch set below; base
  `project/pi-1.6-merge` @ `82eec00` = the I121 integrated tip = local;
  integrate lands on `project/pi-1.6-merge`; NO PUSH).
- Operative rehearsal stamp (nine gates cold at the base `repos/tart @
  82eec00`, the rehearsal seat): **`build/rehearse/
  I122-mcp-streamable-http-20261124T020622.189436.md`** = **4 GREEN / 5 RED**
  (a first rehearsal at `…T020506.686180.md` gave the identical vector). GREEN
  exactly on the four standing guards (`suite-par` — `SUITE_PAR_OK
  arm=mcp-streamable-http runs=1829` 0F/0E/5S wall 41 s, count-agnostic, the
  count a FINDING; `wire-golden` — BODY `d7bb1b19…` + TOOLS `af3bf2d7…` +
  params + session EXACT at the canonical seat; `seam-bench` —
  `SEAM_BENCH_SENTINEL`; `oracle-pins`), RED exactly on the five new gates,
  each with the declared discriminating line in the AC prose (`mcp-http-pins`
  "No such file or directory -- test/mcp_http_test.rb"; `mcp-http-e2e`
  "fixture server did not boot"; `boot-never-raise` "the owners exact http
  entry (the recorded crash): the raw ConfigError crash is still on stderr" —
  the owner's recorded crash reproduced cold; `stdio-held` "the declared
  re-seat (url entries load as http) is missing"; `scope-docs` "the load seats
  moved (2 explicit boots + the lenient build_tools default = 3)"). The
  stamp's analyzer lines are the standing advisory-noise class ("no path
  operand (pipeline/stdin search)" / "could not locate a recognizable grep
  invocation" — the I108–I121 lineage); zero BROKEN/EMPTY.
- The delivered-arm pre-verification (the I117–I121 discipline): a REFERENCE
  implementation + the full pin set was built and run this session. Probe
  refs, kept for the judge/driver (LOCAL in the tart object store, never
  pushed): branch **`probe/I122-mcp-streamable-http` @ `2119a43`**, checked
  out at the worktree **`tmp/i122/wt`**. The reference delta vs `82eec00` is
  EXACTLY the 13 touch-set paths. All NINE gates GREEN at the CANONICAL seat
  with the probe staged (`git -C repos/tart checkout --detach 2119a43`, gates
  run, `git -C repos/tart checkout project/pi-1.6-merge` — restored to
  `82eec00` byte-clean, porcelain 0). Measured there: `MCP_HTTP_PINS_OK
  transport=13 launcher=3 stdio_held=25+17`; `MCP_HTTP_E2E_OK
  boot=sync_wrapped_seat tools=2 round_trip=ok`; `BOOT_NEVER_RAISE_OK
  legs=6 classes=5+control crash=absent`; `STDIO_HELD_OK
  stdio_jsonrpc_tool=byte_identical declared_moves=1 dead_string=absent`;
  `SCOPE_DOCS_OK touch_set=13 seats=3+2 must_not=byte_identical docs=2+help
  dead_string=absent`; **`SUITE_PAR_OK arm=mcp-streamable-http runs=1845`**
  (0F/0E/5S wall 39 s = the base's 1829 + the 16 pins: 13 transport + 3
  launcher); **`WIRE_GOLDEN_OK body+tools+params+session=exact`** — the (D)
  arm does not disturb the wire; `SEAM_BENCH_OK`; `ORACLE_PINS_OK`. Tear down
  `tmp/i122/wt` + the probe branch POST-INTEGRATION.

## The contract (one paragraph)

The Streamable HTTP transport ports pi's `packages/mcp/src/transports/
streamable-http.ts` into NEW `lib/tart/mcp/http.rb` (Stdio-compatible
interface + `set_protocol_version`, the pi client.ts:242 optional hook,
called via `respond_to?` — stdio gains nothing): one POST per message,
`Mcp-Session-Id` capture/echo, `MCP-Protocol-Version` after initialize,
pi's exact status taxonomy (401 `AuthRequiredError` / 404-with-session
`SessionExpiredError` / `HttpError` with the 500-char snippet), the 202/204
and JSON/SSE/unsupported content-type dispatch, the consumeSseStream framer
port (CRLF/LF/lone-CR, comments, the event-byte cap), the SSE reply consumed
until the request's answer then close (pi consumes to stream end — the
itemized cut), the no-resumption failure string, the one-shot GET stream
(405 quiet stop, no reconnect — the itemized cut), close's best-effort
DELETE, and the I107 D2 reactor-seat law (the HTTP message shape) — with
OAuth, reconnect/backoff/Last-Event-ID, fetch injection, and id/retry CUT
(itemized, BRIEF §5). `Mcp.server_tools` dispatches by arm (url wins,
pi's createDefaultTransport): `config[:url]` → `Http.new(url:, headers:)`
with the header VALUES resolved by the I119 grammar inside the existing
`rescue ConfigValue::Error → Failure` wall (pi's composed description
`MCP server "<name>" header "<KEY>"`), else `Stdio.new` byte-held (the I73
scrub untouched); `tools_for`'s signature byte-held (flow_test.rb:201). The
schema gains the http arm (pi config.ts's exact strings, the sse/needs-either
rejections, url-wins-over-command) with the stdio-field traversal
args→env→cwd BYTE-HELD for every entry (the one itemized pi divergence: junk
stdio fields on an http entry reject with the stdio string); the dead
port-specific string `streamable HTTP transport is not supported (stdio
only)` is deleted from lib and re-seated in the pins (the ONE declared move:
`test_url_entries_are_rejected_stdio_only` →
`test_url_entries_load_as_streamable_http`; the schemas_test rows re-seated).
The never-raise boot law (the models.json shape): NEW
`Mcp::Config.load_with_diagnostics` (missing file → no servers no
diagnostics; root failures → one named diagnostic; per-server failures → the
server skipped + `"#{path}: <pi's exact string>"`, the good servers both arms
load; FIRST diagnostic byte-equal to `Config.load`'s raise) consumed by BOTH
boots (interactive rows at the models.error row seat; print warns at the
models.error warn seat; `build_tools`' default kwarg becomes the lenient
loader), while `Config.load`/`validate_server!` keep their fail-fast raise
contracts BYTE-HELD. The boot-seat CONNECT is DEFERRED per the ratified (D)
scope split: every bare boot (interactive, print, subagent children)
warn-and-skips at the NAMED reactor-seat line, both transports —
`mcp-print-reactor` is renamed/extended to **`mcp-boot-reactor`** (the named
follow-up entry); NO Sync/Async wrap at the boot (the (A) variant is DEAD by
measurement — Grounds §5), NO touch of `lib/tart/core/**`.

## MATERIAL facts recorded (the judge must know)

- **The plan's interactive-connect premise was FALSE and the spec found it
  cold:** the INTERACTIVE boot has NEVER connected ANY MCP server since
  I107 — `TUI.run`'s block runs with NO reactor (measured headless:
  `Async::Task.current?` = nil, `Fiber.scheduler` = nil; no reactor creation
  in bin/tart/tui.rb/the ratatui gem), so `Stdio#start`'s seat ArgumentError
  (mcp/stdio.rb:79-80) → connect Failure → warn-and-skip at every seat
  (interactive, print, subagent children). I119 §7 recorded print + children;
  the interactive arm was assumed working. The driver's addendum 2 (`31d7f28`)
  re-baselines ENTRY 3 on this measurement.
- **The print-boot crash is a Ruby semantics trap:** `build_tools`' default
  kwarg `mcp_servers: Mcp::Config.load(mcp_config_path)` raises OUTSIDE the
  method's own `rescue Mcp::Config::ConfigError` — a default-kwarg expression
  raises BEFORE the body begins (verified with a 3-line `ruby -e`; measured
  cold: `bin/tart -p` dies with the raw ConfigError backtrace at
  `print_mode:350 ← run:268` for the http AND malformed-JSON classes). The
  plan recorded only the interactive seat (bin/tart:422's bare load). The
  lenient-loader default kills the landmine; the rescue in build_tools' body
  stays (now-catchable).
- **The (A) session-Sync variant is DEAD, measured:** a `Sync` wrap around
  bin/tart's `TUI.run` connects stdio AND the HTTP transport headless
  (list + call round-trip) but breaks the REAL boot — wire-golden at the
  canonical seat with the probe staged: tart completed=false requests=0/1
  boot_settle=30216ms, EMPTY capture, rig ec=2. Root cause traced:
  `Core::Loop#run` (lib/tart/core/loop.rb:111) uses `Async do |root| … end`
  as a BLOCKING run wrapper — under an ambient scheduler Kernel#Async spawns
  a child task and returns immediately → kernel.run falls through → instant
  session exit, zero frames (traced end-to-end). ANY boot-seat fix is kernel
  reactor-management re-seating — the `mcp-boot-reactor` follow-up.
- **The follow-up's free measurement:** `Async::Queue` is a `Thread::Queue`
  delegate — `pop(timeout:)` parks the NATIVE thread and returns nil at the
  deadline with NO scheduler (measured: 0.31 s wall on an empty pop), and
  cross-thread push/pop works — the Client's request/await path is already
  scheduler-free-safe; a future MCP-private-reactor-thread shape needs only
  the transport-task homing + close/dispatch marshalling. This rides the
  `mcp-boot-reactor` grounds (the addendum's own words).
- **Net::HTTP streaming law (measured):** a response body must be consumed
  INSIDE the `http.request` block — `read_body` after the block raises
  "read_body called twice". The transport consumes the SSE reply until the
  request's answer arrives, then the block returns and the connection closes
  (pi consumes to stream end in a background task — the itemized cut;
  request/response workloads unaffected).
- **The schema composition preserves every existing pin:** the frozen
  per-server order is must-be-an-object → sse-rejection → args → env → cwd
  (every entry, byte-held) → the arm dispatch (http: url then headers,
  pi's order/strings; stdio: complete; else needs-either). The one pin that
  changed class: `{"cwd" => 3}` (no command, no url) keeps the cwd string
  (today's byte) — under a pi-exact per-arm shape it would have become
  needs-either; the byte-held traversal was chosen to keep AC3's letter.
- **Wire names sanitize:** a server named `prod-mcp-gw` yields
  `mcp__prod_mcp_gw__<tool>` (the I45 sanitize law — the e2e gate asserts the
  sanitized names; the first draft asserted the raw ones and failed).
- **The MCP env/headers law composes:** stdio `env` VALUES and HTTP `headers`
  VALUES resolve at connect with pi's descriptions (`MCP server "<name>" env
  "<KEY>"` / `MCP server "<name>" header "<KEY>"`); an unresolvable value is
  THAT server's connect failure on the existing warn surface (the round-trip
  pins read the fixture's request log to prove the resolved value rides the
  request).
- The fixture `test/support/mcp_http_echo_server.rb` is loopback-only
  (127.0.0.1 + a free port, PORT/READY handshake on stdout, TERM shutdown
  via `exit!` in the trap — a `listener.kill` in the trap wedges; do not
  `close_write` its stdin at boot), with on-demand SSE replies, GET-stream
  pings, 401/404 injection, and a request log for the header pins. The
  stdio fixture `mcp_echo_server.rb` is byte-held.
- The suite count is a FINDING: 1829 at the base (rehearsal, twice) / 1845 at
  the probe arm (+16 pins: 13 `mcp_streamable` transport pins in the NEW
  test/mcp_http_test.rb + 3 `mcp_streamable` launcher pins). suite-par is
  count-agnostic by construction.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT. The
  socket is load-bearing for EVERY `git commit` in `repos/tart` and its
  worktrees (`commit.gpgsign=true` + `gpg.format=ssh`). `git -c
  commit.gpgsign=ssh commit` is a BAD-BOOLEAN error (struck again this
  session) — commit plainly with the socket exported.
- CLI sequence (exact): `architect new mcp-streamable-http` (scaffold) →
  `architect section mcp-streamable-http grounds --from tmp/i122/grounds.md`
  (`4a63b47`) → `… specification --from tmp/i122/SPEC-head.md` (`fdf3a0e`;
  the ```lanes fence with `  touch:` at TWO spaces and items at FOUR parsed
  clean) → `… acceptance-criteria --from tmp/i122/AC-full.md` (`c8c3af6`) →
  `… prompt --from tmp/i122/prompt-record.md` (REPLACE — the `### core` +
  body form; commit `c5f18e8`, the freeze SHA) → `architect rehearse
  mcp-streamable-http --color never` ×2 (`…T020506.686180.md`, then the
  operative `…T020622.189436.md`; identical vectors) → `architect freeze
  mcp-streamable-http` (sha-recording `fe484f8`). The recorded `### core`
  subsection re-extracted and byte-compared against the scratch: IDENTICAL
  (rstrip-equal; the extraction boundary is the `"## Builder Report"`
  heading).
- The canonical-seat re-prove recipe (used for every probe-arm gate): `git
  -C repos/tart checkout --detach 2119a43` → run the nine
  `tmp/i122/gates122/*.cmd` bodies with `sh` FROM `repos/tart` (run them
  from the scratch dir — `sh /path/to/<id>.cmd` — do NOT copy the .cmd
  files into the repo tree or scope-docs flags them as delta) → `git -C
  repos/tart checkout project/pi-1.6-merge` (byte-exact; the gates' scratch
  `tmp/t122-wire`/`t122cache` cleaned).
- The nine gate bodies live at `tmp/i122/gates122/<id>.cmd` (sh -n clean;
  each cold-verified at BOTH arms): `mcp-http-pins`, `mcp-http-e2e`,
  `boot-never-raise`, `stdio-held`, `scope-docs`, `suite-par`, `wire-golden`,
  `seam-bench`, `oracle-pins`. The fence was assembled by
  `tmp/i122/build-ac-fence.rb` (ROUND_TRIP_OK gates=9 sha256=ae887040858f57a1)
  from the `.cmd` files; the four standing guards were extracted from the
  I121 arch file's fence with the era swaps only (`t121cache`→`t122cache`,
  `T121_CACHE`→`T122_CACHE`, `tmp/t121-wire`→`tmp/t122-wire`,
  `/tmp/t121{tm,sg}.XXXXXX`→`/tmp/t122{tm,sg}.XXXXXX`) + the arm-label swap
  (`arm=loop-default-on`→`arm=mcp-streamable-http`).
- The tart suite prefix: unchanged from I119–I121 (`P=`/`U=` scrubs + `env
  $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`; cache `t122cache/`, era-swapped, disposable —
  deleted from the canonical seat after the rehearsal). Single-file legs:
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Ilib -Itest test/<f>.rb -n /mcp_streamable/` (floors: mcp_http ≥ 13 /
  launcher ≥ 3; the full mcp_test ≥ 25 / schemas_test ≥ 17).
- The boot-never-raise gate discriminates WITHOUT a live LLM: the staged
  `TART_API_BASE` is a closed loopback port, so the run's LLM request fails
  AFTER the boot — the discriminator is the stderr SHAPE (the raw
  `Tart::Mcp::Config::ConfigError` backtrace = the recorded crash; the named
  warn row = the law). Exit codes are 1 in both arms at that leg — the
  stderr lines are the proof, never the exit code.
- The mcp-http-e2e gate: the I121 footer-window idiom (`require "tart"` +
  `eval(File.read("bin/tart").sub(/^Tart::Executable\.run\(ARGV\)\n\z/, ""),
  TOPLEVEL_BINDING, "bin/tart")`) then the REAL
  `Tart::Executable.build_tools` inside ONE `Sync do TUI.run(headless: true)
  …` block with the staged `TART_MCP_CONFIG` + the fixture server — the
  boot-shaped reactor seat (AC1's re-based proof, per addendum 2).

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart — the frozen 13-path set):
  `lib/tart/mcp/http.rb` (NEW), `lib/tart/mcp.rb` (the dispatch + header
  resolution + the require), `lib/tart/mcp/client.rb` (ONE line + comment:
  the set_protocol_version hook), `lib/tart/mcp/config.rb`
  (load_with_diagnostics + the http normalize + the docblock),
  `lib/tart/schemas/mcp.rb` (the http arm), `bin/tart` (the two lenient
  seats + the rows/warn seats + the default kwarg + the help sentence),
  `test/mcp_http_test.rb` (NEW, 13 pins), `test/support/
  mcp_http_echo_server.rb` (NEW), `test/mcp_test.rb` (the ONE declared
  move), `test/schemas_test.rb` (the re-seated rows + the accept row),
  `test/launcher_smoke_test.rb` (+3), `README.md`, `CHANGELOG.md`.
- Discovered seams (read, not touched): `lib/tart/core/loop.rb:105-120` —
  the kernel's OWN `Async do |root|` blocking-run wrapper (the reactor the
  transports could one day ride, and the reason the boot Sync is dead);
  `Async::Queue` = `Thread::Queue` delegate (pop(timeout:) parks the native
  thread, scheduler-free — the follow-up's key fact); Net::HTTP's
  consume-inside-the-block law; the I107 D2 seat law as the deferral's
  observable; bin/tart's two models.error seats (:286 print warn, :650
  interactive row) — the MCP diagnostics mirror them exactly.
- Untouched: repos/pi, build/pi-oracle-v1.6.0, repos/fast-llm, the fork
  repo, the standing branch, every remote ref, every space file (incl. the
  owner's real `~/.tart/mcp.json` — never read, never modified; every gate
  stages its own configs). NOTHING was pushed this session.

## House conventions the next spec must honor (deltas; the I121 list carries)

- The pre-verify-the-delivered-arm discipline stays BINDING — this session it
  killed a supervisor-recommended design BEFORE freeze (the (A) Sync wrap:
  headless-green, wire-golden-RED at the canonical seat with the probe
  staged; the ruling changed on the measurement). The rig's real-TUI boot is
  the only trustworthy measurement for anything touching the session's
  concurrency shape — headless TUI.run is NOT representative.
- Scope rulings at spec time go through the supervisor verbatim (measure
  first, present options + recommendation, freeze the ruling in the plan
  addendum + the arch file; never improvise). A `HOLD` reply means: keep the
  probe warm, keep cold-measuring decision-independent facts, park on a
  second timeout — the ruling arrived and re-based the ACs (addendum 2).
- Gates: authoring unchanged (separate `.cmd` bodies, `sh -n`, cold at BOTH
  arms, fence by script with round-trip proof; the every-line 4-space indent
  + the exact `"  expect:\n"` split; run the bodies from the scratch dir,
  never copied into the repo tree — scope-docs sees untracked files). The
  era-swap recipe: `t12N`→`t12(N+1)` everywhere + the arm-label swap. The
  count stays a FINDING; every name-filtered leg asserts runs > 0 with a
  FLOOR; one stable token per iteration (`mcp_streamable`).
- The I121 apostrophe hazard held (no shell-quote breaks this session);
  new hazards recorded: the default-kwarg-raise-escapes-rescue law; Net::HTTP
  consume-inside-the-block; the sanitized `mcp__<server with dashes>` wire
  names; the fixture's `exit!`-in-trap shutdown.
- The next spec's integrate lands on `project/pi-1.6-merge` (unchanged).
  This was the plan's FINAL entry — the next spec belongs to a NEW owner
  plan.

## Decisions taken (one-line reasons)

- D-never-raise-seat: the fail-fast raise contract stays on
  `Config.load`/`validate_server!` (byte-held, OQ-3) and the never-raise
  lives ONLY at the boot seats via the lenient loader — a boundary never
  raises where it did not; the models.json law's exact shape.
- D-default-kwarg: `build_tools`' default becomes the lenient loader — a
  Ruby default-kwarg raise escapes the method's own rescue (measured), so a
  raising default is a permanent print-boot landmine.
- D-byte-held-traversal: the stdio-field checks (args/env/cwd) run for
  EVERY entry in the frozen order — every existing pin holds byte-exact
  (AC3's letter) at the cost of one itemized pi divergence (pi checks fields
  per arm).
- D-url-wins: a String `url` with an http-family type is the http arm, url
  winning over command (pi config.ts:107-118); `type: "sse"` and unknown
  `type` values are pi's exact rejections.
- D-inline-sse: the SSE reply is consumed inside send until the request's
  answer, then the connection closes — Net::HTTP cannot hand a response
  body to a background task (consume-inside-the-block law, measured); the
  trailing-events cut is itemized.
- D-no-get-reconnect: the GET stream opens once (405 quiet stop) and is not
  reconnected — the reconnect/backoff/Last-Event-ID machinery is the
  itemized cut; a broken response stream fails its request with pi's
  no-resumption string.
- D-no-oauth: plain configured headers; a 401 is the named
  AuthRequiredError — tart has no /login; `oauth` fields kept-unchecked.
- D-(D)-scope-split: the ratified ruling — transport + never-raise here,
  boot-seat connect deferred as `mcp-boot-reactor` (the (A) kill is the
  grounds; the Thread::Queue-safe await measurement rides the follow-up).
- D-e2e-shape: AC(1)'s proof is the Sync-wrapped boot-shaped seat (the
  eval'd real build_tools + the fixture server), per addendum 2 — the real
  TUI boot is the wire-golden domain and must never gain an ambient
  scheduler.
- D-pin-move: exactly ONE declared move (the url pin) + the re-seated
  schemas_test rows; everything else byte-held (AC3).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the never-raise composition (the fail-fast raise
   contracts byte-held; the lenient loader + the models.json seats; the
   first-diagnostic byte-equality).
2. OQ-2 (frozen): ratify the transport cuts (OAuth, reconnect/resumption,
   answer-then-close SSE consumption, id/retry) — itemized, pi's kept
   strings exact.
3. OQ-3 (frozen): ratify the schema http arm (the byte-held stdio-field
   traversal + its one itemized pi divergence; the sse/unknown-type
   rejections; url-wins; the one declared pin move).
4. OQ-4 (frozen): ratify the scope split (addendum 2, `31d7f28`) — the
   boot-seat connect DEFERRAL with the named reactor-seat warn at every
   bare boot, `mcp-boot-reactor` the named follow-up, the (A)-is-dead
   measurement its grounds.
5. OQ-5 (frozen): ratify the interactive proof shape (the Sync-wrapped
   boot-shaped seat, not the real TUI boot).
6. Watch: the lane-seat wire-golden BODY red is the recorded `<cwd>` class —
   the judge re-proves at the canonical seat (the probe read BODY
   `d7bb1b19…` at `repos/tart`).
7. Watch: judge the lane against the CONTRACT, not byte-against the probe
   (`probe/I122-mcp-streamable-http` @ `2119a43` is one valid shape; the
   reference delta is `git diff 82eec00 2119a43`).
8. Watch: the boot-never-raise gate's legs exit 1 in BOTH arms (the closed
   LLM port is the point) — the stderr shape is the discriminator, never
   the exit code.
9. Watch: the mcp-http-e2e gate spawns a REAL fixture subprocess on
   loopback — a transient cold failure re-runs cold before adjudicating
   (the standing practice).
10. Backlog candidates for the driver's index update at verdict-landed (NOT
    lane work): **`mcp-boot-reactor`** (RENAMED/EXTENDED from
    `mcp-print-reactor` — all boots, both transports, one seat fix; the
    Thread::Queue-safe await measurement rides its grounds); the I121 list
    stands (the stale I70-era subagents README sentence,
    `model-change-recording`, the listing's boot-facts fallback residual).
11. For the DRIVER (post-integration, owner-paced): the owner's live
    confirmation is their real `~/.tart/mcp.json` booting WITHOUT the crash
    and the named warn row naming `prod-mcp-gw` (the tools arrive one entry
    later, when `mcp-boot-reactor` lands); the one-lane revert is the
    lenient loader reading the same file — the crash class cannot return
    (the seats own the never-raise).

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`tmp/i122/prompt-core.md`**
  (564 lines, 34,468 bytes; built by `tmp/i122/build-prompt.rb`): the lane
  header composed fresh (the one-lane intro + base + the do-not-touch
  rulings incl. the (A)-kill and the deferral), the dispatch.md
  "Lane-prompt template" operating rules VERBATIM
  (`tmp/i122/phase-rules.md` — a byte-identical copy of I119/I120/I121's
  extraction, diff-verified; inserted by concatenation, never
  interpolated), the scratch report path
  `build/I122-mcp-streamable-http-core/report.md`, the ground rules (guard
  law), the frozen 13-path may-touch list, the must-not list, the measured
  spec-time facts (probe 1845, base 1829, the five base REDs, the `<cwd>`
  seat class), the ten hazards, the exact verification commands, + the
  frozen Specification extracted from the arch file verbatim (headings
  downshifted one level; the ```lanes fence included). The record form
  `### core` + body at `tmp/i122/prompt-record.md` was recorded via
  `architect section mcp-streamable-http prompt --from
  tmp/i122/prompt-record.md` (REPLACE; commit `c5f18e8`, the freeze SHA).
  The recorded `### core` subsection re-extracted and byte-compared against
  the scratch: IDENTICAL (rstrip-equal; the extraction boundary is the
  `"## Builder Report"` heading).
- Section scratch sources: `tmp/i122/grounds.md`,
  `tmp/i122/SPEC-head.md` (Specification + the ```lanes fence),
  `tmp/i122/AC-prose.md` + the nine gate bodies at `tmp/i122/gates122/*.cmd`
  (cold-verified at the base — 4G/5R — and at the probe arm — 9G at the
  canonical seat) → assembled into the ```gates fence by
  `tmp/i122/build-ac-fence.rb` (ROUND_TRIP_OK gates=9) →
  `tmp/i122/AC-full.md`.
- Post-landing: the driver provisions (no `--base` needed — the integration
  branch IS the checked-out branch at `82eec00`), copies the prompt to
  `build/I122-mcp-streamable-http-core/prompt.md`, dispatches lane `core`
  as a TART SUBAGENT (effort HIGH) into
  `build/I122-mcp-streamable-http-core/wt`, judges + merges `--into
  project/pi-1.6-merge`. The judge may diff the lane against the probe
  `probe/I122-mcp-streamable-http` @ `2119a43` (LOCAL, at `tmp/i122/wt`) —
  the pre-verified arm; tear the worktree + the probe branch down
  post-integration. THE PLAN IS CLOSED AT THIS ENTRY (3 of 3): the
  owner's PR landing (base `main`, head `project/pi-1.6-merge`) and the
  backlog index update (`mcp-boot-reactor`) are the driver's post-loop
  steps.
