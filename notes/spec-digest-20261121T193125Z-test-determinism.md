# Spec digest — I103 test-determinism (2026-11-21T19:31Z)

Facts for the judge / the driver / the next spec. No narrative. (First
tart-driven loop; ENTRY 2 of the kb-port plan.)

## The frozen iteration

- Iteration: `test-determinism` (ordinal 103), arch file
  `architecture/I103-test-determinism.md`, freeze SHA
  **`673185796f7e6adfb9930b07e0fadc06f10f7f84`** (the AC re-record commit — the
  last contract-touching; freeze-record commit `ee6713b`; Builder Prompt append
  `74cf464`). Plan:
  `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` (rev6 `637f15f`;
  ENTRY 2; ENTRYs 3–8 remain). ONE lane `core`, repo **tart**, effort LARGE
  (≈250 classified sites / 35 files; the lanes block froze the 35-path touch
  set). Provisioning had NOT materialized a worktree at digest time (freeze
  records base_sha at provision — the I102 flow).
- **Base:** repos/tart @ **`d566312`** = the integrated tip on the standing
  owner PR branch `project/schema-seam-parity` (base `3e3b8a2` + I102 squash
  `72e7209` merged). Porcelain empty at spec time. NO PUSH. **Integration
  should go `--into project/schema-seam-parity`** (the standing I98–I102
  convention — do NOT mint a custom `project/test-determinism` branch; I102's
  custom branch was a recorded deviation, harmlessly discarded).
- Rehearsal stamp: `build/rehearse/I103-test-determinism-20261121T122352.377328.md`
  — **6 GREEN / 1 RED / 0 BROKEN / 0 EMPTY**. The RED is `census` for exactly
  its declared reason (C1 = 170 `wait_until` lines at base ≠ 0) — the I82-shape
  declared-RED, the deliverable-only arm. Static-analyzer notes ("no path
  operand", "unsupported flag(s): v") are the known informational limits
  (I91–I102 precedent). All 7 gate bodies pre-verified cold BEFORE
  `architect rehearse` (the I95/I96 law): extracted via `/tmp/t103-gates/
  extract.py` (the I102 extractor), `sh -n`, then run at repos/tart.
- The 7 gates: `census` (DELIVERED-ONLY, AC1), `seams` (two-arm, AC2), `suite`
  (retry law, AC3, timeout: 3000), `flakes` (two-arm D9 replay, AC4),
  `load-probe` (two-arm 18 legs under 4 spinners, AC5, timeout: 1500),
  `wire-golden` (single literals both arms, AC6), `scope` (35-path allow list +
  11-file frozen-neighbor sha table, AC6).

## Spec-time measurements (all at base `d566312`, this session, PATH contract held)

- Cold suite: **1650 runs / 11890 assertions / 0F / 0E / exactly 5S / ec=0**,
  wall 266 s quiet, 264–272 s loaded (assertions NEVER pinned; runs/F/E/S are).
- THE CENSUS (the deliverable's spine, frozen in the Specification):
  - **C1** `git grep -n 'wait_until' -- test/` = **170 lines / 21 files** =
    2 `wait_until` defs (test_helper:11, loop_test:306) + 147 calls +
    2 `wait_until_bounded` defs (subagents_e2e:470, architect_loop:861) +
    19 bounded calls. (`rg` substring count == git grep count.)
  - **C2** statement sleeps `git grep -nE '^[[:space:]]*sleep([[:space:](]|$)'
    -- test/` = **83 lines / 26 files** (rg `\bwait_until\b`-style equivalence
    verified; string-payload sleeps are NOT in this probe).
  - **C3** hand-rolled walls `git grep -nE 'deadline = (Process\.clock_gettime|
    monotonic)' -- test/` = **44 lines / 18 files** (file-local `wait_for`/
    `wait_owned_terminal`/`wait_pid_gone`/`join_run`/settle helpers + inline
    loops — the plan's headline under-counted these).
  - End state (frozen): C1 = 0 + the strings `condition never satisfied` gone;
    C2 = exactly the 18-line survivor map; C3 = exactly the 5-line survivor
    map (e2e PARENT_DEADLINE, parallel_runner worker-watchdog, 3 harness caps).
- The D9 replay, deterministic: `env -u BUNDLE_GEMFILE … bundle exec ruby
  -Itest -rrake/rake_test_loader test/session_succession_test.rb
  test/models_listing_test.rb --seed=41358` → **21 runs / 0F / 2E / exactly 2
  `undefined method 'async'`** at base (seeds 1/2 also red; seed 3 green —
  class order flips). THE absent-arm proof in the `flakes` gate.
- Wire battery at base (canonical cwd): BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  NBODY 1, TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`,
  parameters digest `d4cc39c6…7b30`; SESSION_GOLDEN_OK. (BODY/TOOLS now ONE
  literal set for BOTH arms — the tip already carries I102.)
- Standalone family literals (no `-W0`): launcher 13/62, listing 11/19, chat
  272/1348 (~16 s), belt 6/32, ask 10/64, intercom 28/269 — all 0F/0E/0S.
- Frozen-neighbor shas (11 files) measured fresh and frozen in the scope gate.
- Load probe at base: 18 legs (6 files × seeds 52247/1001/41358) under 4
  CPU spinners — ALL GREEN at base this session (the synthetic 4-spinner load
  did NOT fire the launcher flake; real contention is storm-shaped). The
  absent arm records, never asserts; the delivered arm asserts 18/18.

## Verification commands actually used (exact, tested this session)

- House suite (PATH contract): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -)` then `env -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test` (cwd a tart
  checkout). Standalone: same prefix, `bundle exec ruby -Itest test/<file>.rb`.
  **NEVER `-W0`** (see discovery 1).
- Multi-file: `… bundle exec ruby -Itest -rrake/rake_test_loader <files>
  --seed=N` (see discovery 2).
- Census probes: C1/C2/C3 above (git-grep forms — `rg` agrees on C1/C2; use
  the git forms, they are what the gates run).
- Gate-block pre-verification (the I95/I96 law): `/tmp/t103-gates/extract.py
  <arch-or-scratch-md> <outdir>` (rfind the LAST ```gates fence; `- id:`
  blocks; dedent `cmd: |-` by 4), `sh -n` each, then `sh <gate>.sh` cold at
  repos/tart. YAML-parse the fence BEFORE `architect section
  acceptance-criteria` (the I102 law — it caught nothing this time because the
  parse was run first; per-block parse if the crude full-fence slice errors).
- Sections: `architect section test-determinism
  grounds|specification|acceptance-criteria --from tmp/t103-spec/<file> -m "…"`;
  prompt `architect section test-determinism prompt --append --lane core
  --from build/I103-test-determinism/prompt-core.md -m "…"`.
- Rehearse/freeze: `architect rehearse test-determinism --color never` (6/1),
  `architect freeze test-determinism --color never` (ec=0 on the fresh stamp;
  no --skip-rehearse).
- Run the CLI as `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock env -u
  BUNDLE_GEMFILE architect …` (the standing harness-shell leak).

## Repo seams this iteration touches or discovered

- Touching (the 35-path frozen set): six lib seam files — `render/chat.rb`
  (L1 surface funnels incl. `merge_listing` — the launcher flake's merge),
  `core/loop.rb` (L2 draw/tick/stop), `subagents/manager.rb` (L3 run-record
  lifecycle + watcher reap/notify), `subagents/supervisor.rb` (L4 pending/
  attention/reply writes), `session_sink.rb` (L5 flusher quiescence),
  `tui.rb` (L6 SignalGuard) — plus test_helper (the `await`/`Gate` helpers,
  WEDGE_BELT_S 60/300), 25 test files, 3 support files.
- Discovered (mechanisms): `Render::Chat` already has the `clock:` Proc seam
  (the injected-clock precedent) and `Models::Listing.fetch` the `on_result:`
  callback form (the merge path is event-shaped); every observed surface
  already holds a Mutex (`chat`/`manager`/`channel`/`sink`/`loop`/`SignalGuard`)
  — the seam rides the EXISTING locks (broadcast-under-lock = no missed
  wakeups; predicates evaluate OUTSIDE the lock — MRI Mutexes are
  non-reentrant). `lib/tart/hooks.rb` deliberately NOT seamed (predicates
  convert to channel/manager state). `MockLLMServer` is shared with
  `gems/tui-split-rig` — additive-only.
- Discovered (defect-adjacent): `lib/tart/mcp/client.rb:173 def await_response`
  and `manager.rb:814 def await_exit` — the reason the load-probe's arm
  detection uses the unique `WEDGE_BELT_S` sentinel instead of grepping
  `def await` (the rehearsal's scope-asymmetry check flagged the prefix
  match). The suite can still hit the I101 900 s transient-contention HANG
  class under storms (hit once this session during gate pre-verification) —
  not retryable under the law (a hang is not a red); the suite gate's
  `timeout: 3000` absorbs ONE hang + 4 attempts; two hangs = environmental,
  judge adjudicates on the transcript (the I101 precedent).

## House conventions the next spec must honor

- Carried (I88–I102 digests): /bin/sh no `set -e`; NEVER nohup; builders never
  commit/stage; itemize-and-defend; sentinel echo + stdout_match; two-arm
  `"<ID>_OK arm=absent|delivered"`; NO `case` inside `$( )`; mktemp-only gate
  scratch (`/tmp/t103*` this era); untracked-scratch exemption `^t[0-9]`;
  64-char shas diff-checked never re-typed; extraction targets the LAST
  ```gates fence; lane-branch scope globs SUFFIX-TOLERANT; the absent arm RUNS
  the defect shape; small run-count greps anchored `^ *N runs, `; heredoc
  bodies at cmd-indent in the YAML; never pin assertion counts; long gates
  declare explicit `timeout:`.
- NEW this session: (1) **NEVER `-W0` on test legs** — it silences `Kernel#warn`
  and deterministically reds interrupt_delivery_belt's escalation pin (measured:
  29 vs 32 assertions). (2) **Multi-file minitest runs need
  `-rrake/rake_test_loader`** — positional file args are FILTERS (the second
  file contributes ZERO runs, silently). (3) **Arm-detection sentinels must be
  unique strings** (WEDGE_BELT_S), not method-name greps that prefix-match lib
  methods. (4) **Census greps use the git-grep forms** (rg and git grep agree
  on C1/C2; C3 was mis-summed by hand once — always `uniq -c | awk` the map,
  never add by eye). (5) The suite gate carries BOTH one-known-retry classes
  at the absent arm (LauncherSmokeTest/work-condition + ModelsListing/async);
  at I103's delivered arm both are structurally dead — **the next spec's suite
  gates can drop BOTH laws once I103 lands** (verify: the census gate's C1=0
  + the flakes replay green). (6) The belt discipline: event waits carry a
  generous wedge-guard belt (60 s / 300 s real-child) via
  `ConditionVariable#wait(mutex, belt)` — a failure mode, never a sync
  mechanism; helpers must not introduce `deadline = …` lines (census purity).

## Decisions taken (one-line reasons)

- D1 the classification vocabulary A–G+M — the plan's (a)/(b)/(c) made
  mechanical: A lib-seam, B test-gate, C blocking primitive, D structural
  quiescence, E timing letter, F workload, G harness pacing, M measurement.
- D2 the state-signal seam (uniform `state_version`/`wait_state_change`/
  `signal_state_change` on SIX lib files, broadcast under the existing locks)
  — additive observability per the plan's letter; the version check makes
  missed wakeups impossible; reversibility frozen.
- D3 `await` + `Gate` helpers replace `wait_until` everywhere; the helper
  vocabulary avoids the `wait_until` substring so the census is machine-clean.
- D4 the belt is a wedge guard (60/300 s), not a sync mechanism — the owner
  law outlaws budget-SYNCHRONIZATION, not loud failure bounds; a belt firing
  is a defect report.
- D5 both retry classes ride the suite gate's absent arm — the plan's binding
  law names only LauncherSmokeTest, but base still carries D9's ModelsListing
  class (2-in-5 shuffles; attempt 1 of this session's first suite-gate
  pre-verify hit it) — without the carry the absent arm flakes fatally.
- D6 the census gate is DELIVERED-ONLY (declared-RED at base) — the I82-shape
  proof that the family is REALLY gone, not arm-branched away.
- D7 C = structural quiescence for non-event proofs (grace sleeps die):
  stop+join the producer / await idle — a non-event can't be awaited, it must
  be made impossible by construction.
- D8 MockLLMServer additive-only (the rig shares it); parallel_runner,
  render_perf_probe, mcp_echo_server declared out-of-family/letters and
  UNTOUCHED (I84/I58 surfaces; the echo sleep tool is the subject).
- D9 no CHANGELOG entry (the seams are inert without a waiter — no
  user-visible behavior change).
- D10 the load probe = 6 single-file family legs × 3 seeds under 4 spinners —
  single-file because of discovery 2; absent arm records (the class may not
  fire under synthetic load), delivered arm asserts 18/18.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D5 (the composed retry law at the absent arm; the plan's
   "anything else fatal" preserved for every other class).
2. OQ 2 — ratify the survivor lists (the declared E/F/G letters + the
   out-of-family calls on parallel_runner/render_perf_probe/mcp_echo_server).
3. OQ 3 — ratify D4 (the belt discipline).
4. OQ 4 — ratify D2/D3 (the six-file seam inventory, uniform vocabulary,
   reversibility).
5. Watch: the builder may discover a wait site whose ONLY observable is a real
   child's un-instrumentable behavior — the spec routes those to C (pipe/
   waitpid/setpgid) or a declared letter; a silent third option is a defect
   (the report's per-site table reconciles 170/83/44).
6. Watch: the C3 survivor count is exactly 5 — if the builder's belt helper
   needs a clock line it MUST avoid the `deadline = ` shape (D4's note).
7. Watch: Gemfile.lock self-checksum heal (the standing class) at the lane
   worktree's first `bundle exec` — restore base bytes, re-run scope, record.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I103-test-determinism/prompt-core.md`** (header with hazards +
  exact verification commands; the frozen Specification body embedded verbatim
  from `tmp/t103-spec/specification.md` minus its top-level heading — zero
  `## ` headings in the scratch, the I101 cosmetic lesson; the report
  requirement as a bold label), recorded into the arch file Builder Prompt
  section via `architect section test-determinism prompt --append --lane core`
  (commit `74cf464`). The driver copies it to
  `build/I103-test-determinism-core/prompt.md` for stdin dispatch and sets
  effort LARGE.
- Section scratch sources: `tmp/t103-spec/{grounds,specification,acceptance}.md`
  (the arch file at `6731857` is authoritative). Gate bodies + the extractor at
  `/tmp/t103-gates/`; suite logs `/tmp/t103-suite-base.log`,
  `/tmp/t103-fam.log`; scratch work dirs `build/I103-test-determinism/`.
- Post-landing follow-ups (outside the loop, the plan's standing list): the
  owner lands the PR; ENTRY 3 (`gate-velocity`) specs next on I103's tip and
  inherits the load-proof suite (its parallel-runner promotion names ENTRY 2 as
  its precondition); the I102 post-integrate re-gate HOLD revisits after
  ENTRY 3 per the owner ruling.
