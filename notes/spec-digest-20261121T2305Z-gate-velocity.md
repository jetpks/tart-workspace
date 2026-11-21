# Spec digest — I104 gate-velocity (2026-11-21T23:05Z)

Facts for the judge / the driver / the next spec. No narrative. (First
tart-driven loop; ENTRY 3 of the kb-port plan; ENTRY 2's digest is
`notes/spec-digest-20261121T193125Z-test-determinism.md`.)

## The frozen iteration

- Iteration: `gate-velocity` (ordinal 104), arch file
  `architecture/I104-gate-velocity.md`, freeze SHA
  **`b50ca83aaa3cde363810e28c35404ff6c5b29999`** (the AC re-record commit
  `b50ca83`; sha-record commit `fe2d5d4`). Plan:
  `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` (rev7
  `3af1504`; ENTRY 3; ENTRYs 4–8 remain). ONE lane `core`, repo **tart**,
  effort MEDIUM, touch set EXACTLY `test/test_helper.rb` +
  `test/env_hermeticity_test.rb` (NEW, exactly 4 pins; membership
  1650 → 1654).
- **Base:** repos/tart @ **`29a0e01`** = the I103 integration merge on
  `project/schema-seam-parity` (base `3e3b8a2` + I102 squash `72e7209` +
  I103 lane merge `d5f062b`). Porcelain empty at spec/freeze time.
  **Integration goes `--into project/schema-seam-parity`** (standing
  I98–I103 convention). NO PUSH.
- Rehearsal stamp (fresh, the freeze rode it):
  `build/rehearse/I104-gate-velocity-20261121T155413.398891.md` —
  **6 GREEN / 1 RED / 0 BROKEN / 0 EMPTY**; the RED is `helper-units` for
  exactly its declared reason (the pins file absent — declared-new). An
  earlier rehearsal (154422) caught a REAL authoring defect — see
  discoveries. All 7 gate bodies pre-verified cold BEFORE rehearse
  (extracted via `/tmp/t104-gates/extract.py`, `sh -n`, then run at
  repos/tart @ 29a0e01).
- The 7 gates: `serial-parity` (equivalence + budgets; timeout 2400),
  `suite-par` (parallel suite + the binding retry belt; 900),
  `parallel-repeat` (3× determinism; 900), `env-leak` (self-laden parallel
  suite, two-arm; 900), `helper-units` (delivered-only pins; 600),
  `wire-golden` (private-tmux prefix + carried literals; 600), `scope`
  (2-path + 11-sha table; 120).

## Spec-time measurements (all at base `29a0e01`, this session, UNDER LOAD —
## load average 3.4–4.6; label them under-load)

- Serial suite (scrubbed seat): **1650 runs / 0F / 0E / exactly 5S / ec=0,
  wall 253 s** (rehearsal leg read 253 s; pre-verify 244 s; assertions
  11922–11927, never pinned).
- Parallel `rake test:par` (8 workers): **45.5–46.6 s across 6 runs**;
  every one `PARALLEL_OK runs=1650 failures=0 errors=0 skips=5 workers=8`
  + `COVERAGE_OK runs=1650 enum=1650`. 5.5× serial.
- Laden parallel at base (driver-five `TART_PROVIDER=zai TART_MODEL=glm-5.3
  TART_REASONING_LEVEL=high TART_SESSION_FILE TART_SESSION_ID`):
  `PARALLEL_FAIL failures=1 errors=0 skips=5` in 88–89 s — exactly the
  launcher listing test (`event never arrived: the listing fetch to arrive`,
  belt 60 s), `COVERAGE_OK` intact, worker-attributed. `TART_PROVIDER=zai`
  ALONE → instant `Dry::Struct::Error` at `lib/tart/models.rb:287`.
- D9 order-flake COLD-DEAD at base: seed-41358 two-file rake-loader replay
  = **21 runs / 0F / 0E** (I103's teardown fix is in base). I104's gates
  dropped the D9 retry arm on THIS proof (the plan's operational note 1).
- Wire at base: WITHOUT isolation the rig reds (rig ec=1, 6
  unknown-candidates incl. `+[Extensions] herdr-agent-state`); WITH
  `TMUX_TMPDIR=<scratch>`: rig ec=0, classes `{parity-run-path: 2,
  footer-provider-prefix: 2}`, BODY `25b2d9e9…c1ced` / NBODY 1 / TOOLS
  `af3bf2d7…49a15` / params `d4cc39c6…7b30` / SESSION_GOLDEN_OK — all exact.
- Cache law live: the 300 s serial-parity gate re-runs in **0.13 s** via
  CACHE_HIT on both legs after one cold store.

## Verification commands actually used (exact, tested this session)

- The measurement prefix (PATH contract + seat scrub — EVERY suite-bearing
  command): `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -)` and `U=$(env | grep '^TART_' | cut -d= -f1
  | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n'
  ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test` (serial) / `… rake test:par`
  (parallel). NEVER `-W0`.
- Gate-block pre-verification (the I95/I96 law): `/tmp/t104-gates/extract.py
  <scratch-md> <outdir>` (the I102/I103 extractor shape), `sh -n`, then run
  at repos/tart. YAML-parse the fence with `ruby -ryaml` BEFORE
  `architect section` (system python3 has NO yaml module — use ruby).
- Sections: `architect section gate-velocity
  grounds|specification|acceptance-criteria --from tmp/t104-spec/<file> -m
  "…"`; prompt: `architect section gate-velocity prompt --append --lane core
  --from build/I104-gate-velocity/prompt-core.md -m "…"`. Re-recording a
  section pre-freeze is fine (this session: spec + AC re-recorded once).
- Rehearse/freeze: `architect rehearse gate-velocity --color never`,
  `architect freeze gate-velocity --color never` (ec=0 on the fresh stamp;
  no --skip-rehearse).
- Run the CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` then `architect …`
  (BUNDLE_GEMFILE must be UNSET in the shell, not just `env -u` on one
  invocation, when piping section commands in sequence).

## Repo seams this iteration touches or discovered

- Touching: `test/test_helper.rb` (the require-time `TART_*` scrub:
  `SEAT_SCRUB_EXEMPT = [TART_TEST_JOBS, TART_E2E_SPACE]`,
  `Tart::Test.scrub_seat_env!` / `restore_seat_env!` / `SEAT_TART_ENV`,
  ONE file-scope call) + `test/env_hermeticity_test.rb` (4 pins). ZERO lib
  change (sha-pinned: models.rb / settings.rb / identity.rb / herdr.rb /
  bin/tart).
- Discovered — **the tmux-server env leak (NEW finding, resolves the I103
  verdict's owner-backlog item)**: the standing tmux SERVER's global env
  (`tmux show-environment -g`: HERDR_ENV=1, HERDR_SOCKET_PATH, TART_MODEL…)
  leaks into every rig pane (`tmux new-session` inherits the SERVER's env,
  not the client's; rig runner.rb:153) → the tart child boots with
  `Herdr.enabled?(ENV)` true (bin/tart:437) → the MOTD `[Extensions] tier →
  the rig's unknown-candidate reds. Fix is GATE-SIDE ONLY:
  `TMUX_TMPDIR=$(mktemp -d /tmp/t104tm.XXXXXX)` on the rig invocation (a
  private server booted from the gate's own env) + `tmux -S
  "$TM/default" kill-server` after. EVERY future rig-bearing gate on this
  machine should carry the prefix. The rig itself is untouched.
- Discovered — the leak mechanism for lever (e): ambient `TART_*` beats the
  staged fixture through `Settings.resolve_setting` /
  `Models.resolve_boot_model` env tiers (env > file > default); the driver
  seat (and any tart-subagent seat — the SPEC seat too) exports the
  namespace. A base-class `setup` scrub would silently miss suite files
  that define their own `setup` without `super` — hence require-time.
- Carried seam knowledge: the runner's failure attribution prints
  `failing worker=N log=<path>` (the worker logs live under the runner's
  mktemp scratch and SURVIVE the run — greppable from gates);
  `PARALLEL_OK … wall=NN.Ns` is a FLOAT (parse the integer part);
  `TART_TEST_JOBS` out-of-range refuses before any spawn (suite pins it).

## House conventions the next spec must honor

- Carried (I88–I103): /bin/sh no `set -e`; NEVER nohup; builders never
  commit; itemize-and-defend; sentinel echo + stdout_match; two-arm
  `<ID>_OK arm=absent|delivered`; NO `case` inside `$( )`; mktemp-only gate
  scratch (`/tmp/t105*` next era; repo-cwd `t104cache*` covered by the
  standing `^t[0-9]` exemption); 64-char shas diff-checked; extraction
  targets the LAST ```gates fence; lane scope globs SUFFIX-TOLERANT
  (`lane/*<slug>*`); small run-count greps anchored `^ *N runs, `; heredoc
  bodies at cmd-indent; never pin assertion counts; long gates declare
  explicit `timeout:`; NEVER `-W0`; multi-file legs need
  `-rrake/rake_test_loader`.
- NEW this session: (1) **A shell FUNCTION cannot be used as a command
  prefix** (`laden_prefix bundle exec …` ran `env` with no command → an env
  DUMP and ec=0 in 0.04 s — the first env-leak pre-verify caught it); inline
  the env in every leg. (2) **The cache/porcelain digest must exempt its own
  scratch** (`grep -vE '^\?\? t[0-9]'` before `shasum`) — a repo-cwd cache
  dir's first written file otherwise flips the digest between store and
  re-read (the first rehearsal's serial-parity RED; git does not list EMPTY
  untracked dirs, so the flip lands exactly on the first store). (3) **The
  runner's wall literal is a float** — `wall=\([0-9]*\)\.[0-9]*s$`. (4) The
  gate-economy LAWS this entry froze (parallel-first with the measurement
  prefix; absent-arm cache with the salt discipline; conditional single-lane
  post-integrate; declared per-arm budgets) — the Specification §(a)–(d) is
  the standing text; serial `rake test` stays canonical wherever a frozen
  golden pins it. (5) The one-known-retry belt for the LauncherSmokeTest
  class is DEAD LETTER once the scrub lands (the env-leak delivered arm is
  the kill-proof); the D9 arm was dropped on this spec's own cold proof.
- Driver conventions recorded by the laws: `T104_CACHE=<space-shared dir>`
  MAY be exported to share absent-arm transcripts across trees
  (rehearsal-at-checkout → judge-at-worktree); the default is per-tree
  (`$PWD/t104cache`). The post-integrate re-gate for THIS iteration should
  apply law (c) (single-lane tree-identity proof) or run the full cold
  battery — recorded in the Verdict either way. The I102 post-integrate
  re-gate HOLD can be revisited once the scrub lands (its blocker was the
  driver-env leak; after landing, the driver's own runs are clean).

## Decisions taken (one-line reasons)

- D1 require-time scrub in test_helper (not base-class setup) — subclass
  setups shadow without `super`; load-time covers serial + every worker.
- D2 exempt exactly TART_TEST_JOBS + TART_E2E_SPACE — the harness keys; the
  rest of the namespace is the leak trigger ("the namespace is the
  trigger", the finding).
- D3 the scrub is the ONLY repo change; the launcher/family files stay
  byte-identical (sha-pinned) — the fix is structural, not per-test.
- D4 exactly 4 pins (removal, exemption, snapshot/restore, staged-catalog-
  wins) — membership growth declared at exactly +4 (1654 delivered).
- D5 lever (a) promotion = a standing LAW + this battery's demonstration
  (serial-parity equivalence at both arms); the serial literal stays
  canonical where golden-pinned.
- D6 lever (b) cache = key (base sha + exempted porcelain digest + salt),
  per-tree default, T104_CACHE opt-in, delivered arms never cached, cross-
  iteration forbidden, HIT/MISS always printed.
- D7 lever (c) = the four-condition tree-identity proof; any failure → full
  cold re-gate, no judgment calls.
- D8 lever (d) = the measured wall table + explicit per-gate timeouts
  (serial ≤450, parallel ≤150 budgets; 2400/900/900/900/600/600/120
  declared).
- D9 the TMUX_TMPDIR private-server prefix on the wire gate — the rig is
  seat-dependent through the shared tmux server; gate-side env hygiene only
  (the plan's rig-untouched constraint holds).
- D10 no load-probe carry — a `rake test:par` run IS the suite under 8-way
  self-contention (green ×6 measured at base); I103's load-probe stays in
  I103's frozen battery.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify D1/D2 (the require-time seat + the exempt list).
2. OQ 2 — ratify D6 (the cache law: key components, per-tree default +
   T104_CACHE, salt discipline, never-delivered, never-cross-iteration).
3. OQ 3 — ratify D7 (the conditional post-integrate law; its first
   application is this iteration's own post-integrate arm).
4. OQ 4 — ratify D5 (parallel-first as the standing default; serial stays
   canonical where pinned).
5. OQ 5 — ratify D9 (the TMUX_TMPDIR prefix as the standing form for
   rig-bearing gates).
6. Watch: the builder may find a suite test that legitimately reads ambient
   `TART_*` beyond the exempt two (none found in the spec-time census —
   e2e's TART_E2E_SPACE read is the one deliberate case, exempted).
7. Watch: the empty-untracked-dir porcelain subtlety affects ANY future
   gate that recomputes a porcelain digest — the exemption form is the
   house pattern now.
8. Watch: Gemfile.lock self-heal at the lane worktree's first bundle exec
   (the standing class) — a dirty lock is a cache MISS by law (safe
   direction); restore base bytes, never commit.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I104-gate-velocity/prompt-core.md`** (header with hazards —
  INCLUDING "your seat may be TART-laden" — + the exact measurement-prefix
  commands; the frozen Specification body embedded verbatim from
  `tmp/t104-spec/specification.md` with every heading downshifted `##`→`###`
  (the I101 zero-`##`-headings lesson); the report requirement as a bold
  label), recorded into the arch file Builder Prompt section via
  `architect section gate-velocity prompt --append --lane core` (commit
  `7944f42`). The driver copies it to
  `build/I104-gate-velocity-core/prompt.md` for stdin dispatch and sets
  effort MEDIUM.
- Section scratch sources: `tmp/t104-spec/{grounds,specification,acceptance}.md`
  (the arch file at `b50ca83` is authoritative). Gate bodies + the
  extractor at `/tmp/t104-gates/`; measurement logs `/tmp/t104/*.log` and
  `/tmp/t104/par-*.log`; rehearsal stamps 154422 (caught the digest defect)
  + 155413 (the freeze stamp); scratch work dirs `build/I104-gate-velocity/`
  and `repos/tart/t104cache/` (the live cache — safe to keep or wipe; a
  wipe merely forces cold MISSes).
- Post-landing follow-ups (outside the loop): the owner lands the PR;
  ENTRY 4 (`resize-reweave`) specs next on I104's tip; the I102
  post-integrate re-gate HOLD revisits after this landing (its blocker was
  the leak this entry kills); the tmux-server env finding is owner-backlog
  adjacent (the I103 verdict's "restage or pin" item — the gate-side
  prefix resolves it for gates; a rig-side fix stays the owner's call).
