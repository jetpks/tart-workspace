# I124: subagent-notify-delivery

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Standing frame (facts, cited)

- Plan: `notes/plan-20261208T0548Z-subagent-notify-delivery.md` (ENTRY 1, ordinal 124). Finding + same-day addendum: `notes/finding-20261208T0540Z-subagent-notify-lost.md` (read in full this session). The audit classifier (the post-landing oracle, NOT a lane gate): `notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py`.
- Repo `tart` (`repos/tart`), base **`main` @ `ba6db1f`** (= origin/main, PR #44 merged; `git log -1` verified this session). Integrate `--into project/subagent-notify-delivery`, **NO PUSH** (the owner lands).
- This is a REPLACEMENT spec: the first spec session (run `01a25435`) hit its 1 h timeout mid-rehearsal having written NO spec content into this file (the committed scaffold was bare — every block a commented template). Its one durable product is the rehearsal probe at `tmp/i124/wt` (§3). Its session record is read-only; nothing of it is resumed.
- Binding house conventions: the I123 digest (`notes/spec-digest-20261124T205639Z-pr34-review-fixes.md`) in full — PARALLEL-ONLY suite; the suite count is a FINDING never a target; `t<NN>cache/` disposable scratch excluded by the scope gate's `t[0-9]*cache/*` case; programmatic lane-prompt assembly; `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` before any CLI step that commits; builders never commit; judge against the CONTRACT, never byte-against a probe; re-prove any lane-seat red at the canonical seat before adjudicating. The I32 carry-in: the ```lanes block is the source of truth — the scope gate is GENERATED from it, never hand-written alongside.
- BRIEF §5.1 (foundation-mechanics carve-out): signal delivery and process spawn/reap are the sanctioned deviation category — "the carve-out covers the *mechanism* … never the *contract*". BRIEF §8 (exact parity): deviations itemized in the parity table every iteration; observable behavior is parity-first. This iteration changes two MECHANISMS (how a queued message gets its round; how the watcher waits) and zero observables (the notify's wire/session shape is byte-held — AC4).

## §1 The two defects (from the finding; measurements not re-derived)

252 async `subagent` spawns audited in the `20261127-pretty-website` space; 44 (17 %) did not land cleanly, in two disjoint populations:

- **A — wake dropped mid-run (n=32).** `Manager#notify_completion` (`manager.rb:1475-1486`) queues the notify on `Hooks#send_next_turn` and calls `kick_wake` ONCE (`:1492-1498`, its only caller). `Loop#wake` (`agent/loop.rb:253-272`) returns false while `@in_run` (`:254`). The only drain of that queue is `add_user_message` (`:939-948`), i.e. a human prompt or a steering message; the outer loop's exit check `break if held.empty?` (`:511-512`) never consults the queue and no `agent_end` listener re-kicks. A child completing while the parent runs a tool, a model call, or the post-run compaction (`run_pending_manual_compaction` runs INSIDE `@in_run`) strands its notify until the human types — the reported symptom.
- **B — reaped as "failed" by the box sweep (n=12; 11 narrators).** `sweep_home` (`manager.rb:1236-1256`) does `record = disk_find(child); reap_run(record) if record` (`:1252-1254`) unconditionally; `disk_find` (`:1441-1466`) returns the LIVE in-memory OWNED record when `@runs` has it (`:1463-1464`); the reaper's dead-pid leg `reap_dead_repair` (`:1354-1378`) fabricates "Marked run failed by stale-run reconciliation." and flips `status.json` to `failed` with NO notification. The watcher's sequential sibling-pipe wait (`:1117` `read_tasks.each { … wait_task_quietly(task) }` under one shared `with_timeout(POLL_INTERVAL)`) widens the window. Exposure perfectly separated: 12/64 completions WITH a sibling in flight reaped (19 %), 0/206 without. Every victim had finished its work.

Fix shape (the addendum, three changes; two load-bearing): B-root (never reap an owned record), B-window (the watcher's wait becomes an event queue), A (the run-end drain; no async primitive involved).

## §2 The seams, measured at `ba6db1f` this session (line numbers verified)

- `lib/tart/agent/loop.rb`: `@in_run` set at `:389`, cleared at `:400`; `wake` `:253` (`return false if @in_run` `:254`; the emptiness check is a DRAIN-then-restore of the hooks queue — a transient empty window); `run_loop` `:471` (`@wake_opening` drain arm `:500-501`; exit check `:512`); `request_manual_compaction` `:444`, `run_pending_manual_compaction` called at `:555` (inside the run); `add_user_message` `:939`, `drain_next_turn_messages` `:958`.
- `lib/tart/hooks.rb`: `@next_turn = []` (`:41`) — a same-reactor Array since I107 with **NO mutex**; `send_next_turn` `:114-118` (queue append only); `pending_next_turn` `:121-125` (the only DRAIN). There is no non-draining peek at the base (`grep -rn next_turn_pending lib bin` → 0 hits). The ENTRY's "pure read under the queue's mutex" therefore has nothing to take at this base — the contract is "drains nothing, adds no lock, no scheduler-visible suspension".
- `lib/tart/subagents/manager.rb`: `POLL_INTERVAL = 0.25` `:71`; spawn record `:284` (`exit_pipe: exit_rd`); `drain` `:466`, `reconcile_outstanding` `:482`; `exited?` `:960`; `settle_run` `:978-1040` (the JUDGE FIX at `:1032`: `notify_completion(record) if record[:owned] && record[:async]` inside the settle's critical section — the terminal flip, the queue-append, the `signal_state_change` broadcast at `:1035` and the `close_exit_pipe` at `:1037` with no yield between them); `reconcile_run` `:1047` (`return reap_run(record) unless record[:owned]` `:1048`); `close_exit_pipe` `:1065`; `ensure_watcher` `:1080` (`Async::Task.current`, `transient: true`); `watch_loop` `:1088-1150` (the sequential wait `:1117`, the per-pass re-arm + stop `:1124`, the re-scan `:1137-1145`); `enforce_deadline` `:1186`; `sweep_home` `:1236` (`reap_run(record) if record` `:1254`); `reap_run` `:1271-1290`; `reap_dead_repair` `:1354`; `disk_find` `:1441`; `notify_completion` `:1475-1486`; `kick_wake` `:1492-1498`; `box_sweep` `:1549`. `NOTIFY_CUSTOM_TYPE = "subagent-notify"` lives in `lib/tart/subagents.rb:38` (outside both fences). `Thread.new` count in the file: **0**; `read_tasks` occurrences: **4**; "event queue" mentions: **0**.
- The house idiom reused (no new pattern): `lib/tart/tools/bash.rb:286-295` (`completed = Async::Queue.new`, a reaper task pushes, the caller parks on `pop(timeout:)`) and the I103 `@ready` park (`manager.rb:173`, `lib/tart/wake.rb`). `Async::Queue` is Thread::Queue-backed, `pop(timeout:)` returns nil on expiry, fiber-scheduler-aware (async **2.46.0** = the lockfile; researched in the finding's addendum against the socketry clone — `Barrier` is all-of, `Waiter` deprecated; an event queue is the any-of shape). No Gemfile change.
- The sweep cadence (read-only): `lib/tart/render/chat.rb:89` `BOX_SWEEP_INTERVAL_SECONDS = 5.0`, `box_sweep_loop` `:2105-2113` → `manager.box_sweep` → `sweep_home`. Untouched.
- Base test counts (cold, `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`, this session): `agent_loop` **77** runs/390 assertions; `hooks` **18**/45; `subagents` **44**/335; `subagent_box` **30**/128; `subagents_wake_wiring` **6**/155; `subagents_e2e` **12**/264; `loop` 15/28; `session_succession` **10**/180; `subagents_health` **11**/104; `architect_loop` **38**/541. All 0F/0E. (`main` @ `ba6db1f` does NOT carry the un-landed `project/pi-1.6-merge` lineage I110–I123 — so the I123-era wire-golden literals do not apply at this base and that gate is not carried; see §5.)

## §3 The inherited rehearsal probe (audited this session; reference arm, never a deliverable)

Worktree `tmp/i124/wt`, branch `probe/I124-subagent-notify-delivery` @ `ba6db1f`, **uncommitted** delta = exactly the plan's six fence files (`git diff --stat`: `loop.rb` +33/−18, `hooks.rb` +8, `manager.rb` +85/−50, `agent_loop_test.rb` +207, `hooks_test.rb` +13, `subagents_test.rb` +154). Cold at the probe tip: `hooks` **19**/50, `agent_loop` **84**/469, `subagents` **49**/375 — all 0F/0E. The same probe TESTS on the BASE lib (scratch worktree `tmp/i124/wt-base`, detached @ `ba6db1f`): `hooks` 19/45 **1 error** (`NoMethodError … next_turn_pending?`); `subagents` 49/350 **3 failures** (the box-sweep race leg, the reaper-refusal leg, the armed-once/no-leak leg); `agent_loop` RED on the model-call / tool-call / compaction / FIFO legs and the idle leg (NoMethodError), GREEN on the steering and follow-up precedence legs (both-arms pins by design).

Verdict on the five audit points — **the probe is a SOUND rehearsal probe; it is the synthetic tip for the GREEN-at-tip rehearsal and nothing more**:
1. `@in_run` guard in `wake`: KEPT (`return false if @in_run` byte-held). The drain-then-restore emptiness check is replaced by the pure peek — behavior-preserving, removes the transient empty window.
2. `reap_run` refuses owned records up front: YES (`return reconcile_run(record) if record[:owned]` is the first statement), AND `sweep_home` guards `!record[:owned]` — both lines of defence the finding asks for.
3. Watcher: readers armed ONCE per running record (`arm_exit_reader` returns if `record[:exit_reader]&.alive?`), parked on `readpartial(1)`, pushing into an `Async::Queue` the watcher parks on with `pop(timeout: POLL_INTERVAL)`; `close_exit_pipe` stops the reader first. **No `Thread.new`.** The sequential `read_tasks` fan-out is gone.
4. Notify body byte-identical: `notify_completion` is UNTOUCHED by the probe diff; `settle_run` untouched (the JUDGE FIX order intact); the probe's only edit near the notify is `kick_wake`'s doc comment.
5. `disk_find`: its return-existing behavior is untouched; the probe adds `exit_reader: nil` to the synthesized record (key normalization, nil-tolerant reads make it optional) — not a change to the lookup.
- Where the probe is weaker than the contract (the lanes must still write these): its "first exit at once while a sibling runs" leg passes at the BASE too (the base's sequential wait only delays ≤ `POLL_INTERVAL`; a single-run latency threshold cannot discriminate deterministically) — it is a both-arms regression pin, and the discriminating legs are armed-once/no-leak (RED at base) plus the structural tripwires (the `read_tasks` fan-out gone, the comment names the event queue).
- The probe's tests are the right KIND (cold, server-request-gated, no sleep-based sync; the race driven deterministically on the bare seat with the sweep invoked at the exited-not-yet-settled point). The SPEC below declares their NAMES as the frozen leg names because the gates filter by name; the lanes never see the probe and may write better bodies under those names.

## §4 The contracts this iteration keeps (frozen by reference)

- **I48 §5.3** (wake-wiring): idle session — notify → `wake` → `run(nil)` with `@wake_opening` opens on the pending queue. Behavior-unchanged (A4).
- **I78 Law 2/3** (reaper): `reap_run` is the NON-OWNED convergence seam — legs (a)–(d), "Never settle_run — no notification": the adopter never speaks for a run it did not spawn. Verbatim for non-owned records (B5), now enforced by construction for owned ones too (B1).
- **I98/I99/I101** (session-ownership / succession): `test/session_succession_test.rb` + `test/subagents_health_test.rb` stay green UNTOUCHED (outside both fences).
- **I103/I107** (reactor law): the watcher is a transient task on the host reactor; `poll_once` rides every pass (the drain-phase carrier); no `Thread.new`.
- **The JUDGE FIX** (in `settle_run`): the notification queues inside the settle's critical section — before the state-change broadcast and the pipe close (the file holds no Ruby Mutex; the guarantee is the absence of a suspension point between the flip and the queue-append).
- **BRIEF §8 / C1**: the notify contract — `custom_type "subagent-notify"`, body lines (`Background task <state>: **<agent>**`, the error line when not completed, the preview, `Run dir:`, `Session file:`), `display: state != "completed"` — byte-identical. No observable deviation is expected; the parity table has nothing to itemize. (A lane that finds one STOPS and reports it in PHASE 0 — the parity table is outside both fences.)

## §5 Deliberately excluded (do not build)

- `lib/tart/tools/find.rb:148-149` unbounded two-pipe drain — its own backlog line (post-landing follow-up 2).
- The standing oracle (`classify.py` against a fresh space; follow-up 1) and the C4 live-run oracle — judge/driver-level, NOT a lane gate, NOT a freeze blocker.
- An `agent_end` re-kick hook from the Manager (the finding's rejected alternative — producer-specific; the Loop-side drain covers every `send_next_turn` producer).
- The sweep cadence (`render/chat.rb`, 5 s), `lib/tart/wake.rb` (reused as-is), the on-disk `status.json` / `result.json` vocabulary, `POLL_INTERVAL`'s role, any new gem.
- The I123-era `wire-golden` gate is NOT carried: its literals were measured on `project/pi-1.6-merge`, which is not this base, and no lane touches the wire, the tool schemas or the session recorder. `oracle-pins` (a space-level environment guard) is not carried either — the plan's C3 names exactly the parallel suite, the seam bench and scope. Recorded here as a decision, not an oversight.

## Open questions for the judge

- **OQ-1.** The ENTRY allows "whatever non-draining peek the lane names"; the Specification freezes the name `Hooks#next_turn_pending?` because gate `loop-run-end-drain` greps it. Ratify the freezing (the ENTRY's own suggestion, zero design loss).
- **OQ-2.** The "first EOF handled at once regardless of sibling pipes" property is proven by the armed-once/no-leak leg plus structural tripwires rather than a latency assertion (a single-run latency bound cannot discriminate the base deterministically — §3). Ratify.
- **OQ-3.** `wire-golden` / `oracle-pins` not carried (§5). Ratify, or name the standing guard you want re-measured at this base.

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section subagent-notify-delivery specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision subagent-notify-delivery`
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
`architect rehearse subagent-notify-delivery` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze subagent-notify-delivery` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse subagent-notify-delivery` — before the freeze, while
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
subsection per lane. A copy is written to build/I124-subagent-notify-delivery-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section subagent-notify-delivery prompt --append --lane <lane> --from build/I124-subagent-notify-delivery-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I124-subagent-notify-delivery-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence subagent-notify-delivery --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section subagent-notify-delivery verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify subagent-notify-delivery`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
