# Spec digest — I109 ratatui-event-fd-seam FROZEN (2026-11-22T20:10Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 11 (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`);
the previous digest is
`notes/spec-digest-20261122T181246Z-resize-sweep-scheduling.md`, whose
conventions are ALL carried forward binding, on top of the I105 digest's
standing list.)

## The frozen iteration

- Iteration `ratatui-event-fd-seam` (ordinal 109), arch file
  `architecture/I109-ratatui-event-fd-seam.md`. Freeze SHA (space.yaml):
  **`d9668aefff9e08b0b6c07fdebab7d24095ac372b`** (= the prompt-record
  commit, the I108 pattern — the sha-recording commit is `defdc65`). ONE
  lane `core`, repo tart (the fork work rides the same lane's letter,
  in-place at repos/RatatuiRuby — NOT a second lane).
- Operative rehearsal stamp (the declared vector, produced from the frozen
  bytes): **`build/rehearse/I109-ratatui-event-fd-seam-20261122T130905.493725.md`**
  = **6 GREEN / 5 RED** — RED exactly on the five declared-new gates
  (`census`, `fd-seam`, `loop-units`, `integration-shape`, `fork-scope`);
  GREEN on `fork-suite`, `suite-par`, `s19-rig`, `parity-sweep`,
  `wire-golden`, `scope`. The "could not locate a recognizable grep
  invocation / no path operand / unsupported flag(s): v" lines in the
  stamp are the runner's STATIC grep-usage analyzer choking on piped
  greps — advisory noise, NOT gate results (the I108-recorded class).
- Base: repos/tart @ **`dd178bc`** on the driver-cut standing branch
  **`project/ratatui-event-fd-seam`** = origin/main (PR #29 merged).
  Integration goes `--into project/ratatui-event-fd-seam`. NO PUSH. Fork
  base: repos/RatatuiRuby @ **`10dd180`** (= upstream stable v1.5.2); the
  builder cuts the LOCAL branch **`event-fd-seam`** (never pushed — the
  owner's at landing). Porcelain at freeze: tart = t104/t105/t108/t109
  caches only (all ^t[0-9] exempt); fork = clean (build artifacts
  `target/`, `*.bundle`, `tmp/`, `.bundle/` are gitignored there);
  upstream clone untouched @ `10dd180`, clean.
- Sections recorded via `architect section` (ZERO direct arch-file edits);
  every recorded section byte-verified against its scratch (CLI heading
  framing only). Prompt recorded pre-freeze via
  `prompt --append --lane core`.

## The deliverable's shape (one paragraph, the frozen contract)

The fork branch `event-fd-seam` exposes an fd-based event seam: the
input-wait fds as Integers (the tty fd referring to the SAME device
crossterm's source reads + a fork-owned wake-pipe fd), the wake pipe
written by `SyntheticEvents.push` (every push) AND a fork-side SIGWINCH
watcher, the seam EAGERLY warming crossterm's lazily-initialized event
source (the lazy-init signal race is a frozen DEFECT class), and
`poll_event(timeout: 0.0)` unchanged as the non-blocking ready-read
(GVL-free call preserved, events.rs:391-396). tart deletes
`lib/tart/core/poller.rb` (the ONE Thread; SPAWN 1 → 0; the I107
exemption row retires; PollerLingerError dies), re-seats the loop's input
path on reactor fibers (`IO#wait_readable`, the manager :878 idiom) that
push onto the SAME `@events` queue + `:wake` rail, moves the gemspec's
exact-1.5.0 dependency to a Gemfile git pin (`github: jetpks/RatatuiRuby`,
`branch: "event-fd-seam"`, local-override-resolved during the loop), and
re-derives the kernel pins: 7 superseded names, 5 new pins, membership
**1664 → 1662**. ScriptedSession gains pipe-backed fds (kernel tests ride
the REAL input path). Latency parity (key→dispatch, SIGWINCH→dispatch,
base poller vs delivered seam) is a REPORT table (≥20 samples, medians +
p95, budgets declared), never a gate equality; the gate asserts only a
250 ms sanity bound on the delivered WINCH path.

## MATERIAL facts recorded (the judge must know)

- **I108 is NOT in this base.** PR #29 merged the trilogy tip `0d93c61` —
  I108's integration `4ebf177` is stranded on the LOCAL
  `project/test-infra-trilogy` (the owner's separate landing). Base
  membership is **1664** (NOT I108's 1673); `sweep_slice` grep = 0 at
  `dd178bc`. Touch sets are textually disjoint (I108: render/{chat,
  transcript}.rb + tests; I109: core/{loop,poller}.rb + Gemfile/gemspec +
  kernel tests) — the eventual I108 landing merges clean; a post-landing
  I108-side movement of the render neighbors is the recorded exception in
  this spec's scope table, adjudicated then, not drift.
- **The pin-jump 1.5.0 → fork/1.5.2 is behavior-neutral by measurement**:
  `git diff d5dc4a1..10dd180 -- lib ext` = version.rb + Cargo.toml/lock
  version strings only (3 files, 3+/3−); AND the full parallel suite ran
  GREEN at the CANONICAL tart seat with the fork gem bundled
  (1664/12064/0F/0E/5S) — the neutrality end-proof, cold this session.
- **The gemspec move is forced, not stylistic**: an exact-`1.5.0` gemspec
  requirement cannot resolve a git source (bundler resolution failure
  reproduced cold) — the dep MUST move gemspec → Gemfile.
- **The poller is also the synthetic wake pump** (poller.rb:75-77): the
  wake-pipe-in-SyntheticEvents.push design is load-bearing (without it,
  foreign-thread synthetic pushes strand — the subagents wake_bridge).
- **crossterm 0.29.0 internals** (fork Cargo.lock; NO event-stream
  feature): the global source polls exactly TTY_TOKEN (its own tty fd) +
  SIGNAL_TOKEN (signal-hook Signals, SIGWINCH only); neither fd is
  publicly exposed; the source registers its signals pipe LAZILY at first
  poll — hence the frozen eager-warm law. A tty device's input queue is
  device-wide (any fd on the device observes the same readiness) — the
  fork may expose its own /dev/tty fd for waiting while crossterm reads
  its own.

## Verification commands actually used (exact, tested this session)

- Gate extraction (the I108 ruby shape — top-level YAML fence list):
  `ruby /tmp/t109u/extract.rb <arch-or-scratch> /tmp/t109u/gates`, then
  `sh -n` each, then run each at ITS cwd (repos/tart or
  repos/RatatuiRuby). ALL 11 bodies ran cold at base before rehearse.
- The measurement prefix (every suite-bearing leg): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`.
- Fork-seat legs: `env -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color
  bundle exec rake test` (1460/8164/0F/0E/2S + cargo 64, 24.5–33 s) and
  `bundle exec rake compile` (idempotent; ~1 s cached; 13.4 s cold). The
  fork bundle installs clean under ruby 4.0.10 and its Gemfile.lock does
  NOT move.
- The bundler local-override mechanics (PROVEN cold, end to end):
  scratch Gemfile pin `gem "ratatui_ruby", github: "jetpks/RatatuiRuby",
  branch: "stable"` (for the mechanics probe; the delivered pin names
  `event-fd-seam`) + gemspec dep removed + `bundle config set --local
  local.ratatui_ruby <fork path>` + `rake compile` at the fork →
  resolution, native load, VERSION 1.5.2, and the full green suite at the
  canonical seat. The tart-seat gates inline the absolute fork path
  `/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (machine-pinned, the I59 pinned-oracle precedent — the fork clone is
  shared, never worktree'd).
- The pin-jump probe's restoration: `git checkout -- Gemfile tart.gemspec
  Gemfile.lock` + `bundle config unset --local local.ratatui_ruby` +
  `rm -rf .bundle` at repos/tart — shas verified byte-restored
  (`/tmp/t109x/pre-pin-shas.txt`).
- CLI sequence (exact): `architect new ratatui-event-fd-seam` → 3 ×
  `architect section … --from <scratch> -m "…"` (grounds, specification,
  acceptance-criteria) → prompt assembled BY SCRIPT to
  `/tmp/t109u/prompt-core.md`, copied byte-identical (shasum-verified both
  seats) to `build/I109-ratatui-event-fd-seam-core/prompt.md`, recorded
  via `prompt --append --lane core --from` → `architect rehearse
  ratatui-event-fd-seam --color never` → `architect freeze
  ratatui-event-fd-seam`. Run as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT.

## Repo seams this iteration touches or discovered

- Touching — tart (the lane's 11 paths): lib/tart/core/{poller.rb
  (DELETED), loop.rb}, lib/tart/tui.rb (Session seam ONLY — the I75
  SignalGuard body byte-untouched), tart.gemspec, Gemfile, Gemfile.lock,
  CHANGELOG.md, test/{test_helper,kernel_carryin_test,loop_test,
  signal_hygiene_test}.rb.
- Touching — fork (in-place branch `event-fd-seam`): ext/ratatui_ruby/src/
  (+ registration + Cargo.toml/lock if re-using an already-locked crate,
  itemized), lib/ratatui_ruby.rb and/or a new seam file,
  lib/ratatui_ruby/synthetic_events.rb, test/, CHANGELOG.md.
- Frozen-neighbor table = the scope gate's 12 rows (the I105/I107-era
  render bytes + bin/tart, all measured at dd178bc — identical to the
  I108-era values). loop.rb/poller.rb/tui.rb LEFT the neighbor table
  (they are touch-set members now).
- Discovered — the poller's test footprint: kernel_carryin_test.rb (4
  defs), signal_hygiene_test.rb (2 defs), loop_test.rb (1 def);
  test/support/signal_hygiene_harness.rb is comment-only poller refs
  (UNTOUCHED, still validates the I75 ladder behaviorally — the wedge
  CLASS dies with the thread: a dead-pty fd EOFs the wait, never wedges).
- Discovered — ScriptedSession#poll_event models the blocking poll with a
  literal `sleep(@poll_timeout)` (test_helper.rb:216) — C2's count may
  legitimately move when the timeout-0 path stops sleeping (C2/C3 echoed,
  never frozen; C1=0 frozen).
- Discovered — the space root grew an untracked `.tart/` dir this session
  (harness runtime; not repo pollution).
- Carried — the wire BODY literal `25b2d9e9…c1ced` is the canonical-cwd
  measurement (I105 F9 law); the lane-seat BODY judges by the same-path
  swap. The s9 lane-worktree layout artifact judges by canonical-path
  re-prove.
- Carried — `parse_lanes` reads only the Specification body: the lanes
  fence lives under `## Lane plan` INSIDE the Specification (verified
  present pre-freeze).

## House conventions the next spec must honor (deltas; the I105/I108 lists carry)

- **The programmatic-copy law bit TWICE this session, both caught by the
  cold gate run**: (1) a hand-typed user_bash.rb sha in the scope want
  table (`…6d6…` typed as `…d6d…`) — cured by regenerating every want
  line from the shasum output; (2) the wire-golden sg.rb heredoc was
  RECONSTRUCTED from memory instead of copied (fixture content drifted —
  "list fixture"/"sessions" vs the real "list the files"/"agent" shapes)
  — cured by replacing the heredoc with the cold-verified extracted
  bytes. NEVER retype; NEVER reconstruct "the same shape" — extract from
  the verified source or from the previous arch file's fence.
- Multi-repo gates are legal: `cwd: repos/<other-repo>` passes through to
  the canonical clone at judge time (the remap only touches the LANE's
  repo). Fork-seat gates needing the compiled ext run `rake compile`
  first (idempotent); battery order puts compile-bearing gates before
  suite legs.
- Declared-RED via guarded probe (respond_to? + clean FAIL line) is the
  authored-in shape; a branch-name discriminator (`git rev-parse
  --abbrev-ref HEAD` = the fork branch) cleanly separates base/delivered
  arms at the fork seat (fork-suite: base asserts EXACTLY 1460; fork arm
  asserts ≥1461 + seam-test presence).
- The bundler local override is the loop-time resolution law for
  git-pinned fork gems: branch-match (the clone SITS on the branch),
  `--local` config under the gitignored `.bundle/`, compile at the fork
  seat. At landing the owner pushes and the remote resolves unchanged.
- Rehearsal stamps' "not analyzed / no path operand / unsupported flag"
  grep-analyzer lines are advisory noise; the Summary vector is operative.
- `architect freeze` records the CURRENT HEAD as freeze_sha — record the
  prompt BEFORE freeze so the prompt commit is the frozen tip (held here:
  d9668ae = freeze SHA; defdc65 records it).

## Decisions taken (one-line reasons)

- D1 base = dd178bc with I108 stranded (the driver's standing-branch
  instruction + the PR-#28 precedent; disjoint touch sets make the later
  merge clean).
- D2 ONE lane, two repos (the plan's letter; the fork is worked in-place
  — provision materializes only the tart worktree; the judge's no-commit
  check covers both repos).
- D3 the wake pipe lives in SyntheticEvents.push + a fork SIGWINCH
  watcher (the poller was the synthetic pump; SIGWINCH needs an fd the
  selector can await; crossterm's own signals pipe is unreachable).
- D4 eager source warm-up frozen as a defect class (crossterm registers
  its signals pipe lazily at first poll — a pre-init WINCH is lost).
- D5 the gemspec dep MOVES (an exact-version gemspec req cannot resolve a
  git source — reproduced cold; the publishing consequence is owner-side,
  OQ-3).
- D6 3 retired pins not re-derived (linger ×2 + missed-join — their
  classes die with the thread); 4 re-derived under seam names; 5 new
  total; 1664 → 1662.
- D7 latency parity = report table + 250 ms gate sanity bound (wall-clock
  equality gates are banned; the measurement must exist).
- D8 no load-probe leg (the I108 §6 precedent; the fd path is
  deterministically probed; suite walls + rig pty contention carry the
  velocity evidence). Serial dropped per the standing owner law (the
  plan's "parallel+serial" letter superseded).
- D9 tui.rb touched for the Session seam ONLY; the SignalGuard/I75 body
  byte-untouched (its poller comments are historical record — the
  hard-exit primitive survives on its own merits).
- D10 the machine-pinned absolute fork path in gate bodies (the fork
  clone is shared and never worktree'd; deriving it from cwd breaks at
  the lane seat).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the seam contract's shape (fds + wake writers +
   eager init + unchanged poll_event; names builder-chosen).
2. OQ-2 (frozen): ratify the membership arithmetic + the 7 superseded /
   5 new pin enumeration (1664 → 1662).
3. OQ-3 (frozen): ratify the dependency move's publishing consequence
   (the interim unpinned gemspec; owner-side restore at upstreaming).
4. OQ-4 (frozen): ratify the base ruling (ENTRY 11 at dd178bc, I108
   stranded, render neighbors at I105-era bytes).
5. OQ-5 (frozen): ratify the pin-jump neutrality evidence.
6. Watch: the delivered latency table's "at least as fast" reading (the
   judge checks the measurement, not a frozen number).
7. Watch: the fork arm's suite growth literal (≥1461; the seam-test
   presence tripwire) and the 2-skip base literal.
8. Watch: fork-suite/fd-seam/fork-scope at judge time require the fork
   clone ON `event-fd-seam` with uncommitted work — if the driver or
   owner moves that clone, the gates red loudly (correct behavior).
9. Watch: the lane worktree's first `bundle exec` heals Gemfile.lock
   under the override — the standing adjudication class (restore base
   bytes pre-report only if the lock movement exceeds the ratatui/
   git-section class the integration-shape gate tolerates).

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at
  **`/tmp/t109u/prompt-core.md`** (290 lines: header/hazards/touch-set
  composed fresh + the frozen Specification scratch
  `/tmp/t109u/SPEC-body.md` embedded verbatim with headings downshifted +
  the report-path footer), copied byte-identical (sha
  `d0e69b804b1e3482d75e0f1a5e8167cdcd98b321fac002f4c4574d3733b2c574`,
  shasum-verified at both seats) to the dispatch path
  **`build/I109-ratatui-event-fd-seam-core/prompt.md`**, recorded via
  `architect section … prompt --append --lane core --from` (commit
  `d9668ae` = the freeze SHA). The recorded `### core` subsection
  re-extracted from the arch file and diffed against the scratch:
  IDENTICAL (the only trailing delta is the file's own Builder
  Report/Verdict scaffold template after the subsection — the I105-known
  extraction artifact).
- Section scratch sources: `/tmp/t109u/grounds.md`,
  `/tmp/t109u/SPEC-body.md` (Specification + Lane plan + the ```lanes
  fence), `/tmp/t109u/AC-body.md` (6 prose ACs + the 11-gate ```gates
  fence). Gate scratch under `/tmp/t109u/gates/*.sh` (the cold-verified
  bodies — byte-source of the recorded fence). The scope want-table and
  the sg.rb heredoc inside the recorded fence were regenerated FROM the
  cold-run artifacts (`/tmp/t109x/neighbor-shas-dd178bc.txt`,
  `/tmp/t109x/sg.rb`) after the two authoring defects — the arch file at
  freeze `d9668aef` is authoritative.
- Post-landing: the driver provisions (`architect provision
  ratatui-event-fd-seam`) + dispatches lane `core` as a TART SUBAGENT
  (the I108 dispatch correction — `architect dispatch` is retired; effort
  HIGH; routing `zai/glm-5.3-flash` builder per architect.yaml standing,
  the spawn pin overrides the playbook's stale pin); next spec per the
  amended queue order: ENTRY 7 (gfm-tables) — at the then-current base,
  re-grounding the I108-landing state first.
