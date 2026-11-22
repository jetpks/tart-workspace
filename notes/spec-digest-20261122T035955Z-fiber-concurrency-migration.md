# Spec digest — I107 fiber-concurrency-migration (2026-11-22T03:59Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 6 — the concurrency law's sweep; ENTRY 5's digest is
`notes/spec-digest-20261121T1915Z-grep-idiomatic-async.md`; ENTRY 4
`resize-reweave` stays PARKED-FROZEN and re-rehearses at the then-current
base per the I95 cold law on unpark.)

## The frozen iteration

- Iteration: `fiber-concurrency-migration` (ordinal 107), arch file
  `architecture/I107-fiber-concurrency-migration.md`, freeze SHA
  **`e6f5b1cb02b31345ed4ac36078d2f189e98d126c`** (the amended freeze — see
  the lane-plan amendment below; the pre-amendment freeze was `da68e76`).
  Plan: `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` rev10
  (`6c545db`) + `29afc13`. ONE lane `core`, repo **tart**, effort HIGH,
  touch set = the 25-path Lane plan fence (20 lib closed-set + test_helper +
  mock_llm_server + mock_ingest_server + the `test/**/*_test.rb` OQ5
  latitude + CHANGELOG.md).
- **Base:** repos/tart @ **`b72095d`** = the I106 integration merge on
  **`project/test-infra-trilogy`** (PR #28 open — owner-urgent, this sweep
  is on its critical path). Integration goes `--into
  project/test-infra-trilogy`. NO PUSH.
- **The lane-plan amendment (the I98 precedent, judge-verifiable):** the
  original freeze omitted the ```lanes fence; the CLI refuses post-freeze
  section re-records. Fixed by an APPEND-ONLY file amendment (exactly 40
  insertions, 0 deletions — `git diff --stat` at the amendment) inserting
  `## Lane plan` before `## Acceptance Criteria`, then `architect freeze
  --force` → `e6f5b1c`. If the next iteration hits the same refusal, that is
  the mechanism — or simply put the Lane plan in the Specification scratch
  BEFORE the first freeze (the I106 shape; this omission is the defect
  class).
- Lane provisioned: `build/I107-fiber-concurrency-migration-core/wt` @
  branch `lane/I107-fiber-concurrency-migration-core` (at `b72095d`,
  porcelain clean). The driver dispatches (NOT spec-side).
- Rehearsal stamp (fresh, both freezes rode one): the pre-amendment stamp
  `build/rehearse/I107-fiber-concurrency-migration-20261121T204925.231981.md`
  — **7 GREEN / 2 RED / 0 BROKEN / 0 EMPTY**, exactly the declared vector
  (REDs: `census` — the end-state literals absent at base, SPAWN=16 vs
  want 1; `belt-matrix` — exactly the `belt_vocabulary` leg). The
  `--force` re-freeze changed ONLY the appended lane plan (the gates
  region byte-identical — the rehearsal stands).
- All 9 gate bodies pre-verified cold BEFORE rehearse (extracted via
  `ruby /tmp/t107/extract.rb`, `sh -n`, then run at repos/tart @ b72095d;
  battery logs `/tmp/t107/gate-*.log`).
- The 9 gates: `census` (120), `belt-matrix` (120), `suite-par` (two-arm
  parallel + the McpTest one-known-retry absent-arm law, 900),
  `serial-parity` (delivered-only equivalence, 900), `env-leak` (laden
  parallel + launcher-laden, 600), `load-probe` (D9 replay + 2 spinners ×
  2 legs, 1200), `reactor-hygiene` (manager/sink/kernel probes, 300),
  `wire-golden` (the I106 body carried re-era'd t107, 600), `scope`
  (21-sha stays-intact + closed lib set + exemption comments, 120).

## Spec-time measurements (all at base `b72095d`, this session, UNDER LOAD
## — load 4+; label them under-load)

- Parallel `rake test:par` (8 workers): **`PARALLEL_OK runs=1655
  failures=0 errors=0 skips=5`** — green in 2 of 3 runs (44.1/43.1 s);
  assertions 11944–11958 vary — NEVER pinned. Serial: **1655 / 0F / 0E /
  exactly 5S** (~320 s under load). D9 seed-41358 replay: 21 runs / 0F/0E.
- **NEW base flake found + characterized (the suite gate's retry law):**
  parallel-under-load can fail
  `Tart::McpTest#test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins`
  with `JSON::ParserError … at line 1 column 4097` — the test's await
  predicate is `!chunks.join.empty?` (FIRST chunk) but the env-dump line
  spans TWO 4096-byte pipe chunks; under load the parse runs between them
  (1 occurrence in 2 cold parallel runs; standalone mcp_test green ×3).
  The builder's fix (await the FULL newline-terminated line; same name,
  same assertions) is frozen in the Specification's belt-rework section;
  the absent-arm retry law covers exactly this class until delivered.
- Wire at base (private tmux server): BODY `25b2d9e9…c1ced` / NBODY 1 /
  TOOLS `af3bf2d7…49a15` / params `d4cc39c6…7b30` / SESSION_GOLDEN_OK —
  all exact (5 s).
- The lib census at base: SPAWN (Thread.new et al.) = 16 lines incl. the
  sink comment line; Thread.current = 5; Mutex.new = 15 sites; CV = 14
  lines; bare Queue.new = 4. End-state literals: SPAWN=1 (poller only),
  TCUR=0, MUTEX=2 (file_mutation_queue only), CV=0, QUEUE=0, C1=0,
  C2≤19, C3≤5.

## Verification commands actually used (exact, tested this session)

- The measurement prefix (EVERY suite-bearing command, INLINED per leg):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste
  -sd: -)` and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`.
- Gate-block pre-verification: `ruby /tmp/t107/extract.rb
  <scratch-acceptance.md> /tmp/t107/gates` (the I106 ruby extractor shape),
  `sh -n` each, then run each at repos/tart. The extractor targets the
  LAST ```gates fence — keep exactly ONE fence in the scratch.
- Sections: `architect section fiber-concurrency-migration
  grounds|specification|acceptance-criteria --from tmp/t107-spec/<file> -m
  "…"`; prompt: `… prompt --append --lane core --from
  build/I107-fiber-concurrency-migration/prompt-core.md -m "…"`.
- Rehearse/freeze/provision: `architect rehearse fiber-concurrency-migration
  --color never`, `architect freeze fiber-concurrency-migration --color
  never`, (+ `--force` for the lane-plan amendment), `architect provision
  fiber-concurrency-migration`.
- Run the CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` (BUNDLE_GEMFILE unset in
  the shell for sequenced commands). Space-repo commits: `-c
  commit.gpgsign=false` if the gpg agent is slow (the standing trap).
- Probe scripts kept at `/tmp/t107/`: `wake_matrix.rb`, `lost_wakeup_stress.rb`
  (200 rounds), `belt_matrix.rb`, `hygiene_probe.rb` (== the frozen
  reactor-hygiene body), `dbg/cv_probe.rb` (CV fiber-park + trap ThreadError).

## Repo seams this iteration touches or discovered

- Touching: the 20 lib closed-set paths (the disposition table in the
  Specification is the binding per-site contract) + the belt trio +
  re-authored test files + CHANGELOG. Everything else sha-frozen (the
  21-path stays-intact table incl. grep.rb `2105acc3…`, safe_execute
  `1bbeba35…`, the four exempt support files `eb95eccf…/f477d5c6…/
  92c11eab…/23bc524e…`).
- Discovered — **the wake-path matrix (THE load-bearing grounding, probes
  cited in the Grounds)**: `Thread::Queue#pop(timeout:)` parks a reactor
  FIBER cooperatively (a sibling timer runs during the park; expiry exact)
  and blocks a plain thread — one park vocabulary, every seat.
  **ConditionVariable#wait is ALSO fiber-park-aware on ruby 4.0.10** — the
  I103 helper's "CV#wait parks the THREAD" premise is stale; the
  `cooperative:` variant's death is safe. Same-thread cross-fiber queue
  push: 200/200 wakes, worst 1.4 ms (io-event 1.22.3, the I92-patched
  selector) — the `core/loop.rb:352-360` lost-wakeup claim measured-stale,
  but the frozen belt keeps BOTH ping paths (direct push +
  `Fiber.scheduler.push` ready-item — `Async::Notification::Signal`'s
  mechanism, async clone `lib/async/notification.rb`). Cross-thread wakes
  proven both directions. `Mutex#synchronize` from trap raises ThreadError
  (probed). `Async::Notification#signal` from a bare thread is a no-op
  with no waiters but would touch `Fiber.scheduler` (nil) with waiters —
  the queue push is the cross-thread ping, Notification is same-reactor
  only. `Async::Semaphore#wait` uses `Fiber.scheduler.transfer` — crashes
  at bare-thread seats (why file_mutation_queue keeps its Mutex).
- Discovered — **the poller is unbridgeable to fibers**: ratatui's
  `poll_event` = `rb_thread_call_without_gvl(…, None, …)` (events.rs
  :358-365) — no unblock fn; a fiber calling it wedges the reactor thread.
  The poller thread is BRIEF §4.1's adopted Design (b) + the two
  sanctioned cross-thread seams (`Async::Queue` + `SyntheticEvents.push`).
  The exemption is named in-file (scope gate checks the comment).
- Discovered — the disposable `Thread.new { @events << item }.join` per
  kernel signal (loop.rb:360) dies this entry (the V5 wake); the sink
  flusher (8 census lines) is the flagged flake surface (I106 watch #6).
- The session-sink Engine drive idiom (for probes/tests):
  `SessionSink.register(hooks:, env: {"TART_SESSION_SINK_HOST" =>
  "http://…"}, tuning:)` + `hooks.emit("session_start"…)` +
  `emit(:message_end…)` + `emit("session_shutdown")` — the shutdown hook
  is the bounded terminal flush. Manager probes: `Manager.new(cwd:, home:,
  identity:, hooks:, root: <staged>/.tart, env: {HOME, PI_API_KEY,
  PI_API_BASE})` + staged `<root>/agents/scout.md` + MockLLMServer.

## House conventions the next spec must honor

- Carried (I88–I106): /bin/sh no `set -e`; NEVER nohup; builders never
  commit; itemize-and-defend; sentinel echo + stdout_match; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t108*` next era); 64-char
  shas COPIED PROGRAMMATICALLY (this session's TOOLS literal flipped
  96f6→96f4 in transcription — caught by cold pre-verification, the
  I106 lesson repeated exactly; audit literals with a diff against the
  source arch file, never eyeball); extraction targets the LAST
  ```gates fence (ONE fence in the scratch); lane scope globs
  SUFFIX-TOLERANT; assertion counts never pinned; long gates declare
  `timeout:`; NEVER `-W0`; multi-file legs need `-rrake/rake_test_loader`;
  TMUX_TMPDIR private-server prefix + kill-server teardown; parallel-first;
  serial canonical.
- NEW this session: (1) **`grep -q 'runs=N failures=0 errors=0 skips=5'`
  NEVER matches** — PARALLEL_OK lines carry `assertions=N` between runs and
  failures; split into two greps (runs separately). (2) **A shell heredoc
  launcher written after an `echo … && cat` chain gets CONCATENATED onto
  the echo** — write launcher scripts with the write tool, not inline
  heredocs in compound commands. (3) **A normally-exited Ruby thread's
  `status` is `false`, NOT nil** — use `!th.alive?` in gate predicates.
  (4) **The rehearsal runs the ARCH FILE's recorded section, not the
  scratch** — every post-record scratch fix MUST be re-recorded
  (`architect section … acceptance-criteria --from …`) before rehearse;
  a rehearsal against a stale record falsifies the vector (caught: the
  first rehearsal read 6 RED on the pre-fix fence). (5) The Lane plan
  fence must be in the Specification scratch BEFORE the first freeze (the
  post-freeze path is the append-only + `--force` amendment, I98/I107
  precedent, `git diff --stat` proven append-only). (6) The
  belt-matrix/reactor-hygiene probe pattern: probes embedded as heredocs
  in gates must RESCUE their base-declared-RED legs (a ThreadError or an
  in-task assertion can kill the probe before the results table prints).
- Driver conventions: gate bodies at `/tmp/t107/gates/*.sh`; spec scratch
  `tmp/t107-spec/{grounds,specification,acceptance}.md`; prompt scratch
  `build/I107-fiber-concurrency-migration/prompt-core.md` (copy to
  `build/I107-fiber-concurrency-migration-core/prompt.md` for stdin
  dispatch; effort HIGH).

## Decisions taken (one-line reasons)

- D1 the poller thread = the ONE surviving Thread.new (the unbridgeable
  FFI poll + BRIEF §4.1's adopted design; OQ1).
- D2 file_mutation_queue's two Mutexes = the ONLY survivors (the three
  call seats; Semaphore crashes off-reactor; regular-file IO never parks
  a fiber; OQ2).
- D3 the belt bridge = queue-pop park + dual-path ping (works at every
  seat; both paths kept to honor the standing lost-wakeup claim; OQ3).
- D4 long-lived workers → host-reactor tasks; one-shot work self-gates
  via Sync (the I106 D1 gateway; tests Sync-wrap scenarios).
- D5 Mutexes are DELETED as cross-thread state collapses (not replaced) —
  the no-yield proof per funnel is a Builder Report requirement.
- D6 the machinery census (SPAWN/TCUR/MUTEX/CV/QUEUE) replaces the I106
  word-boundary total as the frozen probe — prose is not machinery; C2/C3
  get hard ceilings (19/5) + itemized deltas below (the I103 map lesson).
- D7 the McpTest chunk predicate defect (found this session) is fixed in
  this entry's belt rework; the absent arm carries the one-known-retry
  law for exactly that class (the D9 shape).
- D8 reactor-hygiene is a no-regression gate (green at base AND delivered)
  with base-measured sentinels — behavior preservation is the bar, the
  migration's mechanics are the census's job.
- D9 membership frozen at 1655/5 both arms; any pin added is declared and
  the literal moved mechanically (OQ6).

## Known unknowns / open questions for the judge

1. OQ1 — ratify the poller exemption (the law's "owner-ratified" vehicle).
2. OQ2 — ratify the file_mutation_queue Mutex exemption.
3. OQ3 — ratify the belt bridge (esp. keeping both ping paths).
4. OQ4 — ratify the C2/C3 ceiling+itemization law (19/5 held or itemized).
5. OQ5 — ratify the test-side rework latitude (Sync-wraps, actor→task).
6. OQ6 — ratify the 1655/5 membership freeze.
7. Watch: the suite-par absent arm's retry law is UNTESTED against a live
   occurrence (the flake fired once in 2 runs at spec time; the law's
   grep shape — worker-log Failure/Error scan minus the JSON::ParserError
   class — is mechanical but never exercised on a real retry).
8. Watch: the rehearsal's static analyzer notes (BSD-grep idiom warnings
   on reactor-hygiene/wire-golden/scope) are cosmetic — all three GREEN.
9. Watch: ruby is 4.0.10 on this box (mise) — the CV fiber-park fact is
   version-sensitive; the I103-era premise held on 4.0.9. If the ruby
   moves again, re-probe before trusting the belt's park matrix.
10. Watch: the trap-context leg of belt-matrix passes at base SLOWLY (the
    5 s belt + final predicate re-check) and fast at delivered — a
    wall-shape difference, not a pass/fail difference (deliberate).

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I107-fiber-concurrency-migration/prompt-core.md`** — header
  (lane identity, the 25-path touch set with the must-not-touch list, the
  V1–V5 vocabulary summary, hazards: D2 wedge, lost-wakeup, the I75 trap
  law, the sink flake surface, the sha-copy law, the inlined measurement
  prefixes, the McpTest flake fix, the 1655/5 membership) + the frozen
  Specification body embedded VERBATIM from `tmp/t107-spec/specification.md`
  via a programmatic copy (title + Objective hand-written in the header,
  the remainder `ruby`-appended byte-for-byte; headings audited: zero
  `##`-headings outside the scaffolding), recorded into the arch file's
  Builder Prompt section via `architect section … prompt --append --lane
  core` (commit `bad4479`, pre-amendment — the amendment added only the
  Lane plan, no prompt content). Lane provisioned by the spec session
  (`architect provision` → `build/I107-fiber-concurrency-migration-core/wt`,
  branch `lane/I107-fiber-concurrency-migration-core` @ `b72095d`); dispatch
  remains the driver's.
- Section scratch sources: `tmp/t107-spec/{grounds,specification,
  acceptance}.md` (the arch file at `e6f5b1c` is authoritative).
- Post-landing follow-ups (outside the loop): the owner lands PR #28 (this
  sweep + I102–I106 ride it); the BRIEF §4.1 "needs a mutex" letter is
  superseded by the concurrency law for everything past this landing — an
  owner-side BRIEF decision-log entry is the follow-up; ENTRY 7
  (`gfm-tables`) specs on this landing's tip.
