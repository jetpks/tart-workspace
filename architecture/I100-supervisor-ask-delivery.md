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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section supervisor-ask-delivery specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision supervisor-ask-delivery`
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
