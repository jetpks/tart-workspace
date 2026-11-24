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

- **Probe branch `probe/I123-pr34-review-fixes` @ `e8f3ac3`** at the worktree `tmp/i123/wt` (the space's gitignored tmp/). The reference delta vs `2c1b60c` is EXACTLY the frozen 9-path touch set (transport 4 + cadence 5; `git status --porcelain` = 9 modified paths, nothing else).
- **All NINE gates GREEN at the CANONICAL seat with the probe staged** (`git checkout --detach e8f3ac3`, gates run from the scratch dir, `git checkout project/pi-1.6-merge` — restored byte-clean, porcelain 0). Measured there: `TRANSPORT_ASYNC_WIRE_OK net_http=absent async_http=one_client pins=15_unweakened bounded=2 hermetic=loopback`; `TRANSPORT_DECOMP_OK cap=20_code_lines` (methods 33 → 43, max code-length 29 → 18); `CADENCE_GUARD_OK threshold=max(150k,15%) strictly_over=true skip_texts=3 wordings=carried re_send=hooked accessor=context_usage`; `CADENCE_LIVE_SKIP_OK leg=1`; `SCOPE_DOCS_OK touch_set=9 transport=4 cadence=5 overlap=none must_not=byte_identical moves=live_reseat+description_pin`; **`SUITE_PAR_OK arm=pr34-review-fixes runs=1856`** (0F/0E/5S = the base 1845 + the 11 new pins: 2 transport + 9 cadence); `WIRE_GOLDEN_OK body+tools+params+session=exact`; `SEAM_BENCH_SENTINEL`; `ORACLE_PINS_OK`.
- **Base rehearsal vector (cold, the rehearsal seat): 4 GREEN / 5 RED** — GREEN exactly on the four standing guards (`SUITE_PAR_OK runs=1845` — the branch-tip count; wire-golden; seam-bench; oracle-pins), RED exactly on the five new gates, each with the declared discriminator in the AC prose (`transport-async-wire` "Net::HTTP still referenced under lib/tart/mcp/"; `transport-decomp` "the structure comment does not name the async-http stack"; `cadence-guard` "the threshold unit legs: runs=0 want >= 2"; `cadence-live-skip` "the re-seated live leg is missing"; `scope-docs` "the usage accessor marker is missing").
- The 13 I122 transport pins passed against the async-http reference on the FIRST cold run (no fixture flake), and the two new bounded-wire pins passed at BOTH arms.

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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section pr34-review-fixes specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision pr34-review-fixes`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
```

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
`architect rehearse pr34-review-fixes` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze pr34-review-fixes` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse pr34-review-fixes` — before the freeze, while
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
subsection per lane. A copy is written to build/I123-pr34-review-fixes-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section pr34-review-fixes prompt --append --lane <lane> --from build/I123-pr34-review-fixes-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I123-pr34-review-fixes-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence pr34-review-fixes --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section pr34-review-fixes verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify pr34-review-fixes`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
