# I123: pr34-review-fixes

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Standing frame (facts, cited)

- The iteration lands the owner's three PR-#34 review items on `project/pi-1.6-merge` @ `2c1b60c` (= local = origin, the PR head incl. the I119 fixup; verified `git status -sb` clean this session): (1) the MCP Streamable HTTP transport's very long methods want an idiomatic-Ruby refactor; (2) the transport's `Net::HTTP` is the app-stack outlier — the app's wire is async-http (`repos/fast-llm/gems/completions/*.gemspec`: "async-http as the only runtime"; `lib/tart/models/listing.rb:85-115` the in-repo house pattern; `lib/tart/mcp/http.rb` the outlier); (3) the `architect_compact` port is missing the workflow's 6576da6 update — the context-size self-guard (plan ENTRY 1, items verified cold 2026-11-24).
- **BRIEF §8** (exact parity) governs both lanes; **BRIEF §5** governs any itemized deviation. The HTTP-client swap is runtime mechanics (the I107 fiber-migration class), NOT a behavioral deviation: every pi-carried failure message stays byte-carried.
- Prior art: I122 `mcp-streamable-http` (the transport being reworked; digest `notes/spec-digest-20261124T090656Z-mcp-streamable-http.md` — the conventions, gate names, the itemized-cut list); I95 `loop-parity` + I121 `loop-default-on` (the cadence surfaces; digest `notes/spec-digest-20261124T082727Z-loop-default-on.md`). The I107 T6/D2 reactor-seat law (the GET-stream reader is a host-reactor task; off-reactor `start` fails with the named seat error) is pinned by `test_mcp_streamable_http_close_sends_the_delete_and_off_reactor_is_the_named_seat_error` and must not regress.
- **Oracle** `repos/pi-extensions/architect-loop.ts` @ `6576da6` (branch `project/compact-threshold`, local = origin; read this session): constants :456-458 (`COMPACT_FLOOR_TOKENS = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`), `compactionThreshold` :463 (`Math.max(floor, Math.floor(0.15 * window))`), `shouldCompact` :470 (strictly over; null tokens never), the tool-execute guard + all three skip texts :749-781, the updated tool description :728-736, the architect_loop tool sentence :684-687, the playbook `Compaction:` paragraph :561, and the **session_compact re-send hook** :635-644. The commit is titled "context-size threshold **+ playbook re-send after every compaction**" — both halves are one update.
- **fast-llm FROZEN** (locked in Gemfile.lock; async-http 0.105.0 already locked — verified `grep async-http Gemfile.lock`; no Gemfile change, no new gems).

## §1 The supervisor ruling (B) — the re-send is IN scope (frozen)

- **Measured before asking:** ENTRY 1's mandated wording carry (the tool description :725-736, the playbook paragraph :561) references the re-send verbatim ("the playbook is re-sent into the session after any compaction" / "it is re-sent into the session after every compaction") — carrying the wording without the machinery would make tart's tool describe behavior it does not have.
- **Measured feasibility (no new seams):** the loop already emits `:compaction` on every compaction (`lib/tart/agent/loop.rb:699`, `emit(type: :compaction, reason:, tokens_before:, summary:, entries:)`); `Hooks#on` normalizes symbol/String channels onto one table (`lib/tart/hooks.rb:54-56`); `Hooks#send_next_turn(custom_type:, content:, display: false)` is pi's `sendMessage({triggerTurn: false})` analog — the proven I47 seam (`lib/tart/subagents/supervisor.rb:610-615` uses it identically). The re-send is ~8 lines inside `ArchitectLoop.register` — already in the cadence touch set; `agent/loop.rb` needs NO scheduling change for it.
- **The ruling (recorded verbatim in essence):** (B) — the full 6576da6 port. Grounds: the ENTRY's letter mandates the wording carry and both texts reference the re-send; the owner's item 3 is the 9.9.3 changelog update, which itself names the re-send ("every compaction re-sends the driver playbook into the session (pi's own auto-compactions included)"); the parity program ports the oracle commit whole; the threshold makes the live path the loop's OWN auto-compaction (no customInstructions) — without the re-send that compaction strips the playbook mid-drive. Binding specifics: the re-send rides ONLY the measured seams (`hooks.on(:compaction)` → `send_next_turn`, custom_type `"architect-driver-playbook"`, display false); `agent/loop.rb` stays untouched EXCEPT the usage/context-window read-accessor; `lib/tart/tools/architect_loop.rb` (the tool description sentence, :32 old wording, pinned at `test/architect_loop_test.rb:637`) JOINS the cadence touch set; the tests include the oracle's re-send leg.

## §2 The transport seams (measured at `2c1b60c` this session)

- `lib/tart/mcp/http.rb` (475 lines): `send` :138 (33 raw / **29 code** lines), `close` :172, `start_get_stream` :308 (24 raw / 21 code), `consume_sse` :338 (21 code), the SSE line-parser inner class :368-460 (`process_line` 19 code, `consume_lines` 20 code). Repo method-length norm measured over 1674 defs in `lib/tart/**/*.rb`: median 7, p90 22 (raw), p95 31. The frozen cap (AC transport): **no def over 20 CODE lines** (blank/full-line comments excluded; def line through matching end) — RED at base (send=29, consume_sse=21, start_get_stream=21), the reference delivered arm measures max 18.
- **The wire shape today:** one `Net::HTTP` connection per POST (`perform` opens `Net::HTTP.new` per attempt — a per-POST connection), `open_timeout`/`read_timeout` = the request timeout per read (NO whole-attempt cap — pi itself bounds the fetch by the client's request deadline via the entry sendController signal: `packages/mcp/src/client.ts:441,555-558`; the whole-attempt `with_timeout` is the pi-faithful semantics, the Net::HTTP per-read was the port's mechanical approximation). The client-level 30 s deadline (`await_response`'s `Async::Queue.pop(timeout:)`, Thread::Queue — parks the native thread, scheduler-free) sits AFTER `send` returns today.
- **The async-http API (verified against the locked 0.105.0 this session):** `Async::HTTP::Client#post/get/delete` come from `Protocol::HTTP::Methods` (`client.post(path, headers:, body:)` → `Request["POST", …]`; a String body wraps as `Body::Buffered` with content-length — the fixture's `conn.read(content-length)` parse holds); `response.body.read` returns the next chunk or nil (`Protocol::HTTP::Body::Readable#read :88`), `#each` drains + closes, `#finish` buffers + closes, `#discard` drains without reuse; `Async::Task#with_timeout(duration)` (`async-2.46.0 task.rb:153`) delegates to `Fiber.scheduler.with_timeout` and raises the timeout family through `.wait`.
- **The house laws that bind the conversion** (listing.rb, verified): the **body-release/pool law** — ALWAYS release the response body before `client.close` (an unread body leaves the connection a busy pool resource and `close` blocks in the async-pool `wait_until_free` — `async-http client.rb:104-110`); one-off `Async do … end.wait` works ON and OFF the host reactor alike (inside a reactor it nests as a child task — the transport's `send`/`close` keep working from any seat, exactly as today); **no blocking HTTP on a reactor fiber** (Net::HTTP blocks the whole reactor thread — the actual defect the conversion fixes).
- **Behavior that must byte-hold:** the pi-carried failure taxonomy (401 `AuthRequiredError` "MCP server requires authentication" / 404-with-session `SessionExpiredError` "MCP session expired" / `HttpError` "MCP HTTP request failed with status N: <500-char snippet>" / "MCP server accepted request <method> without a response" / "Unsupported MCP response content type: <type>" / "MCP response stream failed: stream ended without a response" / the SSE cap strings), `Mcp-Session-Id` capture/echo, `MCP-Protocol-Version` after initialize, the 202/204 + JSON/SSE dispatch, the answer-then-close SSE consumption, the one-shot GET stream (405 quiet stop, no reconnect), close's best-effort DELETE, the I107 seat error byte-for-byte.
- The hermetic rig: `test/support/mcp_http_echo_server.rb` (loopback 127.0.0.1 + free port, PORT/READY handshake, `exit!` in the TERM trap — a `listener.kill` in the trap wedges; do not `close_write` its stdin at boot), `test/mcp_http_test.rb` (13 pins), `test/mcp_test.rb` (25 launcher pins — the transport surface it exercises does NOT move: the probe did not touch it).
- Two NEW fixture toggles (transport-owned, test-side server): `MCP_HTTP_ECHO_GET_STALL` (GET opens a stream and sends nothing) and `MCP_HTTP_ECHO_SLOW_SSE` (the SSE answer arrives 2 s after an immediate notification) — the two new bounded-wire regression pins pass at BOTH arms (verified cold: 2 runs clean at base with the test-side files staged, and at the probe arm).

## §3 The cadence seams (measured at `2c1b60c` this session)

- `lib/tart/tools/architect_compact.rb` (the I95 port): schedules on EVERY driving call — no guard. `driving = !@driver.driver_playbook_text.nil?`; the `respond_to?(:request_manual_compaction)` guard (the ctx.compact analog) already exists and is the "older pi build" seam shape.
- **The usage seam (I29/I31, no new machinery):** `Compaction.estimate_context_tokens(messages, tools:)` (`lib/tart/compaction.rb:181`) returns `{tokens:, usage_tokens:, trailing_tokens:, last_usage_index:}` — the loop's real estimate; `Agent::Loop#resolved_context_window` (`lib/tart/agent/loop.rb:635`, private: explicit kwarg → `<IDENTITY>_CONTEXT_WINDOW` env → `chat.model.context_window` → nil) is the window. **The accessor is MISSING** — the ONE sanctioned `agent/loop.rb` addition: a public `context_usage` returning nil (window unresolvable = unmeasurable) or `{tokens:, context_window:, percent:}`.
- The oracle's three skip texts (:753-775), byte-carried with en-US comma-grouped numbers (pi `toLocaleString("en-US")`; a ~10-char Ruby helper): (1) unmeasurable usage object; (2) measured window, nil tokens (threshold named); (3) under threshold (tokens, percent-or-"?", window, threshold). The oracle's `usage.percent ?? "?"` placeholder carried.
- **The live-leg collision (measured, the declared pin move):** `test_live_compaction_after_first_child_launch_carries_the_playbook` drives a REAL `Agent::Loop` whose toy context is ~15 tokens — under the 150k floor NO real compaction can fire through the guard on that harness (the floor is never under 150k). The live leg re-seats to the skip outcome (the new behavior's live proof: skip text back to the driver as the k3 tool result, NO summarization request, the original prompt intact through the completion wake), staged via the additive `build_live_harness(context_window:)` kwarg (default nil = the I95 legs' unresolvable-window shape, byte-unchanged). The playbook-carry chain keeps its coverage: `test_pending_manual_compaction_replaces_and_drains_first_at_the_post_run_point` (real loop, custom instructions through the post-run drain), `test_compact_threads_custom_instructions_through_the_seam` (pi's exact carry bytes), and the NEW over-threshold tool leg. Discrimination preserved — improved: the re-seated leg discriminates the guard live (RED at base: the renamed test does not exist).
- The description-pin re-seat: `test/architect_loop_test.rb:637` asserts the OLD architect_loop tool sentence ("call architect_compact only after a child launch…"); the 6576da6 sentence ("call architect_compact after each child launch, never before the first (the tool self-guards on context size)") replaces it — the declared move; the `:477` ("call the architect_compact tool after every child launch") and `:479` (port note) playbook pins hold through the reword (verified: the new paragraph contains both).

## §4 The delivered arm (pre-verified this session; LOCAL, never pushed)

- **Probe branch `probe/I123-pr34-review-fixes` @ `e8f3ac3`** at the worktree `tmp/i123/wt` (the space's gitignored tmp/). The reference delta vs `2c1b60c` is INSIDE the frozen 9-path touch set — 8 of the 9 (transport 3 of 4 + cadence 5; `test/mcp_test.rb` needed no change, the launcher surface it exercises does not move, per §2); the probe branch is COMMITTED, so the worktree porcelain is clean (re-measured at the relaunch: `git diff --name-only 2c1b60c probe/I123-pr34-review-fixes` = 8 paths, `git status --porcelain` = empty).
- **All NINE gates GREEN at the CANONICAL seat with the probe staged** (`git checkout --detach e8f3ac3`, gates run from the scratch dir, `git checkout project/pi-1.6-merge` — restored byte-clean, porcelain 0). Measured there: `TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback`; `TRANSPORT_DECOMP_OK cap=20_code_lines` (methods 33 → 43, max code-length 29 → 18); `CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage`; `CADENCE_LIVE_SKIP_OK leg=1`; `SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin`; **`SUITE_PAR_OK arm=pr34-review-fixes runs=1856`** (0F/0E/5S = the base 1845 + the 11 new pins: 2 transport + 9 cadence); `WIRE_GOLDEN_OK body+tools+params+session=exact`; `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`.
- **Base rehearsal vector (cold, the rehearsal seat): 4 GREEN / 5 RED** — GREEN exactly on the four standing guards (`SUITE_PAR_OK runs=1845` — the branch-tip count; wire-golden; seam-bench; oracle-pins), RED exactly on the five new gates, each with the declared discriminator in the AC prose (`transport-async-wire` "Net::HTTP still referenced under lib/tart/mcp/"; `transport-decomp` "the structure comment does not name the async-http stack"; `cadence-guard` "the threshold unit legs: runs=0 want >= 2"; `cadence-live-skip` "the re-seated live leg is missing"; `scope-docs` "the usage accessor marker is missing").
- The 13 I122 transport pins passed against the async-http reference on the FIRST cold run (no fixture flake), and the two new bounded-wire pins passed at BOTH arms.
- **Relaunch re-verification (2026-11-24; the predecessor spec session died on provider-infrastructure failure — 402 credits — after the ACs commit, before prompt-recording/rehearsal/freeze):** the five new gates re-run cold at the probe-worktree seat, all GREEN (`TRANSPORT_DECOMP_OK methods=43 max_code_lines=18`, `CADENCE_GUARD_OK`, `CADENCE_LIVE_SKIP_OK leg=1`, `SCOPE_DOCS_OK`, `TRANSPORT_ASYNC_WIRE_OK pins=15_unweakened+25_launcher`), and `SUITE_PAR_OK arm=pr34-review-fixes runs=1856` (0F/0E/5S, wall 43 s) — every number matches the predecessor's committed record. The frozen sections are otherwise byte-identical to the ACs commit `3020a8e` apart from this §4 correction (the 8-of-9 reference-delta record, above).

## §5 Deliberately excluded (do not build)

- The two OUT-OF-SCOPE `Net::HTTP` sites: `lib/tart/session_sink.rb` (the I74 one-shot-POST precedent) and `lib/tart/tools/support/exa_client.rb` — the owner's feedback names the MCP transport; converting them is a possible follow-up, NOT this iteration (plan standing context).
- The I122 itemized transport cuts stay cut: OAuth, reconnect/backoff/Last-Event-ID resumption, fetch injection (now async-http), id/retry SSE fields. NO persistent pooled client (one client per attempt = today's per-POST connection, byte-parity; pooling would be a behavior change nobody asked for).
- The `mcp-boot-reactor` follow-up stands (I122 backlog): the boot-seat connect deferral is untouched — the transport conversion must not re-seat any boot behavior.
- No README/CHANGELOG requirement this iteration (the plan's touch sets name none — unlike I121/I122, docs are out of the frozen contract).
- No changes to the print boot, the settings ladder, the `.tart/agents` generator, the flipper, or any space file.

## Open questions for the judge

1. **OQ-1:** ratify the supervisor ruling (B) — the full 6576da6 port (threshold + re-send + both tool-description updates) as the cadence lane's contract, with the re-send riding ONLY the measured seams (`hooks.on(:compaction)` → `send_next_turn`).
2. **OQ-2:** ratify the frozen method cap (≤ 20 code lines per def in `lib/tart/mcp/http.rb`) as the owner's "very long methods" letter — base max 29, reference max 18, repo norm p90 = 22 raw.
3. **OQ-3:** ratify the two declared pin moves (the live leg's re-seat to the skip outcome; the architect_loop description pin's re-seat to the 6576da6 sentence) with the coverage argument (§3).
4. **OQ-4:** ratify the timeout-semantics mechanics: POST/DELETE become whole-attempt `with_timeout` (pi-faithful: pi bounds the fetch by the client deadline); stream/GET reads become per-chunk inactivity-bounded (Net::HTTP read_timeout semantics preserved); the two new both-arms pins are the proof, and the error CLASS for a timeout/hung server may change (the pi-carried messages do not).
5. **OQ-5:** ratify the cadence lane's `agent/loop.rb` delta as EXACTLY the public `context_usage` read-accessor (no scheduling changes, no new emissions — the `:compaction` emission at :699 predates this iteration).
6. Watch: judge the lanes against the CONTRACT, not byte-against the probe (`probe/I123-pr34-review-fixes` @ `e8f3ac3` is one valid shape; the reference delta is `git diff 2c1b60c e8f3ac3`, LOCAL, at `tmp/i123/wt`).
7. Watch: the cadence-live-skip gate spawns REAL `bin/tart -p` children — a transient cold failure re-runs cold before adjudicating (the standing practice).

## Specification

## Objective

Land the owner's three PR-#34 review fixes as one iteration on `project/pi-1.6-merge` @ `2c1b60c` (BRIEF §8 exact parity; BRIEF §5 for the itemized mechanics swaps): (a) **lane `transport`** — rework `lib/tart/mcp/http.rb` onto the app's async-http stack (the fast-llm gem's one runtime; `models/listing.rb` the house pattern) while decomposing its long methods into idiomatic single-purpose units (owner items 1+2); (b) **lane `cadence`** — port the 6576da6 threshold-guarded `architect_compact` cadence into tart's driver-mode surface (owner item 3, supervisor ruling B: the full commit — the guard, the playbook re-send after every compaction, both tool-description updates). Both lanes preserve behavior: every I122 pin passes un-weakened, pi-carried strings stay byte-carried, the hermetic rig stays hermetic, the I107 reactor-seat law holds.

## Base, lanes, and driver notes (exact)

- Base `project/pi-1.6-merge` @ `2c1b60c` (= local = origin). Integrate lands on the branch tip. **NO PUSH** during the loop — the driver pushes post-verdict (owner-sanctioned).
- TWO lanes, repo tart, touch sets DISJOINT (the lane-separation law; the scope-docs gate asserts it):

```lanes
  - name: transport
    repo: tart
    touch:
      - lib/tart/mcp/http.rb
      - test/mcp_http_test.rb
      - test/mcp_test.rb
      - test/support/mcp_http_echo_server.rb
  - name: cadence
    repo: tart
    touch:
      - lib/tart/tools/architect_compact.rb
      - lib/tart/architect_loop.rb
      - lib/tart/tools/architect_loop.rb
      - lib/tart/agent/loop.rb
      - test/architect_loop_test.rb
```

- Lane `transport` may touch `test/mcp_test.rb` ONLY if the transport surface it exercises moves (the reference did not need it); `test/support/mcp_http_echo_server.rb` is a test-side server, touched only for the two new bounded-wire toggles. Lane `cadence` may touch `lib/tart/agent/loop.rb` ONLY for the public `context_usage` read-accessor — no scheduling changes, no new emission points.
- Verification gate: `bundle exec rake test:par` (CI's gate), full suite green at integrate (base 1845; the count is a FINDING, never a target — the reference arm measured 1856 = +11 pins). Per-lane cold runs: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb` (transport) / `… test/architect_loop_test.rb` (cadence).

## Lane `transport` — the async-http conversion + the idiomatic decomposition

**L1. The wire is async-http (`lib/tart/mcp/http.rb`).** `Net::HTTP` is GONE from `lib/tart/mcp/` — `require "async/http"` replaces `require "net/http"`, `Async::HTTP::Client` is the one client. The conversion shape (the listing.rb house pattern, frozen):
- ONE one-off `Async do |task| … end.wait` reactor task per HTTP attempt — `send`/`close`/the GET-stream task keep working from every seat exactly as today (inside a reactor the block nests as a child task; off-reactor it creates a transient reactor — `start`'s seat law is untouched and byte-held).
- ONE client per attempt (a per-POST connection — today's shape; NO persistent pooled client).
- **The body-release/pool law on every path:** the response body is ALWAYS released before `client.close` (release + close in the attempt's `ensure` — an unread body leaves the connection a busy pool resource and `close` blocks in `wait_until_free`).
- **Timeouts bounded:** every POST/DELETE attempt is whole-attempt-bounded by `task.with_timeout` (pi's own semantics — pi bounds the fetch by the client's request deadline via the entry sendController signal; the DELETE keeps its 1 s bound); every body read (JSON bodies, SSE chunks, GET-stream chunks) is inactivity-bounded per chunk by the request timeout (Net::HTTP read_timeout semantics preserved). No unbounded network wait anywhere in the file.

**L2. Behavior byte-holds (the I122 contract, un-weakened).** The pi-carried taxonomy stays byte-identical: 401 `AuthRequiredError` / 404-with-session `SessionExpiredError` / `HttpError` with the 500-char snippet / the 202-204 rejection / the JSON-SSE-unsupported dispatch / "MCP response stream failed: stream ended without a response" / the SSE event-cap strings; `Mcp-Session-Id` capture/echo + `MCP-Protocol-Version` after initialize; the answer-then-close SSE reply consumption; the one-shot GET stream (405 quiet stop, no reconnect) as a HOST-REACTOR task; close's best-effort session DELETE; the I107 seat error byte-for-byte. All 13 `mcp_http_test.rb` pins pass un-weakened; the 25 `mcp_test.rb` launcher pins stay green.

**L3. The idiomatic decomposition (the frozen cap).** Every `def` in `lib/tart/mcp/http.rb` is at most **20 CODE lines** (blank and full-line comment lines excluded; the def line through its matching end). The long methods break into single-purpose units: `send` = build-request + one bounded attempt + reply dispatch; the reply taxonomy (`handle_response`/`dispatch_reply`), the GET-stream pair (`start_get_stream`/`consume_get_stream` + its reply taxonomy), the SSE driver (`read_sse` + `emit_sse_event`), and the SSE line framer (`SseParser`, its own class in the same file, with `process_line`/`apply_field`/`append_data` and the `consume_lines`/`consume_line_break` split). The I122 itemized cuts stay cut (OAuth, resumption, fetch injection, id/retry). The file's structure comment stays TRUTHFUL: it names the async-http stack, the pool law, and the bounds — no stale Net::HTTP wording.

**L4. The two new bounded-wire regression pins (both-arms legs, `test/mcp_http_test.rb` + the fixture toggles).** `MCP_HTTP_ECHO_GET_STALL` (GET opens a stream, sends nothing — the reader task must fail within the request timeout, observed via `Mcp::Client.new(on_error:)`) and `MCP_HTTP_ECHO_SLOW_SSE` (the SSE answer arrives 2 s after an immediate notification — the request must fail within a bounded wait, never the fixture's drip). Both pass at the base arm (the Net::HTTP read_timeout) AND the delivered arm (the with_timeout bounds) — they are regression pins, not arm discriminators. The rig stays hermetic (loopback only, PORT/READY handshake, `exit!` in the TERM trap untouched).

## Lane `cadence` — the 6576da6 port (ruling B: the full commit)

**L1. The threshold functions (`lib/tart/architect_loop.rb`).** `COMPACT_FLOOR_TOKENS = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`, `compaction_threshold(window) = max(150_000, (0.15 * window).floor)`, `should_compact?(tokens, window)` = strictly over, nil tokens never — module functions mirroring the oracle's exports, unit-pinned with the oracle's exact legs (`1_000_000→150_000; 900_000→150_000; 200_000→150_000; 1_100_000→165_000; 2_000_000→300_000`; nil/0/150_000 refute, 150_001/400_000/300_001 assert, 250_000@2M refute).

**L2. The driving self-guard (`lib/tart/tools/architect_compact.rb`).** While driving AND the loop exposes the usage seam: `usage.nil?` → skip text 1; over threshold → the existing playbook-carrying schedule (byte-unchanged); under threshold → skip text 3 (tokens, percent-or-"?", window, threshold); nil tokens → skip text 2. A skip schedules NOTHING. The three skip texts are pi's byte-carried strings with en-US comma-grouped numbers (pi `toLocaleString("en-US")`). Not driving → plain compaction, byte-unchanged. A loop WITHOUT `request_manual_compaction` → the existing ctx.compact guard text, byte-unchanged. A driving loop WITHOUT the usage seam (the older-pi-build analog) → the old always-compact behavior (the respond_to? gate).

**L3. The usage accessor (`lib/tart/agent/loop.rb` — the ONLY sanctioned delta).** Public `context_usage`: nil when `resolved_context_window` is not a positive Integer (unmeasurable — the guard skips); else `{tokens:, context_window:, percent:}` with tokens from `Compaction.estimate_context_tokens(@chat.messages, tools: @chat.tools)` (the I29/I31 seam — no new estimation machinery) and percent rounded. No scheduling changes, no new emissions.

**L4. The re-send hook (`lib/tart/architect_loop.rb#register`).** `hooks.on(:compaction)`: while driving, EVERY compaction (the cadence's own and the loop's auto-compaction alike) re-queues the playbook via `hooks.send_next_turn(custom_type: "architect-driver-playbook", content: @driver_playbook_text, display: false)` — pi's session_compact hook on the proven I47 seam; not driving re-sends nothing. The loop's `:compaction` emission (agent/loop.rb:699) is consumed, never modified.

**L5. The carried wordings.** The `architect_compact` DESCRIPTION carries the oracle's 6576da6 text verbatim (the re-send sentence + the threshold self-guard sentence + both never-compact laws + "No parameters."); the `architect_loop` tool DESCRIPTION carries the updated sentence ("call architect_compact after each child launch, never before the first (the tool self-guards on context size)"); the playbook `Compaction:` paragraph carries the oracle's :561 wording (the self-guard sentence + "it is re-sent into the session after every compaction") with the I95 port note retained and extended with the re-send mechanics. The existing pins at `:477`/`:479` hold through the reword.

**L6. The pins (`test/architect_loop_test.rb`).** The oracle's `loop.test.ts` threshold legs mirrored: the two unit families (L1); the guard legs — skip-below (90k/1M → text 3 with "90,000"/"150,000"; 250k/2M → "300,000"), skip-unmeasurable (nil → text 1), skip-nil-tokens (text 2 + the "?"-percent leg), over-threshold compacts with the playbook, not-driving unconditional under threshold; the re-send leg (not driving → nothing queued; driving → the exact next-turn queue entry); the accessor leg (real loop: no window → nil; a staged window → the estimate/percent shape). **The declared pin move:** the live leg re-seats to the skip outcome (`build_live_harness`'s additive `context_window:` kwarg stages 1_000_000) — no summarization request, the skip text back as the k3 tool result (regex: the real estimate + the staged window + the 150,000 threshold), the original prompt intact through the completion wake; the description pin re-seats to the 6576da6 sentence. The I95/I121 legs that do not move stay byte-unchanged.

## Frozen expectations (do not redesign)

- The error-class swap for a timed-out/hung POST (Net::HTTP's family → the async timeout family) is runtime mechanics, NOT a behavioral deviation — the pi-carried messages are the contract; no test pins a transport-internal timeout class.
- The reference arm (the pre-verified shape): probe `probe/I123-pr34-review-fixes` @ `e8f3ac3`, delta = 8 of the 9 touch paths (INSIDE the frozen set; `test/mcp_test.rb` untouched), all nine gates GREEN at the canonical seat, `SUITE_PAR runs=1856` (0F/0E/5S).

## Named exclusions (Constraints, itemized)

- **Must NOT change:** `lib/tart/mcp/stdio.rb`, `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`, `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb` (http.rb-local decomposition only), `lib/tart/session_sink.rb`, `lib/tart/tools/support/exa_client.rb` (the OUT-OF-SCOPE Net::HTTP sites), the fast-llm gem, `Gemfile`/`Gemfile.lock` (async-http already locked — no new gems), `test/support/mcp_echo_server.rb` (the stdio fixture, byte-held), every file outside the frozen touch sets.
- No test deleted or weakened (the two declared pin moves are re-seats that preserve discrimination — L6); no network in tests (loopback fixtures only); no new gem dependencies; no README/CHANGELOG requirement; no boot-seat behavior changes; NO PUSH.

## Acceptance Criteria

Property-level, each independently judgeable. The frozen ```gates block
below is the machine-checkable form: **9 gates — 4 standing carried from
the I122 frozen fence with era swaps only (`suite-par`, `wire-golden`,
`seam-bench`, `oracle-pins`; the arm label swaps to
`arm=pr34-review-fixes`, the cache/wire scratch era-swaps
`t122*`→`t123*`) + 5 new** (the transport wire swap, the decomposition
cap, the cadence guard, the live skip leg, the scope guard). The carried
gates keep their standing semantics: suite-par is count-agnostic (0F/0E +
coverage runs==enum + wall ≤150 s; the count is a FINDING — **1845**
measured at the base, **1856** at the probe arm, never a target),
wire-golden pins BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + the params digest
`d4cc39c6…` + the session golden EXACT at the canonical seat (the
lane-seat BODY red is the recorded I105-F9 `<cwd>` class — re-prove at
the canonical seat, never amend), seam-bench the `SEAM_BENCH_SENTINEL`,
oracle-pins the environment-static guard.

**The designed-RED vector (5, every one verified RED-for-the-right-reason
at the base `2c1b60c` by direct cold runs this session):**
`transport-async-wire` ("Net::HTTP still referenced under lib/tart/mcp/
(the owner review item 2)"), `transport-decomp` ("the structure comment
does not name the async-http stack (truthfulness)"),
`cadence-guard` ("the threshold unit legs: runs=0 want >= 2"),
`cadence-live-skip` ("the re-seated live leg is missing (the declared pin
move)"), `scope-docs` ("the usage accessor marker is missing"). The four
standing gates are GREEN at the base. At the PRE-VERIFIED probe arm
(`probe/I123-pr34-review-fixes` @ `e8f3ac3`, the canonical seat staged):
all NINE GREEN — `TRANSPORT_ASYNC_WIRE_OK net_http=absent
async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback`,
`TRANSPORT_DECOMP_OK cap=20_code_lines sse_parser=own_class
structure_comment=truthful`, `CADENCE_GUARD_OK threshold=max(150k,15%)
strictly_over=true skip_texts=3 wordings=carried re_send=hooked
accessor=context_usage`, `CADENCE_LIVE_SKIP_OK leg=1
no_summarization=asserted skip_text_to_driver=regex
wake_history=uncompacted`, `SCOPE_DOCS_OK touch_set=9 transport=4
cadence=5 overlap=none must_not=byte_identical
moves=live_reseat+description_pin`, `SUITE_PAR_OK arm=pr34-review-fixes
runs=1856` (0F/0E/5S), `WIRE_GOLDEN_OK body+tools+params+session=exact`
(neither lane disturbs the wire), `SEAM_BENCH_SENTINEL`,
`ORACLE_PINS_OK`.

### AC1 — lane `transport`: the wire is the app's async-http stack (gate `transport-async-wire`)

`Net::HTTP` is gone from `lib/tart/mcp/` (no `net/http` reference
anywhere under it); `lib/tart/mcp/http.rb` requires `async/http` and
drives `Async::HTTP::Client` as its one client; the I122 pin set passes
cold and un-weakened — the full `test/mcp_http_test.rb` file runs a
clean **≥ 15** pins (13 held + the 2 new bounded-wire legs; a weakened
or dropped pin fails the floor), `test/mcp_test.rb` a clean **≥ 25**
launcher-pin hold, the two bounded-wire legs run clean by name-filter
(`stalled_get_stream` + `slow_sse_reply` = exactly 2), and the fixture
still binds loopback only (hermeticity). The gate is RED at the base on
the net/http grep — the owner's item 2 is its subject.

### AC2 — lane `transport`: the idiomatic decomposition (gate `transport-decomp`)

Every method definition in `lib/tart/mcp/http.rb` fits the frozen cap:
**at most 20 CODE lines** (blank and full-line comment lines excluded;
the def line through its matching end) — the owner's "very long
methods" letter, bounded from the defect's side (base max 29 code lines
in `send`; the reference arm measures 18). The SSE line-parsing
machinery is its own class in the same file (`SseParser`), and the
file's structure comment stays truthful — it names the async-http stack
(no stale Net::HTTP description). The gate is RED at the base on the
structure-comment leg (and would RED on the cap: `send` at 29).

### AC3 — lane `cadence`: the threshold guard + the carried wordings + the re-send (gate `cadence-guard`)

The oracle's threshold math is unit-pinned with pi's exact legs
(`compaction_threshold` 5 rows, `should_compact?` 7 rows — floors ≥ 2
runs on the filtered legs); the driving-guard legs run clean (≥ 5:
skip-below with the comma-grouped numbers, skip-unmeasurable,
skip-nil-tokens + the "?"-percent, over-threshold compacts with the
playbook, not-driving unconditional); the re-send + accessor legs run
clean (≥ 2). The carried wordings are greppable in the lib: the
`COMPACT_FLOOR_TOKENS = 150_000` + `COMPACT_WINDOW_FRACTION = 0.15`
constants; the `def context_usage` accessor on the loop; the
`architect-driver-playbook` re-send hook; the 6576da6 sentences in the
`architect_compact` description (the re-send sentence + the
threshold-self-guard sentence), the `architect_loop` tool sentence, and
the playbook `Compaction:` paragraph (the self-guard + re-send
sentences); the `architect_compact: skipped` texts. The gate is RED at
the base with runs=0 on the first leg.

### AC4 — lane `cadence`: the live skip leg (gate `cadence-live-skip`)

The re-seated live leg exists by name
(`test_live_cadence_call_after_first_child_launch_skips_under_threshold`)
and runs clean as a single filtered pin: on a REAL driver session with
a staged 1,000,000-token window, the post-child-launch cadence call is a
skipped no-op live — no summarization request, the skip text back to the
driver as the k3 tool result (regex over the real estimate + the staged
window + the 150,000 threshold), the original prompt intact through the
completion wake. The gate is RED at the base (the renamed leg does not
exist — the declared pin move). A transient cold failure of the
child-spawning leg re-runs cold before adjudicating (the standing
practice).

### AC5 — both lanes: the standing guards + the frozen scope (gates `scope-docs`, `suite-par`, `wire-golden`, `seam-bench`, `oracle-pins`)

Scope: the working-tree delta vs the base `2c1b60c` (tracked + untracked,
the disposable `t123cache/` scratch excluded) is INSIDE the frozen 9-path
touch set — transport 4 + cadence 5, no shared file (the
lane-separation law asserted in the gate); the MUST-NOT list is
byte-identical to the base (the other mcp seams stdio/config/client/
jsonrpc/tool, `session_sink.rb`, `exa_client.rb`, the gem lock, the
gems); the frozen markers + both declared moves present; the old
live-leg name gone. Standing: the full parallel suite green and
count-agnostic (0F/0E, coverage runs==enum, wall ≤ 150 s), the wire
digests + session golden exact at the canonical seat, the seam-bench
sentinel, the oracle pins. The gate is RED at the base on the
accessor-marker leg (the probe-staged arm: all GREEN).

**Judging notes (frozen).** Judge each lane against its CONTRACT, not
byte-against the probe (`probe/I123-pr34-review-fixes` @ `e8f3ac3` is one
valid shape; the reference delta is `git diff 2c1b60c e8f3ac3` — LOCAL,
at `tmp/i123/wt`, tear down post-integration). The error-class swap for
timed-out/hung POSTs (the Net::HTTP family → the async timeout family)
is sanctioned runtime mechanics — the pi-carried message bytes are the
contract, and no pin asserts a transport-internal timeout class. The two
declared pin moves (the live leg's re-seat to the skip outcome; the
architect_loop description pin's re-seat) preserve discrimination and
carry their coverage argument in the Grounds §3 — the judge ratifies
them with OQ-3.

```gates
- id: transport-async-wire
  ac: AC1
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(transport) — the MCP Streamable HTTP transport rides the app's
    # async-http stack (the owner PR-34 review item 2): Net::HTTP is GONE
    # from lib/tart/mcp/ (the fast-llm gem's one runtime is the app's wire;
    # models/listing.rb is the house pattern), async/http is the transport's
    # one client, the I122 pin set passes COLD and un-weakened (13 held pins
    # + the 2 NEW bounded-wire regression pins — both-arms legs: a RED here
    # means the conversion regressed a timeout law or a carried byte), the
    # launcher pins are untouched, and the rig stays hermetic (the fixture
    # binds loopback only). Base RED class: net/http required in
    # lib/tart/mcp/http.rb (grep hit).
    fail() { echo "FAIL transport-async-wire: $1"; exit 1; }
    if grep -rn "net/http" lib/tart/mcp/ >/dev/null 2>&1; then
      fail "Net::HTTP still referenced under lib/tart/mcp/ (the owner review item 2)"
    fi
    grep -q 'require "async/http"' lib/tart/mcp/http.rb || fail "async/http is not the transport requirement"
    grep -q "Async::HTTP::Client" lib/tart/mcp/http.rb || fail "the Async::HTTP client is missing from the transport"
    grep -q 'TCPServer.new("127.0.0.1"' test/support/mcp_http_echo_server.rb || fail "the fixture no longer binds loopback only (hermeticity)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] || { printf '%s\n' "$out" | tail -4; fail "the mcp_http pin set is not a clean 0F/0E run"; }
    [ "$runs" -ge 15 ] || fail "the mcp_http pin set weakened (runs=$runs want >= 15: 13 held + 2 new)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb -n "/stalled_get_stream|slow_sse_reply/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ "$runs" = "2" ] || fail "the two bounded-wire regression pins did not run clean (runs=$runs want 2)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 25 ] || fail "the launcher pin set is not a clean >= 25-run hold"
    echo "TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback"
  expect:
    exit_code: 0
    stdout_match: TRANSPORT_ASYNC_WIRE_OK
- id: transport-decomp
  ac: AC2
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I123 AC(transport) — idiomatic decomposition (the owner PR-34 review
    # item 1): every method definition in lib/tart/mcp/http.rb fits the
    # frozen cap of at most 20 CODE lines (blank and full-line comment lines
    # excluded; the def line through its matching end), the SSE
    # line-parsing machinery stays its own class in the file, and the file's
    # structure comment stays truthful (it names the async-http wire — no
    # stale Net::HTTP description). Measured arms: base max 29 code lines
    # (send) -> RED; the reference delivered arm max 18.
    fail() { echo "FAIL transport-decomp: $1"; exit 1; }
    grep -q "class SseParser" lib/tart/mcp/http.rb || fail "the SSE parsing machinery is not its own class in the file"
    grep -q "async-http stack" lib/tart/mcp/http.rb || fail "the structure comment does not name the async-http stack (truthfulness)"
    rb=$(mktemp /tmp/t123dec.XXXXXX)
    ruby - > "$rb" 2>&1 <<'RUBY'
    lines = File.readlines("lib/tart/mcp/http.rb")
    bad = []
    count = 0
    max = 0
    i = 0
    while i < lines.length
      if lines[i] =~ /^\s*def /
        count += 1
        start = i
        depth = lines[i][/^\s*/].length
        j = i + 1
        j += 1 while j < lines.length && !(lines[j] =~ /^\s*end\b/ && lines[j][/^\s*/].length == depth)
        code = lines[start..j].count { |l| l !~ /^\s*(#|\s*$)/ }
        max = code if code > max
        bad << [code, lines[i].strip] if code > 20
        i = j + 1
      else
        i += 1
      end
    end
    if bad.any?
      bad.sort_by { |b| -b[0] }.each { |code, name| puts "OVER_CAP #{name} code=#{code} (cap 20)" }
      exit 1
    end
    puts "DECOMP_MEASURE methods=#{count} max_code_lines=#{max} cap=20"
    RUBY
    rc=$?
    cat "$rb"
    rm -f "$rb"
    [ "$rc" -eq 0 ] || { echo "FAIL transport-decomp: a method exceeds the 20-code-line cap (see OVER_CAP above)"; exit 1; }
    echo "TRANSPORT_DECOMP_OK cap=20_code_lines sse_parser=own_class structure_comment=truthful"
  expect:
    exit_code: 0
    stdout_match: TRANSPORT_DECOMP_OK
- id: cadence-guard
  ac: AC3
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(cadence) — the 6576da6 threshold port (the owner PR-34 review
    # item 3, supervisor ruling B: the full commit): the threshold functions
    # (max(150k tokens, 15% of the window), strictly-over), the driving-guard
    # legs with pi's three skip texts byte-carried (tart-shaped numbers via
    # the en-US comma grouping), the carried wordings (the architect_compact
    # description re-send + threshold sentences, the architect_loop tool
    # sentence, the playbook Compaction paragraph), the playbook re-send hook
    # (hooks.on(:compaction) -> send_next_turn, the I47 seam), and the
    # context_usage read-accessor on the real loop. Base RED class: none of
    # it exists (runs=0 on the filtered legs, strings absent).
    fail() { echo "FAIL cadence-guard: $1"; exit 1; }
    run_leg() {
      floor=$1; filter=$2; label=$3
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      [ -n "$runs" ] || { printf '%s\n' "$out" | tail -4; fail "$label: no clean 0F/0E run line"; }
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor"
    }
    run_leg 2 "/compaction_threshold_is|should_compact_never/" "the threshold unit legs"
    run_leg 5 "/skips_below_the_threshold|skips_unmeasurable_usage|skips_nil_tokens_with|over_the_threshold_compacts_with|not_driving_is_unconditional/" "the driving-guard legs"
    run_leg 2 "/resends_the_driver_playbook|context_usage_reads/" "the re-send + accessor legs"
    grep -q "COMPACT_FLOOR_TOKENS = 150_000" lib/tart/architect_loop.rb || fail "the 150k floor constant is missing"
    grep -q "COMPACT_WINDOW_FRACTION = 0.15" lib/tart/architect_loop.rb || fail "the 15% window fraction constant is missing"
    grep -q "def context_usage" lib/tart/agent/loop.rb || fail "the usage read-accessor is missing from the loop (I29/I31 seams)"
    grep -q 'custom_type: "architect-driver-playbook"' lib/tart/architect_loop.rb || fail "the compaction re-send hook is missing"
    grep -q "call architect_compact after each child launch, never before the first (the tool self-guards on context size)" lib/tart/tools/architect_loop.rb \
      || fail "the architect_loop tool description sentence was not carried (the 6576da6 wording)"
    grep -q "the playbook is re-sent into the session after any compaction; everything else is recoverable from disk" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description re-send sentence was not carried"
    grep -q "a call with the context under the compaction threshold" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description threshold sentence was not carried (first half)"
    grep -q "(max(150k tokens, 15% of the context window)) is a skipped no-op" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description threshold sentence was not carried (second half)"
    grep -q "the tool self-guards on context size, so a call under the compaction threshold is a cheap no-op: keep the cadence, never measure tokens yourself" lib/tart/architect_loop.rb \
      || fail "the playbook Compaction paragraph was not carried"
    grep -q "it is re-sent into the session after every compaction" lib/tart/architect_loop.rb \
      || fail "the playbook re-send sentence was not carried"
    grep -q "architect_compact: skipped" lib/tart/tools/architect_compact.rb || fail "the skip texts are missing"
    echo "CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage"
  expect:
    exit_code: 0
    stdout_match: CADENCE_GUARD_OK
- id: cadence-live-skip
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(cadence) — the LIVE re-seated leg (the I123 declared pin
    # move): after a child launch the driver calls architect_compact on a
    # REAL session with a measured 1,000,000-token window — under the 150k
    # floor the call is a skipped no-op live: no summarization request, the
    # skip text back to the driver as the tool result, the original prompt
    # intact through the completion wake. (The playbook-carry chain keeps its
    # real-loop coverage: the post-run drain test + the over-threshold tool
    # leg.) Base RED class: runs=0 (the renamed leg does not exist).
    fail() { echo "FAIL cadence-live-skip: $1"; exit 1; }
    grep -q "test_live_cadence_call_after_first_child_launch_skips_under_threshold" test/architect_loop_test.rb \
      || fail "the re-seated live leg is missing (the declared pin move)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n "/test_live_cadence_call_after_first_child_launch_skips_under_threshold/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ "$runs" = "1" ] || { printf '%s\n' "$out" | tail -4; fail "the live skip leg did not run clean (runs=$runs want 1)"; }
    echo "CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted skip_text_to_driver=regex wake_history=uncompacted"
  expect:
    exit_code: 0
    stdout_match: CADENCE_LIVE_SKIP_OK
- id: scope-docs
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I123 AC — scope + the frozen lists, judged from the tree itself.
    # (a) the working-tree delta vs the base 2c1b60c (tracked diff +
    # untracked files, the disposable t123cache/ scratch excluded) is INSIDE
    # the frozen 9-path touch set — transport 4 + cadence 5, NO shared file
    # (the lanes must not touch each other's files); (b) the MUST-NOT list
    # is byte-identical to the base (the other mcp seams stdio/config/
    # client/jsonrpc/tool — http.rb-local decomposition only, the
    # OUT-OF-SCOPE Net::HTTP sites session_sink + exa_client, the gem lock,
    # the gems); (c) the frozen content markers + the two declared moves
    # (the live-leg re-seat, the description-pin re-seat) are present and
    # the old live-leg name is gone.
    BASE=2c1b60c
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    transport_touch="lib/tart/mcp/http.rb test/mcp_http_test.rb test/mcp_test.rb test/support/mcp_http_echo_server.rb"
    cadence_touch="lib/tart/tools/architect_compact.rb lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/agent/loop.rb test/architect_loop_test.rb"
    touch_set="$transport_touch $cadence_touch"
    for f in $transport_touch; do
      for t in $cadence_touch; do [ "$f" = "$t" ] && fail "the touch lists overlap on $f (the lane-separation law)"; done
    done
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
    git diff --quiet "$BASE" -- lib/tart/mcp/stdio.rb lib/tart/mcp/config.rb lib/tart/mcp/client.rb lib/tart/mcp/jsonrpc.rb lib/tart/mcp/tool.rb lib/tart/session_sink.rb lib/tart/tools/support/exa_client.rb Gemfile Gemfile.lock gems \
      || fail "a MUST-NOT file moved vs $BASE (the frozen list: the other mcp seams, session_sink, exa_client, the gem lock, the gems)"
    grep -q "def context_usage" lib/tart/agent/loop.rb || fail "the usage accessor marker is missing"
    grep -q "Async::HTTP::Client" lib/tart/mcp/http.rb || fail "the async-http wire marker is missing"
    grep -q "test_live_cadence_call_after_first_child_launch_skips_under_threshold" test/architect_loop_test.rb \
      || fail "the declared live-leg move is missing"
    grep -q "call architect_compact after each child launch, never before the first (the tool self-guards on context size)" test/architect_loop_test.rb \
      || fail "the declared description-pin re-seat is missing"
    grep -q "test_live_compaction_after_first_child_launch_carries_the_playbook" test/architect_loop_test.rb \
      && fail "the old live-leg name survives (the declared rename)"
    echo "SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC7 (carried) — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t123cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t123cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T123_CACHE:-$PWD/t123cache}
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
    echo "SUITE_PAR_OK arm=pr34-review-fixes runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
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
    TM=$(mktemp -d /tmp/t123tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t123-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t123-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t123-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t123-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t123-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t123sg.XXXXXX)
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

### transport

# I123 pr34-review-fixes — lane `transport` (repo tart)

You are the builder for ONE lane of iteration `pr34-review-fixes`: rework the
MCP Streamable HTTP transport `lib/tart/mcp/http.rb` (475 lines, `Net::HTTP`)
onto the app's async-http stack (the owner's PR-#34 review item 2 — the
fast-llm gem's one runtime is the app's wire; `lib/tart/models/listing.rb:60-115`
is the in-repo house pattern) while decomposing its very long methods into
idiomatic single-purpose units (item 1). The OTHER lane of this iteration
(`cadence`) ports the threshold-guarded `architect_compact` cadence into the
driver-mode surface — its five files are NOT yours. Your lane worktree is cut
at `project/pi-1.6-merge` @ `2c1b60c` (the PR #34 head, = origin); your
deliverable is the WORKING-TREE state of that worktree. fast-llm stays FROZEN
(async-http 0.105.0 is already locked in Gemfile.lock — NO Gemfile change, no
new gems). The behavior contract is the I122 pin set: every pi-carried failure
message stays BYTE-IDENTICAL, the hermetic rig stays hermetic (loopback only,
never the network, never the owner's real `~/.tart/mcp.json`), and the I107
reactor-seat law holds byte-for-byte. NO PUSH — the driver pushes post-verdict.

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
`/Users/eric/architect/spaces/20261009-pi-port/build/I123-pr34-review-fixes-transport/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER modify `repos/pi`,
  `build/pi-oracle-v1.6.0`, `repos/fast-llm`, `repos/pi-extensions`, the fork
  repo, the space's files, or any remote. **NO PUSH** — the driver pushes the
  branch post-verdict (owner-sanctioned).
- **No test deleted or weakened; no assertion relaxed** — the 13 I122
  `mcp_http_test.rb` pins and the 25 `mcp_test.rb` launcher pins pass
  UN-WEAKENED at your arm (AC1's ≥15 / ≥25 floors assert this).
- **Byte-carried strings**: every pi-carried failure message (the 401/404/Http
  taxonomy, the 500-char snippet shape, the 202-204 rejection, the
  stream-ended/unsupported-content/SSE-cap strings) stays byte-identical — the
  error-CLASS swap for a timed-out/hung POST (Net::HTTP's family → the async
  timeout family) is the one sanctioned mechanics change; the MESSAGE bytes
  are the contract.
- **Lanes must not touch each other's files** — the `cadence` lane's five
  paths (`lib/tart/tools/architect_compact.rb`, `lib/tart/architect_loop.rb`,
  `lib/tart/tools/architect_loop.rb`, `lib/tart/agent/loop.rb`,
  `test/architect_loop_test.rb`) are outside your boundary; the scope gate
  asserts the disjointness.
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- House style: the smallest change that does the job; tests terse, exercising
  public behavior, INJECTED env hashes (never `ENV` in units), no live API, no
  wall-clock asserts beyond generous belts; every long command an explicit
  timeout.

## May touch (the frozen 4-path set — exactly; `architect verify` enforces it)

```
lib/tart/mcp/http.rb                    (the transport — the conversion + the decomposition)
test/mcp_http_test.rb                   (the pins + the 2 NEW bounded-wire legs)
test/mcp_test.rb                        (ONLY if the transport surface it exercises moves —
                                         the reference arm did NOT need it)
test/support/mcp_http_echo_server.rb    (ONLY the two new bounded-wire toggles — a test-side
                                         server, not the transport)
```

## Must NOT touch (byte-identical to `2c1b60c`)

- The OTHER lane's five files: `lib/tart/tools/architect_compact.rb`,
  `lib/tart/architect_loop.rb`, `lib/tart/tools/architect_loop.rb`,
  `lib/tart/agent/loop.rb`, `test/architect_loop_test.rb`.
- The other mcp seams — http.rb-local decomposition ONLY:
  `lib/tart/mcp/stdio.rb`, `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`,
  `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb`, and `lib/tart/mcp.rb`.
- The OUT-OF-SCOPE `Net::HTTP` sites: `lib/tart/session_sink.rb` (the I74
  one-shot-POST precedent), `lib/tart/tools/support/exa_client.rb`.
- `test/support/mcp_echo_server.rb` (the stdio fixture, byte-held);
  `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `gems/**` (fast-llm
  FROZEN); `bench/`, `Rakefile`; every wire/session golden literal; every file
  outside the frozen touch set.
- Do NOT touch the boot seat (the `mcp-boot-reactor` follow-up stands — the
  boot-seat connect deferral is ratified scope); do NOT port OAuth,
  reconnect/backoff/Last-Event-ID resumption, or the SSE id/retry fields (the
  I122 itemized cuts stay cut); do NOT read or modify the owner's real
  `~/.tart/mcp.json`.

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed at the LOCAL probe
  `probe/I123-pr34-review-fixes` @ `e8f3ac3` (worktree `tmp/i123/wt` in the
  space, i.e. `/Users/eric/architect/spaces/20261009-pi-port/tmp/i123/wt`).
  **REFERENCE ONLY — consultable, never checkout-and-copy**: read it with
  `git -C /Users/eric/architect/spaces/20261009-pi-port/tmp/i123/wt diff 2c1b60c e8f3ac3 -- lib/tart/mcp/http.rb test/mcp_http_test.rb test/support/mcp_http_echo_server.rb`
  (or `git show e8f3ac3:<path>`). You build in YOUR OWN worktree from the base
  `2c1b60c`, and you must be able to DEFEND EVERY LINE you ship — the CONTRACT
  below governs; the probe is one valid shape, not a byte target. The probe's
  reference delta touches exactly 3 of your 4 paths (`test/mcp_test.rb`
  untouched — its launcher surface does not move).
- Measured at the probe arm (all NINE frozen gates GREEN at the canonical
  seat): `TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client
  pins=15_unweakened bounded=2 hermetic=loopback`; `TRANSPORT_DECOMP_OK
  cap=20_code_lines` — the file's methods went 33 → 43 defs, max code-length
  29 → 18; `SUITE_PAR_OK arm=pr34-review-fixes runs=1856` (0F/0E/5S; = the
  base 1845 + 11 new pins across BOTH lanes — 2 yours, 9 the cadence lane's;
  counts are FINDINGS, never targets).
- At the BASE `2c1b60c` (the rehearsal seat, re-confirmed cold 2026-11-24):
  `SUITE_PAR_OK runs=1845` (0F/0E/5S, wall 81 s); `mcp_http_test.rb` = 13
  runs; `mcp_test.rb` = 25 runs; the four standing gates GREEN; your two gates
  RED with the declared discriminators ("Net::HTTP still referenced under
  lib/tart/mcp/" / "the structure comment does not name the async-http stack").
  Your arm turns YOUR two gates GREEN with nothing else red; expect ≈1847
  suite runs at YOUR lane seat (1845 + your 2 pins).
- The 13 I122 transport pins passed against the async-http reference arm on
  the FIRST cold run (no fixture flake), and the two new bounded-wire pins
  passed at BOTH arms — they are regression pins, not arm discriminators.
- At a LANE-shaped seat the wire-golden BODY red is the recorded I105-F9
  `<cwd>` pointer class (TOOLS/params/session exact) — quote it in your
  report, do NOT chase or amend it; the judge re-proves at the canonical seat.

## Hazards (read first)

1. The async-http API (measured at spec time against the LOCKED 0.105.0 —
   re-verify in PHASE 0): `Async::HTTP::Client#post/get/delete` come from
   `Protocol::HTTP::Methods` (`client.post(path, headers:, body:)`; a String
   body wraps as `Body::Buffered` with content-length — the fixture's
   `conn.read(content-length)` parse holds); `response.body.read` returns the
   next chunk or nil; `#each` drains + closes, `#finish` buffers + closes,
   `#discard` drains without reuse; `Async::Task#with_timeout(duration)`
   delegates to `Fiber.scheduler.with_timeout` and raises the timeout family
   through `.wait`.
2. **The body-release/pool law** (listing.rb): ALWAYS release the response
   body before `client.close` — an unread body leaves the connection a busy
   pool resource and `close` blocks in the async-pool `wait_until_free`.
   Release + close in the attempt's `ensure`, on every path.
3. NO `return` inside the `Async do` block (the ruby-4.0 non-local return
   across the fiber boundary unwinds the method before the request fires —
   the listing.rb law); the body is a plain value expression.
4. One-off `Async do … end.wait` works ON and OFF the host reactor alike
   (inside a reactor it nests as a child task) — `send`/`close` keep working
   from every seat exactly as today. The GET-stream reader task stays a
   HOST-REACTOR task (the I107 T6/D2 law: off-reactor `start` fails with the
   named seat error, byte-for-byte — pinned by
   `test_mcp_streamable_http_close_sends_the_delete_and_off_reactor_is_the_named_seat_error`).
5. The timeout semantics swap is sanctioned mechanics: today `open_timeout`/
   `read_timeout` bound each read with NO whole-attempt cap (the port's
   mechanical approximation of pi's client-deadline fetch bound — pi bounds
   the fetch via the entry sendController signal). Your arm bounds every
   POST/DELETE attempt WHOLE by `task.with_timeout` (the DELETE keeps its
   1 s bound) and every body read per-chunk by the request timeout
   (read_timeout semantics preserved). The two new fixture toggles prove the
   bounds at both arms.
6. The client-level 30 s deadline (`await_response`'s `Async::Queue.pop(timeout:)`
   — a `Thread::Queue` delegate, parks the native thread, scheduler-free)
   sits AFTER `send` returns — it is NOT yours to move.
7. The fixture HTTP echo server binds 127.0.0.1 ONLY with a free port, prints
   "PORT=…/READY" on stdout for the parent, and shuts down on TERM — `exit!`
   in the TERM trap (a `listener.kill` in the trap wedges); kill it in
   `teardown` (`Process.kill("TERM", pid)` + detach); never `close_write` its
   stdin at boot (its shutdown gate reads stdin). The two new toggles
   (`MCP_HTTP_ECHO_GET_STALL`, `MCP_HTTP_ECHO_SLOW_SSE`) are env-keyed
   test-side branches in YOUR touch set.
8. /bin/sh has no `set -e`; no `case` inside `$( )`; heredoc terminators at
   column 0; an APOSTROPHE inside a single-quoted `ruby -e` body terminates
   the shell quote (`sh -n` catches it).
9. The suite is PARALLEL-ONLY; `t123cache/` is disposable scratch (delete it
   before reporting if it exists). Do NOT `git commit` (a signed commit hangs
   without the agent socket; you never commit anyway).

## Verification (exact — run from your lane worktree)

- Your lane's cold pins (the transport-async-wire gate legs):
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb`
  → a clean **≥ 15** runs, 0 failures, 0 errors (13 held + your 2 new);
  the name filter `… test/mcp_http_test.rb -n "/stalled_get_stream|slow_sse_reply/"`
  → **exactly 2** runs clean; the WHOLE
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_test.rb`
  → a clean **≥ 25** run hold.
- The decomposition cap (the transport-decomp gate's scanner, run it and quote
  the `DECOMP_MEASURE methods=N max_code_lines=M cap=20` line — M must be ≤ 20;
  the base measures 29, the reference arm 18): the scanner is embedded verbatim
  in the gates below.
- Full suite (~80 s): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`;
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N`
  + wall ≤ 150 s (expect ≈1847 at your seat; the count is a FINDING).
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.
- The frozen gates live in the Acceptance Criteria below, verbatim — the judge
  re-runs them (the wire-golden BODY and the scope-docs cross-lane markers are
  judged at the integrated/canonical seat; quote your lane-seat outcomes, never
  amend the gates). Your report reproduces the per-file command outputs and the
  suite summary line.

## Rulings you inherit (do not re-litigate; PHASE 0 may still flag conflicts)

- The timeout-semantics swap (whole-attempt `with_timeout` for POST/DELETE;
  per-chunk inactivity bounds for reads) and the timeout error-CLASS change
  are sanctioned runtime mechanics (frozen expectation, OQ-4) — the pi-carried
  MESSAGE bytes are the contract; no test pins a transport-internal timeout
  class.
- No persistent pooled client: ONE client per attempt = today's per-POST
  connection shape, byte-parity (pooling would be a behavior change nobody
  asked for).
- The I122 itemized cuts stay cut (OAuth, reconnect/backoff/Last-Event-ID
  resumption, fetch injection, SSE id/retry fields).

## The frozen Specification (verbatim from the arch file)

## Objective

Land the owner's three PR-#34 review fixes as one iteration on `project/pi-1.6-merge` @ `2c1b60c` (BRIEF §8 exact parity; BRIEF §5 for the itemized mechanics swaps): (a) **lane `transport`** — rework `lib/tart/mcp/http.rb` onto the app's async-http stack (the fast-llm gem's one runtime; `models/listing.rb` the house pattern) while decomposing its long methods into idiomatic single-purpose units (owner items 1+2); (b) **lane `cadence`** — port the 6576da6 threshold-guarded `architect_compact` cadence into tart's driver-mode surface (owner item 3, supervisor ruling B: the full commit — the guard, the playbook re-send after every compaction, both tool-description updates). Both lanes preserve behavior: every I122 pin passes un-weakened, pi-carried strings stay byte-carried, the hermetic rig stays hermetic, the I107 reactor-seat law holds.

## Base, lanes, and driver notes (exact)

- Base `project/pi-1.6-merge` @ `2c1b60c` (= local = origin). Integrate lands on the branch tip. **NO PUSH** during the loop — the driver pushes post-verdict (owner-sanctioned).
- TWO lanes, repo tart, touch sets DISJOINT (the lane-separation law; the scope-docs gate asserts it):

```lanes
  - name: transport
    repo: tart
    touch:
      - lib/tart/mcp/http.rb
      - test/mcp_http_test.rb
      - test/mcp_test.rb
      - test/support/mcp_http_echo_server.rb
  - name: cadence
    repo: tart
    touch:
      - lib/tart/tools/architect_compact.rb
      - lib/tart/architect_loop.rb
      - lib/tart/tools/architect_loop.rb
      - lib/tart/agent/loop.rb
      - test/architect_loop_test.rb
```

- Lane `transport` may touch `test/mcp_test.rb` ONLY if the transport surface it exercises moves (the reference did not need it); `test/support/mcp_http_echo_server.rb` is a test-side server, touched only for the two new bounded-wire toggles. Lane `cadence` may touch `lib/tart/agent/loop.rb` ONLY for the public `context_usage` read-accessor — no scheduling changes, no new emission points.
- Verification gate: `bundle exec rake test:par` (CI's gate), full suite green at integrate (base 1845; the count is a FINDING, never a target — the reference arm measured 1856 = +11 pins). Per-lane cold runs: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb` (transport) / `… test/architect_loop_test.rb` (cadence).

## Lane `transport` — the async-http conversion + the idiomatic decomposition

**L1. The wire is async-http (`lib/tart/mcp/http.rb`).** `Net::HTTP` is GONE from `lib/tart/mcp/` — `require "async/http"` replaces `require "net/http"`, `Async::HTTP::Client` is the one client. The conversion shape (the listing.rb house pattern, frozen):
- ONE one-off `Async do |task| … end.wait` reactor task per HTTP attempt — `send`/`close`/the GET-stream task keep working from every seat exactly as today (inside a reactor the block nests as a child task; off-reactor it creates a transient reactor — `start`'s seat law is untouched and byte-held).
- ONE client per attempt (a per-POST connection — today's shape; NO persistent pooled client).
- **The body-release/pool law on every path:** the response body is ALWAYS released before `client.close` (release + close in the attempt's `ensure` — an unread body leaves the connection a busy pool resource and `close` blocks in `wait_until_free`).
- **Timeouts bounded:** every POST/DELETE attempt is whole-attempt-bounded by `task.with_timeout` (pi's own semantics — pi bounds the fetch by the client's request deadline via the entry sendController signal; the DELETE keeps its 1 s bound); every body read (JSON bodies, SSE chunks, GET-stream chunks) is inactivity-bounded per chunk by the request timeout (Net::HTTP read_timeout semantics preserved). No unbounded network wait anywhere in the file.

**L2. Behavior byte-holds (the I122 contract, un-weakened).** The pi-carried taxonomy stays byte-identical: 401 `AuthRequiredError` / 404-with-session `SessionExpiredError` / `HttpError` with the 500-char snippet / the 202-204 rejection / the JSON-SSE-unsupported dispatch / "MCP response stream failed: stream ended without a response" / the SSE event-cap strings; `Mcp-Session-Id` capture/echo + `MCP-Protocol-Version` after initialize; the answer-then-close SSE reply consumption; the one-shot GET stream (405 quiet stop, no reconnect) as a HOST-REACTOR task; close's best-effort session DELETE; the I107 seat error byte-for-byte. All 13 `mcp_http_test.rb` pins pass un-weakened; the 25 `mcp_test.rb` launcher pins stay green.

**L3. The idiomatic decomposition (the frozen cap).** Every `def` in `lib/tart/mcp/http.rb` is at most **20 CODE lines** (blank and full-line comment lines excluded; the def line through its matching end). The long methods break into single-purpose units: `send` = build-request + one bounded attempt + reply dispatch; the reply taxonomy (`handle_response`/`dispatch_reply`), the GET-stream pair (`start_get_stream`/`consume_get_stream` + its reply taxonomy), the SSE driver (`read_sse` + `emit_sse_event`), and the SSE line framer (`SseParser`, its own class in the same file, with `process_line`/`apply_field`/`append_data` and the `consume_lines`/`consume_line_break` split). The I122 itemized cuts stay cut (OAuth, resumption, fetch injection, id/retry). The file's structure comment stays TRUTHFUL: it names the async-http stack, the pool law, and the bounds — no stale Net::HTTP wording.

**L4. The two new bounded-wire regression pins (both-arms legs, `test/mcp_http_test.rb` + the fixture toggles).** `MCP_HTTP_ECHO_GET_STALL` (GET opens a stream, sends nothing — the reader task must fail within the request timeout, observed via `Mcp::Client.new(on_error:)`) and `MCP_HTTP_ECHO_SLOW_SSE` (the SSE answer arrives 2 s after an immediate notification — the request must fail within a bounded wait, never the fixture's drip). Both pass at the base arm (the Net::HTTP read_timeout) AND the delivered arm (the with_timeout bounds) — they are regression pins, not arm discriminators. The rig stays hermetic (loopback only, PORT/READY handshake, `exit!` in the TERM trap untouched).

## Frozen expectations (do not redesign)

- The error-class swap for a timed-out/hung POST (Net::HTTP's family → the async timeout family) is runtime mechanics, NOT a behavioral deviation — the pi-carried messages are the contract; no test pins a transport-internal timeout class.
- The reference arm (the pre-verified shape): probe `probe/I123-pr34-review-fixes` @ `e8f3ac3`, delta = 8 of the 9 touch paths (INSIDE the frozen set; `test/mcp_test.rb` untouched), all nine gates GREEN at the canonical seat, `SUITE_PAR runs=1856` (0F/0E/5S).

## Named exclusions (Constraints, itemized)

- **Must NOT change:** `lib/tart/mcp/stdio.rb`, `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`, `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb` (http.rb-local decomposition only), `lib/tart/session_sink.rb`, `lib/tart/tools/support/exa_client.rb` (the OUT-OF-SCOPE Net::HTTP sites), the fast-llm gem, `Gemfile`/`Gemfile.lock` (async-http already locked — no new gems), `test/support/mcp_echo_server.rb` (the stdio fixture, byte-held), every file outside the frozen touch sets.
- No test deleted or weakened (the two declared pin moves are re-seats that preserve discrimination — L6); no network in tests (loopback fixtures only); no new gem dependencies; no README/CHANGELOG requirement; no boot-seat behavior changes; NO PUSH.

## The frozen Acceptance Criteria (verbatim from the arch file — your lane: AC1 + AC2; AC5's scope/standing gates judge the integration)

### AC1 — lane `transport`: the wire is the app's async-http stack (gate `transport-async-wire`)

`Net::HTTP` is gone from `lib/tart/mcp/` (no `net/http` reference
anywhere under it); `lib/tart/mcp/http.rb` requires `async/http` and
drives `Async::HTTP::Client` as its one client; the I122 pin set passes
cold and un-weakened — the full `test/mcp_http_test.rb` file runs a
clean **≥ 15** pins (13 held + the 2 new bounded-wire legs; a weakened
or dropped pin fails the floor), `test/mcp_test.rb` a clean **≥ 25**
launcher-pin hold, the two bounded-wire legs run clean by name-filter
(`stalled_get_stream` + `slow_sse_reply` = exactly 2), and the fixture
still binds loopback only (hermeticity). The gate is RED at the base on
the net/http grep — the owner's item 2 is its subject.

### AC2 — lane `transport`: the idiomatic decomposition (gate `transport-decomp`)

Every method definition in `lib/tart/mcp/http.rb` fits the frozen cap:
**at most 20 CODE lines** (blank and full-line comment lines excluded;
the def line through its matching end) — the owner's "very long
methods" letter, bounded from the defect's side (base max 29 code lines
in `send`; the reference arm measures 18). The SSE line-parsing
machinery is its own class in the same file (`SseParser`), and the
file's structure comment stays truthful — it names the async-http stack
(no stale Net::HTTP description). The gate is RED at the base on the
structure-comment leg (and would RED on the cap: `send` at 29).

### AC5 — both lanes: the standing guards + the frozen scope (gates `scope-docs`, `suite-par`, `wire-golden`, `seam-bench`, `oracle-pins`)

Scope: the working-tree delta vs the base `2c1b60c` (tracked + untracked,
the disposable `t123cache/` scratch excluded) is INSIDE the frozen 9-path
touch set — transport 4 + cadence 5, no shared file (the
lane-separation law asserted in the gate); the MUST-NOT list is
byte-identical to the base (the other mcp seams stdio/config/client/
jsonrpc/tool, `session_sink.rb`, `exa_client.rb`, the gem lock, the
gems); the frozen markers + both declared moves present; the old
live-leg name gone. Standing: the full parallel suite green and
count-agnostic (0F/0E, coverage runs==enum, wall ≤ 150 s), the wire
digests + session golden exact at the canonical seat, the seam-bench
sentinel, the oracle pins. The gate is RED at the base on the
accessor-marker leg (the probe-staged arm: all GREEN).

**Judging notes (frozen).** Judge each lane against its CONTRACT, not
byte-against the probe (`probe/I123-pr34-review-fixes` @ `e8f3ac3` is one
valid shape; the reference delta is `git diff 2c1b60c e8f3ac3` — LOCAL,
at `tmp/i123/wt`, tear down post-integration). The error-class swap for
timed-out/hung POSTs (the Net::HTTP family → the async timeout family)
is sanctioned runtime mechanics — the pi-carried message bytes are the
contract, and no pin asserts a transport-internal timeout class. The two
declared pin moves (the live leg's re-seat to the skip outcome; the
architect_loop description pin's re-seat) preserve discrimination and
carry their coverage argument in the Grounds §3 — the judge ratifies
them with OQ-3.

## The frozen gates (verbatim from the arch file's ```gates block — yours first, then the shared/standing five)

- id: transport-async-wire
  ac: AC1
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(transport) — the MCP Streamable HTTP transport rides the app's
    # async-http stack (the owner PR-34 review item 2): Net::HTTP is GONE
    # from lib/tart/mcp/ (the fast-llm gem's one runtime is the app's wire;
    # models/listing.rb is the house pattern), async/http is the transport's
    # one client, the I122 pin set passes COLD and un-weakened (13 held pins
    # + the 2 NEW bounded-wire regression pins — both-arms legs: a RED here
    # means the conversion regressed a timeout law or a carried byte), the
    # launcher pins are untouched, and the rig stays hermetic (the fixture
    # binds loopback only). Base RED class: net/http required in
    # lib/tart/mcp/http.rb (grep hit).
    fail() { echo "FAIL transport-async-wire: $1"; exit 1; }
    if grep -rn "net/http" lib/tart/mcp/ >/dev/null 2>&1; then
      fail "Net::HTTP still referenced under lib/tart/mcp/ (the owner review item 2)"
    fi
    grep -q 'require "async/http"' lib/tart/mcp/http.rb || fail "async/http is not the transport requirement"
    grep -q "Async::HTTP::Client" lib/tart/mcp/http.rb || fail "the Async::HTTP client is missing from the transport"
    grep -q 'TCPServer.new("127.0.0.1"' test/support/mcp_http_echo_server.rb || fail "the fixture no longer binds loopback only (hermeticity)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] || { printf '%s\n' "$out" | tail -4; fail "the mcp_http pin set is not a clean 0F/0E run"; }
    [ "$runs" -ge 15 ] || fail "the mcp_http pin set weakened (runs=$runs want >= 15: 13 held + 2 new)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb -n "/stalled_get_stream|slow_sse_reply/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ "$runs" = "2" ] || fail "the two bounded-wire regression pins did not run clean (runs=$runs want 2)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_test.rb 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ -n "$runs" ] && [ "$runs" -ge 25 ] || fail "the launcher pin set is not a clean >= 25-run hold"
    echo "TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback"
  expect:
    exit_code: 0
    stdout_match: TRANSPORT_ASYNC_WIRE_OK
- id: transport-decomp
  ac: AC2
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I123 AC(transport) — idiomatic decomposition (the owner PR-34 review
    # item 1): every method definition in lib/tart/mcp/http.rb fits the
    # frozen cap of at most 20 CODE lines (blank and full-line comment lines
    # excluded; the def line through its matching end), the SSE
    # line-parsing machinery stays its own class in the file, and the file's
    # structure comment stays truthful (it names the async-http wire — no
    # stale Net::HTTP description). Measured arms: base max 29 code lines
    # (send) -> RED; the reference delivered arm max 18.
    fail() { echo "FAIL transport-decomp: $1"; exit 1; }
    grep -q "class SseParser" lib/tart/mcp/http.rb || fail "the SSE parsing machinery is not its own class in the file"
    grep -q "async-http stack" lib/tart/mcp/http.rb || fail "the structure comment does not name the async-http stack (truthfulness)"
    rb=$(mktemp /tmp/t123dec.XXXXXX)
    ruby - > "$rb" 2>&1 <<'RUBY'
    lines = File.readlines("lib/tart/mcp/http.rb")
    bad = []
    count = 0
    max = 0
    i = 0
    while i < lines.length
      if lines[i] =~ /^\s*def /
        count += 1
        start = i
        depth = lines[i][/^\s*/].length
        j = i + 1
        j += 1 while j < lines.length && !(lines[j] =~ /^\s*end\b/ && lines[j][/^\s*/].length == depth)
        code = lines[start..j].count { |l| l !~ /^\s*(#|\s*$)/ }
        max = code if code > max
        bad << [code, lines[i].strip] if code > 20
        i = j + 1
      else
        i += 1
      end
    end
    if bad.any?
      bad.sort_by { |b| -b[0] }.each { |code, name| puts "OVER_CAP #{name} code=#{code} (cap 20)" }
      exit 1
    end
    puts "DECOMP_MEASURE methods=#{count} max_code_lines=#{max} cap=20"
    RUBY
    rc=$?
    cat "$rb"
    rm -f "$rb"
    [ "$rc" -eq 0 ] || { echo "FAIL transport-decomp: a method exceeds the 20-code-line cap (see OVER_CAP above)"; exit 1; }
    echo "TRANSPORT_DECOMP_OK cap=20_code_lines sse_parser=own_class structure_comment=truthful"
  expect:
    exit_code: 0
    stdout_match: TRANSPORT_DECOMP_OK

- id: scope-docs
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I123 AC — scope + the frozen lists, judged from the tree itself.
    # (a) the working-tree delta vs the base 2c1b60c (tracked diff +
    # untracked files, the disposable t123cache/ scratch excluded) is INSIDE
    # the frozen 9-path touch set — transport 4 + cadence 5, NO shared file
    # (the lanes must not touch each other's files); (b) the MUST-NOT list
    # is byte-identical to the base (the other mcp seams stdio/config/
    # client/jsonrpc/tool — http.rb-local decomposition only, the
    # OUT-OF-SCOPE Net::HTTP sites session_sink + exa_client, the gem lock,
    # the gems); (c) the frozen content markers + the two declared moves
    # (the live-leg re-seat, the description-pin re-seat) are present and
    # the old live-leg name is gone.
    BASE=2c1b60c
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    transport_touch="lib/tart/mcp/http.rb test/mcp_http_test.rb test/mcp_test.rb test/support/mcp_http_echo_server.rb"
    cadence_touch="lib/tart/tools/architect_compact.rb lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/agent/loop.rb test/architect_loop_test.rb"
    touch_set="$transport_touch $cadence_touch"
    for f in $transport_touch; do
      for t in $cadence_touch; do [ "$f" = "$t" ] && fail "the touch lists overlap on $f (the lane-separation law)"; done
    done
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
    git diff --quiet "$BASE" -- lib/tart/mcp/stdio.rb lib/tart/mcp/config.rb lib/tart/mcp/client.rb lib/tart/mcp/jsonrpc.rb lib/tart/mcp/tool.rb lib/tart/session_sink.rb lib/tart/tools/support/exa_client.rb Gemfile Gemfile.lock gems \
      || fail "a MUST-NOT file moved vs $BASE (the frozen list: the other mcp seams, session_sink, exa_client, the gem lock, the gems)"
    grep -q "def context_usage" lib/tart/agent/loop.rb || fail "the usage accessor marker is missing"
    grep -q "Async::HTTP::Client" lib/tart/mcp/http.rb || fail "the async-http wire marker is missing"
    grep -q "test_live_cadence_call_after_first_child_launch_skips_under_threshold" test/architect_loop_test.rb \
      || fail "the declared live-leg move is missing"
    grep -q "call architect_compact after each child launch, never before the first (the tool self-guards on context size)" test/architect_loop_test.rb \
      || fail "the declared description-pin re-seat is missing"
    grep -q "test_live_compaction_after_first_child_launch_carries_the_playbook" test/architect_loop_test.rb \
      && fail "the old live-leg name survives (the declared rename)"
    echo "SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC7 (carried) — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t123cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t123cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T123_CACHE:-$PWD/t123cache}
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
    echo "SUITE_PAR_OK arm=pr34-review-fixes runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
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
    TM=$(mktemp -d /tmp/t123tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t123-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t123-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t123-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t123-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t123-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t123sg.XXXXXX)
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

## Effort call

- Effort HIGH, one builder, this single lane. The conversion is a
  self-contained rework of one file with a pre-verified reference arm; the pins
  are hermetic and fixture-driven. No cross-lane coordination — the cadence
  lane's files are simply not yours.

### cadence

# I123 pr34-review-fixes — lane `cadence` (repo tart)

You are the builder for ONE lane of iteration `pr34-review-fixes`: port the
threshold-guarded `architect_compact` cadence from the workflow oracle into
tart's driver-mode surface (the owner's PR-#34 review item 3, supervisor
ruling B: the FULL oracle commit — the context-size self-guard, the playbook
re-send after every compaction, and BOTH tool-description updates). The OTHER
lane of this iteration (`transport`) reworks the MCP Streamable HTTP transport
onto async-http — its four files are NOT yours. Your lane worktree is cut at
`project/pi-1.6-merge` @ `2c1b60c` (the PR #34 head, = origin); your
deliverable is the WORKING-TREE state of that worktree. fast-llm stays FROZEN;
no new gems. The ORACLE is `repos/pi-extensions/architect-loop.ts` @
`6576da6` (READ-ONLY — the space checkout
`/Users/eric/architect/spaces/20261009-pi-port/repos/pi-extensions` sits at
exactly that commit; never modify it, never commit there) plus its
`test/loop.test.ts` for the test shape. NO PUSH — the driver pushes
post-verdict.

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
`/Users/eric/architect/spaces/20261009-pi-port/build/I123-pr34-review-fixes-cadence/report.md`
(an absolute path OUTSIDE your worktree; create the directory if absent).

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/reset/…). `git status`, `git diff`, `git log`, `git show` are
  allowed (reads). Leave the worktree DIRTY (uncommitted); never stage, never
  commit — the CLI owns commits. NEVER modify `repos/pi`, `repos/pi-extensions`
  (the READ-ONLY oracle), `build/pi-oracle-v1.6.0`, `repos/fast-llm`, the fork
  repo, the space's files, or any remote. **NO PUSH** — the driver pushes the
  branch post-verdict (owner-sanctioned).
- **No test deleted or weakened** — the two declared pin moves (the live leg's
  re-seat to the skip outcome; the description pin's re-seat to the 6576da6
  sentence) are RE-SEATS that preserve discrimination, not deletions; every
  I95/I121 leg that does not move stays byte-unchanged.
- **Byte-carried strings** — the oracle's three skip texts, the two updated
  tool descriptions, and the playbook `Compaction:` paragraph wording are
  carried verbatim (tart-adapted ONLY where the I95 port already adapts);
  the en-US comma-grouped numbers are pi's `toLocaleString("en-US")` shape.
- **Lanes must not touch each other's files** — the `transport` lane's four
  paths (`lib/tart/mcp/http.rb`, `test/mcp_http_test.rb`, `test/mcp_test.rb`,
  `test/support/mcp_http_echo_server.rb`) are outside your boundary; the scope
  gate asserts the disjointness.
- `lib/tart/agent/loop.rb` may change ONLY by the public `context_usage`
  read-accessor — no scheduling changes, no new emission points (the loop's
  `:compaction` emission at :699 predates this iteration; you CONSUME it,
  never modify it).
- PHASE 0 FIRST (below): reply with your plan and EVERY disagreement before any
  code change; cite real files in this repo.
- House style: the smallest change that does the job; tests terse, exercising
  public behavior, INJECTED env hashes (never `ENV` in units), no live API, no
  wall-clock asserts beyond generous belts; every long command an explicit
  timeout.

## May touch (the frozen 5-path set — exactly; `architect verify` enforces it)

```
lib/tart/tools/architect_compact.rb   (the driving self-guard + the 6576da6 description)
lib/tart/architect_loop.rb            (the threshold functions + the re-send hook + the playbook wording)
lib/tart/tools/architect_loop.rb      (the tool-description sentence update)
lib/tart/agent/loop.rb                (ONLY the public context_usage read-accessor)
test/architect_loop_test.rb           (the pins: unit + guard + re-send + accessor + the live re-seat)
```

## Must NOT touch (byte-identical to `2c1b60c`)

- The OTHER lane's four files: `lib/tart/mcp/http.rb`, `test/mcp_http_test.rb`,
  `test/mcp_test.rb`, `test/support/mcp_http_echo_server.rb`.
- The other mcp seams and the OUT-OF-SCOPE `Net::HTTP` sites:
  `lib/tart/mcp/stdio.rb`, `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`,
  `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb`, `lib/tart/mcp.rb`,
  `lib/tart/session_sink.rb`, `lib/tart/tools/support/exa_client.rb`.
- `lib/tart/hooks.rb` (the seam you CONSUME — `Hooks#on` already normalizes
  symbol/String channels, hooks.rb:54-56; `send_next_turn` already exists),
  `lib/tart/compaction.rb` (the I29/I31 estimate seam you READ —
  `estimate_context_tokens` at :181), `lib/tart/subagents/**` (the I47
  send_next_turn precedent is a CITATION, not a file to touch).
- `Gemfile`/`Gemfile.lock`/`tart.gemspec`/gem versions; `gems/**` (fast-llm
  FROZEN); `bench/`, `Rakefile`; every wire/session golden literal; the
  tui-split-rig; every file outside the frozen touch set.
- Do NOT invent estimation machinery (the guard reads the loop's REAL estimate
  via the existing seam); do NOT add scheduling behavior to the loop; do NOT
  touch the print boot, the settings ladder, the `.tart/agents` generator, the
  flipper, or any space file.

## Measured spec-time facts (the delivered arm is PRE-VERIFIED at the probe — match it)

- A reference implementation + the full pin set was executed at the LOCAL probe
  `probe/I123-pr34-review-fixes` @ `e8f3ac3` (worktree `tmp/i123/wt` in the
  space, i.e. `/Users/eric/architect/spaces/20261009-pi-port/tmp/i123/wt`).
  **REFERENCE ONLY — consultable, never checkout-and-copy**: read it with
  `git -C /Users/eric/architect/spaces/20261009-pi-port/tmp/i123/wt diff 2c1b60c e8f3ac3 -- lib/tart/tools/architect_compact.rb lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/agent/loop.rb test/architect_loop_test.rb`
  (or `git show e8f3ac3:<path>`). You build in YOUR OWN worktree from the base
  `2c1b60c`, and you must be able to DEFEND EVERY LINE you ship — the CONTRACT
  below governs; the probe is one valid shape, not a byte target. The probe's
  reference delta touches 5 paths — exactly your touch set.
- Measured at the probe arm (all NINE frozen gates GREEN at the canonical
  seat): `CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true
  skip_texts=3 wordings=carried re_send=hooked accessor=context_usage`;
  `CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted
  skip_text_to_driver=regex wake_history=uncompacted`; `SUITE_PAR_OK
  arm=pr34-review-fixes runs=1856` (0F/0E/5S; = the base 1845 + 11 new pins
  across BOTH lanes — 9 yours, 2 the transport lane's; counts are FINDINGS,
  never targets).
- At the BASE `2c1b60c` (the rehearsal seat, re-confirmed cold 2026-11-24):
  `SUITE_PAR_OK runs=1845` (0F/0E/5S, wall 81 s); `test/architect_loop_test.rb`
  = **29 runs, 498 assertions, 0F/0E/0S**; your two gates RED with the declared
  discriminators ("the threshold unit legs: runs=0 want >= 2" / "the re-seated
  live leg is missing"). Your arm turns YOUR two gates GREEN with nothing else
  red; expect ≈38 runs in `test/architect_loop_test.rb` (29 + your 9 pins) and
  ≈1854 suite runs at YOUR lane seat (1845 + your 9 pins).
- The oracle's own threshold unit legs (mirror them exactly):
  `compactionThreshold`: 1_000_000→150_000; 900_000→150_000; 200_000→150_000;
  1_100_000→165_000; 2_000_000→300_000. `shouldCompact`: nil/0/150_000 refute;
  150_001/400_000/300_001 assert; 250_000@2M refute.
- The wire golden is EXACT at the reference arm (measured) — the architect
  tools are NOT in the rig's boot loadout, so your description updates do not
  move the digests. At a LANE-shaped seat the wire-golden BODY red is the
  recorded I105-F9 `<cwd>` pointer class (TOOLS/params/session exact) — quote
  it in your report, do NOT chase or amend it; the judge re-proves at the
  canonical seat.

## Hazards (read first)

1. The ORACLE line map (all cites at `repos/pi-extensions/architect-loop.ts` @
   `6576da6` — re-verify in PHASE 0): constants :456-458 (`COMPACT_FLOOR_TOKENS
   = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`), `compactionThreshold` :463
   (`Math.max(floor, Math.floor(0.15 * window))`), `shouldCompact` :470
   (strictly over; null tokens never), the driving-guard branch + the three
   skip texts :753-781, the updated `architect_compact` description :727-737,
   the `architect_loop` sentence :684-687, the playbook `Compaction:` paragraph
   :561, the `session_compact` re-send hook :635-644
   (`sendMessage({customType: "architect-driver-playbook", content,
   display: false}, {triggerTurn: false})`), and `test/loop.test.ts` for the
   unit-leg shape.
2. **The live-leg collision (the declared pin move):** the existing live leg
   `test_live_compaction_after_first_child_launch_carries_the_playbook` drives
   a REAL `Agent::Loop` whose toy context is ~15 tokens — under the 150k floor
   NO real compaction can fire through the guard on that harness (the floor is
   never under 150k). The live leg RE-SEATS to the skip outcome: rename to
   `test_live_cadence_call_after_first_child_launch_skips_under_threshold`,
   stage the window via `build_live_harness`'s ADDITIVE `context_window:`
   kwarg (default nil = the I95 legs' unresolvable-window shape,
   byte-unchanged), and assert: no summarization request, the skip text back
   to the driver as the k3 tool result (regex: the real estimate + the staged
   window + the 150,000 threshold), the original prompt intact through the
   completion wake. The playbook-carry chain keeps its coverage elsewhere:
   `test_pending_manual_compaction_replaces_and_drains_first_at_the_post_run_point`
   (real loop, custom instructions through the post-run drain),
   `test_compact_threads_custom_instructions_through_the_seam` (pi's exact
   carry bytes), and your NEW over-threshold tool leg.
3. **The description-pin re-seat:** `test/architect_loop_test.rb:637` asserts
   the OLD architect_loop sentence ("call architect_compact only after a child
   launch, never before the first"); re-seat it to the 6576da6 sentence
   ("call architect_compact after each child launch, never before the first
   (the tool self-guards on context size)"). The pins at :477 ("call the
   architect_compact tool after every child launch") and :479 (the port note)
   HOLD through the reword — the oracle's new paragraph contains both
   fragments (verified at spec time; your reword must keep them true).
4. `resolved_context_window` is PRIVATE on `Agent::Loop` (:635; explicit kwarg
   → `<IDENTITY>_CONTEXT_WINDOW` env → `chat.model.context_window` → nil) —
   the public `context_usage` accessor calls it INTERNALLY. Return nil when it
   is not a positive Integer (unmeasurable — the guard skips); else
   `{tokens:, context_window:, percent:}` with tokens from
   `Compaction.estimate_context_tokens(@chat.messages, tools: @chat.tools)`
   and percent rounded.
5. `Hooks#on` normalizes symbol/String channels onto ONE table (hooks.rb:54-56)
   — `hooks.on(:compaction)` catches the loop's existing
   `emit(type: :compaction, …)` (agent/loop.rb:699). The re-send rides the
   PROVEN I47 seam: `hooks.send_next_turn(custom_type:
   "architect-driver-playbook", content:, display: false)` — the exact shape
   `subagents/supervisor.rb:610-615` already uses (a citation, not a file to
   touch). While driving, EVERY compaction (the cadence's own AND the loop's
   auto-compaction alike) re-queues the playbook; not driving re-sends nothing.
   The hook lives inside `ArchitectLoop.register` — ~8 lines, no new seams.
6. The skip texts need en-US COMMA-GROUPED numbers (pi
   `toLocaleString("en-US")` — 90_000 → "90,000"); a ~10-char Ruby helper
   (`int.to_s.reverse.gsub(/(\d{3})(?=\d)/, '\1,').reverse` or the
   house-consistent form). Carry the oracle's `usage.percent ?? "?"`
   placeholder for the nil-percent leg.
7. The old-behavior compatibility gates stay: a loop WITHOUT
   `request_manual_compaction` → the existing ctx.compact guard text,
   byte-unchanged (architect_compact.rb:51-54 today); a driving loop WITHOUT
   the usage seam (the older-pi-build analog) → the OLD always-compact
   behavior via the `respond_to?` gate.
8. The live leg spawns REAL `bin/tart -p` children — a transient cold failure
   RE-RUNS COLD before you report it (the standing practice); never weaken the
   leg to dodge a flake.
9. /bin/sh has no `set -e`; no `case` inside `$( )`; heredoc terminators at
   column 0; an APOSTROPHE inside a single-quoted `ruby -e` body terminates
   the shell quote (`sh -n` catches it).
10. The suite is PARALLEL-ONLY; `t123cache/` is disposable scratch (delete it
    before reporting if it exists). Do NOT `git commit` (a signed commit hangs
    without the agent socket; you never commit anyway).

## Verification (exact — run from your lane worktree)

- Your lane's cold file (the cadence-guard gate legs):
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb`
  → a clean run, 0 failures, 0 errors (expect ≈38 runs = the base 29 + your 9
  pins; the count is a FINDING).
- The three name-filter legs (the gate's exact filters):
  `… -n "/compaction_threshold_is|should_compact_never/"` → **≥ 2** runs clean;
  `… -n "/skips_below_the_threshold|skips_unmeasurable_usage|skips_nil_tokens_with|over_the_threshold_compacts_with|not_driving_is_unconditional/"` → **≥ 5** runs clean;
  `… -n "/resends_the_driver_playbook|context_usage_reads/"` → **≥ 2** runs clean.
- The live skip leg by name (spawns REAL children):
  `… -n "/test_live_cadence_call_after_first_child_launch_skips_under_threshold/"` → **exactly 1** run clean.
- Full suite (~80 s): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`;
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=N … failures=0 errors=0` + `COVERAGE_OK runs=N enum=N`
  + wall ≤ 150 s (expect ≈1854 at your seat; the count is a FINDING).
- `env -u BUNDLE_GEMFILE bundle exec ruby bench/seam_bench.rb` → `SEAM_BENCH_OK`.
- The frozen gates live in the Acceptance Criteria below, verbatim — the judge
  re-runs them (the wire-golden BODY and the scope-docs cross-lane markers are
  judged at the integrated/canonical seat; quote your lane-seat outcomes, never
  amend the gates). Your report reproduces the per-file command outputs and the
  suite summary line.

## Rulings you inherit (do not re-litigate; PHASE 0 may still flag conflicts)

- **The supervisor ruling (B) is binding**: the FULL 6576da6 port — threshold
  guard + the playbook re-send after every compaction + BOTH tool-description
  updates. The re-send rides ONLY the measured seams (`hooks.on(:compaction)`
  → `hooks.send_next_turn`, custom_type `"architect-driver-playbook"`,
  display false); `agent/loop.rb` stays untouched EXCEPT the usage/
  context-window read-accessor; `lib/tart/tools/architect_loop.rb` (the tool
  description sentence) is IN your touch set by the ruling.
- The two declared pin moves (the live leg's re-seat; the description pin's
  re-seat) preserve discrimination and carry their coverage argument in the
  spec's Grounds — build them as declared, never as deletions.

## The frozen Specification (verbatim from the arch file)

## Objective

Land the owner's three PR-#34 review fixes as one iteration on `project/pi-1.6-merge` @ `2c1b60c` (BRIEF §8 exact parity; BRIEF §5 for the itemized mechanics swaps): (a) **lane `transport`** — rework `lib/tart/mcp/http.rb` onto the app's async-http stack (the fast-llm gem's one runtime; `models/listing.rb` the house pattern) while decomposing its long methods into idiomatic single-purpose units (owner items 1+2); (b) **lane `cadence`** — port the 6576da6 threshold-guarded `architect_compact` cadence into tart's driver-mode surface (owner item 3, supervisor ruling B: the full commit — the guard, the playbook re-send after every compaction, both tool-description updates). Both lanes preserve behavior: every I122 pin passes un-weakened, pi-carried strings stay byte-carried, the hermetic rig stays hermetic, the I107 reactor-seat law holds.

## Base, lanes, and driver notes (exact)

- Base `project/pi-1.6-merge` @ `2c1b60c` (= local = origin). Integrate lands on the branch tip. **NO PUSH** during the loop — the driver pushes post-verdict (owner-sanctioned).
- TWO lanes, repo tart, touch sets DISJOINT (the lane-separation law; the scope-docs gate asserts it):

```lanes
  - name: transport
    repo: tart
    touch:
      - lib/tart/mcp/http.rb
      - test/mcp_http_test.rb
      - test/mcp_test.rb
      - test/support/mcp_http_echo_server.rb
  - name: cadence
    repo: tart
    touch:
      - lib/tart/tools/architect_compact.rb
      - lib/tart/architect_loop.rb
      - lib/tart/tools/architect_loop.rb
      - lib/tart/agent/loop.rb
      - test/architect_loop_test.rb
```

- Lane `transport` may touch `test/mcp_test.rb` ONLY if the transport surface it exercises moves (the reference did not need it); `test/support/mcp_http_echo_server.rb` is a test-side server, touched only for the two new bounded-wire toggles. Lane `cadence` may touch `lib/tart/agent/loop.rb` ONLY for the public `context_usage` read-accessor — no scheduling changes, no new emission points.
- Verification gate: `bundle exec rake test:par` (CI's gate), full suite green at integrate (base 1845; the count is a FINDING, never a target — the reference arm measured 1856 = +11 pins). Per-lane cold runs: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/mcp_http_test.rb` (transport) / `… test/architect_loop_test.rb` (cadence).

## Lane `cadence` — the 6576da6 port (ruling B: the full commit)

**L1. The threshold functions (`lib/tart/architect_loop.rb`).** `COMPACT_FLOOR_TOKENS = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`, `compaction_threshold(window) = max(150_000, (0.15 * window).floor)`, `should_compact?(tokens, window)` = strictly over, nil tokens never — module functions mirroring the oracle's exports, unit-pinned with the oracle's exact legs (`1_000_000→150_000; 900_000→150_000; 200_000→150_000; 1_100_000→165_000; 2_000_000→300_000`; nil/0/150_000 refute, 150_001/400_000/300_001 assert, 250_000@2M refute).

**L2. The driving self-guard (`lib/tart/tools/architect_compact.rb`).** While driving AND the loop exposes the usage seam: `usage.nil?` → skip text 1; over threshold → the existing playbook-carrying schedule (byte-unchanged); under threshold → skip text 3 (tokens, percent-or-"?", window, threshold); nil tokens → skip text 2. A skip schedules NOTHING. The three skip texts are pi's byte-carried strings with en-US comma-grouped numbers (pi `toLocaleString("en-US")`). Not driving → plain compaction, byte-unchanged. A loop WITHOUT `request_manual_compaction` → the existing ctx.compact guard text, byte-unchanged. A driving loop WITHOUT the usage seam (the older-pi-build analog) → the old always-compact behavior (the respond_to? gate).

**L3. The usage accessor (`lib/tart/agent/loop.rb` — the ONLY sanctioned delta).** Public `context_usage`: nil when `resolved_context_window` is not a positive Integer (unmeasurable — the guard skips); else `{tokens:, context_window:, percent:}` with tokens from `Compaction.estimate_context_tokens(@chat.messages, tools: @chat.tools)` (the I29/I31 seam — no new estimation machinery) and percent rounded. No scheduling changes, no new emissions.

**L4. The re-send hook (`lib/tart/architect_loop.rb#register`).** `hooks.on(:compaction)`: while driving, EVERY compaction (the cadence's own and the loop's auto-compaction alike) re-queues the playbook via `hooks.send_next_turn(custom_type: "architect-driver-playbook", content: @driver_playbook_text, display: false)` — pi's session_compact hook on the proven I47 seam; not driving re-sends nothing. The loop's `:compaction` emission (agent/loop.rb:699) is consumed, never modified.

**L5. The carried wordings.** The `architect_compact` DESCRIPTION carries the oracle's 6576da6 text verbatim (the re-send sentence + the threshold self-guard sentence + both never-compact laws + "No parameters."); the `architect_loop` tool DESCRIPTION carries the updated sentence ("call architect_compact after each child launch, never before the first (the tool self-guards on context size)"); the playbook `Compaction:` paragraph carries the oracle's :561 wording (the self-guard sentence + "it is re-sent into the session after every compaction") with the I95 port note retained and extended with the re-send mechanics. The existing pins at `:477`/`:479` hold through the reword.

**L6. The pins (`test/architect_loop_test.rb`).** The oracle's `loop.test.ts` threshold legs mirrored: the two unit families (L1); the guard legs — skip-below (90k/1M → text 3 with "90,000"/"150,000"; 250k/2M → "300,000"), skip-unmeasurable (nil → text 1), skip-nil-tokens (text 2 + the "?"-percent leg), over-threshold compacts with the playbook, not-driving unconditional under threshold; the re-send leg (not driving → nothing queued; driving → the exact next-turn queue entry); the accessor leg (real loop: no window → nil; a staged window → the estimate/percent shape). **The declared pin move:** the live leg re-seats to the skip outcome (`build_live_harness`'s additive `context_window:` kwarg stages 1_000_000) — no summarization request, the skip text back as the k3 tool result (regex: the real estimate + the staged window + the 150,000 threshold), the original prompt intact through the completion wake; the description pin re-seats to the 6576da6 sentence. The I95/I121 legs that do not move stay byte-unchanged.

## Frozen expectations (do not redesign)

- The error-class swap for a timed-out/hung POST (Net::HTTP's family → the async timeout family) is runtime mechanics, NOT a behavioral deviation — the pi-carried messages are the contract; no test pins a transport-internal timeout class.
- The reference arm (the pre-verified shape): probe `probe/I123-pr34-review-fixes` @ `e8f3ac3`, delta = 8 of the 9 touch paths (INSIDE the frozen set; `test/mcp_test.rb` untouched), all nine gates GREEN at the canonical seat, `SUITE_PAR runs=1856` (0F/0E/5S).

## Named exclusions (Constraints, itemized)

- **Must NOT change:** `lib/tart/mcp/stdio.rb`, `lib/tart/mcp/config.rb`, `lib/tart/mcp/client.rb`, `lib/tart/mcp/jsonrpc.rb`, `lib/tart/mcp/tool.rb` (http.rb-local decomposition only), `lib/tart/session_sink.rb`, `lib/tart/tools/support/exa_client.rb` (the OUT-OF-SCOPE Net::HTTP sites), the fast-llm gem, `Gemfile`/`Gemfile.lock` (async-http already locked — no new gems), `test/support/mcp_echo_server.rb` (the stdio fixture, byte-held), every file outside the frozen touch sets.
- No test deleted or weakened (the two declared pin moves are re-seats that preserve discrimination — L6); no network in tests (loopback fixtures only); no new gem dependencies; no README/CHANGELOG requirement; no boot-seat behavior changes; NO PUSH.

## The frozen Acceptance Criteria (verbatim from the arch file — your lane: AC3 + AC4; AC5's scope/standing gates judge the integration)

### AC3 — lane `cadence`: the threshold guard + the carried wordings + the re-send (gate `cadence-guard`)

The oracle's threshold math is unit-pinned with pi's exact legs
(`compaction_threshold` 5 rows, `should_compact?` 7 rows — floors ≥ 2
runs on the filtered legs); the driving-guard legs run clean (≥ 5:
skip-below with the comma-grouped numbers, skip-unmeasurable,
skip-nil-tokens + the "?"-percent, over-threshold compacts with the
playbook, not-driving unconditional); the re-send + accessor legs run
clean (≥ 2). The carried wordings are greppable in the lib: the
`COMPACT_FLOOR_TOKENS = 150_000` + `COMPACT_WINDOW_FRACTION = 0.15`
constants; the `def context_usage` accessor on the loop; the
`architect-driver-playbook` re-send hook; the 6576da6 sentences in the
`architect_compact` description (the re-send sentence + the
threshold-self-guard sentence), the `architect_loop` tool sentence, and
the playbook `Compaction:` paragraph (the self-guard + re-send
sentences); the `architect_compact: skipped` texts. The gate is RED at
the base with runs=0 on the first leg.

### AC4 — lane `cadence`: the live skip leg (gate `cadence-live-skip`)

The re-seated live leg exists by name
(`test_live_cadence_call_after_first_child_launch_skips_under_threshold`)
and runs clean as a single filtered pin: on a REAL driver session with
a staged 1,000,000-token window, the post-child-launch cadence call is a
skipped no-op live — no summarization request, the skip text back to the
driver as the k3 tool result (regex over the real estimate + the staged
window + the 150,000 threshold), the original prompt intact through the
completion wake. The gate is RED at the base (the renamed leg does not
exist — the declared pin move). A transient cold failure of the
child-spawning leg re-runs cold before adjudicating (the standing
practice).

### AC5 — both lanes: the standing guards + the frozen scope (gates `scope-docs`, `suite-par`, `wire-golden`, `seam-bench`, `oracle-pins`)

Scope: the working-tree delta vs the base `2c1b60c` (tracked + untracked,
the disposable `t123cache/` scratch excluded) is INSIDE the frozen 9-path
touch set — transport 4 + cadence 5, no shared file (the
lane-separation law asserted in the gate); the MUST-NOT list is
byte-identical to the base (the other mcp seams stdio/config/client/
jsonrpc/tool, `session_sink.rb`, `exa_client.rb`, the gem lock, the
gems); the frozen markers + both declared moves present; the old
live-leg name gone. Standing: the full parallel suite green and
count-agnostic (0F/0E, coverage runs==enum, wall ≤ 150 s), the wire
digests + session golden exact at the canonical seat, the seam-bench
sentinel, the oracle pins. The gate is RED at the base on the
accessor-marker leg (the probe-staged arm: all GREEN).

**Judging notes (frozen).** Judge each lane against its CONTRACT, not
byte-against the probe (`probe/I123-pr34-review-fixes` @ `e8f3ac3` is one
valid shape; the reference delta is `git diff 2c1b60c e8f3ac3` — LOCAL,
at `tmp/i123/wt`, tear down post-integration). The error-class swap for
timed-out/hung POSTs (the Net::HTTP family → the async timeout family)
is sanctioned runtime mechanics — the pi-carried message bytes are the
contract, and no pin asserts a transport-internal timeout class. The two
declared pin moves (the live leg's re-seat to the skip outcome; the
architect_loop description pin's re-seat) preserve discrimination and
carry their coverage argument in the Grounds §3 — the judge ratifies
them with OQ-3.

## The frozen gates (verbatim from the arch file's ```gates block — yours first, then the shared/standing five)

- id: cadence-guard
  ac: AC3
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(cadence) — the 6576da6 threshold port (the owner PR-34 review
    # item 3, supervisor ruling B: the full commit): the threshold functions
    # (max(150k tokens, 15% of the window), strictly-over), the driving-guard
    # legs with pi's three skip texts byte-carried (tart-shaped numbers via
    # the en-US comma grouping), the carried wordings (the architect_compact
    # description re-send + threshold sentences, the architect_loop tool
    # sentence, the playbook Compaction paragraph), the playbook re-send hook
    # (hooks.on(:compaction) -> send_next_turn, the I47 seam), and the
    # context_usage read-accessor on the real loop. Base RED class: none of
    # it exists (runs=0 on the filtered legs, strings absent).
    fail() { echo "FAIL cadence-guard: $1"; exit 1; }
    run_leg() {
      floor=$1; filter=$2; label=$3
      out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n "$filter" 2>&1)
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
      [ -n "$runs" ] || { printf '%s\n' "$out" | tail -4; fail "$label: no clean 0F/0E run line"; }
      [ "$runs" -ge "$floor" ] || fail "$label: runs=$runs want >= $floor"
    }
    run_leg 2 "/compaction_threshold_is|should_compact_never/" "the threshold unit legs"
    run_leg 5 "/skips_below_the_threshold|skips_unmeasurable_usage|skips_nil_tokens_with|over_the_threshold_compacts_with|not_driving_is_unconditional/" "the driving-guard legs"
    run_leg 2 "/resends_the_driver_playbook|context_usage_reads/" "the re-send + accessor legs"
    grep -q "COMPACT_FLOOR_TOKENS = 150_000" lib/tart/architect_loop.rb || fail "the 150k floor constant is missing"
    grep -q "COMPACT_WINDOW_FRACTION = 0.15" lib/tart/architect_loop.rb || fail "the 15% window fraction constant is missing"
    grep -q "def context_usage" lib/tart/agent/loop.rb || fail "the usage read-accessor is missing from the loop (I29/I31 seams)"
    grep -q 'custom_type: "architect-driver-playbook"' lib/tart/architect_loop.rb || fail "the compaction re-send hook is missing"
    grep -q "call architect_compact after each child launch, never before the first (the tool self-guards on context size)" lib/tart/tools/architect_loop.rb \
      || fail "the architect_loop tool description sentence was not carried (the 6576da6 wording)"
    grep -q "the playbook is re-sent into the session after any compaction; everything else is recoverable from disk" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description re-send sentence was not carried"
    grep -q "a call with the context under the compaction threshold" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description threshold sentence was not carried (first half)"
    grep -q "(max(150k tokens, 15% of the context window)) is a skipped no-op" lib/tart/tools/architect_compact.rb \
      || fail "the architect_compact description threshold sentence was not carried (second half)"
    grep -q "the tool self-guards on context size, so a call under the compaction threshold is a cheap no-op: keep the cadence, never measure tokens yourself" lib/tart/architect_loop.rb \
      || fail "the playbook Compaction paragraph was not carried"
    grep -q "it is re-sent into the session after every compaction" lib/tart/architect_loop.rb \
      || fail "the playbook re-send sentence was not carried"
    grep -q "architect_compact: skipped" lib/tart/tools/architect_compact.rb || fail "the skip texts are missing"
    echo "CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage"
  expect:
    exit_code: 0
    stdout_match: CADENCE_GUARD_OK
- id: cadence-live-skip
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I123 AC(cadence) — the LIVE re-seated leg (the I123 declared pin
    # move): after a child launch the driver calls architect_compact on a
    # REAL session with a measured 1,000,000-token window — under the 150k
    # floor the call is a skipped no-op live: no summarization request, the
    # skip text back to the driver as the tool result, the original prompt
    # intact through the completion wake. (The playbook-carry chain keeps its
    # real-loop coverage: the post-run drain test + the over-threshold tool
    # leg.) Base RED class: runs=0 (the renamed leg does not exist).
    fail() { echo "FAIL cadence-live-skip: $1"; exit 1; }
    grep -q "test_live_cadence_call_after_first_child_launch_skips_under_threshold" test/architect_loop_test.rb \
      || fail "the re-seated live leg is missing (the declared pin move)"
    out=$(env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb -n "/test_live_cadence_call_after_first_child_launch_skips_under_threshold/" 2>&1)
    runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs, [0-9]* assertions, 0 failures, 0 errors, 0 skips$/\1/p')
    [ "$runs" = "1" ] || { printf '%s\n' "$out" | tail -4; fail "the live skip leg did not run clean (runs=$runs want 1)"; }
    echo "CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted skip_text_to_driver=regex wake_history=uncompacted"
  expect:
    exit_code: 0
    stdout_match: CADENCE_LIVE_SKIP_OK

- id: scope-docs
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # I123 AC — scope + the frozen lists, judged from the tree itself.
    # (a) the working-tree delta vs the base 2c1b60c (tracked diff +
    # untracked files, the disposable t123cache/ scratch excluded) is INSIDE
    # the frozen 9-path touch set — transport 4 + cadence 5, NO shared file
    # (the lanes must not touch each other's files); (b) the MUST-NOT list
    # is byte-identical to the base (the other mcp seams stdio/config/
    # client/jsonrpc/tool — http.rb-local decomposition only, the
    # OUT-OF-SCOPE Net::HTTP sites session_sink + exa_client, the gem lock,
    # the gems); (c) the frozen content markers + the two declared moves
    # (the live-leg re-seat, the description-pin re-seat) are present and
    # the old live-leg name is gone.
    BASE=2c1b60c
    fail() { echo "FAIL scope-docs: $1"; exit 1; }
    transport_touch="lib/tart/mcp/http.rb test/mcp_http_test.rb test/mcp_test.rb test/support/mcp_http_echo_server.rb"
    cadence_touch="lib/tart/tools/architect_compact.rb lib/tart/architect_loop.rb lib/tart/tools/architect_loop.rb lib/tart/agent/loop.rb test/architect_loop_test.rb"
    touch_set="$transport_touch $cadence_touch"
    for f in $transport_touch; do
      for t in $cadence_touch; do [ "$f" = "$t" ] && fail "the touch lists overlap on $f (the lane-separation law)"; done
    done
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
    git diff --quiet "$BASE" -- lib/tart/mcp/stdio.rb lib/tart/mcp/config.rb lib/tart/mcp/client.rb lib/tart/mcp/jsonrpc.rb lib/tart/mcp/tool.rb lib/tart/session_sink.rb lib/tart/tools/support/exa_client.rb Gemfile Gemfile.lock gems \
      || fail "a MUST-NOT file moved vs $BASE (the frozen list: the other mcp seams, session_sink, exa_client, the gem lock, the gems)"
    grep -q "def context_usage" lib/tart/agent/loop.rb || fail "the usage accessor marker is missing"
    grep -q "Async::HTTP::Client" lib/tart/mcp/http.rb || fail "the async-http wire marker is missing"
    grep -q "test_live_cadence_call_after_first_child_launch_skips_under_threshold" test/architect_loop_test.rb \
      || fail "the declared live-leg move is missing"
    grep -q "call architect_compact after each child launch, never before the first (the tool self-guards on context size)" test/architect_loop_test.rb \
      || fail "the declared description-pin re-seat is missing"
    grep -q "test_live_compaction_after_first_child_launch_carries_the_playbook" test/architect_loop_test.rb \
      && fail "the old live-leg name survives (the declared rename)"
    echo "SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin"
  expect:
    exit_code: 0
    stdout_match: SCOPE_DOCS_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # I121 AC7 (carried) — carried from I118's frozen fence byte-for-byte apart from the
    # era swap (t118cache -> t123cache) and this header. PARALLEL-ONLY (the
    # owner law). THE SUITE COUNT IS A FINDING, NEVER A FROZEN LITERAL (the
    # I119 pins add to the I118-integrated 1765; the measured value is recorded,
    # not targeted). The gate proves 0 failures / 0 errors, the runner's
    # coverage audit self-agrees (runs == enum), the wall inside the 150s
    # budget, and prints the runs literal for the record — the zero-change bar
    # for every non-templated config. Measurement prefix per the I112-I118
    # digests (PATH mise-shim scrub + TART_* env scrub minus the exempt pair).
    # Cache: t123cache (era-swapped; disposable — delete before integrate if
    # the bounds check balks). Fork override: set ONLY when the lock carries a
    # GIT section (never at this lineage — the published lock is the point).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T123_CACHE:-$PWD/t123cache}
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
    echo "SUITE_PAR_OK arm=pr34-review-fixes runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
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
    TM=$(mktemp -d /tmp/t123tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t123-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t123-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t123-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t123-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t123-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t123sg.XXXXXX)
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

## Effort call

- Effort HIGH, one builder, this single lane. The port is a self-contained
  driver-mode surface with a pre-verified reference arm and a byte-carried
  oracle; the live leg is the only real-subprocess work. No cross-lane
  coordination — the transport lane's files are simply not yours.

## Builder Report

### transport

## PHASE 0 outcome

No disagreements with the frozen spec. Checks performed before code: locked deps re-verified live
(`Gemfile.lock`: async 2.46.0 / async-http 0.105.0 / protocol-http 0.72.1; loopback probe confirmed
`Protocol::HTTP::Request[verb, path, headers:, body:]` wraps a String body as `Body::Buffered`
content-length, `response.body.read` chunk-then-nil, per-chunk `with_timeout`, release→`client.close`
returns immediately, `Async::TimeoutError < StandardError`); `Mcp::Client.new(on_error:)` +
`request_timeout_ms:` exist (`lib/tart/mcp/client.rb`); no external user of http.rb internals;
`test/mcp_test.rb:379-381` exercises only the config surface → untouched (matches the reference arm).
Two judgment notes recorded in lieu of disagreements: (a) the probe's structure comment carries a
backtick typo — base comment bytes kept instead; (b) hazard 1 names `client.post/get/delete` while the
shipped shape dispatches uniformly via `client.call(Protocol::HTTP::Request[verb, …])` — both verified
on 0.105.0; one `perform` serves POST + DELETE.

## Delta (working tree vs base `2c1b60c`)

```
 M lib/tart/mcp/http.rb                 | 398 ++++++++++++++++++++++-------------
 M test/mcp_http_test.rb                |  35 +++   (pure addition, 0 lines removed)
 M test/support/mcp_http_echo_server.rb |  10 +    (pure addition, 0 lines removed)
 3 files changed, 296 insertions(+), 147 deletions(-)
```

- Commits: `git log 2c1b60c..HEAD` = 0 (worktree left dirty, no git writes).
- Untracked: none. `t123cache/`: absent (removed before reporting).
- Touch set: exactly 3 of the frozen 4 paths; `test/mcp_test.rb` untouched (launcher surface didn't move).
- Cadence lane's 5 paths: untouched (absent from `git status --porcelain`).

## Byte-parity audit (pi-carried strings vs base)

Full string-literal diff of `lib/tart/mcp/http.rb` base vs delivered: only 5 deltas, all wire
mechanics — `+"async/http"`, `+"POST"`, `+"DELETE"` (new wire), `-"net/http"`, `-"https"` (the
Net::HTTP `use_ssl` scheme check, gone with the stack). Message-string census (count base→now):

| string | base | now |
|---|---|---|
| `MCP server requires authentication` | 1 | 1 |
| `MCP session expired` | 1 | 1 |
| `MCP HTTP request failed with status #{status}…` | 1 | 1 |
| `MCP server accepted request … without a response` | 1 | 1 (moved `send`→`dispatch_reply`, bytes identical) |
| `Unsupported MCP response content type: …` | 1 | 1 |
| `Unsupported MCP GET response content type: …` | 1 | 1 |
| `MCP response stream failed: stream ended without a response` | 1 | 1 |
| `MCP SSE event exceeds #{@max_message_bytes} bytes` | 2 | 2 |
| `MCP JSON response exceeds #{@max_message_bytes} bytes` | 1 | 1 |
| `MCP HTTP start runs on the host reactor (Sync-wrapped scenario or tool task)` | 1 | 1 |
| 500-char snippet line (`ERROR_MESSAGE_BODY_CHARS - 3`) | 1 | 1 |
| `ERROR_MESSAGE_BODY_CHARS = 500` / `CLOSE_DELETE_TIMEOUT_S = 1` | 1/1 | 1/1 |

## AC1 gate `transport-async-wire` — verbatim output

```
TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback
```

Legs, run individually (verbatim tails):

```
env -u BUNDLE_GEMFILE … bundle exec ruby -Ilib -Itest test/mcp_http_test.rb
15 runs, 77 assertions, 0 failures, 0 errors, 0 skips          (13 held + 2 new; floor ≥15)

… test/mcp_http_test.rb -n "/stalled_get_stream|slow_sse_reply/"
2 runs, 5 assertions, 0 failures, 0 errors, 0 skips            (exactly 2)

env -u BUNDLE_GEMFILE … bundle exec ruby -Ilib -Itest test/mcp_test.rb
25 runs, 127 assertions, 0 failures, 0 errors, 0 skips         (floor ≥25)
```

New pins added (names carry the gate's filter tokens):
- `test_mcp_streamable_http_stalled_get_stream_fails_within_the_request_timeout` (`MCP_HTTP_ECHO_GET_STALL`, reader fails ≤ request timeout via `Mcp::Client.new(on_error:)`)
- `test_mcp_streamable_http_slow_sse_reply_fails_within_the_request_timeout` (`MCP_HTTP_ECHO_SSE`+`MCP_HTTP_ECHO_SLOW_SSE`, failure in bounded wait `< 3`, not the fixture's 2 s drip)

Fixture toggles added (doc lines + two branches; `TCPServer.new("127.0.0.1"…)` loopback bind untouched):
- `MCP_HTTP_ECHO_GET_STALL` — GET answers 200 SSE headers only, then sends nothing.
- `MCP_HTTP_ECHO_SLOW_SSE` — SSE answer chunk arrives `sleep 2.0` after the immediate notification.

## AC2 gate `transport-decomp` — verbatim output

```
DECOMP_MEASURE methods=43 max_code_lines=18 cap=20
TRANSPORT_DECOMP_OK cap=20_code_lines sse_parser=own_class structure_comment=truthful
```

| measure | base | delivered |
|---|---|---|
| method defs | 33 | 43 |
| max code lines in a def | 29 (`send`) | 18 |
| `SseParser` own class | present | present (+`consume_line_break`/`apply_field`/`append_data` split) |
| structure comment | Net::HTTP wording | names the async-http stack, the pool law, the bounds |

Decomposition shape: `send` = build-request + one bounded `perform` + `handle_response`;
`handle_response`/`dispatch_reply` (reply taxonomy); `start_get_stream`/`consume_get_stream`/
`consume_get_reply` (GET-stream pair + its taxonomy); `read_sse`/`emit_sse_event` (SSE driver);
`SseParser` (framer, own class); `close` = stop + `send_session_delete` + emit-close. The pool law
lives in `perform`'s ensure (`release(response)` then `client.close`, every path); no `return` inside
any `Async do` block; one client per attempt; POST/DELETE whole-bounded by `task.with_timeout`, every
body read per-chunk bounded by the request timeout; GET stream = host-reactor transient task (I107
seat law byte-held, its pin green in the 15).

## Standing gates (AC5) — lane-seat outcomes

`seam-bench`:
```
SEAM_BENCH_OK
```

`suite-par`:
```
COVERAGE_OK runs=1847 enum=1847
PARALLEL_OK runs=1847 assertions=13486 failures=0 errors=0 skips=5 workers=8 wall=42.8s
```
(= base 1845 + these 2 pins; the cadence lane's 9 land at the integrated seat; 0F/0E, coverage
runs==enum, wall 42.8 s ≤ 150 s budget.)

`wire-golden` at THIS lane seat (judge re-proves at the canonical seat; not amended, not chased):
```
BODY=1c12206511eba9fbf696e910f06db42f4ec104dc5498684a1831ad6ccef7b76f
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
```
- BODY red = the recorded I105-F9 `<cwd>` pointer class per the lane-seat prediction. TOOLS literal
  exact; NBODY=1 exact. Remaining legs, run separately at this seat:
  - params digest: `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30` (= frozen literal)
  - session golden: `SESSION_GOLDEN_OK`
- `scope-docs`: cross-lane markers (`def context_usage`, the two cadence re-seat names) belong to the
  cadence lane and land at the integrated seat; this lane's marker leg (`Async::HTTP::Client` in
  http.rb) is green; delta-vs-touch-set disjointness shown above.

STATUS: COMPLETE

### cadence
### PHASE 0 — pre-code verification (no disagreements)

Every checkable spec claim verified against live files before any edit; all held. No disagreements with the frozen spec; ruling (B) built as binding.

| # | Claim | Verified against | Result |
|---|---|---|---|
| 1 | Oracle line map (constants :456-458, compactionThreshold :463, shouldCompact :470, guard+skip texts :753-781, compact description :727-737, loop tool sentence :684-687, playbook paragraph :561, re-send hook :635-644) | `repos/pi-extensions/architect-loop.ts` @ `6576da6` (read this session) | all cites exact |
| 2 | Threshold legs (1M→150k; 900k→150k; 200k→150k; 1.1M→165k; 2M→300k; nil/0/150k refute; 150001/400k/300001 assert; 250k@2M refute) | oracle `test/loop.test.ts:267-282` | identical legs |
| 3 | Float math | `ruby -e`: `(0.15*1_000_000).floor=150000`, `(0.15*900_000).floor=135000`, `(0.15*200_000).floor=30000`, `(0.15*1_100_000).floor=165000`, `(0.15*2_000_000).floor=300000` | matches JS doubles |
| 4 | `Hooks#on` normalizes symbol/String onto one table; `send_next_turn(custom_type:, content:, display:)` exists (queue-only) | `lib/tart/hooks.rb:54-57`, `:105-110` | confirmed |
| 5 | I47 precedent shape | `lib/tart/subagents/supervisor.rb:610-615` | confirmed (citation only) |
| 6 | `Compaction.estimate_context_tokens` seam, `:tokens` key | `lib/tart/compaction.rb:181-189` | confirmed |
| 7 | `resolved_context_window` private; Loop constructor takes `context_window:` (sets `@context_window` directly) | `lib/tart/agent/loop.rb:635` (pre-change), `:107`, `:127`; `private` at `:445` (accessor lands public) | confirmed |
| 8 | Live-leg collision (toy context ≪ 150k floor) | base live leg drove a real compaction at ~15 tokens; floor never < 150k | re-seat required as declared |
| 9 | Gate grep strings vs carried bytes | all 12 `cadence-guard` grep legs pre-checked against oracle bytes | exact |
| 10 | Touch set disjoint from transport lane | 5 cadence paths; `lib/tart/mcp/http.rb` etc. untouched | confirmed |

### The delta (working tree, uncommitted; `git diff --stat` vs `2c1b60c`)

```
 lib/tart/agent/loop.rb              |  14 ++
 lib/tart/architect_loop.rb          |  43 ++++++-
 lib/tart/tools/architect_compact.rb |  85 +++++++++++---
 lib/tart/tools/architect_loop.rb    |   2 +-
 test/architect_loop_test.rb         | 224 +++++++++++++++++++++++++++++------
 5 files changed, 313 insertions(+), 55 deletions(-)
```

- `git status --porcelain` (post-run, `t123cache/` deleted): exactly the 5 modified paths, no untracked files.
- `agent/loop.rb` delta is ONLY the public `context_usage` accessor (nil unless the window is a positive Integer; else `{tokens:, context_window:, percent:}` from `Compaction.estimate_context_tokens(@chat.messages, tools: @chat.tools)` + rounded percent). No scheduling change, no new emission point; the `:compaction` emission at agent/loop.rb:699 consumed, not modified.
- `architect_loop.rb`: `COMPACT_FLOOR_TOKENS = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`, `compaction_threshold`, `should_compact?` (module functions); the playbook `Compaction:` paragraph carries the oracle :561 wording with the I95 port note retained and extended with the re-send mechanics; the re-send hook inside `register` (`hooks.on(:compaction)` → `hooks.send_next_turn(custom_type: "architect-driver-playbook", content: @driver_playbook_text, display: false)`, nil-playbook → no-op).
- `tools/architect_compact.rb`: the 6576da6 DESCRIPTION verbatim; the driving guard (`driving && loop.respond_to?(:context_usage)`; nil usage → skip 1; over threshold → the byte-unchanged playbook-carrying schedule; nil tokens → skip 2; under → skip 3 with en-US comma grouping and the `?` percent placeholder; a skip schedules nothing); not-driving / no-`request_manual_compaction` / no-usage-seam behaviors byte-unchanged.
- `tools/architect_loop.rb`: one sentence → "call architect_compact after each child launch, never before the first (the tool self-guards on context size)".
- Tests: 9 new pins + the two declared re-seats; all diff hunks confined to the header comment, the description pin (:635), the new-pin block, `build_live_harness`'s additive `context_window:` kwarg (default nil = I95 legs byte-unchanged), and the live-leg region. Every other I95/I121 leg byte-unchanged. The old live-leg name is gone.

### Gate: cadence-guard (AC3)

```
CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage
ec=0
```

Filter legs (the gate's exact filters, verbatim run lines):

| filter | result |
|---|---|
| `/compaction_threshold_is\|should_compact_never/` | `2 runs, 12 assertions, 0 failures, 0 errors, 0 skips` |
| `/skips_below_the_threshold\|skips_unmeasurable_usage\|skips_nil_tokens_with\|over_the_threshold_compacts_with\|not_driving_is_unconditional/` | `5 runs, 21 assertions, 0 failures, 0 errors, 0 skips` |
| `/resends_the_driver_playbook\|context_usage_reads/` | `2 runs, 8 assertions, 0 failures, 0 errors, 0 skips` |

### Gate: cadence-live-skip (AC4)

```
CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted skip_text_to_driver=regex wake_history=uncompacted
ec=0
```

Named filtered run (real `bin/tart -p` children): `1 runs, 13 assertions, 0 failures, 0 errors, 0 skips` — run twice cold (first pass + the standing-practice re-run), both clean.

### Gate: scope-docs (AC5 — shared; judged at the integrated seat)

Lane-seat outcome:

```
FAIL scope-docs: the async-http wire marker is missing
ec=1
```

The single failing leg is the transport lane's marker (`grep Async::HTTP::Client lib/tart/mcp/http.rb`) — that file is byte-identical to base in this worktree (not my lane's delta). Every other leg of the gate passes here, proven by running the gate's own legs minus the cross-lane marker:

```
CADENCE_DELTA_OUTSIDE=[]              (tracked diff + untracked, all inside the 5 cadence paths)
MUST_NOT_AND_TRANSPORT_BYTE_IDENTICAL=yes
CADENCE_MARKERS_AND_MOVES_OK          (def context_usage; the re-seated live-leg name; the re-seated description pin; old live-leg name absent)
```

### Gate: suite-par (AC5 — standing)

```
ARM=lane/I123-pr34-review-fixes-cadence want=FINDING
CACHE_MISS key=2c1b60c6d2c2329ae0f8fb3c278c3390075cf306.0121f14d4c0b986a.par-c1
COVERAGE_OK runs=1854 enum=1854
PARALLEL_OK runs=1854 assertions=13538 failures=0 errors=0 skips=5 workers=8 wall=41.1s
PARALLEL_LEG runner_wall=41s (budget 150s)
SUITE_PAR_OK arm=pr34-review-fixes runs=1854 finding=never-a-target parallel_wall=41s
ec=0
```

1854 = the base 1845 + this lane's 9 pins (the transport lane's 2 land at integrate; the count is a finding). `t123cache/` deleted after the run.

### Gate: wire-golden (AC5 — shared; judged at the canonical seat)

Lane-seat outcome (the pre-declared lane-seat shape):

```
BODY=4e35f0d7e63be46eb95755c63b0815941f285cde4ecee0a17723d4180b579d18
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
ec=1
```

The BODY red is proven to be EXACTLY the recorded I105-F9 `<cwd>` same-path-swap pointer class, with zero content drift:
- The raw body contains the seat string exactly once (verified by scan) — the sandbox pointer's prefix `…/build/I123-pr34-review-fixes-cadence/wt/tmp/t123-wire/run-1/sandbox/tart`; the gate's digester normalizes the sandbox suffix only, leaving the seat prefix.
- Re-hashing this seat's normalized body with ONLY the seat prefix substituted by the canonical `/Users/eric/architect/spaces/20261009-pi-port/repos/tart` reproduces the frozen literal byte-exactly:

```
seat->/Users/eric/architect/spaces/20261009-pi-port/repos/tart: d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
frozen literal:                                                d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
```

The remaining legs, run separately at this seat (the gate aborts at the BODY leg before reaching them):

```
PARAMS_DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30   (exact)
SESSION_GOLDEN_OK   (sgec=0)
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15            (exact — this lane's description updates do not move the rig loadout digests; the architect tools are not in the boot loadout)
```

### Gate: seam-bench (AC5 — standing)

```
SEAM_BENCH_OK
SEAM_BENCH_SENTINEL
ec=0
```

### Gate: oracle-pins (AC5 — standing)

```
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
ec=0
```

### Cold file (the lane's full battery)

```
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb
38 runs, 541 assertions, 0 failures, 0 errors, 0 skips
```

38 = the base 29 + this lane's 9 pins (matches the spec's ≈38 expectation). Base at `2c1b60c` measured before the first edit: `29 runs, 498 assertions, 0 failures, 0 errors, 0 skips` — matches the spec-time record.

### Base-RED mechanisms (read-only, via `git show 2c1b60c:…`)

```
BASE_RED_OK: re-seated live leg absent at base        (cadence-live-skip discriminator)
BASE_RED_OK: context_usage accessor absent at base    (scope-docs accessor-marker discriminator)
BASE_RED_OK: threshold constants absent at base       (cadence-guard runs=0 discriminator)
```

### Byte-carriage audit

- The three skip texts, the 6576da6 `architect_compact` description (re-send sentence + threshold sentence with "any compaction"), the `architect_loop` sentence, and the playbook `Compaction:` paragraph ("every compaction") carried verbatim from the oracle, en-US comma-grouped numbers via a one-line `gsub` (`150,000`, `1,000,000`, `300,000` asserted in the pins).
- The `:477` ("call the architect_compact tool after every child launch") and `:479` (port note) playbook pins hold through the reword — `test_driver_playbook_carries_every_element` passes unmodified in the 38-run cold file.
- Compat gates kept: no-`request_manual_compaction` → the ctx.compact guard text byte-unchanged; driving loop without `context_usage` → old always-compact behavior (`respond_to?` gate, exercised by the pre-existing `fake_loop` legs).
- No test deleted or weakened; no ENV in units; no wall-clock asserts; no new gems; `Gemfile`/lock, `gems/**`, `bench/`, `Rakefile`, all MUST-NOT files untouched (byte-identical, gate-verified).
- No git write performed; worktree left dirty and uncommitted.

STATUS: COMPLETE

### PHASE 0 — pre-code verification (no disagreements)

Every checkable spec claim verified against live files before any edit; all held. No disagreements with the frozen spec; ruling (B) built as binding.

| # | Claim | Verified against | Result |
|---|---|---|---|
| 1 | Oracle line map (constants :456-458, compactionThreshold :463, shouldCompact :470, guard+skip texts :753-781, compact description :727-737, loop tool sentence :684-687, playbook paragraph :561, re-send hook :635-644) | `repos/pi-extensions/architect-loop.ts` @ `6576da6` (read this session) | all cites exact |
| 2 | Threshold legs (1M→150k; 900k→150k; 200k→150k; 1.1M→165k; 2M→300k; nil/0/150k refute; 150001/400k/300001 assert; 250k@2M refute) | oracle `test/loop.test.ts:267-282` | identical legs |
| 3 | Float math | `ruby -e`: `(0.15*1_000_000).floor=150000`, `(0.15*900_000).floor=135000`, `(0.15*200_000).floor=30000`, `(0.15*1_100_000).floor=165000`, `(0.15*2_000_000).floor=300000` | matches JS doubles |
| 4 | `Hooks#on` normalizes symbol/String onto one table; `send_next_turn(custom_type:, content:, display:)` exists (queue-only) | `lib/tart/hooks.rb:54-57`, `:105-110` | confirmed |
| 5 | I47 precedent shape | `lib/tart/subagents/supervisor.rb:610-615` | confirmed (citation only) |
| 6 | `Compaction.estimate_context_tokens` seam, `:tokens` key | `lib/tart/compaction.rb:181-189` | confirmed |
| 7 | `resolved_context_window` private; Loop constructor takes `context_window:` (sets `@context_window` directly) | `lib/tart/agent/loop.rb:635` (pre-change), `:107`, `:127`; `private` at `:445` (accessor lands public) | confirmed |
| 8 | Live-leg collision (toy context ≪ 150k floor) | base live leg drove a real compaction at ~15 tokens; floor never < 150k | re-seat required as declared |
| 9 | Gate grep strings vs carried bytes | all 12 `cadence-guard` grep legs pre-checked against oracle bytes | exact |
| 10 | Touch set disjoint from transport lane | 5 cadence paths; `lib/tart/mcp/http.rb` etc. untouched | confirmed |

### The delta (working tree, uncommitted; `git diff --stat` vs `2c1b60c`)

```
 lib/tart/agent/loop.rb              |  14 ++
 lib/tart/architect_loop.rb          |  43 ++++++-
 lib/tart/tools/architect_compact.rb |  85 +++++++++++---
 lib/tart/tools/architect_loop.rb    |   2 +-
 test/architect_loop_test.rb         | 224 +++++++++++++++++++++++++++++------
 5 files changed, 313 insertions(+), 55 deletions(-)
```

- `git status --porcelain` (post-run, `t123cache/` deleted): exactly the 5 modified paths, no untracked files.
- `agent/loop.rb` delta is ONLY the public `context_usage` accessor (nil unless the window is a positive Integer; else `{tokens:, context_window:, percent:}` from `Compaction.estimate_context_tokens(@chat.messages, tools: @chat.tools)` + rounded percent). No scheduling change, no new emission point; the `:compaction` emission at agent/loop.rb:699 consumed, not modified.
- `architect_loop.rb`: `COMPACT_FLOOR_TOKENS = 150_000`, `COMPACT_WINDOW_FRACTION = 0.15`, `compaction_threshold`, `should_compact?` (module functions); the playbook `Compaction:` paragraph carries the oracle :561 wording with the I95 port note retained and extended with the re-send mechanics; the re-send hook inside `register` (`hooks.on(:compaction)` → `hooks.send_next_turn(custom_type: "architect-driver-playbook", content: @driver_playbook_text, display: false)`, nil-playbook → no-op).
- `tools/architect_compact.rb`: the 6576da6 DESCRIPTION verbatim; the driving guard (`driving && loop.respond_to?(:context_usage)`; nil usage → skip 1; over threshold → the byte-unchanged playbook-carrying schedule; nil tokens → skip 2; under → skip 3 with en-US comma grouping and the `?` percent placeholder; a skip schedules nothing); not-driving / no-`request_manual_compaction` / no-usage-seam behaviors byte-unchanged.
- `tools/architect_loop.rb`: one sentence → "call architect_compact after each child launch, never before the first (the tool self-guards on context size)".
- Tests: 9 new pins + the two declared re-seats; all diff hunks confined to the header comment, the description pin (:635), the new-pin block, `build_live_harness`'s additive `context_window:` kwarg (default nil = I95 legs byte-unchanged), and the live-leg region. Every other I95/I121 leg byte-unchanged. The old live-leg name is gone.

### Gate: cadence-guard (AC3)

```
CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage
ec=0
```

Filter legs (the gate's exact filters, verbatim run lines):

| filter | result |
|---|---|
| `/compaction_threshold_is\|should_compact_never/` | `2 runs, 12 assertions, 0 failures, 0 errors, 0 skips` |
| `/skips_below_the_threshold\|skips_unmeasurable_usage\|skips_nil_tokens_with\|over_the_threshold_compacts_with\|not_driving_is_unconditional/` | `5 runs, 21 assertions, 0 failures, 0 errors, 0 skips` |
| `/resends_the_driver_playbook\|context_usage_reads/` | `2 runs, 8 assertions, 0 failures, 0 errors, 0 skips` |

### Gate: cadence-live-skip (AC4)

```
CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted skip_text_to_driver=regex wake_history=uncompacted
ec=0
```

Named filtered run (real `bin/tart -p` children): `1 runs, 13 assertions, 0 failures, 0 errors, 0 skips` — run twice cold (first pass + the standing-practice re-run), both clean.

### Gate: scope-docs (AC5 — shared; judged at the integrated seat)

Lane-seat outcome:

```
FAIL scope-docs: the async-http wire marker is missing
ec=1
```

The single failing leg is the transport lane's marker (`grep Async::HTTP::Client lib/tart/mcp/http.rb`) — that file is byte-identical to base in this worktree (not my lane's delta). Every other leg of the gate passes here, proven by running the gate's own legs minus the cross-lane marker:

```
CADENCE_DELTA_OUTSIDE=[]              (tracked diff + untracked, all inside the 5 cadence paths)
MUST_NOT_AND_TRANSPORT_BYTE_IDENTICAL=yes
CADENCE_MARKERS_AND_MOVES_OK          (def context_usage; the re-seated live-leg name; the re-seated description pin; old live-leg name absent)
```

### Gate: suite-par (AC5 — standing)

```
ARM=lane/I123-pr34-review-fixes-cadence want=FINDING
CACHE_MISS key=2c1b60c6d2c2329ae0f8fb3c278c3390075cf306.0121f14d4c0b986a.par-c1
COVERAGE_OK runs=1854 enum=1854
PARALLEL_OK runs=1854 assertions=13538 failures=0 errors=0 skips=5 workers=8 wall=41.1s
PARALLEL_LEG runner_wall=41s (budget 150s)
SUITE_PAR_OK arm=pr34-review-fixes runs=1854 finding=never-a-target parallel_wall=41s
ec=0
```

1854 = the base 1845 + this lane's 9 pins (the transport lane's 2 land at integrate; the count is a finding). `t123cache/` deleted after the run.

### Gate: wire-golden (AC5 — shared; judged at the canonical seat)

Lane-seat outcome (the pre-declared lane-seat shape):

```
BODY=4e35f0d7e63be46eb95755c63b0815941f285cde4ecee0a17723d4180b579d18
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
ec=1
```

The BODY red is proven to be EXACTLY the recorded I105-F9 `<cwd>` same-path-swap pointer class, with zero content drift:
- The raw body contains the seat string exactly once (verified by scan) — the sandbox pointer's prefix `…/build/I123-pr34-review-fixes-cadence/wt/tmp/t123-wire/run-1/sandbox/tart`; the gate's digester normalizes the sandbox suffix only, leaving the seat prefix.
- Re-hashing this seat's normalized body with ONLY the seat prefix substituted by the canonical `/Users/eric/architect/spaces/20261009-pi-port/repos/tart` reproduces the frozen literal byte-exactly:

```
seat->/Users/eric/architect/spaces/20261009-pi-port/repos/tart: d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
frozen literal:                                                d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
```

The remaining legs, run separately at this seat (the gate aborts at the BODY leg before reaching them):

```
PARAMS_DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30   (exact)
SESSION_GOLDEN_OK   (sgec=0)
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15            (exact — this lane's description updates do not move the rig loadout digests; the architect tools are not in the boot loadout)
```

### Gate: seam-bench (AC5 — standing)

```
SEAM_BENCH_OK
SEAM_BENCH_SENTINEL
ec=0
```

### Gate: oracle-pins (AC5 — standing)

```
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
ec=0
```

### Cold file (the lane's full battery)

```
env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb
38 runs, 541 assertions, 0 failures, 0 errors, 0 skips
```

38 = the base 29 + this lane's 9 pins (matches the spec's ≈38 expectation). Base at `2c1b60c` measured before the first edit: `29 runs, 498 assertions, 0 failures, 0 errors, 0 skips` — matches the spec-time record.

### Base-RED mechanisms (read-only, via `git show 2c1b60c:…`)

```
BASE_RED_OK: re-seated live leg absent at base        (cadence-live-skip discriminator)
BASE_RED_OK: context_usage accessor absent at base    (scope-docs accessor-marker discriminator)
BASE_RED_OK: threshold constants absent at base       (cadence-guard runs=0 discriminator)
```

### Byte-carriage audit

- The three skip texts, the 6576da6 `architect_compact` description (re-send sentence + threshold sentence with "any compaction"), the `architect_loop` sentence, and the playbook `Compaction:` paragraph ("every compaction") carried verbatim from the oracle, en-US comma-grouped numbers via a one-line `gsub` (`150,000`, `1,000,000`, `300,000` asserted in the pins).
- The `:477` ("call the architect_compact tool after every child launch") and `:479` (port note) playbook pins hold through the reword — `test_driver_playbook_carries_every_element` passes unmodified in the 38-run cold file.
- Compat gates kept: no-`request_manual_compaction` → the ctx.compact guard text byte-unchanged; driving loop without `context_usage` → old always-compact behavior (`respond_to?` gate, exercised by the pre-existing `fake_loop` legs).
- No test deleted or weakened; no ENV in units; no wall-clock asserts; no new gems; `Gemfile`/lock, `gems/**`, `bench/`, `Rakefile`, all MUST-NOT files untouched (byte-identical, gate-verified).
- No git write performed; worktree left dirty and uncommitted.

STATUS: COMPLETE

## Verdict

- **Judged in a fresh session 2026-11-24 (post-integration, against the integrated tip `2501d4f`; the gate evidence below records BOTH the pre-integration staged-seat run and the integrated-tip run).**

## Mechanical post-flight (by command, at judge start)

- `architect verify pr34-review-fixes` — 8/8 PASS (both lanes × four checks: frozen sections untouched, no builder commits, scratch report exists, in-bounds).
- `git diff d2cc2eb HEAD -- architecture/I123-pr34-review-fixes.md` — EMPTY at judge start (frozen regions untouched since the freeze).
- `git -C <lane wt> log 2c1b60c..` — 0 commits in BOTH lane worktrees (dirty only): transport exactly 3 modified paths (`lib/tart/mcp/http.rb`, `test/mcp_http_test.rb`, `test/support/mcp_http_echo_server.rb`), cadence exactly its 5 frozen paths. `test/mcp_test.rb` untouched — the plan's "only if" clause (the transport surface it exercises did not move); the delivered delta is 8 of the 9 frozen paths, inside the frozen set. No untracked files, `t123cache/` absent in both.

## Disagreement rulings (PHASE 0)

Neither lane raised a PHASE 0 disagreement. The two judgment notes transport recorded "in lieu of disagreements" are ruled on as deviations:

1. **transport note (a) — structure-comment bytes (base comment style kept where the probe's reference comment carries a backtick typo): ACCEPT.** The contract (AC2) requires the comment be TRUTHFUL — it names the async-http stack, the pool law, and the bounds; the delivered comment does all three, and the judging note freezes "judge against the CONTRACT, not byte-against the probe" (BRIEF §5: mechanics are not parity surface).
2. **transport note (b) — uniform `client.call(Protocol::HTTP::Request[…])` dispatch (one `perform` serving POST + DELETE) where the hazards name `client.post/get/delete`: ACCEPT.** L1 contracts "ONE client per attempt" and the bounds, not the dispatch sugar; `post/get/delete` are `Protocol::HTTP::Methods` sugar over the very `call` used (verified against locked async-http 0.105.0 by the builder, re-verified by the gate pins passing cold).

cadence: no disagreements, no notes — ruling (B) built as binding.

## OQ rulings (the frozen "Open questions for the judge")

- **OQ-1 ACCEPT** — ruling (B) ratified: re-read the oracle cold this session (`repos/pi-extensions/architect-loop.ts` @ `6576da6`): both mandated wording carries name the re-send (description :730-731, playbook :561), the hook :644-651 is the analog, and the delivered re-send rides EXACTLY the measured seams (`hooks.on(:compaction)` → `send_next_turn(custom_type: "architect-driver-playbook", display: false)`, nil-playbook no-op) — nothing else touched in `agent/loop.rb`'s scheduling.
- **OQ-2 ACCEPT** — the ≤ 20 code-line cap is the owner's "very long methods" letter bounded from the defect's side (base max 29 in `send`; delivered 18; repo norm p90 = 22 raw).
- **OQ-3 ACCEPT** — both pin moves preserve discrimination: the re-seated live leg FAILS without the guard (a real compaction → a summarization request → `assert_nil` fails), and the playbook-carry chain keeps real-loop coverage (`test_pending_manual_compaction_replaces_and_drains_first_at_the_post_run_point`, `test_compact_threads_custom_instructions_through_the_seam`, `test_driver_playbook_carries_every_element` — all present and green).
- **OQ-4 ACCEPT** — whole-attempt `task.with_timeout` around each POST/DELETE attempt (the DELETE's 1 s bound held), `read_chunk`'s per-chunk inactivity bound on every body read; the two both-arms pins are the regression proof; the timeout error-CLASS swap is sanctioned mechanics (no pin asserts a transport-internal timeout class; the pi-carried messages byte-held).
- **OQ-5 ACCEPT** — `lib/tart/agent/loop.rb` delta is EXACTLY the public `context_usage` read-accessor (+14 lines: nil unless the window is a positive Integer; else `{tokens:, context_window:, percent:}` from the I29/I31 estimate seam, percent rounded). No scheduling change, no new emission point; the `:compaction` emission at :699 consumed, not modified.

## Acceptance Criteria integrity

Frozen sections unchanged since freeze: re-proven bytewise post-evidence (`frozen region byte-identical to d2cc2eb`, and after the transcription repair below, `Builder Prompt byte-identical` too). One judge-session defect in the RECORD (not in any lane's work): the interrupted `architect evidence --lane cadence` CLI hung on the dead ssh-agent socket leaving its `### cadence` header empty, and the manual completion (commit `5774655`) matched the Builder Prompt's own `### cadence` heading, landing the report body in the wrong section — caught by the frozen-region diff discipline, repaired verbatim at `69180ef` (both regions re-proven byte-identical to the freeze). The lane deltas themselves were never touched by any judge write.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback` — 15 runs/77 assertions clean, name-filter exactly 2, launcher 25 runs clean; cold at the staged AND integrated seats | §8 (exact parity: taxonomy byte-held), §5 (wire mechanics swap) | PASS |
| AC2 | `TRANSPORT_DECOMP_OK` with `DECOMP_MEASURE methods=43 max_code_lines=18 cap=20`; `SseParser` own class (`process_line`/`apply_field`/`append_data` + `consume_lines`/`consume_line_break`); truthful structure comment | §5 (idiomatic mechanics, no behavior change) | PASS |
| AC3 | `CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage` — legs 2/5/2 runs clean + all 12 grep legs; the judge re-verified all three skip texts, the description, the tool sentence, the playbook paragraph, and the hook shape BYTE-IDENTICAL against the oracle at `6576da6` (incl. the `?`-percent placeholder and en-US comma grouping) | §8 (the oracle is the parity source) | PASS |
| AC4 | `CADENCE_LIVE_SKIP_OK leg=1 no_summarization=asserted skip_text_to_driver=regex wake_history=uncompacted` — 1 run/13 assertions clean, cold (builder ran it twice cold; the judge's two gate runs add two more) | §8 | PASS |
| AC5 | `SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin`; `SUITE_PAR_OK runs=1856` (0F/0E/5S, wall 43.7 s staged / 44.3 s integrated); `WIRE_GOLDEN_OK body+tools+params+session=exact` at the canonical seat (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`); `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK` | §8, §2 (scope laws) | PASS |

## Gate evidence (both arms, cold)

- **Lane seats (pre-declared cross-lane reds, all proven):** cadence `SUITE_PAR runs=1854` (1845+9) and transport `SUITE_PAR runs=1847` (1845+2) — arithmetic closes exactly on the combined 1856. Lane-seat `wire-golden` BODY reds are the recorded I105-F9 `<cwd>` pointer class: cadence re-hashed with ONLY the seat prefix substituted reproduces `d7bb1b19…` byte-exactly; transport's TOOLS/params/session legs exact at its seat. Cadence's lane-seat `scope-docs` red is exactly the transport marker (`Async::HTTP::Client` in a file not its lane's); transport's is exactly the cadence markers. Cross-lane artifacts, not defects — both re-proven GREEN at the canonical seat.
- **Canonical seat, BOTH lanes staged (8 paths, pre-integration):** ALL NINE GREEN, cold (suite CACHE_MISS — the disposable `t123cache/` was deleted before the run so the porcelain-keyed cache could not replay the probe arm's result): `SUITE_PAR_OK arm=pr34-review-fixes runs=1856` (base 1845 + 9 cadence + 2 transport — the count is a FINDING; it matches the probe arm's recorded 1856).
- **Integrated tip `2501d4f`:** ALL NINE GREEN AGAIN, cold (fresh CACHE_MISS): `runs=1856` 0F/0E/5S, wall 44.3 s; `WIRE_GOLDEN_OK` body+tools+params+session=exact; `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`.
- Transcript: `build/gate/I123-pr34-review-fixes-20261124T144140.028215.md` (staged-seat run).

## Integration record

- Landed **lane-per-commit** per house convention on `project/pi-1.6-merge` (base `2c1b60c`): `38bb175 lane transport: integrate` merged as `b96ddbf`; `d5c9fe9 lane cadence: integrate` merged as `2501d4f` (the branch tip). The integrated tree is content-identical to the judge-staged tree (clean porcelain; the merge introduced nothing else).
- **NO PUSH** (the owner law): `origin/project/pi-1.6-merge` verified still at `2c1b60c` — all four integration commits LOCAL-ONLY. The `main` divergence (main holds the PR #33 merge) is the recorded deliberate state; the driver merges deliberately post-loop.
- Teardown: both lane worktrees + lane branches removed (`--teardown`); the probe `tmp/i123/wt` + `probe/I123-pr34-review-fixes` branch removed post-integration per the frozen judging note (the reference shape `e8f3ac3` remains recorded in §4; `git diff 2c1b60c e8f3ac3` showed the lanes' combined delta differs from the reference only in shape, not contract — judged per the frozen note "against the CONTRACT, not byte-against the probe").
- Judge-session operational record: the dead ssh-agent socket hung every internally-signed `git commit` (the `1dba231` precedent, now thrice-hit); repo-local `commit.gpgsign=false` was set for the loop's own bookkeeping commits (machine-local config, no tree change). Post-teardown, `architect verify` now refuses at its provision guard (repos/tart deliberately diverged main↔branch, 13-vs-1 post-integration) — the 8/8 PASS record above is the pre-integration state.

## Iteration

**CONTINUE.** Decisive reason: both lanes' deltas are faithful to the frozen contract — every pi-carried string verified byte-identical against the oracle at `6576da6`, the async-http conversion holds the I122 pin set un-weakened (15/25) with the I107 seat law byte-held and the pool law on every path, the cadence port rides only the measured seams with the declared pin moves preserving discrimination — and ALL NINE gates are GREEN COLD at both the canonical staged seat and the integrated tip, with `SUITE_PAR runs=1856` closing the lane arithmetic exactly (1845+9+2). The owner's three PR-#34 review items are landed as one iteration.

**Plan closure:** ENTRY 1 of `notes/plan-20261124T155230Z-pr34-review-fixes.md` is the plan's only and last entry — the plan CLOSES at this verdict-landed (1 of 1). Post-loop (driver, owner-paced): push/PR the branch (the NO PUSH law lifts at loop end), the deliberate `main` merge is the driver's call, and the standing follow-ups remain: `mcp-boot-reactor` (I122 backlog) and the OUT-OF-SCOPE `Net::HTTP` sites (`session_sink.rb`, `exa_client.rb`) as possible future work.
