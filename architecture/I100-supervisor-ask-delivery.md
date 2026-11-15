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
`architect rehearse supervisor-ask-delivery` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze supervisor-ask-delivery` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse supervisor-ask-delivery` — before the freeze, while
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
subsection per lane. A copy is written to build/I100-supervisor-ask-delivery-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section supervisor-ask-delivery prompt --append --lane <lane> --from build/I100-supervisor-ask-delivery-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I100-supervisor-ask-delivery-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence supervisor-ask-delivery --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section supervisor-ask-delivery verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify supervisor-ask-delivery`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
