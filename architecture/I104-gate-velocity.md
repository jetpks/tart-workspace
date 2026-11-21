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

# I104 specification — gate-velocity

## Objective

Cut per-iteration gate wall ≥ 2× with zero coverage loss, by measurement: promote
I84's parallel runner to the first-class suite-measurement path (lever a), freeze
the absent-arm transcript-cache law (b) and the conditional single-lane
post-integrate law (c), declare per-arm wall budgets from cold measurement (d),
and kill the driver-env leak class root-and-branch (e) so every gate leg is green
from ANY seat — the driver included. Same tests, same adjudication laws, D9
unchanged (its retry arm is cold-dead at base; dropped on this spec's own
measurement, per the plan's operational note 1).

## The repo deliverable — the seat scrub (lever e; the ONLY production-tree change)

TWO paths, both test-side, zero `lib/` change:

1. **`test/test_helper.rb`** — the ambient `TART_*` namespace scrub, require-time
   (load-time), the `Tart::Test` module gains:
   - `SEAT_SCRUB_EXEMPT = %w[TART_TEST_JOBS TART_E2E_SPACE].freeze` — the harness
     keys (the runner's jobs override; the e2e live-space gate) survive;
   - `Tart::Test.scrub_seat_env!` — idempotent class method: snapshot
     (`SEAT_TART_ENV`, a frozen `{String => String}` of the pre-scrub values)
     then `ENV.delete` every present key matching `\ATART_/` not in the exempt
     list; returns the snapshot;
   - `Tart::Test.restore_seat_env!` — restores the snapshot (the documented
     restore discipline; the suite never NEEDS it — test processes are
     disposable — but the pair is the reversible form the pins prove);
   - ONE call `Tart::Test.scrub_seat_env!` at file scope in test_helper,
     executed at require time — every test process (serial AND every parallel
     worker) boots hermetic regardless of seat. Rationale (frozen): minitest
     subclass `setup`s shadow base-class ones (many suite files define their
     own without `super`), so a base-class setup hook would silently miss them;
     require-time covers all.
   - The staged fixture wins by construction afterward: ambient `TART_PROVIDER`
     / `TART_MODEL` / `TART_API_BASE` / `TART_SESSION_*` no longer shape
     in-process boots (`Models.resolve_boot_model`, `Settings.resolve_setting`
     read the scrubbed ENV). The launcher listing test is green from ANY seat
     with ZERO edits to it.
2. **`test/env_hermeticity_test.rb`** (NEW) — class `Tart::EnvHermeticityTest
   < Tart::Test`, EXACTLY 4 pins (suite membership 1650 → 1654):
   - `test_scrub_removes_the_ambient_tart_namespace` — set representative keys
     (`TART_PROVIDER`, `TART_MODEL`, `TART_SESSION_FILE`, `TART_API_BASE`),
     re-invoke `scrub_seat_env!`, assert all gone;
   - `test_scrub_preserves_the_harness_keys` — `TART_TEST_JOBS` +
     `TART_E2E_SPACE` survive a scrub;
   - `test_scrub_snapshots_and_restores` — the `SEAT_TART_ENV` snapshot +
     `restore_seat_env!` round-trip;
   - `test_boot_resolution_uses_the_staged_catalog_under_a_laden_seat` — the
     mechanism pin: laden keys set, scrub re-invoked, then
     `Models.resolve_boot_model` over a staged mktmpdir catalog resolves the
     STAGED default (the Dry::Struct::Error shape at an unscrubbed seat is the
     recorded base defect).

No CHANGELOG entry (test-only, no user-visible behavior). No new pins beyond
these 4 (membership growth is exactly +4, declared).

## The gate-economy laws (levers a/b/c/d — spec-side, frozen; the digest carries
## them to every future spec)

**(a) Parallel-first suite measurement.** Every NEW suite-measurement gate leg
defaults to the parallel path under the measurement prefix (PATH contract + the
`TART_*` seat scrub — the seat is never the subject; the laden seat is the
subject ONLY in a dedicated seat-independence gate). The serial `rake test`
literal stays canonical wherever a frozen golden pins it, and wherever serial
class-order is itself the subject. Equivalence is REQUIRED at both arms of any
suite-bearing gate that adopts the parallel path: runs/F/E/skips identical to
the serial leg in the same invocation (asserted, not assumed), `COVERAGE_OK
runs=<enum> enum=<enum>` exact. The interference audit duty: any iteration that
adds test files or converts waits re-proves the I84 surface table (tmux names,
fixed ports/sockets, fixed paths, signals/traps, ENV mutation, herdr coupling,
staged homes, cross-worker load) at its own tree — enumerated in its Builder
Report; this iteration's own audit is in the Grounds + the Builder Report.

**(b) The absent-arm transcript cache.** An ABSENT-arm leg (a leg running at a
porcelain-clean tree whose HEAD equals the iteration's frozen base sha — the
tree is byte-identical by construction) MAY satisfy itself from a cached
transcript iff EVERY key component matches:
- base sha (`git rev-parse HEAD`) == the recorded one;
- tree digest (`git status --porcelain | shasum`) == the recorded one (empty
  tree ⇒ clean; any dirt — including the standing Gemfile.lock self-heal — is a
  MISS, the conservative direction);
- the leg's SALT (a literal frozen in the gate body naming the leg's
  command-contract, e.g. `t104-par-absent-v1`) == the recorded one. A body edit
  without a salt bump is a cache defect.
Store: the full transcript + the exit code + the key components. Surface: every
use prints `CACHE_HIT salt=… key=…` or `CACHE_MISS salt=… key=…` — reuse is
never silent and always auditable; the judge may invalidate by deleting the
cache dir or dirtying the tree. Scope: cache dir defaults to `$PWD/t104cache`
(repo-cwd-local: same-tree sessions share it — rehearsal ↔ judge base-tree
re-runs; covered by the standing `^t[0-9]` untracked exemption); the driver MAY
export `T104_CACHE=<shared dir>` to reuse across trees (judge-at-worktree ←
rehearsal-at-checkout). DELIVERED arms NEVER cache (the deliverable's own
evidence is always fresh). Cross-ITERATION reuse is forbidden (fresh base ⇒
fresh key ⇒ miss by construction). A miss is never a failure — it is a cold run
that stores.

**(c) Conditional single-lane post-integrate re-gate.** After a single-lane
integration, the post-integrate battery MAY be replaced by a tree-identity
proof when ALL hold: (i) exactly one lane; (ii) the integration branch's new
commit is the lane squash onto the SAME base sha the judge adjudicated
(`git merge-base --is-ancestor <base> <integrated-tip>`); (iii) a throwaway
worktree at the base sha with the judged diff applied (`git diff <base>
<lane-tip> | git apply`) is tree-identical to the integrated tip
(`git diff --exit-code <throwaway> <integrated-tip>` — empty); (iv) the proof
transcript + the judge's verdict are recorded in the Verdict. If multi-lane,
or the tree differs, or any proof leg fails — full cold re-gate (the standing
path; no judgment calls).

**(d) Per-arm wall budgets.** Every heavy gate declares an explicit `timeout:`
from cold measurement with margin. The measured table (under load, this
session, base `29a0e01`): serial full suite 253 s (budget ≤ 450); parallel full
suite 46.0/45.5/46.2 s (budget ≤ 150); laden parallel at base (the defect
shape) 89 s; launcher standalone ~8 s; rig s1 under the private tmux server
~5 s. The ≥ 2× arithmetic (frozen): baseline 5–6 serial legs × 260–290 s =
22–29 min suite wall per iteration; with (a)+(b)+(c): ONE serial leg per
battery (the equivalence leg) + parallel legs at ~46 s + absent HITs +
proof-only post-integrate ⇒ ~253 s + k·46 s (k ≈ 3–5) ≈ **6–8.5 min ≈ 3–4×
reduction** — the bar is met with margin, and per-battery totals are printed
by every gate (walls in transcripts).

## The gate battery's own shape (this iteration — the demonstration)

Seven gates, era `t104` (mktemp scratch `/tmp/t104*`; repo-cwd scratch
`t104cache*` under the standing exemption): `serial-parity` (the equivalence +
budget proof; its absent arm carries the cache idiom on BOTH legs — the 253 s
serial leg is the headline cache win), `suite-par` (the parallel suite leg —
absent arm shares serial-parity's parallel-leg salt ⇒ HIT within a battery),
`parallel-repeat` (3× determinism), `env-leak` (the seat-independence proof:
self-laden parallel suite; absent arm RUNS the defect shape and asserts it —
exactly 1 failure, exactly the launcher listing test, COVERAGE_OK intact;
delivered arm fully green), `helper-units` (the 4-pin file standalone —
DELIVERED-ONLY, declared-RED at base by absence), `wire-golden` (the carried
I103 literals + the `TMUX_TMPDIR` private-server prefix + private-server
teardown; BODY/NBODY/TOOLS/params-digest/`SESSION_GOLDEN_OK` byte-held from
any seat), `scope` (the 2-path touch set + the 11-file frozen-neighbor sha
table). Retry law (binding belt, verbatim class, updated trigger vocabulary —
the I103 conversion renamed the raise from `work condition never satisfied`
to `event never arrived`): a red suite-leg attempt is retryable ONLY when
every failure is exactly
`Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` /
`event never arrived` — ≤ 4 attempts; anything else fatal immediately. Under
the measurement prefix the belt cannot fire (4 cold scrubbed runs green at
base, measured); at delivered the class is dead by the fix — the `env-leak`
gate's delivered arm is the kill-proof; after this entry the law is dead
letter (recorded in the Verdict + digest).

## Boundaries

- **May touch:** exactly `test/test_helper.rb`, `test/env_hermeticity_test.rb`.
- **Must-not-touch:** `lib/tart/**` and `bin/tart` (zero production change —
  sha-pinned in `scope`: models.rb/settings.rb/identity.rb/herdr.rb/bin), the
  `Rakefile` + `test/support/parallel_runner.rb` (I84's frozen runner surface,
  sha-pinned), `test/support/mock_llm_server.rb` (rig-shared, sha-pinned),
  `test/launcher_smoke_test.rb` + `test/models_listing_test.rb` +
  `test/session_succession_test.rb` (the defect/family/D9-fix files — the
  scrub must cure the leak with ZERO edits there; sha-pinned),
  `gems/tui-split-rig/**` (the rig battery untouched per the plan constraint —
  the `TMUX_TMPDIR` prefix is gate-body env hygiene, not a rig change), every
  other test file, `Gemfile`/`Gemfile.lock`/`tart.gemspec` (the standing
  self-heal adjudicated the I96–I103 way: restore base bytes, never commit).
- No new deps; no test deletions/renames (membership 1650 → exactly 1654);
  skips stay exactly 5; builders never commit or stage; PHASE 0 precedes code.
- **Out of scope:** the pty rig battery's scenarios/goldens (s1–s10), the
  io-event#240 harness-wake issue (owner-routed, separate), any change to
  FROZEN gate literals of past iterations (their arch files are read-only).

## Verification tooling (exact, pre-verified this session at base)

- Measurement prefix (every suite-bearing command): `P=$(printf '%s' "$PATH" |
  tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test` (serial) or
  `… bundle exec rake test:par` (parallel; expect `PARALLEL_OK runs=1650 …
  skips=5 workers=8` + `COVERAGE_OK runs=1650 enum=1650`, wall ≈ 46 s; serial
  ≈ 253 s) — cwd a tart checkout. NEVER `-W0`.
- The laden repro (the defect shape, absent arm): same command WITHOUT `$U`,
  plus `TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high
  TART_SESSION_FILE=<scratch>/s.jsonl TART_SESSION_ID=01test-…` — at base:
  `PARALLEL_FAIL failures=1 errors=0`, the failing worker log carries exactly
  the launcher listing test + `event never arrived`; at delivered: full green.
- The D9-dead proof: `… bundle exec ruby -Itest -rrake/rake_test_loader
  test/session_succession_test.rb test/models_listing_test.rb --seed=41358`
  → 21 runs / 0F / 0E (measured at base).
- Wire: `TMUX_TMPDIR=$(mktemp -d /tmp/t104tm.XXXXXX)` prefix on the rig
  invocation (private server; kill it after), then the carried digest checks
  (BODY/NBODY/TOOLS above; parameters digest `d4cc39c6…7b30`;
  `SESSION_GOLDEN_OK`).

## Output format (the Builder Report carries)

1. The scrub diff (test_helper) + the 4 pins, with the API names exactly as
   frozen above.
2. The measurement table re-run at the lane tree: serial + 3× parallel walls
   + literals (runs/F/E/S exact, walls under load labeled), the laden parallel
   run (green at delivered), the standalone pin file (4 runs / 0F / 0E / 0S).
3. The interference re-audit table (the I84 surfaces) re-proven at the lane
   tree — verdict + one evidence line each; a missing surface is a defect.
4. The cache-law demonstration transcript: one cold MISS → store → HIT →
   invalidate (dirty tree) → MISS cycle on any cheap leg.
5. PHASE 0 disagreements + STATUS line.

## Lane plan

ONE lane, `core`, repo **tart**, effort MEDIUM (a ~15-line helper + 4 pins +
an audit/measurement report; every heavy proof is gate-side and already
pre-verified cold at base). The lane embeds ONLY this lane's spec section
(I26); standard guard injection at dispatch.

```lanes
- name: core
  repo: tart
  touch:
    - test/test_helper.rb
    - test/env_hermeticity_test.rb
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
