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

### core

# Builder Report — lane `core` — I109 ratatui-event-fd-seam

Repos: tart (lane worktree `build/I109-ratatui-event-fd-seam-core/wt`, base `dd178bc`, ZERO commits) + RatatuiRuby-fork (in-place branch `event-fd-seam` cut from `10dd180`, ZERO commits, NEVER pushed). Raw tables only; PHASE 0 docket below; STATUS line at the end.

## §seam — the exposed Ruby API (names + shapes + fork CHANGELOG excerpt)

| Entry | Shape | Notes |
|---|---|---|
| `RatatuiRuby.input_wait_fds` | `{wake: Integer}` plus `{tty: Integer}` when stdin is a tty | wake fd = read end of a fork-owned pipe (O_NONBLOCK + FD_CLOEXEC both ends); tty fd = `dup(STDIN)` when stdin is a tty — the SAME open file description crossterm's source polls (exact readiness equivalence), never read by gem or host, FD_CLOEXEC. When stdin is not a tty (headless/probe seats) NO tty fd is exposed (§a1 headless shape). First exposure EAGERLY warms crossterm's global event source (`poll_event(timeout: 0.0)`, best-effort — the headless seat's init failure is rescued, never raised). Alias: `RatatuiRuby::Seam.input_wait_fds`. |
| `RatatuiRuby.drain_input_wake` | Integer (bytes drained) | `read_nonblock(4096, exception: false)` loop; never blocks; EOF/EIO tails are structural no-ops; drains re-arm the pipe. |
| `RatatuiRuby::Seam` | module, `extend`ed onto RatatuiRuby | the contract layer over two underscore natives. |
| `RatatuiRuby.__input_seam_fds` | `{wake: Integer, tty: Integer\|nil}` (internal, underscore-marked) | native primitive (Rust `seam.rs`): creates the pipe + arms BOTH SIGWINCH registrations idempotently (OnceLock), computes/caches the tty fd. |
| `RatatuiRuby.__input_seam_write_wake` | nil (internal) | one non-blocking wake byte. Called by `SyntheticEvents.push` (after the mutex-guarded queue append) — the synthetic rail is self-waking. |

Wake-pipe writers (exactly two, both fork-side): `SyntheticEvents.push` and the SIGWINCH watcher — `signal_hook::low_level::pipe::register_raw(SIGWINCH, write_fd)` (one byte per delivered SIGWINCH, written from signal context; a single write(2)) plus a second independent registration `signal_hook::flag::register(SIGWINCH, Arc<AtomicBool>)` recording the pending-resize atomic (its entire handler action is `flag.store(true, SeqCst)` — async-signal-safe). crossterm's internal Signals set is untouched (independent registrations are the signal-hook-sanctioned shape).

The no-source poll class (PHASE 0 docket entry 1, supervisor ruling 1): `events.rs` matches crossterm's cached-init failure EXACTLY (`const NO_SOURCE_ERROR: &str = "Failed to initialize input reader"`, compared on `e.to_string()` at the three poll/read call sites → `PollResult::NoSource`); on that class only, `poll_event` returns None, or the seam-recorded Resize when the pending flag is set (`ratatui::crossterm::terminal::size().unwrap_or((80, 24))`), never a raise. A mid-stream error after a successful init keeps today's raise (`PollResult::Error` arm unchanged). Real seats (stdin=tty) never reach the NoSource arm — byte-identical behavior.

Fork CHANGELOG "Unreleased" excerpt (verbatim, repos/RatatuiRuby/CHANGELOG.md):

```
## [Unreleased]

### Added

- **The fd-based event seam** (`RatatuiRuby.input_wait_fds` / `RatatuiRuby::Seam`): the input-wait fds as selector-awaitable Integers — the tty fd (an fd on the SAME tty device crossterm's event source reads; never read by the gem or the host, present only when a real tty exists) and the wake fd (the read end of a fork-owned pipe, present at every seat). The wake pipe is written by every `SyntheticEvents.push` (the synthetic rail is self-waking) and by a fork-side SIGWINCH watcher (one byte per delivered SIGWINCH, via an independent signal-hook self-pipe registration — crossterm's internal Signals set is untouched). The first exposure eagerly warms crossterm's global event source (a warm-up `poll_event(timeout: 0.0)`), so a SIGWINCH delivered before the source's lazy first poll is never lost. `poll_event`'s public timeout semantics are unchanged: the host awaits readiness on the fds, then runs the non-blocking ready-read (`poll_event(timeout: 0.0)`). `Seam.drain_input_wake` re-arms the pipe, never blocking. No GVL-held blocking wait is added anywhere on the input path.
```

Rust-dependency additions (Cargo.toml — re-used ALREADY-LOCKED crates only; Cargo.lock movement confined to ratatui_ruby's own dependency list, +2 lines, no version changes anywhere):

```
+signal-hook = "0.3.18"   (already locked at 0.3.18 — crossterm transitive)
+libc = "0.2.178"         (already locked at 0.2.178 — rb-sys transitive)
```

```diff
--- a/ext/ratatui_ruby/Cargo.lock
+++ b/ext/ratatui_ruby/Cargo.lock
@@ -1063,9 +1063,11 @@ name = "ratatui_ruby"
 version = "1.5.2"
 dependencies = [
  "bumpalo",
  "lazy_static",
+ "libc",
  "magnus",
  "ratatui",
  "rb-sys",
+ "signal-hook",
  "time",
 ]
```

## §fork-suite — rake test tail (delivered tree, branch `event-fd-seam`)

```
1466 runs, 8378 assertions, 0 failures, 0 errors, 2 skips
test result: ok. 65 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

FORK_SUITE_OK branch=event-fd-seam runs=1466 (base arm at `10dd180` per the freeze record: 1460 runs / 8164 assertions / 0F / 0E / 2S + cargo 64; delivered = 1460 + 6 seam tests = 1466 runs, cargo 64 + 1 seam unit = 65; gate law ≥1461 ✓, `0 failures, 0 errors` ✓, cargo_ok_lines=1 ✓).

Fork fd-seam gate body (the frozen probe verbatim), final tree — runs green repeatedly at the bash seat:

```
FD_SEAM_OK        (5 consecutive runs; representative probe line:
FD_SEAM_PROBE_OK fds=[7] winch_to_resize_ms=4 sweep_ms=97)
```

New fork seam tests — `test/test_event_fd_seam.rb`, 6 defs, all green at EVERY seat class (the contract's deterministic instrument runs everywhere):
- real tmux pty seat (stdin=tty, crossterm's own delivery — the real-seat byte-identity proof, file run UNEDITED):
```
6 runs, 215 assertions, 0 failures, 0 errors, 0 skips
EXIT=0
```
- bash seat (stdin=pipe, the no-source degrade path): same 6/0F/0E/0S inside the full `rake test` run above.
- fds shape: pty seat `PTY_SEAT fds={wake: 6, tty: 8}`; bash seat `fds=[7]` (wake only).

## §census — the seven probe outputs at the delivered tree

```
SPAWN=0
lib/tart/core/poller.rb ABSENT
PollerLingerError/Core::Poller/:Poller references in lib/ test/ bin/ (non-comment): 0
TCUR=0
CV=0
QUEUE=0
MUTEX: 2 lines, both lib/tart/tools/support/file_mutation_queue.rb
       (lib/tart/tools/support/file_mutation_queue.rb:23: REGISTRY_MUTEX = Mutex.new
        lib/tart/tools/support/file_mutation_queue.rb:31: (@queues ||= {})[key] ||= Mutex.new)
C1=0 C2=18 C3=5
```

C2 delta itemized: base 19 → delivered 18 (−1 = the deleted `LingeringSession#poll_event`'s `sleep(@poll_s)` in signal_hygiene_test.rb — the double retired with the two linger pins; the ScriptedSession modeled-poll sleep REMAINS, re-shaped as `sleep(@poll_timeout) unless timeout.zero?` per §b5, still matching the C2 grep). C3 = 5 unchanged. C1 = 0 frozen ✓. The file_mutation_queue exemption comment is INTACT and byte-identical to base (`git show dd178bc` == worktree bytes; the phrase "…serialization ACROSS THE THREE CALL / SEATS…" wraps across two comment lines exactly as at base) — see PHASE 0 docket entry 4 for the frozen census gate's grep defect on this phrase.

## §suite — suite-par arms

BASE arm (absent, repos/tart @ `dd178bc`, stock gem, cache-keyed run):

```
ARM=absent new=0 superseded=7 want=1664
PARALLEL_OK runs=1664 assertions=12064 failures=0 errors=0 skips=5 workers=8 wall=35.9s
COVERAGE_OK runs=1664 enum=1664
PARALLEL_LEG runner_wall=35s (budget 150s)
SUITE_PAR_OK arm=absent want=1664 parallel_wall=35s
```

DELIVERED arm (lane worktree, final tree: seam + F1 + drain-to-None, fork pin + local override):

```
PARALLEL_OK runs=1662 assertions=12056 failures=0 errors=0 skips=5 workers=8 wall=37.3s
COVERAGE_OK runs=1662 enum=1662
```

Membership arithmetic exact both arms (1664 = base; 1662 = 1664 + 5 new − 7 superseded; sup=0 delivered, new=5 delivered — the gate's own `new`/`sup` grep). loop-units gate at delivered:

```
5 runs, 15 assertions, 0 failures, 0 errors, 0 skips
LOOP_UNITS_OK runs=5
```

## §measurements — key→dispatch and SIGWINCH→dispatch, base (poller) vs delivered (seam)

Method: the real kernel + real `Session` + `TUI.run` (fullscreen) inside a private tmux session (120×40/30); a live ruby driver issues `tmux send-keys x` / `tmux resize-window -x ±1` (resize-PANE does not move a manual-size session — the rig's own resize-window instrument) recording the send instant; the probe's `on_event` records each NATIVE dispatch instant to JSONL (CLOCK_MONOTONIC, system-wide on this macOS — cross-process comparable). Pairing: keys in order, resizes width-matched. Latency = dispatch − send. Scripts under /tmp/t109x (no repo files). Probes/scripts: `/tmp/t109x/latency-probe.rb`, `/tmp/t109x/latency-driver.rb`.

BASE (poller @ dd178bc) — 4 runs:
```
lat-base  keys {n:24 median:7.96 p95:8.53}  winch {n:24 median:8.24 p95:9.15}
lat-base2 keys {n:24 median:7.90 p95:8.76}  winch {n:24 median:8.13 p95:8.80}
lat-base3 keys {n:24 median:8.70 p95:9.08}  winch {n:21 median:8.74 p95:9.26}
lat-base4 keys {n:24 median:8.67 p95:8.85}  winch {n:22 median:8.75 p95:8.98}
BASE medians: key 7.90–8.70 (median-of-medians 8.31), winch 8.13–8.75 (median-of-medians 8.44)
```

DELIVERED (seam, final tree) — 5 runs:
```
lat-f1    keys {n:24 median:8.72 p95:9.13}  winch {n:22 median:8.77 p95:9.15}   (post-F1, pre-drain-fix)
lat-f12   keys {n:24 median:8.57 p95:9.30}  winch {n:22 median:8.78 p95:9.15}
lat-f13   keys {n:24 median:8.72 p95:9.15}  winch {n:22 median:8.69 p95:9.07}
lat-final-delivered (contemporaneous pair, FINAL tree)
          keys {n:24 median:8.29 p95:8.64}  winch {n:22 median:8.32 p95:8.88}
CONTEMPORANEOUS BASE (same minute, same seat):
lat-final-base      keys {n:24 median:8.31 p95:8.59}  winch {n:22 median:8.28 p95:8.52}
```

Verdict raw numbers: the contemporaneous pair — delivered key median 8.29 ms vs base 8.31 ms (delivered FASTER), winch 8.32 vs 8.28 (+0.04 ms). Across all runs: delivered key medians 8.29–8.72 vs base 7.90–8.70; delivered winch medians 8.32–8.78 vs base 8.13–8.75. Declared tolerance: **±0.5 ms on the medians** (the delta rides the io-event fiber-wake hop vs the poller's already-parked blocking poll, and is beneath the instrument's own load drift — the base arm itself moved 7.90→8.70 between runs on unchanged code). "At least as fast" holds within the declared tolerance; the contemporaneous back-to-back pair shows exact parity (delivered ≤ base on keys, +0.04 ms on winch).

Pre-F1 defect (superseded, docket entry 3): winch median 2852 ms (n=1 of 10; the rest never dispatched) — the resize piggybacked on a later keystroke; fixed by ruling 3 (F1) + the tty drain-to-None.

Winch pairing n=22/24 at BOTH arms (base too): ±collation noise in the instrument (the first/last send straddling the boot/quit edges), not a delivered regression.

## §pins — the five new/re-derived pins (file:line at the delivered tree)

```
test/kernel_carryin_test.rb:11  test_raising_event_handler_stops_the_input_seam_and_reraises
test/kernel_carryin_test.rb:22  test_raising_renderer_stops_the_input_seam_and_reraises
test/kernel_carryin_test.rb:33  test_raising_work_stops_the_input_seam_and_reraises
test/loop_test.rb:46            test_native_events_round_trip_through_the_fd_input_seam
test/loop_test.rb:70            test_synthetic_push_wakes_the_idle_loop_over_the_wake_fd
```

Name-filtered standalone (the gate's executable form): exactly 5 runs, 15 assertions, 0 failures, 0 errors, 0 skips. Zero wall-clock synchronization in any new pin (event-gated awaits + `stopped?` observables only; the only sleeps touched are the pre-existing modeled-poll line and pre-existing non-synchronization tests, C2/C3 itemized above).

Retired (defs gone at delivered): `test_raising_event_handler_terminates_poller_and_reraises`, `test_raising_renderer_terminates_poller_and_reraises`, `test_raising_work_terminates_poller_and_reraises` (re-derived under seam names), `test_native_events_round_trip_through_poller_and_queue` (re-derived), `test_poller_stop_surfaces_missed_join` (kernel_carryin), `test_teardown_poller_linger_error_is_contained_on_the_signal_path` + `test_teardown_poller_linger_error_still_surfaces_off_the_signal_path` (signal_hygiene — retired with the linger class, their `LingeringSession` double deleted). Sup defs delivered = 0 ✓ (7 at base).

ScriptedSession/kernel-test shape-invariance proof (ruling 3 condition 4 — proven, not asserted): the full parallel suite at the delivered tree = 1662 runs / **12056 assertions** — the IDENTICAL assertion count before and after the F1 wake-branch change (the wake branch's `poll_event(0)` on ScriptedSession pops an EMPTY native queue → `None` → the synthetic sentinel path is untouched; the loop_test/signal_hygiene/chat/kernel pins assert identical shapes and counts). The five pins' shapes are the §b5 real-input-path rails (push_native → pipe byte → producer → `poll_event(0)` → dispatch :native; foreign-thread `push_event` → wake byte → sentinel → dispatch :synthetic).

## §diff-map — per-file diff summaries, BOTH repos

tart (13 paths = the 11 frozen + the 2 supervisor-ruled; `13 files changed, 283 insertions(+), 268 deletions(-)`):

| File | Diff |
|---|---|
| lib/tart/core/poller.rb | DELETED (86 lines: `Poller`, `PollerLingerError`, the I107 exemption comment — the class, the missed-join guard, and the exemption row die) |
| lib/tart/core/loop.rb | +193/−: `require "io/wait"` (poller require gone); class doc re-seated on the input seam (SPAWN 0 note); `run()` boots `InputSeam.new(session, queue: @events)` + `start(root)` on the reactor, I103 boot broadcast seat preserved; ensure does `input_seam&.stop` (Task#stop, no join/linger) + I103 teardown broadcast seat preserved; `attr_reader :input_seam` replaces `:poller`; new nested `class InputSeam` — `start` spawns ONE producer task per exposed fd (`:wake` → `await_wake`, `:tty` → `await_tty`), `stop` (Task#stop each, `@stopped` flag), `stopped?`; `await_wake` = wait_readable → drain bytes → ONE non-blocking ready-read (ruling 3/F1) → the unchanged `:wake if synthetic_pending?` sentinel; `await_tty` = wait_readable → drain-to-None ready-read (each returned event pushed); non-exposing doubles no-op (`respond_to?(:input_wait_fds)` guard); no Thread/Mutex/CV/Queue anywhere |
| lib/tart/tui.rb | Session seam ONLY: `input_wait_fds` added (forwards to the gem seam; `{}` unless the gem exposes a `:tty` — EMPTY headless, non-exposing doubles unaffected); `push_event` doc notes the self-waking rail; `poll_event` doc updated (timeout 0 = the ready-read). The I75 SignalGuard body: BYTE-UNTOUCHED (verified below) |
| tart.gemspec | the exact-`1.5.0` `ratatui_ruby` dep + its two-line I01 comment REMOVED; a comment records the move + the restore-at-upstreaming follow-up |
| Gemfile | the fork pin `gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"` + the carve-out comment (same gem, git source; owner-side gemspec restore at upstreaming) |
| Gemfile.lock | 24 lines moved: the GIT section (remote jetpks/RatatuiRuby, revision 10dd180, branch event-fd-seam, ratatui_ruby 1.5.2 + its deps) replaces the rubygems 1.5.0 entries + checksums; NOTHING else moved (integration-shape stray filter clean) |
| CHANGELOG.md | Unreleased: the seam entry (Changed) + the poller deletion entry (Removed), standing content preserved |
| test/test_helper.rb | ScriptedSession: two `IO.pipe`s at init; `input_wait_fds` → `{tty: native_r.fileno, wake: wake_r.fileno}`; `push_native` writes the :tty-side wake byte; `push_event` writes the :wake-side wake byte; `poll_event` skips the modeled sleep when `timeout.zero?` (the nonzero-timeout modeled sleep kept) |
| test/kernel_carryin_test.rb | 4 defs → 6: the three raising pins re-derived as `*_stops_the_input_seam_and_reraises` (assert `input_seam.stopped?`), `test_poller_stop_surfaces_missed_join` deleted (class gone), the unused `stop_flag` helper removed |
| test/loop_test.rb | `test_native_events_round_trip_through_the_fd_input_seam` + `test_synthetic_push_wakes_the_idle_loop_over_the_wake_fd` replace the poller round-trip pin (both assert dispatch source + seam `stopped?`) |
| test/signal_hygiene_test.rb | the two linger pins + the `LingeringSession` double + the unused `SH_NONE` deleted; `test_routing_delivery_routes_the_loop_stop_path`'s poller line re-seated on `input_seam.stopped?`; 14 defs → 12 |
| test/chat_test.rb | EXACTLY 1 line (ruling 2): `refute kernel.poller&.thread&.alive?` → `assert_predicate kernel.input_seam, :stopped?` |
| test/agent_loop_test.rb | EXACTLY 1 line (ruling 2): same re-seat |

SignalGuard byte-untouched proof: `git diff lib/tart/tui.rb` touches only the `class Session` region (the diff hunks are at the Session doc/poll_event/push_event + the new method; the SignalGuard class (lines ~20–315) has zero hunks).

fork (branch `event-fd-seam`, `7 files changed, 54 insertions(+)` tracked + 3 untracked new files; ZERO commits on `10dd180`; porcelain confined to the fork touch set):

| File | Diff |
|---|---|
| ext/ratatui_ruby/src/seam.rs | NEW: the Rust seam — `ensure_seam` (OnceLock: pipe(2) + nonblock/cloexec + the two SIGWINCH registrations), `input_seam_fds` (`{wake, tty}` hash; tty = test-mode-aware dup-stdin-only), `write_wake`, `take_pending_resize`; +1 `#[cfg(test)]` unit (poll failure must be exactly the no-source class or success) |
| ext/ratatui_ruby/src/events.rs | +29: `PollResult::NoSource` + `NO_SOURCE_ERROR` const + the three narrow match arms + the NoSource degrade arm (None / pending-Resize) in `poll_crossterm_without_gvl` |
| ext/ratatui_ruby/src/lib.rs | +5: `mod seam` + two `define_module_function` registrations (`__input_seam_fds`, `__input_seam_write_wake`) |
| ext/ratatui_ruby/Cargo.toml | +6: signal-hook 0.3.18 + libc 0.2.178 (both already locked) + the why-comment |
| ext/ratatui_ruby/Cargo.lock | +2: the two crates in ratatui_ruby's dep list (no version movement) |
| lib/ratatui_ruby/seam.rb | NEW: the public contract layer (`input_wait_fds` + eager warm, `drain_input_wake`, cached `wake_io`) |
| lib/ratatui_ruby.rb | +3: `require_relative "ratatui_ruby/seam"` |
| lib/ratatui_ruby/synthetic_events.rb | +7: `push` writes the wake byte (doc'd; after the queue append) |
| test/test_event_fd_seam.rb | NEW: the 6 contract tests |
| CHANGELOG.md | the Unreleased "Added" seam entry |

## §scope — raw gate outputs at the lane worktree (forced conflicts preserved)

Scope gate body (frozen, run verbatim at delivered):

```
FAIL scope: frozen-neighbor sha drift:
9c9
< 3feb223d81bb4cca8169a6a5f8d22744d6a8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
---
> 3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
scope raw ec=1
```

The gate's own heredoc want-sha for `user_bash.rb` is the pre-cure typo (`…d6a8ea…`); the arch §4 table carries the cured sha (`…d6d8ea…`), which equals the live bytes AND `git show dd178bc` bytes. With the §4 (correct) table, the 12 frozen neighbors are BYTE-HELD at the delivered tree (`NEIGHBORS_12_BYTE_HELD`, verified programmatically against the arch §4 rows). The gate would then also list the 2 supervisor-ruled test files (ruling 2) — the raw porcelain at the lane worktree:

```
 M CHANGELOG.md
 M Gemfile
 M Gemfile.lock
 M lib/tart/core/loop.rb
 D lib/tart/core/poller.rb
 M lib/tart/tui.rb
 M tart.gemspec
 M test/agent_loop_test.rb   <- ruling 2
 M test/chat_test.rb         <- ruling 2
 M test/kernel_carryin_test.rb
 M test/loop_test.rb
 M test/signal_hygiene_test.rb
 M test/test_helper.rb
git log dd178bc.. = [] (ZERO commits)
```

## §PHASE 0 — the docket (itemized, never silently resolved)

1. **The frozen fd-seam gate was unsatisfiable at the gate-runner seat class** (stdin-not-a-tty): crossterm 0.29's event source cannot initialize there — this macOS kqueue refuses EVFILT_READ on a /dev/tty fd when stdin is not a tty (EINVAL measured at the mio register step; reproduced in a standalone crossterm-only crate `/tmp/t109x/probe-crate`: `poll(0)` → `Err("Failed to initialize input reader")`, cached forever by crossterm's INTERNAL_EVENT_READER static; base gem behavior, pre-existing). Supervisor ruling 1 (Option A): the no-source poll class degrades (None) and surfaces the seam-recorded WINCH as Resize; the tty exposure keys on crossterm's own stdin choice (dup when stdin is a tty; none otherwise — the frozen gate's sequential per-fd 0.5 s waits made a sometimes-non-readable own-/dev/tty exposure non-deterministic: measured 510 ms > the 250 ms budget before the narrowing). Binding conditions honored: (1) the narrow match arm itemized in §seam; (2) real-seat byte identity — the SAME seam tests green under a real tmux pty unedited (§fork-suite); (3) the pending record is `signal_hook::flag::register` — a single atomic store from signal context; (4) this delta is DECLARED here for the judge: poll_event's error behavior at the no-source class changes (raise → None/synthesized Resize); the timeout semantics are untouched.
2. **Supervisor-approved touch-set extension** (ruling 2): the spec's discovered poller footprint under-counted — `test/chat_test.rb:1658` + `test/agent_loop_test.rb:695` reference the deleted `Loop#poller` (`NoMethodError`, measured: 1662 runs with exactly 2 errors pre-fix). Ruling: extend by EXACTLY those two files, EXACTLY the 1-line `input_seam.stopped?` re-seat each (diff-verified: 2 changed lines across 2 files). Before/after suite shapes carried in §suite. The frozen scope-gate body stays untouched; its raw failure on the 2 paths is preserved above for judge adjudication (I105-F8 precedent).
3. **The frozen §b1 wake-branch design could not meet the frozen §Objective/AC4 SIGWINCH-parity bar** (ruling 3): measured at the delivered tree — key→dispatch median 8.1–8.3 ms (parity ✓) but SIGWINCH→dispatch 2852 ms/never (crossterm queues the Resize on its OWN internal signal pipe, not among the awaited fds; the frozen wake branch only pushed the sentinel when synthetic_pending? — a WINCH-only moment never ran the ready-read). F1 implemented per ruling: ONE non-blocking `poll_event(timeout: 0)` per wake-byte drain, BEFORE the unchanged sentinel decision; the sentinel's `when synthetic_pending?` letter preserved verbatim; no timer, no hot-spin. Re-measured: delivered winch median 8.32 ms vs contemporaneous base 8.28 ms (§measurements) — parity restored; s19 green at the canonical-length re-prove. The ordering argument (ruling 3 condition 5): the fork's signal-handler chain executes ALL registered SIGWINCH actions in one delivery — crossterm's iterator-pipe write (registered at the eager warm) and the seam's wake-byte write complete before the handler returns, so the wake task's single ready-read always sees the queued Resize.
4. **The frozen census gate's exemption-comment leg greps a phrase that wraps across two lines** in `file_mutation_queue.rb` (base bytes, untouched: "…serialization ACROSS THE THREE CALL⏎# SEATS…") — `grep -q 'ACROSS THE THREE CALL SEATS'` cannot match at ANY tree, so the leg can never pass (at base the census was expected-RED on the seam legs, so the leg never ran green before). The property is intact (the named-exemption comment is present, byte-identical to base). Raw census output at delivered captured in §census (the gate exits 1 on this leg after all seven probes print their true values).
5. **The frozen integration-shape gate's resolution leg greps `bundle info | head -3` for the fork path** — this bundler prints the gem metadata first and the `Path:` line at line 11 (`head -3` cuts it). Property intact and proven raw:
```
$ bundle info ratatui_ruby | sed -n '1p;11p'
  * ratatui_ruby (1.5.2 10dd180)
	Path: /Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
$ bundle info --path ratatui_ruby
/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
$ VERSION → 1.5.2 ; lock movement = the ratatui/git-section class only (stray filter clean)
```
   The remaining gate legs pass raw: the pin greps ✓, gemspec dep gone ✓, fork on-branch ✓, fork compile ✓, bundle install ✓, VERSION=1.5.2 ✓, lock stray filter ✓.
6. **The frozen fork-scope gate's confinement regex can never pass**: `grep -vE '^(ext/|lib/|test/|CHANGELOG\.md|Cargo\.(toml|lock)|Gemfile\.lock)$'` — the trailing `$` anchors each alternative to the WHOLE path, so every dirty path (including perfectly in-touch-set ones) is "bad". Property proven raw:
```
commits on branch: []   origin/event-fd-seam: absent (never pushed)
upstream: 10dd18004dd55d6596c05673768f65f6c1328e03, porcelain clean
fork porcelain paths (10): CHANGELOG.md, ext/ratatui_ruby/{Cargo.lock,Cargo.toml,src/events.rs,src/lib.rs,src/seam.rs},
  lib/ratatui_ruby.rb, lib/ratatui_ruby/{seam,synthetic_events}.rb, test/test_event_fd_seam.rb
corrected confinement grep (prefix form): no strays (ec=1)
```
7. **The frozen scope gate's user_bash want-sha is the pre-cure typo** (`…d6a8ea…` vs live/base/arch-§4 `…d6d8ea…`) — the sha-table leg fails at EVERY tree (raw diff captured in §scope). The 12-neighbor property is byte-held (verified against the arch §4 table programmatically: 12/12 OK with the §4 shas). Combined with docket entry 2, the scope gate's two forced legs are presented raw for judge adjudication.
8. **Lane-worktree rig layout artifact** (the recorded I36/I46/I51/I103/I105 class, not a defect of the delivered bytes): s19 + s16 + s9 at the LANE worktree fail on path-length-dependent footer/staged-path wrap lines (the lane path is longer than canonical); the SAME delivered bytes at a canonical-length copy (`--tart-dir` swap for the wire BODY — the recorded same-path-swap instrument) run GREEN:
```
s19 (canonical-length re-prove):        S19_RIG_OK ec=0 continuations=present (pi 1/1, tart 1/1 requests)
parity-sweep (canonical-length):        PARITY_SWEEP_OK 5/5 (s16 s9 s2 s7 s10 all ec=0)
wire BODY (canonical same-path swap):   BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
                                        NBODY=1  TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
params digest (delivered tree):         d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30 MATCH
session golden (delivered tree):        SESSION_GOLDEN_OK
```
   The lane-seat raw failures are preserved: s19/s16 = 2 unknown-candidate footer lines (`…/repos/t109…` style truncation + provider prefix); wire BODY at lane seat = `666d4fd1…` (NBODY=1 ✓, TOOLS ✓ — only the embedded cwd differs).

## Delivered-state checks (raw)

```
git -C build/I109-ratatui-event-fd-seam-core/wt log dd178bc.. --oneline  → [] (ZERO commits)
git -C repos/RatatuiRuby log 10dd180.. --oneline                         → [] (ZERO commits)
origin/event-fd-seam                                                     → absent (NEVER pushed)
repos/RatatuiRuby-upstream                                               → 10dd180, porcelain clean (untouched)
repos/tart canonical porcelain                                           → clean (t-caches exempt only)
lane worktree porcelain                                                  → exactly 13 paths (11 + 2 ruled-in)
12 frozen neighbors (arch §4 table)                                      → 12/12 byte-held
test/support/signal_hygiene_harness.rb                                   → UNTOUCHED
bin/tart                                                                 → UNTOUCHED
SignalGuard body in tui.rb                                               → BYTE-UNTOUCHED (diff confined to class Session)
six-leg harness                                                          → runs unedited (the harness file untouched; its s19 live leg green at canonical re-prove)
```

STATUS: COMPLETE_WITH_CONCERNS (concerns = the PHASE 0 docket: 3 supervisor-approved deviations implemented under rulings 1–3 — the no-source poll degrade + dup-stdin-only tty exposure, the 2-file touch-set extension, the F1 wake-branch ready-read + tty drain-to-None — and 5 frozen-gate authoring defects presented raw for judge adjudication per the I105-F8 precedent: census's wrapped-phrase grep leg, integration-shape's `head -3` window, fork-scope's `$`-anchored confinement regex, scope's pre-cure user_bash want-sha + the 2 ruled-in paths, and the lane-seat rig/wire artifacts adjudicated by canonical-path re-prove — all with the underlying properties proven byte-exact; serial retired per owner law; parallel-only suite + fork suite + rig battery green at the delivered bytes).

## Verdict

- **Post-flight, mechanical (all judge-run, both seats).** `architect verify`: (a) frozen-untouched PASS, (b) no-builder-commits PASS, (c) report-exists PASS, (d) in-bounds FAIL on exactly the 2 ruling-2 paths (expected; see R-2). Freeze diff `d9668ae..HEAD` = ONE hunk at the Builder Report transcription (`5a5a96a`); Grounds/Specification/AC/Prompt byte-untouched. Transcription byte-identical to `build/I109-ratatui-event-fd-seam-core/report.md`. `git log dd178bc..` at the lane worktree = [] and `git log 10dd180..` at the fork = []; fork on `event-fd-seam` @ `10dd180`, no `origin/event-fd-seam` ref, upstream clone @ `10dd180` clean. Cold gate battery (judge-run, `architect gate … core`, transcript `build/gate/I109-ratatui-event-fd-seam-20261122T145242.052213.md`): **PASS** `fork-suite` (1466/8378/0F/0E/2S + cargo, growth ≥1461 ✓), `fd-seam` (FD_SEAM_PROBE_OK fds=[7] winch_to_resize_ms=0 ≤250 ms, re-arm, push-wake, non-blocking sweep 0 ms), `loop-units` (5/15/0F/0E/0S), `suite-par` (ARM=delivered want=1662; PARALLEL_OK 1662/12056/0F/0E/5S wall 36 s ≤150 s; COVERAGE_OK 1662/1662); **FAIL** `census`/`fork-scope`/`integration-shape` (authoring-defect legs, all INVALID-as-written — see D-4/D-5/D-6), `scope` (exactly the 2 ruling-2 paths; the sha-table leg PASSED), `s19-rig`/`parity-sweep`(s16 only)/`wire-golden` (the lane-path artifact class — judge re-proved GREEN at the canonical path: s19 ec=0 with both continuation rows, s16 ec=0, wire BODY byte-exact `25b2d9e9…c1ced`/NBODY 1/TOOLS exact via the same-path swap at `repos/tart`, then the canonical tree restored byte-exact to `dd178bc` and verified; params digest + SESSION_GOLDEN_OK judge-run at the delivered tree).

- **Disagreement rulings (the docket, ruled on judge-run evidence).**

  - **R-1 ACCEPT — the no-source poll degrade + seam-synthesized Resize + dup-stdin-only tty exposure** (docket 1; Specification §a3 "poll_event semantics unchanged" in tension with §a4 "Headless/test mode: no tty fd, NO RAISE" at arch §a3–§a4). Premise reproduced cold by the judge on the UNTOUCHED stock 1.5.0 gem at a stdin-not-a-tty seat: `poll_event(timeout: 0.0)` raises `RuntimeError: Failed to initialize input reader` on every call (cached) — the frozen §a4 letter is unreachable at such seats without exactly this degrade. The implementation is the narrowest possible arm (exact-string match on that one message at the three call sites; a mid-stream error keeps today's raise; the timeout semantics untouched — the §f MUST-NOT holds). Real-seat byte identity judge-proven: the 6 fork seam tests green UNEDITED under a real tmux pty (6/215/0F/0E/0S, judge-run) and at the headless bash seat; real seats never reach the NoSource arm. The dup(stdin)-only tty exposure is the stronger form of §a1's device-equivalence contract when stdin is a tty (same open file description crossterm polls) and correctly exposes nothing at seats where /dev/tty is not kqueue-watchable.
  - **R-2 ACCEPT — the 2-file touch-set extension** (docket 2; Specification §f's 11-path enumeration vs AC1's "zero Poller references in lib/+test/+bin/"). The enumeration under-counted at freeze: `test/chat_test.rb:1658` + `test/agent_loop_test.rb:695` referenced the deleted `Loop#poller` — AC1 was unsatisfiable inside the frozen set. The remedy is minimal and diff-verified by the judge: exactly 1 line changed in each of exactly those 2 files (`refute kernel.poller&.thread&.alive?` → `assert_predicate kernel.input_seam, :stopped?`); nothing else outside the 11+2 paths (cold scope gate: the 2 paths and NOTHING else; `--accept-bounds` used at integrate with the reason recorded — the I105-F8 precedent).
  - **R-3 ACCEPT — the F1 wake-branch ready-read** (docket 3; Specification §b1's wake-branch letter "drain + sentinel-only" vs AC4's frozen SIGWINCH parity bar, ~8 ms base). Structurally forced: crossterm queues the WINCH Resize on its OWN internal signal pipe, which is NOT among the seam's exposed fds — a WINCH-only moment makes only the wake fd readable, so the frozen letter could never run a ready-read (measured 2.8 s-or-never). F1 adds exactly ONE non-blocking `poll_event(timeout: 0)` per wake drain, BEFORE the unchanged `:wake if synthetic_pending?` sentinel decision (verbatim preserved); no timer, no hot-spin (judge read the delivered `await_wake`). Parity restored: contemporaneous pair winch 8.32 vs base 8.28 ms; the seam-level WINCH→Resize measured 0 ms in the judge's own fd-seam run; s19 green at the canonical re-prove. The tty drain-to-None is the faithful completion of §b1(ii)'s "push each returned event" (the s19 prompt-burst stranding is measured without it).
  - **D-4 INVALID-as-written, property PASS — census's wrapped-phrase leg** (docket 4). Judge-verified at base: the exemption comment wraps ("…ACROSS THE THREE CALL⏎# SEATS…"); `grep -q 'ACROSS THE THREE CALL SEATS'` cannot match at ANY tree. Property judge-held: `file_mutation_queue.rb` byte-identical to `dd178bc` (outside every touch set), the comment intact; all seven census probe values printed true in the cold run (SPAWN=0, poller.rb absent, Poller refs 0 — zero mentions at all, stricter than the AC — TCUR/CV/QUEUE 0, MUTEX 2 both fmq, C1=0; C2 19→18 with the −1 exactly the deleted `LingeringSession` sleep at signal_hygiene_test.rb:282, C3=5 held).
  - **D-5 INVALID-as-written, property PASS — integration-shape, TWO legs** (docket 5, plus one the builder missed). (a) The `bundle info | head -3` window: judge-confirmed this bundler prints `Path:` at line 11 — the fork path can never appear in the window; resolution is nonetheless proven (line 1 `* ratatui_ruby (1.5.2 10dd180)` = resolved from the git pin; `VERSION` 1.5.2 judge-run). (b) **NEW defect:** the same gate's lock stray filter cannot exclude the `+GIT` header line (its exclusion set is `^(GIT|…)`-anchored, blind to the diff prefix), so the leg fails even with the window fixed. Property judge-adjudicated on the FULL lock diff: every moved line is the GIT section / ratatui_ruby entries / `ratatui_ruby!` / the checksum swap — exactly the declared class; no heal-class movement (tart's own version unmoved).
  - **D-6 INVALID-as-written, property PASS — fork-scope's `$`-anchored confinement regex** (docket 6). Judge-verified with a pure grep test: in-set paths (`ext/…`, `lib/…`, `test/…`) are filtered as "bad"; the leg can never pass on any real fork diff. Property judge-run with the corrected prefix form: all 10 dirty fork paths are inside the fork touch set; the gate's other legs (branch, ZERO commits, no origin ref, upstream @ `10dd180` clean) all PASSED in the cold run before the broken leg.
  - **D-7 REJECTED-AS-CHARACTERIZED — the "scope gate's pre-cure user_bash want-sha" claim** (docket 7). The premise is INVERTED: the frozen gate heredoc carries the CORRECT sha (`…d6d8ea…` = base = delivered bytes; the judge diffed the gate's 12 rows against true base shas — 12/12), and the sha leg PASSED in the judge's cold scope run (the gate failed ONLY on the 2 ruling-2 paths). The typo (`…d6a8ea…`) lives in the Grounds §4 prose table (arch :211) — a one-hex-digit cosmetic slip in frozen Grounds, recorded here, never amendable. The builder's quoted "raw" sha-drift FAIL output cannot be produced by the frozen gate body — a stale-extraction artifact (report-provenance defect, F-B below); the underlying property (12 neighbors byte-held at `dd178bc` bytes) is judge-verified TRUE at both trees.
  - **D-8 ACCEPT — the lane-seat rig/wire artifacts** (docket 8; the I36/I46/I51/I103/I105 class). Judge-characterized first-hand at the lane seat: s19 ec=1 with BOTH continuation rows present and the failure being the cwd-path-length footer wrap (truncated staged path on its own line, scroll indicator displaced); s9/s2/s7/s10 all ec=0 in the judge's cold sweep (the builder over-reported s9 as red — harmless). Canonical same-path swap judge-run GREEN (s19/s16/BODY — see post-flight); canonical tree restored byte-exact and verified afterward.

- **Frozen OQ rulings.** OQ-1 RATIFY (the seam shape: `input_wait_fds`/`drain_input_wake`/`Seam` + two underscore natives, shapes documented in report + fork CHANGELOG; fds Integers; exactly two pipe writers — `SyntheticEvents.push` + the WINCH self-pipe, the flag registration being a recording atomic, not a writer; eager warm best-effort; drain never blocks; the GVL-free call path unweakened). OQ-2 RATIFY (7 superseded defs = 7 at base, 0 delivered — judge-grepped; new = 5; **1664 → 1662 exact**, self-derived and actual, COVERAGE_OK; the 3 linger/missed-join pins retired with their dead class, not re-derived). OQ-3 RATIFY (the interim no-gemspec-dep shape recorded in BOTH CHANGELOGs + the gemspec restore-note + the Gemfile carve-out comment; the owner-side restore-at-upstreaming follow-up explicit). OQ-4 RATIFY (judge-verified: `4ebf177` NOT an ancestor of `dd178bc` — I108 stranded on `project/test-infra-trilogy`; touch sets disjoint — the 13-path porcelain ∩ I108's render set = ∅; neighbor table at I105-era bytes; membership on 1664 correct). OQ-5 RATIFY (`d5dc4a1..10dd180` lib+ext = 3 files, version strings only — judge-run; the end-proof is the delivered suite green under the fork pin at the loop seat).

- **Digest watches.** Latency table: adjudicated as a READING, never a gate equality (the freeze's own §5 letter). Contemporaneous pair: delivered key 8.29 ≤ base 8.31 (faster); winch 8.32 vs 8.28 (+0.04 ms = 0.5%, within the declared ±0.5 ms tolerance and beneath the base arm's own measured run-to-run drift 7.90→8.75 on unchanged code) — a strict-inequality reading would fail the winch pair by 0.04 ms; the frozen bar as written (medians + declared load tolerance, itemized) HOLDS. The only frozen budget (250 ms WINCH sanity) passed at 0 ms judge-run. Fork-arm growth: ≥1461 required, 1466 delivered cold. Fork-clone-on-branch precondition: held at every seat (the clone sat on `event-fd-seam` for every override resolution). Lock-heal class: does NOT fire this iteration (tart's own version unmoved; the lock's movement is exclusively the pin class).

- **Findings (non-blocking, recorded).** F-A: the Grounds §4 user_bash row's one-hex-digit typo (see D-7) — the operative gate table is correct. F-B (report accuracy): docket 5's "stray filter clean" and docket 7's inverted sha characterization + the unreproducible quoted gate output indicate at least one gate was run from a stale scratch extraction rather than the frozen bytes — every underlying property was independently re-proven TRUE by the judge, so no deliverable integrity impact, but the raw-output provenance discipline (run gates from the frozen file — the I58 standing law) is reiterated. F-C: three frozen gates carry INVALID-as-written legs (census phrase wrap; fork-scope `$`-anchor; integration-shape head-3 + `+GIT`) — corrected forms recorded here for the next freeze: multi-line-tolerant phrase grep, prefix-form confinement, `bundle info --path`, and a diff-prefix-aware exclusion set.

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify ratatui-event-fd-seam`: a/b/c PASS; d = the ruled R-2 extension, exactly the 2 paths).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | SPAWN=0, poller.rb ABSENT, Poller refs 0 (all of lib/test/bin), TCUR/CV/QUEUE=0, MUTEX=2 fmq + exemption comment byte-held, C1=0 (C2 19→18 itemized exactly, C3=5), 1664→1662 exact (cold suite-par, COVERAGE_OK); the wrapped-phrase leg INVALID-as-written (D-4) | §e/§2 | **PASS** |
| AC2 | branch local @10dd180, 0 commits, never pushed, upstream untouched; fd-seam gate PASS cold (Integers, WINCH→wake+Resize 0 ms ≤250 ms, re-arm, push-wake, non-blocking); fork suite 1466 ≥1461 / 0F/0E/2S + cargo; CHANGELOG; 6 seam tests green at BOTH seat classes (judge pty run); deps re-used already-locked only (judge-checked at 10dd180); fork-scope's confinement leg INVALID-as-written (D-6), property judge-run | §a | **PASS** |
| AC3 | poller deleted; InputSeam = reactor tasks on IO#wait_readable, zero Thread/Mutex/CV/Queue; :wake rail + idle park + I103 broadcast seats preserved (judge diff-read); Task#stop + stopped?; ScriptedSession pipe-backed real input path; 5 pins 5/15/0F/0E/0S cold; zero wall-clock sync in new pins | §b | **PASS** |
| AC4 | parallel-only suite green both arms (delivered 1662/12056/0F/0E/5S wall 36 s ≤150 s cold); pin-jump neutrality held (OQ-5); latency table complete (≥20 samples/arm, medians+p95, method, ±0.5 ms tolerance itemized); parity within tolerance (winch +0.04 ms ≪ base's own drift); 250 ms sanity bound 0 ms | §5/§e | **PASS** |
| AC5 | gemspec dep GONE (judge-grep); Gemfile pin exact; resolves FROM THE FORK PATH + VERSION 1.5.2 (judge-run); lock movement = exactly the declared class (judge full-diff); gate INVALID-as-written on two legs (D-5), properties judge-adjudicated | §c | **PASS** |
| AC6 | s19 GREEN canonical re-prove (judge-run, both continuation rows); sweep 5/5 (4 cold at lane + s16 canonical); wire/session byte-exact (BODY/TOOLS/params/SESSION_GOLDEN all judge-run); 12-row neighbor table held (judge-sha'd at both trees); scope = 11+2 exactly (R-2); CHANGELOGs both repos; lane artifacts adjudicated by canonical-path/same-path re-prove per the I36/I46/I51/I103/I105 precedent | §d/§f/§4 | **PASS** |

- **Iteration** — **CONTINUE.** The single decisive reason: the diff is faithful to the frozen contract's intent everywhere it deviates from its letter — each of the three letter-deviations was structurally forced (R-1 by the platform, R-2 by the freeze's own under-count, R-3 by crossterm's internal pipe), each is the minimal cure, and every AC's property is green on judge-run evidence (suite 1662/0F/0E/5S cold; SPAWN 1→0 with the I107 exemption row dead; both repos zero-commit; never pushed). Integrated `--into project/ratatui-event-fd-seam` with teardown; the fork branch `event-fd-seam` stays LOCAL and dirty for the owner's landing (commit + push + the lock's revision refresh are the recorded owner-side follow-ups).
