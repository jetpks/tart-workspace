# I91: raise-mechanism

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I91 grounds — raise-mechanism (io-event-raise-patch plan ENTRY 1)

## Why (owner directive, cited not restated)

Committed plan `notes/plan-20261030T181034Z-io-event-raise-patch.md`,
ENTRY 1 of 2 — an investigate-only spike on repo **io-event** (the fork
`jetpks/io-event` at `repos/io-event`). The deliverable is a caught
line-level mechanism + a self-contained repro + a fix-shape
RECOMMENDATION consumed by ENTRY 2's spec (`raise-fix`). Zero tracked
changes anywhere; ENTRY ordering is load-bearing (ENTRY 2 must not
start before ENTRY 1 is judged — the I89→I90 precedent).

## The defect thesis to confirm or refute (from the I89 dossier)

The swallow lives in io-event's cross-thread raise path —
`IO_Event_Selector_raise` / `IO_Event_Fiber_raise`
(`ext/io/event/selector/selector.c`) — racing a pending ready-queue
entry for the target fiber. Full evidence chain:
`build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`.

## Settled context (cited, do not re-litigate)

- **I89** (`architecture/I89-io-event-ab.md`, verdict CONTINUE):
  class-(a) undelivered-cancellation lives in io-event's own
  raise-transfer bookkeeping — A/B 1.22.1 vs 1.22.3 fired 2/16 vs
  2/67 under the frozen 8-way steal protocol, ALL FOUR ring-MATCH at
  the `:154` wait; V1/V2 (raw same-thread `Fiber#raise`) delivered
  2000/2000; V3 (plain CRuby cross-thread raise) refused 1000/1000
  with `FiberError "fiber called across threads"`; V0 (abandoned
  parked fibers) never self-unwound 0/1000 — a LOST raise is
  permanent. async 2.46.0 `Scheduler#raise` is a passthrough.
- **I90** landed the interrupt-delivery belt in tart (merge
  `48c34de5`) — the sole production guard at io-event 1.22.1; it
  stays untouched and NOTHING in this iteration changes tart's pins.
  Post-landing follow-ups (owner files the upstream issue, owner
  pushes the fork + opens the PR, future pin-bump) are outside this
  loop.
- io-event 1.22.1's own release notes (`repos/io-event/releases.md`)
  fixed the infinite-loop SIBLING symptom of the same hazard: "a
  queued fiber resumed out of band, e.g. by a stale `unblock` racing
  a timeout". Our firing is the swallowed-delivery symptom of that
  stale-entry hazard. 1.22.1→1.22.3 = #232 (`Fiber.blocking`
  worker-pool re-entry) + Linux-only futex + signing — the raise path
  is byte-identical across the A/B pins, consistent with both firing.

## The delivery chain, traced in installed source (this session)

tart ESC thread → `Tart::Core::Loop#interrupt_work!`
(`repos/tart/lib/tart/core/loop.rb:250`) → `Task#stop` →
async 2.46.0 `Task#cancel` (`lib/async/task.rb:329-377`): if the
task fiber is not current (it is parked on the reactor thread; the
interrupter runs on the ESC thread), `Fiber.scheduler.raise(@fiber,
Cancel, cause:)` → `Scheduler#raise` passthrough
(`lib/async/scheduler.rb:215`) → io-event C
`IO_Event_Selector_raise` (`ext/io/event/selector/selector.c:281-306`):
queue_push the CURRENT fiber as a FIBER entry, then
`rb_ensure(wait_and_raise, …)` → `IO_Event_Fiber_raise(target)` =
`rb_fiber_raise` (HAVE__RB_FIBER_RAISE=1 on ruby 4.0.9 — verified in
`repos/io-event/ext/extconf.h:11` after a spec-time build). async
rescues `FiberError` → `Fiber.scheduler.push(Cancel::Later.new(self,
cause))` → `Scheduler#push` → io-event
`IO_Event_Selector_ready_push` (an INTERNAL ready-queue entry) → the
reactor pops it and re-attempts the raise REACTOR-SIDE — the ring's
`scheduler_raise ×2`. The shared ready-queue machinery is
`queue_push`/`queue_pop`/`IO_Event_Selector_ready_push`/
`IO_Event_Selector_ready_pop`/`IO_Event_Selector_ready_flush`
(`selector.c:186-424`); the queue struct + FIBER/INTERNAL/PLACEHOLDER
flags are `selector.h:80-118`; backend raise entry points:
`kqueue.c:416-421` (`IO_Event_Selector_KQueue_raise` → shared),
`epoll.c` symmetric. This chain is the suspect interleaving: the
reactor-side raise racing a PENDING ready-queue entry already queued
for the target fiber (stale-entry hazard).

## Spec-time probe record (measured fresh, this session, 2026-10-30)

1. **io-event house mechanics, verified end-to-end at `repos/io-event`
   @ 6cc4bfd** (clean; ruby 4.0.9 via ambient mise — the repo has NO
   `.ruby-version`, NO tracked `Gemfile`/`gems.locked`; bundler via
   `BUNDLE_GEMFILE=gems.rb`): `bundle install --quiet` ~4 s;
   `bundle exec bake build` ~5 s (extconf + make in `ext/`, links
   `ext/IO_Event.bundle`; build artifacts are gitignored —
   `git status --porcelain` EMPTY after the build);
   `bundle exec sus` **320 passed / 21 skipped / 341 total (1034
   assertions)**, ~2 s, ec=0 — measured twice, literals identical.
2. **The fork-tip arm recipe (the lane's Arm B), verified**: scratch
   dir + scratch GEM_HOME anchored on `Gem.default_dir`
   (`/Users/eric/.local/share/mise/installs/ruby/4.0.9/lib/ruby/gems/4.0.0`);
   scratch Gemfile = `source` + `gem "async", "2.46.0"` +
   `gem "io-event", path: "<tree>"`; `bundle install --quiet` ec=0
   (does NOT build the path gem's native ext — `require "IO_Event"`
   then fails and io-event silently falls back to the pure-ruby
   Select backend with a `warn`). The fix: `bake build` the tree
   first, then run with `-I<tree>/ext` so `require "IO_Event"` finds
   `ext/IO_Event.bundle` — verified: resolves io-event 1.22.3 + async
   2.46.0 + `Fiber.scheduler` = Async::Scheduler with NO fallback
   warning. **The silent pure-ruby fallback is a live measurement
   hazard** (I89's inert `Select::Waiter` leg is the precedent) — the
   frozen repro contract therefore includes a BACKEND assertion line.
3. **The 1.22.1 arm recipe (the lane's Arm A), verified**: gem
   activation (`gem "io-event", "1.22.1"; gem "async", "2.46.0"`) or
   a scratch Gemfile pin — io-event 1.22.1 and async 2.46.0 are both
   already installed in `Gem.default_dir` with native exts.
4. **Cross-thread topology probe** (`/tmp/t91probe/xthread.rb`):
   reactor on the main thread, child task parked in `task.sleep`, a
   second thread calling `Fiber.scheduler.raise(fiber, StandardError)`
   → **`FiberError: fiber called across threads`** at io-event
   1.22.1 / ruby 4.0.9 — the naive cross-thread raise is refused,
   exactly V3; the real delivery therefore rides async's
   FiberError→`Cancel::Later` deferral (or the
   `Scheduler#fiber_interrupt` → `unblock` → `FiberInterrupt#transfer`
   path, `lib/async/scheduler.rb:404-415`, whose `transfer` does
   `@fiber.raise(@exception)` from the event-loop fiber). The lane's
   repro must drive the FULL tart-shaped chain (Task#stop from the
   interrupter thread), not the naive direct raise.
5. **Container preflight**: `/opt/homebrew/bin/container` CLI 1.5.0;
   `container system status` = **running**; no images pulled yet
   (first use pulls — sanctioned). The lane's Linux leg is the first
   actual pull.
6. Host: 16 cores, 128 GB, macOS 26.7.1 (arm64-darwin25); ruby
   4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM.

## Repo states frozen for the gates (measured this session)

- `repos/io-event` @ `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`
  (fork `jetpks/io-event`, branch main, clean = upstream main,
  v1.22.3+patch). Suite literals: **320 passed / 21 skipped / 341
  total**. Provision the lane with `--base 6cc4bfd`.
- `repos/tart` @ `48c34de59140bd566420f1f75321688c46eb0b2c` (the I90
  merge) — this program touches ZERO tart bytes; the untracked
  `t90*` judge-battery residue at its root is standing housekeeping,
  tolerated by name (tracked tree must stay byte-frozen).
- Socketry reference clones, READ-ONLY:
  `~/architect/src/github.com/socketry/io-event` @ `6cc4bfd…` (same
  SHA as the fork), `…/async` @
  `d8f59c95c3083558aa543101ee5fdcc006054f4d`.
- Default gem home already holds io-event 1.22.1 + 1.22.3 + async
  2.46.0 (Arm A needs no installs; anything beyond goes to scratch
  GEM_HOMEs only).

## The carried evidence assets (READ-ONLY sources; copies go to scratch)

- `build/I89-io-event-ab-forensics/scratch/` — `repro_a.rb` (the tart
  rig, sha256 `561812eb…4abb21`), `layer_probe.rb` + `layer_probe.out`
  (V0–V3), `driver.sh`/`batch.sh`/`law4_state.rb`/`classify_firing.rb`
  (the frozen protocol machinery to adapt), `results.tsv`,
  `protocol.log`, `firings/AR1.json`/`AR2.json`/`BR1.json`/`BR2.json`
  (the four ring-MATCH firings), `upstream-dossier.md` (the Ask).
- `notes/evidence-20261026-io-event-delivery/repro_a.rb` (canonical
  rig copy) + `README.md` (the 2026-10-26 trace).
- `notes/spec-digest-20261030T055811Z-io-event-ab.md` — the frozen A/B
  protocol (interleaved rounds, WANT_PIN, watchdog, steal, ring
  classification); this entry carries its DISCIPLINE, not its rig.

## Carried house conventions (verbatim, I88/I89/I90 digests)

- /bin/sh has no `set -e` — every comparison chains `&&` / explicit
  exits. NEVER run gates or batches under nohup (SIGHUP disposition
  taints signal-routing pins — I75/I88). Builders never commit, never
  push, never create branches. Scratch gem homes anchor on
  `Gem.default_dir`. Itemize-and-defend, never a silent diff. Gates
  rehearse at `repos/io-event` (cwd = the repo); the lane's own runs
  are at the lane worktree + scratch. Dual-tree constraint gates use
  the CANON path fallback (`../../../repos/io-event` else `.`).
- Routing: standing `architect.yaml` (builders zai/glm-5.3-flash @
  high; peak-window flip owned by `bin/model-window.fish`); no pin
  overrides for this plan.

## Deliberately excluded (plan rulings, do not build)

- NO tracked changes in `repos/io-event`, the lane worktree,
  `repos/tart`, or the socketry clones — the deliverable is a
  RECOMMENDATION; the patch is ENTRY 2.
- NO modifications to tart, to the installed async gem (read source
  only), or to installed gem environments beyond scratch GEM_HOME
  sandboxes (I89 `gemhome/` pattern). The io-event repo's OWN bundle
  (`BUNDLE_GEMFILE=gems.rb bundle install`, default gem home) is the
  sanctioned house mechanic, as is the container's internal gem
  installs.
- NO pushes, no `gh`, no upstream interaction — the owner files
  everything.
- NO persistent host config for the container work; images pulled are
  fine to leave, nothing else host-side. If the container CLI needs
  privileges or fails: STOP and escalate — never improvise host
  config changes.
- NO wedge cure, no belt change, no pin bump.
- NO carried gate battery (zero tracked changes = nothing to
  regression-guard beyond the io-event house bar + the bespoke
  constraint/mechanics gates).

## Open questions for the judge

1. The repro is a NEW artifact (no committed reference exists — the
   I89 rig is tart-coupled by design). Five of the eight frozen gates
   are declared RED at base (deliverable absent); the judge
   re-verifies at the lane tree: the repro contract's independence
   legs (zero tart), both arm smokes, and at least one preserved
   firing ring per darwin arm against the frozen signature
   independently.
2. The Linux leg's evidence is container-side; the frozen
   `linux-record` gate is structural (record files + verdict fields).
   The judge MAY re-run the lane's `scratch/linux/` recipe to
   independently corroborate the epoll verdict — it is scripted for
   exactly that.
3. The fork-tip arm pins io-event 1.22.3 from the lane worktree build
   (`-I<wt>/ext`); the judge re-verifies the loaded-from-tree
   assertion in the batch logs (the WANT_PIN + loaded-from +
   BACKEND lines) rather than trusting the report.

## Specification

# I91 specification — raise-mechanism (lane: forensics, repo: io-event)

## Objective

Turn I89's attribution-by-elimination into a CAUGHT line-level
mechanism: a self-contained async+io-event-only repro of the
class-(a) swallowed cancellation, a per-platform firing measurement
(darwin/kqueue + Linux/epoll), a deterministic-construction attempt,
instrumented queue-state evidence naming the exact interleaving in
io-event's C raise path, and a fix-shape RECOMMENDATION consumed by
ENTRY 2's spec (plan
`notes/plan-20261030T181034Z-io-event-raise-patch.md` ENTRY 1; defect
thesis `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`).
Investigate-only: the deliverable is the recommendation, never a
patch.

## Deliverable shape (frozen)

ONE lane `forensics`, repo io-event. Deliverables, all under
`build/I91-raise-mechanism/`:

1. `report.md` — the Builder Report, sections frozen below.
2. `scratch/` — every artifact the report cites: the self-contained
   repro + its per-arm env recipes, the deterministic attempt,
   per-batch logs, per-firing preserved JSONs, the instrumented
   io-event copy + its trace captures, the Linux leg's recipe +
   record, and (optional, clearly labeled ILLUSTRATIVE — NOT the
   ENTRY 2 patch) any fix-shape sketch diff.

The report's sections, frozen: `STATUS:` line; PHASE 0 declarations;
REPRO DESIGN (the topology driven, the probe mapping, why it is the
I89 defect stripped of tart); DETERMINISTIC ATTEMPT (achieved + the
artifact, or the precise impossibility record — what cannot be driven
from Ruby/public API — plus what was tried); DARWIN RECORD (per-arm
per-batch tables: arm, batch id, pin/backend assertion lines,
iterations run, first-firing iter or clean, wall s, firing-JSON
artifact name); LINUX RECORD (image + build recipe, verdict, the same
table); CAUGHT MECHANISM (the line-level attribution — named
functions and lines in io-event source, the exact interleaving, the
instrumented queue-state evidence, and the frozen consistency
checklist); FIX-SHAPE RECOMMENDATION (the candidates addressed, one
recommendation, the upstream-acceptability note); ENVIRONMENT (ruby
-v, uname -a, ncpu, load averages at measurement start/end, gem
versions per arm, container image digest + in-container ruby -v,
steal verification); ARTIFACT INDEX (every scratch file, one line
each).

## The laws

**Law 0 — scope zero (the constraint law).** Touch ONLY
`build/I91-raise-mechanism/scratch/**` and
`build/I91-raise-mechanism/report.md`. Zero tracked-file changes and
zero commits in `repos/io-event`, the lane worktree, `repos/tart`,
and both socketry reference clones; `git status --porcelain` empty
and `git rev-parse HEAD` at the Grounds SHAs throughout and at the
end (tart: tracked tree byte-frozen at `48c34de5`, the standing
untracked `t90*` residue tolerated). All C instrumentation, builds,
and scratch gems live in scratch copies/homes ONLY. Never commit,
push, create branches, run under nohup, or interact upstream.

**Law 1 — the self-contained repro (frozen contract).** The repro at
`build/I91-raise-mechanism/scratch/repro.rb` (+ any support files in
`scratch/`):

- Requires `async` + `io-event` + stdlib ONLY. ZERO tart code, zero
  tart requires, zero tart load-path entries — the repro self-asserts
  `$LOADED_FEATURES` contains no `tart` and the gate greps the
  sources.
- Drives the FULL tart-shaped delivery chain (Grounds): an
  `Async::Scheduler` reactor on the main thread with a task tree of
  ≥ 2 tasks whose target fiber parks pre-IO (e.g. a blocking
  `task.sleep` / IO wait loop); an interrupter THREAD invoking the
  cancel path (`Task#stop` — the `interrupt_work!` analog); the
  interrupt fired while both task fibers are alive.
- Carries the ring probe (Mutex-synchronized), mapping the I89 probe
  one level down: `Async::Task#cancel` (branch `returned` /
  `FiberError→Later`, with `fiber_alive` pre, `cancelled_after`,
  `fiber_after` post), `Async::Task#finish!` (`on_fiber` =
  `Fiber.current.object_id`), `Async::Scheduler#raise` / `#push`
  entries, the interrupter entry recording `tasks_alive`, and the
  target fiber's ensure marker.
- CLI/env contract (the frozen seam the gates and the ENTRY 2
  protocol drive): `ruby repro.rb <iterations>` (default 100),
  self-stops at the first firing; env `WANT_PIN` asserted against
  `Gem.loaded_specs["io-event"].version` at boot (abort loudly on
  mismatch); env `FIRING_JSON` (firing JSON path, default
  `/tmp/i91-cycles/repro-firing.json`; the runner `mkdir -p`s its
  dir); `$stdout.sync = true`; boot line
  `REPRO_BOOT io-event=<v> async=<v> backend=<selector class> ruby=<v>`
  — and the repro ABORTS LOUDLY unless the resolved selector backend
  is native (`IO::Event::Selector::KQueue` on darwin,
  `IO::Event::Selector::EPoll` on Linux): a pure-ruby Select fallback
  is harness rot, never data (Grounds probe 2).
- Output contract: per-iteration `.`; on firing, prints
  `FIRING at iteration <n>`, writes the firing JSON (`{iter, ring,
  ensure_ran}`), and exits 1; on clean completion prints
  `BATCH_CLEAN iterations=<n> firings=0` and exits 0; ALWAYS prints a
  final `TALLY …` line (cancel-branch tallies).
- Detection surface: after the interrupt, a bounded wait (≤ 5 s) for
  delivery (the target's ensure / task completion); a firing = the
  wait expires with the cancel returned and the ensure un-run. On a
  firing the repro exits 1 promptly — it must NOT wedge on the stuck
  reactor (force whatever teardown lets it exit; if exit wedges the
  batch watchdog catches it and the log tail classifies).

**Law 2 — firing classification (the frozen ring signature).** A
batch's firing COUNTS as the class-(a) swallow iff its preserved
firing JSON shows ALL of: (1) the interrupter entry with
`tasks_alive=[true,true]`; (2) ≥ 1 `scheduler_raise` entry; (3) a
cancel branch `returned` with `cancelled_after=true` and
`fiber_after=nil`; (4) a `finish!` entry whose `on_fiber` ≠ the
target fiber's recorded object_id (the wrong-fiber finalize); (5)
top-level `ensure_ran:false` at firing time. A firing missing any
element is an ANOMALY: disclosed with its ring, never counted,
measurement continues (the anomaly itself is a finding).
`FiberError→Later` tallies are reported as data.

**Law 3 — the two darwin arms, measured under the I89 discipline.**
Arm A = io-event **1.22.1** (installed gem, native prebuilt) + async
2.46.0. Arm B = the fork tip: `BUNDLE_GEMFILE=gems.rb bundle exec
bake build` in the lane worktree, then a scratch Gemfile (`source` +
`gem "async", "2.46.0"` + `gem "io-event", path: "<wt>"`) with the
repro run under `-I<wt>/ext`; Arm B additionally asserts io-event
1.22.3 LOADED FROM the worktree (the `Gem.loaded_specs` full path) —
all three assertion lines (WANT_PIN, loaded-from, BACKEND) captured
into every batch log. A BATCH = `repro.rb 100` under a **300 s wall
watchdog** (expiry → TERM, KILL after 2 s, classified mid-run vs
exit-teardown from the log tail). A ROUND = one A batch then one B
batch, fixed order, under continuous 8-way `ruby -e 'loop {}'` steal
(started before round 1, verified 8-alive each round start,
re-spawned if lapsed, killed on EVERY exit path). Rounds run until
BOTH arms have ≥ 3 batches AND (each arm has ≥ 2 counted firings OR
10 rounds elapsed). Every firing JSON is copied into
`scratch/firings/<arm>-<batch>.json` IMMEDIATELY after its batch (the
probe overwrites per firing). Rates reported per arm as
firings/iterations. Sequential, same host, same session, no other
heavy work; NEVER nohup.

**Law 4 — the Linux leg (epoll), disposable container.** Scripted
end-to-end at `scratch/linux/` (a `run_linux.sh` the judge can
re-run verbatim): Apple `container` CLI, `container run --rm` with
ONLY the lane scratch mounted (repro read-only, a results dir
read-write) — NEVER `repos/io-event`, NEVER the worktree. Image
`docker.io/library/ruby:4.0` (or the closest available 4.0.x — the
exact tag + digest recorded; a pull failure or a privilege demand =
STOP and escalate, never improvise host config). Inside: record
`ruby -v`; `gem install io-event -v 1.22.1 --no-document` (compiles
the epoll native ext FROM SOURCE there — the build log preserved) +
`gem install async -v 2.46.0`; WANT_PIN=1.22.1 + BACKEND=EPoll
assertions; continuous 8-way steal INSIDE the container; ≥ 3 batches
of `repro.rb 100` (cap 10) under 300 s watchdogs, stopping early at ≥
2 counted firings; firing JSONs + batch logs written back to the
mounted results dir. Verdict: **EPOLL_REPRODUCES** (≥ 1 counted
ring-match firing) / **EPOLL_NOT_OBSERVED** (all batches clean —
report the exact exposure) / **EPOLL_UNMEASURED** (escalation path
taken — the ruling recorded). The per-platform comparison table
(darwin 1.22.1, darwin fork-tip, linux 1.22.1) lands in the report.

**Law 5 — the deterministic attempt.** Deliberately construct the
suspect interleaving from Ruby/public API ONLY: a target fiber parked
with a PENDING ready-queue entry, then a raise delivered into it.
The construction matrix to try (record each cell's outcome): stale
entry source ∈ {`Scheduler#push(target)` /
`Scheduler#fiber_interrupt(target, …)` (the unblock path) / a racing
timeout-unblock} × raise path ∈ {direct `Selector#raise` /
`Task#cancel` from a sibling fiber / `Task#cancel` from an
interrupter thread}, single-threaded first, then the cross-thread
deferral topology. If ANY cell swallows deterministically (raise
returns, ensure never runs, on demand), ship it as
`scratch/deterministic.rb` with the interleaving annotated — that
artifact is the spike's crown jewel and ENTRY 2's regression-test
seed. If NO cell swallows deterministically, document precisely WHY:
which internal state cannot be reached from public API, what each
tried cell produced instead, and the measured probabilistic form
(Laws 3–4) stands as the repro of record.

**Law 6 — the caught mechanism (disposable C instrumentation).** Copy
the lane worktree to `scratch/instrumented-io-event/` (the fork tip
— the tree ENTRY 2 patches); add trace output (fprintf to stderr or a
file) at the raise/queue sites — at minimum `queue_push`,
`queue_pop`, `IO_Event_Selector_raise` entry/exit with the target
fiber's identity, `IO_Event_Fiber_raise`'s outcome,
`IO_Event_Selector_ready_push`/`ready_pop` (entry flags + fiber
identity), and the kqueue flush path — so that a firing run yields
QUEUE-STATE EVIDENCE AT RAISE TIME. `scratch/INSTRUMENTATION.md`
lists every trace point (file:line, what it prints, why). Build in
the copy via the house mechanics (`BUNDLE_GEMFILE=gems.rb bundle
install --quiet && bundle exec bake build`); run the Arm-B-shaped env
against the COPY under 8-way steal until ≥ 1 counted firing with its
trace captured; preserve trace+firing-JSON pairs in
`scratch/traces/`. The CAUGHT MECHANISM section names the exact
interleaving with functions/lines and MUST be consistent with ALL of:
V0 (suspended fibers never self-unwind — a lost raise is permanent),
V1/V2 (raw same-thread raises deliver 2000/2000 — CRuby exonerated),
V3 (cross-thread raw raises refused 1000/1000 — the deferral path
exists), the wrong-fiber `finish!` signature, and the 1.22.1 ≡ 1.22.3
firing equality (the #232 diff does not touch this path). If the
instrumented evidence REFUTES the dossier thesis, the report names
the mechanism the evidence DOES support at the same line-level
standard — a refutation with a replacement attribution is a complete
answer; "inconclusive" is not.

**Law 7 — the fix-shape recommendation.** Address, against the caught
mechanism: (a) invalidate-stale-entry (a raise delivered into a fiber
invalidates/removes that fiber's pending ready-queue entries); (b)
guarantee-delivery (when a pending entry exists, route the raise
through the queue instead of the direct transfer, or re-arm delivery
at pop time); (c) anything else the mechanism suggests. ONE
recommendation, plus an upstream-acceptability note: single minimal
patch shape, no API change, no behavior change outside the swallow
window, io-event house style. NO patch in any tracked file; an
illustrative sketch diff MAY live in scratch, labeled ILLUSTRATIVE.

**Law 8 — escalation discipline.** Container CLI privilege demands or
failures, image-pull failures, or any contradiction between a frozen
Grounds fact and the lane tree: STOP and escalate (declare in PHASE
0 / contact the coordinator) — never improvise host config, never
silently adapt. All other deviations are itemized-and-defended in
PROTOCOL AS RUN — none sanctioned.

## Tool guidance (exact, spec-time-tested at `repos/io-event` @ 6cc4bfd)

- House build/test (cwd = the io-event tree):
  `BUNDLE_GEMFILE=gems.rb bundle install --quiet` (~4 s) &&
  `BUNDLE_GEMFILE=gems.rb bundle exec bake build` (~5 s; artifacts
  gitignored) && `BUNDLE_GEMFILE=gems.rb bundle exec sus` (~2 s;
  `320 passed 21 skipped out of 341 total (1034 assertions)`).
- Arm A env (spec-time-verified): gem activation or scratch Gemfile
  pinning `io-event 1.22.1` + `async 2.46.0` (both preinstalled in
  `Gem.default_dir`, native exts built).
- Arm B env (spec-time-verified): bake-build the tree, scratch
  Gemfile with `gem "io-event", path: "<tree>"`, run with
  `-I<tree>/ext` (WITHOUT it, `require "IO_Event"` fails and io-event
  silently falls back to pure-ruby Select — the BACKEND assertion is
  the guardrail).
- WANT_PIN assertion (per batch, captured):
  `bundle exec ruby -e 'require "io/event"; abort "pin drift" unless
  Gem.loaded_specs["io-event"].version.to_s == ENV["WANT_PIN"]'`.
- Steal: `w=1; pids=""; while [ $w -le 8 ]; do ruby -e 'loop {}' &
  pids="$pids $!"; w=$((w + 1)); done` … killed on EVERY exit path
  (trap or explicit). The I89 `driver.sh`/`batch.sh` pair (adapted
  copies in scratch) is the reference implementation.
- Container preflight: `/opt/homebrew/bin/container system status`
  (spec-time: running, CLI 1.5.0).
- The I89 machinery to adapt (READ-ONLY sources):
  `build/I89-io-event-ab-forensics/scratch/{driver.sh,batch.sh,
  law4_state.rb,classify_firing.rb,layer_probe.rb}`.

## Boundaries

- **May touch:** ONLY `build/I91-raise-mechanism/scratch/**` and
  `build/I91-raise-mechanism/report.md` (the frozen touch set).
- **Must not touch:** every tracked file in `repos/io-event` AND the
  lane worktree (porcelain empty, HEAD = the provision base
  `6cc4bfd…`); `repos/tart` (tracked tree frozen at `48c34de5…`);
  both socketry reference clones (read-only — no checkouts, branches,
  fetches, writes); the I89 scratch assets (read-only sources —
  copies into scratch, never edits); installed gem environments
  beyond scratch GEM_HOMEs and the io-event repo's own bundle.
- **Never:** commit, push, create branches, `gh`/upstream
  interaction; nohup; install gems outside the sanctioned homes;
  mount anything but the lane scratch into the container; change tart
  or its pins; attempt the fix itself (ENTRY 2's deliverable).

## Lane plan

```lanes
- name: forensics
  repo: io-event
  touch:
    - build/I91-raise-mechanism/scratch/**
    - build/I91-raise-mechanism/report.md
```

Effort: high at dispatch (a measurement + C-instrumentation spike
with a frozen evidence standard; judgment is confined to firing
classification, the deterministic-attempt matrix, and the mechanism
attribution).

## Acceptance Criteria

# I91 acceptance criteria — raise-mechanism

Property-level, each independently judgeable. This is an
investigate-only spike: the deliverable is a caught mechanism + a
repro + a recommendation, so most ACs are report/artifact properties
the judge verifies against the lane's preserved scratch; the frozen
```gates block below (8 bespoke gates, era prefix t91 — NO carried
battery: zero tracked changes means nothing to regression-guard
beyond the io-event house bar) is the runnable floor. Calibration:
the base literals (suite 320/21/341; the three repo SHAs) are
exactness-frozen because they ARE the property (zero footprint); the
measurement parameters (batch size 100, caps, steal width) are frozen
in the Specification, not re-derived here.

## AC preamble — declared states at base `6cc4bfd`

- Base: `repos/io-event` @
  `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8` (fork main = upstream
  main, clean). Suite literals measured twice this session: **320
  passed / 21 skipped / 341 total (1034 assertions)**, ~2 s; build
  ~5 s; build artifacts gitignored (porcelain stays clean).
- `suite`, `scope-zero`, `container-preflight` — GREEN-expected at
  base (all three verified standalone this session).
- `repro-independence`, `repro-smoke`, `instrumentation-record`,
  `linux-record`, `report-structure` — declared **RED at base**: the
  deliverables (`build/I91-raise-mechanism/scratch/**`, `report.md`)
  do not exist before the lane runs (the I90 belt-units precedent).
  GREEN-expected at the lane tree, with one exception:
- `repro-smoke` at the lane tree is **firing-TOLERANT** by
  construction: a class-(a) ring-match firing in either 5-iteration
  mini-batch is DATA (the rig working), never a gate failure; only
  harness rot (boot errors, pin/backend assertion failures, malformed
  artifacts) reds the gate.
- No carried flake preamble applies: io-event's suite is fast and
  this host showed no io-event flake classes in the spec-time probes;
  the I85 exit-teardown wedge was a tart par-suite observation and is
  not carried here (the wedge is out of scope for this program).

## AC1 — scope zero (the constraint AC)

ZERO tracked-file changes and zero commits in `repos/io-event` AND
the lane worktree (porcelain empty, HEAD =
`6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`), `repos/tart` tracked
tree byte-frozen at `48c34de59140bd566420f1f75321688c46eb0b2c`
(untracked `t90*` residue tolerated), both socketry reference clones
untouched at their Grounds SHAs. All C instrumentation and builds
lived in `build/I91-raise-mechanism/scratch/**`; all gems beyond the
preinstalled set only in scratch GEM_HOMEs or inside the disposable
container. No pushes, no upstream interaction, no host config
changes. Carried by: `scope-zero`; report PHASE 0.

## AC2 — the self-contained repro, firing on darwin at both arms

`scratch/repro.rb` satisfies the frozen Law-1 contract
(async+io-event ONLY — zero tart; the CLI/env/output contract; the
native-backend boot assertion). Measured per Law 3 (interleaved
rounds, 8-way steal, 300 s watchdogs, WANT_PIN + loaded-from +
BACKEND assertions captured per batch): Arm A (io-event 1.22.1) and
Arm B (fork tip from the worktree build) EACH record **≥ 1 counted
ring-match firing** within the Law-3 cap, each classified per Law 2
with the preserved firing JSON quoted in the report; per-arm rates
(firings/iterations) reported. Zero counted firings on either arm =
AC2 NOT met, loudly (the report carries the exact exposure either
way). The judge independently re-verifies ≥ 1 preserved firing ring
per arm against Law 2. Carried by: `repro-independence`,
`repro-smoke` (the runnable mechanics controls); the report +
artifacts.

## AC3 — the Linux leg: the epoll verdict + per-platform rates

The Law-4 leg ran (or the escalation path was taken and recorded with
its ruling): `scratch/linux/` carries the verbatim re-runnable recipe
(`run_linux.sh`), the image tag+digest and in-container `ruby -v`,
the from-source epoll build log, per-batch logs with the WANT_PIN +
BACKEND=EPoll assertions, and `scratch/linux/VERDICT` = one of
**EPOLL_REPRODUCES** / **EPOLL_NOT_OBSERVED** (exact exposure
reported) / **EPOLL_UNMEASURED** (escalation recorded); a REPRODUCES
verdict is backed by ≥ 1 preserved ring-match firing JSON. The
report's per-platform comparison table covers darwin 1.22.1, darwin
fork-tip, linux 1.22.1. Carried by: `linux-record` (structural),
`container-preflight` (environment); the judge MAY re-run
`run_linux.sh` to corroborate.

## AC4 — the deterministic attempt, shipped or precisely refused

Either `scratch/deterministic.rb` exists and swallows ON DEMAND
(raise returns, the target's ensure never runs — the report carries
the annotated interleaving and the judge re-runs it), OR the
DETERMINISTIC ATTEMPT section carries the precise impossibility
record: every cell of the Law-5 construction matrix with its outcome,
and exactly which internal state cannot be reached from Ruby/public
API — with the measured probabilistic form (Laws 3–4) standing as the
repro of record. A hand-waved "couldn't make it deterministic"
without the matrix is NOT met. Architect-read (no gate — the branch
is data-dependent); `report-structure` checks the section exists.

## AC5 — the caught mechanism, line-level, instrumented

The CAUGHT MECHANISM section names the exact interleaving with named
functions AND line numbers in io-event source (at minimum the
`selector.c` raise/queue sites), backed by the Law-6 disposable
instrumentation: `scratch/instrumented-io-event/` (a fork-tip copy —
never the repo) with `INSTRUMENTATION.md` enumerating every trace
point, building cleanly via the house mechanics, and
`scratch/traces/` preserving ≥ 1 firing's trace + firing-JSON pair
showing queue-state evidence AT RAISE TIME. The frozen consistency
checklist is addressed item by item: V0 (a lost raise is permanent),
V1/V2 (CRuby delivers 2000/2000), V3 (cross-thread refused — the
deferral path), the wrong-fiber `finish!` signature, and the
1.22.1 ≡ 1.22.3 equality. A REFUTATION of the dossier thesis is a
complete answer ONLY if it names the replacement mechanism at the
same line-level standard; "inconclusive" is NOT met. Carried by:
`instrumentation-record`; architect-read of the attribution +
consistency.

## AC6 — the fix-shape recommendation

The FIX-SHAPE RECOMMENDATION section addresses BOTH named candidates
(invalidate-stale-entry, guarantee-delivery) against the caught
mechanism, plus any alternative the mechanism suggests; states ONE
recommendation; and carries an upstream-acceptability note (single
minimal patch shape, no API change, no behavior change outside the
swallow window, io-event house style). ZERO patch bytes in any
tracked file (an ILLUSTRATIVE sketch diff in scratch is permitted,
labeled). Carried by: `report-structure`; architect-read.

## AC7 — the report is the deliverable + the io-event house bar

`report.md` carries every frozen section (Specification, Deliverable
shape), the ENVIRONMENT block complete (host + in-container), the
ARTIFACT INDEX covering every scratch file, and the report's claims
are backed by the preserved artifacts (no orphan claims). The io-event
house bar stands at the lane tree: `bundle exec sus` green with the
exact base literals (320/21/341) — nothing moved, nothing may move.
Carried by: `suite`, `report-structure`; the report itself.

```gates
---
# I91 gate battery — bespoke, 8 gates, era prefix t91 (mktemp-only
# scratch; no repo-local gate residue). Base literals frozen from this
# session's spec-time probes at repos/io-event @ 6cc4bfd. /bin/sh: no
# set -e — every leg chains its own exit; every gate ends in a sentinel
# echo + stdout_match. Dual-tree: gates rehearse at repos/io-event and
# run at the lane worktree at judge time; S/TART/CANON path fallbacks
# resolve both. Five gates are declared RED at base (deliverables
# absent) — see the AC preamble.
- id: suite
  ac: AC7
  cwd: repos/io-event
  cmd: |-
    # The io-event house bar, zero-footprint iteration: the sus suite
    # must be exactly the base shape (320 passed / 21 skipped / 341
    # total) at the tree under test — nothing moved, nothing may move.
    BUNDLE_GEMFILE=gems.rb bundle install --quiet
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > /dev/null 2>&1 || { echo "FAIL suite: bake build"; exit 1; }
    out=$(BUNDLE_GEMFILE=gems.rb bundle exec sus 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: sus ec=$ec"; exit 1; }
    echo "$out" | grep -q "320 passed 21 skipped out of 341 total" || { echo "FAIL suite: literal drift (want '320 passed 21 skipped out of 341 total')"; echo "$out" | grep -E "passed|failed" | tail -3; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: scope-zero
  ac: AC1
  cwd: repos/io-event
  cmd: |-
    # THE constraint gate: zero tracked changes, zero commits — at the
    # tree under test (lane worktree at judge time, repos/io-event at
    # rehearsal) AND the canonical checkout (path fallback), plus tart
    # tracked-frozen at the I90 merge (untracked t90* tolerated), plus
    # both socketry reference clones untouched at their Grounds SHAs.
    [ -z "$(git status --porcelain)" ] || { echo "FAIL scope-zero: tree under test not clean"; git status --porcelain | head -10; exit 1; }
    [ "$(git rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope-zero: HEAD moved (no-commit protocol)"; exit 1; }
    if [ -d ../../../repos/io-event ]; then CANON=../../../repos/io-event; else CANON=.; fi
    [ "$(git -C "$CANON" rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope-zero: canonical repos/io-event HEAD moved"; exit 1; }
    [ -z "$(git -C "$CANON" status --porcelain)" ] || { echo "FAIL scope-zero: canonical repos/io-event not clean"; git -C "$CANON" status --porcelain | head -10; exit 1; }
    if [ -d ../tart ]; then TART=../tart; else TART=../../../repos/tart; fi
    [ "$(git -C "$TART" rev-parse HEAD)" = "48c34de59140bd566420f1f75321688c46eb0b2c" ] || { echo "FAIL scope-zero: repos/tart HEAD moved (tart is frozen for this program)"; exit 1; }
    [ -z "$(git -C "$TART" diff --name-only HEAD)" ] && [ -z "$(git -C "$TART" diff --cached --name-only)" ] || { echo "FAIL scope-zero: repos/tart tracked tree modified"; git -C "$TART" status --porcelain | grep -v "^??" | head -10; exit 1; }
    [ "$(git -C "$HOME/architect/src/github.com/socketry/io-event" rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope-zero: io-event reference clone moved"; exit 1; }
    [ -z "$(git -C "$HOME/architect/src/github.com/socketry/io-event" status --porcelain)" ] || { echo "FAIL scope-zero: io-event reference clone dirty"; exit 1; }
    [ "$(git -C "$HOME/architect/src/github.com/socketry/async" rev-parse HEAD)" = "d8f59c95c3083558aa543101ee5fdcc006054f4d" ] || { echo "FAIL scope-zero: async reference clone moved"; exit 1; }
    [ -z "$(git -C "$HOME/architect/src/github.com/socketry/async" status --porcelain)" ] || { echo "FAIL scope-zero: async reference clone dirty"; exit 1; }
    echo SCOPE_ZERO_OK
  expect:
    exit_code: 0
    stdout_match: SCOPE_ZERO_OK
- id: container-preflight
  ac: AC3
  cwd: repos/io-event
  cmd: |-
    # The Linux leg's environment preflight: the Apple container CLI
    # exists and its system service is running. NO image pull here
    # (the lane's scripted leg pulls; first use is sanctioned).
    [ -x /opt/homebrew/bin/container ] || { echo "FAIL container-preflight: CLI missing"; exit 1; }
    out=$(/opt/homebrew/bin/container system status 2>&1); ec=$?
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL container-preflight: system status ec=$ec (escalation path — see Law 8)"; exit 1; }
    echo "$out" | grep -qi "running" || { echo "FAIL container-preflight: service not running (escalation path — see Law 8)"; exit 1; }
    echo CONTAINER_PREFLIGHT_OK
  expect:
    exit_code: 0
    stdout_match: CONTAINER_PREFLIGHT_OK
- id: repro-independence
  ac: AC2
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — AC preamble). The
    # self-contained repro: exists, carries zero tart references
    # (word-bounded grep — "start" must not match), and its 0-iteration
    # boot self-check passes with the native backend and tart-free
    # $LOADED_FEATURES, io-event pinned 1.22.1 via gem activation.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I91-raise-mechanism/scratch; fi
    [ -f "$S/repro.rb" ] || { echo "FAIL repro-independence: $S/repro.rb absent (declared at base)"; exit 1; }
    hits=$(grep -nE "(^|[^A-Za-z])[Tt]art([^A-Za-z]|$)" "$S"/*.rb 2>/dev/null | grep -v "tart_free" | head -5)
    [ -z "$hits" ] || { echo "FAIL repro-independence: tart references in repro sources:"; echo "$hits"; exit 1; }
    tmp=$(mktemp -d /tmp/t91ind.XXXXXX) || { echo "FAIL repro-independence: mktemp"; exit 1; }
    DEFDIR=$(ruby -e 'print Gem.default_dir')
    printf 'source "https://rubygems.org"\ngem "async", "2.46.0"\ngem "io-event", "1.22.1"\n' > "$tmp/Gemfile"
    BUNDLE_GEMFILE="$tmp/Gemfile" GEM_PATH="$DEFDIR" bundle install --quiet || { echo "FAIL repro-independence: Arm A bundle install"; exit 1; }
    WANT_PIN=1.22.1 FIRING_JSON="$tmp/firing.json" BUNDLE_GEMFILE="$tmp/Gemfile" GEM_PATH="$DEFDIR" bundle exec ruby "$S/repro.rb" 0 > "$tmp/boot.log" 2>&1; ec=$?
    tail -5 "$tmp/boot.log"
    [ "$ec" -eq 0 ] || { echo "FAIL repro-independence: 0-iteration boot ec=$ec"; exit 1; }
    grep -q "REPRO_BOOT io-event=1.22.1 " "$tmp/boot.log" || { echo "FAIL repro-independence: REPRO_BOOT line missing/wrong pin"; exit 1; }
    grep -q "backend=IO::Event::Selector::KQueue" "$tmp/boot.log" || { echo "FAIL repro-independence: native backend assertion missing (pure-ruby fallback is harness rot)"; exit 1; }
    grep -q "tart_free=true" "$tmp/boot.log" || { echo "FAIL repro-independence: tart_free self-check missing/false"; exit 1; }
    grep -q "BATCH_CLEAN iterations=0 firings=0" "$tmp/boot.log" || { echo "FAIL repro-independence: 0-iteration clean line missing"; exit 1; }
    echo REPRO_INDEPENDENCE_OK
  expect:
    exit_code: 0
    stdout_match: REPRO_INDEPENDENCE_OK
- id: repro-smoke
  ac: AC2
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — AC preamble). The
    # Law-3 measurement mechanics control, miniaturized: BOTH darwin
    # arms, ONE 5-iteration batch each under 4-way steal, with the
    # frozen assertion lines. FIRING-TOLERANT by construction: a
    # class-(a) ring-match firing in either mini-batch is DATA; only
    # harness rot reds this gate.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I91-raise-mechanism/scratch; fi
    [ -f "$S/repro.rb" ] || { echo "FAIL repro-smoke: $S/repro.rb absent (declared at base)"; exit 1; }
    tmp=$(mktemp -d /tmp/t91smk.XXXXXX) && mkdir -p "$tmp/gems" || { echo "FAIL repro-smoke: mktemp"; exit 1; }
    # Arm B env: build the tree under test, scratch Gemfile path-pinned.
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > "$tmp/build.log" 2>&1 || { echo "FAIL repro-smoke: bake build (Arm B tree)"; tail -5 "$tmp/build.log"; exit 1; }
    DEFDIR=$(ruby -e 'print Gem.default_dir')
    printf 'source "https://rubygems.org"\ngem "async", "2.46.0"\ngem "io-event", path: "%s"\n' "$PWD" > "$tmp/Gemfile"
    BUNDLE_GEMFILE="$tmp/Gemfile" GEM_HOME="$tmp/gems" GEM_PATH="$tmp/gems:$DEFDIR" bundle install --quiet || { echo "FAIL repro-smoke: Arm B bundle install"; exit 1; }
    # Pin assertions, both arms.
    ruby -e 'gem "io-event", "1.22.1"; require "io/event"; abort "pin drift" unless Gem.loaded_specs["io-event"].version.to_s == "1.22.1"' || { echo "FAIL repro-smoke: Arm A pin assertion"; exit 1; }
    BUNDLE_GEMFILE="$tmp/Gemfile" GEM_HOME="$tmp/gems" GEM_PATH="$tmp/gems:$DEFDIR" bundle exec ruby -e 'require "io/event"; s = Gem.loaded_specs["io-event"]; abort "pin/path drift: #{s.version} @ #{s.full_gem_path}" unless s.version.to_s == "1.22.3" && s.full_gem_path == ARGV[0]' "$PWD" || { echo "FAIL repro-smoke: Arm B pin/loaded-from assertion"; exit 1; }
    printf 'source "https://rubygems.org"\ngem "async", "2.46.0"\ngem "io-event", "1.22.1"\n' > "$tmp/GemfileA"
    BUNDLE_GEMFILE="$tmp/GemfileA" GEM_PATH="$DEFDIR" bundle install --quiet || { echo "FAIL repro-smoke: Arm A bundle install"; exit 1; }
    w=1; pids=""; while [ $w -le 4 ]; do ruby -e 'loop {}' & pids="$pids $!"; w=$((w + 1)); done
    WANT_PIN=1.22.1 FIRING_JSON="$tmp/a-firing.json" BUNDLE_GEMFILE="$tmp/GemfileA" GEM_PATH="$DEFDIR" bundle exec ruby "$S/repro.rb" 5 > "$tmp/a1.log" 2>&1; aec=$?
    WANT_PIN=1.22.3 FIRING_JSON="$tmp/b-firing.json" BUNDLE_GEMFILE="$tmp/Gemfile" GEM_HOME="$tmp/gems" GEM_PATH="$tmp/gems:$DEFDIR" bundle exec ruby -I"$PWD/ext" "$S/repro.rb" 5 > "$tmp/b1.log" 2>&1; bec=$?
    kill $pids 2>/dev/null
    classify() {
      name=$1; ec=$2; log=$3; pin=$4
      grep -q "REPRO_BOOT io-event=$pin " "$log" || { echo "FAIL repro-smoke: batch $name boot line/pin assertion (ec=$ec)"; tail -5 "$log"; return 1; }
      grep -q "backend=IO::Event::Selector::KQueue" "$log" || { echo "FAIL repro-smoke: batch $name native backend assertion"; tail -5 "$log"; return 1; }
      if [ "$ec" -eq 0 ] && grep -q "BATCH_CLEAN" "$log" && grep -q "firings=0" "$log"; then echo "batch $name: clean"; return 0; fi
      if grep -q "FIRING at iteration" "$log"; then echo "batch $name: class-(a) firing (live data — tolerated)"; return 0; fi
      echo "FAIL repro-smoke: batch $name harness rot (ec=$ec)"
      tail -8 "$log"
      return 1
    }
    classify A "$aec" "$tmp/a1.log" 1.22.1 || exit 1
    classify B "$bec" "$tmp/b1.log" 1.22.3 || exit 1
    for f in "$tmp/a-firing.json" "$tmp/b-firing.json"; do
      [ -f "$f" ] || continue
      ruby -rjson -e 'j = JSON.parse(File.read(ARGV[0])); abort "firing JSON malformed" unless j["ring"].is_a?(Array) && j.key?("iter"); puts "firing JSON parses (iter=#{j["iter"]})"' "$f" || { echo "FAIL repro-smoke: firing JSON malformed"; exit 1; }
    done
    echo REPRO_SMOKE_OK
  expect:
    exit_code: 0
    stdout_match: REPRO_SMOKE_OK
- id: instrumentation-record
  ac: AC5
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — AC preamble). The
    # Law-6 disposable instrumentation: the fork-tip COPY exists in
    # scratch with trace edits (never the repo), INSTRUMENTATION.md
    # enumerates the trace points, the copy BUILDS via the house
    # mechanics, >= 1 trace capture is preserved, and the repo tree
    # stays clean through the whole exchange.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I91-raise-mechanism/scratch; fi
    [ -d "$S/instrumented-io-event" ] || { echo "FAIL instrumentation-record: copy absent (declared at base)"; exit 1; }
    [ -f "$S/INSTRUMENTATION.md" ] || { echo "FAIL instrumentation-record: INSTRUMENTATION.md absent"; exit 1; }
    n=$(grep -cE "\.c:[0-9]+" "$S/INSTRUMENTATION.md")
    [ "$n" -ge 4 ] || { echo "FAIL instrumentation-record: INSTRUMENTATION.md lists < 4 trace points (file:line)"; exit 1; }
    grep -qE "fprintf|fflush" "$S/instrumented-io-event/ext/io/event/selector/selector.c" || { echo "FAIL instrumentation-record: no trace output found in the copy's selector.c"; exit 1; }
    (cd "$S/instrumented-io-event" && BUNDLE_GEMFILE=gems.rb bundle install --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build) > /tmp/t91inst-build.$$.log 2>&1 || { echo "FAIL instrumentation-record: instrumented copy does not build"; tail -8 /tmp/t91inst-build.$$.log; exit 1; }
    rm -f /tmp/t91inst-build.$$.log
    [ "$(find "$S/traces" -type f 2>/dev/null | wc -l | tr -d ' ')" -ge 1 ] || { echo "FAIL instrumentation-record: scratch/traces/ empty"; exit 1; }
    [ -z "$(git status --porcelain)" ] || { echo "FAIL instrumentation-record: tree under test dirty after instrumented build (leak)"; git status --porcelain | head -5; exit 1; }
    echo INSTRUMENTATION_RECORD_OK
  expect:
    exit_code: 0
    stdout_match: INSTRUMENTATION_RECORD_OK
- id: linux-record
  ac: AC3
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — AC preamble). The
    # Law-4 Linux leg record, structural: the re-runnable recipe, the
    # VERDICT file with its frozen fields, and — iff REPRODUCES — at
    # least one ring-bearing firing JSON. The judge may re-run
    # run_linux.sh to corroborate; this gate never drives the
    # container itself.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I91-raise-mechanism/scratch; fi
    [ -f "$S/linux/run_linux.sh" ] || { echo "FAIL linux-record: recipe absent (declared at base)"; exit 1; }
    [ -f "$S/linux/VERDICT" ] || { echo "FAIL linux-record: VERDICT absent"; exit 1; }
    verdict=$(grep -E "^verdict=" "$S/linux/VERDICT" | head -1 | cut -d= -f2)
    case "$verdict" in
      EPOLL_REPRODUCES|EPOLL_NOT_OBSERVED|EPOLL_UNMEASURED) ;;
      *) echo "FAIL linux-record: verdict field invalid: '$verdict'"; exit 1 ;;
    esac
    grep -qE "^image=" "$S/linux/VERDICT" || { echo "FAIL linux-record: image field missing"; exit 1; }
    grep -qE "^ruby=" "$S/linux/VERDICT" || { echo "FAIL linux-record: in-container ruby field missing"; exit 1; }
    if [ "$verdict" != "EPOLL_UNMEASURED" ]; then
      grep -qE "^batches=" "$S/linux/VERDICT" && grep -qE "^firings=" "$S/linux/VERDICT" && grep -qE "^iterations=" "$S/linux/VERDICT" || { echo "FAIL linux-record: exposure fields (batches/firings/iterations) missing"; exit 1; }
      [ "$(find "$S/linux" -name "*batch*.log" -o -name "*.log" 2>/dev/null | wc -l | tr -d ' ')" -ge 1 ] || { echo "FAIL linux-record: no batch logs preserved"; exit 1; }
    fi
    if [ "$verdict" = "EPOLL_REPRODUCES" ]; then
      f=$(find "$S/linux" -name "*.json" | head -1)
      [ -n "$f" ] || { echo "FAIL linux-record: REPRODUCES without a preserved firing JSON"; exit 1; }
      ruby -rjson -e 'j = JSON.parse(File.read(ARGV[0])); abort "firing JSON malformed" unless j["ring"].is_a?(Array) && j.key?("iter"); puts "linux firing JSON parses (iter=#{j["iter"]})"' "$f" || { echo "FAIL linux-record: linux firing JSON malformed"; exit 1; }
    fi
    echo LINUX_RECORD_OK
  expect:
    exit_code: 0
    stdout_match: LINUX_RECORD_OK
- id: report-structure
  ac: AC7
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — AC preamble). The
    # deliverable report: every frozen section present, the mechanism
    # attribution carries named functions + line refs, the consistency
    # checklist is addressed, and both fix-shape candidates are named.
    # Content judgment is the architect's; this gate is the skeleton.
    if [ -d ../scratch ]; then L=..; else L=../../build/I91-raise-mechanism; fi
    R="$L/report.md"
    [ -f "$R" ] || { echo "FAIL report-structure: report.md absent (declared at base)"; exit 1; }
    grep -q "^STATUS:" "$R" || { echo "FAIL report-structure: STATUS line missing"; exit 1; }
    for h in "PHASE 0" "REPRO DESIGN" "DETERMINISTIC ATTEMPT" "DARWIN RECORD" "LINUX RECORD" "CAUGHT MECHANISM" "FIX-SHAPE RECOMMENDATION" "ENVIRONMENT" "ARTIFACT INDEX"; do
      grep -q "$h" "$R" || { echo "FAIL report-structure: section missing: $h"; exit 1; }
    done
    grep -q "IO_Event_Selector_raise" "$R" || { echo "FAIL report-structure: mechanism names no io-event raise path"; exit 1; }
    grep -qE "selector\.c:[0-9]+" "$R" || { echo "FAIL report-structure: mechanism carries no selector.c line ref"; exit 1; }
    grep -q "V0" "$R" && grep -q "V3" "$R" || { echo "FAIL report-structure: consistency checklist (V0/V3) absent"; exit 1; }
    grep -qi "finish!" "$R" || { echo "FAIL report-structure: wrong-fiber finish! consistency item absent"; exit 1; }
    grep -qi "invalidate-stale-entry" "$R" && grep -qi "guarantee-delivery" "$R" || { echo "FAIL report-structure: fix-shape candidates not addressed"; exit 1; }
    grep -qi "upstream" "$R" || { echo "FAIL report-structure: upstream-acceptability note absent"; exit 1; }
    echo REPORT_STRUCTURE_OK
  expect:
    exit_code: 0
    stdout_match: REPORT_STRUCTURE_OK
```

## Builder Prompt

### forensics

# Lane forensics — raise-mechanism (I91) — Builder Prompt

You are the builder for lane **forensics** of iteration
**raise-mechanism** (repo `io-event`). Your worktree is the
provisioned lane tree at `build/I91-raise-mechanism/wt`; your scratch
is `build/I91-raise-mechanism/scratch/`; your report is
`build/I91-raise-mechanism/report.md`. **Never commit, never push,
never create branches, never `gh` — anywhere.** Touch NOTHING inside
any git repo's tracked tree. Read the frozen
`architecture/I91-raise-mechanism.md` (Grounds / Specification /
Acceptance Criteria) first — it is the contract; this prompt is the
orientation.

## The mission

Catch the swallowed-raise mechanism, line-level. I89 proved BY
ELIMINATION that io-event's own raise-transfer bookkeeping swallows a
cancellation: cancel RETURNS (`cancelled_after=true`) yet the parked
target fiber's ensure never runs, and the task finalizes from the
interrupter's fiber. Your job: (1) a self-contained async+io-event
repro (ZERO tart) that fires the same ring signature; (2) per-platform
firing rates — darwin/kqueue AND Linux/epoll inside a disposable Apple
container; (3) a deliberate deterministic-construction attempt; (4)
the CAUGHT mechanism — named functions/lines in io-event C, backed by
disposable instrumented traces showing queue state at raise time; (5)
a fix-shape RECOMMENDATION (invalidate-stale-entry vs
guarantee-delivery vs other) with an upstream-acceptability note. The
deliverable is the recommendation — ENTRY 2 writes the patch, not you.

## The ground truth you inherit (do not re-litigate)

- The dossier: `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`
  — firing signature, mechanism analysis, A/B numbers (1.22.1 2/16,
  1.22.3 2/67 — both fire), the Ask.
- V0/V1/V2/V3 (`…/layer_probe.rb`, `…/layer_probe.out`): suspended
  fibers never self-unwind; raw same-thread raises deliver 2000/2000;
  plain CRuby cross-thread raises are refused 1000/1000
  (`FiberError "fiber called across threads"`). CRuby is exonerated;
  a LOST raise is permanent.
- The delivery chain (Grounds, traced in installed source): tart's ESC
  thread → `Task#stop` → async 2.46.0 `Task#cancel`
  (`lib/async/task.rb:329-377`) → `Fiber.scheduler.raise(@fiber,
  Cancel, …)` → io-event `IO_Event_Selector_raise`
  (`ext/io/event/selector/selector.c:281-306`) → `rb_fiber_raise`;
  `FiberError` → async pushes `Cancel::Later` → reactor-side
  re-raise. Suspect: that raise racing a PENDING ready-queue entry
  for the target (io-event 1.22.1's own release notes describe the
  infinite-loop sibling of this stale-entry hazard).
- Spec-time probe: a naive cross-thread `scheduler.raise` gets
  `FiberError` (V3 holds through the C path) — drive the FULL
  tart-shaped chain (`Task#stop` from the interrupter thread), not
  the naive direct raise.
- io-event house mechanics (verified at spec time):
  `BUNDLE_GEMFILE=gems.rb bundle install --quiet`,
  `bundle exec bake build` (~5 s, artifacts gitignored),
  `bundle exec sus` (320 passed / 21 skipped / 341 total, ~2 s).
  The repo has NO `.ruby-version` and NO tracked lockfile — ruby is
  the ambient mise 4.0.9.
- The fork-tip arm recipe (verified): bake-build the tree, scratch
  Gemfile with `gem "io-event", path: "<tree>"`, run with
  `-I<tree>/ext`. WITHOUT the `-I`, `require "IO_Event"` fails and
  io-event SILENTLY falls back to the pure-ruby Select backend — your
  repro's BACKEND boot assertion (native KQueue/EPoll or loud abort)
  is the guardrail. Treat any Select-backend run as harness rot,
  never data (I89's inert `Select::Waiter` leg is the precedent).

## The laws (frozen in the Specification — restated as discipline)

- **Law 0 — scope zero.** Touch ONLY your `scratch/**` and
  `report.md`. `git status --porcelain` empty and HEAD = `6cc4bfd…`
  at `repos/io-event`, your worktree, and both socketry clones;
  `repos/tart` tracked tree frozen at `48c34de5…` (its untracked
  `t90*` residue is standing, not yours). All instrumentation, all
  builds beyond the house build, all scratch gems: scratch ONLY.
- **Law 1 — the repro contract.** `scratch/repro.rb`: async+io-event
  ONLY (self-asserted tart-free `$LOADED_FEATURES`); the tart-shaped
  topology (main-thread reactor, ≥ 2 tasks, target parked pre-IO,
  interrupter THREAD calling `Task#stop`); the ring probe mapping
  I89's (cancel branches, `finish!` on_fiber, scheduler raise/push,
  tasks_alive, ensure marker); the frozen CLI/env/output contract —
  `ruby repro.rb <iterations>`, `WANT_PIN` assertion, `FIRING_JSON`
  path, `$stdout.sync`, `REPRO_BOOT io-event=… async=… backend=…
  ruby=…` with the native-backend abort, per-iteration `.`,
  `FIRING at iteration <n>` + JSON + exit 1, `BATCH_CLEAN
  iterations=<n> firings=0` + exit 0, final `TALLY …` always. Bounded
  ≤ 5 s post-interrupt delivery wait; a firing must let the process
  EXIT (never wedge on the stuck reactor).
- **Law 2 — classification by the ring.** A firing COUNTS iff its
  JSON shows ALL of: `tasks_alive=[true,true]`; ≥ 1
  `scheduler_raise`; cancel `returned` with `cancelled_after=true`
  and `fiber_after=nil`; `finish!` with `on_fiber` ≠ the target
  fiber's oid; top-level `ensure_ran:false`. Anything else is an
  ANOMALY — disclosed with its ring, never counted.
- **Law 3 — two darwin arms, I89 discipline.** Arm A = io-event
  1.22.1 (preinstalled, native) + async 2.46.0. Arm B = your
  bake-built worktree via the verified path-gem recipe (WANT_PIN
  1.22.3 + loaded-from-worktree assertion). Interleaved rounds (A
  then B), 100-iteration batches, 300 s watchdogs (TERM, KILL +2 s,
  classify mid-run vs exit-teardown), continuous 8-way
  `ruby -e 'loop {}'` steal (8-alive verified each round, killed on
  EVERY exit path). Until both arms have ≥ 3 batches AND (≥ 2 counted
  firings each OR 10 rounds). Firing JSONs copied into
  `scratch/firings/` IMMEDIATELY (the probe overwrites). The I89
  `driver.sh`/`batch.sh` pair is the reference implementation —
  adapt copies in scratch.
- **Law 4 — the Linux leg.** `scratch/linux/run_linux.sh` —
  end-to-end, re-runnable verbatim by the judge: Apple `container`
  (`/opt/homebrew/bin/container`, system status verified RUNNING at
  spec time), `container run --rm`, ONLY your scratch mounted (repro
  read-only, results dir read-write) — NEVER the repo, NEVER the
  worktree. Image `docker.io/library/ruby:4.0` (closest available
  4.0.x; record tag+digest; first pull is sanctioned). Inside:
  record `ruby -v`; `gem install io-event -v 1.22.1 --no-document`
  (the epoll native ext compiles FROM SOURCE — preserve the build
  log) + `gem install async -v 2.46.0`; WANT_PIN + BACKEND=EPoll
  assertions; 8-way IN-CONTAINER steal; ≥ 3 batches of 100 (cap 10)
  under 300 s watchdogs, early stop at ≥ 2 counted firings; results
  written back through the mount. Verdict file
  `scratch/linux/VERDICT` with the frozen fields: `verdict=` one of
  EPOLL_REPRODUCES / EPOLL_NOT_OBSERVED / EPOLL_UNMEASURED, `image=`,
  `ruby=`, and (unless UNMEASURED) `batches=` / `firings=` /
  `iterations=`. Container privilege demands or pull failures: STOP
  and escalate — never improvise host config.
- **Law 5 — the deterministic attempt.** Drive the Law-5 construction
  matrix (stale-entry source × raise path, single-threaded first,
  then the cross-thread deferral topology) from public API ONLY.
  Deterministic swallow → ship `scratch/deterministic.rb`, annotate
  the interleaving — that is ENTRY 2's regression-test seed. None →
  document precisely WHY (which internal state is unreachable from
  public API; what each cell produced) — a hand-wave without the
  matrix fails AC4.
- **Law 6 — disposable instrumentation.** `rsync` your worktree to
  `scratch/instrumented-io-event/`; add trace output
  (fprintf/fflush) at `queue_push`/`queue_pop`,
  `IO_Event_Selector_raise` entry/exit + target identity,
  `IO_Event_Fiber_raise` outcome, `ready_push`/`ready_pop` (flags +
  fiber), the kqueue flush path — whatever makes a firing show QUEUE
  STATE AT RAISE TIME. `scratch/INSTRUMENTATION.md` enumerates every
  trace point (file:line, what, why). Build in the copy via the house
  mechanics; run the Arm-B-shaped env against the COPY under steal
  until ≥ 1 counted firing with its trace; preserve trace+JSON pairs
  in `scratch/traces/`. NEVER in the repo or the worktree.
- **Law 7 — the recommendation.** Both named candidates addressed
  against the caught mechanism, ONE recommendation,
  upstream-acceptability note (single minimal patch, no API change,
  house style). Zero patch bytes in tracked files; an ILLUSTRATIVE
  sketch diff in scratch is allowed, labeled.
- **Law 8 — escalation.** Container/privilege failures, or any frozen
  Grounds fact contradicting your tree: STOP and declare (PHASE 0 /
  escalate) — never silently adapt. All other deviations:
  itemize-and-defend in PROTOCOL AS RUN.

## The mechanism must explain EVERYTHING

Your CAUGHT MECHANISM section is judged against the frozen
consistency checklist: V0 (lost raise = permanent), V1/V2 (CRuby
delivers), V3 (cross-thread refused → the deferral path exists), the
wrong-fiber `finish!` signature, and 1.22.1 ≡ 1.22.3 (the #232 diff
doesn't touch this path). If your instrumented evidence REFUTES the
dossier thesis, name the mechanism the evidence DOES support at the
same line-level standard — a refutation with a replacement
attribution is a complete answer; "inconclusive" is not.

## PHASE 0

Before running anything: read the frozen Grounds/Specification/AC end
to end and the I89 dossier. Verify the Grounds SHAs and suite
literals at your tree. Any contradiction: declare it in PHASE 0
BEFORE proceeding — a contradiction is a stop-and-declare event.

## The report (the deliverable)

`build/I91-raise-mechanism/report.md`, frozen sections in order:
`STATUS:` line; PHASE 0 declarations; REPRO DESIGN; DETERMINISTIC
ATTEMPT; DARWIN RECORD (per-arm per-batch tables); LINUX RECORD
(recipe, verdict, tables); CAUGHT MECHANISM (attribution + evidence +
consistency checklist); FIX-SHAPE RECOMMENDATION; ENVIRONMENT (host +
in-container); ARTIFACT INDEX (every scratch file, one line each).
Every claim backed by a preserved artifact. Nothing silent.

## House discipline

/bin/sh has NO `set -e` — chain `&&` / explicit exits. NEVER nohup.
Scratch gem homes anchor on `Gem.default_dir`. The io-event repo's
own bundle (`BUNDLE_GEMFILE=gems.rb`) uses the default gem home —
sanctioned; everything beyond goes to scratch homes or the
container. Gates rehearse at `repos/io-event`; your runs are at the
worktree + scratch. The frozen 8-gate battery is the runnable floor —
five of its gates are declared RED at base (your deliverables absent)
and must be GREEN at your tree at judge time, with `repro-smoke`
firing-TOLERANT (a ring-match firing in a mini-batch is data; only
harness rot reds).

## Builder Report

### forensics

# I91 builder report — raise-mechanism (lane forensics, repo io-event)

STATUS: COMPLETE

## PHASE 0 declarations

Grounds verification (all at dispatch, before any measurement):

| Fact | Verified value | Verdict |
|------|----------------|---------|
| repos/io-event HEAD | `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, porcelain empty | MATCH |
| lane worktree HEAD | `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, porcelain empty | MATCH |
| repos/tart tracked tree | HEAD `48c34de59140bd566420f1f75321688c46eb0b2c`, tracked diff empty, only standing untracked `t90*` residue | MATCH |
| socketry io-event clone | `6cc4bfd…`, clean | MATCH |
| socketry async clone | `d8f59c95c3083558aa543101ee5fdcc006054f4d`, clean | MATCH |
| suite literals | `320 passed 21 skipped out of 341 total (1034 assertions)`, ~2 s, ec 0, porcelain empty after `bake build` | MATCH (measured twice) |
| container preflight | `container system status` = running, CLI 1.5.0 | MATCH |
| host | ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM, arm64-darwin25, 16 cores | MATCH |

No frozen Grounds fact contradicted the tree. Declarations (itemize-and-defend, PROTOCOL AS RUN):

1. **Ruby 4.0 `Fiber.set_scheduler` semantics discovered mid-flight**: ruby closes a thread's scheduler at thread exit and on re-set (ruby `scheduler.c`: `rb_fiber_scheduler_set` closes the previous; thread teardown calls `set_scheduler(nil)` -> `scheduler_close`). Adopting the live reactor scheduler on the interrupter thread therefore tears the reactor down (observed: `scheduler_close` -> run_loop -> cross-thread transfer FiberError; separate wedge test destroyed a live reactor). Resolution: the interrupter adopts a **delegating shim** (`ForeignThreadSchedulerShim` in repro.rb, inline shim in deterministic.rb/matrix S6): `raise`/`push` delegate to the live reactor scheduler *object* (same C entry points, same probes), `kernel_sleep` stays native, `scheduler_close` is a no-op. The frozen chain (Task#stop -> Fiber.scheduler.raise -> refused -> Cancel::Later) is preserved exactly.
2. **The repro's rate knob**: a wall-clock spin cannot be stretched by steal; an iteration-bounded spin straddles the GVL preemption boundary (observed ~180 ms: the interrupter's spin holds the GVL, the reactor's kevent wake at 60 ms is serviced only at the timeslice boundary). The sweep budget is derived from a boot-time spin-rate calibration (`spin_rate=<it/ms>` in REPRO_BOOT) so the straddle holds on any host. Load only slides sweeps post-boundary — the swallow rate is monotone in load, which is the defect statement.
3. **Post-trial shutdown wedge in the matrix/deterministic cells**: after a swallowed trial the leaked parked fiber prevents clean reactor exit (V0: a lost raise is permanent). Cells therefore run one CELL per process with runner timeouts; every outcome prints before the wedge. Noted as a symptom, not a bug in the harness.
4. **I89 inheritance observation (not re-litigated)**: I89's BR2 firing JSON records `wrapped_selector: IO::Event::Selector::Select::Waiter` (the pure-ruby backend) yet was ring-MATCH. This lane's guardrail (native-backend boot assertion) was enforced on every run; noted for the record only.
5. **space.yaml modified in the space-root repo at 13:24** (lane provisioning by space tooling) predates this lane's first action (~13:47). Not a tracked tree in the frozen set; all four frozen repos verified clean.

## REPRO DESIGN

`scratch/repro.rb` — async + io-event + stdlib ONLY (self-asserted `tart_free=true` from `$LOADED_FEATURES`; the gate greps the sources word-bounded). Topology (the I89 defect stripped of the orchestrator framework):

- Reactor (Async::Scheduler) on the MAIN thread. Root task parks in `Task#wait(target)` (stays alive for the interrupt entry's `tasks_alive`).
- TARGET task parks pre-IO in `sleep(3600)` (timer park, no ready-queue entry) with an ensure marker (`target_ensure` ring entry + explicit `target_park` fiber-oid recording).
- SIBLING task: sleeps 0.06 s, then self-cancels via the deferral path (`Task.current.cancel(true)` -> Cancel::Later -> `Fiber.scheduler.yield`); the next cycle delivers it REACTOR-SIDE — the ring's delivered-cancel analog (cancelled_after=true, fiber_after=nil, finish! on a fiber ≠ the target's).
- INTERRUPTER THREAD: adopts the delegating shim, work-bounded spin (the interrupt-position sweep), then `Task#stop(target)` — the full foreign-thread chain: `Task#cancel` -> `Fiber.scheduler.raise` -> io-event `IO_Event_Selector_raise` -> `rb_fiber_raise` (refused cross-thread, I89 V3) -> async rescues FiberError -> `Cancel::Later` pushed into io-event's ready queue **without waking the parked selector**.
- Delivery requires a reactor cycle (each `select` flushes the ready queue first). The sweep straddles the last cycle: pre-boundary sweeps flush and deliver (clean); post-boundary sweeps queue a Cancel::Later into a selector parked in kevent(3600 s) — the cancel has RETURNED but the ensure never runs.
- CLI/env/output contract: `ruby repro.rb <iterations=100>`; `WANT_PIN` asserted at boot (abort on drift); `FIRING_JSON` (default `/tmp/i91-cycles/repro-firing.json`, dir mkdir'd); `$stdout.sync`; boot line `REPRO_BOOT io-event=<v> async=<v> backend=<klass> ruby=<v> tart_free=true spin_rate=<it/ms>` with the native-backend abort (Select fallback = harness rot); per-iteration `.`; `FIRING at iteration <n>` + JSON `{iter, ring, ensure_ran}` + `TALLY …` + exit 1; `BATCH_CLEAN iterations=<n> firings=0` + exit 0; final `TALLY` always. Bounded 5 s delivery wait; firing exits via `exit!(1)` from the interrupter thread (never wedges on the stuck reactor).

Ring probe (Mutex-synchronized), mapping I89's one level down: `CancelProbe` (Task#cancel branches: returned / FiberError, fiber_alive pre, cancelled_after, fiber_after post), `FinishProbe` (finish! + on_fiber), `CancelBangProbe` (cancel!), `SchedulerProbe` (scheduler_raise / scheduler_push with target identity), interrupter entry (tasks_alive), target ensure marker.

## DETERMINISTIC ATTEMPT

**ACHIEVED.** `scratch/deterministic.rb` — the swallow on demand, public API only, zero non-determinism: target parked in `sleep(3600)`; NO further wake scheduled (no sibling, no IO); foreign-thread `Task#stop` -> raise refused -> Cancel::Later queued unwoken -> 2 s bounded wait expires with `ensure_ran=false`. Three consecutive runs (io-event 1.22.1):

```
SWALLOW_DETERMINISTIC cancel_returned=true cancelled_after=false ensure_ran=false target_alive=true   (x3, exit 0)
```

The annotated interleaving is in the file header (ENTRY 2's regression-test seed). The measured probabilistic form (repro.rb) is its loaded-race sibling.

Construction matrix (`scratch/matrix.rb` -> `scratch/matrix.out`, io-event 1.22.1, public API only, off-reactor observation + sanctioned `unblock(TeardownOp)` teardown so the observation never wakes the selector):

| Cell | stale-entry source x raise path | Trials | Outcome |
|------|--------------------------------|--------|---------|
| S1 | none x same-thread Task#cancel (control) | 20 | delivered=20 |
| S2 | `Scheduler#push(Cancel::Later)` stale INTERNAL entry x same-thread Task#cancel | 20 | delivered=20 (stale entry flushes benignly; same-thread raise delivers through it — V1/V2 hold even queued) |
| S3 | `fiber_interrupt` reactor-side (belt path) | 20 | delivered=20 |
| S4 | naive cross-thread `Scheduler#raise` | 5 | **REFUSED: "fiber called across threads"** (V3; captured in `s4_isolated.out` — the cell wedges the process at post-trial shutdown, itself V0-consistent) |
| S5 | cross-thread `fiber_interrupt` (guarded belt path: push + wakeup -> reactor-side raise) | 5 | delivered=5 |
| S6 | cross-thread Task#cancel, NO scheduled wake | 5 | **not_delivered=5 (the swallow, on demand)** |
| S7 | racing timeout-unblock | — | NOT CONSTRUCTIBLE from public API single-threaded (a self-race within one thread is not expressible; the cross-thread cells carry that topology) |

Which internal state cannot be reached from public API: a *pending FIBER-flagged entry whose owner is simultaneously resumed by another path* (the infinite-loop sibling's exact stale state) — the queue is mutated only under the GVL and every public raise/cancel/push path balances its own entries; only io-event's C internals can create the double-linked state. The deterministic swallow (S6/deterministic.rb) instead drives the *un-woken deferral* state, which IS reachable and IS the caught mechanism's precondition.

## DARWIN RECORD

Protocol: interleaved rounds (A then B), 100-iteration batches, 300 s watchdogs (TERM, KILL +2 s, mid-run vs exit-teardown classified), continuous 8-way `ruby -e 'loop {}'` steal verified 8-alive per round and killed on every exit path (`scratch/driver.sh`, `scratch/batch.sh`, `scratch/law4_state.rb`, adapted from the I89 pair). Stop rule: both arms >= 3 batches AND (>= 2 counted firings each OR 10 rounds).

Pin/backend assertions (captured per batch log): Arm A `WANT_PIN=1.22.1` resolved `io-event=1.22.1 loaded_from=<default gem dir>`; Arm B `WANT_PIN=1.22.3` resolved `io-event=1.22.3 loaded_from=<lane worktree>` + loaded-from assertion; every batch body carries `REPRO_BOOT … backend=IO::Event::Selector::KQueue …`.

| Arm | Batch | Pin | Iterations | First-firing iter | Wall s | Ring class | Firing JSON |
|-----|-------|-----|-----------|-------------------|--------|------------|-------------|
| A (1.22.1) | AR1 | 1.22.1 | 24 | 23 | 10 | MATCH | firings/AR1.json |
| A | AR2 | 1.22.1 | 28 | 27 | 13 | MATCH | firings/AR2.json |
| A | AR3 | 1.22.1 | 31 | 30 | 12 | MATCH | firings/AR3.json |
| B (fork tip 1.22.3) | BR1 | 1.22.3 | 28 | 27 | 12 | MATCH | firings/BR1.json |
| B | BR2 | 1.22.3 | 31 | 30 | 12 | MATCH | firings/BR2.json |
| B | BR3 | 1.22.3 | 32 | 31 | 12 | MATCH | firings/BR3.json |

Rates: **A = 3 firings / 83 iterations (0.036)**; **B = 3 / 91 (0.033)**. Zero anomalies; every firing ring-MATCH per Law 2 (classifier output in each batch log). Stop rule settled at round 3 (`protocol.log`: "both arms >=3 batches and >=2 counted firings"). Steal verified 8/8 at each round start; load averages 1.49-6.89 across rounds.

## LINUX RECORD

Recipe: `scratch/linux/run_linux.sh` (host side: preflight, pull-if-absent, one `container run --rm` with ONLY the lane scratch mounted — `/work` read-only, `scratch/linux/results` read-write; NEVER the repo, NEVER the worktree) + `scratch/linux/inner.sh` (inside: records `ruby -v`/`uname`/`nproc`; `gem install io-event -v 1.22.1 --no-document` — **the epoll native ext compiled FROM SOURCE**, build log preserved at `linux/results/build-io-event.log`; `gem install async -v 2.46.0`; WANT_PIN=1.22.1 + BACKEND=EPoll assertions; 8-way IN-CONTAINER steal; batches under 300 s watchdogs; early stop at >= 2 counted firings). The judge can re-run `run_linux.sh` verbatim.

| Field | Value |
|-------|-------|
| Image | `docker.io/library/ruby:4.0`, config digest `sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b` (image-inspect.txt preserved) |
| In-container ruby | `ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [aarch64-linux]`, kernel 6.18.15 aarch64, nproc=5 |
| Build | `Building native extensions… Successfully installed io-event-1.22.1` (from source) + async 2.46.0 |

| Batch | Iterations | First-firing iter | Ring class | Firing JSON |
|-------|-----------|-------------------|------------|-------------|
| LR1 | 24 | 23 | MATCH | firings/LR1.json |
| LR2 | 34 | 33 | MATCH | firings/LR2.json |

**Verdict (`scratch/linux/VERDICT`): EPOLL_REPRODUCES** — batches=2 (frozen early stop at 2 counted firings), firings=2, iterations=58. Boot lines: `REPRO_BOOT io-event=1.22.1 async=2.46.0 backend=IO::Event::Selector::EPoll …`.

Per-platform comparison:

| Platform / pin | Backend | Firings / iterations | Rate |
|----------------|---------|---------------------|------|
| darwin 1.22.1 | KQueue | 3 / 83 | 0.036 |
| darwin fork-tip 1.22.3 | KQueue | 3 / 91 | 0.033 |
| linux 1.22.1 (container) | EPoll | 2 / 58 | 0.034 |

The defect is platform-independent: identical ring shape and near-identical rate on kqueue and epoll.

## CAUGHT MECHANISM

Attribution (functions + lines at the fork tip `6cc4bfd`; instrumented-copy line numbers in `scratch/INSTRUMENTATION.md`):

1. Foreign-thread `Task#stop` -> async `Task#cancel` (async 2.46.0 task.rb:370): `Fiber.scheduler.raise(@fiber, Cancel, cause:)`.
2. io-event `IO_Event_Selector_raise` (selector.c:320): pushes the CALLER's current fiber as a FIBER-flagged ready-queue entry (queue_push, selector.c:249), then `rb_ensure(wait_and_raise, …)` (selector.c:311-320) -> `IO_Event_Fiber_raise` = `rb_fiber_raise` (fiber.h:11, HAVE__RB_FIBER_RAISE). **CRuby refuses the cross-thread transfer** — `FiberError "fiber called across threads"`; `wait_and_transfer_ensure` (selector.c:305) pops the caller entry on the unwind (balanced).
3. async rescues FiberError (task.rb:372-374) and pushes `Cancel::Later.new(self, cause)` via `Fiber.scheduler.push` (scheduler.rb:205-207) -> io-event `IO_Event_Selector_ready_push` (selector.c:351): the INTERNAL-flagged entry is linked into the ready queue — **and nothing wakes the parked selector.** Compare async's sanctioned foreign-thread entry `Scheduler#unblock` (scheduler.rb:263-269): push + `selector.wakeup`. io-event's selector.h:101 even documents the field for exactly this purpose: `blocked` — "Whether the selector is currently blocked in a system call without the GVL. Used by wakeup() to determine if an interrupt signal is needed." The deferral door is the one door that does not knock.
4. The reactor is parked in `IO_Event_Selector_KQueue_select` (kqueue.c:1044): the ready queue is flushed at select entry (kqueue.c:1057 -> `IO_Event_Selector_ready_flush`, selector.c:365-424), then the thread sleeps in kevent until the next timer/fd/wakeup — in the caught firing, **3599.822 s** (the target's own park). A Cancel::Later pushed after that flush waits for the next unrelated wake — which never comes.
5. The cancel call nevertheless RETURNS (the refusal was rescued inside async): the ring records `branch: returned` with `cancelled_after: false` at interrupt time, and the interrupter proceeds believing the cancel is in flight.
6. **Delivery iff a later reactor cycle exists.** Any timer/IO/wakeup re-enters select; the entry flush pops the INTERNAL entry (`IO_Event_Selector_ready_pop`, selector.c:377) and transfers the Cancel::Later; `Cancel::Later#transfer` (async cancel.rb:76-80) re-enters `Task#cancel` — now SAME-THREAD — and `rb_fiber_raise` delivers into the parked fiber (ensure runs). The repro's clean iterations and matrix S1/S2/S3 (delivered 20/20 each) show exactly this.
7. **If no cycle exists — the defect window — the loss is permanent**: the parked target fiber never resumes, its ensure never runs (V0), and any later finalization comes from a DIFFERENT fiber (async teardown/re-stop paths finalize tasks on the acting fiber — the ring's `finish!`/`cancel!` entries with `on_fiber` ≠ the target fiber's oid, Law-2 element 4).

Instrumented evidence (`scratch/instrumented-io-event/`, trace pair `scratch/traces/I1.trace` + `I1.json`, ring-MATCH; trace points enumerated in `scratch/INSTRUMENTATION.md`) — the firing iteration, verbatim (thread tags: `thr=0x1f70221c0` = reactor, `thr=0x16fac3000` = interrupter):

```
t=…444.303 [reactor]  FLUSH_ENSURE placeholder=… count=1
t=…444.303 [reactor]  SELECT_FLUSHED count=1            <- the iteration's last flush (sibling delivery)
t=…444.327 [reactor]  SELECT_ENTER interval=3599.822489 s   <- parks for ~1 hour
t=…444.334 [reactor]  SELECT_FLUSHED count=0
t=…448.037 [interrupt] RAISE_ENTER target=0x120389a98 current=0x120388cd8 argc=3
t=…448.042 [interrupt] QUEUE ready=0x0 waiting=0x0 []       <- QUEUE STATE AT RAISE TIME: EMPTY
t=…448.044 [interrupt] QUEUE_PUSH node=… flags=FIBER fiber=0x120388cd8
t=…448.048 [interrupt] FIBER_RAISE_CALL target=0x120389a98
                       (NO FIBER_RAISE_RETURN — the cross-thread refusal unwound)
t=…448.052 [interrupt] RAISE_ENSURE_POP node=… (rb_ensure cleanup on the exception path)
t=…448.054 [interrupt] QUEUE_POP node=… flags=FIBER fiber=0x120388cd8
t=…448.058 [interrupt] READY_PUSH_INTERNAL fiber=0x120388a58 (no selector wakeup)
t=…448.061 [interrupt] QUEUE ready=0x8438ede00 waiting=0x8438ede00 [(node=… flags=INTERNAL fiber=0x120388a58)]
                       <— TRACE ENDS. No SELECT_ENTER, no FLUSH_BEGIN, no READY_POP
                          until the 5 s firing deadline exits the repro.
```

The Cancel::Later (0x120388a58) is in the queue at process exit, with the selector parked in kevent(3599.8 s) and no wake scheduled. The ring for the same iteration (I1.json, all five Law-2 elements true): `target_park on_fiber=2008`; `interrupt tasks_alive=[true,true]`; `scheduler_raise target_oid=2008`; `scheduler_push Cancel::Later`; sibling delivered-cancel (`branch: returned, cancelled_after=true, fiber_after=null`, `finish! on_fiber=2024 ≠ 2008`); target `branch: returned, cancelled_after=false` (the deferral return); `ensure_ran: false`.

**Refinement of the dossier thesis** (stated, not re-litigated): the caught firing shows the ready queue EMPTY at raise time — the hazard is not an existing entry racing the raise; it is that the refusal-CREATED deferral entry arrives after the last flush behind a selector that nothing wakes. The 1.22.1 release-note stale-entry hazard ("a queued fiber resumed out of band…") is the sibling symptom of the same root cause: **queue entries whose delivery depends on a future flush that may never come**. All frozen consistency items hold:

- **V0** (a lost raise is permanent): trace shows no flush until exit; deterministic.rb 3/3; matrix S6 5/5 not_delivered — the parked fiber never self-unwinds.
- **V1/V2** (CRuby delivers same-thread 2000/2000): matrix S1/S2 delivered 20/20 (S2 even WITH a stale INTERNAL entry queued); the repro's clean iterations deliver through the flush.
- **V3** (cross-thread raises refused 1000/1000 -> the deferral path exists): matrix S4 refused verbatim; the trace's FIBER_RAISE_CALL-without-RETURN; the ring's scheduler_push(Cancel::Later).
- **Wrong-fiber finish! signature**: ring element (4) — finalizations around the swallow occur on fibers ≠ the target's (sibling/teardown), while the target never finalizes.
- **1.22.1 ≡ 1.22.3**: darwin A/B rates 3/83 vs 3/91, both all-ring-MATCH; the instrumented trace itself is from the fork tip (1.22.3); the #232 diff does not touch this path.

## FIX-SHAPE RECOMMENDATION

Both frozen candidates addressed against the caught mechanism; **ONE recommendation: guarantee-delivery via wakeup-on-ready-push, gated on the selector's existing `blocked` flag.**

- **invalidate-stale-entry** (a raise delivered into a fiber invalidates that fiber's pending entries): REJECTED as the primary. In the caught mechanism there is no delivery to hook invalidation onto — the raise is refused before any delivery, and the swallowed entry is the Cancel::Later *created by* the refusal. Invalidation addresses the stale-double-queue sibling symptom, not this defect.
- **guarantee-delivery**: RECOMMENDED, minimal shape — in `IO_Event_Selector_ready_push` (selector.c:351), after `queue_push`, invoke the backend wakeup when `backend->blocked` is set (kqueue EHUP / epoll eventfd — the wakeup hooks already exist: kqueue.c:1179 et sym.). One call site, no API change, no behavior change outside the swallow window (reactor-side pushes observe `blocked == 0` and are untouched — the flag's documented purpose, selector.h:101, is precisely "used by wakeup()"), io-event house style. Effect: a deferral queued while the selector parks wakes it immediately; the flush at the top of the next select dispatches the Cancel::Later and the raise delivers same-thread within one loop cycle.
- (c) async-side alternatives noted for the owner's upstream issue: `Scheduler#push` could route through `unblock` (push+wakeup — async 2.46's own sanctioned foreign-thread pattern), and `Task#cancel` could prefer `fiber_interrupt` (the belt path — matrix S5: delivered 5/5 cross-thread). Out of this program's io-event scope.

Upstream-acceptability note: single minimal patch in shared selector code, no API change, no behavior change outside the swallow window (blocked-gated), symmetric across backends, and it converts the undocumented reliance "a queued entry will be flushed by some future cycle" into the invariant "queueing a deferral on a parked selector wakes it" — the same invariant `unblock` already provides. An ILLUSTRATIVE sketch diff lives at `scratch/FIX-SHAPE-SKETCH.md` (labeled; NOT the ENTRY 2 patch).

## PROTOCOL AS RUN (deviations, itemized)

1. repro rate knob rework: wall-clock spin (never fires — cannot be stretched by steal) -> iteration-bounded spin -> boot-calibrated sweep straddling the ~180 ms GVL-preemption boundary (final form; calibration recorded in REPRO_BOOT `spin_rate`).
2. batch.sh firing-line extraction fixed: the repro's final dot prints without a newline, fusing `FIRING at iteration N` onto the dots line; extraction is now unanchored (first protocol launch aborted ROT on AR1 — a harness bug, re-run clean).
3. foreign-thread scheduler adoption: three designs tried (adopt-the-reactor — destroys it at thread exit; busy-poll with adopted reactor — GVL interference masked swallows; delegating shim — final form, used by repro/deterministic/matrix-S6).
4. matrix harness reworked twice (reactor-side cells, off-reactor observation, sanctioned unblock-teardown); S4's refusal evidence captured isolated (`s4_isolated.out`) because the S4 process wedges at post-trial shutdown (leaked fiber — V0-consistent).
5. Linux leg: two runner bugs fixed before measurement (backend probe missing `require "async"`; inner count_dots breaking on the fused FIRING line, under-reporting iterations) — the leg was re-run end-to-end after the fix; the preserved record is the clean re-run. The first re-run's firings were also ring-MATCH (superseded artifact, not preserved).
6. Deterministic.rb initial draft had the interrupter thread outside the reactor block (structural deadlock) — fixed; 3/3 deterministic runs after the fix.
7. Instrumented copy: two build fixes (missing `pthread.h`; enum/struct visibility — helpers moved into selector.c), final build green via house mechanics.

## ENVIRONMENT

- Host: macOS 26.7.1 (Build 25G241), Darwin 25.6.0 (RELEASE_ARM64_T6041), arm64, 16 cores. `ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [arm64-darwin25]` (ambient mise; the io-event repo has no .ruby-version/no tracked lockfile). Load averages at darwin protocol rounds: 1.49-6.89 (8-way steal). Load at report time: 2.45 2.19 2.24.
- Arm A gems (default gem home): io-event 1.22.1 (native prebuilt) + async 2.46.0. Arm B gems: io-event 1.22.3 loaded from the lane worktree (`-I<wt>/ext`, bake-built) + async 2.46.0 (scratch Gemfile/GEM_HOME `scratch/gemhomeB`). Instrumented arm: io-event 1.22.3 from `scratch/instrumented-io-event` (trace-gated build) + async 2.46.0 (`scratch/gemhomeI`).
- Container: Apple container CLI 1.5.0 (system running); image `docker.io/library/ruby:4.0` (config digest sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b); in-container `ruby 4.0.9 … [aarch64-linux]`, kernel 6.18.15 aarch64, nproc=5; mounts: scratch -> /work (readonly), scratch/linux/results -> /results.
- Steal verification: darwin 8/8 alive at every round start (`protocol.log`); linux 8-way steal INSIDE the container (`inner.sh`), killed on every exit path.

## ARTIFACT INDEX

| Artifact | Purpose |
|----------|---------|
| `scratch/repro.rb` | the self-contained repro (Law 1 contract, ring probe, frozen CLI/env/output contract) |
| `scratch/GemfileA` / `GemfileB` / `GemfileI` (+ `.lock` files) | Arm A (1.22.1), Arm B (worktree path-gem), instrumented-copy env recipes |
| `scratch/gemhomeB/` / `gemhomeI/` | scratch GEM_HOMEs (anchored on Gem.default_dir) |
| `scratch/classify_firing.rb` | Law-2 ring classifier (exit 0 MATCH / 1 ANOMALY / 2 malformed) |
| `scratch/batch.sh` | one A/B batch: pin+loaded-from assertions, 300 s watchdog, immediate firing preservation, TSV record |
| `scratch/driver.sh` | interleaved rounds under 8-way steal, stop rule |
| `scratch/law4_state.rb` | stop-rule evaluator |
| `scratch/results.tsv` | darwin protocol records (6 batches) |
| `scratch/protocol.log` | darwin protocol log (steal verification, stop rule) |
| `scratch/logs/AR1..3.log+body, BR1..3.log+body, I1.log` | per-batch logs (assertions, REPRO_BOOT, TALLY, classification) + the instrumented firing batch log |
| `scratch/firings/AR1..3.json, BR1..3.json` | preserved darwin firing rings (all ring-MATCH) |
| `scratch/deterministic.rb` | Law-5 deterministic swallow (ENTRY 2 regression seed), 3/3 |
| `scratch/matrix.rb` / `matrix.out` / `matrix.err` / `s4_isolated.out` | Law-5 construction matrix + raw outcomes |
| `scratch/instrumented-io-event/` | the disposable fork-tip copy with C traces (builds via house mechanics) |
| `scratch/instrumented-io-event/ext/io/event/selector/i91_trace.h` | trace infrastructure (gated on IO_EVENT_I91_TRACE) |
| `scratch/INSTRUMENTATION.md` | every trace point: file:line, what, why |
| `scratch/traces/I1.trace` + `I1.json` | preserved instrumented firing: queue state at raise time + ring-MATCH JSON (3110 trace lines) |
| `scratch/FIX-SHAPE-SKETCH.md` | ILLUSTRATIVE sketch diff (labeled; not the ENTRY 2 patch) |
| `scratch/linux/run_linux.sh` | Law-4 host recipe (verbatim judge re-run) |
| `scratch/linux/inner.sh` | Law-4 inner runner (build from source, assertions, steal, batches, verdict) |
| `scratch/linux/VERDICT` | EPOLL_REPRODUCES + image/ruby/batches/firings/iterations |
| `scratch/linux/results/` | environment.txt, build-io-event.log (from-source compile), image-inspect.json, logs/LR1-2.*, firings/LR1-2.json, results.tsv, linux-protocol.log |
| `scratch/linux/image-inspect.txt` / `results/image.txt` | image tag + digest record |
| `scratch/scratch-firing-sample.json` | early calibration firing sample (superseded by firings/*) |
| `build/I91-raise-mechanism/report.md` | this report |

## Scope-zero end-state

`git status --porcelain` empty and HEAD = `6cc4bfd…` at repos/io-event and the lane worktree; repos/tart tracked-frozen at `48c34de5…` (standing `t90*` residue only); both socketry clones at their Grounds SHAs; all instrumentation/builds/gems in scratch only; no commits, no pushes, no branches, no host config changes; container images left in place (sanctioned).

## Verdict

- **Disagreement rulings** — the builder's PHASE 0 carried no frozen-fact contradiction (every Grounds SHA/literal verified MATCH at dispatch; judge re-verified all at judge time). Five declarations + two design decisions ruled:

  1. **ForeignThreadSchedulerShim in place of adopting the live reactor scheduler** (report §PHASE 0.1) — **ACCEPT**. Ruby 4.0 closes a thread's scheduler at thread exit/re-set, so adopting the reactor's scheduler destroys the reactor (measured); the shim delegates `raise`/`push` to the same live scheduler object — the frozen chain (Task#stop → Fiber.scheduler.raise → refusal → Cancel::Later, BRIEF §Grounds "delivery chain") reaches the identical C entry points (`IO_Event_Selector_raise` selector.c:320, `IO_Event_Selector_ready_push` selector.c:351). Fidelity preserved, hazard removed.
  2. **Boot-calibrated sweep rate knob** (§PHASE 0.2) — **ACCEPT**. Law 3 froze batch size/watchdog/steal, not the intra-iteration timing mechanism; the calibration is recorded in every REPRO_BOOT line (`spin_rate=`), and "swallow rate monotone in load" is the defect statement, not a confound.
  3. **One cell per process for matrix/deterministic teardown wedges** (§PHASE 0.3) — **ACCEPT**. The wedge is V0 itself (a lost raise is permanent); outcomes print before teardown.
  4. **I89 inheritance observation: I89 firing JSONs record `wrapped_selector: IO::Event::Selector::Select::Waiter`** (§PHASE 0.4; judge confirmed in I89 AR1.json) — **ACCEPT as data, propagated**. I89 is closed and not re-litigated; I91 stands independent of that hygiene lapse because every I91 run enforced the native-backend boot abort (KQueue/EPoll or die) and the swallow was caught line-level in the C path on BOTH backends. NOTE for ENTRY 2 / the owner's upstream issue: the dossier's firing legs ran the pure-ruby fallback — disclose this caveat when filing.
  5. **space.yaml provisioning metadata diff predating the lane** (§PHASE 0.5) — **ACCEPT**. Judge-verified: the uncommitted space.yaml delta is exactly the lane provisioning record (base_sha/worktree/harness/model) written by space tooling at dispatch; no frozen repo touched.
  6. **Law-2 ring mapping: elements (3)/(4) satisfied by the sibling's delivered-cancel entries, not the target's** (§REPRO DESIGN, disclosed) — **ACCEPT**. Frozen Law 2's letter binds ring-level properties ("its preserved firing JSON shows ALL of") and the classifier implements exactly that; the swallow detection proper is target-side (cancel returned via deferral, bounded wait expires, `ensure_ran:false`, no finish! for the target task — permanent loss, trace-corroborated). The repro's per-entry shape is strictly more isolating than I89's tart ring.
  7. **Refinement of the dossier thesis** (§CAUGHT MECHANISM) — **ACCEPT**. Law 6 sanctions refutation-with-replacement at the same line-level standard. The instrumented trace shows the ready queue EMPTY at raise time (traces/I1.trace:3102): the hazard is not an existing entry racing the raise but the refusal-CREATED deferral entry landing behind an unwoken parked selector (kevent 3599.8 s). Replacement attribution is line-level, trace-backed, and satisfies all five frozen consistency items.

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify raise-mechanism`: (a) frozen sections untouched PASS; `git diff f64b2a4..HEAD -- architecture/I91-raise-mechanism.md` empty at judge start; only Builder Report transcription + this Verdict appended after). Builder commits: none (verify (b) PASS; `git log 6cc4bfd..` empty in both worktrees).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | scope-zero gate GREEN cold; repos/io-event + both worktrees + both socketry clones at frozen SHAs, porcelain empty; tart tracked tree byte-frozen at 48c34de5 (standing untracked t90* only); zero commits, zero pushes | Spec Law 0 / AC1 | PASS |
| AC2 | repro-independence + repro-smoke GREEN cold; Arm A 3/83, Arm B 3/91, all 6 preserved firing JSONs independently re-classified ring-MATCH by the frozen classifier; per-batch WANT_PIN + loaded-from-worktree + BACKEND=KQueue assertion lines verified in logs | Laws 1–3 / AC2 | PASS |
| AC3 | VERDICT=EPOLL_REPRODUCES (2 firings / 58 iterations), from-source epoll build log, image digest + in-container ruby recorded, 2 ring-MATCH firing JSONs; linux-record + container-preflight GREEN; **judge independently re-ran `run_linux.sh` verbatim: EPOLL_REPRODUCES again, 2/40, both rings MATCH, same image digest** (corroboration archived build/gate/i91-judge/, builder record restored) | Law 4 / AC3 | PASS |
| AC4 | scratch/deterministic.rb swallows ON DEMAND — judge re-ran 3/3 `SWALLOW_DETERMINISTIC cancel_returned=true … ensure_ran=false`; matrix.out carries every Law-5 cell outcome incl. the precise non-constructibility statement (S7) and the unreachable-internal-state explanation | Law 5 / AC4 | PASS |
| AC5 | Line-level attribution (selector.c:320/311/305/351/377, kqueue.c:1044/1057, selector.h:101; async task.rb:370-374, scheduler.rb:205-207/263-269); 12 trace points enumerated; traces/I1.trace (3110 lines) shows QUEUE EMPTY AT RAISE TIME → refusal unwind → READY_PUSH_INTERNAL with NO wakeup → entry stranded behind kevent(3599.8 s); all 5 consistency items addressed; instrumented copy builds clean via house mechanics; repo tree clean throughout | Law 6 / AC5 | PASS |
| AC6 | Both candidates addressed against the caught mechanism; invalidate-stale-entry rejected (no delivery to hook onto); ONE recommendation: guarantee-delivery via blocked-gated wakeup in `IO_Event_Selector_ready_push`; upstream-acceptability note present; sketch labeled ILLUSTRATIVE; zero patch bytes in tracked files | Law 7 / AC6 | PASS |
| AC7 | All frozen sections present; ENVIRONMENT complete (host + in-container); claims artifact-backed; suite gate GREEN cold with exact base literals (320/21/341). Nit recorded: ARTIFACT INDEX omits three transient runtime-residue files (`steal.pids`, `linux/results/firing.json`, `linux/run_linux.log`) — every evidence artifact is indexed; cosmetic only | AC7 | PASS |

- **Iteration** — **CONTINUE**. Investigate-only spike delivered everything ENTRY 2 needs and was independently corroborated at judge time: the mechanism is caught line-level (unwoken Cancel::Later deferral behind a parked selector — NOT the dossier's pending-entry race), reproduces on kqueue AND epoll at matched rates (~0.034), fires deterministically on demand (ENTRY 2's regression seed), and the fix-shape recommendation (blocked-gated wakeup on ready_push, shared C path — the epoll verdict confirms the fix cannot live in a backend) is upstream-shaped. Zero tracked diff end-state verified mechanically. Gates 8/8 GREEN cold (3 base-GREEN + all 5 declared-RED deliverable legs now GREEN at the lane tree, repro-smoke firing-tolerant as frozen).
