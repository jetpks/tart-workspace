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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section test-determinism specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision test-determinism`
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
