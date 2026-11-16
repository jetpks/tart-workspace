# I100: supervisor-ask-delivery

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

- **Defect (verified, `new_problems.md` § "sunday november 15, 2026 13:08 mst", committed `c68bda6`; owner rulings `45e5ddf` + amendment `a842fef`).** A foreground (sync tool-call) child's `contact_supervisor` ask surfaces NOTHING while the parent is blocked awaiting that child: the parent loop sits in the subagent tool call's blocking wait (`lib/tart/subagents/manager.rb:632` `wait_for_exit` — "the foreground tool worker's blocking wait (§2.2)"), the channel's ONE-TIME surface is queue-only (`lib/tart/hooks.rb:115` `send_next_turn` — "The loop drains after the next user message"), and `Loop#wake` no-ops while a run is in flight (`lib/tart/agent/loop.rb:254-255` `return false if @in_run` — the I48 law). The ask drains only after Escape + a new user message; until then the child rides the full ask deadline (`DEFAULT_ASK_TIMEOUT_MS = 600_000`, `lib/tart/subagents/supervisor.rb:57`). **Probe-measured at base** (`/tmp/t100-probe.rb`, this session, at the tree of `8a9d1e1` — see G10): `REQUEST_SEEN` → `VALVE_REPLY_MS=none`, `PENDING_REGISTERED=true`, `QUEUED_SURFACED=true`, `CHILD_STILL_BLOCKED=true` — the ask registers and queues, nothing answers it, the child hangs.
- **Scope = the owner's two rulings.** Ruling 1 (`45e5ddf`, 13:12 MST): implement all three oracle legs "in order to do it right." Ruling 2 — the amendment (`a842fef`, 22:00 MST): the ask-hang fix PUNTS mid-call injection ("make the same concession as pi. it's clean, and it works"). Scope = leg 3 (the blocked-parent auto-reply valve) + leg 2 (foreground attention marks, so the human SEES why the child reported "supervisor unavailable" — because it asked). Leg 1 (busy-run delivery INTO blocking calls) is explicitly OUT: no new machinery steers asks into blocking tool calls; delivery at natural turn boundaries where the loop law already permits it stays as-is (the standing idle-parent wake + next-drain path, untouched).
- **Oracle: pi-subagents 0.88.1 installed at `~/.pi/agent/npm/node_modules/pi-subagents/` — version re-read from `package.json` this session (the I99 discipline; the install moved 0.79.1 → 0.88.1 on 2026-11-15).** All cites below verified against that tree:
  - **The valve** (`src/intercom/native-supervisor-channel.js:809-826`): in the request poll, for a pending `expectsReply` request whose run is awaited by a blocking workflow child (`runState(request).blockingWorkflowChildren?.has(request.runId)` — populated at `src/runs/foreground/subagent-executor.js:6322-6323` when a launched child is awaited, deleted in the `finally` at `:6454-6455`), pi AUTO-WRITES the reply: `{type: "subagent.supervisor.reply", requestId, createdAt: now, message: "", error: "Supervisor unavailable: the parent is blocked in an async:false workflow and cannot answer this request. Report the blocker and any partial results, then stop. Relaunch the workflow with async:true to allow supervisor replies."}` — then marks the file seen, records the request resolved, cleans it up, and `continue`s: never registered pending, never surfaced. A write failure logs and retries next poll (no seen-mark). Pi's own comment: "Pi cannot deliver an ask behind the workflow tool call that awaits this child. Return a tool error instead of renewing an unreachable ask until the run deadline."
  - **The child's error law** (`native-supervisor-channel.js:117-118`, inside `waitForReply`): after the reply's type/requestId/message-String shape checks pass, `if (typeof parsed.error === "string") throw new Error(parsed.error)` — the valve surfaces to the child model as a TOOL ERROR carrying the message verbatim. **tart's child (`lib/tart/tools/contact_supervisor.rb:150-176`) reads only `message` and would render `"**Reply from supervisor:**\n"` — an EMPTY reply. The valve is inert without this leg.**
  - **The foreground attention marks** (`native-supervisor-channel.js:389-403` `markForegroundSupervisorAttention`, called at `:839`/`:877` in the register-pending arm): the remembered foreground child (status "detached") gets `activityState = "needs_attention"`, `currentTool = "contact_supervisor"`, `lastActivityAt = request.createdAt`, `currentToolStartedAt = request.createdAt`, `updatedAt = now`; the run's `updatedAt` is touched (the widget repaint trigger). The clear (`:401-417` `clearForegroundSupervisorAttention`, called at `:619` on the parent-tool reply arm) is SKIPPED while another `expectsReply` request pends for the same run, and applies only while the child is still "detached" — a settled child makes the marks moot. **In pi the valve arm never marks (it `continue`s first); tart's owner scoping REQUIRES the mark on the valve shape (the whole point: the human sees WHY the child reported "supervisor unavailable") — a deliberate, recorded port delta, not silent drift.**
  - pi's widget vocabulary for the tool fact: `tool ${node.currentTool}` (`src/tui/fleet-status.js:84-85`; `src/tui/fleet.js:485-486`).
- **Tart seams (all cites at the base tree, see G10):**
  - `lib/tart/subagents/supervisor.rb` — `SupervisorChannel` (:160-489): ONE 0.25s poll thread, `tick` (:292) = `sweep_pending` + `scan_requests` (:305); the scan order today: glob → `seen?` → I99's `owned_request_file?` (:399, the per-dir `sessionId` guard) → `mark_seen` → parse → poison-unlink → progress-unlink → lifecycle-unlink → register pending → `surface` (:371). `surface` = `hooks.send_next_turn(...)` + `kernel.async { loop_for_wake&.wake }`. `reply_payload` (:457) = `{type:, requestId:, createdAt:, message:}` — no error key. `run_terminal?` (:358) reads the run's status.json from disk (the lifecycle's inactive arm) — reusable as the marks' clear probe. I99's `owner_id:` callable (:176-186, threaded by `Subagents.register` at `lib/tart/subagents.rb:250-253`) is the PRECEDENT shape for threading a Manager consult with a nil default = today's bytes (D5).
  - `lib/tart/subagents/manager.rb` — the foreground record law: `spawn_run(async: false)` appends the record to `@runs` (:264) then blocks in `wait_for_exit` (:632) until the child's exit-pipe EOFs and `settle_run` flips it terminal — **so an `async: false` record in `@runs` with `state: :running` IS pi's `blockingWorkflowChildren` entry, exactly for the awaited window** (the only spawn path for foreground runs is the tool call's blocking wait; interrupts settle the record stopped in `wait_for_exit`'s rescue). `box_snapshot` (:1172-1186) computes `row[:attention]` from `@supervisor_channel&.pending` run-ids (:1184-1185). `session_owner_id` (:478, I99 S2) resolves outside `@mutex` (the callable-never-under-lock discipline).
  - `lib/tart/subagents.rb` — `register` (:236-259) constructs the channel with the `owner_id:` resolver; the valve's predicate threads HERE (internal — register's own signature is unchanged; both production sites `bin/tart:310`/`:457` route through it).
  - `lib/tart/tools/contact_supervisor.rb` — the child's blocking wait `wait_for_reply` (:150-164) polls `supervisor-replies/<id>.json` every 250ms to the deadline; `read_reply` (:166-176) validates type/requestId/message-String and the success path returns `"**Reply from supervisor:**\n#{message}"`; the timeout arm returns `{error: "Timed out waiting for supervisor reply."}` (pi-verbatim). `SafeExecute` (I94 E5) keeps an `ArgumentError`'s message byte-exact inside the `{error:}` result — the port's tool-error channel for pi's `throw new Error(...)`.
  - `lib/tart/render/subagent_box.rb` — `job_activity` (:413-421) / `step_activity` (:429-433): a RUNNING row with `attention` renders `format_activity_label(started_at, "needs_attention", last_update)` ("no activity for Xs"; the frozen I79 label law); terminal rows render the frozen "active now". `stable_key` (:83-88) includes `attention` (flips repaint) but no tool fact exists today.
  - `lib/tart/render/chat.rb:1875-1947` — `subagent_box_rows` passes `manager.box_snapshot` rows STRAIGHT to `SubagentBox.render`; a new row key flows through untouched (the I99-verified zero-render-change seam).
- **Prior art / house law:** I99 (`notes/spec-digest-20261115T203325Z-subagent-session-ownership.md`) — the `owner_id:` nil-default-direct-construction law (D5), the ownership guard precedes every new consumer, foreign/unstamped asks are never registered/answered/unlinked; I79 (the box) — the attention fact + frozen label bytes + the nil-tolerance additive law for row facts (`model`/`context` precedent); I48 (the wake law); I94 (SafeExecute's ArgumentError-verbatim idiom); I96/I97/I98 frozen surfaces (byte-intact constraints). BRIEF §2 (frozen stack), §8 (exact-parity program; deviations itemized never silent).
- **Measured baselines (this session, cold, at the base tree):** full suite **1601 runs / 11456 assertions / 0F / 0E / 5S** (`TERM=xterm-256color COLORTERM=truecolor bundle exec rake`, wall ~3.5 min); standalone: subagents_intercom **28/269**, subagent_box **30/128**, subagents **39/323**, subagents_health **11/104**, subagents_session_ownership **8/113**, subagents_wake_wiring **6/147**, architect_loop **26/455**, subagents_e2e **12/246** (all 0F/0E/0S). Whole-file shas recorded in the gates' stays-intact table.
- **Open questions (spec decisions taken — see the Specification's decision log):** OQ1 the valve reply's message bytes (adapted vs verbatim); OQ2 the mark's clear law (run-terminal sweep vs ask-resolution); OQ3 the asking-tool render bytes and the subagent_box.rb touch (the itemize-and-defend case); OQ4 the child env's dropped ask-timeout key (a pi fidelity gap the bounded absent-arm probe works around — owner-routable, out of scope).

## Specification

- **Objective (BRIEF §8 discipline: a pi-parity cure, deviations itemized).** Cure the foreground `contact_supervisor` ask hang (`new_problems.md` § 2026-11-15 13:08 MST) with the owner-ruled scope: (1) the **blocked-parent valve** — an owned `expects_reply` ask from a run the parent's tool call is blocked awaiting receives an immediate deterministic auto-reply, never the 10-minute deadline, never a silent hang; (2) **foreground attention marks** — the box surfaces the asking foreground child (attention + the asking tool visible) at ask time so a human sees the ask event even when the valve auto-answers it. Mid-call injection stays PUNTED (owner ruling `a842fef`): no new machinery steers asks into blocking tool calls; the standing idle-parent wake + next-drain delivery is untouched.

- **Decision log (the Grounds' OQs, decided and why):**
  - **D1 — the valve message is ADAPTED, not verbatim** (OQ1). Frozen bytes (the new constant `Supervisor::BLOCKED_PARENT_ERROR`):
    `"Supervisor unavailable: the parent is blocked in a foreground subagent call and cannot answer this request. Report the blocker and any partial results, then stop. Relaunch the subagent with async: true to allow supervisor replies."`
    Why: pi's string names pi-only machinery ("an async:false workflow" / "Relaunch the workflow") — tart has no workflow tool; "foreground" is tart's own name for the async:false shape (the Manager's field law, the plan's own vocabulary), and the fix clause keeps the subagent tool's param token (`async: true` — the tool's own guidance text "async defaults to true"). The middle sentence ("Report the blocker and any partial results, then stop.") is pi-verbatim — it instructs the child identically in both worlds. The reply payload keeps pi's exact shape: `{type: REPLY_TYPE, requestId:, createdAt:, message: "", error: BLOCKED_PARENT_ERROR}` — `message` empty-String, `error` the valve text, key order type/requestId/createdAt/message/error (tart's `reply_payload` order + the error key appended last, the additive-last law).
  - **D2 — the mark's clear law is the run-terminal sweep, not ask-resolution** (OQ2). The mark is set at valve time and clears when the run's status.json flips terminal (or its dir vanishes) — probed by the channel's existing `run_terminal?`-style disk read, swept on the same 0.25s poll. Clearing at the valve write would erase the mark inside one poll tick, before any human frame could observe it — defeating the owner's stated purpose ("why did the child report 'supervisor unavailable'? — because it asked"). **The pi pending-skip posture holds BY CONSTRUCTION**: the mark is run-scoped (not request-scoped) and outlives every ask of the run; it clears only at run-terminal, where no `expectsReply` of that run can still be pending (the lifecycle sweep closes them inactive first). pi's reply-path clear arm (`:619`) is NOT ported as a separate mechanism — in tart, valve-answered asks are never pending, so no reply can ever target a marked run (recording the reasoning, not the dead code).
  - **D3 — the asking-tool render composes pi's `tool <name>` prefix; `render/subagent_box.rb` takes exactly ONE additive leg** (OQ3, the itemize-and-defend case): the Manager CAN carry the facts (it does — see L4), but the VISIBILITY of the asking tool is text composition that lives only in `Render::SubagentBox.job_activity`/`step_activity` (the sole consumers of the attention fact); no Manager-side fact can surface bytes the render never reads, and reusing `row[:error]` would violate the error contract. Frozen bytes: a RUNNING row carrying BOTH `attention` and `attention_tool` renders the activity detail as `"tool #{attention_tool} · #{<the existing attention label>}"` (e.g. `tool contact_supervisor · no activity for 3s`; the prefix form is pi's own widget vocabulary — `fleet-status.js:84-85`). When `attention_tool` is nil/absent, every existing byte is unchanged (the I79 nil-tolerance additive law — the same law `model`/`context` rode). `render/chat.rb` takes ZERO changes (rows flow through `subagent_box_rows` untouched — verified in the Grounds). `stable_key` is UNCHANGED: the tool fact never flips independently of `attention` (it is born and dies with the mark, and `attention` is already keyed).
  - **D4 — the child env's dropped ask-timeout key stays dropped** (OQ4). The closed pick list (`manager.rb` `child_env`) omits `<IDENTITY>_INTERCOM_ASK_TIMEOUT_MS`, so a real child always rides the 10-min default (pi passes the full parent env — a pre-existing fidelity gap). NOT fixed here: the cure makes the deadline unreachable for the foreground shape, the pick list's closed-env law (I73/I80) grows only with owner-ruled law, and the bounded absent-arm probe needs no env surgery (it measures the no-reply window and kills the child). Owner-routable residual, recorded.

- **Laws (the contract the builder implements):**
  - **L1 — the valve predicate.** `SupervisorChannel` gains `foreground_awaited:` (a callable, arity 1, `(run_id) -> bool`; nil default = NEVER valved — today's bytes, reachable only by direct construction, the I99 `owner_id:` D5 shape). `Subagents.register` threads `->(run_id) { manager.foreground_run_awaited?(run_id) }`. `Manager#foreground_run_awaited?(run_id)` is public and returns true exactly when `@runs` holds a record with `id == run_id.to_s` AND `async == false` AND `state == :running` — the awaited window (Grounds: the record's running life IS pi's `blockingWorkflowChildren` membership). The callable is invoked OUTSIDE every lock (the `session_owner_id` discipline) and a raising callable reads as false (a broken consult must not spin the poll loop — pi's "an unreadable status counts as not owned" posture).
  - **L2 — the valve arm, in the scan.** In `scan_requests`, for an OWNED, parsed, `expects_reply`, lifecycle-pending request whose `foreground_awaited.(request[:run_id])` is true — BEFORE any pending registration or surface — the channel: (a) writes the valve reply atomically to `reply_path(request)` with the D1 payload; (b) on write failure: warn once per attempt (the surface-failure warn idiom) and leave the path UNSEEN so the next tick retries (pi's `continue`-without-seenFiles); (c) on success: `mark_seen`, remove the request file, record the mark (L3), kick the box draw through the kernel bridge (`@kernel&.async {}` rescue nil — `Manager#kick_box_draw`'s idiom), and SKIP register+surface entirely (pi's valve arm `continue`s before `sendMessage`: no queue entry, no wake kick — the parent's queue stays clean of an ask it provably cannot answer). The seen-mark ordering moves after the valve decision for every arm (behavior-neutral: the iteration is single-threaded on the poll thread and no yield sits between parse and action; `@seen` is poll-thread-only state).
  - **L3 — the marks registry.** The channel holds `@foreground_attention`: `{run_id(String) => {tool: "contact_supervisor", since: request[:created_at]}}` under `@mutex`, set at valve time (L2c), public reader `foreground_attention` returning a dup (the `pending` reader idiom). The sweep drops an entry when its run is terminal on disk or its run dir is gone (the `run_terminal?` disk read; swept on the same `tick` as `sweep_pending`). The registry is bounded by valve-ask count (entries clear at run-terminal; the leak window is runs that never settle AND never lose their dir — accepted, pi's own correlations carry retention bounds).
  - **L4 — the facts through the snapshot.** `box_snapshot` derives `row[:attention]` from (pending run-ids ∪ marks keys) and adds `row[:attention_tool]` (the mark's tool, else nil — the pending-derived attention of ASYNC asks keeps today's bytes exactly: no tool, no prefix). Both row keys are additive, nil-tolerant, always-present-with-nil-default beside `attention` (the I79 row-fact law). `render/chat.rb` untouched.
  - **L5 — the child's error law.** `ContactSupervisor#wait_for_reply`/`read_reply`: after the existing shape checks pass, a reply whose `"error"` is a String RAISES `ArgumentError` with exactly those bytes (SafeExecute's I94 E5 keeps ArgumentError messages verbatim in the `{error:}` result — the port of pi's `throw new Error(parsed.error)` at `:117-118`); the request file is unlinked on the reply path exactly as today (the raise rides after the unlink — pi removes the file in the catch, same effect). A reply with no error key returns today's `"**Reply from supervisor:**\n#{message}"` bytes EXACTLY (the existing pin holds unedited).
  - **L6 — async asks and every standing surface are untouched.** The valve fires ONLY through L1's predicate (async runs never match; direct-construction channels never valve). The register+surface+wake path, the lifecycle sweep, the reply/discover fallbacks, `pending_text`, I99's ownership guard (which still precedes the valve — a foreign/unstamped ask is never valved, never marked, its file untouched), the I48 wake law, the ask deadline constant (600_000, unchanged — the valve makes it unreachable for this shape, it is not shortened), and the closed child-env pick list are all byte-frozen where untouched. No new threads (the poll thread remains the channel's one thread). No new status.json keys (the marks are channel registry state, never disk).

- **Deliverables.** Production: `lib/tart/subagents/supervisor.rb` (the valve + marks + `BLOCKED_PARENT_ERROR` + the scan/sweep wiring), `lib/tart/subagents/manager.rb` (`foreground_run_awaited?` + the `box_snapshot` facts), `lib/tart/subagents.rb` (register threads the predicate), `lib/tart/tools/contact_supervisor.rb` (L5), `lib/tart/render/subagent_box.rb` (the D3 leg). Tests: ONE new file `test/supervisor_ask_delivery_test.rb` with EXACTLY 10 pins:
  1. `test_valve_constant_and_payload_shape` — `BLOCKED_PARENT_ERROR` bytes; the D1 payload law (type/requestId-match/Integer createdAt/message ""/error) read off the written reply file.
  2. `test_valve_answers_a_foreground_ask_without_registering_or_surfacing` — direct-constructed channel WITH the predicate (the register shape); staged owned ask; reply file appears; request file gone; `pending` empty; the hooks queue EMPTY (nothing surfaced); the marks registry holds `{tool: "contact_supervisor", since: <createdAt>}`; the kernel bridge captured a kick.
  3. `test_valve_never_fires_when_the_run_is_not_foreground_awaited` — same channel, predicate false: the ask registers pending + surfaces with today's bytes; NO reply file.
  4. `test_nil_predicate_is_today_s_bytes` — no `foreground_awaited:` kwarg: the staged ask registers + surfaces exactly as base (the D5 default).
  5. `test_valve_respects_session_ownership` — a foreign ask (sessionId mismatch) with the predicate true: never valved, never marked, file untouched (I99's guard precedes the valve).
  6. `test_child_tool_raises_the_error_reply_verbatim` — a staged error-reply file → `execute` returns `{error: BLOCKED_PARENT_ERROR}` byte-exact; the no-error reply path is covered by the EXISTING intercom pin (unedited).
  7. `test_marks_flow_to_the_box_snapshot_and_render` — Manager + channel + predicate; valved ask; snapshot row `attention: true`, `attention_tool: "contact_supervisor"`; `Render::SubagentBox.render` shows `tool contact_supervisor · ` in the activity detail; a pending-derived attention row (no mark) renders WITHOUT the prefix (today's bytes).
  8. `test_marks_clear_on_the_terminal_flip_and_dir_vanish` — after the valve, flip the run's status.json to a terminal state → one tick → the mark is gone, snapshot `attention` false; a mark whose run dir is deleted → one tick → gone.
  9. `test_valve_write_failure_retries_next_tick` — one-shot `Supervisor.atomic_write_json` stub that raises (the TOCTOU tests' stub idiom): the tick leaves no reply and does NOT mark the path seen; unstub; the next tick writes the reply (the not-seen retry law).
  10. `test_the_foreground_round_trip_is_valve_answered_and_completes` — the hermetic live leg (the probe as a pin): MockLLMServer; `Subagents.register` (print-boot shape, kernel/agent nil); `spawn_run(async: false)` on a background thread; the child asks; the valve reply lands within 2000 ms of the request file's appearance; the child's NEXT captured request carries the valve error as the tool result; NO "Timed out waiting for supervisor reply." anywhere; the run settles `:completed`; the blocked spawn thread returns; post-settle snapshot `attention` false; the request file is gone.
  No existing test file is edited (all existing intercom/box/wake/e2e/architect_loop/ownership pins use direct construction or async children — verified in the Grounds).

- **Output format.** Raw facts in the lane report: the diffstat, the standalone pin-file output (`N runs, M assertions, 0 failures, 0 errors, 0 skips`), the full-suite output, the two-arm probe outputs (absent at base / delivered at the lane tree) with the sentinel lines, and the stays-intact sha table (whole-file, `git hash-object`, 64-char, diff-checked never re-typed).

- **Tool guidance (exact, tested this session).** House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` (cwd the tart checkout / lane worktree). Standalone: `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/<file>.rb`. The probe: `bundle exec ruby -Itest /tmp/t100-probe.rb` from the repo root (the lane copies it to `build/I100-supervisor-ask-delivery-core/scratch/t100-probe.rb`; minitest-free, prints sentinel lines). `BUNDLE_GEMFILE` may be exported in the driving shell — prefix CLI/bundle runs with `env -u BUNDLE_GEMFILE` where it matters. Oracle re-verification before coding: `grep -m1 '"version"' ~/.pi/agent/npm/node_modules/pi-subagents/package.json` (expect 0.88.1; if it moved, re-verify the Grounds' cites and record the version read).

- **Boundaries.** MAY touch (the whole touch set, no globs): `lib/tart/subagents/supervisor.rb`, `lib/tart/subagents/manager.rb`, `lib/tart/subagents.rb`, `lib/tart/tools/contact_supervisor.rb`, `lib/tart/render/subagent_box.rb`, `test/supervisor_ask_delivery_test.rb` (new), `build/I100-supervisor-ask-delivery-core/{scratch/**, report.md}`. MUST NOT touch (byte-intact, sha-pinned in the gates): `lib/tart/tools/safe_execute.rb` (I96), `lib/tart/schemas/tools.rb` (I97 seam), `lib/tart/agent/chat.rb` (I98 belt), `lib/tart/render/chat.rb`, `lib/tart/agent/loop.rb` (the I48 wake law), `lib/tart/hooks.rb`, `lib/tart/tools/subagent.rb`, `lib/tart/agent/session.rb`, every existing test file, `bin/tart`, status.json's key set (additive-only at most — and this iteration needs NO new key), `Gemfile.lock` (the standing self-checksum heal class restores base bytes pre-report if it fires; the I96/I97/I98 adjudication). OUT OF SCOPE: mid-call injection machinery (punted), the ask deadline constant, busy-run delivery into blocking calls, the child-env ask-timeout pick (D4), runs-root relocation, the pre-I99 orphan disk leak, ENTRY 2 (session-succession). No new threads. No new env keys.

- **Lane plan.** ONE lane, repo **tart**, base **`8a9d1e1`** (origin/main, PR #24 merged — provision the SHA, not the ref; the space checkout sits at `bebb220`, tree-identical, and is NOT the lane worktree). The machine-readable declaration is the ```lanes block below.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/subagents/supervisor.rb
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents.rb
    - lib/tart/tools/contact_supervisor.rb
    - lib/tart/render/subagent_box.rb
    - test/supervisor_ask_delivery_test.rb
```

- **Effort.** Set at dispatch by the driver (`architect dispatch --effort`); standing role routing (architect.yaml): builder `zai/glm-5.3-flash:high`. One line of why: a five-file surgical seam edit plus a 10-pin hermetic battery on proven idioms — no novel machinery, but the scan-order surgery and the two-arm gate deserve high reasoning.

## Acceptance Criteria

**AC1 — the blocked-parent valve (a foreground ask is NEVER a silent hang).** For an OWNED `expects_reply` ask whose run is foreground-awaited (the parent's tool call blocked awaiting it — the Manager's `async:false`+`:running` window), the channel writes the deterministic auto-reply at scan time, BEFORE any pending registration or surface: payload `{type: REPLY_TYPE, requestId:, createdAt:, message: "", error: BLOCKED_PARENT_ERROR}` with the D1 bytes; the request file is removed; nothing registers pending; nothing surfaces (no queue entry, no wake kick). The child receives the error as a TOOL ERROR and proceeds; the 10-minute deadline (unchanged constant) is unreachable for this shape. A write failure leaves the path unseen and retries next tick. The valve NEVER fires for: async runs, non-awaited runs, channels constructed without the predicate (nil = today's bytes), or foreign/unstamped asks (the I99 ownership guard precedes it). PROOF: the two-arm `valve-probe` gate — at base `VALVE_REPLY_MS=none` + `PENDING_REGISTERED=true` + `QUEUED_SURFACED=true` + `CHILD_STILL_BLOCKED=true` (the defect shape, bounded); at the lane tree the reply lands within the gate's 2000 ms measured bound, `CHILD_REPORTS_BLOCKER=true`, `CHILD_TIMEOUT_ERROR=false`, `FINAL_STATE=completed`, `REQUEST_FILE_GONE=true`; plus pins 1-5, 9 (the payload shape, the no-register/no-surface law, the predicate's negative arms, the nil default, the ownership precedence, the retry law).

**AC2 — the child's error law (the valve is visible to the child as an error, not an empty reply).** A reply payload whose `"error"` is a String makes `contact_supervisor` return `{error: <those exact bytes>}` (the ArgumentError-verbatim idiom); the no-error reply path keeps today's `"**Reply from supervisor:**\n<message>"` bytes EXACTLY — the existing intercom pin holds unedited (sha-frozen in `stays-intact`). PROOF: pin 6 + the `intercom-family` gate.

**AC3 — foreground attention marks (the human SEES the ask event, even valve-answered).** At valve time the asking run's box row carries `attention: true` AND `attention_tool: "contact_supervisor"`; the render composes the asking tool into the running row's activity detail as `tool contact_supervisor · <the existing attention label>`; when the tool fact is absent every existing byte is unchanged (the nil-tolerance additive law — the frozen box battery unedited); the mark clears within one poll of the run's terminal flip or dir vanish, and the pi pending-skip posture holds by construction (D2: the mark is run-scoped and clears only where no `expectsReply` of that run can still pend); mark set/clear kicks the box draw through the kernel bridge. Async asks' pending-derived attention keeps today's bytes (no tool, no prefix). PROOF: pins 2, 7, 8 + the delivered arm's `MARK_CLEARED_AFTER_SETTLE=true`.

**AC4 — async asks and every standing delivery surface are unaffected.** The register+surface+wake path, the lifecycle sweep, the reply/discover fallbacks, `pending_text`, the I48 wake law, and the ask deadline are byte-frozen where untouched: `agent/loop.rb` + `hooks.rb` sha-pinned; the intercom (28/269), wake-wiring (6/147), session-ownership (8/113), e2e (12/246), box (30/128), subagents (39/323), health (11/104), architect_loop (26/455) families green standalone UNEDITED with their measured literals. PROOF: the `intercom-family` gate + `stays-intact`.

**AC5 — seams, scope, and the floor.** The production touch set is EXACTLY the five declared files; tests add EXACTLY the one new pin file (10 pins, no existing test file edited); `render/chat.rb`, I96 `safe_execute.rb`, I97 `schemas/tools.rb`, I98 `agent/chat.rb` byte-intact (sha table); status.json gains NO new key; no new threads; the suite floor grows by exactly the declared pins: **1601 → 1611 runs / 0F / 0E / 5S** at the lane tree. PROOF: `scope` + `stays-intact` + `suite`.

**AC6 — the hermetic two-arm proof.** The gate battery runs BOTH arms from one command each: the absent arm (base) RUNS the measured defect shape bounded (no valve, queue-only surface, the child blocked, bounded teardown); the delivered arm (lane tree) answers + marks + clears. All six gates PASS at the lane tree (`architect gate supervisor-ask-delivery`), and the rehearsal stamp records the absent-arm greens at base.

```gates
---
# I100 gate battery — bespoke, 6 gates, era prefix t100 (mktemp-only
# scratch /tmp/t100*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart (the checkout sits at
# bebb220, tree-identical to the declared base 8a9d1e1; tolerated owner
# residue = the standing Gemfile.lock heal). The lane suite literal is
# by construction (1601 + 10 when the declared pin file is present).
# /bin/sh: no set -e — every leg chains its own exit; every gate ends
# in a sentinel echo + stdout_match; NO case inside $( ); shas
# diff-checked never re-typed; two-arm gates use "<ID>_OK arm=absent|
# delivered"; grep literals match the embedded probe's print
# vocabulary. NEVER nohup.
- id: suite
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1601,
    # pin file absent). Lane tree: ec=0, exactly 1601 + 10 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1601
    [ -f test/supervisor_ask_delivery_test.rb ] && want=$((want + 10))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC3
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (pin file absent at base).
    # Deliverable arm: the new file standalone — exactly 10 runs,
    # 0F/0E, 0S (no live-keyed legs; the round-trip pin rides the
    # mock server, hermetic).
    if [ ! -f test/supervisor_ask_delivery_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/supervisor_ask_delivery_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -qE "^ *10 runs, " || { echo "FAIL pins: runs literal drift (want 10)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: valve-probe
  ac: AC1, AC3, AC6
  cwd: repos/tart
  cmd: |-
    # TWO ARM, both RUN the probe end-to-end through the PRODUCTION
    # registration path (Subagents.register; a real bin/tart -p
    # foreground child over the mock server; kernel/agent nil = the
    # print-boot defect posture). ABSENT arm (base): the measured
    # defect shape — no valve reply inside the 4s watch, the ask
    # registers pending, the surface is queue-only, the child stays
    # blocked, bounded teardown. DELIVERED arm (lane): the valve reply
    # lands within 2000 ms of the request file's appearance, the
    # child's tool result carries the blocker, no timeout error, the
    # run completes, the mark clears after settle, the request file
    # is gone. MARK_OBSERVED / MARK_TOOL_OBSERVED are printed
    # best-effort evidence (the deterministic marks proof is pins
    # 7/8) — NOT gated (the I87 no-timing-bet law).
    arm=absent
    [ -f test/supervisor_ask_delivery_test.rb ] && arm=delivered
    cat > /tmp/t100-valve-gate.rb <<'RUBY'
    require "test_helper"
    require "support/mock_llm_server"
    require "tmpdir"
    require "fileutils"
    require "json"
    home = Dir.mktmpdir("t100-gate-home-")
    cwd = Dir.mktmpdir("t100-gate-cwd-")
    server = MockLLMServer.new.start
    manager = nil
    spawner = nil
    mark_observed = false
    tool_observed = false
    reply_delta_ms = nil
    reply_payload = nil
    begin
      server.script([
        {type: :stream, tool_calls: [{id: "ask1", name: "contact_supervisor",
                                      arguments: {reason: "need_decision", message: "T100-FOREGROUND-ASK"}}]},
        {type: :stream, content: "CHILD DONE AFTER VALVE"}
      ])
      hooks = Tart::Hooks.new
      manager = Tart::Subagents.register(
        hooks: hooks, kernel: nil, agent: nil, cwd: cwd, home: File.join(home, "subagents"),
        identity: "pi",
        env: {"PATH" => ENV["PATH"], "HOME" => home,
              "PI_API_KEY" => "gate-key", "PI_API_BASE" => server.url},
        root: File.join(home, ".tart")
      )
      spawner = Thread.new do
        Thread.current.report_on_exception = false
        manager.spawn_run(agent: "worker", task: "ask the supervisor mid-run",
                          async: false, timeout_ms: 0, tool_timeout_ms: 0)
      end
      request_path = nil
      deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + 20
      until request_path
        Dir.glob(File.join(manager.home, "*", "control", "supervisor-requests", "*.json")).each do |path|
          payload = JSON.parse(File.read(path)) rescue next
          request_path = path if payload["message"] == "T100-FOREGROUND-ASK"
        end
        break if request_path || Process.clock_gettime(Process::CLOCK_MONOTONIC) > deadline
        sleep 0.05
      end
      abort "GATE_FAIL: the child never asked" unless request_path
      run_id = File.basename(File.dirname(File.dirname(File.dirname(request_path))))
      request_payload = JSON.parse(File.read(request_path))
      seen_at = Process.clock_gettime(Process::CLOCK_MONOTONIC)
      puts "REQUEST_SEEN run=#{run_id}"
      reply_path = File.join(File.dirname(File.dirname(request_path)),
                             "supervisor-replies", "#{request_payload["id"]}.json")
      deadline = seen_at + 4.0
      until reply_delta_ms || Process.clock_gettime(Process::CLOCK_MONOTONIC) > deadline
        if File.file?(reply_path)
          reply_delta_ms = ((Process.clock_gettime(Process::CLOCK_MONOTONIC) - seen_at) * 1000).round
          reply_payload = JSON.parse(File.read(reply_path))
        else
          sleep 0.05
        end
      end
      if reply_delta_ms
        puts "VALVE_REPLY_MS=#{reply_delta_ms}"
        puts "VALVE_TYPE=#{reply_payload["type"].inspect}"
        puts "VALVE_REQUEST_ID_MATCH=#{reply_payload["requestId"] == request_payload["id"]}"
        puts "VALVE_MESSAGE_EMPTY=#{reply_payload["message"] == ""}"
        puts "VALVE_ERROR=#{reply_payload["error"].to_s.lines.first.to_s.strip}"
      else
        puts "VALVE_REPLY_MS=none"
      end
      until !spawner.alive? || Process.clock_gettime(Process::CLOCK_MONOTONIC) > seen_at + 20
        row = manager.box_snapshot[:rows].find { |r| r[:id] == run_id }
        if row
          mark_observed ||= row[:attention] == true
          tool_observed ||= row[:attention_tool] == "contact_supervisor" if row.key?(:attention_tool)
        end
        break if reply_delta_ms.nil? && Process.clock_gettime(Process::CLOCK_MONOTONIC) > seen_at + 1.0
        sleep 0.05
      end
      if reply_delta_ms
        deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + 20
        while spawner.alive? && Process.clock_gettime(Process::CLOCK_MONOTONIC) < deadline
          sleep 0.05
        end
        record = manager.runs.find { |r| r[:id] == run_id }
        tool_messages = server.captured_requests.flat_map { |req| req["messages"] }
        puts "CHILD_REPORTS_BLOCKER=#{tool_messages.any? { |m| m["role"] == "tool" && m["content"].to_s.include?("Supervisor unavailable") }}"
        puts "CHILD_TIMEOUT_ERROR=#{tool_messages.any? { |m| m["role"] == "tool" && m["content"].to_s.include?("Timed out waiting for supervisor reply") }}"
        puts "FINAL_STATE=#{record && record[:state]}"
        puts "MARK_OBSERVED=#{mark_observed}"
        puts "MARK_TOOL_OBSERVED=#{tool_observed}"
        row = nil
        clear_deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + 3
        begin
          row = manager.box_snapshot[:rows].find { |r| r[:id] == run_id }
          break if row && row[:attention] != true
          sleep 0.1
        end while Process.clock_gettime(Process::CLOCK_MONOTONIC) < clear_deadline
        puts "MARK_CLEARED_AFTER_SETTLE=#{!row.nil? && row[:attention] != true}"
        puts "REQUEST_FILE_GONE=#{!File.file?(request_path)}"
      else
        puts "PENDING_REGISTERED=#{manager.supervisor_channel.pending.any? { |r| r[:run_id] == run_id }}"
        queued = hooks.pending_next_turn
        puts "QUEUED_SURFACED=#{queued.any? { |q| q[:custom_type] == "subagent_supervisor_request" && q[:content].to_s.include?("T100-FOREGROUND-ASK") }}"
        puts "CHILD_STILL_BLOCKED=#{spawner.alive?}"
        tool_messages = server.captured_requests.flat_map { |req| req["messages"] }
        puts "CHILD_TIMEOUT_ERROR=#{tool_messages.any? { |m| m["role"] == "tool" && m["content"].to_s.include?("Timed out") }}"
        record = manager.runs.find { |r| r[:id] == run_id }
        Process.kill("-KILL", record[:pgid]) if record && record[:pgid]
        deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + 10
        while spawner.alive? && Process.clock_gettime(Process::CLOCK_MONOTONIC) < deadline
          sleep 0.05
        end
        puts "TEARDOWN_CLEAN=#{!spawner.alive?}"
      end
    ensure
      manager&.shutdown
      server.stop
      FileUtils.rm_rf(home)
      FileUtils.rm_rf(cwd)
    end
    RUBY
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest /tmp/t100-valve-gate.rb 2>&1); ec=$?
    echo "$out" | grep -E "REQUEST_SEEN|VALVE_|PENDING_|QUEUED_|CHILD_|FINAL_STATE|MARK_|TEARDOWN_|GATE_FAIL"
    [ "$ec" -eq 0 ] || { echo "FAIL valve-probe: probe ec=$ec"; exit 1; }
    echo "$out" | grep -q "^REQUEST_SEEN run=" || { echo "FAIL valve-probe: the child never asked"; exit 1; }
    if [ "$arm" = absent ]; then
      echo "$out" | grep -q "^VALVE_REPLY_MS=none$" || { echo "FAIL valve-probe: base answered the ask (defect shape gone?)"; exit 1; }
      echo "$out" | grep -q "^PENDING_REGISTERED=true$" || { echo "FAIL valve-probe: base no longer registers the ask"; exit 1; }
      echo "$out" | grep -q "^QUEUED_SURFACED=true$" || { echo "FAIL valve-probe: base surface no longer queue-only"; exit 1; }
      echo "$out" | grep -q "^CHILD_STILL_BLOCKED=true$" || { echo "FAIL valve-probe: base child no longer blocks"; exit 1; }
      echo "$out" | grep -q "^TEARDOWN_CLEAN=true$" || { echo "FAIL valve-probe: bounded teardown broken at base"; exit 1; }
    else
      ms=$(echo "$out" | sed -n 's/^VALVE_REPLY_MS=//p')
      if [ -z "$ms" ] || [ "$ms" = none ]; then echo "FAIL valve-probe: no valve reply at the lane tree"; exit 1; fi
      [ "$ms" -le 2000 ] || { echo "FAIL valve-probe: valve reply took ${ms}ms (> 2000ms bound)"; exit 1; }
      echo "$out" | grep -q "^VALVE_REQUEST_ID_MATCH=true$" || { echo "FAIL valve-probe: reply requestId mismatch"; exit 1; }
      echo "$out" | grep -q "^VALVE_MESSAGE_EMPTY=true$" || { echo "FAIL valve-probe: valve message not empty-string"; exit 1; }
      echo "$out" | grep -q "^CHILD_REPORTS_BLOCKER=true$" || { echo "FAIL valve-probe: the child never reported the blocker"; exit 1; }
      if echo "$out" | grep -q "^CHILD_TIMEOUT_ERROR=true$"; then echo "FAIL valve-probe: the child rode the timeout"; exit 1; fi
      echo "$out" | grep -q "^FINAL_STATE=completed$" || { echo "FAIL valve-probe: the run did not complete"; exit 1; }
      echo "$out" | grep -q "^MARK_CLEARED_AFTER_SETTLE=true$" || { echo "FAIL valve-probe: the mark never cleared after settle"; exit 1; }
      echo "$out" | grep -q "^REQUEST_FILE_GONE=true$" || { echo "FAIL valve-probe: the request file survived"; exit 1; }
    fi
    echo "VALVE_PROBE_OK arm=$arm"
  expect:
    exit_code: 0
    stdout_match: VALVE_PROBE_OK
- id: intercom-family
  ac: AC2, AC4, AC5
  cwd: repos/tart
  cmd: |-
    # The eight standing families this iteration must NOT edit —
    # standalone green with their measured literals at BOTH trees
    # (direct-constructed channels + async children prove the nil
    # default and the predicate's async exclusion kept every standing
    # byte; the box battery proves the render's nil-tolerance leg).
    for spec in "subagents_intercom_test.rb 28 269" "subagents_wake_wiring_test.rb 6 147" "subagents_session_ownership_test.rb 8 113" "subagents_e2e_test.rb 12 246" "subagent_box_test.rb 30 128" "subagents_test.rb 39 323" "subagents_health_test.rb 11 104" "architect_loop_test.rb 26 455"; do
      set -- $spec
      out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "test/$1" 2>&1); ec=$?
      echo "$1: $(echo "$out" | grep -E 'runs, ' | tail -1)"
      [ "$ec" -eq 0 ] || { echo "FAIL intercom-family: $1 ec=$ec"; exit 1; }
      echo "$out" | grep -qE "^ *$2 runs, $3 assertions, " || { echo "FAIL intercom-family: $1 literal drift (want $2/$3)"; exit 1; }
      echo "$out" | grep -q "0 failures, 0 errors, 0 skips" || { echo "FAIL intercom-family: $1 F/E/S drift"; exit 1; }
    done
    echo INTERCOM_FAMILY_OK
  expect:
    exit_code: 0
    stdout_match: INTERCOM_FAMILY_OK
- id: scope
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: the standing Gemfile.lock heal). Lane
    # branch: every porcelain path inside the frozen touch set (the
    # Gemfile.lock exemption is OFF lane branches; the only
    # legitimate movement there is the I85/I86 bundler heal class,
    # itemized in the report). The lane glob is SUFFIX-TOLERANT (the
    # I96 verdict lesson). case/esac as a STATEMENT only — never
    # inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*supervisor-ask-delivery*)
        allow='^(lib/tart/subagents/supervisor\.rb|lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/tools/contact_supervisor\.rb|lib/tart/render/subagent_box\.rb|test/supervisor_ask_delivery_test\.rb)$' ;;
      *)
        allow='^(Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC4, AC5
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the checkout tree is identical to the
    # declared base 8a9d1e1). The regression freeze at the lane tree:
    # the frozen sha table byte-exact (I96/I97/I98 surfaces, the wake
    # law, the hooks seam, the render seam, EVERY existing test file
    # this iteration declares unedited); the production diff confined
    # to the five declared files; the tracked test diff confined to
    # the ONE new pin file.
    base=8a9d1e192caa37ec6c5f1c5bd3a85d321d530676
    for pair in "lib/tart/tools/safe_execute.rb 433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec" "lib/tart/schemas/tools.rb 9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47" "lib/tart/agent/chat.rb b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09" "lib/tart/agent/session.rb bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0" "lib/tart/agent/loop.rb 54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec" "lib/tart/hooks.rb 6fbf8b54f534edfb90634572efdf8f2e564827754a0dbd8b4a798407f3f78553" "lib/tart/tools/subagent.rb a86953ffd69dceb356f39c5270e268d6e25f7eaf8ad68aad9a0bbf5db180670f" "lib/tart/render/chat.rb 92b442fd5683a5c489b62fae0bd952f7ec154531afb5da715e24e787faf690d9" "test/subagents_intercom_test.rb df7761f9bd631e851f4b185a46615ac27e66e0421e97b3907c13c7276367a3b0" "test/subagent_box_test.rb 43179d906db375695052836f806cbdeb663b762d434f8c2e813080cda8f1c56d" "test/subagents_test.rb 6b1cca79f11f05f7b5df5fd843b8cb82988a4b3b5f277f8388dd4cc4d7c63b62" "test/subagents_health_test.rb 1d8d344a970d99150a1ace3d295ff511afaf398d269543552cce48012a0859ba" "test/subagents_session_ownership_test.rb 30a0c0cba148abf58ba8a3277ee8ad25d808aca46ad3bc4ef84b673bc101a6b6" "test/subagents_wake_wiring_test.rb c603fda9525efcf969adbd2251b9b54a493136b486e05f824dc262d7cbe337ed" "test/subagents_e2e_test.rb 729b2a91940c456bb283618c266e3f911d2448d6b1c386f2efb8cfc806117130" "test/architect_loop_test.rb e87b512e24796335df8e89db388d156b83394a62ae6d26e56a829904b9aadb0d" "test/safe_execute_binding_test.rb 0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357" "test/schema_seam_test.rb 9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383" "test/tool_result_persistence_test.rb 0ea6ec5af4be5a0247650ab86e0168f7cedcd5c11bbf7e6c07c7f692a32ee6f8"; do
      set -- $pair
      sha=$(shasum -a 256 "$1" | cut -d" " -f1)
      [ "$sha" = "$2" ] || { echo "FAIL stays-intact: $1 drifted ($sha)"; exit 1; }
    done
    extra=$(git diff --name-only "$base" -- lib bin | grep -vE '^(lib/tart/subagents/supervisor\.rb|lib/tart/subagents/manager\.rb|lib/tart/subagents\.rb|lib/tart/tools/contact_supervisor\.rb|lib/tart/render/subagent_box\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: production diff beyond the five declared files:"; echo "$extra"; exit 1; }
    tdiff=$(git diff --name-only "$base" -- test | grep -vE '^test/supervisor_ask_delivery_test\.rb$' || true)
    [ -z "$tdiff" ] || { echo "FAIL stays-intact: tracked test diff beyond the one new pin file:"; echo "$tdiff"; exit 1; }
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

## Builder Prompt

### core

## The task in one paragraph

Cure the foreground `contact_supervisor` ask hang: a foreground (sync
tool-call) child's ask mid-run surfaces NOTHING today — the parent loop
is blocked in the subagent tool call awaiting that very child,
`Hooks#send_next_turn` is queue-only (lib/tart/hooks.rb:115), and
`Loop#wake` no-ops while a run is in flight (I48), so the ask drains
only after Escape + a new user message and the child otherwise rides
the full 10-minute ask deadline (DEFAULT_ASK_TIMEOUT_MS = 600_000,
supervisor.rb:57). Ship the owner-ruled scope (rulings 45e5ddf +
a842fef): (1) the BLOCKED-PARENT VALVE — an owned expects_reply ask
from a run the parent's tool call is blocked awaiting gets an immediate
deterministic auto-reply (a tool error naming the blocker), never a
silent hang; (2) FOREGROUND ATTENTION MARKS — the box surfaces the
asking foreground child (attention + the asking tool visible) so a
human sees the ask event even when the valve auto-answers it. Mid-call
injection is PUNTED: no new machinery steers asks into blocking tool
calls; the standing idle-parent wake + next-drain delivery is
untouched. Oracle: pi-subagents 0.88.1 at
`~/.pi/agent/npm/node_modules/pi-subagents/src/intercom/native-supervisor-channel.js`.

## Where you work

- Repo: repos/tart (a provisioned worktree at base `8a9d1e1` =
  origin/main, PR #24 merged — provision the SHA, not a ref). Lane
  branch `lane/I100-supervisor-ask-delivery-core`.
- NEVER commit or stage — lane work stays uncommitted in the worktree.
- Scratch + report under `build/I100-supervisor-ask-delivery-core/`
  (scratch/**, report.md). Copy `/tmp/t100-probe.rb` into scratch as
  your defect reference (it prints the absent-arm facts at base).

## Read first (grounds, in order)

1. `new_problems.md` § "sunday november 15, 2026 13:08 mst — foreground
   subagent contact_supervisor asks hang invisibly until the turn is
   forced over" — the verified defect chain with cites, and the two
   owner rulings (13:12 + the 22:00 amendment that PUNTS mid-call
   injection).
2. The iteration file `architecture/I100-supervisor-ask-delivery.md`
   Grounds + Specification — the probe facts measured at base, the
   0.88.1 oracle cites (the valve :809-826; the child error law
   :117-118; markForegroundSupervisorAttention :389-403 with the clear
   :401-417 and its call sites :619/:839/:877; blockingWorkflowChildren
   populate/clear subagent-executor.js :6322-6323/:6454-6455; the
   widget vocabulary fleet-status.js :84-85), the tart seam anatomy,
   the sha table, and decisions D1-D4 + laws L1-L6 (each binding, with
   its reason).
3. tart source: `lib/tart/subagents/supervisor.rb` (tick :292,
   sweep_pending :297, scan_requests :305 + its CURRENT order
   seen?→owned→mark_seen→parse→…, run_terminal? :358, surface :371,
   owned_request_file? :399, discover_request :414, reply_payload :457),
   `lib/tart/subagents/manager.rb` (spawn_run :164 — the async:false
   arm blocks at wait_for_exit :632 after the record lands in @runs
   :264; box_snapshot :1172-1186; session_owner_id :478),
   `lib/tart/subagents.rb` (register :236-259 — the owner_id threading
   precedent), `lib/tart/tools/contact_supervisor.rb` (wait_for_reply
   :150, read_reply :166), `lib/tart/render/subagent_box.rb`
   (job_activity :413, step_activity :429, stable_key :83),
   `lib/tart/render/chat.rb` :1875-1947 (READ ONLY — verified
   zero-change seam).
4. Prior law: `architecture/I99-subagent-session-ownership.md` (the
   owner_id nil-default D5 shape; the ownership guard PRECEDES every
   new consumer), `architecture/I79-subagent-status-box.md` (the
   attention fact, the frozen label bytes, the nil-tolerance row-fact
   law), `architecture/I48-subagents-core.md` (the wake law),
   `architecture/I94-issue-fixes.md` (SafeExecute's
   ArgumentError-verbatim idiom).

## The measured defect (RED at base — re-run it yourself)

`TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
/tmp/t100-probe.rb` from the repo root (or your scratch copy): a real
foreground child over the mock server asks; the probe prints
`VALVE_REPLY_MS=none`, `PENDING_REGISTERED=true`, `QUEUED_SURFACED=true`,
`CHILD_STILL_BLOCKED=true`, `TEARDOWN_CLEAN=true`. The delivered tree
must print `VALVE_REPLY_MS=<n>` (n ≤ 2000) with the valve payload facts,
`CHILD_REPORTS_BLOCKER=true`, `FINAL_STATE=completed`,
`MARK_CLEARED_AFTER_SETTLE=true` — the valve-probe gate body embeds
this exact probe; extract it from the acceptance fence and run it.

## The laws (frozen — L1 through L6 of the Specification; the arch file
is authoritative)

- L1 the predicate: `SupervisorChannel.new` gains `foreground_awaited:
  nil` (a callable, arity 1, run_id → bool); `Subagents.register`
  threads `->(run_id) { manager.foreground_run_awaited?(run_id) }`;
  public `Manager#foreground_run_awaited?` = @runs holds id == run_id
  AND !async AND state :running (the awaited window — pi's
  blockingWorkflowChildren); invoked OUTSIDE every lock; a raising
  callable reads as false; nil default = NEVER valved (today's bytes —
  direct construction only).
- L2 the valve arm, in scan_requests, for an OWNED parsed
  expects_reply lifecycle-pending request whose predicate is true —
  BEFORE register/surface: write the reply atomically to reply_path
  with the D1 payload `{type: REPLY_TYPE, requestId:, createdAt:,
  message: "", error: BLOCKED_PARENT_ERROR}`; on write failure warn and
  leave the path UNSEEN (retry next tick); on success mark_seen,
  remove the request file, record the mark (L3), kick the box draw
  (`@kernel&.async {}` rescue nil), and SKIP register+surface
  entirely. The seen-mark moves after the valve decision for every arm
  (single-threaded poll iteration — behavior-neutral).
- L3 the marks: `@foreground_attention` = {run_id => {tool:
  "contact_supervisor", since: request[:created_at]}} under @mutex,
  set at valve time; public reader `foreground_attention` (dup); the
  sweep drops an entry when its run is terminal on disk (the
  run_terminal? disk read) or its run dir is gone; swept on the same
  tick as sweep_pending.
- L4 the facts: box_snapshot derives row[:attention] from (pending
  run-ids ∪ marks keys) and adds row[:attention_tool] (the mark's tool
  else nil — async asks' pending-derived attention keeps today's
  bytes); both keys additive nil-tolerant; render/chat.rb untouched.
- L5 the child's error law: after read_reply's existing shape checks,
  a String "error" key RAISES ArgumentError with exactly those bytes
  (SafeExecute keeps it verbatim in {error:}); the request-file unlink
  happens on the reply path before the raise, as today; the no-error
  path's bytes are UNCHANGED.
- L6 frozen neighbors: the valve never fires for async runs, and never
  without the predicate; I99's ownership guard still precedes the
  valve (a foreign ask is never valved/marked, its file untouched);
  the ask deadline constant, the I48 wake law, the closed child-env
  pick list, pending_text, the reply/discover fallbacks are untouched;
  no new threads; NO new status.json keys.

## Deliverables

1. Production diff in EXACTLY five files: `lib/tart/subagents/
   supervisor.rb` (BLOCKED_PARENT_ERROR with the D1 bytes + the valve +
   the marks + the scan/sweep wiring), `lib/tart/subagents/manager.rb`
   (foreground_run_awaited? + the box_snapshot facts),
   `lib/tart/subagents.rb` (register threads the predicate),
   `lib/tart/tools/contact_supervisor.rb` (L5),
   `lib/tart/render/subagent_box.rb` (the D3 leg ONLY: a running row
   with BOTH attention and attention_tool renders `"tool
   #{attention_tool} · #{<existing attention label>}"` in
   job_activity/step_activity; absent fact → byte-identical output).
2. NEW `test/supervisor_ask_delivery_test.rb` — EXACTLY the 10 pins
   enumerated in the Specification (pins 1-9 hermetic staged/mocked;
   pin 10 the foreground round trip over the mock server; no timing
   bets — the established wait_until discipline).
3. `build/I100-supervisor-ask-delivery-core/{scratch/**, report.md}` —
   the report carries: the absent-arm probe facts at base, the
   delivered-arm facts at the lane tree, the standalone literals, the
   PHASE 0 record, and any itemized deviations.
4. NO existing test file is edited. If you believe one must be, STOP
   and declare it in PHASE 0 with evidence (the frozen sha table says
   otherwise).

## Constraints

- MUST NOT TOUCH (byte-frozen, the stays-intact sha table):
  lib/tart/tools/safe_execute.rb, lib/tart/schemas/tools.rb,
  lib/tart/agent/chat.rb, lib/tart/agent/loop.rb, lib/tart/hooks.rb,
  lib/tart/tools/subagent.rb, lib/tart/agent/session.rb,
  lib/tart/render/chat.rb, bin/tart, and EVERY test file except the
  new one (scope gate).
- status.json: NO new keys at all this iteration.
- Do NOT shorten or touch DEFAULT_ASK_TIMEOUT_MS; do NOT add mid-call
  injection machinery; do NOT extend the child-env pick list; do NOT
  port session succession (ENTRY 2); no new threads; no new env keys.
- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` — exactly 1611 runs / 0F / 0E / 5S at the lane tree.
  Standalone: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Itest test/supervisor_ask_delivery_test.rb` (10 runs / 0F / 0E
  / 0S).
- `BUNDLE_GEMFILE` may be exported in the driving shell — prefix
  bundle runs with `env -u BUNDLE_GEMFILE` where it matters.
- /bin/sh discipline in any gate/scratch script: no set -e, sentinel
  echo, mktemp-only scratch (/tmp/t100*), never nohup.
- Itemize-and-defend: ANY deviation from the frozen letters above is
  declared in PHASE 0 with its reason BEFORE you build, or in the
  report if discovered mid-build.

## PHASE 0 (declare before you build)

Read the decisions D1-D4 and the laws L1-L6. Declare any disagreement,
ambiguity, or unreachable letter NOW (with file:line evidence) —
especially: the scan-order repositioning of mark_seen (L2), the
render-touch defense (D3), and the mark-clear law (D2). Zero
declarations = you assert every letter is buildable as written.

## Builder Report

### core

# I100 supervisor-ask-delivery — lane `core` builder report

Lane branch `lane/I100-supervisor-ask-delivery-core` at base `8a9d1e1`
(origin/main, PR #24 merged). All work UNCOMMITTED in the lane worktree
`build/I100-supervisor-ask-delivery-core/wt`. Final wt porcelain: exactly
5 modified production files + 1 new untracked test file. The space's main
checkout (repos/tart) was restored pristine (0 porcelain lines) after the
mid-run tree relocation (see Deviations D2).

## PHASE 0 record

Declared before building (contact_supervisor need_decision; the ask
TIMEOUT OUT at the 600s default — no reply existed; proceeded on the
declared letters per the bridge's report-blocker-and-stop guidance, with
the one open item resolved by the later STEER):

1. **L2 mark_seen repositioning — buildable as written.** The moved mark
   is behavior-neutral on the single-threaded poll iteration for every
   arm (no yield between parse and action; @seen is poll-thread-only).
   The only theoretical divergence — a persistently-unlinkable poison
   file re-parsed each tick — self-terminates for the real failure class
   (ENOENT vanish: a vanished file is never re-globbed).
2. **D3 render touch — buildable as written.** `render/subagent_box.rb`
   is IN the lanes touch set; `render/chat.rb` untouched (rows flow
   through `subagent_box_rows` verbatim); `stable_key` unchanged; the
   nil-tolerance leg is exactly the I79 `model`/`context` precedent.
3. **D2 mark-clear law — buildable as written.** The channel's existing
   `run_terminal?` disk read is reusable verbatim; the dir-gone arm rides
   `File.directory?` (a missing dir reads as non-terminal, so it must be
   an independent arm).
4. **Implementation notes (letters satisfied as written):** pin 7's
   Manager-leg snapshot uses a REAL foreground child — adopted records
   carry `async: true` (manager.rb disk_find, :1106 region) so the
   Manager predicate never fires for them; pin 8's snapshot leg uses an
   adopted running record + direct channel (L4 reads pending ∪ marks and
   never consults the predicate). Pin 10 asserts valve ARRIVAL via
   wait_until (5s bound), not a ≤2000ms bet — the measured bound is the
   valve-probe gate's job, per the arch's own "no timing bets" line.
5. **Oracle re-verified before coding:** pi-subagents **0.88.1**
   (`grep -m1 '"version"' …/pi-subagents/package.json`). Valve :809-826,
   child error law :117-118, mark/unmark :389-417 + call sites
   :619/:839/:877, blockingWorkflowChildren :6322-6323/:6454-6455,
   `tool ${node.currentTool}` fleet-status.js:84-85 — all cites read and
   confirmed against the installed tree.

## The defect, reproduced at base (absent arm)

`env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle
exec ruby -Itest /tmp/t100-probe.rb` from repos/tart @ `8a9d1e1`
(pre-edit, this session):

```
REQUEST_SEEN run=01a1e17a-931c-751f-9df2-52b373a0e250
VALVE_REPLY_MS=none
PENDING_REGISTERED=true
QUEUED_SURFACED=true
CHILD_STILL_BLOCKED=true
CHILD_TIMEOUT_ERROR=false
TEARDOWN_CLEAN=true
```

Matches the arch file's measured absent-arm facts exactly.

## The delivered arm at the lane tree

Same probe (scratch copy carries the declared reply-path correction, see
Deviation D1) from the wt:

```
REQUEST_SEEN run=01a1e195-4fb6-7eb9-ae68-851c8ca0aeae
VALVE_REPLY_MS=236
VALVE_TYPE="subagent.supervisor.reply"
VALVE_REQUEST_ID_MATCH=true
VALVE_MESSAGE_EMPTY=true
VALVE_ERROR=Supervisor unavailable: the parent is blocked in a foreground subagent call and cannot answer this request. Report the blocker and any partial results, then stop. Relaunch the subagent with async: true to allow supervisor replies.
CHILD_REPORTS_BLOCKER=true
CHILD_TIMEOUT_ERROR=false
FINAL_STATE=completed
MARK_OBSERVED=true
MARK_TOOL_OBSERVED=true
MARK_CLEARED_AFTER_SETTLE=true
REQUEST_FILE_GONE=true
```

An earlier delivered run measured VALVE_REPLY_MS=222 (bounded ≤ 2000).

## Gates — all six PASS at the lane tree, run verbatim from the wt

| gate | result | raw |
|---|---|---|
| suite | PASS | `1611 runs, 11541 assertions, 0 failures, 0 errors, 5 skips` → `SUITE_OK` |
| pins | PASS | `10 runs, 64 assertions, 0 failures, 0 errors, 0 skips` → `PINS_OK arm=delivered` |
| valve-probe | PASS | `VALVE_REPLY_MS=168` + all delivered sentinels → `VALVE_PROBE_OK arm=delivered` |
| intercom-family | PASS | all 8 literals exact (table below) → `INTERCOM_FAMILY_OK` |
| scope | PASS | `SCOPE_OK branch=lane/I100-supervisor-ask-delivery-core` |
| stays-intact | PASS | `STAYS_INTACT_OK` (frozen sha table byte-exact; production diff confined to the five files; tracked test diff confined to the one new pin file) |

Notes: the valve-probe gate ran from the scratch copy with the declared
one-token reply-path correction (D1). scope/stays-intact ran VERBATIM (no
branch substitution — the wt IS the lane branch; the PHASE 0 fallback
substitution became unnecessary after the tree relocation). The wt's
standing Gemfile.lock heal was restored to base bytes before
scope/stays-intact per the boundaries' pre-report restore law; final wt
porcelain is exactly the five production files + the new test file.

Standalone pins literal (4 consecutive green runs):
`10 runs, 64 assertions, 0 failures, 0 errors, 0 skips`.

Intercom family (standalone, unedited, exact literals):

```
subagents_intercom_test.rb: 28 runs, 269 assertions, 0 failures, 0 errors, 0 skips
subagents_wake_wiring_test.rb: 6 runs, 147 assertions, 0 failures, 0 errors, 0 skips
subagents_session_ownership_test.rb: 8 runs, 113 assertions, 0 failures, 0 errors, 0 skips
subagents_e2e_test.rb: 12 runs, 246 assertions, 0 failures, 0 errors, 0 skips
subagent_box_test.rb: 30 runs, 128 assertions, 0 failures, 0 errors, 0 skips
subagents_test.rb: 39 runs, 323 assertions, 0 failures, 0 errors, 0 skips
subagents_health_test.rb: 11 runs, 104 assertions, 0 failures, 0 errors, 0 skips
architect_loop_test.rb: 26 runs, 455 assertions, 0 failures, 0 errors, 0 skips
```

## Diffstat (whole diff, wt vs base)

```
lib/tart/render/subagent_box.rb      |  20 ++++--
lib/tart/subagents.rb                |   7 +-
lib/tart/subagents/manager.rb        |  29 +++++++-
lib/tart/subagents/supervisor.rb     | 133 +++++++++++++++++++++++++++++---
lib/tart/tools/contact_supervisor.rb |   8 +++
5 files changed, 179 insertions(+), 18 deletions(-)
```

Plus the NEW file `test/supervisor_ask_delivery_test.rb` (10 pins,
untracked). NO existing test file edited (stays-intact sha table green).

## Whole-file sha256 at the lane tree (shasum -a 256, diff-checked)

```
018592d907064abed9a351d4c695ca791aabbeafbbdea4d287722bc1ebbf32d0  lib/tart/subagents/supervisor.rb
9b8fd0e9f7d75693822588074db8c80231cde76d19dcb20aa78deebcebbc424a  lib/tart/subagents/manager.rb
bddedab6e77793de38b08af8a67e6a0a83dab6aa25e3a588ff28e6bbbb4c742a  lib/tart/subagents.rb
0860d6b39e6e7a570809e4bff1e73af6ba78f1af49bc561d1b6b507857f241e3  lib/tart/tools/contact_supervisor.rb
146c908261955e9fcd70518dd42c3b0c6265ad58c0e8a78c879395356712238a  lib/tart/render/subagent_box.rb
831feb6a05074e02ef5543e6fc4ce8c9ea3e61770094dd84b9ddc3a301fc028e  test/supervisor_ask_delivery_test.rb
```

Base-tree shas of the five production files pre-edit (recorded this
session): supervisor b2bdf777…, manager 941a8167…, subagents d71d0e8b…,
contact_supervisor 960f5680…, subagent_box 224df950….

## Delivered shape (what the diff does)

- `supervisor.rb` — `Supervisor::BLOCKED_PARENT_ERROR` (D1 bytes);
  `SupervisorChannel` gains `foreground_awaited: nil` (L1) +
  `@foreground_attention` registry + public `foreground_attention` dup
  reader (L3); `scan_requests` reorders seen-mark after the valve
  decision and adds the valve arm (owned → parsed → expects_reply →
  lifecycle-pending → predicate true ⇒ atomic D1 reply, mark_seen,
  request unlink, mark record, `@kernel&.async {}` kick, SKIP
  register+surface; write failure = warn + path left UNSEEN, retry next
  tick) (L2); `tick` gains `sweep_foreground_attention` (terminal-flip or
  dir-vanish clears, D2/L3); `reply_payload` gains the additive
  `error:` kwarg (no-error path byte-identical).
- `manager.rb` — public `foreground_run_awaited?` (id == run_id.to_s AND
  async == false AND state == :running, under @mutex, callable-invoked
  outside every lock) (L1); `box_snapshot` widens `row[:attention]` to
  (pending run-ids ∪ marks keys) and adds always-present
  `row[:attention_tool]` (L4/I79 nil-tolerance).
- `subagents.rb` — `register` threads
  `foreground_awaited: ->(run_id) { manager.foreground_run_awaited?(run_id) }`.
- `contact_supervisor.rb` — L5: after the reply-path unlink, a String
  `error` RAISES ArgumentError with exactly those bytes (SafeExecute
  keeps it verbatim in `{error:}`); the no-error path's bytes unchanged.
- `render/subagent_box.rb` — D3: `attention_activity` composes
  `tool #{attention_tool} · #{existing attention label}` for running rows
  carrying BOTH facts (job_activity + step_activity legs); absent tool
  fact → byte-identical output; `stable_key` unchanged.

## Itemized deviations / declared discoveries

- **D1 — provisioned gate-body defect (reply path), corrected in scratch
  copies.** Both the provisioned `/tmp/t100-probe.rb` AND the arch fence's
  embedded valve-probe body compute the reply path as
  `File.join(dirname×3(request_path), "supervisor-replies", id)` —
  resolving `<run>/supervisor-replies/<id>.json` — but the file
  protocol's reply dir sits UNDER control/
  (`<run>/control/supervisor-replies/<id>.json`; the channel's
  `channel_dir` is dirname×2; the I99 ownership pin asserts the control
  segment at test/subagents_session_ownership_test.rb:335). Invisible at
  base (no reply ever exists pre-valve — how it survived spec-time
  measurement); fatal to the delivered arm at adjudication (greps
  `VALVE_REPLY_MS=none` while the valve works — verified live: the
  unfixed probe printed VALVE_REPLY_MS=none with
  PENDING_REGISTERED=false + CHILD_STILL_BLOCKED=false, i.e. valve fired,
  probe looked in the wrong dir). Scratch `gates/valve-probe.sh` and
  `scratch/t100-probe.rb` carry the one-token correction
  (dirname×3 → dirname×2 on the reply_path join ONLY; the run-id
  derivation keeps dirname×3). Reported via progress_update mid-build;
  the STEER confirms it is logged for the judge. The frozen arch file is
  NOT editable by the builder — the adjudicator must apply the same
  one-token correction (or accept the scratch gate as the executed body).
- **D2 — mid-run tree relocation (STEER).** The first build landed in
  repos/tart (the space's main checkout, branch
  project/schema-seam-parity @ 8a9d1e1) because the prompt's "Repo:
  repos/tart" was read literally; the STEER corrected the tree to the
  lane worktree. All six files were copied byte-identically into the wt
  (same base bytes); the main checkout was restored pristine
  (`git restore` is guard-blocked in this runtime — byte-restored via
  `git show HEAD:<path>` redirections + rm of the untracked test;
  verified 0 porcelain, then re-restored once more after a debug run
  re-healed Gemfile.lock). All gates re-run from the wt. My runtime
  forbids git write commands, so the restoration was file-I/O only.
- **D3 — pin 9's stub semantics.** "One-shot atomic_write_json stub that
  raises": implemented as raises-on-every-call-WHILE-installed (the
  one-shot is the INSTALL; restore is the unstub event), making the
  failed-tick window race-free; the observable law (fail → unseen →
  unstub → next-tick retry writes) is exactly L2's. Declared in the
  pin's comment.
- **D4 — `stage_run_dir` writes real `startedAt`/`lastUpdate`** (the box
  family's `write_status` discipline): the adopted record's activity
  label renders `no activity for <age>` only with time anchors; pin 7's
  render asserts depend on it. Nil anchors would render `needs attention`
  (also legal per I79, but the count assert pins the label form).
- **PHASE 0's scope-gate branch substitution — UNNECESSARY.** After the
  relocation the wt IS on `lane/I100-supervisor-ask-delivery-core`; all
  six gate bodies ran verbatim with zero substitution.

## Residual risks

- The FROZEN arch-file valve-probe body still carries the reply-path
  defect (D1). `architect gate supervisor-ask-delivery` at adjudication
  will fail the delivered arm unless the judge applies the logged
  one-token correction. All other five gates pass verbatim as frozen.
- The standing Gemfile.lock heal (bundler 4.0.22→4.0.23 / tart
  0.2.0→0.2.2, pre-existing, owner residue) re-fires on ANY `bundle exec`
  in the wt. The lock was restored to base bytes pre-report; a later
  bundle run re-heals it and the scope gate (lane arm: no lock exemption)
  would then flag Gemfile.lock. Nothing in this iteration needs another
  bundle run.
- `MARK_OBSERVED` / `MARK_TOOL_OBSERVED` in the probe/gate are
  best-effort by design (the I87 no-timing-bet law); the deterministic
  marks proof is pins 7/8 — both green (snapshot facts, render prefix,
  terminal-flip and dir-vanish clears).
- Meta-observation, recorded not acted on: this builder's own mid-run
  contact_supervisor ask rode the full 600s default and timed out — the
  exact foreground-shape defect class this iteration valves for tart's
  children. The parent-side delivery machinery (mid-call injection) is
  owner-punted and remains as-is per ruling a842fef.

## Verdict

### core

- **Disagreement rulings (PHASE 0 + declared deviations):**
  - **P0-1 L2 mark_seen repositioning — ACCEPT.** The moved seen-mark is behavior-neutral on the single-threaded poll iteration (no yield between parse and action; `@seen` poll-thread-only) — judge-verified in the delivered `scan_requests`: the valve arm's failure path leaves the path unseen and `next`s, the success path marks-seen then unlinks, and every other arm marks after the guard exactly as declared.
  - **P0-2 D3 render touch — ACCEPT.** The itemize-and-defense is ratified: `render/subagent_box.rb` is IN the frozen touch set; `render/chat.rb` untouched (rows flow through `subagent_box_rows` verbatim — stays-intact sha holds); `stable_key` unchanged in the delivered diff; the nil-tolerance leg is the I79 `model`/`context` precedent exactly.
  - **P0-3 D2 mark-clear law — ACCEPT.** `sweep_foreground_attention` reuses the `run_terminal?` disk read with the independent dir-gone arm (`!File.directory?`), swept on the same tick as `sweep_pending` — the D2 letters as written; the pi pending-skip posture holds by construction (mark is run-scoped, clears only where no `expectsReply` of the run can pend).
  - **P0-4 implementation notes — ACCEPT.** Pin 7's real foreground child (adopted records carry `async: true` so the Manager predicate never fires for them), pin 8's adopted-record snapshot leg, and pin 10's wait_until arrival bound (no timing bet; the ≤2000ms measured bound is the gate's job — which now runs cold green at 217ms/168ms) are all consistent with the I87 no-timing-bet law.
  - **P0-5 oracle re-verification (0.88.1 recorded before coding) — ACCEPT** (the I99 discipline held).
  - **Deviation D1 — the frozen valve-probe gate's reply path one directory too shallow — ACCEPT + REPAIRED ARCHITECT-SIDE (I41/I99 class).** Judge reproduced FIRST-HAND before charging: the as-frozen gate run at the lane tree FAILed the delivered arm with the exact wrong-dir signature — `VALVE_REPLY_MS=none` while `PENDING_REGISTERED=false` / `QUEUED_SURFACED=false` / `CHILD_STILL_BLOCKED=false` (the valve FIRED; the gate watched `<run>/supervisor-replies` while the file protocol writes `<run>/control/supervisor-replies` — production `channel_dir` = dirname×2, supervisor.rb:560/:573-574; the I99 ownership pin asserts the control segment at test/subagents_session_ownership_test.rb:335). Invisible at base (no reply ever exists pre-valve — how it survived the spec-time rehearsal stamp), falsely fatal to the delivered arm as frozen. The repair is ONE TOKEN on the reply_path join (dirname×3 → dirname×2; the run-id derivation correctly keeps dirname×3), commit `cdb06d7` + freeze re-pin `5d30791`→`cdb06d78` (`4f8cd77`) — the corrected fence is the executable truth; NOTHING WEAKENED (the delivered arm's bounds — ≤2000ms, requestId match, empty message, D1 error bytes, blocker report, no timeout, completed, mark cleared, request file gone — are exactly as frozen; the absent arm's greps byte-untouched). The builder's scratch gate copy diff-verified IDENTICAL to the judge repair. Post-repair `VALVE_PROBE_OK arm=delivered` ec=0 judge-run cold.
  - **Deviation D2 — mid-run tree relocation (STEER) — ACCEPT with audit.** The relocation left NO residue: main checkout repos/tart verified 0 porcelain lines (tracked + untracked) after the builder's restore; wt porcelain exactly the 5 modified production files + 1 new untracked pin file on `lane/I100-supervisor-ask-delivery-core` at base `8a9d1e1`; no builder commits (`git log 8a9d1e1..` empty). One honest-history note: a standing-class Gemfile.lock heal fired in repos/tart at 16:53:29 during THIS judge session's tooling pass (the builder's 16:52 state was pristine) — judge-verified the standing 2-line class (tart 0.2.0→0.2.2 self-checksum), restored base bytes, checkout pristine at verdict time.
  - **Deviation D3 — pin 9 stub semantics (raises-while-installed) — ACCEPT.** The observable law is exactly L2's (fail → path unseen → unstub → next-tick retry writes), with a race-free failed-tick window; declared in the pin's comment.
  - **Deviation D4 — stage_run_dir real time anchors — ACCEPT.** An I79-consistent render-label dependency (`no activity for <age>` needs anchors); the pin's count assert pins the label form.
  - **PHASE 0's scope-gate branch substitution — MOOT** (post-relocation the wt IS the lane branch; all six gate bodies ran verbatim).
- **Concern 2 (standing Gemfile.lock heal) — adjudicated the I96/I97/I98 way:** judge reproduced the exact sequence (battery's own `bundle exec` runs re-heal the lock → scope FAIL on the lane arm's no-exemption) — restored base bytes, `SCOPE_OK branch=lane/I100-supervisor-ask-delivery-core` re-run GREEN standalone; the lane commit carries ONLY the 5+1 deliverables.
- **Acceptance Criteria integrity** — frozen sections unchanged since the ORIGINAL freeze `5d30791` except the authorized one-token D1 repair (delta = exactly the token, `cdb06d7`); `architect verify supervisor-ask-delivery` 4/4 PASS against the re-pinned fence `cdb06d78`.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | valve-probe delivered arm cold `VALVE_REPLY_MS=217`, requestId match, message empty, D1 error bytes verbatim, `CHILD_REPORTS_BLOCKER=true`, `CHILD_TIMEOUT_ERROR=false`, `FINAL_STATE=completed`, `REQUEST_FILE_GONE=true`; pins 1-5,9 standalone green (10/64/0F/0E/0S); diff read: owned-guard precedes the valve, write-failure unseen-retry, skip register+surface, `BLOCKED_PARENT_ERROR` = the D1 bytes | §8 | PASS |
| AC2 | pin 6 green; `contact_supervisor.rb` L5 read — String `error` raises ArgumentError with exact bytes AFTER the request-file unlink; no-error path bytes unchanged; intercom 28/269 byte-held unedited | §8 | PASS |
| AC3 | pins 2, 7, 8 green — snapshot `attention: true` + `attention_tool: "contact_supervisor"`, both render legs compose `tool contact_supervisor · <label>`, pending-derived negative renders today's bytes, terminal-flip AND dir-vanish clears; delivered arm `MARK_CLEARED_AFTER_SETTLE=true` (+ MARK_OBSERVED/MARK_TOOL_OBSERVED best-effort true) | §8 | PASS |
| AC4 | intercom-family 8/8 exact literals 0F/0E/0S cold (28/269, 6/147, 8/113, 12/246, 30/128, 39/323, 11/104, 26/455); stays-intact sha table byte-exact incl. `agent/loop.rb` + `hooks.rb`; nil-default + predicate-false arms pinned (pins 3, 4) | §8 | PASS |
| AC5 | scope standalone `SCOPE_OK` lane branch, wt porcelain exactly 5 modified + 1 new file; stays-intact lib/bin + tracked-test confinement exact; suite **1611 runs / 0F / 0E / 5S** cold (= 1601 + exactly the 10 declared pins) | §8 | PASS |
| AC6 | rehearsal stamp `83829d14` @ 15:51:57 records the absent-arm greens at base (the frozen absent arm RUNS the measured defect shape bounded — probe facts reproduced in the Builder Report); corrected battery 6/6 adjudicated PASS cold at the lane tree (valve-probe post one-token repair, scope post standing-lock restore — both classes proven, not skipped) | §8 | PASS |

- **Iteration — CONTINUE.** The diff is faithful to the frozen L1-L6 + D1-D4 letters (judge read all five production files in full), the suite floor is exactly the declared growth, every standing surface is byte-held, and the ONE red as frozen was a judge-reproduced gate-authoring defect repaired architect-side per the I41/I99 precedent with a freeze re-pin — nothing weakened, the as-frozen verbatim-FAIL record standing in the Builder Report.

- **Residuals (owner-routed, none blocking):** (1) the frozen-fence defect class gains its second member (I99's grep vocabulary, I100's reply-path join) — spec-time probes that never observe a delivered artifact should derive paths from the production accessor, not hand-join dirname chains; (2) the standing Gemfile.lock self-checksum heal fires on any `bundle exec` and will land at the owner's next run (pre-existing, I96 class); (3) D4's dropped child-env ask-timeout key stays dropped (owner-routable fidelity gap, bounded absent-arm probe unaffected); (4) MARK_OBSERVED/MARK_TOOL_OBSERVED remain best-effort in the live probe by design (the deterministic marks proof is pins 7/8); (5) ENTRY 2 (session-succession) remains open in the plan and provisions on this landing's tip.
