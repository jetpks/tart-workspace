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
`architect rehearse test-determinism` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze test-determinism` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse test-determinism` — before the freeze, while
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
subsection per lane. A copy is written to build/I103-test-determinism-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section test-determinism prompt --append --lane <lane> --from build/I103-test-determinism-<lane>/prompt.md`. -->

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
