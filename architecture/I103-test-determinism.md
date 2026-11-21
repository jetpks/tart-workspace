# I103: test-determinism

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Grounds — I103 test-determinism

### The law being implemented

Owner law (2026-11-21, plan `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
rev6 `637f15f`, ENTRY 2, "Standing context"): **tests measure the thing under test;
synchronization by wall-clock budget is a defect class, not a technique.** ENTRY 2
eliminates the timing-wall family from the tart suite. The plan's measured surface
("170 `wait_until` calls across 21 files … plus 173 bare sleeps") was the headline;
the spec-time census below is the complete, machine-reproducible decomposition at
the iteration base.

### Base state (verified this session)

- Space `20261009-pi-port` @ `c7f5adb`; `repos/tart` on the standing owner PR branch
  `project/schema-seam-parity` at tip **`d566312`** = base `3e3b8a2` + I102 squash
  `72e7209` (merged) — exactly the plan's standing base-state. Porcelain empty at
  spec time. NO PUSH, ever (the owner lands PRs).
- Cold full suite at base (house PATH contract, `env -u BUNDLE_GEMFILE … bundle exec
  rake test`): **1650 runs / 11890 assertions / 0F / 0E / exactly 5 skips / ec=0,
  wall 266 s** (transcript `/tmp/t103-suite-base.log`). Runs/F/E/S are the frozen
  literals (assertions are NEVER pinned — the standing timing-dependent retry
  assertion varies).
- Wire battery at base (`gems/tui-split-rig` s1_text_turn, sandbox-substituted):
  **BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  NBODY 1, TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`**
  (the judge-corrected canonical-cwd literals — the I102 ARCHITECT.md record);
  parameters-only digest `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`.
  Session-golden probe green at base (`SESSION_GOLDEN_OK`, I47 literals).
- Standalone family literals at base (no `-W0`; seeds do not move run counts):
  launcher_smoke **13/62**, models_listing **11/19**, chat **272/1348**,
  interrupt_delivery_belt **6/32**, supervisor_ask_delivery **10/64**,
  subagents_intercom **28/269** — all 0F/0E/0S.

### The census (the deliverable's spine, re-run this session at `d566312`)

Three machine probes (exact commands, run at the repo root):

- **C1 — the wall helpers:** `git grep -n 'wait_until' -- test/` → **170 lines /
  21 files** = 2 `wait_until` defs (`test/test_helper.rb:11`, `test/loop_test.rb:306`;
  both 5 s monotonic deadline + 5 ms poll, raise `"work condition never satisfied"`)
  + 147 `wait_until` call sites + 2 `wait_until_bounded(timeout, what)` defs
  (`test/subagents_e2e_test.rb:470`, `test/architect_loop_test.rb:861`) + 19 bounded
  call sites (budgets 5–30 s, raise `"timed out after Ns waiting for …"`).
- **C2 — statement sleeps:** `git grep -nE '^[[:space:]]*sleep([[:space:](]|$)' -- test/`
  → **83 lines / 26 files** (sleeps inside string payloads — bash-command fixtures
  like `!sleep 5`, `$ sleep 6` transcript goldens, `Process.spawn("sleep", …)` argv —
  are NOT synchronization and do not match this probe).
- **C3 — hand-rolled deadline loops:** `git grep -nE 'deadline = (Process\.clock_gettime|monotonic)' -- test/`
  → **44 lines / 18 files** — file-local wall helpers (`wait_for(timeout)`,
  `wait_owned_terminal`, `wait_pid_gone`, `join_run(timeout)`, settle/stop-join loops)
  and inline `deadline = clock + N; until …; sleep` loops, in addition to the C1
  helpers. `CLOCK_MONOTONIC` uses that only MEASURE elapsed time (e.g.
  `models_listing_test.rb:51-84`, `interrupt_delivery_belt_test.rb:224-314`) are not
  walls and are untouched.

Per-file base counts (W1=`\bwait_until\b` lines, W2=`wait_until_bounded` lines,
W3=C3 lines, S=C2 lines):

| file | W1 | W2 | W3 | S |
|---|---|---|---|---|
| test/chat_test.rb | 47 | 0 | 0 | 0 |
| test/supervisor_ask_delivery_test.rb | 23 | 0 | 1 | 6 |
| test/interrupt_delivery_belt_test.rb | 23 | 0 | 0 | 0 |
| test/loop_test.rb | 16 | 0 | 1 | 5 |
| test/agent_loop_test.rb | 13 | 0 | 1 | 2 |
| test/subagents_e2e_test.rb | 0 | 12 | 2 | 2 |
| test/architect_loop_test.rb | 0 | 9 | 4 | 4 |
| test/subagents_test.rb | 4 | 0 | 2 | 1 |
| test/session_succession_test.rb | 4 | 0 | 1 | 4 |
| test/signal_hygiene_test.rb | 3 | 0 | 0 | 1 |
| test/mcp_test.rb | 3 | 0 | 0 | 1 |
| test/render/render_perf_test.rb | 2 | 0 | 0 | 0 |
| test/models_listing_test.rb | 2 | 0 | 0 | 0 |
| test/launcher_smoke_test.rb | 2 | 0 | 0 | 0 |
| test/subagents_wake_wiring_test.rb | 1 | 0 | 4 | 4 |
| test/subagents_session_ownership_test.rb | 1 | 0 | 2 | 3 |
| test/subagents_health_test.rb | 1 | 0 | 3 | 4 |
| test/subagent_box_test.rb | 1 | 0 | 0 | 0 |
| test/herdr_test.rb | 1 | 0 | 0 | 0 |
| test/bash_tool_test.rb | 1 | 0 | 2 | 4 |
| test/subagents_intercom_test.rb | 0 | 0 | 12 | 15 |
| test/subagents_profiles_test.rb | 0 | 0 | 1 | 1 |
| test/session_sink_test.rb | 0 | 0 | 1 | 6 |
| test/kernel_carryin_test.rb | 0 | 0 | 0 | 2 |
| test/tui_test.rb | 0 | 0 | 0 | 1 |
| test/test_helper.rb | 1 | 0 | 1 | 2 |
| test/support/signal_hygiene_harness.rb | 0 | 0 | 4 | 8 |
| test/support/mock_ingest_server.rb | 0 | 0 | 1 | 2 |
| test/support/mock_llm_server.rb | 0 | 0 | 0 | 1 |
| test/support/mcp_echo_server.rb | 0 | 0 | 0 | 1 |
| test/support/parallel_runner.rb | 0 | 0 | 1 | 1 |
| test/support/render_perf_probe.rb | 0 | 0 | 0 | 1 |

(W1+W2 per file sums to the C1 substring totals: 149 word-boundary + 21 bounded = 170.)

### The two live flakes (mechanisms, from the record + this session)

1. **`Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint`**
   (`test/launcher_smoke_test.rb:186-216`) — load-sensitive: `wait_until {
   server.request_count == 1 }` then `wait_until { menu.@filtered includes "mock-3" }`
   — two 5 s walls over the menu-open listing fetch (`Models::Listing.fetch` worker
   thread) and the merge that lands ON that thread (`render/chat.rb` `merge_listing`,
   under the surface `@mutex`). Base-red reproduced 2026-11-21 under concurrent
   machine load (driver note `notes/driver-20261121T0635Z-i102-postintegrate.md`:
   the I102 post-integrate gate's suite arm failed on exactly this; identical error
   at pristine base `3e3b8a2`; the 5 s budget expires before the condition runs its
   course — load avg pinned 4+ by a concurrent space's verification storms).
2. **The D9 order-flake** (`Tart::ModelsListingTest` in_surface tests,
   `NoMethodError: undefined method 'async' for ListingIdleKernel`) — the I102
   root-cause record (spec-digest `notes/spec-digest-20261121T031821Z-kb-upstream-port.md`,
   D9): minitest 6 shuffles CLASS order per seed; `test/session_succession_test.rb`
   registers the process-global `Subagents.current_manager` and its teardown never
   nils the slot (the exact idiom `test/subagents_test.rb:30-38` documents and
   fixes); a shuffle running it first leaks a dead manager into
   `ListingIdleKernel`. **Re-proven deterministic this session**: the two-file
   rake-loader replay (`ruby -Itest -rrake/rake_test_loader
   test/session_succession_test.rb test/models_listing_test.rb --seed=41358`) →
   **21 runs / 0F / 2E / exactly 2 `undefined method 'async'`**, while seed 3
   (listing first) → 21 runs / 0F / 0E. The owner-routed one-liner — add
   `Subagents.current_manager = nil` as the FIRST teardown line — lands HERE.

### Existing seams the design builds on (read, not invented)

- Every observed lib surface already has a Mutex discipline: `Render::Chat`
  (`@mutex`, render/chat.rb:322+; state readers `busy?`/`transcript_lines`/
  `suggestions`/`picker_items`/`interrupt_belt_arms`/`user_bash_streaming?` at
  :419-483), `Subagents::Manager` (`@mutex`, manager.rb:157; `runs`/`outstanding?`
  :387-395), the supervisor channel (`@mutex`, supervisor.rb:221-225;
  `pending`/`foreground_attention` :284-293), `SessionSink` (`@mutex`,
  session_sink.rb:425; injectable `tuning[:debounce_ms]` :419), `Core::Loop`
  (`@stop_mutex`, core/loop.rb:228; `stats`/`poller`), `TUI::SignalGuard`
  (lib/tart/tui.rb:51, `pending_exit_code` :151).
- An additive-observability precedent exists: `Render::Chat`'s `clock:` Proc seam
  (render/chat.rb:170-177 — "the spinner's fake-time seam … zero sleeps"), and
  `Models::Listing.fetch`'s `on_result:` callback form (models/listing.rb:47-60) —
  the merge path is event-shaped already.
- Test-side observables are doubles/support the suite owns: `ScriptedSession`
  (draw/scrollback/poll_event — test_helper.rb:33-110), `MockLLMServer`
  (`@requests`/`@request_logs` Queues, `request_count` :144 — shared with the rig
  under `gems/tui-split-rig/`, so ADDITIVE-ONLY changes), `mock_ingest_server`
  (posts/connections counters under `@mutex`), the `commands`/hooks doubles.

### Spec-time discoveries that shape the gates (all measured this session)

- **`-W0` kills `warn`-based assertions**: `ruby -W0 -Itest
  test/interrupt_delivery_belt_test.rb` reds `test_belt_escalates_on_undelivered_delivery`
  (the belt's stderr warn never reaches the swapped `StringIO`; 29 vs 32 assertions)
  while the same invocation WITHOUT `-W0` is green. Gate bodies must never use `-W0`.
- **Multi-file positional args are minitest FILTERS**: `ruby -Itest a.rb b.rb`
  silently runs only `a.rb` (measured: the pair ran 10/11 runs, the second file
  contributed ZERO). Multi-file legs must use the rake loader
  (`-rrake/rake_test_loader`) — verified — or single-file invocations.
- The machine is PERMANENTLY contended (the plan's operational reality #1; the I102
  post-integrate gate failed on it and is ON HOLD). Judge-time gates run under load;
  hence the load probe's synthetic-load design and the suite gate's generous
  `timeout: 1800`.

### Standing law carried into this iteration's gates

- **D9 (I102, frozen):** until the teardown fix lands, every suite-bearing gate on
  this tree carries the one-known-retry law for the ModelsListing/async class.
  THIS entry lands the fix (the delivered arm makes the class structurally
  impossible); the ABSENT arm still needs the law (base carries the defect).
- **This entry's own retry law (plan, binding):** retry on fresh shuffles ONLY when
  every failure/error is exactly
  `Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` /
  `work condition never satisfied` — anything else fatal immediately. Post-delivery
  the trigger string cannot exist (the wall helper is deleted), making the law dead
  letter at the delivered arm — by construction, machine-checkable.

### Open questions (for the judge)

1. OQ1 — ratify the retry-law composition (both named base classes retryable at the
   absent arm; the plan's binding letter named only the LauncherSmokeTest class —
   the ModelsListing leg is the standing D9 carry, without which the absent-arm
   suite gate flakes 2-in-5 cold shuffles).
2. OQ2 — ratify the declared timing letters (the survivor lists in the
   Specification: workload sleeps, live-leg watchdog caps, pacing letters) and the
   out-of-family classification of `test/support/parallel_runner.rb` (I84's frozen
   runner infra).
3. OQ3 — ratify the belt discipline (a generous wedge-guard belt on event waits —
   60 s default, 300 s for real-child families — is a failure mode, never a
   synchronization mechanism).
4. OQ4 — ratify the lib seam inventory (six files, uniform vocabulary,
   broadcast-only) as "additive observability" within the plan's constraint.

## Specification

## Specification — I103 test-determinism

### Objective

Eliminate the timing-wall family from the tart suite under the owner law
(2026-11-21): **synchronization by wall-clock budget is a defect class**. Every
`wait_until` / `wait_until_bounded` / file-local wall-helper / statement-sleep site
in `test/` is classified and dispositioned; the synchronization walls hiding an
observable event become deterministic seams (event broadcast + wait, blocking
primitives, structural quiescence); genuine timing letters are declared and made
load-tolerant; the two live flakes get root-cause fixes (a wider budget is NOT a
fix). Production code changes are **additive observability seams only** — no
behavior change, each enumerated below, each reversible.

### The classification vocabulary (frozen; the Builder Report uses these letters)

- **A — lib-seam conversion**: the wall waits on state mutated by lib code → the
  object gains the **state-signal seam** (below) and the test waits on the event.
- **B — test-owned-gate conversion**: the wall waits on state a test double /
  support server / test-local callback array owns → the double gains a **Gate**
  pinged at its mutation points; zero lib change.
- **C — blocking-primitive conversion**: the wall waits on an external process or
  handshake → a blocking primitive replaces it: `Process.detach(pid).join` /
  blocking `waitpid` for reap/exit; a pipe/fifo the child writes for
  "it started"; the parent-side `Process.setpgid(pid, pid)` (double-setpgid
  idiom, rescue `Errno::EACCES`/`ESRCH`) for every `# let it exec` site; a
  blocking thread `join` after the terminal event for join-waits.
- **D — structural-quiescence conversion**: a grace sleep proves a NON-event
  ("let N ticks run", "no second POST", "nothing may ever connect", "no valve
  reply") → make the non-event by construction: stop+join the producing thread /
  channel / tick task, or await the producer's idle state (queue empty ∧ no due),
  THEN assert.
- **E — declared timing letter (kept)**: the elapsed window IS the subject
  (real overlap durations, debounce/timeout windows being pinned, live-leg
  watchdog caps, TERM→KILL grace ladders, drip pacing). Declared per site with
  rationale; assertions must be load-tolerant (bounds/≥, never tight equalities).
- **F — workload/payload (kept)**: sleeps that are DATA — child-command payloads
  (`sleep 6/30/60/90/300`), tool implementations under test (SleepTool, the echo
  server's sleep tool), server-paced fixture delays.
- **G — harness-pacing letter (kept)**: a double/runner's own pacing model
  (ScriptedSession's `poll_timeout`, the signal-hygiene session doubles' poll
  model, the parallel runner's worker-watchdog poll, the render-perf probe's
  loader thread).
- **M — elapsed measurement (untouched)**: `CLOCK_MONOTONIC` reads that measure,
  not wait.

### The deterministic-wait design (frozen shapes)

**The state-signal seam (the one lib pattern, uniform vocabulary across all six
lib files below):**

- additive `@state_cv` (ConditionVariable) + `@state_version` (Integer), created
  lazily under the object's EXISTING guard mutex;
- `signal_state_change` (private): called INSIDE the existing
  `@mutex.synchronize` block, at the tail of every mutation funnel the tests
  observe — bump `@state_version`, then `@state_cv.broadcast` (broadcast-under-
  the-lock is what makes a missed wakeup impossible);
- `state_version` (public reader, under the lock);
- `wait_state_change(from_version, belt:)` (public waiter, test-only): under the
  lock, `@state_cv.wait(@mutex, belt)` until `@state_version > from_version`;
  returns the new version, or nil if the belt expired with no change. Production
  code never calls the waiter; production behavior is byte-unchanged (a broadcast
  with no waiters is a no-op). Deleting the three methods + the broadcast calls
  restores base behavior — reversibility is part of the contract.

**The test helper (replaces `wait_until` entirely; lives in
`test/test_helper.rb`):**

- `Tart::Test#await(subject, what, belt: Tart::Test::WEDGE_BELT_S) { predicate }`
  — version-loop wait: read `subject.state_version`, evaluate the predicate
  OUTSIDE the object lock (public readers take it; MRI Mutexes are non-reentrant),
  on false `wait_state_change(version, belt:)`, re-evaluate, repeat. Belt expiry
  raises a loud `Minitest::Assertion` naming `what` ("event never arrived: …").
  **The belt is a wedge guard, never a synchronization mechanism** — a passing
  test never depends on it. `WEDGE_BELT_S = 60` default; real-child families
  (subagents_e2e, architect_loop live fire) pass `belt: 300` (a cold
  `bundle exec` child boot measured ~40 s in I82 — the belt must clear the worst
  legitimate arrival under contention, or it re-imports the load-flake class).
  The belt is implemented via `ConditionVariable#wait(mutex, belt)` — the helper
  introduces NO new `deadline = …` clock lines (the census must stay clean).
- `Tart::Test::Gate` — the same version+cv mechanics for test-owned observables:
  `#ping` (producer side, called from the double's mutation points), `#await(what,
  belt: …) { predicate }` (consumer side). The helper identifier vocabulary must
  NOT contain the substring `wait_until` (the census greps it).

**Conversions of producer-side test actors** (the "answerer threads" in
intercom/supervisor_ask/wake_wiring that poll directories to answer requests):
the actor waits on the channel's state-signal seam (class A) or a Gate pinged by
the writer it can see — never a `deadline + sleep` loop.

### The lib seam inventory (ADDITIVE-ONLY; each enumerated + reversible; the
### complete list of production changes)

| # | file | seam seat (mutation funnels that must signal) |
|---|---|---|
| L1 | `lib/tart/render/chat.rb` | the surface `@mutex` funnels: `on_agent_event`, `on_event` (incl. the resize/mouse arms), the editor-input/suggestions path, menu/picker open-close-select, `merge_listing` (the launcher flake's merge), the interrupt-belt arm/fire path, the user-bash stream lifecycle |
| L2 | `lib/tart/core/loop.rb` | the kernel: draw/stat accounting, tick/every fires, `stop!`/`request_stop`, poller lifecycle |
| L3 | `lib/tart/subagents/manager.rb` | run-record lifecycle under `@mutex`: spawn/append, state flips (running→completed/stopped), the watcher's reap/notify points, registry changes |
| L4 | `lib/tart/subagents/supervisor.rb` | the channel: pending add/remove/discover, foreground_attention set/clear, reply-file writes, request consumption, the poller's terminal sweep, attempts |
| L5 | `lib/tart/session_sink.rb` | the flusher: queue push/pop, due-window arm/reset, POST completion — plus an additive public quiescence reader (queue-empty ∧ no-due) the D-family predicates use; the builder enumerates the exact reader name(s) |
| L6 | `lib/tart/tui.rb` | `TUI::SignalGuard`: `pending_exit_code` record |

Constraints on the seams: no new threads; no lock held longer (broadcast under the
existing lock, never a wait in production code); no signature changes; no I/O; the
exact signal call sites are enumerated in the Builder Report (itemize-and-defend);
`lib/tart/hooks.rb`, `lib/tart/models/listing.rb`, `bin/tart`, and everything under
`lib/tart/tools|schemas|agent` are NOT in the seam set (predicates convert to the
six seamed surfaces instead).

### The per-file contract (base → end state; the census table is binding)

End-state census literals (the gate re-runs the exact probes):

- **C1** (`git grep -n 'wait_until' -- test/`): **0 lines** — both helper defs and
  every call site are gone; the strings `work condition never satisfied` and
  `condition never satisfied` appear NOWHERE in `test/`.
- **C2** (statement sleeps): **exactly 18 lines**, per file:
  `agent_loop_test 1, grep_deadline_test 1, loop_test 1, mcp_test 1,
  signal_hygiene_test 1, subagents_e2e_test 1, support/mcp_echo_server 1,
  support/mock_ingest_server 1, support/mock_llm_server 1,
  support/parallel_runner 1, support/signal_hygiene_harness 7, test_helper 1`.
- **C3** (`deadline = Process.clock_gettime|monotonic`): **exactly 5 lines**:
  `subagents_e2e_test 1` (the PARENT_DEADLINE watchdog), `support/parallel_runner 1`
  (the worker-liveness watchdog), `support/signal_hygiene_harness 3` (boot-pid,
  screen-stability, mid-tool pgrep caps).

Per-file dispositions (letters per the vocabulary; every base site maps to one):

| file | base W1/W2/W3/S | disposition (end state) |
|---|---|---|
| chat_test | 47/0/0/0 | all 47 → A (Chat surface) or B (ScriptedSession.drawn, server captures); the string-payload sleeps are F-data, untouched |
| supervisor_ask_delivery | 23/0/1/6 | waits → A (channel/manager) + B (captures, kernel double); `POLL_INTERVAL*3` non-events → D (stop+join the channel, then refute); `# let it exec` → C (setpgid); the settle helper → A |
| interrupt_delivery_belt | 23/0/0/0 | → A (chat surface, `kernel.stop_requested?` via L2) + B (captures, session.drawn, commands double); the elapsed measurements are M, untouched |
| loop_test | 16/0/1/5 | boot-frame/draw waits → B (ScriptedSession gate) + A (stats via L2); tick-fire arrivals → A; the cancel-quiet proofs → D (`task.stop` + join the tick task, then assert no further fires); `sleep 1.2` work duration → **E kept**; the stopper-thread delay → A (await the running observable, then `stop!`); the file's private `wait_until` def deleted |
| agent_loop | 13/0/1/2 | → A/B; `join_run` wall → the run's terminal event then a blocking join; SleepTool's `sleep 0.5` → **F kept** (the overlap is the subject) |
| subagents_e2e | 0/12/2/2 | bounded waits → A (manager run-state, channel sweeps) + C (pid/reap via the manager's reap event / blocking waits); the PARENT_DEADLINE watchdog → **E kept** (C3 survivor); the TERM→KILL 2 s grace → **E kept** (C2 survivor); `wait_until_bounded` def deleted |
| architect_loop | 0/9/4/4 | → A (manager run-state via L3) + B (captures) + C (child reap/join; belt: 300 for live-fire registrations); all three wall helpers deleted |
| subagents_test | 4/0/2/1 | `ps -p`/stat walls → A (the manager's reap event) + C; the settle wall → A |
| session_succession | 4/0/1/4 | waits → A; `POLL_INTERVAL*4` grace → D; `# let it exec` → C; **+ THE TEARDOWN FIX**: `Subagents.current_manager = nil` as the FIRST line of `teardown` (the owner-routed one-liner, the subagents_test.rb idiom) |
| signal_hygiene | 3/0/0/1 | `guard.pending_exit_code` → A (L6); `session.polling?` (double) → B; the LingeringSession poll model → **G kept** (C2 survivor) |
| mcp | 3/0/0/1 | `chunks` reader → B (a Gate pinged by the reader thread); `transport.pid`/child-alive → C (blocking reap); the env-dump child's bare `sleep` → **F kept** (C2 survivor — payload inside the child script) |
| render/render_perf | 2/0/0/0 | → A (stats via L2) + B (drawn) |
| models_listing | 2/0/0/0 | → B (server request gate) + A (the menu merge via L1) |
| launcher_smoke | 2/0/0/0 | **THE FLAKE FIX (F1)**: `server.request_count == 1` → B (MockLLMServer gate); the merge predicate → A (the L1 broadcast at `merge_listing`) — the 5 s walls die; the test's property set is unchanged |
| subagents_wake_wiring | 1/0/4/4 | producer threads → B/A; the settle + kernel-stop walls → A + blocking join; all four sleeps die |
| subagents_session_ownership | 1/0/2/3 | → A + C (setpgid; blocking reap) |
| subagents_health | 1/0/3/4 | `wait_pid_gone` → the manager's reap event (A) / blocking wait (C); `# let it exec` → C; the settle walls → A |
| subagent_box | 1/0/0/0 | → A (L4 channel pending) |
| herdr | 1/0/0/0 | → B (the lines array's Gate) |
| bash_tool | 1/0/2/4 | `# let the command start` ×2 → C (a pipe the child's first output byte opens — `out:` redirection + blocking read); the pid/state walls → C (blocking reap) |
| subagents_intercom | 0/0/12/15 | the answerer/producer loops → A-fed actors (the channel's seam) or B; the `POLL_INTERVAL*3` once-only surface proof → D; every wall and sleep dies |
| subagents_profiles | 0/0/1/1 | the run-settle wall + its sleep → A (L3) |
| session_sink | 0/0/1/6 | `wait_posts` (support) → B; the debounce non-event → D (L5 idle: queue-empty ∧ no-due, then assert ONE POST); the boot-inert ×3 → D (the child is reaped — `boot_and_capture` already holds the exit status — plus the ingest server's in-flight gate, then assert zero); the straggler sleep → D (server-side in-flight gate) |
| kernel_carryin | 0/0/0/2 | the run-block yield → A (the loop's post-boot observable) or an `Async`-level deterministic yield; the stopper delay → A |
| tui | 0/0/0/1 | the drain poll → B (a Gate pinged by the drain callback) |
| test_helper | 1/0/1/2 | `wait_until` DELETED (replaced by `await`/Gate); ScriptedSession gains draw/scrollback gates (B); `poll_event`'s `sleep(@poll_timeout)` → **G kept** (C2 survivor — the double's pacing contract) |
| support/signal_hygiene_harness | 0/0/4/8 | the mock-request wait → B (the mock's gate); the boot-pid / screen-stability / mid-tool pgrep caps → **E kept** (3 C3 survivors + their pacing sleeps — live-leg watchdogs over real tmux children); the drip window, exit-file watch, GRACE → **E kept** (7 C2 survivors) |
| support/mock_ingest_server | 0/0/1/2 | `wait_posts` → B (Gate on the post/connection counters); `@delay` → **F kept** (C2 survivor — the scripted failure delay) |
| support/mock_llm_server | 0/0/0/1 | ADDITIVE gate on `requests`/`request_count` only (the rig shares this file — no signature/behavior change); `spec_pause` → **E kept** (C2 survivor — the raced pacing) |
| support/mcp_echo_server | 0/0/0/1 | **F kept** untouched (the sleep TOOL is the subject; C2 survivor) |
| support/parallel_runner | 0/0/1/1 | **out of family — untouched** (I84's frozen runner infra; its worker-watchdog poll and reap sleep are G; both survivors) |
| support/render_perf_probe | 0/0/0/1 | **G kept — untouched** (the probe's own loader pacing; C2 survivor) |

### The two flake fixes (root-cause, not budget)

- **F1** (launcher listing): both waits become event waits (B + A above). The
  load-sensitivity dies because no budget races the arrival: the waiter wakes on
  the merge broadcast whenever it lands. A wider budget would NOT be a fix (law).
- **F2** (D9 order-flake): the teardown one-liner (above). The deterministic
  proof: the two-file rake-loader replay at seed 41358 reads 2E-async at base and
  green at delivered.

### Boundaries

**May touch (the complete frozen touch set — 35 paths):** the six lib seam files
(L1–L6), `test/test_helper.rb`, the 25 test files with walls/sleeps listed in the
contract table, and `test/support/{mock_llm_server,mock_ingest_server,
signal_hygiene_harness}.rb`. Nothing else — no CHANGELOG (the seams are inert
without a waiter; no user-visible behavior), no new pins (suite membership is
frozen: runs stay exactly 1650, skips exactly 5), no test deletions or renames
(same names, same asserted properties — the I82 conversion law).

**Must-not-touch:** frozen I43/I94/I97 surfaces (`lib/tart/schemas.rb`,
`lib/tart/schemas/tools.rb`, `lib/tart/tools/safe_execute.rb`,
`lib/tart/tools/edit.rb`) and the I102 port files (`lib/tart/tools/read.rb`,
`lib/tart/tools/support/mime.rb`, `lib/tart/tools/grep.rb`) — byte-held (sha
table in the gates); `bin/tart`, `lib/tart/hooks.rb`, `lib/tart/models/listing.rb`,
`lib/tart/agent/**`, `test/support/parallel_runner.rb`,
`test/support/render_perf_probe.rb`, `test/support/mcp_echo_server.rb`,
`gems/**` — untouched; no new runtime deps; no production behavior change (the
seams are broadcast-only); no new threads in lib; MockLLMServer changes
additive-only (the rig shares it); builders never commit or stage.

**Out of scope:** the rig battery itself (`gems/tui-split-rig` — its own probes
may keep their pacing; only the SHARED mock server changes, additively); the
I84 parallel runner; gate economy (ENTRY 3); any fixture/golden byte changes
(wire/session pins byte-held).

### Verification tooling (exact commands; all pre-verified this session)

- House suite (PATH contract): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -)` then `env -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test` (cwd a tart
  checkout). Standalone: same prefix + `bundle exec ruby -Itest test/<file>.rb`
  — NEVER with `-W0` (it kills `warn`-based assertions, measured).
- Multi-file legs: `… bundle exec ruby -Itest -rrake/rake_test_loader <files>
  --seed=N` (positional args are FILTERS otherwise — measured).
- Census probes: C1/C2/C3 as defined in Grounds (git-grep forms in the gates).
- The D9 replay: `… bundle exec ruby -Itest -rrake/rake_test_loader
  test/session_succession_test.rb test/models_listing_test.rb --seed=41358`
  (base: 21 runs / 2E async; delivered: green).
- Wire battery + session-golden: the carried I102 gate bodies (literals
  re-measured at base this session: BODY `25b2d9e9…`, TOOLS `af3bf2d7…`).

### Output format (the Builder Report carries)

1. The **full per-site conversion table**: every base census site (file:line at
   base) → class letter → the seam/primitive used — one row per site, no
   summarizing away; silent non-conversion is a defect.
2. The seam enumeration: per lib file, the exact `signal_state_change` call
   sites (method + line), the additive readers, and the one-line reversibility
   note.
3. The measurements: cold suite (runs/F/E/S + wall), the census probes' delivered
   output, the D9 replay both arms, the load-probe legs, the wire/session pins.
4. PHASE 0 disagreements + STATUS line.

### Lane plan

ONE lane, `core`, repo **tart**, effort LARGE (≈250 classified sites across 35
files — the mechanical conversions dominate; the seam work is six small additive
patches). The lane embeds ONLY this lane's spec section (I26); the driver
dispatches with the standard guard injection.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/core/loop.rb
    - lib/tart/render/chat.rb
    - lib/tart/session_sink.rb
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents/supervisor.rb
    - lib/tart/tui.rb
    - test/test_helper.rb
    - test/agent_loop_test.rb
    - test/architect_loop_test.rb
    - test/bash_tool_test.rb
    - test/chat_test.rb
    - test/herdr_test.rb
    - test/interrupt_delivery_belt_test.rb
    - test/kernel_carryin_test.rb
    - test/launcher_smoke_test.rb
    - test/loop_test.rb
    - test/mcp_test.rb
    - test/models_listing_test.rb
    - test/render/render_perf_test.rb
    - test/session_sink_test.rb
    - test/session_succession_test.rb
    - test/signal_hygiene_test.rb
    - test/subagent_box_test.rb
    - test/subagents_e2e_test.rb
    - test/subagents_health_test.rb
    - test/subagents_intercom_test.rb
    - test/subagents_profiles_test.rb
    - test/subagents_session_ownership_test.rb
    - test/subagents_test.rb
    - test/subagents_wake_wiring_test.rb
    - test/supervisor_ask_delivery_test.rb
    - test/tui_test.rb
    - test/support/mock_ingest_server.rb
    - test/support/mock_llm_server.rb
    - test/support/signal_hygiene_harness.rb
```

## Acceptance Criteria

## Acceptance Criteria — I103 test-determinism

> The rehearsal expectation (recorded before the freeze): the `census` gate is
> DELIVERED-ONLY and reds at the base tree for exactly its declared reason (the
> family is present and counted — 170 C1 lines ≠ 0); every other gate is
> two-arm or base-green and its absent arm RUNS the defect shape it guards (the
> D9 replay reds deterministically; the seam vocabulary is provably absent; the
> load-probe's machinery runs under real synthetic load). RED on `census` at
> rehearsal is the healthy verdict; GREEN there at rehearsal would mean the gate
> measures nothing. Assertions counts are never pinned; runs/F/E/S are.

**AC1 — the timing-wall family is eliminated, every site classified.** At the
delivered tree the census probes read exactly: C1 (`git grep -n 'wait_until' --
test/`) = **0 lines**; the wall raise strings (`condition never satisfied`) appear
nowhere under `test/`; C2 (statement sleeps) = **exactly the 18-line declared
survivor map** (workload/payload/letters, per the Specification table); C3
(deadline-loop lines) = **exactly the 5-line declared survivor map** (live-leg
watchdogs + runner infra). The Builder Report carries the complete per-site
classification (base file:line → letter → seam), reconciling with the base census
(170 C1 lines / 83 C2 / 44 C3); silent non-conversion is a defect. Backs: `census`.

**AC2 — the deterministic seams are additive, uniform, enumerated, reversible.**
The six lib files (L1–L6) carry the state-signal seam with the uniform vocabulary
(`state_version` / `wait_state_change(from, belt:)` / `signal_state_change`) and
NO other lib file does; the seams are broadcast-only (no production waiter, no
new threads, no lock held longer, no signature change); every signal call site is
enumerated in the Builder Report; the test helper `await` + `Gate` implements the
version-loop wait with the wedge-guard belt (60 s default / 300 s real-child) via
`ConditionVariable#wait` — no belt ever participates in a passing test. Backs:
`seams` (+ report).

**AC3 — the suite is green with membership unchanged.** `bundle exec rake test`
under the PATH contract: **1650 runs / 0F / 0E / exactly 5 skips** at BOTH arms
(no test deletions, renames, or additions; the 5 known skips unchanged). The gate
carries the one-known-retry law (≤4 attempts): a red attempt is retryable ONLY
when every failure/error is exactly one of the two named base classes —
`Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` with
`work condition never satisfied` (this entry's binding law) or
`Tart::ModelsListingTest#` with `undefined method 'async'` (the standing D9
carry) — anything else is fatal immediately. At the delivered arm both classes
are structurally impossible (the wall helper is deleted; the teardown nils the
slot), making the law dead letter there by construction. Backs: `suite`.

**AC4 — the two live flakes are root-caused, not budget-widened.** (a)
`test/session_succession_test.rb`'s teardown resets the process-global
(`Subagents.current_manager = nil`, the subagents_test idiom) and the
deterministic two-file seed-41358 replay reads **21 runs / 2E-async at base** →
**21 runs / 0F / 0E at delivered**; (b) the launcher listing test synchronizes on
the merge event (no `wait_until`, the `await` seam in place) and its asserted
property set is unchanged. Backs: `flakes`.

**AC5 — the suite's wall-heavy family is load-proof.** The 6-file family
(launcher_smoke, models_listing, chat, interrupt_delivery_belt,
supervisor_ask_delivery, subagents_intercom) runs standalone ×3 cold seeds
(52247, 1001, 41358) CONCURRENT with a 4-way synthetic CPU load: at delivered,
every leg is green (0F/0E/0S, run counts exact: 13/11/272/6/10/28); at base the
gate proves the machinery (4 spinners alive, every leg bounded and summarized)
and records outcomes without asserting them — the base class is live and that is
the record, not a lane defect. Backs: `load-probe`.

**AC6 — frozen surfaces, pins, and scope byte-held.** Wire battery at the
canonical cwd: BODY `25b2d9e9…c1ced`, NBODY 1, TOOLS `af3bf2d7…49a15`, parameters
digest `d4cc39c6…7b30` — unchanged at both arms; `SESSION_GOLDEN_OK`; the
11-file frozen-neighbor sha table (I43/I94/I97 surfaces + the I102 port files +
`bin/tart`, `lib/tart/hooks.rb`, `lib/tart/agent/{chat,loop}.rb`) byte-held; the
diff confined to the 35-path frozen touch set (builders never commit). Backs:
`wire-golden`, `scope`.

```gates
---
# I103 gate battery — 7 gates, era prefix t103 (mktemp-only scratch
# /tmp/t103*; no repo-local gate residue). Base literals frozen from
# this session's measurements at repos/tart @ d566312 (the checkout
# SITS on project/schema-seam-parity at that SHA; porcelain empty).
# THE PATH CONTRACT (I102 D8): every suite-bearing leg prunes
# */mise/shims from PATH. NEVER `-W0` (it silences Kernel#warn —
# measured: interrupt_delivery_belt reds under -W0). Multi-file legs
# use the rake loader (positional args are minitest FILTERS —
# measured). /bin/sh: no set -e; sentinel echo + stdout_match; NO
# case inside $( ); shas diff-checked never re-typed; the deliverable
# sentinel for arm detection is the seam/helper vocabulary itself.
# The suite gate carries BOTH one-known-retry classes (this entry's
# binding LauncherSmokeTest law + the standing D9 ModelsListing carry
# — base still has both; both are structurally dead at delivered).
# NEVER nohup. Heredoc bodies live at cmd-indent (the I102 YAML law).
- id: census
  ac: AC1
  cwd: repos/tart
  cmd: |-
    # DELIVERED-ONLY: reds at the base tree for exactly the declared
    # reason — the family is present (C1=170, C2=83, C3=44 at base).
    # Greens only when the family is gone and the survivor maps match.
    w1=$(git grep -n 'wait_until' -- test/ | wc -l | tr -d ' ')
    [ "$w1" = "0" ] || { echo "FAIL census: C1 wait_until lines = $w1 (want 0)"; exit 1; }
    msgs=$(git grep -n 'condition never satisfied' -- test/ | wc -l | tr -d ' ')
    [ "$msgs" = "0" ] || { echo "FAIL census: wall raise strings = $msgs (want 0)"; exit 1; }
    S=$(mktemp -d /tmp/t103cx.XXXXXX)
    git grep -nE '^[[:space:]]*sleep([[:space:](]|$)' -- test/ | cut -d: -f1 | sort | uniq -c | awk '{print $2" "$1}' > "$S/c2" || true
    cat > "$S/c2want" <<'EOF'
    test/agent_loop_test.rb 1
    test/grep_deadline_test.rb 1
    test/loop_test.rb 1
    test/mcp_test.rb 1
    test/signal_hygiene_test.rb 1
    test/subagents_e2e_test.rb 1
    test/support/mcp_echo_server.rb 1
    test/support/mock_ingest_server.rb 1
    test/support/mock_llm_server.rb 1
    test/support/parallel_runner.rb 1
    test/support/signal_hygiene_harness.rb 7
    test/test_helper.rb 1
    EOF
    diff "$S/c2want" "$S/c2" >/dev/null || { echo "FAIL census: C2 survivor map drift:"; diff "$S/c2want" "$S/c2"; exit 1; }
    git grep -nE 'deadline = (Process\.clock_gettime|monotonic)' -- test/ | cut -d: -f1 | sort | uniq -c | awk '{print $2" "$1}' > "$S/c3" || true
    cat > "$S/c3want" <<'EOF'
    test/subagents_e2e_test.rb 1
    test/support/parallel_runner.rb 1
    test/support/signal_hygiene_harness.rb 3
    EOF
    diff "$S/c3want" "$S/c3" >/dev/null || { echo "FAIL census: C3 survivor map drift:"; diff "$S/c3want" "$S/c3"; exit 1; }
    c2n=$(awk '{s+=$2} END {print s}' "$S/c2")
    c3n=$(awk '{s+=$2} END {print s}' "$S/c3")
    rm -rf "$S"
    echo "CENSUS_OK c1=0 c2=$c2n c3=$c3n"
  expect:
    exit_code: 0
    stdout_match: CENSUS_OK
- id: seams
  ac: AC2
  cwd: repos/tart
  cmd: |-
    # Two-arm. Absent: the seam vocabulary exists NOWHERE in lib/ at
    # base (the observability gap the lane closes — proven absent).
    # Delivered: the uniform vocabulary in EXACTLY the six seam files.
    arm=absent
    git grep -q 'def wait_state_change' -- lib/ && arm=delivered
    if [ "$arm" = absent ]; then
      git grep -q 'state_version' -- lib/ && { echo "FAIL seams: vocabulary present at base"; exit 1; }
      echo "SEAMS_OK arm=absent (no seam in lib at base — the gap this lane closes)"
      exit 0
    fi
    S=$(mktemp -d /tmp/t103sm.XXXXXX)
    git grep -l 'wait_state_change' -- lib/ | sort > "$S/got" || true
    cat > "$S/want" <<'EOF'
    lib/tart/core/loop.rb
    lib/tart/render/chat.rb
    lib/tart/session_sink.rb
    lib/tart/subagents/manager.rb
    lib/tart/subagents/supervisor.rb
    lib/tart/tui.rb
    EOF
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL seams: seam file-set drift:"; diff "$S/want" "$S/got"; exit 1; }
    for f in lib/tart/core/loop.rb lib/tart/render/chat.rb lib/tart/session_sink.rb lib/tart/subagents/manager.rb lib/tart/subagents/supervisor.rb lib/tart/tui.rb; do
      git grep -q 'def state_version' -- "$f" || { echo "FAIL seams: state_version missing in $f"; exit 1; }
      git grep -q 'signal_state_change' -- "$f" || { echo "FAIL seams: signal_state_change missing in $f"; exit 1; }
      git grep -q 'def wait_state_change' -- "$f" || { echo "FAIL seams: wait_state_change missing in $f"; exit 1; }
    done
    git grep -q 'WEDGE_BELT_S' -- test/test_helper.rb || { echo "FAIL seams: the belt constant absent"; exit 1; }
    rm -rf "$S"
    echo "SEAMS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: SEAMS_OK
- id: suite
  ac: AC3
  cwd: repos/tart
  timeout: 3000
  cmd: |-
    # GREEN at base under the PATH contract (1650/0F/0E/5S, measured
    # cold this session, wall 266 s). Lane tree: the same literals —
    # membership is frozen (no deletions, no new pins). In ≤4 attempts
    # under the one-known-retry law: a red attempt is retryable ONLY
    # when EVERY failure/error is one of the two named base classes —
    # (a) Tart::LauncherSmokeTest#test_build_surface_threads_the_
    # listing_endpoint + 'work condition never satisfied' (the load
    # class, base-red reproduced 2026-11-21; this entry deletes the
    # wall, so at delivered the trigger string cannot exist), or
    # (b) Tart::ModelsListingTest# + "undefined method 'async'" (the
    # standing D9 carry — this entry lands the teardown fix, so at
    # delivered the class is structurally impossible). Anything else
    # fails immediately. Attempt wall ~265-450 s under this machine's
    # standing contention (measured 266 s quiet, 264-440 s loaded); the
    # budget covers 4 attempts PLUS one 900 s hang of the standing
    # I101 transient-contention class (judge-adjudicated environmental,
    # never a lane defect); two hangs in one gate = environmental, the
    # judge adjudicates on the transcript.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    try=0
    while :; do
      try=$((try + 1))
      out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test 2>&1); ec=$?
      if [ "$ec" -eq 0 ]; then
        echo "$out" | tail -3
        echo "$out" | grep -q "1650 runs, " || { echo "FAIL suite: runs literal drift (want 1650)"; exit 1; }
        echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
        echo "SUITE_OK attempt=$try"
        exit 0
      fi
      names=$(printf '%s\n' "$out" | awk '/^ *[0-9]+\) (Error|Failure):$/{getline; print}')
      cnt=$(printf '%s\n' "$names" | grep -c .)
      launcher=$(printf '%s\n' "$names" | grep -c '^Tart::LauncherSmokeTest#')
      listing=$(printf '%s\n' "$names" | grep -c '^Tart::ModelsListingTest#')
      workcond=$(printf '%s\n' "$out" | grep -c 'work condition never satisfied')
      async=$(printf '%s\n' "$out" | grep -c "undefined method 'async'")
      known=$((launcher + listing))
      if [ "$cnt" -le 0 ] || [ "$cnt" -ne "$known" ]; then
        echo "FAIL suite: rake ec=$ec (attempt $try) — NOT an adjudicated known class; no retry:"
        printf '%s\n' "$names"
        printf '%s\n' "$out" | tail -6
        exit 1
      fi
      if [ "$launcher" -gt 0 ] && [ "$workcond" -lt "$launcher" ]; then
        echo "FAIL suite: LauncherSmokeTest failures without the wall message; no retry"
        exit 1
      fi
      if [ "$listing" -gt 0 ] && [ "$async" -lt "$listing" ]; then
        echo "FAIL suite: ModelsListing failures without the async message; no retry"
        exit 1
      fi
      [ "$try" -lt 4 ] || { echo "FAIL suite: known class persisted 4 attempts (launcher=$launcher listing=$listing)"; exit 1; }
      echo "NOTE suite: attempt $try hit a known base class (launcher=$launcher listing=$listing); retrying on a fresh shuffle"
    done
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: flakes
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Two-arm, the D9 leak RUNS at base: the two-file rake-loader
    # replay at seed 41358 reds with EXACTLY 2 async errors at base
    # (measured this session; seed 3 green — the class order flips).
    # Delivered: the teardown one-liner lands and the replay greens;
    # the launcher listing test syncs on the event seam.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    arm=absent
    git grep -q 'Subagents.current_manager = nil' -- test/session_succession_test.rb && arm=delivered
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest -rrake/rake_test_loader test/session_succession_test.rb test/models_listing_test.rb --seed=41358 2>/dev/null); ec=$?
    sum=$(printf '%s\n' "$out" | grep 'runs, ' | tail -1)
    echo "REPLAY arm=$arm: $sum"
    printf '%s\n' "$sum" | grep -q '21 runs, ' || { echo "FAIL flakes: replay run count drift"; exit 1; }
    if [ "$arm" = absent ]; then
      [ "$ec" -ne 0 ] || { echo "FAIL flakes: replay green at base — the leak must run"; exit 1; }
      printf '%s\n' "$sum" | grep -q ' 2 errors, ' || { echo "FAIL flakes: expected exactly 2 errors at base"; exit 1; }
      async=$(printf '%s\n' "$out" | grep -c "undefined method 'async'")
      [ "$async" -eq 2 ] || { echo "FAIL flakes: async count = $async (want 2)"; exit 1; }
      echo "FLAKES_OK arm=absent (the D9 leak reproduced deterministically at seed 41358)"
      exit 0
    fi
    [ "$ec" -eq 0 ] || { echo "FAIL flakes: replay red at delivered (the teardown fix failed)"; exit 1; }
    printf '%s\n' "$sum" | grep -q '0 failures, 0 errors' || { echo "FAIL flakes: replay F/E at delivered"; exit 1; }
    git grep -q 'await' -- test/launcher_smoke_test.rb || { echo "FAIL flakes: the listing test does not use the event wait"; exit 1; }
    echo "FLAKES_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: FLAKES_OK
- id: load-probe
  ac: AC5
  cwd: repos/tart
  timeout: 1500
  cmd: |-
    # A suite leg concurrent with a synthetic load leg: 4 CPU spinners
    # pinned for the whole probe; the 6-file wall-heavy family runs
    # standalone x3 cold seeds (never -W0; single-file invocations —
    # positional multi-file args are minitest filters). Absent arm:
    # MACHINERY green (spinners alive, every leg bounded + summarized,
    # run counts exact) — the base outcomes are RECORDED, not asserted
    # (the load class is live at base; that is the record). Delivered
    # arm: every leg green 0F/0E/0S — the class is dead under load.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    arm=absent
    grep -q 'WEDGE_BELT_S' test/test_helper.rb && arm=delivered
    pids=""
    i=0
    while [ "$i" -lt 4 ]; do
      /bin/sh -c 'while :; do :; done' &
      pids="$pids $!"
      i=$((i + 1))
    done
    alive=0
    for p in $pids; do kill -0 "$p" 2>/dev/null && alive=$((alive + 1)); done
    if [ "$alive" -ne 4 ]; then
      kill $pids 2>/dev/null
      echo "FAIL load-probe: only $alive/4 spinners alive"
      exit 1
    fi
    legs="test/launcher_smoke_test.rb:13 test/models_listing_test.rb:11 test/chat_test.rb:272 test/interrupt_delivery_belt_test.rb:6 test/supervisor_ask_delivery_test.rb:10 test/subagents_intercom_test.rb:28"
    bad=""
    for seed in 52247 1001 41358; do
      for spec in $legs; do
        f=${spec%:*}
        want=${spec##*:}
        out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "$f" --seed="$seed" 2>/dev/null); ec=$?
        sum=$(printf '%s\n' "$out" | grep 'runs, ' | tail -1)
        echo "LEG $f seed=$seed: $sum"
        printf '%s\n' "$sum" | grep -q "^$want runs, " || bad="$bad $f(seed=$seed,runs)"
        if [ "$arm" = delivered ]; then
          [ "$ec" -eq 0 ] || bad="$bad $f(seed=$seed,ec=$ec)"
          printf '%s\n' "$sum" | grep -q '0 failures, 0 errors, 0 skips' || bad="$bad $f(seed=$seed,F/E)"
        fi
      done
    done
    kill $pids 2>/dev/null
    wait $pids 2>/dev/null
    if [ -n "$bad" ]; then echo "FAIL load-probe:$bad"; exit 1; fi
    echo "LOAD_PROBE_OK arm=$arm spinners=4 legs=18"
  expect:
    exit_code: 0
    stdout_match: LOAD_PROBE_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The rig s1 wire battery (canonical cwd) + the I47 session-golden
    # probe. The literals are IDENTICAL at both arms — the tree carries
    # the I102 port at base and this lane touches no tool/recorder
    # surface (BODY 25b2d9e9 / TOOLS af3bf2d7: the judge-corrected
    # canonical-cwd pair, re-measured at base this session).
    rm -rf tmp/t103-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t103-wire >/dev/null 2>&1
    ec=$?
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t103-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t103-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t103-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t103sg.XXXXXX)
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
    printf '%s\n' "$sgout" | tail -1
    rm -rf "$S"
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q SESSION_GOLDEN_OK || { echo "FAIL wire-golden: session-golden sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: the standing Gemfile.lock heal class).
    # Lane branch: every porcelain path inside the 35-path frozen touch
    # set. The lane glob is SUFFIX-TOLERANT (the I96 verdict lesson).
    # The frozen-neighbor sha table is byte-held at BOTH arms.
    S=$(mktemp -d /tmp/t103sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    ae7f04e05035e2737b9568ea30080bb03ea495750197f49e401c454459c44e51  lib/tart/schemas.rb
    9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47  lib/tart/schemas/tools.rb
    1bbeba35c863f882b49db28957a624a7bc2efbca2c846c9f9599fe0ada2869cd  lib/tart/tools/safe_execute.rb
    31350a891995468caa0873555894ea4287d4d664645c378fba96623d2dabcb58  lib/tart/tools/edit.rb
    e4c817643e319c88b39dbeeefc3da63d67ac30b3f302d75162bd59d171847781  lib/tart/tools/read.rb
    61f0d129b084e55d8ea6990020feb4211ee1d356fdd1748568b4f095fd963853  lib/tart/tools/support/mime.rb
    5724a6d605d70c4804d096f4b1016aafc63a0b193c3c45b24234541107f3d8e2  lib/tart/tools/grep.rb
    b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09  lib/tart/agent/chat.rb
    54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec  lib/tart/agent/loop.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    6fbf8b54f534edfb90634572efdf8f2e564827754a0dbd8b4a798407f3f78553  lib/tart/hooks.rb
    EOF
    shasum -a 256 lib/tart/schemas.rb lib/tart/schemas/tools.rb lib/tart/tools/safe_execute.rb lib/tart/tools/edit.rb lib/tart/tools/read.rb lib/tart/tools/support/mime.rb lib/tart/tools/grep.rb lib/tart/agent/chat.rb lib/tart/agent/loop.rb bin/tart lib/tart/hooks.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*test-determinism*)
        allow='^(lib/tart/core/loop\.rb|lib/tart/render/chat\.rb|lib/tart/session_sink\.rb|lib/tart/subagents/manager\.rb|lib/tart/subagents/supervisor\.rb|lib/tart/tui\.rb|test/test_helper\.rb|test/agent_loop_test\.rb|test/architect_loop_test\.rb|test/bash_tool_test\.rb|test/chat_test\.rb|test/herdr_test\.rb|test/interrupt_delivery_belt_test\.rb|test/kernel_carryin_test\.rb|test/launcher_smoke_test\.rb|test/loop_test\.rb|test/mcp_test\.rb|test/models_listing_test\.rb|test/render/render_perf_test\.rb|test/session_sink_test\.rb|test/session_succession_test\.rb|test/signal_hygiene_test\.rb|test/subagent_box_test\.rb|test/subagents_e2e_test\.rb|test/subagents_health_test\.rb|test/subagents_intercom_test\.rb|test/subagents_profiles_test\.rb|test/subagents_session_ownership_test\.rb|test/subagents_test\.rb|test/subagents_wake_wiring_test\.rb|test/supervisor_ask_delivery_test\.rb|test/tui_test\.rb|test/support/mock_ingest_server\.rb|test/support/mock_llm_server\.rb|test/support/signal_hygiene_harness\.rb)$' ;;
      *)
        allow='^(Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
```

## Builder Prompt

### core

I103 `test-determinism` — lane `core`, repo **tart** (worktree: the provisioned
lane checkout; base = the integrated tip `d566312` on `project/schema-seam-parity`).

You are the builder for this ONE lane. The frozen contract below is the
Specification section of `architecture/I103-test-determinism.md` (freeze SHA
`673185796f7e6adfb9930b07e0fadc06f10f7f84`); the Acceptance Criteria and its
7-gate battery live in the same file — read the arch file in full before
starting. Never commit, never stage; the judge's `git log <base>..` on your lane
branch is the authoritative proof. A PHASE 0 pass (contract disagreements,
declared deviations) precedes any code.

OPERATIONAL HAZARDS (measured, all bit you if ignored):
- NEVER run tests with `-W0`: it silences `Kernel#warn` and deterministically
  reds `Tart::InterruptDeliveryBeltTest#test_belt_escalates_on_undelivered_delivery`
  (29 vs 32 assertions, measured).
- Multi-file minitest invocations need the rake loader — positional file args
  are FILTERS (`ruby -Itest a.rb b.rb` silently runs only `a.rb`, measured).
  Single-file legs: `bundle exec ruby -Itest test/<file>.rb`.
- The machine is permanently contended; the suite gate carries the frozen
  retry law (LauncherSmokeTest/work-condition + ModelsListing/async ONLY —
  anything else is fatal). Do not widen it.
- `Gemfile.lock` may self-heal its two bundler stamp lines at your first
  `bundle exec` (the I85–I102 adjudicated class): restore base bytes, never
  commit them.
- The D9 record: at BASE, `ruby -Itest -rrake/rake_test_loader
  test/session_succession_test.rb test/models_listing_test.rb --seed=41358`
  reds with exactly 2 `undefined method 'async'` errors — your teardown fix
  must turn THAT replay green (seed order stays; don't touch models_listing's
  class shape).

VERIFICATION COMMANDS (exact, pre-verified at base):
- PATH contract prefix (every suite-bearing command):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`
  then `env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test`
  (cwd = the lane worktree). Standalone: same prefix + `bundle exec ruby -Itest test/<file>.rb`.
- Census probes (run at your tree, must read the END-STATE literals):
  `git grep -n 'wait_until' -- test/` → 0 lines;
  `git grep -n 'condition never satisfied' -- test/` → 0 lines;
  `git grep -nE '^[[:space:]]*sleep([[:space:](]|$)' -- test/ | cut -d: -f1 | sort | uniq -c`
  → exactly the 18-line survivor map;
  `git grep -nE 'deadline = (Process\.clock_gettime|monotonic)' -- test/ | cut -d: -f1 | sort | uniq -c`
  → exactly the 5-line survivor map.
- The frozen bar: full suite 1650 runs / 0F / 0E / exactly 5 skips (membership
  frozen — no deletions, renames, or new pins; runs stay EXACTLY 1650).


### Objective

Eliminate the timing-wall family from the tart suite under the owner law
(2026-11-21): **synchronization by wall-clock budget is a defect class**. Every
`wait_until` / `wait_until_bounded` / file-local wall-helper / statement-sleep site
in `test/` is classified and dispositioned; the synchronization walls hiding an
observable event become deterministic seams (event broadcast + wait, blocking
primitives, structural quiescence); genuine timing letters are declared and made
load-tolerant; the two live flakes get root-cause fixes (a wider budget is NOT a
fix). Production code changes are **additive observability seams only** — no
behavior change, each enumerated below, each reversible.

### The classification vocabulary (frozen; the Builder Report uses these letters)

- **A — lib-seam conversion**: the wall waits on state mutated by lib code → the
  object gains the **state-signal seam** (below) and the test waits on the event.
- **B — test-owned-gate conversion**: the wall waits on state a test double /
  support server / test-local callback array owns → the double gains a **Gate**
  pinged at its mutation points; zero lib change.
- **C — blocking-primitive conversion**: the wall waits on an external process or
  handshake → a blocking primitive replaces it: `Process.detach(pid).join` /
  blocking `waitpid` for reap/exit; a pipe/fifo the child writes for
  "it started"; the parent-side `Process.setpgid(pid, pid)` (double-setpgid
  idiom, rescue `Errno::EACCES`/`ESRCH`) for every `# let it exec` site; a
  blocking thread `join` after the terminal event for join-waits.
- **D — structural-quiescence conversion**: a grace sleep proves a NON-event
  ("let N ticks run", "no second POST", "nothing may ever connect", "no valve
  reply") → make the non-event by construction: stop+join the producing thread /
  channel / tick task, or await the producer's idle state (queue empty ∧ no due),
  THEN assert.
- **E — declared timing letter (kept)**: the elapsed window IS the subject
  (real overlap durations, debounce/timeout windows being pinned, live-leg
  watchdog caps, TERM→KILL grace ladders, drip pacing). Declared per site with
  rationale; assertions must be load-tolerant (bounds/≥, never tight equalities).
- **F — workload/payload (kept)**: sleeps that are DATA — child-command payloads
  (`sleep 6/30/60/90/300`), tool implementations under test (SleepTool, the echo
  server's sleep tool), server-paced fixture delays.
- **G — harness-pacing letter (kept)**: a double/runner's own pacing model
  (ScriptedSession's `poll_timeout`, the signal-hygiene session doubles' poll
  model, the parallel runner's worker-watchdog poll, the render-perf probe's
  loader thread).
- **M — elapsed measurement (untouched)**: `CLOCK_MONOTONIC` reads that measure,
  not wait.

### The deterministic-wait design (frozen shapes)

**The state-signal seam (the one lib pattern, uniform vocabulary across all six
lib files below):**

- additive `@state_cv` (ConditionVariable) + `@state_version` (Integer), created
  lazily under the object's EXISTING guard mutex;
- `signal_state_change` (private): called INSIDE the existing
  `@mutex.synchronize` block, at the tail of every mutation funnel the tests
  observe — bump `@state_version`, then `@state_cv.broadcast` (broadcast-under-
  the-lock is what makes a missed wakeup impossible);
- `state_version` (public reader, under the lock);
- `wait_state_change(from_version, belt:)` (public waiter, test-only): under the
  lock, `@state_cv.wait(@mutex, belt)` until `@state_version > from_version`;
  returns the new version, or nil if the belt expired with no change. Production
  code never calls the waiter; production behavior is byte-unchanged (a broadcast
  with no waiters is a no-op). Deleting the three methods + the broadcast calls
  restores base behavior — reversibility is part of the contract.

**The test helper (replaces `wait_until` entirely; lives in
`test/test_helper.rb`):**

- `Tart::Test#await(subject, what, belt: Tart::Test::WEDGE_BELT_S) { predicate }`
  — version-loop wait: read `subject.state_version`, evaluate the predicate
  OUTSIDE the object lock (public readers take it; MRI Mutexes are non-reentrant),
  on false `wait_state_change(version, belt:)`, re-evaluate, repeat. Belt expiry
  raises a loud `Minitest::Assertion` naming `what` ("event never arrived: …").
  **The belt is a wedge guard, never a synchronization mechanism** — a passing
  test never depends on it. `WEDGE_BELT_S = 60` default; real-child families
  (subagents_e2e, architect_loop live fire) pass `belt: 300` (a cold
  `bundle exec` child boot measured ~40 s in I82 — the belt must clear the worst
  legitimate arrival under contention, or it re-imports the load-flake class).
  The belt is implemented via `ConditionVariable#wait(mutex, belt)` — the helper
  introduces NO new `deadline = …` clock lines (the census must stay clean).
- `Tart::Test::Gate` — the same version+cv mechanics for test-owned observables:
  `#ping` (producer side, called from the double's mutation points), `#await(what,
  belt: …) { predicate }` (consumer side). The helper identifier vocabulary must
  NOT contain the substring `wait_until` (the census greps it).

**Conversions of producer-side test actors** (the "answerer threads" in
intercom/supervisor_ask/wake_wiring that poll directories to answer requests):
the actor waits on the channel's state-signal seam (class A) or a Gate pinged by
the writer it can see — never a `deadline + sleep` loop.

### The lib seam inventory (ADDITIVE-ONLY; each enumerated + reversible; the
### complete list of production changes)

| # | file | seam seat (mutation funnels that must signal) |
|---|---|---|
| L1 | `lib/tart/render/chat.rb` | the surface `@mutex` funnels: `on_agent_event`, `on_event` (incl. the resize/mouse arms), the editor-input/suggestions path, menu/picker open-close-select, `merge_listing` (the launcher flake's merge), the interrupt-belt arm/fire path, the user-bash stream lifecycle |
| L2 | `lib/tart/core/loop.rb` | the kernel: draw/stat accounting, tick/every fires, `stop!`/`request_stop`, poller lifecycle |
| L3 | `lib/tart/subagents/manager.rb` | run-record lifecycle under `@mutex`: spawn/append, state flips (running→completed/stopped), the watcher's reap/notify points, registry changes |
| L4 | `lib/tart/subagents/supervisor.rb` | the channel: pending add/remove/discover, foreground_attention set/clear, reply-file writes, request consumption, the poller's terminal sweep, attempts |
| L5 | `lib/tart/session_sink.rb` | the flusher: queue push/pop, due-window arm/reset, POST completion — plus an additive public quiescence reader (queue-empty ∧ no-due) the D-family predicates use; the builder enumerates the exact reader name(s) |
| L6 | `lib/tart/tui.rb` | `TUI::SignalGuard`: `pending_exit_code` record |

Constraints on the seams: no new threads; no lock held longer (broadcast under the
existing lock, never a wait in production code); no signature changes; no I/O; the
exact signal call sites are enumerated in the Builder Report (itemize-and-defend);
`lib/tart/hooks.rb`, `lib/tart/models/listing.rb`, `bin/tart`, and everything under
`lib/tart/tools|schemas|agent` are NOT in the seam set (predicates convert to the
six seamed surfaces instead).

### The per-file contract (base → end state; the census table is binding)

End-state census literals (the gate re-runs the exact probes):

- **C1** (`git grep -n 'wait_until' -- test/`): **0 lines** — both helper defs and
  every call site are gone; the strings `work condition never satisfied` and
  `condition never satisfied` appear NOWHERE in `test/`.
- **C2** (statement sleeps): **exactly 18 lines**, per file:
  `agent_loop_test 1, grep_deadline_test 1, loop_test 1, mcp_test 1,
  signal_hygiene_test 1, subagents_e2e_test 1, support/mcp_echo_server 1,
  support/mock_ingest_server 1, support/mock_llm_server 1,
  support/parallel_runner 1, support/signal_hygiene_harness 7, test_helper 1`.
- **C3** (`deadline = Process.clock_gettime|monotonic`): **exactly 5 lines**:
  `subagents_e2e_test 1` (the PARENT_DEADLINE watchdog), `support/parallel_runner 1`
  (the worker-liveness watchdog), `support/signal_hygiene_harness 3` (boot-pid,
  screen-stability, mid-tool pgrep caps).

Per-file dispositions (letters per the vocabulary; every base site maps to one):

| file | base W1/W2/W3/S | disposition (end state) |
|---|---|---|
| chat_test | 47/0/0/0 | all 47 → A (Chat surface) or B (ScriptedSession.drawn, server captures); the string-payload sleeps are F-data, untouched |
| supervisor_ask_delivery | 23/0/1/6 | waits → A (channel/manager) + B (captures, kernel double); `POLL_INTERVAL*3` non-events → D (stop+join the channel, then refute); `# let it exec` → C (setpgid); the settle helper → A |
| interrupt_delivery_belt | 23/0/0/0 | → A (chat surface, `kernel.stop_requested?` via L2) + B (captures, session.drawn, commands double); the elapsed measurements are M, untouched |
| loop_test | 16/0/1/5 | boot-frame/draw waits → B (ScriptedSession gate) + A (stats via L2); tick-fire arrivals → A; the cancel-quiet proofs → D (`task.stop` + join the tick task, then assert no further fires); `sleep 1.2` work duration → **E kept**; the stopper-thread delay → A (await the running observable, then `stop!`); the file's private `wait_until` def deleted |
| agent_loop | 13/0/1/2 | → A/B; `join_run` wall → the run's terminal event then a blocking join; SleepTool's `sleep 0.5` → **F kept** (the overlap is the subject) |
| subagents_e2e | 0/12/2/2 | bounded waits → A (manager run-state, channel sweeps) + C (pid/reap via the manager's reap event / blocking waits); the PARENT_DEADLINE watchdog → **E kept** (C3 survivor); the TERM→KILL 2 s grace → **E kept** (C2 survivor); `wait_until_bounded` def deleted |
| architect_loop | 0/9/4/4 | → A (manager run-state via L3) + B (captures) + C (child reap/join; belt: 300 for live-fire registrations); all three wall helpers deleted |
| subagents_test | 4/0/2/1 | `ps -p`/stat walls → A (the manager's reap event) + C; the settle wall → A |
| session_succession | 4/0/1/4 | waits → A; `POLL_INTERVAL*4` grace → D; `# let it exec` → C; **+ THE TEARDOWN FIX**: `Subagents.current_manager = nil` as the FIRST line of `teardown` (the owner-routed one-liner, the subagents_test.rb idiom) |
| signal_hygiene | 3/0/0/1 | `guard.pending_exit_code` → A (L6); `session.polling?` (double) → B; the LingeringSession poll model → **G kept** (C2 survivor) |
| mcp | 3/0/0/1 | `chunks` reader → B (a Gate pinged by the reader thread); `transport.pid`/child-alive → C (blocking reap); the env-dump child's bare `sleep` → **F kept** (C2 survivor — payload inside the child script) |
| render/render_perf | 2/0/0/0 | → A (stats via L2) + B (drawn) |
| models_listing | 2/0/0/0 | → B (server request gate) + A (the menu merge via L1) |
| launcher_smoke | 2/0/0/0 | **THE FLAKE FIX (F1)**: `server.request_count == 1` → B (MockLLMServer gate); the merge predicate → A (the L1 broadcast at `merge_listing`) — the 5 s walls die; the test's property set is unchanged |
| subagents_wake_wiring | 1/0/4/4 | producer threads → B/A; the settle + kernel-stop walls → A + blocking join; all four sleeps die |
| subagents_session_ownership | 1/0/2/3 | → A + C (setpgid; blocking reap) |
| subagents_health | 1/0/3/4 | `wait_pid_gone` → the manager's reap event (A) / blocking wait (C); `# let it exec` → C; the settle walls → A |
| subagent_box | 1/0/0/0 | → A (L4 channel pending) |
| herdr | 1/0/0/0 | → B (the lines array's Gate) |
| bash_tool | 1/0/2/4 | `# let the command start` ×2 → C (a pipe the child's first output byte opens — `out:` redirection + blocking read); the pid/state walls → C (blocking reap) |
| subagents_intercom | 0/0/12/15 | the answerer/producer loops → A-fed actors (the channel's seam) or B; the `POLL_INTERVAL*3` once-only surface proof → D; every wall and sleep dies |
| subagents_profiles | 0/0/1/1 | the run-settle wall + its sleep → A (L3) |
| session_sink | 0/0/1/6 | `wait_posts` (support) → B; the debounce non-event → D (L5 idle: queue-empty ∧ no-due, then assert ONE POST); the boot-inert ×3 → D (the child is reaped — `boot_and_capture` already holds the exit status — plus the ingest server's in-flight gate, then assert zero); the straggler sleep → D (server-side in-flight gate) |
| kernel_carryin | 0/0/0/2 | the run-block yield → A (the loop's post-boot observable) or an `Async`-level deterministic yield; the stopper delay → A |
| tui | 0/0/0/1 | the drain poll → B (a Gate pinged by the drain callback) |
| test_helper | 1/0/1/2 | `wait_until` DELETED (replaced by `await`/Gate); ScriptedSession gains draw/scrollback gates (B); `poll_event`'s `sleep(@poll_timeout)` → **G kept** (C2 survivor — the double's pacing contract) |
| support/signal_hygiene_harness | 0/0/4/8 | the mock-request wait → B (the mock's gate); the boot-pid / screen-stability / mid-tool pgrep caps → **E kept** (3 C3 survivors + their pacing sleeps — live-leg watchdogs over real tmux children); the drip window, exit-file watch, GRACE → **E kept** (7 C2 survivors) |
| support/mock_ingest_server | 0/0/1/2 | `wait_posts` → B (Gate on the post/connection counters); `@delay` → **F kept** (C2 survivor — the scripted failure delay) |
| support/mock_llm_server | 0/0/0/1 | ADDITIVE gate on `requests`/`request_count` only (the rig shares this file — no signature/behavior change); `spec_pause` → **E kept** (C2 survivor — the raced pacing) |
| support/mcp_echo_server | 0/0/0/1 | **F kept** untouched (the sleep TOOL is the subject; C2 survivor) |
| support/parallel_runner | 0/0/1/1 | **out of family — untouched** (I84's frozen runner infra; its worker-watchdog poll and reap sleep are G; both survivors) |
| support/render_perf_probe | 0/0/0/1 | **G kept — untouched** (the probe's own loader pacing; C2 survivor) |

### The two flake fixes (root-cause, not budget)

- **F1** (launcher listing): both waits become event waits (B + A above). The
  load-sensitivity dies because no budget races the arrival: the waiter wakes on
  the merge broadcast whenever it lands. A wider budget would NOT be a fix (law).
- **F2** (D9 order-flake): the teardown one-liner (above). The deterministic
  proof: the two-file rake-loader replay at seed 41358 reads 2E-async at base and
  green at delivered.

### Boundaries

**May touch (the complete frozen touch set — 35 paths):** the six lib seam files
(L1–L6), `test/test_helper.rb`, the 25 test files with walls/sleeps listed in the
contract table, and `test/support/{mock_llm_server,mock_ingest_server,
signal_hygiene_harness}.rb`. Nothing else — no CHANGELOG (the seams are inert
without a waiter; no user-visible behavior), no new pins (suite membership is
frozen: runs stay exactly 1650, skips exactly 5), no test deletions or renames
(same names, same asserted properties — the I82 conversion law).

**Must-not-touch:** frozen I43/I94/I97 surfaces (`lib/tart/schemas.rb`,
`lib/tart/schemas/tools.rb`, `lib/tart/tools/safe_execute.rb`,
`lib/tart/tools/edit.rb`) and the I102 port files (`lib/tart/tools/read.rb`,
`lib/tart/tools/support/mime.rb`, `lib/tart/tools/grep.rb`) — byte-held (sha
table in the gates); `bin/tart`, `lib/tart/hooks.rb`, `lib/tart/models/listing.rb`,
`lib/tart/agent/**`, `test/support/parallel_runner.rb`,
`test/support/render_perf_probe.rb`, `test/support/mcp_echo_server.rb`,
`gems/**` — untouched; no new runtime deps; no production behavior change (the
seams are broadcast-only); no new threads in lib; MockLLMServer changes
additive-only (the rig shares it); builders never commit or stage.

**Out of scope:** the rig battery itself (`gems/tui-split-rig` — its own probes
may keep their pacing; only the SHARED mock server changes, additively); the
I84 parallel runner; gate economy (ENTRY 3); any fixture/golden byte changes
(wire/session pins byte-held).

### Verification tooling (exact commands; all pre-verified this session)

- House suite (PATH contract): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -)` then `env -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test` (cwd a tart
  checkout). Standalone: same prefix + `bundle exec ruby -Itest test/<file>.rb`
  — NEVER with `-W0` (it kills `warn`-based assertions, measured).
- Multi-file legs: `… bundle exec ruby -Itest -rrake/rake_test_loader <files>
  --seed=N` (positional args are FILTERS otherwise — measured).
- Census probes: C1/C2/C3 as defined in Grounds (git-grep forms in the gates).
- The D9 replay: `… bundle exec ruby -Itest -rrake/rake_test_loader
  test/session_succession_test.rb test/models_listing_test.rb --seed=41358`
  (base: 21 runs / 2E async; delivered: green).
- Wire battery + session-golden: the carried I102 gate bodies (literals
  re-measured at base this session: BODY `25b2d9e9…`, TOOLS `af3bf2d7…`).

### Output format (the Builder Report carries)

1. The **full per-site conversion table**: every base census site (file:line at
   base) → class letter → the seam/primitive used — one row per site, no
   summarizing away; silent non-conversion is a defect.
2. The seam enumeration: per lib file, the exact `signal_state_change` call
   sites (method + line), the additive readers, and the one-line reversibility
   note.
3. The measurements: cold suite (runs/F/E/S + wall), the census probes' delivered
   output, the D9 replay both arms, the load-probe legs, the wire/session pins.
4. PHASE 0 disagreements + STATUS line.

### Lane plan

ONE lane, `core`, repo **tart**, effort LARGE (≈250 classified sites across 35
files — the mechanical conversions dominate; the seam work is six small additive
patches). The lane embeds ONLY this lane's spec section (I26); the driver
dispatches with the standard guard injection.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/core/loop.rb
    - lib/tart/render/chat.rb
    - lib/tart/session_sink.rb
    - lib/tart/subagents/manager.rb
    - lib/tart/subagents/supervisor.rb
    - lib/tart/tui.rb
    - test/test_helper.rb
    - test/agent_loop_test.rb
    - test/architect_loop_test.rb
    - test/bash_tool_test.rb
    - test/chat_test.rb
    - test/herdr_test.rb
    - test/interrupt_delivery_belt_test.rb
    - test/kernel_carryin_test.rb
    - test/launcher_smoke_test.rb
    - test/loop_test.rb
    - test/mcp_test.rb
    - test/models_listing_test.rb
    - test/render/render_perf_test.rb
    - test/session_sink_test.rb
    - test/session_succession_test.rb
    - test/signal_hygiene_test.rb
    - test/subagent_box_test.rb
    - test/subagents_e2e_test.rb
    - test/subagents_health_test.rb
    - test/subagents_intercom_test.rb
    - test/subagents_profiles_test.rb
    - test/subagents_session_ownership_test.rb
    - test/subagents_test.rb
    - test/subagents_wake_wiring_test.rb
    - test/supervisor_ask_delivery_test.rb
    - test/tui_test.rb
    - test/support/mock_ingest_server.rb
    - test/support/mock_llm_server.rb
    - test/support/signal_hygiene_harness.rb
```

**Builder Report** (write it to `build/I103-test-determinism-core/report.md`; raw
evidence only): (1) the COMPLETE per-site conversion table — every base census
site (file:line at base) → class letter → seam/primitive used, one row per site
(170 C1 lines / 83 C2 lines / 44 C3 lines reconcile); (2) the seam enumeration —
per lib file, every `signal_state_change` call site (method + line), the additive
readers, the reversibility note; (3) the measurements — cold suite (runs/F/E/S +
wall), the census probes' delivered output, the D9 replay at seed 41358 on your
tree, the load-probe family legs, the wire/session-golden output; (4) PHASE 0
disagreements + a STATUS line (`COMPLETE` / `COMPLETE_WITH_CONCERNS` / `BLOCKED`).

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I103-test-determinism-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence test-determinism --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section test-determinism verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify test-determinism`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
