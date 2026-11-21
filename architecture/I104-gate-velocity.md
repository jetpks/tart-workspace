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
- tree digest (`git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum`)
  == the recorded one — the digest applies the SAME `^t[0-9]` scratch
  exemption the scope gate applies, so the cache's own dir (`t104cache/`)
  never mutates the key (measured: without the exemption, the dir's first
  file flips the digest between the store and the re-read — an authoring
  defect caught at the first rehearsal); any OTHER dirt — including the
  standing Gemfile.lock self-heal — is a MISS, the conservative direction;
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

# I104 acceptance criteria — gate-velocity

> Rehearsal expectation (recorded before the freeze): `helper-units` is
> DELIVERED-ONLY and reds at the base tree for exactly its declared reason
> (`test/env_hermeticity_test.rb` absent — declared-new; runs literal 4
> unreachable). Every other gate is GREEN at base with its absent arm RUNNING
> or RECORDING the truth it guards: `env-leak`'s absent arm runs the laden
> parallel suite and asserts EXACTLY the one-failure defect shape (the
> two-arm proof — green because the defect is proven, not absent);
> `serial-parity`/`suite-par`/`parallel-repeat` prove the parallel path at the
> base tree; `wire-golden` is green ONLY under its `TMUX_TMPDIR` private-server
> prefix (the pre-freeze control ran BOTH directions this session: shared
  server → rig ec=1 with the `[Extensions]` candidates; private server →
  ec=0, literals exact). RED on `helper-units` at rehearsal is the healthy
> verdict. Assertion counts are never pinned; runs/F/E/S are.

**AC1 — seat independence (lever e): the suite is green from ANY seat.**
`test/test_helper.rb` performs the require-time ambient `TART_*` scrub
(`Tart::Test.scrub_seat_env!`, snapshot in `SEAT_TART_ENV`, restore via
`restore_seat_env!`, exempt exactly `TART_TEST_JOBS`/`TART_E2E_SPACE`), so
every test process — serial and every parallel worker — boots hermetic: the
ambient session (driver seat included) no longer shapes in-process boots, and
`Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` is
green under the laden driver-five namespace with ZERO edits to
`launcher_smoke_test.rb` (sha-pinned). The new pin file proves the scrub's
laws standalone (exactly 4 runs / 0F / 0E / 0S: removal, exemption,
snapshot/restore, staged-catalog-wins-under-laden-seat). Backs: `env-leak`
(both arms), `helper-units` (delivered), + report.

**AC2 — the parallel runner is a first-class gate path (lever a).** At BOTH
arms: the parallel suite reads `PARALLEL_OK` with runs/skips byte-identical
to the serial leg in the same invocation (`serial-parity`: serial
`rake test` green, parallel `rake test:par` green, runs/F/E/skips asserted
EQUAL), `COVERAGE_OK runs=<enum> enum=<enum>` exact, three consecutive
parallel runs with identical runs/skips literals and each wall ≤ 150 s
(`parallel-repeat`); the serial wall ≤ 450 s (declared budget; measured 253 s
under load). `rake test` remains THE canonical literal wherever a frozen
golden pins it (this battery keeps exactly one serial leg — the equivalence
proof itself). The interference re-audit (the I84 surface table) is re-proven
at the lane tree in the Builder Report — a missing surface is a defect.
Backs: `serial-parity`, `parallel-repeat`, `suite-par`, + report.

**AC3 — membership and adjudication laws.** Suite green at both arms with
runs EXACTLY 1650 (absent) / 1654 (delivered — exactly the 4 declared pins),
0F / 0E / exactly 5 skips, no deletions or renames. The one-known-retry belt
rides the suite legs with the class verbatim and the trigger vocabulary
updated by the I103 conversion (`event never arrived` — the plan's
`work condition never satisfied` string died with `wait_until`); it cannot
fire under the measurement prefix (4 cold scrubbed runs green at base) and is
dead letter at delivered by the AC1 fix — the `env-leak` delivered arm is the
kill-proof; the Verdict records the class dead. The D9 retry arm is DROPPED
on this spec's own cold proof (the seed-41358 two-file replay reads 21/0F/0E
at base `29a0e01` — the I103 teardown fix is in base; measured in Grounds).
Backs: `suite-par`, `helper-units`, `env-leak`.

**AC4 — the absent-arm transcript cache (lever b).** The frozen law
(Specification §b) is implemented by the embedded idiom on the absent legs of
`serial-parity` (both legs salted) and `suite-par` / `env-leak` (the belt/shape
legs): every use prints `CACHE_MISS key=…` or `CACHE_HIT key=…` with the key =
base sha + porcelain digest + salt; a HIT re-echoes the stored transcript
verbatim and returns the recorded exit code; any key component change (dirty
tree, moved HEAD — including the standing Gemfile.lock self-heal — or a salt
bump) is a MISS; delivered arms NEVER cache; the Builder Report carries the
MISS → HIT → invalidate → MISS demonstration transcript. Judgeable from the
gate transcripts + the report. Backs: the embedded idiom (prose-judged).

**AC5 — the conditional post-integrate law + declared wall budgets (levers
c+d).** The Specification freezes the single-lane tree-identity proof
(conditions i–iv, exact commands); THIS iteration's own post-integrate re-gate
is its first application — the driver either produces the recorded proof or
runs the full cold re-gate, and the Verdict records which. Every heavy gate
declares an explicit `timeout:` from the measured table (Specification §d);
the ≥2× arithmetic is the frozen measured projection (one serial leg + ~46 s
parallel legs + absent HITs + proof-only post-integrate ≈ 3–4× vs the I102
baseline of 22–29 min suite wall). Backs: the gates' timeout fields +
transcript walls (prose-judged).

**AC6 — goldens byte-held, from any seat; scope exact.** Wire battery under
the private-`TMUX_TMPDIR` server: rig ec=0 (zero unknown-candidates), BODY
`25b2d9e9…c1ced`, NBODY 1, TOOLS `af3bf2d7…49a15`, parameters digest
`d4cc39c6…7b30`, `SESSION_GOLDEN_OK` — identical at both arms; the rig itself
untouched (`gems/**` must-not-touch). The 11-file frozen-neighbor sha table
byte-held at both arms; the diff confined to the 2-path touch set
(`test/test_helper.rb`, `test/env_hermeticity_test.rb`); builders never
commit. Backs: `wire-golden`, `scope`.

```gates
---
# I104 gate battery — 7 gates, era prefix t104 (mktemp scratch /tmp/t104*;
# repo-cwd scratch t104cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's measurements
# at repos/tart @ 29a0e01 (project/schema-seam-parity, porcelain empty; all
# walls UNDER LOAD, load average 3.4-4.6). THE MEASUREMENT PREFIX (the I102
# PATH contract + the TART_* seat scrub — the seat is never the subject; the
# laden seat is the subject ONLY in env-leak): every suite leg runs
# env -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color COLORTERM=truecolor with
# the ambient TART_* namespace scrubbed EXCEPT TART_TEST_JOBS/TART_E2E_SPACE.
# NEVER -W0; multi-file legs need -rrake/rake_test_loader; /bin/sh no set -e;
# sentinel echo + stdout_match; NO case inside $( ); shas diff-checked never
# re-typed; heredoc bodies at cmd-indent; NEVER nohup. The lever-(b) cache
# idiom (frozen law, Specification §b) is embedded verbatim in serial-parity,
# suite-par, and env-leak — delivered arms never use it.
- id: serial-parity
  ac: AC2
  cwd: repos/tart
  timeout: 2400
  cmd: |-
    # LEVER (a)+(d): serial/parallel equivalence + the declared budgets.
    # The serial leg IS the canonical golden's home (rake test literal).
    # Absent arm: BOTH legs ride the lever-(b) cache idiom (the 253s serial
    # leg is the headline cache win); delivered arm always cold. The belt
    # lives on suite-par (the parallel suite leg); a transient red here is
    # judge-adjudicated on the transcript (the I101 precedent).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    arm=absent
    git grep -q 'scrub_seat_env' -- test/test_helper.rb && arm=delivered
    want=1650
    [ -f test/env_hermeticity_test.rb ] && want=$((want + 4))
    ck_dir=${T104_CACHE:-$PWD/t104cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_run() {
      ck_salt=$1; shift
      ck_k=$(ck_key "$ck_salt"); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
      if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
        echo "CACHE_HIT key=$ck_k"
        cat "$ck_t"
        return "$(cat "$ck_e")"
      fi
      echo "CACHE_MISS key=$ck_k"
      "$@" > "$ck_t" 2>&1
      ck_ec=$?
      echo "$ck_ec" > "$ck_e"
      cat "$ck_t"
      return "$ck_ec"
    }
    if [ "$arm" = absent ]; then
      t0=$(date +%s)
      ck_run t104-serial-absent-v1 env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test
      sec=$?
      t1=$(date +%s); swall=$((t1 - t0))
      sout=$(cat "$ck_dir/$(ck_key t104-serial-absent-v1).log")
    else
      t0=$(date +%s)
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test > /tmp/t104-sp-serial.log 2>&1
      sec=$?
      t1=$(date +%s); swall=$((t1 - t0))
      sout=$(cat /tmp/t104-sp-serial.log)
    fi
    printf '%s\n' "$sout" | tail -3
    [ "$sec" -eq 0 ] || { echo "FAIL serial-parity: serial leg ec=$sec"; exit 1; }
    ssum=$(printf '%s\n' "$sout" | grep 'runs, ' | tail -1)
    printf '%s\n' "$ssum" | grep -qE "^$want runs, " || { echo "FAIL serial-parity: serial runs drift (want $want): $ssum"; exit 1; }
    printf '%s\n' "$ssum" | grep -q ' 0 failures, 0 errors, 5 skips' || { echo "FAIL serial-parity: serial F/E/S drift: $ssum"; exit 1; }
    echo "SERIAL_LEG wall=${swall}s (budget 450s)"
    [ "$swall" -le 450 ] || { echo "FAIL serial-parity: serial wall ${swall}s exceeds 450s"; exit 1; }
    if [ "$arm" = absent ]; then
      t0=$(date +%s)
      ck_run t104-par-absent-v1 env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
      pec=$?
      t1=$(date +%s); pwall=$((t1 - t0))
      pout=$(cat "$ck_dir/$(ck_key t104-par-absent-v1).log")
    else
      t0=$(date +%s)
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t104-sp-par.log 2>&1
      pec=$?
      t1=$(date +%s); pwall=$((t1 - t0))
      pout=$(cat /tmp/t104-sp-par.log)
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL serial-parity: parallel leg ec=$pec"; exit 1; }
    printf '%s\n' "$pout" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL serial-parity: parallel runs drift (want $want)"; exit 1; }
    printf '%s\n' "$pout" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL serial-parity: parallel F/E/S drift"; exit 1; }
    printf '%s\n' "$pout" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL serial-parity: coverage audit literal"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL serial-parity: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG wall=${pwall}s runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL serial-parity: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "EQUIV runs=$want skips=5 F=0 E=0 serial==parallel"
    echo "SERIAL_PARITY_OK arm=$arm want=$want serial_wall=${swall}s parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SERIAL_PARITY_OK
- id: suite-par
  ac: AC3
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # The parallel suite leg with the BINDING one-known-retry belt (plan
    # ENTRY 3, rev7): retry on fresh seeds ONLY when EVERY failure is
    # exactly Tart::LauncherSmokeTest#test_build_surface_threads_the_
    # listing_endpoint / 'event never arrived' (the I103 conversion renamed
    # the raise from 'work condition never satisfied'); anything else fatal
    # immediately; <=4 attempts. Under the measurement prefix the belt
    # cannot fire (4 cold scrubbed runs green at base, measured); at
    # delivered the class is dead by the AC1 fix (env-leak is the proof).
    # Absent arm: the whole belt outcome rides the cache idiom.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    arm=absent
    git grep -q 'scrub_seat_env' -- test/test_helper.rb && arm=delivered
    want=1650
    [ -f test/env_hermeticity_test.rb ] && want=$((want + 4))
    ck_dir=${T104_CACHE:-$PWD/t104cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_run() {
      ck_salt=$1; shift
      ck_k=$(ck_key "$ck_salt"); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
      if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
        echo "CACHE_HIT key=$ck_k"
        cat "$ck_t"
        return "$(cat "$ck_e")"
      fi
      echo "CACHE_MISS key=$ck_k"
      "$@" > "$ck_t" 2>&1
      ck_ec=$?
      echo "$ck_ec" > "$ck_e"
      cat "$ck_t"
      return "$ck_ec"
    }
    suite_belt() {
      try=0
      while :; do
        try=$((try + 1))
        out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1); ec=$?
        if [ "$ec" -eq 0 ]; then
          printf '%s\n' "$out" | grep -E '^PARALLEL|^COVERAGE'
          printf '%s\n' "$out" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL suite-par: runs literal drift (want $want)"; return 1; }
          printf '%s\n' "$out" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL suite-par: F/E/S drift"; return 1; }
          printf '%s\n' "$out" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL suite-par: coverage audit literal"; return 1; }
          echo "SUITE_PAR_LEG_OK attempt=$try"
          return 0
        fi
        wlogs=$(printf '%s\n' "$out" | sed -n 's/^failing worker=[0-9]* log=//p')
        if [ -z "$wlogs" ]; then echo "FAIL suite-par: ec=$ec attempt=$try — no failing-worker attribution"; printf '%s\n' "$out" | tail -6; return 1; fi
        bad=0; names=""
        for wl in $wlogs; do
          fns=$(awk '/^ *[0-9]+\) (Error|Failure):$/{getline; print}' "$wl")
          cnt=$(printf '%s\n' "$fns" | grep -c .)
          known=$(printf '%s\n' "$fns" | grep -c '^Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint$')
          belts=$(grep -c 'event never arrived' "$wl")
          if [ "$cnt" -le 0 ] || [ "$cnt" -ne "$known" ] || [ "$belts" -lt "$cnt" ]; then bad=1; fi
          names="$names $fns"
        done
        if [ "$bad" -ne 0 ]; then
          echo "FAIL suite-par: ec=$ec attempt=$try — NOT the adjudicated class; no retry:"
          printf '%s\n' "$names"
          printf '%s\n' "$out" | tail -4
          return 1
        fi
        [ "$try" -lt 4 ] || { echo "FAIL suite-par: adjudicated class persisted 4 attempts"; return 1; }
        echo "NOTE suite-par: attempt $try hit the adjudicated class (the seat-leak belt); retrying"
      done
    }
    if [ "$arm" = absent ]; then
      ck_run t104-suitepar-absent-v1 suite_belt
      lec=$?
    else
      suite_belt
      lec=$?
    fi
    [ "$lec" -eq 0 ] || { echo "FAIL suite-par: belt leg failed (arm=$arm)"; exit 1; }
    echo "SUITE_PAR_OK arm=$arm want=$want"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: parallel-repeat
  ac: AC2
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # 3 consecutive cold parallel runs (NEVER cached — the determinism
    # subject): identical runs/skips literals, 0F/0E each, COVERAGE_OK
    # exact, each runner wall <= 150s (measured 46.0/45.5/46.2s at base).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    arm=absent
    git grep -q 'scrub_seat_env' -- test/test_helper.rb && arm=delivered
    want=1650
    [ -f test/env_hermeticity_test.rb ] && want=$((want + 4))
    lit=""
    n=0
    bad=""
    while [ "$n" -lt 3 ]; do
      n=$((n + 1))
      out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par 2>&1); ec=$?
      printf '%s\n' "$out" | grep -E '^PARALLEL|^COVERAGE'
      [ "$ec" -eq 0 ] || bad="$bad run$n(ec=$ec)"
      printf '%s\n' "$out" | grep -q "^PARALLEL_OK runs=$want " || bad="$bad run$n(runs)"
      printf '%s\n' "$out" | grep -q 'failures=0 errors=0 skips=5 ' || bad="$bad run$n(F/E/S)"
      printf '%s\n' "$out" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || bad="$bad run$n(coverage)"
      w=$(printf '%s\n' "$out" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
      [ -n "$w" ] && [ "$w" -le 150 ] || bad="$bad run$n(wall=${w:-none})"
      cur="runs=$want skips=5"
      if [ -z "$lit" ]; then lit="$cur"; else [ "$lit" = "$cur" ] || bad="$bad run$n(literal-drift)"; fi
    done
    [ -n "$bad" ] && { echo "FAIL parallel-repeat:$bad"; exit 1; }
    echo "PARALLEL_REPEAT_OK arm=$arm runs=$want skips=5 walls<=150s x3"
  expect:
    exit_code: 0
    stdout_match: PARALLEL_REPEAT_OK
- id: env-leak
  ac: AC1
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # LEVER (e): the seat-independence proof. The gate SETS the driver
    # seat's exact namespace itself (the finding's five keys — the
    # reproduction condition is IN the gate, seat-independent by
    # construction) and runs the FULL parallel suite laden. Absent arm:
    # PARALLEL_FAIL with EXACTLY one failure — the launcher listing test,
    # belt-expired — and the coverage audit intact (the defect shape,
    # asserted: green because the defect is PROVEN). Delivered arm: full
    # green (the require-time scrub deleted the namespace in every worker).
    # Absent arm rides the cache idiom (the worker-log assertions happen at
    # store time inside the leg function; a HIT replays the evidence).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    arm=absent
    git grep -q 'scrub_seat_env' -- test/test_helper.rb && arm=delivered
    want=1650
    [ -f test/env_hermeticity_test.rb ] && want=$((want + 4))
    ck_dir=${T104_CACHE:-$PWD/t104cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_run() {
      ck_salt=$1; shift
      ck_k=$(ck_key "$ck_salt"); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
      if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
        echo "CACHE_HIT key=$ck_k"
        cat "$ck_t"
        return "$(cat "$ck_e")"
      fi
      echo "CACHE_MISS key=$ck_k"
      "$@" > "$ck_t" 2>&1
      ck_ec=$?
      echo "$ck_ec" > "$ck_e"
      cat "$ck_t"
      return "$ck_ec"
    }
    absent_leg() {
      out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high TART_SESSION_FILE=/tmp/t104-el-sess.jsonl TART_SESSION_ID=01gate-velocity-0000-7000-8000-000000000001 bundle exec rake test:par 2>&1); ec=$?
      printf '%s\n' "$out" | grep -E '^PARALLEL|^COVERAGE|^failing worker'
      [ "$ec" -eq 1 ] || { echo "FAIL env-leak absent: want ec=1 (the defect shape), got $ec"; return 1; }
      printf '%s\n' "$out" | grep -q '^PARALLEL_FAIL runs=1650 ' || { echo "FAIL env-leak absent: PARALLEL_FAIL runs literal"; return 1; }
      printf '%s\n' "$out" | grep -q 'failures=1 errors=0 skips=5 ' || { echo "FAIL env-leak absent: want exactly failures=1 errors=0"; return 1; }
      printf '%s\n' "$out" | grep -q '^COVERAGE_OK runs=1650 enum=1650$' || { echo "FAIL env-leak absent: coverage audit not intact"; return 1; }
      wl=$(printf '%s\n' "$out" | sed -n 's/^failing worker=[0-9]* log=//p' | head -1)
      if [ -z "$wl" ] || [ ! -f "$wl" ]; then echo "FAIL env-leak absent: no failing worker log"; return 1; fi
      grep -q 'Tart::LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint' "$wl" || { echo "FAIL env-leak absent: the failure is not the launcher listing test"; return 1; }
      grep -q 'event never arrived: the listing fetch to arrive' "$wl" || { echo "FAIL env-leak absent: the belt-expiry message missing"; return 1; }
      fns=$(awk '/^ *[0-9]+\) (Error|Failure):$/{getline; print}' "$wl")
      cnt=$(printf '%s\n' "$fns" | grep -c .)
      [ "$cnt" -eq 1 ] || { echo "FAIL env-leak absent: want exactly 1 failure, saw $cnt"; return 1; }
      echo "ENV_LEAK_ABSENT_SHAPE_OK failures=1 exactly-the-launcher-listing-test coverage-intact"
      return 0
    }
    delivered_leg() {
      out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high TART_SESSION_FILE=/tmp/t104-el-sess.jsonl TART_SESSION_ID=01gate-velocity-0000-7000-8000-000000000001 bundle exec rake test:par 2>&1); ec=$?
      printf '%s\n' "$out" | grep -E '^PARALLEL|^COVERAGE'
      [ "$ec" -eq 0 ] || { echo "FAIL env-leak delivered: laden suite ec=$ec"; printf '%s\n' "$out" | tail -4; return 1; }
      printf '%s\n' "$out" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL env-leak delivered: runs literal (want $want)"; return 1; }
      printf '%s\n' "$out" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL env-leak delivered: F/E/S"; return 1; }
      printf '%s\n' "$out" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL env-leak delivered: coverage audit"; return 1; }
      echo "ENV_LEAK_DELIVERED_OK laden-suite-fully-green runs=$want"
      return 0
    }
    if [ "$arm" = absent ]; then
      ck_run t104-envleak-absent-v1 absent_leg
      lec=$?
    else
      delivered_leg
      lec=$?
    fi
    [ "$lec" -eq 0 ] || { echo "FAIL env-leak (arm=$arm)"; exit 1; }
    echo "ENV_LEAK_OK arm=$arm want=$want"
  expect:
    exit_code: 0
    stdout_match: ENV_LEAK_OK
- id: helper-units
  ac: AC1
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # DELIVERED-ONLY (declared-RED at base by absence — the I84
    # parallel-units pattern): the 4-pin scrub file standalone, plus the
    # launcher family clean-seat leg (the fix must not disturb it — the
    # file itself is sha-pinned untouched in scope).
    if [ ! -f test/env_hermeticity_test.rb ]; then
      echo "FAIL helper-units: test/env_hermeticity_test.rb absent (declared-new; want exactly 4 runs)"
      exit 1
    fi
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/env_hermeticity_test.rb 2>&1); ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL helper-units: pins ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -qE '^ *4 runs, ' || { echo "FAIL helper-units: pins runs drift (want 4)"; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL helper-units: pins F/E/S"; exit 1; }
    out2=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/launcher_smoke_test.rb 2>&1); ec2=$?
    printf '%s\n' "$out2" | tail -2
    [ "$ec2" -eq 0 ] || { echo "FAIL helper-units: launcher family ec=$ec2"; exit 1; }
    printf '%s\n' "$out2" | grep -qE '^ *13 runs, ' || { echo "FAIL helper-units: launcher runs drift (want 13)"; exit 1; }
    printf '%s\n' "$out2" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL helper-units: launcher F/E/S"; exit 1; }
    echo "HELPER_UNITS_OK pins=4 launcher=13"
  expect:
    exit_code: 0
    stdout_match: HELPER_UNITS_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # The carried I102/I103 wire literals + ONE gate-body change, pre-
    # verified cold both directions this session: the rig invocation runs
    # under TMUX_TMPDIR=<scratch> — a PRIVATE tmux server (the standing
    # server's global env carries the owner's herdr seat: HERDR_ENV=1 etc.;
    # tmux new-session inherits the SERVER env, so the tart child boots
    # with the MOTD [Extensions] tier and the rig reds with unknown
    # candidates — measured; the private server boots from THIS gate's env
    # and the rig reads ec=0 with only its known tolerated classes). The
    # rig itself is untouched (the plan constraint). The private server is
    # killed after the run.
    TM=$(mktemp -d /tmp/t104tm.XXXXXX)
    rm -rf tmp/t104-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t104-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t104-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t104-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t104-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t104sg.XXXXXX)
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
    echo "WIRE_GOLDEN_OK private_tmux_server=1"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # GREEN at the base tree (the *) arm tolerates ONLY the standing
    # Gemfile.lock self-heal class + the ^t[0-9] scratch exemption —
    # which also covers the lever-(b) cache dir t104cache/). Lane arm:
    # every porcelain path inside the 2-path frozen touch set (the glob
    # is SUFFIX-TOLERANT, the I96 lesson). The 11-file frozen-neighbor
    # sha table is byte-held at BOTH arms (the scrub must cure the leak
    # with ZERO edits to the launcher/family files; ZERO lib change).
    S=$(mktemp -d /tmp/t104sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    2f91f28b15ccd7dd490d8ed77a8cb46dd16d31e95d284e6906684bcf4783659c  Rakefile
    eb95eccffb1daa102eb4cb2d3f99d939c402a9137a8566e36096061b89713295  test/support/parallel_runner.rb
    ba1fe6ea6f0ecbe6cfae256b8b8d0d9375aaf2206f64ea4a0977b76e065ab092  test/support/mock_llm_server.rb
    0ddfeb34027174a6eec79823588dc0b9e81c77cf5a3657b477d4d711f72bf317  test/launcher_smoke_test.rb
    88369af105a4d2390d2ce55c5d030b8bc45f47a90634799d2dd6cbf9cb3e56c9  test/models_listing_test.rb
    979c566739fedfc4aac922cce090c44e524329784c73f2fa18bb5b169dc3e67f  test/session_succession_test.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    6ee0fe5bb6c602da46ee1ec7d6d6d66b749b37877b3019ecc8990ae6cbe33884  lib/tart/models.rb
    cba95da594786f1ab490f0935e2b6c61befde016fdc3b371988318a363b6d199  lib/tart/settings.rb
    58e576a8d9e3bf426aaa328de043cf34003e9058453b94d983108df7aec6556c  lib/tart/identity.rb
    07445607f0effa276f0ba025006317aafd300c73f27321f1163097b7e938d7a9  lib/tart/herdr.rb
    EOF
    shasum -a 256 Rakefile test/support/parallel_runner.rb test/support/mock_llm_server.rb test/launcher_smoke_test.rb test/models_listing_test.rb test/session_succession_test.rb bin/tart lib/tart/models.rb lib/tart/settings.rb lib/tart/identity.rb lib/tart/herdr.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*gate-velocity*)
        allow='^(test/test_helper\.rb|test/env_hermeticity_test\.rb)$' ;;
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

I104 `gate-velocity` — lane `core`, repo **tart** (worktree: the provisioned
lane checkout; base = the integrated tip `29a0e01` on `project/schema-seam-parity`).

You are the builder for this ONE lane. The frozen contract below is the
Specification section of `architecture/I104-gate-velocity.md`; the Acceptance
Criteria and its 7-gate battery live in the same file — read the arch file in
full before starting. Never commit, never stage; the judge's `git log <base>..`
on your lane branch is the authoritative proof. A PHASE 0 pass (contract
disagreements, declared deviations) precedes any code.

OPERATIONAL HAZARDS (measured, all bit you if ignored):
- **Your seat may be TART-laden** (a live tart session exports `TART_*`). The
  BASE tree has no scrub: the full suite FROM A LADEN SEAT reds exactly one
  test (`LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint`,
  belt 60 s, ~90 s parallel / ~320 s serial). Every measurement you take at
  the base tree uses the scrub prefix below; the laden behavior is the
  SUBJECT of the `env-leak` gate, not a defect you fix by widening anything.
- NEVER run tests with `-W0` (it silences `Kernel#warn` and deterministically
  reds the interrupt_delivery_belt escalation pin). Multi-file minitest runs
  need `-rrake/rake_test_loader` (positional file args are FILTERS).
- The machine is permanently contended (load 4+ normal) — label every wall
  you report as under-load; walls are compared against the declared budgets
  (serial ≤ 450 s, parallel ≤ 150 s), never against each other bare.
- `Gemfile.lock` may self-heal its two bundler stamp lines at your first
  `bundle exec` (the I85–I103 adjudicated class): restore base bytes, never
  commit them.
- The retry belt on the suite legs is BINDING but should never fire under
  the measurement prefix; do not widen it, do not add classes.

VERIFICATION COMMANDS (exact, pre-verified at base this session):
- The measurement prefix (every suite-bearing command):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`
  and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test`
  (serial; 1650 runs / 0F / 0E / exactly 5 skips, ~244–253 s under load) or
  `… bundle exec rake test:par` (parallel; `PARALLEL_OK runs=1650 … skips=5
  workers=8` + `COVERAGE_OK runs=1650 enum=1650`, ~45–46 s) — cwd = the lane
  worktree.
- The laden repro (the defect your fix kills): same rake command WITHOUT `$U`,
  plus `TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high
  TART_SESSION_FILE=/tmp/sess.jsonl TART_SESSION_ID=01fixed-…` → at base
  `PARALLEL_FAIL failures=1 errors=0` with exactly the launcher listing test
  in the failing worker log; at YOUR tree (the scrub landed) the same laden
  invocation is fully green.
- Standalone: `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec ruby -Itest test/env_hermeticity_test.rb`
  → exactly 4 runs / 0F / 0E / 0S at your tree.
- The D9-dead control (do not re-add its retry arm): `… bundle exec ruby
  -Itest -rrake/rake_test_loader test/session_succession_test.rb
  test/models_listing_test.rb --seed=41358` → 21 runs / 0F / 0E at base.

THE DELIVERABLE (the frozen Specification, verbatim):

### Objective

Cut per-iteration gate wall ≥ 2× with zero coverage loss, by measurement: promote
I84's parallel runner to the first-class suite-measurement path (lever a), freeze
the absent-arm transcript-cache law (b) and the conditional single-lane
post-integrate law (c), declare per-arm wall budgets from cold measurement (d),
and kill the driver-env leak class root-and-branch (e) so every gate leg is green
from ANY seat — the driver included. Same tests, same adjudication laws, D9
unchanged (its retry arm is cold-dead at base; dropped on this spec's own
measurement, per the plan's operational note 1).

### The repo deliverable — the seat scrub (lever e; the ONLY production-tree change)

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

### The gate-economy laws (levers a/b/c/d — spec-side, frozen; the digest carries
### them to every future spec)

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

### The gate battery's own shape (this iteration — the demonstration)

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

### Boundaries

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

### Output format (the Builder Report carries)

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

### Lane plan

ONE lane, `core`, repo **tart**, effort MEDIUM (a ~15-line helper + 4 pins +
an audit/measurement report; every heavy proof is gate-side and already
pre-verified cold at base). The lane embeds ONLY this lane's spec section
(I26); standard guard injection at dispatch.

**THE REPORT** — write your raw evidence to
`build/I104-gate-velocity-core/report.md` (the driver collects it); include
the PHASE 0 pass and the STATUS line. Your report is transcribed verbatim.

## Builder Report

### core

# I104 `gate-velocity` — lane `core` Builder Report (raw results)

Worktree: `build/I104-gate-velocity-core/wt` @ base `29a0e01` (branch
`lane/I104-gate-velocity-core`). Seat at dispatch: TART-laden — 12 ambient
keys: `TART_SUPERVISOR_CHANNEL TART_SUBAGENTS_HOME TART_SESSION_SINK_PARENT_SESSION_ID
TART_THINKING_LEVEL TART_SESSION_SINK_AGENT_NAME TART_RUN_DEADLINE_MS TART_API_BASE
TART_SUBAGENTS_MAX_DEPTH TART_API_KEY TART_SUBAGENTS_AGENT TART_IDENTITY TART_SESSION_SINK_*`
(12 keys total, `TART_API_BASE=https://api.z.ai/api/coding/paas/v4` among them).
Every measurement below is an UNDER-LOAD measurement (load average printed per
leg) and is compared against the declared budgets (serial ≤ 450 s, parallel
≤ 150 s), never against other walls bare. All commands ran with the exact
measurement prefix from the frozen Verification tooling section
(`P`/`U` construction + `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=… COLORTERM=…`).
NEVER `-W0` anywhere; no git write commands were run at any point.

## 1. The deliverable — the scrub diff (test_helper) + the 4 pins

`git diff HEAD -- test/test_helper.rb` (verbatim):

```diff
diff --git c/test/test_helper.rb w/test/test_helper.rb
index e582f7d..f67b6c7 100644
--- c/test/test_helper.rb
+++ w/test/test_helper.rb
@@ -68,6 +68,43 @@ module Tart
       end
     end
 
+    # The seat-hermeticity law (I104 lever e): the ambient TART_*
+    # namespace (a live driver/subagent seat exports it) must never shape
+    # a test boot — tests measure the thing under test, not the seat.
+    # One require-time call at this file's bottom performs it, NOT a
+    # base-class setup hook: minitest subclass `setup`s shadow the base
+    # class's unless they call super (many suite files define their own),
+    # so a setup hook would silently miss them — require time covers the
+    # serial run AND every parallel worker by construction. The staged
+    # fixtures win by construction afterward; the exempt keys are the
+    # harness's own (the runner's jobs override; the e2e live-space gate).
+    SEAT_SCRUB_EXEMPT = %w[TART_TEST_JOBS TART_E2E_SPACE].freeze
+
+    # The pre-scrub snapshot (frozen {String => String}): exactly the
+    # keys the last scrub_seat_env! deleted, so scrub/restore are exact
+    # inverses. Re-seeded on every re-invocation (a frozen map cannot be
+    # mutated; the pins re-invoke the scrub mid-suite).
+    SEAT_TART_ENV = {}.freeze
+
+    # Idempotent: snapshot the present non-exempt TART_ keys, delete
+    # them, re-seed the frozen snapshot constant, return the snapshot.
+    def self.scrub_seat_env!
+      snapshot = (ENV.keys.grep(/\ATART_/) - SEAT_SCRUB_EXEMPT)
+        .to_h { |key| [key, ENV[key]] }.freeze
+      snapshot.each_key { |key| ENV.delete(key) }
+      remove_const(:SEAT_TART_ENV) if const_defined?(:SEAT_TART_ENV, false)
+      const_set(:SEAT_TART_ENV, snapshot)
+      snapshot
+    end
+
+    # The reversible half of the pair: re-apply the snapshot. The suite
+    # itself never needs it — test processes are disposable — but the
+    # pair is the documented restore discipline the pins prove.
+    def self.restore_seat_env!
+      SEAT_TART_ENV.each { |key, value| ENV[key] = value }
+      nil
+    end
+
     # The test-owned observable's side of the state-signal mechanics
     # (I103): a double / support server / test-local callback array pings
     # at its mutation points; consumers await on predicates over its
@@ -234,3 +271,9 @@ module Tart
     TUI_NONE = NoneEvent.new.freeze
   end
 end
+
+# The ONE require-time seat scrub (I104): every test process — the serial
+# run, the runner's enumeration pass, every parallel worker — boots
+# hermetic from ANY seat (the docstring on Tart::Test::SEAT_SCRUB_EXEMPT
+# above carries the law and the why).
+Tart::Test.scrub_seat_env!
```

Frozen API names as delivered: `Tart::Test::SEAT_SCRUB_EXEMPT`
(`%w[TART_TEST_JOBS TART_E2E_SPACE].freeze`), `Tart::Test::SEAT_TART_ENV`
(frozen `{String => String}`), `Tart::Test.scrub_seat_env!` (idempotent,
snapshot→delete→returns the snapshot), `Tart::Test.restore_seat_env!`,
ONE file-scope call `Tart::Test.scrub_seat_env!` at the bottom of
test_helper.rb (require time). `SEAT_TART_ENV` is re-seeded per invocation
via `remove_const`+`const_set` (a frozen map cannot be mutated; plain
constant reassignment warns under `$VERBOSE`).

`test/env_hermeticity_test.rb` (NEW) — class `Tart::EnvHermeticityTest <
Tart::Test`, EXACTLY 4 pins:
- `test_scrub_removes_the_ambient_tart_namespace` — setup stages
  `LADEN = {TART_PROVIDER=>zai, TART_MODEL=>glm-5.3,
  TART_SESSION_FILE=>/tmp/t104-hermetic-sess.jsonl,
  TART_API_BASE=>https://laden.example/v1}`; re-invokes `scrub_seat_env!`;
  refutes each key present.
- `test_scrub_preserves_the_harness_keys` — sets `TART_TEST_JOBS=4` +
  `TART_E2E_SPACE=/tmp/t104-hermetic-space`; re-invokes the scrub; asserts
  both survive.
- `test_scrub_snapshots_and_restores` — re-invokes the scrub; asserts
  `Test::SEAT_TART_ENV == LADEN` and `frozen?`; asserts keys gone;
  `restore_seat_env!`; asserts all values back.
- `test_boot_resolution_uses_the_staged_catalog_under_a_laden_seat` — the
  mechanism pin: laden keys set (from setup), scrub re-invoked, then
  `Models.resolve_boot_model(Models.load(root: mktmpdir-catalog), {},
  identity: Identity::DEFAULT)` (default `env: ENV` — the scrubbed real
  ENV) resolves the STAGED default `{provider: "stage", id:
  "stage-default"}`. (At an unscrubbed seat the env tier wins instead; the
  provider-ALONE + settings-`{}` shape is the recorded base Dry::Struct::Error
  defect — launcher_smoke_test.rb:221 + lib/tart/models.rb:287-289.)

Every pin is order-independent: setup snapshots ALL present `TART_` keys;
teardown deletes all `TART_` keys and re-applies the snapshot (exempt keys
included). No CHANGELOG entry (test-only). Suite membership 1650 → 1654
(exactly +4), skips stay exactly 5.

Scope at report time: `git status --porcelain` = ` M test/test_helper.rb` +
`?? test/env_hermeticity_test.rb` — exactly the 2-path touch set. The
Gemfile.lock self-heal did NOT fire at this worktree (porcelain checked
before/after the first `bundle exec`: unchanged).

## 2. Measurement table (re-run at the lane tree; all walls UNDER LOAD)

| leg | command shape | ec | wall (ext) | runner wall | literal (verbatim) | load avg |
|---|---|---|---|---|---|---|
| serial-1 | prefix + `bundle exec rake test` | 0 | **255 s** (budget 450) | — | `1654 runs, 11938 assertions, 0 failures, 0 errors, 5 skips` | 3.32 3.47 3.71 |
| par-1 | prefix + `bundle exec rake test:par` | 0 | 44 s | **44.3 s** (budget 150) | `PARALLEL_OK runs=1654 assertions=11952 failures=0 errors=0 skips=5 workers=8 wall=44.3s` + `COVERAGE_OK runs=1654 enum=1654` | 5.15 4.28 4.00 |
| par-2 | same | 0 | 45 s | **45.2 s** | `PARALLEL_OK runs=1654 assertions=11942 failures=0 errors=0 skips=5 workers=8 wall=45.2s` + `COVERAGE_OK runs=1654 enum=1654` | (same session) |
| par-3 | same | 0 | 45 s | **44.7 s** | `PARALLEL_OK runs=1654 assertions=11943 failures=0 errors=0 skips=5 workers=8 wall=44.7s` + `COVERAGE_OK runs=1654 enum=1654` | (same session) |
| laden-par (delivered) | prefix-MINUS-`$U`, PLUS `TART_PROVIDER=zai TART_MODEL=glm-5.3 TART_REASONING_LEVEL=high TART_SESSION_FILE=/tmp/t104-el-sess.jsonl TART_SESSION_ID=01gate-velocity-0000-7000-8000-000000000001`, `rake test:par` | 0 | 45 s | **45.5 s** | `PARALLEL_OK runs=1654 assertions=11942 failures=0 errors=0 skips=5 workers=8 wall=45.5s` + `COVERAGE_OK runs=1654 enum=1654` | 5.19 4.45 4.08 |
| pins standalone | prefix + `bundle exec ruby -Itest test/env_hermeticity_test.rb` | 0 | 1 s | — | `4 runs, 17 assertions, 0 failures, 0 errors, 0 skips` | — |
| pins standalone (LADEN seat, no `$U`, the five driver keys set) | same minus `$U` | 0 | 1 s | — | `4 runs, 17 assertions, 0 failures, 0 errors, 0 skips` | — |
| launcher family (LADEN seat, no `$U`, five driver keys) | `bundle exec ruby -Itest test/launcher_smoke_test.rb` | 0 | 4 s | — | `13 runs, 62 assertions, 0 failures, 0 errors, 0 skips` | — |
| D9-dead control | prefix + `bundle exec ruby -Itest -rrake/rake_test_loader test/session_succession_test.rb test/models_listing_test.rb --seed=41358` | 0 | — | — | `21 runs, 199 assertions, 0 failures, 0 errors, 0 skips` | — |

Serial wall 255 s ≤ 450 budget. Parallel runner walls 44.3/45.2/44.7 ≤ 150
budget ×3, runs/skips byte-identical to serial (1654/5). The laden parallel
run at delivered is FULLY GREEN (the same invocation shape reds at base with
exactly the launcher listing failure — spec-time measured). The laden launcher
family reads its exact base clean-seat family literal (13/62) UNDER the laden
namespace, zero edits to the file. Assertions vary per parallel run
(11938–11952) — the standing dynamic-counter spread; never pinned.

## 3. Interference re-audit (the I84 surface table) — re-proven at the lane tree

| surface | verdict | evidence (fresh grep/read at the lane tree) |
|---|---|---|
| tmux names | PASS | `grep -rln tmux test/*_test.rb` → only `subagent_box_test.rb`; its 3 hits (lines 12, 96, 520) are comments/SGR-parser docs — no session creation in any test file |
| fixed ports/sockets | PASS | `test/support/mock_llm_server.rb:73` + `test/support/mock_ingest_server.rb:33`: `TCPServer.new("127.0.0.1", 0)` (ephemeral; `@port = @server.addr[1]`); `test/herdr_test.rb:18-19`: `UNIXServer` on a `Dir.mktmpdir("tart-herdr-")` socket |
| fixed paths / real home | PASS | `Dir.home` hits are read-only display-path assertions (`chat_test.rb:860,1291,5437,5462`; `subagents_e2e_test.rb:743` comment); no home writes |
| signals/traps | PASS | `kernel_carryin_test.rb:56-89` save/restore discipline (`Signal.trap("INT", previous)`); `bash_tool_test.rb:48`, `grep_deadline_test.rb:115` traps live inside spawned-child command strings; `parallel_runner.rb` Law 8 INT/TERM kills workers first; the new pins file adds no traps |
| ENV mutation | PASS | in-test `TART_*`/`PI_*` writes follow save/restore (`agent_loop_test.rb:1054-1069` saved→ensure-restore; `bash_tool_test.rb:308-317` set→ensure-delete); `ENV.keys.grep TART` writers: agent_loop(6), bash_tool, e2e_session, launcher_smoke, mcp, settings, subagents_e2e — all in-test, none at file scope (the require-time scrub runs before every test file's body: `require_relative "test_helper"` is each file's first line) |
| herdr coupling | PASS | `herdr_test.rb:18-20` staged `HERDR_*` env hash + tmpdir socket; `subagents_e2e_test.rb:402` children get explicit staged env ("no owner TART_* leaks, no HERDR_* pane state") — the require-time scrub strengthens this surface (ambient keys die at boot) |
| staged homes | PASS | 50 test files use `Dir.mktmpdir`; the e2e live-space gate reads `TART_E2E_SPACE` (`e2e_session_test.rb:195`, `subagents_e2e_test.rb:373`) — EXEMPT by `SEAT_SCRUB_EXEMPT` |
| cross-worker load | PASS | the suite under 8-way self-contention green ×3 at the lane tree (44.3/45.2/44.7 s) + laden green (45.5 s) + serial green (255 s) |
| the new file's own surface | PASS | `test/env_hermeticity_test.rb`: 8 `ENV[` lines (all inside the full save/restore discipline), 1 `Dir.mktmpdir` (block form, self-cleaning), zero tmux/TCPServer/Open3/system/spawn hits |
| `TART_*` census beyond the exempt two | PASS | no suite test legitimately reads ambient `TART_*` beyond `TART_E2E_SPACE` (exempt); lib reads are call-time only (`memory.rb:54` reads `TART_MEMORY_HOME` — memory tests stage `PI_MEMORY_HOME` explicitly, untouched by the scrub); no require-time `TART_*` reads in `lib/tart/` |

## 4. Cache-law demonstration (lever b) — the exact gate idiom, cheap leg

Idiom = the frozen `ck_key`/`ck_run` functions verbatim from the
serial-parity gate body (key = HEAD sha + porcelain digest EXEMPTED with
`grep -vE '^\?\? t[0-9]'` + salt; store = full transcript + exit code; HIT
re-echoes verbatim and returns the recorded exit code); `ck_dir` at the law's
default `$PWD/t104cache`; cwd = the lane worktree; leg = the 4-pin standalone
(`salt=t104-pins-absent-v1`). Verbatim transcript:

```
arm=delivered (in the real gates delivered arms never cache — this demo rides the idiom itself on an absent-shaped leg)
=== step 1: cold MISS -> store (full transcript + exit code recorded)
CACHE_MISS key=29a0e01898fe2151ea44f7d7b98b5228e7761b0d.6520560e5aee8580.t104-pins-absent-v1
4 runs, 17 assertions, 0 failures, 0 errors, 0 skips
step1 ec=0 wall=1s
=== step 2: HIT (key identical: HEAD sha + exempted porcelain digest + salt)
CACHE_HIT key=29a0e01898fe2151ea44f7d7b98b5228e7761b0d.6520560e5aee8580.t104-pins-absent-v1
4 runs, 17 assertions, 0 failures, 0 errors, 0 skips
step2 ec=0 wall=0s
=== step 3: invalidate by DIRTYING the tree (README.md byte change flips the digest component)
 M README.md
 M test/test_helper.rb
?? test/env_hermeticity_test.rb
CACHE_MISS key=29a0e01898fe2151ea44f7d7b98b5228e7761b0d.de78f255b7307017.t104-pins-absent-v1
4 runs, 17 assertions, 0 failures, 0 errors, 0 skips
step3 ec=0 wall=0s
=== step 4: byte-restore README.md -> original key returns -> HIT
CACHE_HIT key=29a0e01898fe2151ea44f7d7b98b5228e7761b0d.6520560e5aee8580.t104-pins-absent-v1
4 runs, 17 assertions, 0 failures, 0 errors, 0 skips
step4 ec=0 wall=0s
=== step 5: judge lever — delete the cache dir -> MISS (fresh gate invocation re-mkdirs, cold run stores again)
CACHE_MISS key=29a0e01898fe2151ea44f7d7b98b5228e7761b0d.6520560e5aee8580.t104-pins-absent-v1
4 runs, 17 assertions, 0 failures, 0 errors, 0 skips
step5 ec=0 wall=0s
=== cleanup: wipe the demo cache dir (safe: a wipe merely forces cold MISSes) + restore tree
 M test/test_helper.rb
?? test/env_hermeticity_test.rb
```

Cycle proven: MISS→store → HIT → dirty-tree digest component flip
(`6520560e5aee8580` → `de78f255b7307017`) → MISS under the NEW key →
byte-restore → HIT on the ORIGINAL key (the digest is part of the key) →
cache-dir deletion → MISS. Demo cache dir wiped after capture; worktree
porcelain back to exactly the 2 touch-set paths. Authoring note: a first
draft of this demo piped `ck_run` into `tail` (losing the CACHE_ line and
corrupting `$?`) and wiped the dir without re-`mkdir` (the store redirect
then failed) — both were demo-script defects, fixed before capture; the gate
bodies themselves call `ck_run` unpiped and `mkdir -p` per invocation.

## 5. Scope proof — the 11-file frozen-neighbor sha table (byte-held at the lane tree)

```
2f91f28b15ccd7dd490d8ed77a8cb46dd16d31e95d284e6906684bcf4783659c  Rakefile
eb95eccffb1daa102eb4cb2d3f99d939c402a9137a8566e36096061b89713295  test/support/parallel_runner.rb
ba1fe6ea6f0ecbe6cfae256b8b8d0d9375aaf2206f64ea4a0977b76e065ab092  test/support/mock_llm_server.rb
0ddfeb34027174a6eec79823588dc0b9e81c77cf5a3657b477d4d711f72bf317  test/launcher_smoke_test.rb
88369af105a4d2390d2ce55c5d030b8bc45f47a90634799d2dd6cbf9cb3e56c9  test/models_listing_test.rb
979c566739fedfc4aac922cce090c44e524329784c73f2fa18bb5b169dc3e67f  test/session_succession_test.rb
daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
6ee0fe5bb6c602da46ee1ec7d6d6d66b749b37877b3019ecc8990ae6cbe33884  lib/tart/models.rb
cba95da594786f1ab490f0935e2b6c61befde016fdc3b371988318a363b6d199  lib/tart/settings.rb
58e576a8d9e3bf426aaa328de043cf34003e9058453b94d983108df7aec6556c  lib/tart/identity.rb
07445607f0effa276f0ba025006317aafd300c73f27321f1163097b7e938d7a9  lib/tart/herdr.rb
```

All 11 values byte-identical to the frozen `scope` gate table. `git diff
--name-status HEAD` = `M test/test_helper.rb` only; untracked =
`?? test/env_hermeticity_test.rb` only.

## PHASE 0 — disagreements and declared deviations

F1 — SPEC DRIFT (adjudicated, no repo impact): the lane prompt's embedded
Specification §(b) carries the STALE tree-digest form — plain
`git status --porcelain | shasum` — while the authoritative arch file
`architecture/I104-gate-velocity.md` §(b), the frozen gate bodies
(`ck_key` in serial-parity/suite-par/env-leak), and the spec digest
(`notes/spec-digest-20261121T2305Z-gate-velocity.md` house-convention #2)
all carry the EXEMPTED form (`| grep -vE '^\?\? t[0-9]' |` before shasum),
with the measured rationale: without the exemption the cache dir's own
first file flips the digest between store and re-read, so HITs are
impossible. A difflib comparison of the prompt-embedded spec vs the arch
file spec found exactly this ONE substantive differing line (everything
else is heading/section-boundary artifact). Resolution: the arch file is
the named authority; the report's cache demonstration uses the EXEMPTED
form. The plain form is not merely cosmetic — it would break lever (b)'s
HIT path wherever the cache dir lives in the repo cwd.

F2 — IMPLEMENTATION NOTE (within the frozen API): the spec freezes
`SEAT_TART_ENV` as a frozen map AND `scrub_seat_env!` as idempotent AND
the pins re-invoke it mid-suite — so the constant is re-seeded per call
(`remove_const`+`const_set`; plain reassignment warns under `$VERBOSE`).
Replace-per-call is also the only reading under which the
snapshot/restore round-trip pin works from a clean seat (a first-call-only
snapshot would leave the pin's freshly-set keys outside the snapshot, and
restore would not round-trip).

F3 — PRECISION NOTE (no change): the mechanism pin's laden set
(provider+model together) at an UNSCRUBBED seat resolves the ENV model
without crashing; the recorded Dry::Struct::Error base defect requires
`TART_PROVIDER` ALONE with settings `{}` (launcher_smoke_test.rb:221,
models.rb:287-289). The pin asserts exactly what the spec freezes (staged
catalog wins after the scrub); the parenthetical in the spec is the defect
provenance, not an extra assertion — no additional pins were added.

Checks that found NO disagreement (spec-vs-reality, all verified before
code): `Identity::DEFAULT = "tart"` with `env_key` → `TART_*`
(lib/tart/identity.rb:24,52-54); zero lib change required — no
require-time `TART_*` reads anywhere in `lib/tart/` (the one `ENV[` at
file scope, `memory.rb:54`, is call-time inside a method); parallel_runner
Law 2 loads every canonical file in an enumeration subprocess under
minitest/autorun → test_helper (and the scrub) runs in the enumeration
pass, the serial process, and every worker; `TART_TEST_JOBS` is parsed in
the rake parent (Law 7) and is EXEMPT — ordering-safe;
`Catalog#resolve("provider/id")` exact-match path exists
(models.rb:70-88) for the mechanism pin's staged catalog; base runs/F/E/S
literals (1650/0/0/5 serial, PARALLEL_OK+COVERAGE_OK parallel, 13/62
launcher family, 21/0/0 D9 replay) all reproduce at the lane tree with the
declared +4 membership; the 7 gate bodies in the arch file are internally
consistent with the spec sections (want-arithmetic 1650→1654, retry-belt
class + `event never arrived` vocabulary, `TMUX_TMPDIR` prefix, 11-sha
table); the measurement-prefix commands from the prompt reproduce verbatim
at the lane tree. Seat-independence behaved exactly as the gates predict:
every leg is green laden AND scrubbed at the delivered tree — no gate
behaved differently laden vs scrubbed after the fix (the prompt's PHASE 0
watch-item), and at the pins/launcher standalone legs the laden runs are
byte-green too.

STATUS: COMPLETE

## Verdict

VERDICT: continue — 6/6 AC PASS (one cold-gate red adjudicated as a frozen-gate-body defect, not a deliverable defect; every wire literal machine-proven at both trees). Lane `core` integrates.

## Mechanical post-flight (all PASS)
verify 4/4 (frozen sections untouched; no builder commits; scratch report; in-bounds). Arch-file diff vs freeze `b50ca83` = Builder Report fill only. Worktree log `29a0e01..` empty; porcelain exactly `M test/test_helper.rb` + `?? test/env_hermeticity_test.rb`.

## Cold gate (judge, lane worktree, delivered arm)
serial-parity PASS (serial 245s≤450, runs=1654 0F/0E/5S; parallel runner 45.0s≤150; COVERAGE_OK 1654/1654; EQUIV asserted) · suite-par PASS (attempt=1, belt never fired) · parallel-repeat PASS (44.8/45.4/44.9s ×3, literals identical) · env-leak PASS (laden delivered suite FULLY GREEN runs=1654 — the AC1 kill-proof) · helper-units PASS (pins 4/17/0/0/0 + launcher family 13/62 untouched) · scope PASS (11-sha table byte-held, 2-path touch set) · wire-golden machine FAIL at BODY — adjudicated below. Base-tree judge run (absent arm): serial-parity + suite-par + env-leak all CACHE_HIT (253s serial leg replayed at 0s, verbatim, recorded ec; env-leak HIT replayed the stored defect shape PARALLEL_FAIL failures=1 worker-attributed), parallel-repeat cold ×3 green (1650/5, 43.9–46.2s), helper-units red for exactly its declared absence, wire-golden WIRE_GOLDEN_OK with BODY=25b2d9e9…c1ced EXACT at the checkout cwd, scope green. Judge-time expectations all met: serial 245–255s / parallel 43.9–46.2s / 1654 delivered & 1650 absent / 0F/0E/5S / laden arms green / cache cycle MISS→store→HIT→dirty-flip→MISS→restore→HIT→delete→MISS (report §4 + judge HITs) / D9 control clean (21/0/0 — class DEAD at both arms, as expected post-I103). No equivalence break anywhere; assertion-count spread (11918–11952) is the standing dynamic-counter, never pinned.

## PHASE 0 rulings
F1 ACCEPT (arch file wins): the prompt-embedded §(b) is stale transcription — the prompt itself defers to the arch file, freeze commit b50ca83's subject declares the exemption, all three operative ck_key bodies carry the exempted form, and the plain form is mechanically self-defeating at the repo-cwd default (the cache's own first store flips the digest → HIT impossible). F2 ACCEPT: replace-per-call (remove_const+const_set) is the only reading under which the frozen idempotent-scrub + mid-suite re-invocation + frozen-snapshot round-trip pin coexist; frozen API names/shapes held exactly. F3 ACCEPT: the spec freezes exactly 4 pins asserting staged-catalog-wins; the Dry::Struct::Error parenthetical is provenance (provider-ALONE + settings {}) — adding a crash pin would be scope drift.

## Frozen OQ rulings
OQ1 RATIFY — require-time scrub in test_helper (subclass setups shadow without super; load time covers serial + enumeration + every worker; exempt exactly TART_TEST_JOBS/TART_E2E_SPACE, the harness's own keys). OQ2 RATIFY — key = base sha + exempted porcelain digest + salt; store transcript+ec; HIT replays verbatim at recorded ec (judge-proven second-consumer); any component change MISS; per-tree default + T104_CACHE; delivered arms never cache (zero CACHE_ lines in the cold lane transcript); cross-iteration forbidden by construction. OQ3 RATIFY as law — first application is THIS iteration's post-integrate arm, owed by the driver; conditions i–iv exact, any failure → full cold re-gate. OQ4 RATIFY — parallel-first standing default with asserted-not-assumed equivalence (green at both arms) + COVERAGE_OK exact; serial `rake test` stays canonical where pinned (exactly one serial leg — the equivalence leg). OQ5 RATIFY as standing form — with the boundary note below.

## Per-AC
AC1 PASS · AC2 PASS · AC3 PASS (membership 1650→1654 exactly the 4 declared pins; belt dead letter at delivered — env-leak green is the kill-proof; D9 dropped on the spec's cold proof, control clean) · AC4 PASS (idiom embedded verbatim in serial-parity/suite-par/env-leak; MISS→HIT→invalidate→MISS demonstrated; judge HITs at base) · AC5 PASS (timeouts 2400/900/900/900/600/600/120 declared; every wall within budget at both arms; this judge session itself demonstrated the frozen arithmetic: cold delivered battery ≈ 245s + k·45s vs the 22–29min I102 baseline) · AC6 PASS with finding (below): rig ec=0 private-server both arms; NBODY=1; TOOLS af3bf2d7…49a15 exact; params digest d4cc39c6…7b30 machine-matched; SESSION_GOLDEN_OK at both trees (verbatim frozen sg.rb); BODY 25b2d9e9…c1ced exact at the base checkout under the judge's own different-namespace seat, and the lane tree's request body BYTE-IDENTICAL to base's after tree-root normalization (machine diff) — the deliverable moves zero wire bytes; gems/** untouched; 11-sha byte-held; 2-path touch set exact.

## Findings (recorded for the driver/next spec — NOT lane defects)
J1 — wire-golden is cwd-dependent: the request body embeds the ABSOLUTE sandbox path; the gate's <SBX> gsub normalizes only the relative form, so `architect gate <iter> <lane>` at ANY worktree reds BODY by construction (measured e0a26063… at the worktree vs 25b2d9e9… at the checkout; bodies identical modulo the tree-root prefix; first exposed by this first worktree-cold wire run — the rehearsal ran at the checkout). Prediction on record: the I104 integrated tip at the integration checkout reads WIRE_GOLDEN_OK. Fix (next rig-bearing spec): normalize the absolute sandbox prefix or pin the gate cwd; pair OQ5's prefix with it — the private server inherits the GATE's env, so "gate-side hygiene" must cover cwd as well as env. J2 — judge process note: my first session-golden hand-run red was my own re-typed want literal (the exact "shas diff-checked never re-typed" trap); re-run with the mechanically extracted frozen script → green at both trees. No repo impact.

## Owed by the driver (integration is the driver's)
Integrate lane `core` → `project/schema-seam-parity`; then law (c)'s FIRST application (single-lane tree-identity proof, conditions i–iv) or the full cold re-gate — run either at the integration checkout (J1 makes a worktree re-gate red at BODY by construction); record which in the Verdict. The rehearsal cache at repos/tart remains valid for absent-arm legs only (fresh base at I105 ⇒ fresh keys by law).

T104-POST-INTEGRATE-PROOF (law c, first application; driver, 2026-11-21):
(i) single lane: core
(ii) merge-base --is-ancestor 29a0e01 438d70f -> 0
(iii) throwaway worktree at 29a0e01 + git diff 29a0e01 796b162 applied; git diff --cached --exit-code 438d70f -> EMPTY (tree-identical)
(iv) this record + judge verdict 4ec16fc (CONTINUE, AC1-6 PASS, OQ1-5 RATIFIED, F1-F3 ACCEPT)
RESULT: post-integrate re-gate SATISFIED BY PROOF; full battery not run.
