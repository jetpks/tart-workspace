# Spec digest — I106 grep-idiomatic-async (2026-11-21T19:15Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 5; ENTRY 4's digest is the I104 handoff
`notes/spec-digest-20261121T2305Z-gate-velocity.md`; ENTRY 6
`fiber-concurrency-migration` specs next on this landing's tip.)

## The frozen iteration

- Iteration: `grep-idiomatic-async` (ordinal 106), arch file
  `architecture/I106-grep-idiomatic-async.md`, freeze SHA
  **`3c0e4f9552d3052ef19cffbcd0c85a0c2d8a9bbe`** (the AC commit `3c0e4f9`;
  sha-record commit `7b3eaee`; Builder Prompt commit `2483ed9` — prompt
  append is post-freeze-legal). Plan:
  `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` rev10
  (`6c545db`) + `29afc13` (the socketry-clone grounds addendum). ONE lane
  `core`, repo **tart**, effort MEDIUM, touch set EXACTLY
  `lib/tart/tools/grep.rb` + `test/grep_deadline_test.rb` + `CHANGELOG.md`.
- **Base:** repos/tart @ **`438d70f`** = the I104 integration merge on
  **`project/test-infra-trilogy`** (PR #28 open — this entry is on its
  critical path, owner-urgent). Integration goes `--into
  project/test-infra-trilogy`. NO PUSH.
- Lane provisioned: `build/I106-grep-idiomatic-async-core/wt` @ branch
  `lane/I106-grep-idiomatic-async-core` (at `438d70f`, porcelain clean).
  The driver dispatches (NOT spec-side).
- Rehearsal stamp (fresh, the freeze rode it):
  `build/rehearse/I106-grep-idiomatic-async-20261121T185148.802120.md` —
  **5 GREEN / 2 RED / 0 BROKEN / 0 EMPTY**, exactly the declared vector:
  the REDs are `grep-units` (the on-task pin absent — declared-new) and
  `census` (the rework absent at base — grep.rb still ships the I102
  threads). All 7 gate bodies pre-verified cold BEFORE rehearse (extracted
  via `ruby /tmp/t106/extract.rb` — the I104 extractor shape in ruby;
  `sh -n`; then run at repos/tart @ 438d70f).
- The 7 gates: `suite-par` (two-arm parallel, absent arm at the BASE
  CHECKOUT via absolute path, 300), `serial-parity` (delivered-only par+ser
  equivalence, 600), `grep-units` (delivered-only 8-pin standalone, 300),
  `wedge-cold` (two-arm × both TERM modes, 300), `census` (forbidden tokens
  zero + lib=66 + Sync/with_timeout markers, 120), `wire-golden` (the I104
  body re-era'd t106, private tmux server, 600), `scope` (3-path touch set
  + 12-sha stays-intact table + Unreleased bullet, 120).

## Spec-time measurements (all at base `438d70f`, this session, UNDER LOAD —
## load 4+; label them under-load)

- Parallel `rake test:par` (8 workers): **`PARALLEL_OK runs=1654
  assertions=11943 failures=0 errors=0 skips=5 wall=41.9s`** (assertions
  11938–11947 vary run-to-run — NEVER pinned; runs/F/E/S stable). Serial
  `rake test`: **1654 runs / 11947 assertions / 0F / 0E / 5S, ~285 s** (the
  serial-parity gate's own legs; wall 4m49s total incl. the parallel leg).
- `test/grep_deadline_test.rb` standalone at base: **7 runs / 22
  assertions / 0F / 0E / 0S, wall 13.2 s**. Delivered wants EXACTLY
  **8** runs (the 7 frozen intents + the NEW on-task pin
  `test_deadline_fires_inside_a_reactor_task`) → suite 1654 → **1655**.
- Wedge probe at base (both TERM modes, TOOL_TIMEOUT_S=1): `WEDGE_RETURNED`
  + envelope prefix + `WEDGE_GROUP_CLEAN=yes` + `WEDGE_ELAPSED=3.0`
  (the thread watchdog's fixed 1+2 cadence; the fiber rework should return
  faster on honor-TERM — only the `< 11` bound is frozen).
- Wire at base (private tmux server): rig ec=0, BODY `25b2d9e9…c1ced` /
  NBODY 1 / TOOLS `af3bf2d7…49a15` / params `d4cc39c6…7b30` /
  SESSION_GOLDEN_OK — all exact, wall 5.7 s.
- Census at base: grep.rb forbidden-token lines = 8 across `Thread`(3:
  :108/:131/:137), `sleep`(4), `WNOHANG`(3), `detach`(3); lib-wide
  `\b(Thread|Mutex|ConditionVariable)\b` = **69** lines (grep.rb 3; the
  other 66 = ENTRY 6's recorded scope). Delivered freezes grep.rb=0 and
  lib=66 EXACTLY.

## Verification commands actually used (exact, tested this session)

- The measurement prefix (PATH contract + seat scrub — EVERY suite-bearing
  command, INLINED per leg; a shell function cannot be a command prefix):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste
  -sd: -)` and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')` then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` (serial `rake test`;
  single file `bundle exec ruby -Itest test/<f>`; probes `bundle exec ruby
  -Ilib <probe>`). NEVER `-W0`.
- Gate-block pre-verification (the I95/I96 law): `ruby /tmp/t106/extract.rb
  <scratch-acceptance.md> /tmp/t106/gates` (YAML via ruby psych — system
  python3 has NO yaml module; /tmp/t106/extract.rb is the ruby rewrite of
  I102/I103's extract.py), `sh -n` each, then run each at repos/tart.
- Sections: `architect section grep-idiomatic-async
  grounds|specification|acceptance-criteria --from tmp/t106-spec/<file> -m
  "…"`; prompt: `architect section grep-idiomatic-async prompt --append
  --lane core --from build/I106-grep-idiomatic-async/prompt-core.md -m "…"`.
- Rehearse/freeze/provision: `architect rehearse grep-idiomatic-async
  --color never`, `architect freeze grep-idiomatic-async --color never`,
  `architect provision grep-idiomatic-async` (all ec=0; the freeze records
  its SHA into space.yaml — read it back with `git show <sha-record-commit>
  -- space.yaml`).
- Run the CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` (BUNDLE_GEMFILE UNSET in
  the shell for sequenced section commands).

## Repo seams this iteration touches or discovered

- Touching: `lib/tart/tools/grep.rb` (the watchdog→Sync/spawn/evented-wait/
  with_timeout rework), `test/grep_deadline_test.rb` (8-pin re-author),
  `CHANGELOG.md` (one Unreleased bullet). ZERO changes to safe_execute.rb
  (sha `1bbeba35…`), bash.rb (`4b6741e4…`), schemas/tools.rb
  (`9102b439…`), registry.rb (`68e8f4fc…`), Gemfile/Gemfile.lock/
  tart.gemspec, and the five neighbor grep-exerciser test files
  (`d2bcfe9b…`/`9b610fc0…`/`c6672e1b…`/`9cd2569c…`/`3a9f7e7d…` — the
  12-file stays-intact table, whole-record, diff-checked).
- Discovered — **the socketry clones are THE grounding surface** (owner
  gift, plan `29afc13`): `~/architect/src/github.com/socketry/` — async @
  2.46.0 == tart's lock. Key cites frozen in the Grounds: `Kernel#Sync`
  (async/lib/kernel/sync.rb — three branches; the one-gateway answer to
  the three call seats), `Async::Task#with_timeout` (task.rb:153) →
  `Async::Scheduler#with_timeout` (scheduler.rb:661-678, `@timers.after`
  → `fiber.raise`), `Async::Scheduler#process_wait` (scheduler.rb:421-435)
  → io-event kqueue `EVFILT_PROC` (kqueue.c:229/:431-473; evented child
  exit, zero polling on this machine), `Async::TimeoutError < StandardError`
  (error.rb:9), `Async::Cancel < Exception` (cancel.rb:8 — unwinds through
  the StandardError belt un-swallowed).
- Discovered — **threads in disguise (banned in grep.rb by the frozen
  census)**: `Async::Process::Child` (`Thread.new`, child.rb:18-21, its
  own README admits it), `Process.detach` (background reaper thread),
  Open3's wait_thr. The sanctioned shape: `Process.spawn` + `IO.pipe` +
  scheduler waits (spawn OPTIONS incl. `pgroup:` are data, not machinery).
- Discovered — the three call seats for every tool: reactor child task
  (`agent/chat.rb:252 parent.async { execute_tool_call }` → Task.current?
  non-nil), bare minitest thread, the subagents in-process bare thread
  (bash.rb:264-268's recorded posture). `Sync` covers all three.
- Carried seam knowledge: grep's frozen behavior bytes live at grep.rb:198
  (parse law), :222-226 (teaching refusal), safe_execute.rb:250-252 (the
  verbatim arm); the `unless exit_ok` wart (:96-99) is owner-routed —
  PRESERVED, not fixed.

## House conventions the next spec must honor

- Carried (I88–I104): /bin/sh no `set -e`; NEVER nohup; builders never
  commit; itemize-and-defend; sentinel echo + stdout_match; two-arm
  `<ID>_OK arm=absent|delivered`; NO `case` inside `$( )`; mktemp-only
  gate scratch (`/tmp/t106*` this era; repo-cwd scratch under gitignored
  `tmp/`); 64-char shas diff-checked — NEVER re-typed (see the catch
  below); extraction targets the LAST ```gates fence; lane scope globs
  SUFFIX-TOLERANT; small run-count greps anchored `^ *N runs, ` (suite
  lines) / PARALLEL_OK fields parsed with `sed -n 's/…/p'`; assertion
  counts never pinned; long gates declare explicit `timeout:`; NEVER
  `-W0`; multi-file legs need `-rrake/rake_test_loader`; TMUX_TMPDIR
  private-server prefix + `tmux -S … kill-server` teardown on every
  rig-bearing gate; parallel-first measurement; serial literal canonical.
- NEW this session: (1) **64-char shas re-typed by hand WILL flip a
  character** — the acceptance fence's session-golden `want` line gained a
  `bb`→`eb` typo in transcription; cold pre-verification caught it
  (deterministic `[:context]` fail), the fix patched the line FROM the
  verified source and the whole 42-line heredoc was `diff`-proven
  byte-identical afterward. Copy shas programmatically; diff heredocs
  against their source; never trust a paste. (2) **awk-extracting a
  heredoc from a DEDENTED gate body needs the col-0 anchors** — the I104
  fence's `cmd: |` content dedents to column 0 in the extracted .sh;
  patterns anchored at 4 spaces silently extract NOTHING (an empty probe
  file runs green and proves nothing). Always `wc -l` + `head` an
  extraction before trusting it. (3) The extract.py→ruby rewrite
  (`/tmp/t106/extract.rb`) — keep it; python3 has no yaml on this box.
  (4) The absent-arm-at-BASE-checkout gate pattern (absolute path) keeps
  two-arm honesty at judge time without any cache machinery — cheap legs
  (≤ 42 s) run cold under the I104 cache law's own 300 s bar; DECLARED in
  the spec, not defaulted. (5) **`git commit` in the space repo HANGS when
  `commit.gpgsign=true` and the gpg agent is unreachable** (this session:
  two silent 30 s/180 s timeouts on a trivial space.yaml commit) — commit
  with `-c commit.gpgsign=false`; the architect CLI's own section commits
  sign fine. Also: a stale `.git/architect.lock` (no holder) is safe to
  `rm -f` — check with `lsof` first.
- Driver conventions: the wedge probe template lives at `/tmp/t106/wedge.rb`
  (embedded in the frozen gate); gate bodies at `/tmp/t106/gates/*.sh`;
  spec scratch at `tmp/t106-spec/`; prompt scratch at
  `build/I106-grep-idiomatic-async/prompt-core.md` (the driver copies it to
  `build/I106-grep-idiomatic-async-core/prompt.md` for stdin dispatch and
  sets effort MEDIUM).

## Decisions taken (one-line reasons)

- D1 `Kernel#Sync` as the one gateway — the owner's "the reactor's process
  wait" made seat-proof (reactor task → inline; bare thread → fresh
  reactor on that thread; no thread ever spawned).
- D2 deadline = `with_timeout` fiber timer; escalation = grace timer →
  KILL → one evented bounded wait (REAP_BUDGET net, no detach) — "timers,
  not watcher threads"; the grace-wait replaces the liveness probe
  (wait-bounded-then-KILL is strictly stronger than probe-then-KILL).
- D3 stderr drain = reactor child task (`Task.current.async` + `#wait`) —
  the ecosystem's own vocabulary; no thread, no Queue, no join budget.
- D4 census bans `Thread/Mutex/ConditionVariable/Queue/WNOHANG/
  Process.detach/sleep` in grep.rb (comments included for the capitalized
  tokens) + lib-wide frozen at exactly 66 — the law made machine-checkable;
  ENTRY 6 owns the other 66.
- D5 limit-hit kill normalized to group-TERM (today positive-pid TERM) —
  rg is single-process, observables identical (OQ3 for the judge).
- D6 8th test pin = the deadline from inside a reactor task — the live
  tool path (chat.rb:252) had zero seat coverage; membership 1654→1655.
- D7 serial-parity delivered-only (OQ4) — base-arm equivalence is I104's
  standing proof; serial stays canonical.
- D8 the exit-status wart preserved (`unless exit_ok`) — owner-routed
  residual (I102's record), not this entry's to fix.
- D9 wedge-cold's absent arm runs the SHIPPED watchdog and must PASS —
  this is a rework, not a defect fix; behavior equivalence is the bar at
  both arms (idiom is the census gate's job).

## Known unknowns / open questions for the judge

1. OQ 1 — ratify the style letter (the "reads as idiomatic Ruby" bar).
2. OQ 2 — ratify the thread-in-disguise bans (`Async::Process::Child`,
   `Process.detach`, Open3 wait_thr) + the census literals.
3. OQ 3 — ratify the limit-hit group-TERM normalization.
4. OQ 4 — ratify the serial-at-delivered-only economy.
5. Watch: assertion counts vary run-to-run under load (11938–11947 seen
   across identical-green parallel runs) — runs/F/E/S are the stable
   literals; never pin assertions (standing law, re-confirmed).
6. Watch: the session-golden probe leg is deterministic (re-proven 3×
   after the typo fix) — but the recorder/sink seam (session_sink.rb's
   sanctioned flusher thread, 8 census lines) is ENTRY 6's migration
   surface; if IT ever flakes under load, look there first.
7. Watch: I105 `resize-reweave` stays parked-frozen (owner confirmed);
   `architect new` did NOT refuse — no escalation was needed. On unpark it
   re-rehearses at the then-current base per the I95 cold law.

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I106-grep-idiomatic-async/prompt-core.md`** — header (lane
  identity, the three-path touch set, hazards: the law's census literals,
  the byte-frozen safe_execute/bash/neighbor files, the socketry-clone
  cites with file:line, the contended machine, the seat-laden warning, the
  inlined measurement-prefix commands) + the frozen Specification body
  embedded VERBATIM from `tmp/t106-spec/specification.md` with every
  heading downshifted `##`→`###` (the I101 zero-`##`-headings lesson; the
  prompt's own `##` sections are the hazard/report scaffolding only) + the
  Builder Report requirement, recorded into the arch file's Builder Prompt
  section via `architect section grep-idiomatic-async prompt --append --lane
  core` (commit `2483ed9`). Lane provisioned by the spec session at the
  driver's explicit order (`architect provision` →
  `build/I106-grep-idiomatic-async-core/wt`, branch
  `lane/I106-grep-idiomatic-async-core` @ `438d70f`); dispatch remains the
  driver's.
- Section scratch sources: `tmp/t106-spec/{grounds,specification,
  acceptance}.md` (the arch file at `3c0e4f9` is authoritative).
- Post-landing follow-ups (outside the loop): the owner lands PR #28;
  ENTRY 6 (`fiber-concurrency-migration`) specs on this landing's tip and
  consumes the 66-line census table + the sink/bash/thread inventory this
  Grounds froze.
