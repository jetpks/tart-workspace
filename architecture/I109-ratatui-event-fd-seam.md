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
`architect rehearse ratatui-event-fd-seam` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze ratatui-event-fd-seam` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse ratatui-event-fd-seam` — before the freeze, while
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
subsection per lane. A copy is written to build/I109-ratatui-event-fd-seam-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section ratatui-event-fd-seam prompt --append --lane <lane> --from build/I109-ratatui-event-fd-seam-<lane>/prompt.md`. -->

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
