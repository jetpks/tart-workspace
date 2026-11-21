# I104: gate-velocity

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I104 grounds — gate-velocity

## The law being implemented

Owner ruling 2026-11-21 (plan `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
rev7 `3af1504`, ENTRY 3): **gate economy is a first-class concern — rethink the
testing/gate strategy by measurement, not preference.** Measured at I102: one
iteration ≈ 5–6 full serial suite legs (rehearsal absent+delivered, judge
absent+delivered, post-integrate) × ~260–290 s ≈ **22–29 min of serialized suite
wall**, before pins/defects/wire/session arms and human latency. Success bar
(plan, binding): **per-iteration gate wall ≥ 2× reduction with zero coverage
loss** (same tests, same adjudication laws, D9 unchanged). Gate shape (binding,
rev7): the one-known-retry law for the LauncherSmokeTest class rides this
entry's suite-measurement gates as BELT until lever (e) kills it, then it is
dead letter.

## Base state (verified this session)

- Space `20261009-pi-port`; `repos/tart` on the standing owner PR branch
  `project/schema-seam-parity` at tip **`29a0e01`** = the I103 integration merge
  (`d5f062b` lane core merged onto `d566312` = base `3e3b8a2` + I102 squash
  `72e7209`) — exactly the plan's standing base-state; ENTRY 3 specs on I103's
  landing tip per the plan + the I103 digest. Porcelain empty at spec time
  (the standing untracked `t*` scratch exempt). NO PUSH, ever.
- I103's deliverable is IN this base: `wait_until` = 0 lines in `test/`, the
  `await`/`Gate` helper vocabulary (`test/test_helper.rb`, WEDGE_BELT_S 60 /
  CHILD_BELT_S 300), the six-file state-signal seam in lib. ENTRY 2 was ENTRY 3's
  declared precondition (parallel workers reorder and load exactly what timing
  walls could not survive — now converted).
- Gate-runner mechanics (space-architect 9.9.3): per-gate hard timeout
  `DEFAULT_GATE_TIMEOUT = 900` s (`lib/space_architect/architect_project.rb:46`);
  a gate may declare an explicit positive `timeout:` (docs/reference/gates-and-lanes.md:47).
  Lane worktrees materialize at `<space>/build/<id>-<lane>/wt`
  (architect_project.rb:635).

## Spec-time measurements (ALL this session, at base `29a0e01`, under load —
## load average 3.4–4.6 the whole session; every number below is an
## under-load measurement, labeled as such)

- **Serial suite, scrubbed seat** (house PATH contract + the `TART_*` namespace
  scrubbed): **1650 runs / 11927 assertions / 0F / 0E / exactly 5 skips / ec=0,
  wall 253 s** (`/tmp/t104/serial-1.log`). Assertions are never pinned; runs/F/E/S are.
- **Parallel suite** (`bundle exec rake test:par`, default 8 workers, same
  prefix), three consecutive cold runs: walls **46.0 / 45.5 / 46.2 s**; every run
  `PARALLEL_OK runs=1650 failures=0 errors=0 skips=5 workers=8` with
  `COVERAGE_OK runs=1650 enum=1650`; assertions 11918/11912/11927 (the standing
  dynamic-counter spread; serial read 11927 the same session). **5.5× wall
  reduction, runs/skips byte-identical to serial.**
- **The env leak, reproduced cold at base (lever e's reproduction condition —
  run FROM a TART-env-laden context):** with the driver seat's exact key set
  (`TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high
  TART_SESSION_FILE=… TART_SESSION_ID=…`):
  - single file `test/launcher_smoke_test.rb`: **ec=1 in 64 s — exactly
    `Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` /
    `event never arrived: the listing fetch to arrive (belt 60s expired)`**
    (13 runs / 1F);
  - `TART_PROVIDER=zai` ALONE: instant `Dry::Struct::Error` at
    `lib/tart/models.rb:287 resolve_boot_model` (ModelRef nil :id) — 0 s;
  - **full PARALLEL suite laden: `PARALLEL_FAIL runs=1650 failures=1 errors=0
    skips=5` in 89 s** — the ONE failure is exactly the launcher listing test
    (belt 60 s; the failing worker dominates the wall), attributed
    `failing worker=6 log=…/worker-6.log`, and `COVERAGE_OK runs=1650 enum=1650`
    still prints — the runner's merge/coverage laws hold under failure. **Blast
    radius at suite scope = exactly that one test** (the whole namespace ambient;
    the finding's evidence chain holds at this tip).
  - From a CLEAN seat (12 `TART_*` keys scrubbed) the same suite is green —
    the class is seat-class, exactly as the finding ruled.
- **The D9 order-flake class is cold-proven DEAD at this base:** the I103
  two-file rake-loader replay (`ruby -Itest -rrake/rake_test_loader
  test/session_succession_test.rb test/models_listing_test.rb --seed=41358`)
  reads **21 runs / 0F / 0E** at `29a0e01` (I103's teardown fix is in base).
  Per the plan's operational note 1, this is OUR cold proof — I104's gates drop
  the D9 retry arm on it, not on the I103 verdict's say-so.
- **The wire battery at base, and a NEW spec-time finding (the s1 seat-leak
  mechanism, one level deeper than the finding's):** the carried I103
  `wire-golden` gate body reds at base with `rig ec=1` — the s1 parity diff
  carries `+[Extensions] + herdr-agent-state` (+ 6 unknown-candidates total),
  the exact red the I103 verdict flagged owner-backlog ("MOTD `[Extensions]`
  tier env-sensitivity — restage or pin before the next wire-bearing freeze").
  **Mechanism (measured): the standing tmux SERVER's global environment leaks
  into every rig pane.** `tmux show-environment -g` on this machine's live
  server carries `HERDR_ENV=1`, `HERDR_SOCKET_PATH`, `HERDR_PANE_ID`,
  `TART_MODEL=glm-5.3`, … (the owner's herdr console seat, server pid 5734);
  the rig's runner starts panes with `tmux new-session`
  (`gems/tui-split-rig/lib/tui_split_rig/runner.rb:153`) which inherits the
  SERVER's env, not the gate runner's; the tart child then boots with
  `Herdr.enabled?(ENV)` true (`bin/tart:437`) and prints the MOTD
  `[Extensions]` tier pi never prints. This explains the I103 rehearsal-green →
  judge-red drift (a server restart under the herdr seat between 12:23Z and
  judge time) and makes the rig gate itself seat-dependent — the same defect
  class as lever (e), through tmux. **Fix measured, gate-side only (zero rig
  change): prefix the rig invocation with `TMUX_TMPDIR=<mktemp dir>`** — the
  rig's tmux clients then use a PRIVATE socket → a fresh server booted from the
  gate's own env → measured: **rig ec=0**, classes reduce to the rig's own
  known tolerated pair `{parity-run-path: 2, footer-provider-prefix: 2}`
  (zero unknown-candidates), and the wire literals read EXACT:
  **BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  NBODY 1, TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`**
  — byte-held at base from ANY seat.
- Standalone family literals at base (clean seat): launcher_smoke **13/62**,
  models_listing 11/19 (I103 digest, unchanged tree surface).

## The I84 runner at the current base (lever a's subject)

- The landed task is **`rake test:par`** (`Rakefile:53-60`, ADDITIVE per I84
  Law 2 — the plan's grounds line names `tart:parallel`; the LANDED frozen name
  is `test:par`; this spec cites the tree). `test/support/parallel_runner.rb`
  (stdlib-only): one load-only enumeration pass, deterministic round-robin
  sharding over the sorted `Klass#method` list, per-worker
  `--name /…/ --seed N` minitest processes, merge law (`PARALLEL_OK/PARALLEL_FAIL`
  + per-worker attribution + `failing worker=N log=…`), coverage audit
  (`COVERAGE_OK runs=<n> enum=<n>`), `TART_TEST_JOBS` override (default 8,
  1..32), INT/TERM kills workers first. `rake test` stays canonical.
- The suite grew under it: 66 files / 1474 tests at I84 base `f07c25f` → the
  current canonical set (the Rakefile FileList glob over BOTH trees) enumerates
  **1650 tests**; worker file lists read 73–77 files per worker. New/changed
  test files since `f07c25f`: 14 new `*_test.rb` (architect_loop,
  edit_integrity, grep_deadline, interrupt_delivery_belt, mime_guard,
  null_compaction, parallel_runner, safe_execute_binding, schema_seam,
  session_succession, subagents_session_ownership, subagents_wake_wiring,
  supervisor_ask_delivery, mock_llm_match) + fixtures + support additions —
  ALL inside the I84-audited surface classes (see the re-audit below).
- **Interference re-audit at the current base (spec-time greps; the builder
  re-proves each in its own tree — Builder Report duty):**
  - fixed ports/sockets: NONE — mock servers bind ephemeral
    (`mock_llm_server.rb:73`, `mock_ingest_server.rb:33` port 0;
    `herdr_test.rb:18-19` binds a mktmpdir-scoped `UNIXServer`);
  - tmux: no `*_test.rb` creates tmux sessions (the word appears only in
    comments/fixture parsers, e.g. `subagent_box_test.rb:12`);
  - real-home writes: `Dir.home` appears read-only (display-path assertions);
  - ENV mutation: in-test `TART_*`/`PI_*` writes follow the save/restore
    discipline (`agent_loop_test.rb:1054-1069`, `bash_tool_test.rb:310` family);
    `e2e_session_test.rb:195` reads `TART_E2E_SPACE` (a deliberate ambient
    harness gate) — the scrub design exempts it;
  - spawned real children (`bin/tart -p`, subagents e2e) use explicit env
    hashes / `unsetenv_others: true` (the I73 discipline) — parallel-safe per
    the I84 audit, unchanged since;
  - the I103 conversions (await/`Gate`, belt guards) are in-process
    per-worker — worker isolation covers them; the measured 3× parallel green
    + the laden-parallel failure attribution are the existence proofs at THIS
    base.

## The standing record this entry consumes

- **The finding** (`notes/finding-20261121T2330Z-tart-env-leak-launcher-tests.md`):
  the deterministic launcher failure is an ambient `TART_*` env leak from the
  driver seat (I41 env loadout beats the staged models.json in test-booted
  TUIs; scrubbed delegate children pass — why judges/builders ran green while
  the driver red). Fix direction (owner's law class): test_helper's TUI boot
  scrubs/pins the namespace the way HOME is already pinned; tests measure the
  thing under test, not the ambient session; gates run green from ANY seat —
  the driver becomes a first-class gate runner (`notes/process-20261121T2210Z-driver-autonomy-rules.md`).
- **I103's seams are the toolbox**: the `await`/`Gate` vocabulary (no wall
  waits to reorder under parallel workers), the load-probe gate shape
  (synthetic-load legs — superseded here by the parallel legs themselves: a
  `rake test:par` run IS the suite under 8-way self-contention, measured green
  3× at base), and the retry-law composition record (D5) whose D9 half is now
  cold-dead at base (above).
- **D9's retry economics + the I102 gate transcripts** (`build/gate/
  I102-kb-upstream-port-20261120T22*.md`: arm-by-arm walls, both invocations;
  the suite leg's 4-attempt belt arithmetic; `timeout: 1800` for a 4-attempt
  serial suite) — the measured basis of the plan's 22–29 min figure and of
  this spec's per-arm budgets.
- House gate conventions carried (I88–I103 digests): /bin/sh no `set -e`;
  sentinel echo + stdout_match; NEVER nohup; mktemp-only scratch (era `t104*`,
  repo-cwd scratch covered by the standing `^t[0-9]` untracked exemption);
  two-arm `"<ID>_OK arm=absent|delivered"`; shas diff-checked never re-typed;
  no `case` inside `$( )`; heredocs at cmd-indent; never `-W0`; multi-file
  legs need `-rrake/rake_test_loader`; small run-count greps anchored
  `^ *N runs, `; assertions never pinned; lane-branch scope globs
  SUFFIX-TOLERANT; the Gemfile.lock self-heal class adjudicated the
  I96–I103 way (restore base bytes, never commit).

## Open questions (for the judge)

1. **OQ1** — ratify the scrub's seat and shape: a REQUIRE-TIME (load-time)
   scrub in `test/test_helper.rb` — not a per-test `setup` hook (minitest
   subclass setups shadow base-class setups unless they call `super`, and many
   suite files define their own; a load-time scrub covers serial AND each
   parallel worker by construction) — with the exempt harness keys
   `TART_TEST_JOBS` / `TART_E2E_SPACE`.
2. **OQ2** — ratify the absent-arm cache law (lever b): the key components,
   the per-tree default (`$PWD/t104cache`) + the `T104_CACHE` driver override,
   the salt discipline, delivered-arms-never-cached, cross-iteration forbidden.
3. **OQ3** — ratify the conditional single-lane post-integrate law (lever c).
4. **OQ4** — ratify the parallel-first standing gate law (lever a): new
   suite-measurement gates default to the scrubbed parallel path; the serial
   `rake test` literal stays canonical wherever a frozen golden pins it or
   where serial order is the subject.
5. **OQ5** — ratify the `TMUX_TMPDIR` private-server prefix on the wire gate
   (gate-body env hygiene only; the rig battery itself untouched per the plan
   constraint) as the standing form for every future rig-bearing gate on this
   machine.

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section gate-velocity specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision gate-velocity`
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
`architect rehearse gate-velocity` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze gate-velocity` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse gate-velocity` — before the freeze, while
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
subsection per lane. A copy is written to build/I104-gate-velocity-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section gate-velocity prompt --append --lane <lane> --from build/I104-gate-velocity-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I104-gate-velocity-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence gate-velocity --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section gate-velocity verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify gate-velocity`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
