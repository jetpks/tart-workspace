# I109: ratatui-event-fd-seam

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## §0 Entry, base, PHASE -1 verification

ENTRY 11 of `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
(iteration `ratatui-event-fd-seam`, ordinal 109; repos: **RatatuiRuby-fork
+ tart**; ONE lane `core`). The plan's standing context is binding; this
Grounds records deltas, measurements, and the frozen citations.

- **Base (tart):** `repos/tart` @ **`dd178bc`** on the driver-cut standing
  branch **`project/ratatui-event-fd-seam`** = origin/main (PR #29 merged by
  the driver under the owner delegation; fresh standing branch per the
  PR-#28-precedent convention). Porcelain at spec time: `t104cache/` +
  `t105cache/` + `t108cache/` only (all `^t[0-9]`-exempt). Integration goes
  `--into project/ratatui-event-fd-seam`. NO PUSH.
- **MATERIAL DISCOVERY (recorded, driver-resolved): I108's integration
  (`4ebf177`) is NOT an ancestor of `dd178bc`** — PR #29 merged the trilogy
  tip `0d93c61` (pre-I108). The owner's landing call materialized as
  "I108 follows" (its own digest's open question): I108 sits judged +
  integrated on the local `project/test-infra-trilogy` @ `4ebf177`, to be
  pushed/landed by the owner separately. Consequences, all verified this
  session: (a) this iteration's base suite membership is **1664**, not the
  I108-successor 1673 (I108's +9 pins are absent from this tree —
  `sweep_slice` grep = 0 at `dd178bc`); (b) the two iterations' touch sets
  are TEXTUALLY DISJOINT (I108: `render/{chat,transcript}.rb` + their tests;
  ENTRY 11: `core/{loop,poller}.rb` + Gemfile/gemspec + kernel tests), so
  the eventual I108 landing merges clean; (c) this spec's frozen-neighbor
  table pins `render/chat.rb`/`transcript.rb` at their **I105-era** bytes
  (the `dd178bc` values) — an I108-side movement after its landing is
  expected and adjudicated then, not drift here. The driver's instruction
  (fresh standing branch off landed main IS the lane base) governs.
- **Base (fork):** `repos/RatatuiRuby` @ **`10dd180`** = upstream stable
  **v1.5.2** = origin/stable (the jetpks fork — the ONLY push target;
  fork rules standing: never an upstream issue/PR/push). Reference:
  `repos/RatatuiRuby-upstream` @ `10dd180`, READ-ONLY. The fork-side work
  branch is cut by the builder: **`event-fd-seam`**, LOCAL-ONLY during the
  loop (never pushed — pushing is the owner's at landing; the Gemfile pin
  references the branch by name and resolves via the bundler local override
  at every loop seat, §6).
- **PHASE -1 (all cold this session, exact commands in §6):** parallel suite
  at `dd178bc` GREEN (**1664 runs / 12064 assertions / 0F / 0E / exactly 5S**,
  wall 36.8 s, workers 8, canonical seat + a scratch clone re-run identical);
  the pin-jump neutrality proof — the SAME suite GREEN at the canonical seat
  with the fork gem 1.5.2 bundled from git source + local override (§1c);
  the fork's own suite at `10dd180` GREEN (1460 runs / 8164 assertions /
  0F / 0E / 2S + cargo 64 passed, 24.5 s); the rig battery at `dd178bc`
  GREEN cold (s19 ec=0 both continuation rows; s16/s9/s2/s7/s10 all ec=0;
  s1 wire BODY `25b2d9e9…c1ced` / NBODY 1 / TOOLS `af3bf2d7…49a15` / params
  `d4cc39c6…7b30` / SESSION_GOLDEN_OK all-7); the census at `dd178bc`
  (§2); the declared-RED gate mechanics smoke-executed (§6).

## §1 The seam being built (measured facts, not design narrative)

**a. Why the poller thread exists.** `lib/tart/core/poller.rb` is the ONE
ratified `Thread.new` in lib/ (the I107 OQ1 exemption): the binding's
crossterm poll passes NO unblock function — `ext/ratatui_ruby/src/events.rs`
`poll_crossterm_without_gvl` calls `rb_thread_call_without_gvl(Some(…), …,
None, …)` with ubf `None` at **:391-396** (measured this session at
`10dd180`; the plan's :390-393 cites the 1.5.0 layout) — so a fiber calling
`RatatuiRuby.poll_event` with a blocking timeout parks the reactor's own
thread inside crossterm with no recovery (I75 Grounds F4: `Thread#kill`
cannot break a GVL-free native poll). The poller thread therefore owns the
blocking poll and bridges events over the thread-safe `Async::Queue`.

**b. What crossterm 0.29.0 actually polls** (the fork's
`ext/ratatui_ruby/Cargo.lock`: crossterm 0.29.0, mio 1.1.1, signal-hook
0.3.18; NO `event-stream` feature — verified in the lock's dependency
list, so crossterm's global source has NO waker of its own).
`UnixInternalEventSource::from_file_descriptor`
(crossterm-0.29.0/src/event/source/unix/mio.rs:35-63) registers exactly two
readable interests: **TTY_TOKEN** on the tty `FileDesc` (from `tty_fd()` —
opens /dev/tty, falling back to stdin when it is a tty) and **SIGNAL_TOKEN**
on a `signal_hook_mio::Signals` set for **SIGWINCH only** (:49) — the
signal pipe. crossterm exposes NONE of these fds publicly; the fork must
add the seam. A tty device's input queue is device-wide, so ANY fd referring
to the same tty observes the same readiness — the fork may expose its own
opened /dev/tty fd for waiting while crossterm's source keeps reading its
own (only one reader exists; the exposed fd is never read).

**c. The dependency move is mechanically proven, not presumed** (cold this
session): (i) the `ratatui_ruby` dependency lives in **`tart.gemspec:48`**
(`spec.add_dependency "ratatui_ruby", "1.5.0"` + the two-line I01 pin
comment at :46-47) — a git source CANNOT satisfy an exact-`1.5.0` gemspec
requirement (bundler resolution fails: "ratatui_ruby = 1.5.0 could not be
found … every version of tart depends on ratatui_ruby = 1.5.0" — reproduced
cold); the dependency therefore MOVES gemspec → Gemfile; (ii) the pin jump
**1.5.0 → fork/1.5.2 is behavior-neutral by diff**: `git diff d5dc4a1..10dd180
-- lib ext` = `version.rb` + `ext/ratatui_ruby/Cargo.{toml,lock}` version
strings ONLY (3 files, 3+/3−); (iii) the mechanics chain — Gemfile
`gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`
+ `bundle config set --local local.ratatui_ruby <space>/repos/RatatuiRuby`
(the fork clone checked out ON that branch — bundler's local-override
branch-match law) + `bundle exec rake compile` at the fork (13.4 s cached,
cargo 1.98.1 present; artifacts `tmp/`, `target/`, `*.bundle`, `.bundle/`
ALL gitignored in the fork — porcelain stays clean) — resolves and the
native extension loads (`RatatuiRuby::VERSION` = 1.5.2 from the fork path),
and the FULL parallel suite runs GREEN at the canonical tart seat under the
fork gem (1664/0F/0E/5S — the neutrality end-proof). The local override is
machine state under the gitignored `.bundle/`; at landing the owner pushes
the branch and the pin resolves from the remote unchanged.

**d. The poller is also the synthetic wake pump.** `poller.rb:75-77`:
`@queue << :wake if @session.synthetic_pending?` — the gem's
`SyntheticEvents` (a Mutex-guarded array, `synthetic_events.rb`) does NOT
wake the reactor; today the poller's frame-cadence poll is what surfaces
foreign-thread synthetic pushes. Deleting the thread without a wake path
would strand every cross-thread synthetic push (the subagents wake_bridge
rail). The seam therefore carries the wake: **the fork's wake pipe is
written by `SyntheticEvents.push` and by a fork-side SIGWINCH watcher**;
the exposed wake fd is selector-awaitable at EVERY seat (headless included
— a pipe is a pipe; only the tty fd is real-terminal-only). This is the
load-bearing design fact of the iteration.

**e. The tart-side consumer idiom is in-tree.** Reactor fibers wait fds
with `IO#wait_readable` (io-event via the Async scheduler hook) —
`subagents/manager.rb:878` (`pipe.wait_readable(0.05)`, the I78 exit-pipe
wait) and `tools/bash.rb:407` are the precedent; the I107-frozen Sync/gateway
vocabulary stays untouched. The idle frame loop's park (`@events.pop`,
loop.rb:401) and its `:wake` sentinel rail (loop.rb:37) are the preserved
observables: the fd-driven input producer pushes onto the SAME queue the
poller used.

**f. What dies with the thread.** `PollerLingerError` (poller.rb:4 — the
I02 missed-join guard), the `stop`/join/linger machinery, the poller's
hot-spin guard (poller.rb:78-81 — headless polls return instantly), and
the poller-lifecycle broadcasts' SUBJECT (loop.rb:114-146 — the I103
`signal_state_change` boot/teardown broadcasts themselves SURVIVE, re-seated
on the input seam's lifecycle). The I75 SignalGuard surface
(`lib/tart/tui.rb` — the trap ladder, hard_exit, EXIT_FOR/EXIT_BOUND_S
FROZEN markers) is untouched: its poller references are comment-level
history; the wedge CLASS itself dies (a readiness-gated `poll_event(0)` is
non-blocking; a dead-pty fd EOFs/errors the wait rather than wedging), and
the six-leg harness (`test/support/signal_hygiene_harness.rb`) keeps
validating the ladder end-to-end behaviorally — its "wedged poller" comment
prose ages, its code does not (verified: zero non-comment Poller refs).

## §2 The census this entry replaces (I107's literals, re-measured at `dd178bc`)

Machine-checked this session (cwd `repos/tart`): **SPAWN**
`grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/`
= **exactly 1 line** (`lib/tart/core/poller.rb:44`); **TCUR**
`grep -rn 'Thread\.current' lib/` = **0**; **MUTEX**
`grep -rn 'Mutex\.new' lib/` = **exactly 2, both
`lib/tart/tools/support/file_mutation_queue.rb`** (:23 REGISTRY_MUTEX, :31
per-key — the I107 OQ2 named exemption, untouched here); **CV**
`grep -rn 'ConditionVariable' lib/` = **0**; **QUEUE**
`git grep -nE '\bQueue\.new\b' -- lib/ | grep -v 'Async::Queue.new'` =
**0**; **C1** (`git grep -n 'wait_until' -- test/`) = **0**; **C2**
(statement sleeps in test/) = **19**; **C3** (hand-rolled deadline loops
in test/) = **5**. This entry's deliverable moves **SPAWN 1 → 0**, deletes
`lib/tart/core/poller.rb` (the I107 exemption row and its in-file comment
die with the file), and freezes TCUR/MUTEX/CV/QUEUE/C1 at the base
values (C2/C3 are echoed, never frozen — the re-derived kernel pins may
legitimately reshape the modeled-poll sleep). The I107
gate literal "the two exemption comments present (poller +
file_mutation_queue)" is SUPERSEDED here: only file_mutation_queue's
remains.

## §3 Standing laws carried (binding; the I105-digest list + I108 §4)

Parallel-only suite verification (owner law 2026-11-22 — **the plan's
ENTRY-11 "parallel+serial" letter is superseded by it**: serial retired
everywhere); the measurement prefix (PATH contract + `TART_*` scrub,
exact I105/I108 form) on every suite-bearing leg; NO wall-clock
synchronization asserts in tests (I37/I103 — deterministic observables
only); async/fibers exclusively in lib/ (THIS entry retires the one
exemption); no push, no `gh` — the owner lands (fork rules: never any
upstream push/issue/PR; the fork branch is LOCAL-ONLY during the loop);
gate economy (every baseline actually run this session; assertion counts
never pinned; budgets declared); mktemp-only gate scratch (`/tmp/t109*`
era; repo-cwd scratch `t109cache*` under the standing `^t[0-9]` exemption);
64-char shas COPIED PROGRAMMATICALLY never re-typed (all shas in this
file were emitted by `shasum`/`git` into scratch and pasted from there);
lane scope globs suffix-tolerant; long gates declare `timeout:`; NEVER
`-W0`; multi-file name-filtered legs use the executable
`-e 'ARGV.replace(["-n", PATTERN])'` form (the I105 F9 cure); the
declared-RED smoke-execution law (every gate body runs cold before freeze;
a guarded probe — respond_to? check + clean FAIL line — is the accepted
declared-RED shape for API-absent gates); the lanes fence lives INSIDE
`## Specification` under a `## Lane plan` heading; the s9 lane-worktree
layout artifact + the wire BODY cwd-path-dependence judge by
canonical-path/same-path re-prove (I36/I46/I51/I103/I105), never a gate
amendment; never nohup; builders never commit (BOTH repos this entry —
the judge's post-flight `git log <base>..` runs at each).

## §4 Frozen neighbors (the scope gate's sha table — programmatically derived at `dd178bc`)

Twelve rows = the I108 fifteen minus `core/loop.rb` + `core/poller.rb` +
`tui.rb` (all three enter this entry's touch set). All twelve measured at
`dd178bc` this session and byte-identical to the I108-era values (the
I105/I107 bytes held through PR #29):

```
f30c3bd18525dd1c062ae6ed5425cdad5ae3720e715ad6b56e7d446782a7e962  lib/tart/render/editor.rb
743e42f2e56323f5f19fa8477a887aae814dffd63afbf456a3783ccc4af053ac  lib/tart/render/text.rb
e708ddb06d395d54f8596ca7a1ffa1e5fca468a748a703a6a3d1469043c72073  lib/tart/render/panel.rb
1f273ec21f416bcb239281c6c135d469f50674a483e5910101a1bf22709463c4  lib/tart/render/markdown.rb
27c63c373aad76507af94be8f67088a17b5f2d034061e34c7763bab896ecb19e  lib/tart/render/bash_block.rb
e79a9cb39cf91a778f637207f33ad0216652d5e89f2b5d4756fd50bdcf4cfd2e  lib/tart/render/file_blocks.rb
1960ba14d68c6c2843bc4672ac322197e2ab9691d76ee36a946e6a798d541bc3  lib/tart/render/tool_block.rb
474907872c1dd5d25aba8050f9b398f6682baacc7a676907602afa85d7dfc97b  lib/tart/render/edit_block.rb
3feb223d81bb4cca8169a6a5f8d22744d6a8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
52993b615c02d42b8eb2fe70de08e15cc1b8863fa04a8801b908a8bc983fadb1  lib/tart/render/selection.rb
e3f84849535e6feb3db55110edf08ef413ff6849681ff14d5e44c71615977366  lib/tart/render/viewport.rb
daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
```

A delivered change to any row is drift = PHASE 0 (an I108-side movement
after that landing is the recorded exception, adjudicated then).

## §5 Deviations / reductions (itemized)

- **Serial arm dropped from ENTRY 11's own letter** (the plan says
  "parallel+serial"; the owner law 2026-11-22 retires serial everywhere —
  the I105-digest supersession rule, applied here from the start).
- **No load-probe leg** (the I108 §6 precedent + gate economy): the
  determinism surface of THIS entry is the input wake path — deterministically
  probed (fd-seam gate) — plus the suite walls already budgeted (≤150 s)
  and the rig legs' real-pty contention. The I103/I107 spinner legs are
  not re-frozen.
- **Latency parity is a REPORT deliverable, not a gate equality**: the
  builder measures key→dispatch and SIGWINCH→dispatch at BOTH shapes
  (base poller vs delivered seam — the base measurement taken at
  `dd178bc` BEFORE the poller dies), declares the budgets in the Builder
  Report §measurements, and the gate asserts only a load-tolerant sanity
  bound on the delivered SIGWINCH path (≤250 ms). "At least as fast as the
  poller shape" is adjudicated on the measured table (the poller's own
  worst case ≈ one frame_interval ≈ 16.7 ms + queue hop), never by a
  frozen equality.
- **No new rig scenario**: s19 + the 5-scenario parity sweep + s1 wire
  already drive the REAL pty input path end-to-end; they ARE this entry's
  live-fire instrument (at the delivered tree they exercise the fd seam
  under tmux, the daily-driver shape).

## §6 Verification tooling (exact, pre-verified cold at base this session)

- Gate extraction (the I108 ruby shape — the fence is a TOP-LEVEL YAML
  list): `ruby /tmp/t109u/extract.rb <arch-or-scratch> /tmp/t109u/gates`,
  then `sh -n` each, then run each at its cwd.
- The measurement prefix (every suite-bearing leg): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`.
- The fork-seat legs (repos/RatatuiRuby): `env -u BUNDLE_GEMFILE
  TERM=xterm-256color bundle exec rake test` (compile + test:ruby +
  test:rust, 24.5 s cold) and `bundle exec rake compile` (idempotent,
  ~1 s cached). The fork bundle installs clean under ruby 4.0.10; its
  Gemfile.lock does NOT move (verified).
- The tart-seat delivered legs carry the override preamble (inline in the
  gate bodies): `FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (machine-pinned absolute path — the fork clone is shared, never
  worktree'd; the I59 pinned-oracle precedent) + `bundle config set
  --local local.ratatui_ruby "$FORK"`.
- The declared-RED smoke runs performed cold at base: the guarded fd probe
  (`RatatuiRuby.respond_to?(:input_wait_fds)` → false → clean FAIL, ec=1);
  the loop-units executable form (0 runs, no loader abort, ec=0); the
  census greps (§2 values); the integration-shape Gemfile greps (the pin
  absent at base); the fork-suite base arm (1460/0F/0E/2S).
- CLI sequence (exact): `architect new ratatui-event-fd-seam` (done) →
  `architect section … --from <scratch> -m "…"` (grounds, specification,
  acceptance-criteria, then `prompt --append --lane core --from
  build/I109-ratatui-event-fd-seam-core/prompt.md`) → `architect rehearse
  ratatui-event-fd-seam --color never` → `architect freeze
  ratatui-event-fd-seam`. Run as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT.

## §7 Open questions (for the judge)

1. **OQ-1 — ratify the seam contract's shape** (Specification §a): the
   fork exposes tty fd + wake fd as Integers; the wake pipe is written by
   `SyntheticEvents.push` AND a fork-side SIGWINCH watcher; `poll_event`
   semantics unchanged (the timeout-0 form is the ready-read); exact
   method NAMES are builder-chosen and documented in the Builder Report +
   fork CHANGELOG (the CONTRACT is frozen, the vocabulary is not).
2. **OQ-2 — ratify the membership arithmetic + the seven superseded test
   names** (Specification §e): 1664 → 1662 delivered (−7 superseded, +5
   new), the retired poller-specific pins (linger ×2, missed-join ×1) NOT
   re-derived — their classes die structurally with the thread.
3. **OQ-3 — ratify the dependency move's publishing consequence**: the
   gemspec runtime dep moves to the Gemfile git pin for the fork's
   tenure; a published tart during that window would not carry the dep —
   the CHANGELOG records the interim shape and the owner-side
   restore-at-upstreaming follow-up (the owner ratifies the carve-out;
   the plan pre-authorizes "same gem, git source").
4. **OQ-4 — ratify the base ruling**: ENTRY 11 proceeds at `dd178bc` with
   I108 stranded on trilogy (§0) — disjoint touch sets, neighbor table at
   I105-era render bytes, arithmetic on 1664.
5. **OQ-5 — ratify the pin-jump neutrality evidence** (§1c): diff-only +
   full-suite-green under the fork gem at the canonical seat.

## Specification

## Specification — I109 ratatui-event-fd-seam

### Objective

Kill the last Thread in `lib/`: the jetpks fork (branch `event-fd-seam`, cut
from stable `10dd180`, LOCAL-ONLY during the loop) exposes an fd-based
event seam — the input-wait fds as selector-awaitable Integers — so tart's
own reactor (io-event, via the in-tree `IO#wait_readable` idiom) does the
waiting and crossterm's read runs GVL-free only when ready. The poller
Thread is deleted, its consumer becomes fiber-native end to end, the I107
census exemption retires (SPAWN 1 → 0), and tart's gem dependency moves to
the fork pin (the plan's owner-ratified no-new-deps carve-out: same gem,
git source). Input latency and SIGWINCH delivery are at least as fast as
the poller shape (measured, declared budgets — the report's table, not a
gate equality).

### a. The fork seam — the CONTRACT (names builder-chosen, frozen observables)

On the fork branch `event-fd-seam` (repo `repos/RatatuiRuby`, worked
in-place; NEVER pushed, never any upstream engagement):

1. **fd exposure.** A public Ruby-side entry (e.g. an
   `input_wait_fds`-shaped module function on `RatatuiRuby`, or an
   equivalent documented surface) returns the fds a selector must await:
   the **tty fd** (an fd referring to the SAME tty device crossterm's
   event source reads — the fork's own opened/duped fd is acceptable; the
   device-queue readiness equivalence is the contract, and the exposed fd
   is never READ) and the **wake fd** (the read end of a fork-owned pipe).
   In the gem's headless/test mode the tty fd is NOT exposed (no tty
   exists); the wake fd IS (a pipe works at every seat). Returned fds are
   Integers; the exact returned shape (array/hash) is documented in the
   Builder Report and the fork CHANGELOG.
2. **The wake pipe's writers.** Exactly two, both fork-side: (i)
   `SyntheticEvents.push` writes a wake byte on EVERY push (the synthetic
   rail becomes self-waking — the poller's frame-cadence pump is
   replaced); (ii) a fork-side SIGWINCH watcher (its own signal-hook
   registration — crossterm's internal Signals set is untouchable;
   signal-hook supports independent registrations) writes a wake byte per
   delivered SIGWINCH. A public drain/read entry (or a documented
   read-the-byte protocol on the fd) re-arms the pipe; the drain NEVER
   blocks.
3. **The ready-read + the eager init.** `RatatuiRuby.poll_event(timeout:
   0.0)` — unchanged public semantics — is the non-blocking drain (the
   crossterm poll/read under `rb_thread_call_without_gvl`, exactly today's
   path, invoked only when a selector reports readiness). The seam
   EAGERLY initializes crossterm's global event source at first exposure
   (a warm-up `poll_event(timeout: 0.0)`): the source's signals pipe is
   lazily registered at first poll, and a SIGWINCH delivered before that
   registration is lost (the lazy-init race) — a seam that exposes the
   wake fd without warming the source is a DEFECT. The fork adds NO
   GVL-held blocking wait anywhere on the input path; the existing no-ubf
   GVL-free call (events.rs:391-396) is not weakened.
4. **Degrade safely.** Headless/test mode: no tty fd, no raise, the wake
   path functional; a dead/EOF'd tty must surface as a returning
   (readable-with-EOF or erroring) wait, never a wedge — the I75 wedge
   class dies structurally.
5. **Fork hygiene.** The fork's own suite green (`rake test` = compile +
   test:ruby + test:rust; the base arm measured 1460 runs / 0F / 0E / 2S
   + cargo 64); new fork tests prove §a1-§a4 (the SIGWINCH→wake→Resize
   round-trip via `Process.kill("WINCH", Process.pid)` is the
   deterministic instrument); a fork CHANGELOG "Unreleased" entry names
   the seam; no upstream files touched beyond the fork's own tree; any
   Rust-dependency addition is limited to re-using crates ALREADY in the
   fork's lock (signal-hook et al.) and is itemized in the report.
6. **Never pushed.** The branch exists locally only; the Gemfile pin's
   remote resolution is the owner's at landing. Fork porcelain may carry
   only the fork touch set + gitignored build artifacts.

### b. The tart input seam — `lib/tart/core/loop.rb` + the session contract

1. `Poller` is deleted from the boot path; in its place an **fd-driven
   input producer** on the reactor: task(s) that `IO#wait_readable`-park
   on the session's exposed fds and, on readiness, (i) for the wake fd —
   drain the byte(s) and push the existing `:wake` sentinel onto `@events`
   when `synthetic_pending?` (the poller's rail, preserved); (ii) for the
   tty fd — call `session.poll_event(timeout: 0)` and push each returned
   event onto `@events`. The idle park (`@events.pop`), `process`, the
   dirty gate, the animation pacing, and the `@ready`/state-signal rail
   are UNTOUCHED observables.
2. **The session contract** (the `Session` duck in `lib/tart/tui.rb`):
   gains an optional `input_wait_fds` (forwards to the gem seam; EMPTY
   when no real terminal — the input producer no-ops, synthetic events
   remain the test rail, and there is NO hot-spin: no polling timer
   replaces the poller). `Loop` asks
   `session.input_wait_fds if session.respond_to?(:input_wait_fds)` —
   non-exposing doubles keep working unchanged.
3. **Teardown**: the input producer is a task — stopped with the reactor's
   task stop at loop teardown (no join, no linger class). The I103
   boot/teardown `signal_state_change` broadcasts keep their exact seats,
   re-seated on the input producer's lifecycle. `Loop` exposes the
   producer (an `input_seam`-shaped reader) with a `stopped?`-observable
   for the re-derived pins.
4. `lib/tart/core/poller.rb` is DELETED (the class, `PollerLingerError`,
   and the I107 exemption comment die with it). No other lib file's
   behavior changes; `tui.rb`'s diff is confined to the Session seam
   (§a of the touch set) — the I75 SignalGuard body is byte-untouched.
5. **ScriptedSession** (`test/test_helper.rb`): gains a pipe-backed
   `input_wait_fds` + wake writes on `push_native`/`push_event` (and its
   `poll_event(timeout: 0)` pops without the modeled sleep when the
   timeout is 0) — the kernel tests keep driving native + synthetic
   events through the REAL input path, not a bypass.

### c. The dependency move

`tart.gemspec`'s `spec.add_dependency "ratatui_ruby", "1.5.0"` (+ its
two-line I01 comment) is REMOVED; the Gemfile carries
`gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`
with a comment recording the carve-out and the owner-side
restore-at-upstreaming follow-up; `Gemfile.lock` regenerates (the GIT
source + the version move 1.5.0 → 1.5.2-from-fork). NO other dependency
changes (the lock's only movement is the ratatui_ruby source/version +
the standing self-heal class). The pin jump is behavior-neutral by the
§1c evidence; the delivered suite green under the fork pin is the
end-proof.

### d. Untouched laws (the no-regression frame)

Wire/session bytes, all goldens, the rig scenarios, and every frozen
neighbor (§4 of Grounds) byte-held; the I103 determinism properties
(C1 stays 0; C2/C3 echoed with any delta itemized — the re-derived
kernel pins may legitimately reshape the modeled-poll sleep); the I105/I108 render surfaces byte-held (I108
itself is NOT in this base — its landing is the owner's); the
file_mutation_queue Mutex exemption intact; the six-leg signal-hygiene
harness runs unedited; no new runtime deps beyond the source pin of the
same gem; no wall-clock synchronization asserts in any test.

### e. Unit pins (name-filtered; the AC freezes the exact enumeration)

SEVEN superseded names (defs gone at delivered; 7 defs at base — the
membership term):
`test_raising_event_handler_terminates_poller_and_reraises`,
`test_raising_renderer_terminates_poller_and_reraises`,
`test_raising_work_terminates_poller_and_reraises`,
`test_native_events_round_trip_through_poller_and_queue` (all four
RE-DERIVED under new names),
`test_poller_stop_surfaces_missed_join` (kernel_carryin_test.rb:94),
`test_teardown_poller_linger_error_is_contained_on_the_signal_path`
(signal_hygiene_test.rb:185),
`test_teardown_poller_linger_error_still_surfaces_off_the_signal_path`
(signal_hygiene_test.rb:210) (these three RETIRED — their classes die
with the thread; NOT re-derived).

FIVE new/re-derived pins (delivered defs):
`test_raising_event_handler_stops_the_input_seam_and_reraises`,
`test_raising_renderer_stops_the_input_seam_and_reraises`,
`test_raising_work_stops_the_input_seam_and_reraises` (kernel_carryin —
the I02 observables, re-seated on the seam's `stopped?`),
`test_native_events_round_trip_through_the_fd_input_seam` (loop_test —
ScriptedSession's pipe: push_native → wake byte → input producer →
dispatch, deterministic, no wall),
`test_synthetic_push_wakes_the_idle_loop_over_the_wake_fd` (loop_test —
a foreign-thread `push_event` surfaces without any timer: the §1d law).
Membership: **1664 → 1662** (want = 1664 + new − 7 + sup; sup = remaining
defs of the seven superseded names = 7 at base, 0 delivered).

### f. Boundaries

**MAY touch — tart (the lane's 11 paths, exactly):**
`lib/tart/core/poller.rb` (deleted), `lib/tart/core/loop.rb`,
`lib/tart/tui.rb` (the Session seam only), `tart.gemspec`, `Gemfile`,
`Gemfile.lock`, `CHANGELOG.md`, `test/test_helper.rb`,
`test/kernel_carryin_test.rb`, `test/loop_test.rb`,
`test/signal_hygiene_test.rb`.

**MAY touch — fork (repo `repos/RatatuiRuby`, branch `event-fd-seam`,
worked in-place; enumerated for the judge's confinement check):**
`ext/ratatui_ruby/src/` (events.rs + the registration surface +
Cargo.toml/Cargo.lock if an already-locked crate is re-used),
`lib/ratatui_ruby.rb` and/or a new `lib/ratatui_ruby/` seam file,
`lib/ratatui_ruby/synthetic_events.rb`, `test/` (new seam tests),
`CHANGELOG.md`.

**MUST NOT:** any upstream repo engagement (no push/issue/PR anywhere;
the fork branch stays local); any file outside the two touch sets (the
12 frozen neighbors §4; `test/support/signal_hygiene_harness.rb`
UNTOUCHED; `bin/tart` untouched); any new RUNTIME ruby dependency; any
Thread/Mutex/CV/Queue introduction anywhere in lib/ (the census tightens,
never loosens); any change to `poll_event`'s public timeout semantics; any
serial-suite or wall-clock-sync test arm; any commit in EITHER repo
(builders never commit — the judge's `git log <base>..` at both repos is
the proof; base = `dd178bc` tart / `10dd180` fork).

### g. Output format (the Builder Report carries)

Raw tables only: (§seam) the exact exposed Ruby API names + returned
shapes + the fork CHANGELOG excerpt; (§fork-suite) the rake test output
tail (runs/assertions/F/E/S + cargo line); (§census) the seven probe
outputs at the delivered tree; (§suite) both suite-par arms' PARALLEL_OK/
COVERAGE_OK lines with walls; (§measurements) the latency table —
key→dispatch and SIGWINCH→dispatch, base (poller, measured at `dd178bc`
BEFORE the deletion) vs delivered (seam), medians + p95 over ≥20 samples
each, the declared budgets, and the method (tmux pty + the loop's
dispatch counter); (§pins) the 5 new pin names with their file:line;
(§diff-map) per-file diff summaries for BOTH repos; (§PHASE 0) any
contract disagreement, itemized; STATUS line.

## Lane plan

ONE lane, `core`, repo `tart` (the fork work rides the same lane's letter
— the builder works `repos/RatatuiRuby` in-place on the local branch; the
lane worktree + branch materialize for tart only; the judge's post-flight
covers both repos). Effort: HIGH (the standing dispatch routing; the
spawn pin is the driver's).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/core/poller.rb
    - lib/tart/core/loop.rb
    - lib/tart/tui.rb
    - tart.gemspec
    - Gemfile
    - Gemfile.lock
    - CHANGELOG.md
    - test/test_helper.rb
    - test/kernel_carryin_test.rb
    - test/loop_test.rb
    - test/signal_hygiene_test.rb
```

## Acceptance Criteria

## Acceptance Criteria — I109 ratatui-event-fd-seam

**AC1 — the census end-state (machine-checked).** At the delivered tree:
SPAWN = **0** (`grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/`),
`lib/tart/core/poller.rb` ABSENT, zero `Poller`/`PollerLingerError` references
in `lib/`+`test/`+`bin/`, TCUR = 0, CV = 0, QUEUE = 0, MUTEX = exactly 2 both
in `file_mutation_queue.rb` WITH its named-exemption comment intact (the
I107 OQ2 row survives; only the poller row retires), C1 = 0 (C2/C3 echoed,
any delta itemized — never frozen at today's value). Suite membership moves
**1664 → 1662** exactly (want = 1664 + new − 7 + sup; the seven superseded
names and five new pins enumerated in Specification §e; a 6th skip is a
finding, as ever).

**AC2 — the fork seam + fork hygiene.** The fork branch `event-fd-seam`
exists LOCALLY at `repos/RatatuiRuby` (cut from `10dd180`; never pushed —
no `origin/event-fd-seam` ref; zero commits on top of `10dd180`;
porcelain confined to the fork touch set + gitignored build artifacts) and
the upstream clone is untouched (`10dd180`, clean). The seam satisfies the
Specification §a contract: fds exposed as Integers; a self-SIGWINCH makes
a wake fd readable AND `poll_event(timeout: 0.0)` returns the Resize event
(deterministic, ≤ 250 ms cold — the declared sanity budget; the
at-least-as-fast parity itself is the report's measured table, AC4); the
wake re-arms after drain; `SyntheticEvents.push` wakes the fd; the
ready-read is non-blocking (the GVL-free call path preserved); the fork's
own suite green with growth (base 1460 runs / 0F / 0E / 2S + cargo 64;
delivered ≥ 1461 with the seam tests present) and a fork CHANGELOG entry.

**AC3 — the fiber-native input path (tart).** The poller Thread is
deleted; the input producer parks on the session's fds via
`IO#wait_readable` on the reactor (zero new threads/mutexes/CVs/queues);
the `:wake` rail, idle park, dispatch, dirty gate, and the I103 lifecycle
broadcasts are preserved observables; teardown stops the producer with a
`stopped?`-observable (no join/linger class); ScriptedSession rides the
REAL input path (pipe-backed fds); the five §e pins green name-filtered
(exactly 5 runs, 0F/0E/0S) with zero wall-clock synchronization.

**AC4 — determinism, velocity, latency.** The parallel suite green at the
scrubbed seat both arms (PARALLEL_OK want-literal + COVERAGE_OK + skips=5;
wall ≤ 150 s); the pin-jump neutrality holds (the base arm runs the
pre-fork gem unchanged); the Builder Report §measurements carries the
base-vs-delivered latency table (key→dispatch, SIGWINCH→dispatch; ≥20
samples each; medians + p95; the delivered medians at least as fast as the
base medians within the declared load tolerance — itemized, never a gate
equality).

**AC5 — the dependency move.** Delivered tree: `tart.gemspec` carries no
`ratatui_ruby` dependency; `Gemfile` pins
`github: "jetpks/RatatuiRuby"` + `branch: "event-fd-seam"` with the
carve-out comment; bundler resolves the gem FROM THE FORK PATH at the loop
seat (local override; `RatatuiRuby::VERSION` = the fork branch's 1.5.2);
the lock's only movement is the ratatui source/version + the standing
heal class; no other dependency changes anywhere.

**AC6 — no-regression net.** s19 rig green (both continuation rows);
the 5-scenario parity sweep green; the wire/session battery byte-exact
(BODY `25b2d9e9…c1ced` / NBODY 1 / TOOLS `af3bf2d7…49a15` / params
`d4cc39c6…7b30` / SESSION_GOLDEN_OK all-7); the 12-row frozen-neighbor
table held; scope confined to the two touch sets; CHANGELOG entries in
both repos; the s9 lane-worktree layout artifact and the wire BODY
cwd-path dependence judge by canonical-path/same-path re-prove (I36/I46/
I51/I103/I105), never a gate amendment.

```gates
---
# I109 gate battery — 11 gates, era prefix t109 (mktemp scratch /tmp/t109*;
# repo-cwd scratch t109cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's cold
# measurements at repos/tart @ dd178bc (project/ratatui-event-fd-seam =
# origin/main post-PR-#29; porcelain = t104cache/ + t105cache/ + t108cache/
# only, all ^t[0-9]-exempt) and repos/RatatuiRuby @ 10dd180 (stable, clean).
# THE MEASUREMENT PREFIX (I102 PATH contract + I104 TART_* seat scrub): every
# suite-bearing leg runs env -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color
# COLORTERM=truecolor with the ambient TART_* namespace scrubbed EXCEPT
# TART_TEST_JOBS/TART_E2E_SPACE. NEVER -W0; /bin/sh no set -e; sentinel echo
# + stdout_match; NO case inside $( ); shas diff-checked never re-typed;
# heredoc bodies at cmd-indent; NEVER nohup; builders never commit (BOTH
# repos — base dd178bc tart / 10dd180 fork). RIG LEGS: the private-tmux
# prefix + SHORT --out names. THE DECLARED-RED SMOKE-EXECUTION LAW: every
# gate body ran COLD at base before freeze — the five declared-new gates
# (census, fd-seam, loop-units, integration-shape, fork-scope) RED on their
# discriminating legs with the command mechanics PROVEN; the six carried/
# base-green gates GREEN. THE OVERRIDE PREAMBLE (delivered tart-seat legs;
# harmless at base): FORK=<machine-pinned fork clone>; bundle config set
# --local local.ratatui_ruby "$FORK" (bundler local-override branch-match;
# the fork clone sits ON event-fd-seam during the loop — I109 Grounds §1c).
- id: fork-suite
  ac: AC2
  cwd: repos/RatatuiRuby
  timeout: 900
  cmd: |-
    # The fork's own suite (compile + test:ruby + test:rust). Base arm
    # (branch != event-fd-seam): EXACTLY the measured base literals (1460
    # runs / 0F / 0E / 2S — cold this session, 24.5s incl. cargo 64). Fork
    # arm: green WITH GROWTH (>= 1461 runs; the seam tests present — the
    # presence tripwire is a file-count, the proof is the suite itself).
    # Gemfile.lock does not move under ruby 4.0.10 (verified cold).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec rake test 2>&1)
    ec=$?
    printf '%s\n' "$out" | grep -E '^[0-9]+ runs, ' | tail -1
    printf '%s\n' "$out" | grep -c 'test result: ok' | sed 's/^/cargo_ok_lines=/'
    [ "$ec" -eq 0 ] || { echo "FAIL fork-suite: rake test ec=$ec"; printf '%s\n' "$out" | tail -8; exit 1; }
    runs=$(printf '%s\n' "$out" | grep -oE '^[0-9]+ runs,' | tail -1 | grep -oE '[0-9]+')
    branch=$(git rev-parse --abbrev-ref HEAD)
    echo "BRANCH=$branch RUNS=$runs"
    if [ "$branch" = "event-fd-seam" ]; then
      [ "$runs" -ge 1461 ] || { echo "FAIL fork-suite: fork arm wants >=1461 runs (seam tests absent?), got $runs"; exit 1; }
      [ "$(git status --porcelain -- test | grep -cE '^\?\? test/.*\.(rb)$|^\s*M\s+test/')" -ge 1 ] || { echo "FAIL fork-suite: no new/modified fork test files"; exit 1; }
    else
      [ "$runs" -eq 1460 ] || { echo "FAIL fork-suite: base arm wants exactly 1460 runs, got $runs"; exit 1; }
    fi
    printf '%s\n' "$out" | grep -q '0 failures, 0 errors' || { echo "FAIL fork-suite: F/E drift"; exit 1; }
    echo "FORK_SUITE_OK branch=$branch runs=$runs"
  expect:
    exit_code: 0
    stdout_match: FORK_SUITE_OK
- id: fd-seam
  ac: AC2
  cwd: repos/RatatuiRuby
  timeout: 300
  cmd: |-
    # The seam contract probe, HEADLESS seat, guarded (declared-RED at base:
    # the respond_to? guard prints a clean FAIL line — mechanics proven cold).
    # Delivered legs: fds are Integers; self-SIGWINCH -> a wake fd readable
    # AND poll_event(0) returns Resize within the declared 250ms budget;
    # drain re-arms (a second WINCH reads again); SyntheticEvents.push wakes;
    # the ready-read is non-blocking (200 calls budgeted). Shape-tolerant:
    # Hash or Array exposure both normalize.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec rake compile >/dev/null 2>&1 || { echo "FAIL fd-seam: rake compile"; exit 1; }
    S=$(mktemp -d /tmp/t109fs.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "ratatui_ruby"
    unless RatatuiRuby.respond_to?(:input_wait_fds)
      puts "FAIL fd-seam: RatatuiRuby.input_wait_fds absent (the fork seam is this lane's deliverable — declared RED at base)"
      exit 1
    end
    raw = RatatuiRuby.input_wait_fds
    fds = raw.is_a?(Hash) ? raw.values : raw
    fds = fds.flatten
    abort "FAIL fd-seam: no fds exposed (#{raw.inspect})" if fds.empty?
    abort "FAIL fd-seam: non-Integer fd (#{fds.inspect})" unless fds.all? { |f| f.is_a?(Integer) && f > 2 }
    ios = fds.map { |fd| IO.for_fd(fd, autoclose: false) }
    readable = ->(bound) { ios.select { |io| io.wait_readable(bound) } }
    # Warm the event source (the seam's eager init makes crossterm's
    # signals pipe live BEFORE the WINCH — the lazy-init race is a defect).
    RatatuiRuby.poll_event(timeout: 0.0)
    t0 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
    Process.kill("WINCH", Process.pid)
    woke = readable.call(0.5)
    abort "FAIL fd-seam: no fd readable after SIGWINCH" if woke.empty?
    ev = RatatuiRuby.poll_event(timeout: 0.0)
    dt = Process.clock_gettime(Process::CLOCK_MONOTONIC) - t0
    abort "FAIL fd-seam: WINCH woke a fd but poll_event(0) returned #{ev.inspect}" if ev.nil? || ev.none?
    abort "FAIL fd-seam: first event after WINCH is #{ev.class}, want Resize" unless ev.is_a?(RatatuiRuby::Event::Resize)
    abort "FAIL fd-seam: WINCH->Resize took #{(dt * 1000).to_i}ms (budget 250ms)" if dt > 0.25
    woke.each { |io| begin; io.read_nonblock(64); rescue; end }
    Process.kill("WINCH", Process.pid)
    abort "FAIL fd-seam: wake fd did not re-arm after drain" if readable.call(0.5).empty?
    woke.each { |io| begin; io.read_nonblock(64); rescue; end }
    RatatuiRuby::SyntheticEvents.push(RatatuiRuby::Event::Resize.new(width: 80, height: 24))
    abort "FAIL fd-seam: SyntheticEvents.push did not wake a fd" if readable.call(0.5).empty?
    woke.each { |io| begin; io.read_nonblock(64); rescue; end }
    t1 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
    200.times { e = RatatuiRuby.poll_event(timeout: 0.0); abort "FAIL fd-seam: poll_event raised during the non-blocking sweep" if e.nil? && false }
    sweep = Process.clock_gettime(Process::CLOCK_MONOTONIC) - t1
    abort "FAIL fd-seam: 200 non-blocking polls took #{(sweep * 1000).to_i}ms (budget 2000ms — the read must not block)" if sweep > 2.0
    puts "FD_SEAM_PROBE_OK fds=#{fds.inspect} winch_to_resize_ms=#{(dt * 1000).to_i} sweep_ms=#{(sweep * 1000).to_i}"
    RUBY
    out=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby "$S/probe.rb" 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    rm -rf "$S"
    [ "$ec" -eq 0 ] || { echo "FAIL fd-seam: probe ec=$ec (seam absent at base = declared RED; a contract leg red at delivered = a finding)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'FD_SEAM_PROBE_OK' || { echo "FAIL fd-seam: sentinel"; exit 1; }
    echo "FD_SEAM_OK"
  expect:
    exit_code: 0
    stdout_match: FD_SEAM_OK
- id: fork-scope
  ac: AC2
  cwd: repos/RatatuiRuby
  timeout: 120
  cmd: |-
    # Fork discipline, machine-checked: the branch is LOCAL (event-fd-seam,
    # cut from 10dd180 — RED at base where HEAD=stable); ZERO commits on
    # top of 10dd180 (builders never commit); porcelain confined to the
    # fork touch set; no remote branch was created (never pushed); the
    # upstream clone untouched.
    branch=$(git rev-parse --abbrev-ref HEAD)
    echo "BRANCH=$branch"
    [ "$branch" = "event-fd-seam" ] || { echo "FAIL fork-scope: HEAD is $branch, want event-fd-seam (the fork branch is this lane's deliverable — declared RED at base)"; exit 1; }
    [ -z "$(git log 10dd180..HEAD --oneline)" ] || { echo "FAIL fork-scope: commits on the fork branch (builders never commit):"; git log 10dd180..HEAD --oneline | head -5; exit 1; }
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(ext/|lib/|test/|CHANGELOG\.md|Cargo\.(toml|lock)|Gemfile\.lock)$' || true)
    if [ -n "$bad" ]; then echo "FAIL fork-scope: out-of-touch-set fork paths:"; echo "$bad"; exit 1; fi
    if git rev-parse -q --verify origin/event-fd-seam >/dev/null; then echo "FAIL fork-scope: origin/event-fd-seam exists — the branch was pushed (owner-only at landing)"; exit 1; fi
    up=$(git -C ../RatatuiRuby-upstream rev-parse HEAD)
    [ "$up" = "10dd1806db2f7ecda1ee38a6ec1d935aae0e1b6e" ] || { echo "FAIL fork-scope: upstream clone moved ($up)"; exit 1; }
    [ -z "$(git -C ../RatatuiRuby-upstream status --porcelain)" ] || { echo "FAIL fork-scope: upstream clone dirty"; exit 1; }
    echo "FORK_SCOPE_OK branch=$branch no_push=no_origin_ref upstream=untouched"
  expect:
    exit_code: 0
    stdout_match: FORK_SCOPE_OK
- id: integration-shape
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The dependency move, machine-checked at the tree cwd (the lane
    # worktree at judge time; repos/tart at rehearsal). Declared-RED at
    # base: the Gemfile pin absent (clean grep FAIL — mechanics proven).
    # Delivered: the pin present (jetpks fork + branch), the gemspec dep
    # GONE, bundler resolves the gem FROM THE FORK PATH (local override set
    # by the body; compile idempotent at the fork), VERSION from the fork,
    # and the lock movement confined to the ratatui/git-section/heal class.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    grep -q 'jetpks/RatatuiRuby' Gemfile || { echo "FAIL integration-shape: no fork pin in Gemfile (the dependency move is this lane's deliverable — declared RED at base)"; exit 1; }
    grep -q 'branch: "event-fd-seam"' Gemfile || { echo "FAIL integration-shape: the pin does not name the event-fd-seam branch"; exit 1; }
    if grep -q 'add_dependency "ratatui_ruby"' tart.gemspec; then echo "FAIL integration-shape: the gemspec still pins ratatui_ruby (an exact-version gemspec dep cannot resolve a git source — Grounds 1c)"; exit 1; fi
    branch=$(git -C "$FORK" rev-parse --abbrev-ref HEAD)
    [ "$branch" = "event-fd-seam" ] || { echo "FAIL integration-shape: the fork clone sits on $branch (the override needs the branch checked out)"; exit 1; }
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    (cd "$FORK" && env -u BUNDLE_GEMFILE PATH="$P" bundle exec rake compile) >/dev/null 2>&1 || { echo "FAIL integration-shape: fork rake compile"; exit 1; }
    bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle install >/dev/null 2>&1 || { echo "FAIL integration-shape: bundle install under the fork pin"; exit 1; }
    info=$(bundle info ratatui_ruby 2>/dev/null | head -3)
    printf '%s\n' "$info"
    printf '%s\n' "$info" | grep -q "$FORK" || { echo "FAIL integration-shape: ratatui_ruby does not resolve from the fork path"; exit 1; }
    ver=$(env -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -rratatui_ruby -e 'print RatatuiRuby::VERSION' 2>&1)
    [ "$ver" = "1.5.2" ] || { echo "FAIL integration-shape: fork VERSION is $ver, want 1.5.2 (the pin jump is part of the move)"; exit 1; }
    stray=$(git diff -- Gemfile.lock | grep '^[+-][^+-]' | grep -vE 'ratatui|remote:|revision:|branch:|checksum:|^(GIT|GEM|PATH|PLUGIN)|specs:|dependencies:|name:|version:|platform:|rubygems|bundler|tart \(|  [a-z]' || true)
    if [ -n "$stray" ]; then echo "FAIL integration-shape: lock movement beyond the ratatui/heal class:"; echo "$stray"; exit 1; fi
    echo "INTEGRATION_SHAPE_OK fork_path=$FORK version=$ver"
  expect:
    exit_code: 0
    stdout_match: INTEGRATION_SHAPE_OK
- id: census
  ac: AC1
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # The I107 census at the delivered end-state. Declared-RED at base on
    # exactly the three seam legs (SPAWN=1, poller.rb present, Poller
    # references present — all verified cold at dd178bc); the remaining
    # legs (TCUR/MUTEX/CV/QUEUE/exemption-comment/C1) are base-green
    # regression guards.
    sp=$(grep -rnE '\b(Thread\.new|Thread\.start|Thread\.kill|Thread\.pass|Thread\.stop)\b' lib/ | wc -l | tr -d ' ')
    echo "SPAWN=$sp"
    [ "$sp" -eq 0 ] || { echo "FAIL census: SPAWN=$sp (want 0 — the poller thread is this lane's deliverable to delete; declared RED at base where SPAWN=1 at lib/tart/core/poller.rb:44)"; exit 1; }
    [ ! -e lib/tart/core/poller.rb ] || { echo "FAIL census: lib/tart/core/poller.rb still present"; exit 1; }
    pr=$(grep -rn 'PollerLingerError\|Core::Poller\|:Poller\b' lib/ test/ bin/ | grep -v '^\s*#' | wc -l | tr -d ' ')
    [ "$pr" -eq 0 ] || { echo "FAIL census: $pr Poller references remain:"; grep -rn 'PollerLingerError\|Core::Poller\|:Poller\b' lib/ test/ bin/ | grep -v '^\s*#' | head -5; exit 1; }
    tc=$(grep -rn 'Thread\.current' lib/ | wc -l | tr -d ' '); [ "$tc" -eq 0 ] || { echo "FAIL census: TCUR=$tc"; exit 1; }
    cv=$(grep -rn 'ConditionVariable' lib/ | wc -l | tr -d ' '); [ "$cv" -eq 0 ] || { echo "FAIL census: CV=$cv"; exit 1; }
    q=$(git grep -nE '\bQueue\.new\b' -- lib/ | grep -v 'Async::Queue.new' | wc -l | tr -d ' '); [ "$q" -eq 0 ] || { echo "FAIL census: QUEUE=$q"; exit 1; }
    mx=$(grep -rn 'Mutex\.new' lib/)
    echo "$mx"
    [ "$(printf '%s\n' "$mx" | wc -l | tr -d ' ')" -eq 2 ] || { echo "FAIL census: MUTEX literal count"; exit 1; }
    printf '%s\n' "$mx" | grep -qv 'file_mutation_queue\.rb' && { echo "FAIL census: a Mutex outside file_mutation_queue"; exit 1; }
    grep -q 'ACROSS THE THREE CALL SEATS' lib/tart/tools/support/file_mutation_queue.rb || { echo "FAIL census: the named-exemption comment (I107 OQ2) damaged"; exit 1; }
    c1=$(git grep -n 'wait_until' -- test/ | wc -l | tr -d ' '); echo "C1=$c1 C2=$(git grep -nE '^[[:space:]]*sleep([[:space:](]|$)' -- test/ | wc -l | tr -d ' ') C3=$(git grep -nE 'deadline = (Process\.clock_gettime|monotonic)' -- test/ | wc -l | tr -d ' ')"
    [ "$c1" -eq 0 ] || { echo "FAIL census: C1=$c1 (wait_until returned)"; exit 1; }
    echo "CENSUS_OK spawn=0 tcur=0 cv=0 queue=0 mutex=2_exemption_intact c1=0"
  expect:
    exit_code: 0
    stdout_match: CENSUS_OK
- id: loop-units
  ac: AC3
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The five new/re-derived pins, name-filtered standalone (THE EXECUTABLE
    # FORM — rake's loader never sees the pattern token). Smoke-executed
    # cold at base: the command RUNS, 0 runs, no loader abort (the declared
    # RED — the pins are this lane's deliverable). Delivered: EXACTLY 5
    # runs, 0F/0E/0S.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/stops_the_input_seam|fd_input_seam|wake_fd|input_seam/"]); require_relative "test/kernel_carryin_test"; require_relative "test/loop_test"; require_relative "test/signal_hygiene_test"' 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    runs=$(printf '%s\n' "$out" | grep -oE '^([0-9]+) runs?' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runs" ] || runs=0
    [ "$runs" -eq 5 ] || { echo "FAIL loop-units: want exactly 5 pin runs, got $runs (0 = the declared RED at base — the pins are this lane's deliverable)"; exit 1; }
    [ "$ec" -eq 0 ] || { echo "FAIL loop-units: pins red (ec=$ec)"; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL loop-units: F/E/S drift"; exit 1; }
    echo "LOOP_UNITS_OK runs=$runs"
  expect:
    exit_code: 0
    stdout_match: LOOP_UNITS_OK
- id: suite-par
  ac: AC4
  cwd: repos/tart
  timeout: 1200
  cmd: |-
    # PARALLEL-ONLY (owner law 2026-11-22). Membership self-derivation:
    # want = 1664 + new - 7 + sup. 1664 = the dd178bc base membership,
    # measured cold this session at the canonical seat AND a scratch clone
    # (PARALLEL_OK runs=1664 assertions=12064 failures=0 errors=0 skips=5
    # wall=36.8s + COVERAGE_OK 1664/1664) — NOTE: I108's +9 pins are NOT
    # in this base (Grounds 0). new = the 5 declared pin names (grep the
    # 3 test files; 0 at base); sup = remaining defs of the 7 superseded
    # names (7 at base, 0 delivered) -> want=1664 at base, 1662 delivered.
    # Assertion counts vary — NEVER pinned. No retry belt: any red is
    # fatal (itemize-and-defend).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    new=$(grep -hoE 'def test_(raising_event_handler_stops_the_input_seam_and_reraises|raising_renderer_stops_the_input_seam_and_reraises|raising_work_stops_the_input_seam_and_reraises|native_events_round_trip_through_the_fd_input_seam|synthetic_push_wakes_the_idle_loop_over_the_wake_fd)' test/kernel_carryin_test.rb test/loop_test.rb test/signal_hygiene_test.rb | wc -l | tr -d ' ')
    sup=$(cat test/kernel_carryin_test.rb test/loop_test.rb test/signal_hygiene_test.rb | grep -cE 'def test_(raising_event_handler_terminates_poller_and_reraises|raising_renderer_terminates_poller_and_reraises|raising_work_terminates_poller_and_reraises|native_events_round_trip_through_poller_and_queue|poller_stop_surfaces_missed_join|teardown_poller_linger_error_is_contained_on_the_signal_path|teardown_poller_linger_error_still_surfaces_off_the_signal_path)' || true)
    want=$((1664 + new - 7 + sup))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new superseded=$sup want=$want"
    # The lever-(b) cache idiom (I104 frozen law) rides the absent arm only.
    ck_dir=${T109_CACHE:-$PWD/t109cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$arm" = absent ]; then
      ck_k=$(ck_key par-a1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
      if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
        echo "CACHE_HIT key=$ck_k"
        pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
      else
        echo "CACHE_MISS key=$ck_k"
        env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
        pec=$?
        echo "$pec" > "$ck_e"
        pout=$(cat "$ck_t")
      fi
    else
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t109-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t109-sp-par.log)
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL suite-par: parallel runs drift (want $want)"; exit 1; }
    printf '%s\n' "$pout" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL suite-par: parallel F/E/S drift"; exit 1; }
    printf '%s\n' "$pout" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL suite-par: coverage audit literal"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=$arm want=$want parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: s19-rig
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # Carried VERBATIM from I105/I108 (the fixed-width no-regression
    # instrument; re-verified GREEN cold at dd178bc this session — ec=0,
    # both continuation rows). Private-tmux prefix + SHORT out dir. The
    # delivered tree runs the REAL pty input path through the fd seam.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t109tm.XXXXXX)
    rm -rf tmp/t109-s19
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t109-s19 >/tmp/t109-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t109-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t109-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t109-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t109-s19
    echo "S19_RIG_OK ec=0 continuations=present"
  expect:
    exit_code: 0
    stdout_match: S19_RIG_OK
- id: parity-sweep
  ac: AC6
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # Carried VERBATIM from I105/I108 (all 5 green cold at dd178bc this
    # session). Private-tmux prefix + SHORT out dirs. The s9 lane-worktree
    # layout artifact judges by canonical-path re-prove.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do
      TM=$(mktemp -d /tmp/t109tm.XXXXXX)
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t109-$short"
      env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t109-$short" >"/tmp/t109-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t109-$short.log"; }
      rm -rf "tmp/t109-$short"
    done
    [ "$ok" -eq 1 ] || { echo "FAIL parity-sweep: a scenario red (candidates above)"; exit 1; }
    echo "PARITY_SWEEP_OK 5/5"
  expect:
    exit_code: 0
    stdout_match: PARITY_SWEEP_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Carried VERBATIM from I105/I108 (all four literals re-verified
    # byte-exact cold at dd178bc this session — the BODY literal is the
    # canonical-cwd repos/tart measurement per the I105 F9 adjudication;
    # the lane-seat BODY judges by the same-path swap). Private-tmux prefix.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t109tm.XXXXXX)
    rm -rf tmp/t109-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t109-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t109-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t109-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t109-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t109sg.XXXXXX)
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
    rm -rf "$S"
    printf '%s\n' "$sgout" | tail -2
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden probe ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q 'SESSION_GOLDEN_OK' || { echo "FAIL wire-golden: session sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # GREEN at the base tree (the *) arm tolerates ONLY the standing
    # Gemfile.lock self-heal class + the ^t[0-9] scratch exemption. Lane
    # arm: every porcelain path inside the 11-path frozen touch set
    # (suffix-tolerant glob; the deleted poller.rb shows as D and matches).
    # The 12-file frozen-neighbor sha table byte-held at BOTH arms (all
    # twelve measured at dd178bc this session — the I105/I107-era bytes).
    # Shas generated programmatically from the cold base run (never
    # re-typed).
    S=$(mktemp -d /tmp/t109sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    f30c3bd18525dd1c062ae6ed5425cdad5ae3720e715ad6b56e7d446782a7e962  lib/tart/render/editor.rb
    743e42f2e56323f5f19fa8477a887aae814dffd63afbf456a3783ccc4af053ac  lib/tart/render/text.rb
    e708ddb06d395d54f8596ca7a1ffa1e5fca468a748a703a6a3d1469043c72073  lib/tart/render/panel.rb
    1f273ec21f416bcb239281c6c135d469f50674a483e5910101a1bf22709463c4  lib/tart/render/markdown.rb
    27c63c373aad76507af94be8f67088a17b5f2d034061e34c7763bab896ecb19e  lib/tart/render/bash_block.rb
    e79a9cb39cf91a778f637207f33ad0216652d5e89f2b5d4756fd50bdcf4cfd2e  lib/tart/render/file_blocks.rb
    1960ba14d68c6c2843bc4672ac322197e2ab9691d76ee36a946e6a798d541bc3  lib/tart/render/tool_block.rb
    474907872c1dd5d25aba8050f9b398f6682baacc7a676907602afa85d7dfc97b  lib/tart/render/edit_block.rb
    3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
    52993b615c02d42b8eb2fe70de08e15cc1b8863fa04a8801b908a8bc983fadb1  lib/tart/render/selection.rb
    e3f84849535e6feb3db55110edf08ef413ff6849681ff14d5e44c71615977366  lib/tart/render/viewport.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    EOF
    shasum -a 256 lib/tart/render/editor.rb lib/tart/render/text.rb lib/tart/render/panel.rb lib/tart/render/markdown.rb lib/tart/render/bash_block.rb lib/tart/render/file_blocks.rb lib/tart/render/tool_block.rb lib/tart/render/edit_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb bin/tart > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*ratatui-event-fd-seam*)
        allow='^(lib/tart/core/(loop|poller)\.rb|lib/tart/tui\.rb|tart\.gemspec|Gemfile|Gemfile\.lock|CHANGELOG\.md|test/(test_helper|kernel_carryin_test|loop_test|signal_hygiene_test)\.rb)$' ;;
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

**Judgment notes.** The expected rehearsal verdict vector is RED on
exactly the five declared-new gates — `census` (SPAWN=1 + poller.rb
present + Poller refs at base; the TCUR/MUTEX/CV/QUEUE/comment/C1 legs
green), `fd-seam` (the respond_to? guard's clean FAIL), `loop-units`
(0 pin runs at base), `integration-shape` (the Gemfile pin grep), and
`fork-scope` (HEAD=stable, not the branch) — and GREEN on `fork-suite`
(base arm, 1460 exact), `suite-par` (want self-derives 1664 at base),
`s19-rig`, `parity-sweep`, `wire-golden`, `scope` (all five re-run cold
GREEN at base this session, before rehearse — the I95/I96 law). The
judge's s9 leg at the lane worktree may show the standing layout artifact
and the lane-seat wire BODY the cwd-path dependence — canonical-path/
same-path re-prove (I36/I46/I51/I103/I105), never a gate amendment. Any
wall-clock synchronization assert in a delivered TEST is a defect (the
I37/I103 owner law); gate-level budgets (the 250 ms seam sanity bound, the
150 s suite wall, the 2 s non-blocking sweep) are measurement legs, not
test asserts. The fork branch's build artifacts (`target/`, `*.bundle`,
`tmp/`, `.bundle/`) are gitignored — fork porcelain never shows them.
A forced change to any of the 12 frozen neighbors is a PHASE 0 finding;
an I108-side movement of `render/{chat,transcript}.rb` after that landing
is the recorded exception (Grounds §0), adjudicated then. The base-arm
suite cache (T109_CACHE / t109cache) is per-tree keyed and rides the
absent arm only.

## Builder Prompt

### core

# Lane `core` — iteration I109 ratatui-event-fd-seam (repos: RatatuiRuby-fork + tart; effort: HIGH)

You are the builder for lane `core` of architecture/I109-ratatui-event-fd-seam.md.
The Grounds and Acceptance Criteria sections of that file are your co-evidence —
read them from the arch file. The COMPLETE frozen Specification is embedded
below (verbatim, headings downshifted). Everything it says is binding; the
Boundaries block is the contract for PHASE 0.

## Hazards (read first)

- **TWO repos, ONE lane.** The tart lane worktree (the harness provisions it,
  branch `lane/I109-ratatui-event-fd-seam-core`, base `dd178bc`) is your tart
  seat. The fork work happens IN-PLACE at
  `/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`: cut the
  local branch `event-fd-seam` off stable `10dd180` (git switch -c), work
  uncommitted on it. NEVER push EITHER repo. NEVER touch
  repos/RatatuiRuby-upstream (read-only reference). Never any upstream
  issue/PR — upstream engagement is the owner's alone.
- **Builders never commit — in BOTH repos.** Leave both trees dirty; the
  judge's `git -C <repo> log <base>..` (dd178bc tart / 10dd180 fork) is the
  authoritative proof.
- **The bundler local override is the pin's loop-time resolution.** The
  Gemfile declares `github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`;
  at your seats it resolves via
  `bundle config set --local local.ratatui_ruby /Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (the fork clone must SIT on the branch — bundler's branch-match law) +
  `bundle exec rake compile` at the fork first (artifacts are gitignored
  there). At landing the owner pushes the branch and the remote resolves.
- **Your seat may be TART-laden.** Every suite-bearing command runs under
  the measurement prefix (the PATH contract + the TART_* scrub) — exact
  forms in Grounds §6. A seat-dependent red is a PHASE 0 finding, never a
  code change.
- **NO wall-clock anywhere — in lib/ OR in the tests you write.** The owner
  law (I37/I103): deterministic observables only (the wake fd's readiness,
  dispatch counters, the seam's stopped? state). A sleep/deadline in a new
  pin is a defect. Gate-level budgets are measurement legs, not tests.
- **The concurrency law TIGHTENS this entry.** You delete the last Thread
  in lib/. Do not introduce any Thread/Mutex/ConditionVariable/Queue
  anywhere; the file_mutation_queue exemption is untouched, not extended.
- **Frozen surfaces.** The 12-row neighbor sha table (Grounds §4), the I75
  SignalGuard body in tui.rb, the six-leg signal-hygiene harness
  (test/support/signal_hygiene_harness.rb — UNTOUCHED), the wire/session
  literals, and every I43/I94/I97 surface. The Gemfile.lock self-heal class
  at first `bundle exec` is adjudicated by restoring base bytes pre-report,
  never by committing.

## Touch set (exactly; the scope gates enforce it)

- tart (11 paths): lib/tart/core/poller.rb (DELETED), lib/tart/core/loop.rb,
  lib/tart/tui.rb (the Session seam only — the SignalGuard body
  byte-untouched), tart.gemspec, Gemfile, Gemfile.lock, CHANGELOG.md,
  test/test_helper.rb, test/kernel_carryin_test.rb, test/loop_test.rb,
  test/signal_hygiene_test.rb.
- fork (repos/RatatuiRuby @ event-fd-seam): ext/ratatui_ruby/src/ (+ the
  registration surface; Cargo.toml/Cargo.lock ONLY to re-use an
  already-locked crate — itemized), lib/ratatui_ruby.rb and/or a new
  lib/ratatui_ruby/ seam file, lib/ratatui_ruby/synthetic_events.rb,
  test/ (new seam tests), CHANGELOG.md.

## The frozen Specification (verbatim, headings downshifted)

####  Objective

Kill the last Thread in `lib/`: the jetpks fork (branch `event-fd-seam`, cut
from stable `10dd180`, LOCAL-ONLY during the loop) exposes an fd-based
event seam — the input-wait fds as selector-awaitable Integers — so tart's
own reactor (io-event, via the in-tree `IO#wait_readable` idiom) does the
waiting and crossterm's read runs GVL-free only when ready. The poller
Thread is deleted, its consumer becomes fiber-native end to end, the I107
census exemption retires (SPAWN 1 → 0), and tart's gem dependency moves to
the fork pin (the plan's owner-ratified no-new-deps carve-out: same gem,
git source). Input latency and SIGWINCH delivery are at least as fast as
the poller shape (measured, declared budgets — the report's table, not a
gate equality).

####  a. The fork seam — the CONTRACT (names builder-chosen, frozen observables)

On the fork branch `event-fd-seam` (repo `repos/RatatuiRuby`, worked
in-place; NEVER pushed, never any upstream engagement):

1. **fd exposure.** A public Ruby-side entry (e.g. an
   `input_wait_fds`-shaped module function on `RatatuiRuby`, or an
   equivalent documented surface) returns the fds a selector must await:
   the **tty fd** (an fd referring to the SAME tty device crossterm's
   event source reads — the fork's own opened/duped fd is acceptable; the
   device-queue readiness equivalence is the contract, and the exposed fd
   is never READ) and the **wake fd** (the read end of a fork-owned pipe).
   In the gem's headless/test mode the tty fd is NOT exposed (no tty
   exists); the wake fd IS (a pipe works at every seat). Returned fds are
   Integers; the exact returned shape (array/hash) is documented in the
   Builder Report and the fork CHANGELOG.
2. **The wake pipe's writers.** Exactly two, both fork-side: (i)
   `SyntheticEvents.push` writes a wake byte on EVERY push (the synthetic
   rail becomes self-waking — the poller's frame-cadence pump is
   replaced); (ii) a fork-side SIGWINCH watcher (its own signal-hook
   registration — crossterm's internal Signals set is untouchable;
   signal-hook supports independent registrations) writes a wake byte per
   delivered SIGWINCH. A public drain/read entry (or a documented
   read-the-byte protocol on the fd) re-arms the pipe; the drain NEVER
   blocks.
3. **The ready-read + the eager init.** `RatatuiRuby.poll_event(timeout:
   0.0)` — unchanged public semantics — is the non-blocking drain (the
   crossterm poll/read under `rb_thread_call_without_gvl`, exactly today's
   path, invoked only when a selector reports readiness). The seam
   EAGERLY initializes crossterm's global event source at first exposure
   (a warm-up `poll_event(timeout: 0.0)`): the source's signals pipe is
   lazily registered at first poll, and a SIGWINCH delivered before that
   registration is lost (the lazy-init race) — a seam that exposes the
   wake fd without warming the source is a DEFECT. The fork adds NO
   GVL-held blocking wait anywhere on the input path; the existing no-ubf
   GVL-free call (events.rs:391-396) is not weakened.
4. **Degrade safely.** Headless/test mode: no tty fd, no raise, the wake
   path functional; a dead/EOF'd tty must surface as a returning
   (readable-with-EOF or erroring) wait, never a wedge — the I75 wedge
   class dies structurally.
5. **Fork hygiene.** The fork's own suite green (`rake test` = compile +
   test:ruby + test:rust; the base arm measured 1460 runs / 0F / 0E / 2S
   + cargo 64); new fork tests prove §a1-§a4 (the SIGWINCH→wake→Resize
   round-trip via `Process.kill("WINCH", Process.pid)` is the
   deterministic instrument); a fork CHANGELOG "Unreleased" entry names
   the seam; no upstream files touched beyond the fork's own tree; any
   Rust-dependency addition is limited to re-using crates ALREADY in the
   fork's lock (signal-hook et al.) and is itemized in the report.
6. **Never pushed.** The branch exists locally only; the Gemfile pin's
   remote resolution is the owner's at landing. Fork porcelain may carry
   only the fork touch set + gitignored build artifacts.

####  b. The tart input seam — `lib/tart/core/loop.rb` + the session contract

1. `Poller` is deleted from the boot path; in its place an **fd-driven
   input producer** on the reactor: task(s) that `IO#wait_readable`-park
   on the session's exposed fds and, on readiness, (i) for the wake fd —
   drain the byte(s) and push the existing `:wake` sentinel onto `@events`
   when `synthetic_pending?` (the poller's rail, preserved); (ii) for the
   tty fd — call `session.poll_event(timeout: 0)` and push each returned
   event onto `@events`. The idle park (`@events.pop`), `process`, the
   dirty gate, the animation pacing, and the `@ready`/state-signal rail
   are UNTOUCHED observables.
2. **The session contract** (the `Session` duck in `lib/tart/tui.rb`):
   gains an optional `input_wait_fds` (forwards to the gem seam; EMPTY
   when no real terminal — the input producer no-ops, synthetic events
   remain the test rail, and there is NO hot-spin: no polling timer
   replaces the poller). `Loop` asks
   `session.input_wait_fds if session.respond_to?(:input_wait_fds)` —
   non-exposing doubles keep working unchanged.
3. **Teardown**: the input producer is a task — stopped with the reactor's
   task stop at loop teardown (no join, no linger class). The I103
   boot/teardown `signal_state_change` broadcasts keep their exact seats,
   re-seated on the input producer's lifecycle. `Loop` exposes the
   producer (an `input_seam`-shaped reader) with a `stopped?`-observable
   for the re-derived pins.
4. `lib/tart/core/poller.rb` is DELETED (the class, `PollerLingerError`,
   and the I107 exemption comment die with it). No other lib file's
   behavior changes; `tui.rb`'s diff is confined to the Session seam
   (§a of the touch set) — the I75 SignalGuard body is byte-untouched.
5. **ScriptedSession** (`test/test_helper.rb`): gains a pipe-backed
   `input_wait_fds` + wake writes on `push_native`/`push_event` (and its
   `poll_event(timeout: 0)` pops without the modeled sleep when the
   timeout is 0) — the kernel tests keep driving native + synthetic
   events through the REAL input path, not a bypass.

####  c. The dependency move

`tart.gemspec`'s `spec.add_dependency "ratatui_ruby", "1.5.0"` (+ its
two-line I01 comment) is REMOVED; the Gemfile carries
`gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`
with a comment recording the carve-out and the owner-side
restore-at-upstreaming follow-up; `Gemfile.lock` regenerates (the GIT
source + the version move 1.5.0 → 1.5.2-from-fork). NO other dependency
changes (the lock's only movement is the ratatui_ruby source/version +
the standing self-heal class). The pin jump is behavior-neutral by the
§1c evidence; the delivered suite green under the fork pin is the
end-proof.

####  d. Untouched laws (the no-regression frame)

Wire/session bytes, all goldens, the rig scenarios, and every frozen
neighbor (§4 of Grounds) byte-held; the I103 determinism properties
(C1 stays 0; C2/C3 echoed with any delta itemized — the re-derived
kernel pins may legitimately reshape the modeled-poll sleep); the I105/I108 render surfaces byte-held (I108
itself is NOT in this base — its landing is the owner's); the
file_mutation_queue Mutex exemption intact; the six-leg signal-hygiene
harness runs unedited; no new runtime deps beyond the source pin of the
same gem; no wall-clock synchronization asserts in any test.

####  e. Unit pins (name-filtered; the AC freezes the exact enumeration)

SEVEN superseded names (defs gone at delivered; 7 defs at base — the
membership term):
`test_raising_event_handler_terminates_poller_and_reraises`,
`test_raising_renderer_terminates_poller_and_reraises`,
`test_raising_work_terminates_poller_and_reraises`,
`test_native_events_round_trip_through_poller_and_queue` (all four
RE-DERIVED under new names),
`test_poller_stop_surfaces_missed_join` (kernel_carryin_test.rb:94),
`test_teardown_poller_linger_error_is_contained_on_the_signal_path`
(signal_hygiene_test.rb:185),
`test_teardown_poller_linger_error_still_surfaces_off_the_signal_path`
(signal_hygiene_test.rb:210) (these three RETIRED — their classes die
with the thread; NOT re-derived).

FIVE new/re-derived pins (delivered defs):
`test_raising_event_handler_stops_the_input_seam_and_reraises`,
`test_raising_renderer_stops_the_input_seam_and_reraises`,
`test_raising_work_stops_the_input_seam_and_reraises` (kernel_carryin —
the I02 observables, re-seated on the seam's `stopped?`),
`test_native_events_round_trip_through_the_fd_input_seam` (loop_test —
ScriptedSession's pipe: push_native → wake byte → input producer →
dispatch, deterministic, no wall),
`test_synthetic_push_wakes_the_idle_loop_over_the_wake_fd` (loop_test —
a foreign-thread `push_event` surfaces without any timer: the §1d law).
Membership: **1664 → 1662** (want = 1664 + new − 7 + sup; sup = remaining
defs of the seven superseded names = 7 at base, 0 delivered).

####  f. Boundaries

**MAY touch — tart (the lane's 11 paths, exactly):**
`lib/tart/core/poller.rb` (deleted), `lib/tart/core/loop.rb`,
`lib/tart/tui.rb` (the Session seam only), `tart.gemspec`, `Gemfile`,
`Gemfile.lock`, `CHANGELOG.md`, `test/test_helper.rb`,
`test/kernel_carryin_test.rb`, `test/loop_test.rb`,
`test/signal_hygiene_test.rb`.

**MAY touch — fork (repo `repos/RatatuiRuby`, branch `event-fd-seam`,
worked in-place; enumerated for the judge's confinement check):**
`ext/ratatui_ruby/src/` (events.rs + the registration surface +
Cargo.toml/Cargo.lock if an already-locked crate is re-used),
`lib/ratatui_ruby.rb` and/or a new `lib/ratatui_ruby/` seam file,
`lib/ratatui_ruby/synthetic_events.rb`, `test/` (new seam tests),
`CHANGELOG.md`.

**MUST NOT:** any upstream repo engagement (no push/issue/PR anywhere;
the fork branch stays local); any file outside the two touch sets (the
12 frozen neighbors §4; `test/support/signal_hygiene_harness.rb`
UNTOUCHED; `bin/tart` untouched); any new RUNTIME ruby dependency; any
Thread/Mutex/CV/Queue introduction anywhere in lib/ (the census tightens,
never loosens); any change to `poll_event`'s public timeout semantics; any
serial-suite or wall-clock-sync test arm; any commit in EITHER repo
(builders never commit — the judge's `git log <base>..` at both repos is
the proof; base = `dd178bc` tart / `10dd180` fork).

####  g. Output format (the Builder Report carries)

Raw tables only: (§seam) the exact exposed Ruby API names + returned
shapes + the fork CHANGELOG excerpt; (§fork-suite) the rake test output
tail (runs/assertions/F/E/S + cargo line); (§census) the seven probe
outputs at the delivered tree; (§suite) both suite-par arms' PARALLEL_OK/
COVERAGE_OK lines with walls; (§measurements) the latency table —
key→dispatch and SIGWINCH→dispatch, base (poller, measured at `dd178bc`
BEFORE the deletion) vs delivered (seam), medians + p95 over ≥20 samples
each, the declared budgets, and the method (tmux pty + the loop's
dispatch counter); (§pins) the 5 new pin names with their file:line;
(§diff-map) per-file diff summaries for BOTH repos; (§PHASE 0) any
contract disagreement, itemized; STATUS line.

### Lane plan

ONE lane, `core`, repo `tart` (the fork work rides the same lane's letter
— the builder works `repos/RatatuiRuby` in-place on the local branch; the
lane worktree + branch materialize for tart only; the judge's post-flight
covers both repos). Effort: HIGH (the standing dispatch routing; the
spawn pin is the driver's).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/core/poller.rb
    - lib/tart/core/loop.rb
    - lib/tart/tui.rb
    - tart.gemspec
    - Gemfile
    - Gemfile.lock
    - CHANGELOG.md
    - test/test_helper.rb
    - test/kernel_carryin_test.rb
    - test/loop_test.rb
    - test/signal_hygiene_test.rb
```

## Report

Write your Builder Report (raw tables only — the §g Output format of the
embedded Specification) to
`build/I109-ratatui-event-fd-seam-core/report.md` at the SPACE root
(/Users/eric/architect/spaces/20261009-pi-port). End with the STATUS line.
Measure the base (poller) latency table at `dd178bc` BEFORE you delete the
poller — the comparison table needs both shapes. PHASE 0 disagreements go
in the report, itemized, never silently resolved.

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I109-ratatui-event-fd-seam-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence ratatui-event-fd-seam --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section ratatui-event-fd-seam verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify ratatui-event-fd-seam`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
