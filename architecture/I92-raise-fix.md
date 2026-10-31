# I92: raise-fix

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I92 grounds — raise-fix (io-event-raise-patch plan ENTRY 2)

## Why (owner directive, cited not restated)

Committed plan `notes/plan-20261030T181034Z-io-event-raise-patch.md`,
ENTRY 2 of 2 (THE LAST ENTRY) — the upstream-ready fix on repo
**io-event** (fork `jetpks/io-event` at `repos/io-event`). ONE lane
`core`: minimal patch per the caught mechanism, sus regression test
(RED on unpatched / GREEN on patched), dual-platform frozen-protocol
verification with a live unpatched control arm, and a PR body the
owner can file. Lands on the fork's integration branch
`project/io-event-raise-patch`; the owner pushes and opens the PR to
`socketry/io-event` — nothing in this iteration touches upstream.

## The caught mechanism (ENTRY 1, judged CONTINUE — verdict `b1b727d`)

From `architecture/I91-raise-mechanism.md` (Laws + Builder Report +
Verdict) and `build/I91-raise-mechanism/report.md`; instrumented proof
`build/I91-raise-mechanism/scratch/traces/I1.trace` + `I1.json`:

The swallow is **NOT** the dossier's pending-entry race — the ready
queue is EMPTY at raise time. It is the **unwoken deferral**:
foreign-thread `Task#stop` → async 2.46.0 `Task#cancel`
(`task.rb:370`) → `Fiber.scheduler.raise` → io-event
`IO_Event_Selector_raise` (`ext/io/event/selector/selector.c:320`) →
`rb_fiber_raise` REFUSED cross-thread (I89 V3) → async rescues
`FiberError` (`task.rb:372-374`) → `Cancel::Later` via
`Scheduler#push` → io-event `IO_Event_Selector_ready_push`
(`selector.c:323`) links the INTERNAL entry **without waking the
parked selector** (contrast async's sanctioned `unblock` =
push+wakeup, `scheduler.rb:263-269`) → the reactor sleeps in
`kevent(3599.8 s)` (kqueue.c:1044; the flush at select entry,
kqueue.c:1057 → selector.c:365-424, already ran) → the cancel
RETURNED but the target's ensure NEVER runs — permanent loss (V0).
The `blocked` flag exists for exactly this
(`selector.h:99-101`: "Whether the selector is currently blocked in a
system call without the GVL. Used by wakeup() to determine if an
interrupt signal is needed"); every C backend implements `wakeup`
(kqueue.c:1106, epoll.c:1128, uring.c:1896) and each re-checks
`blocked` internally (kqueue.c:1110, epoll.c:1132, uring.c:1902).

**Fix-shape (ENTRY 1's recommendation, `scratch/FIX-SHAPE-SKETCH.md`,
ILLUSTRATIVE):** guarantee-delivery via blocked-gated wakeup in
`IO_Event_Selector_ready_push` — one call site, shared C path.
invalidate-stale-entry REJECTED against the caught mechanism (no
delivery to hook onto; the swallowed entry is refusal-CREATED). The
epoll reproduction (EPOLL_REPRODUCES, 2/58; judge re-ran
`run_linux.sh` verbatim: again 2/40, both rings MATCH, same image
digest) rules out a backend-local fix. DETERMINISM ACHIEVED:
`build/I91-raise-mechanism/scratch/deterministic.rb` swallows ON
DEMAND (judge re-ran 3/3) — this iteration's regression seed and
verification leg.

## The pure-ruby Select backend carries the same hazard (spec-time source read)

`lib/io/event/selector/select.rb`: `push` (:105-108) enqueues to
`@ready` and never wakes; `select` parks in `::IO.select` with
`@blocked = true` (:379-384); `wakeup` (:38-47) signals `@interrupt`
when `@blocked`. Same mechanism, pure ruby — and it is the only
backend on Windows CI (`.github/workflows/test.yaml` matrix includes
`windows-latest`; JRuby/TruffleRuby cells likewise run no native ext).
**I91 verdict ruling #4 (ACCEPT, propagated):** I89's firing JSONs
record `wrapped_selector: Select::Waiter` — the dossier's firing legs
carry that caveat, and the owner's upstream issue must disclose it.
A C-only fix would leave the backend the firings were recorded on
unfixed. The spec therefore freezes ONE fix shape covering BOTH: the
shared C path AND the symmetric one-line `Select#push` wakeup — the
same mechanism, not a drive-by (the plan's adversarial-review
checkpoint at judge applies if contested). A house precedent for
native-only test scoping exists (`test/io/event/selector/queue.rb:356`
`unless klass == IO::Event::Selector::Select`) but is NOT used — the
regression test runs on every backend.

## Spec-time probe record (measured fresh this session, 2026-10-30)

1. **io-event house mechanics re-verified at `repos/io-event` @
   `6cc4bfd`** (clean): `BUNDLE_GEMFILE=gems.rb bundle install --quiet`
   && `bundle exec bake build` && `bundle exec sus` → **320 passed /
   21 skipped / 341 total (1034 assertions)**, ec=0, porcelain clean
   after build (artifacts gitignored).
2. **The frozen fix + test were applied to a disposable copy**
   (`/tmp/t92probe.*`, rsync of canon, NEVER the repo) and measured
   BOTH ways:
   - Test added (the frozen shape, Law 2), fix ABSENT: `sus
     test/io/event/selector.rb` → the new test FAILS on all 3 darwin
     instantiations (KQueue, Select, Debug) at `5.002 s` vs the
     `< 1` bound — deterministic RED, ~16 s wall.
   - Fix applied (C: `if (backend->blocked) rb_funcall(backend->self,
     id_wakeup, 0);` after `queue_push` in `ready_push`, `static ID
     id_wakeup` + intern in `Init_IO_Event_Selector`; Ruby:
     `Select#push` calls `wakeup` after enqueue): full suite **323
     passed / 21 skipped / 344 total (1040 assertions)** — growth
     EXACTLY +3 runs / +6 assertions (the new test's 2 assertions ×
     the 3 darwin instantiations: `IO::Event::Selector.constants` on
     darwin = `[:KQueue, :Select]`, probed this session, + the
     `Debug::Selector` describe at test/io/event/selector.rb:1069).
   - I91's `deterministic.rb` against the patched copy → **DELIVERED**;
     against canon → **SWALLOW_DETERMINISTIC** (exit 0). The cure and
     the control both measured.
3. **Why the test is deterministic (GVL argument, spec-verified):**
   the pushing thread's C `push` needs the GVL; the selecting thread
   releases the GVL only inside `IO_Event_Selector_blocking_operation`
   AFTER setting `blocked = 1` (selector.c:37-60). So the push lands
   either entirely before `select` entry (the entry flush at
   kqueue.c:1057 pops it → prompt return) or while `blocked == 1`
   (patch wakes). The `sleep(0.001) until main.status == "sleep"`
   poll (house pattern, test/io/event/selector/interruptable.rb:57)
   lands the push in the blocked window with a 5 s margin. No other
   wake source exists in the test.
4. **The wakeup returns promptly but does NOT flush in-call**
   (source read, kqueue.c:1045-1104): the interrupt event makes the
   blocking kevent return, `select` returns; the queued entry is
   dispatched by the flush at the NEXT `select` entry. The frozen
   test therefore does `selector.select(0)` after the duration
   assertion to flush, then asserts the pushed fiber ran.
5. **Pipeline exit-code trap (measured):** `deterministic.rb` exits
   0 on SWALLOW, 1 on DELIVERED; `ruby … 2>&1 | tail` reports tail's
   ec. Gates and the lane MUST redirect to log files and assert on
   the output lines, never a piped `$?`.
6. Container: `/opt/homebrew/bin/container` CLI 1.5.0, system status
   RUNNING (I91: image `docker.io/library/ruby:4.0` config digest
   `sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b`,
   in-container ruby 4.0.9 aarch64-linux, nproc=5 — pulled already).
7. Host: 16 cores, 128 GB, macOS 26.7.1 (arm64-darwin25); ruby 4.0.9
   (2026-10-23 revision 3e93b23afc) +PRISM (ambient mise — the
   io-event repo has NO `.ruby-version`, NO tracked lockfile;
   `BUNDLE_GEMFILE=gems.rb` on every bundler invocation).

## Repo states frozen for the gates (measured this session)

- `repos/io-event` @ `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`
  (fork main = upstream main, clean). Suite literals: **320 / 21 /
  341 (1034)**. Provision the lane with `--base 6cc4bfd`; the lane's
  landing branch is `project/io-event-raise-patch` (created at
  integrate time; no pushes — the owner pushes).
- `repos/tart` @ `48c34de59140bd566420f1f75321688c46eb0b2c` — ZERO
  tart bytes this program; untracked `t90*` residue tolerated by name.
- Socketry reference clones, READ-ONLY:
  `~/architect/src/github.com/socketry/io-event` @ `6cc4bfd…`,
  `…/async` @ `d8f59c95c3083558aa543101ee5fdcc006054f4d`.
- Default gem home holds io-event 1.22.1 + 1.22.3 + async 2.46.0
  (native exts built). Scratch gem homes anchor on `Gem.default_dir`.
- NOTE (housekeeping observed at spec time): the I91 lane worktree
  `build/I91-raise-mechanism-forensics/wt` and branch
  `lane/I91-raise-mechanism-forensics` are still REGISTERED in
  repos/io-event (the I91 verdict recorded teardown; the records
  persist). Harmless to I92 — I92's lane gets its own worktree/branch.

## The carried evidence assets (READ-ONLY sources; copies go to lane scratch)

- `build/I91-raise-mechanism/scratch/` — `repro.rb` (the Law-1
  rig: WANT_PIN / FIRING_JSON / REPRO_BOOT / BATCH_CLEAN / FIRING
  contract), `deterministic.rb` (the regression seed + verification
  leg), `classify_firing.rb` (Law-2 ring classifier),
  `driver.sh`/`batch.sh`/`law4_state.rb` (protocol machinery to
  adapt), `firings/` (6 darwin ring-MATCH firing JSONs),
  `linux/run_linux.sh` + `inner.sh` (the container recipe),
  `FIX-SHAPE-SKETCH.md` (ILLUSTRATIVE), `INSTRUMENTATION.md` +
  `traces/I1.trace` (the caught mechanism's evidence).
- `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md` — PR
  body source material (firing signature, A/B numbers, the Ask).
- `notes/spec-digest-20261030T055811Z-io-event-ab.md` +
  `notes/spec-digest-20261030T183811Z-raise-mechanism.md` — the
  frozen protocol discipline and the ENTRY 2 handoff facts.

## Carried house conventions (verbatim, I88–I91 digests)

/bin/sh has no `set -e` — every comparison chains `&&` / explicit
exits. NEVER run gates or batches under nohup. Builders never commit,
never push, never create branches. Scratch gem homes anchor on
`Gem.default_dir`. Itemize-and-defend, never a silent diff. Gates
rehearse at `repos/io-event` (cwd = the repo) and run at the lane
worktree at judge time; dual-tree gates use the CANON path fallback
(`../../../repos/io-event` else `.`). Every bundler invocation in an
io-event tree needs `BUNDLE_GEMFILE=gems.rb`. The sus summary line
shape is `"<n> passed <n> skipped out of <n> total (<n> assertions)"`.
Routing: standing `architect.yaml` (builders zai/glm-5.3-flash @
high; peak-window flip owned by `bin/model-window.fish`).

## Deliberately excluded (plan rulings, do not build)

- NO version bump (`lib/io/event/version.rb` stays 1.22.3), NO
  `releases.md` entry (upstream cuts releases via bake-releases), NO
  gemspec/CI/rubocop config changes, NO refactors or cleanups.
- NO changes to kqueue.c / epoll.c / uring.c / pidfd.c (the fix is
  shared-path; backend-local was ruled out by the epoll repro).
- NO tart changes (no pin bump, no belt change, no cross-repo edits);
  the belt stays the production guard until upstream merges+releases
  (owner follow-up, outside the loop).
- NO pushes, no `gh`, no upstream interaction — the owner files the
  issue and the PR.
- NO async-gem modification (read installed source only); the
  async-side alternatives (`Scheduler#push` via `unblock`;
  `fiber_interrupt` cancel) are PR-body DISCUSSION material, never
  patch bytes.
- NO persistent host config for the container work; images already
  pulled may stay. Container CLI privilege demands/failures: STOP and
  escalate.

## Open questions for the judge

1. **The Select-backend scope extension**: the plan's letter says
   "minimal fix in the shared C path"; this spec freezes the C fix
   PLUS the symmetric one-line `Select#push` wakeup, because (a) the
   mechanism is identical there (source-cited above), (b) I89's
   firing legs carry the Select::Waiter caveat the owner must
   disclose, (c) the shared regression test must be GREEN on every
   backend (CI runs windows-latest where Select is the ONLY backend),
   and (d) a RED-on-unpatched/GREEN-on-patched test cannot otherwise
   live in the shared examples. This is the plan's anticipated
   "spec freezes ONE" checkpoint — adversarial review at judge if
   contested.
2. The C dispatch idiom: spec freezes PRIMARY `rb_funcall
   (backend->self, id_wakeup, 0)` (spec-time-compiled and GREEN);
   the FALLBACK (shared C dispatcher in selector.c/selector.h) is
   permitted only with itemize-and-defend. If the builder used the
   fallback, the judge reviews the defense.
3. The frozen suite literal 323/21/344 (1040) was MEASURED with the
   exact frozen test + sketch patch on a spec-time copy, not
   extrapolated; the judge re-verifies at the lane tree.
4. The patched arm's ZERO-firing floor (300 iterations/platform)
   rests on I91's measured rate ~0.034/iter: a no-op patch survives
   at (1−0.034)^300 ≈ 3×10⁻⁵. The control arm's ≥ 2 firings within
   10 batches is expected exposure ~60–100 iters; survival of the
   cap without 2 firings ≈ (1−0.034)^1000 ≈ 9×10⁻¹⁶ — a shortfall is
   rig rot, loudly, never a pass.

## Specification

# I92 specification — raise-fix (lane: core, repo: io-event)

## Objective

Ship the upstream-ready fix for the caught unwoken-deferral swallow
(plan `notes/plan-20261030T181034Z-io-event-raise-patch.md` ENTRY 2 —
the plan's LAST entry; mechanism
`architecture/I91-raise-mechanism.md`): the minimal blocked-gated
wakeup patch, a deterministic sus regression test (RED on unpatched,
GREEN on patched), the existing suite green at the new frozen
literal, dual-platform frozen-protocol verification with a live
unpatched control arm, and a PR body at
`build/land/io-event-pr-body-<ts>.md` the owner can file. The lane
lands on the fork's integration branch
`project/io-event-raise-patch`.

## Deliverable shape (frozen)

ONE lane `core`, repo io-event, base `6cc4bfd`. Tracked-file
deliverables (the lane worktree, uncommitted per the no-commit
protocol — the integrator makes the lane commit):

1. `ext/io/event/selector/selector.c` — the C fix (Law 1a).
2. `ext/io/event/selector/selector.h` — ONLY if the Law-1a fallback
   idiom needs a declaration (the primary idiom does not touch it).
3. `lib/io/event/selector/select.rb` — the symmetric pure-ruby fix
   (Law 1b).
4. `test/io/event/selector.rb` — the regression test (Law 2).

Space-tree deliverables:

5. `build/I92-raise-fix-core/report.md` — the Builder Report
   (sections frozen below).
6. `build/I92-raise-fix-core/scratch/**` — every artifact the report
   cites: the carried repro assets (copies, never edits of the I91
   sources), per-arm env recipes, protocol machinery + logs +
   firing JSONs + VERDICT files, the deterministic-leg logs, the
   linux leg's recipe + record.
7. `build/land/io-event-pr-body-<UTC ts>.md` — the PR body (Law 7).

The report's sections, frozen, in order: `STATUS:` line; PHASE 0
declarations; THE FIX (both diffs summarized, the dispatch-idiom
choice + defense, itemize-and-defend); REGRESSION TEST (the shape,
the RED evidence on unpatched, the GREEN evidence on patched);
SUITE RECORD (before/after literals); DETERMINISTIC LEG (both arms'
logs); DARWIN PROTOCOL RECORD (per-round tables: arm, batch, pin +
loaded-from + BACKEND assertion lines, iterations, first-firing iter
or clean, wall, firing JSON name); LINUX RECORD (recipe, verdict,
same tables); PR BODY (path + the frozen inventory checklist);
ENVIRONMENT (host + in-container; gem versions per arm; load
averages; steal verification); ARTIFACT INDEX (every scratch file,
one line each).

## The laws

**Law 0 — scope (the constraint law).** Touch ONLY the frozen touch
set (lane plan below). No commits, no pushes, no branches, no `gh`,
no upstream interaction. `repos/io-event` (canon) stays clean at
`6cc4bfd…`; the lane worktree HEAD stays `6cc4bfd…` (no commits —
work is uncommitted at the tree); `repos/tart` tracked tree frozen
at `48c34de5…` (untracked `t90*` tolerated); both socketry clones
read-only at their Grounds SHAs. NO rig-specific or tart-specific
code in tracked files: the tracked diff must contain no `tart`
(word-bounded), no `I91`/`I92` tokens, no `build/` paths — rig assets
live ONLY under `build/I92-raise-fix-core/scratch/**`. No version
bump, no `releases.md`, no CI/gemspec/rubocop config changes. All
scratch gems in scratch GEM_HOMEs anchored on `Gem.default_dir` or
inside the disposable container. NEVER nohup.

**Law 1 — the fix (ONE frozen shape).** Two same-mechanism edits,
nothing else:

- **(a) C, `ext/io/event/selector/selector.c`:** in
  `IO_Event_Selector_ready_push`, after `queue_push(backend,
  waiting);`, add a blocked-gated wakeup. PRIMARY idiom
  (spec-time-compiled, GREEN): a file-static `ID id_wakeup`
  interned in `Init_IO_Event_Selector` (the `id_fileno`/`id_wait`
  precedent) and

  ```c
  // If the selector is blocked in a system call, wake it so the
  // entry is flushed promptly:
  if (backend->blocked) {
      rb_funcall(backend->self, id_wakeup, 0);
  }
  ```

  (comment wording is the builder's house-style choice; the C
  semantics are frozen). FALLBACK idiom, ONLY if the primary proves
  unsound, itemize-and-defended in the report: a tiny shared C
  dispatcher confined to selector.c (+ a declaration in selector.h).
  Constraints either way: exactly ONE behavioral call site
  (ready_push); kqueue.c / epoll.c / uring.c / pidfd.c BYTE-FROZEN;
  no new or removed `rb_define_method`; no signature changes; no
  behavior change when `blocked == 0` (reactor-side pushes
  untouched); compiles clean via `bundle exec bake build` with zero
  new warnings.
- **(b) Ruby, `lib/io/event/selector/select.rb`:** `Select#push`
  calls `wakeup` after enqueueing to `@ready` (the same mechanism in
  the pure-ruby backend — Grounds). One-expression change, house
  style; must not raise on any existing green path (the full suite
  is the proof); the method's return value is unspecified
  (callers ignore it — the C `push` returns `Qnil` today).
- House style both files: tabs, existing comment idiom, MIT headers
  and `frozen_string_literal` lines untouched.

**Law 2 — the regression test (frozen contract).** In
`test/io/event/selector.rb`, inside the shared
`Selector = Sus::Shared("a selector")` block's `with "#wakeup"`
section (near the existing wakeup tests), ONE new test whose
description is byte-exact:

```ruby
it "wakes up when a fiber is pushed from another thread" do
```

Body contract (house style — tabs; the spec-time-proven shape):

- a `FakeFiber` (the file's existing class); the pusher thread waits
  `sleep(0.001) until main.status == "sleep"` (the interruptable.rb
  house pattern — lands the push in the blocked window; the GVL
  argument in Grounds makes this deterministic), then
  `selector.push(fiber)` — NO explicit `selector.wakeup` (that is
  the property under test);
- `expect do selector.select(5) end.to have_duration(be < 1)` — the
  core assertion (unpatched: parks the full 5 s → RED; patched:
  the push wakes the blocked selector → ~ms → GREEN; the 5 s bound
  also makes a wedged select impossible — bounded wall-time always);
- then `selector.select(0)` (the next-entry flush dispatches the
  pushed entry — Grounds probe 4) and `expect(fiber.count).to be ==
  1`;
- `ensure thread.join`.
- EXACTLY 2 assertions per instantiation (the duration + the count)
  → darwin suite growth exactly +3 runs / +6 assertions (KQueue,
  Select, Debug instantiations). No skips, no backend guards — the
  test runs on EVERY backend (the Select leg is why Law-1b exists).

**Law 3 — the suite bar at the new literal.** `BUNDLE_GEMFILE=gems.rb
bundle exec sus` at the patched tree: exactly **323 passed / 21
skipped / 344 total** (the 1040-assertion shape was spec-time
measured with exactly this fix+test; the gate greps the
passed/skipped/total literal). Growth over base EXACTLY +3 — any
other delta is a loud failure, never a silent re-freeze.

**Law 4 — the deterministic leg (the ENTRY 1 seed, flipped).** Copy
`build/I91-raise-mechanism/scratch/deterministic.rb` (READ-ONLY
source — copy, never edit) into lane scratch. Run it against BOTH
trees via the I91 path-gem recipe (scratch Gemfile `source` +
`gem "async", "2.46.0"` + `gem "io-event", path: "<tree>"`, `GEM_PATH`
anchored on `Gem.default_dir`, `-I<tree>/ext`, `mkdir -p
/tmp/i91-cycles` first — the JSON path's dir): the CANON
(`repos/io-event`, baked) run MUST print `SWALLOW_DETERMINISTIC`
(the control — the construction still detects the defect); the LANE
run MUST print `DELIVERED` (the cure). Logs preserved in scratch.
Exit codes are INVERTED between the arms (0 = swallow, 1 =
delivered) and pipelines mask them — redirect to log files and
assert on the lines (Grounds probe 5).

**Law 5 — the darwin frozen protocol (the fix A/B).** Rig =
`repro.rb` + `classify_firing.rb` + `batch.sh`/`driver.sh`/
`law4_state.rb` COPIED from
`build/I91-raise-mechanism/scratch/` into lane scratch and adapted
(read-only sources) to the two arms:

- **Arm P (patched):** the lane worktree, bake-built; scratch
  Gemfile path-pinning it; `-I<wt>/ext`; WANT_PIN=1.22.3 +
  loaded-from-worktree + BACKEND=KQueue assertion lines in every
  batch log.
- **Arm C (control):** canon `repos/io-event` @ 6cc4bfd, bake-built;
  same recipe; WANT_PIN=1.22.3 + loaded-from-canon + BACKEND lines.
- Protocol (the I89/I91 discipline): interleaved rounds (one P batch
  then one C batch), a batch = `repro.rb 100` under a 300 s wall
  watchdog (TERM, KILL +2 s, mid-run vs exit-teardown classified from
  the log tail), continuous 8-way `ruby -e 'loop {}'` steal (started
  before round 1, verified 8-alive each round start, re-spawned if
  lapsed, killed on EVERY exit path), firing JSONs copied into
  `scratch/firings/<arm>-<batch>.json` IMMEDIATELY, classification by
  the I91 Law-2 ring signature via the copied classifier
  (ring-match = counted; anything else = ANOMALY — disclosed with
  its ring, never counted). Sequential, same host, same session,
  no other heavy work; NEVER nohup.
- **Stop rule (frozen):** run rounds until BOTH hold — Arm P has ≥
  **300 iterations with ZERO counted ring-match firings**, AND Arm C
  has ≥ **2 counted ring-match firings** (the rig-still-reproduces
  proof — a silent rig is not a fix). Caps: 10 rounds (1000
  iterations) per arm.
- **Terminal states (frozen):** `PATCH_VERIFIED` (both conditions
  met) / `FIX_REFUTED` (ANY counted ring-match firing on Arm P —
  loud AC failure, the preserved JSON is the evidence) /
  `RIG_ROT` (Arm C short of 2 firings at its cap — an escalation,
  NEVER a pass). Anomalies disclosed, never counted either arm.
- Record: `scratch/results.tsv`, `scratch/protocol.log` (steal
  verification + stop-rule trace), per-batch logs, firing JSONs, and
  `scratch/VERDICT` with frozen fields:
  `verdict=` / `patched_iterations=` / `patched_firings=` /
  `control_iterations=` / `control_firings=` / `rounds=`.

**Law 6 — the Linux leg (epoll), disposable container.** Adapt
`build/I91-raise-mechanism/scratch/linux/` (`run_linux.sh` +
`inner.sh`, copies in `scratch/linux/`, re-runnable verbatim by the
judge): Apple `container` CLI, `container run --rm`, ONLY lane
scratch mounted — NEVER the repo, NEVER the worktree. The PATCHED
source enters as a disposable copy of the lane tree inside lane
scratch (`scratch/linux/patched-io-event/`, mounted read-only;
inside, copied to /tmp, `gem build io-event.gemspec` && `gem install
--local ./io-event-1.22.3.gem` — the epoll ext compiles FROM SOURCE
in-container, build log preserved). Control arm: `gem install
io-event -v 1.22.3 --no-document` from rubygems (== canon bytes)
+ `gem install async -v 2.46.0`. Record image tag+digest and
in-container `ruby -v`. WANT_PIN=1.22.3 + BACKEND=EPoll assertions
both arms; 8-way IN-CONTAINER steal; same batch shape, watchdogs,
classification, stop rule (P ≥ 300 clean iterations AND C ≥ 2
counted firings; caps 10 rounds per arm; FIX_REFUTED / RIG_ROT
identical). Control firing JSONs under `scratch/linux/` are named
`C-*.json` (the frozen naming the gate greps); batch logs and the
in-container patched build log live under `scratch/linux/results/`.
`scratch/linux/VERDICT` fields: `verdict=` / `image=` /
`ruby=` / `patched_iterations=` / `patched_firings=` /
`control_iterations=` / `control_firings=`. Container privilege
demands or pull failures: STOP and escalate — never improvise host
config.

**Law 7 — the PR body.** `build/land/io-event-pr-body-<UTC ts>.md`
(EXACTLY ONE `io-event-pr-body-*.md` file at report time —
superseded drafts are deleted, never accumulated; the lane also
copies the final into its scratch for the ARTIFACT INDEX). Frozen
inventory, every item present:

1. Title + one-paragraph summary (unwoken ready-queue deferral
   behind a parked selector; fix = wake on push when blocked).
2. The mechanism, line-level (from ENTRY 1):
   `IO_Event_Selector_raise` selector.c:320 → `rb_fiber_raise`
   refused cross-thread → `Cancel::Later` via `Scheduler#push` →
   `IO_Event_Selector_ready_push` selector.c:323 without wakeup →
   parked in kevent/epoll for the target's own park duration; the
   `blocked` flag's documented purpose selector.h:99-101.
3. The fix: diff summary of BOTH files (selector.c ready_push;
   select.rb push), no API change, no behavior change outside the
   swallow window.
4. The regression test (its byte-exact description) + RED/GREEN
   evidence.
5. The verification table: darwin AND linux, control vs patched —
   iterations, firings, rates — plus the deterministic leg
   before/after (SWALLOW_DETERMINISTIC → DELIVERED).
6. References: the owner-filed upstream issue as the PLACEHOLDER
   token `<ISSUE-NUMBER>` (the owner files the issue first and fills
   it — never fabricate a number); the dossier path
   `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`;
   the ENTRY 1 report `build/I91-raise-mechanism/report.md`.
7. **The caveat (I91 verdict ruling #4, mandatory):** I89's firing
   JSONs record `wrapped_selector: Select::Waiter` — disclosed
   plainly; I91's mechanism work enforced native backends; the fix
   covers BOTH the C backends and the pure-ruby Select backend.
8. The 1.22.1 ≡ 1.22.3 note (the raise path is byte-identical
   across the A/B pins; I91 darwin rates 3/83 vs 3/91).
9. House honesty: no claim that async itself changes; the async-side
   alternatives are discussion only.

**Law 8 — escalation + honesty.** Any frozen Grounds fact
contradicting the lane tree, container failures/privilege demands, a
patched-arm ring-match firing (FIX_REFUTED), or a control shortfall
(RIG_ROT): STOP and declare (PHASE 0 / report) — never silently
adapt. All other deviations itemize-and-defend in the report. Every
claim in the report backed by a preserved artifact.

## Tool guidance (exact, spec-time-tested at `repos/io-event` @ 6cc4bfd)

- House build/test (cwd = the tree): `BUNDLE_GEMFILE=gems.rb bundle
  install --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build &&
  BUNDLE_GEMFILE=gems.rb bundle exec sus` → `320 passed 21 skipped
  out of 341 total (1034 assertions)` at base; `323 … 344 … (1040)`
  patched. Suite ~2 s; build ~5 s; artifacts gitignored.
- Run one test file: `BUNDLE_GEMFILE=gems.rb bundle exec sus
  test/io/event/selector.rb` (base 110/5/115-ish; patched 113/5/118 —
  measured 113 passed / 5 skipped / 118 total (308 assertions)).
- Path-gem arm recipe (verified this session both directions):
  bake-build the tree; scratch Gemfile `source` +
  `gem "async", "2.46.0"` + `gem "io-event", path: "<tree>"`;
  `bundle install` with `GEM_PATH=<scratch>:$(ruby -e 'print
  Gem.default_dir')`; run with `-I<tree>/ext`. WITHOUT the `-I`,
  `require "IO_Event"` silently falls back to pure-ruby Select —
  the BACKEND boot assertion is the guardrail; a Select-backend
  protocol run is harness rot, never data.
- Deterministic leg: `mkdir -p /tmp/i91-cycles` first; log files,
  never piped `$?` (Grounds probe 5).
- Steal: `w=1; pids=""; while [ $w -le 8 ]; do ruby -e 'loop {}' &
  pids="$pids $!"; w=$((w + 1)); done` — killed on EVERY exit path.
- Container preflight: `/opt/homebrew/bin/container system status`
  (running at spec time; image already pulled — I91 leg).
- I91 assets to copy (READ-ONLY sources):
  `build/I91-raise-mechanism/scratch/{repro.rb,deterministic.rb,
  classify_firing.rb,driver.sh,batch.sh,law4_state.rb}` and
  `build/I91-raise-mechanism/scratch/linux/{run_linux.sh,inner.sh}`.

## Boundaries

- **May touch (lane worktree, uncommitted):**
  `ext/io/event/selector/selector.c`,
  `ext/io/event/selector/selector.h` (fallback idiom only),
  `lib/io/event/selector/select.rb`, `test/io/event/selector.rb`.
- **May touch (space tree):** `build/I92-raise-fix-core/scratch/**`,
  `build/I92-raise-fix-core/report.md`,
  `build/land/io-event-pr-body-*.md`.
- **Must not touch:** every other tracked file anywhere — notably
  `repos/io-event` canon (clean at `6cc4bfd…`), the lane worktree's
  other files (kqueue/epoll/uring/pidfd C, version.rb, releases.md,
  CI, gemspec, gems.rb), `repos/tart` (frozen `48c34de5…`), both
  socketry clones, the I89/I91 scratch assets (read-only sources),
  installed gem environments beyond scratch homes.
- **Never:** commit, push, branch, `gh`/upstream interaction; nohup;
  rig-specific or tart-specific bytes in tracked files; a
  patched-arm firing or control shortfall reported as anything but
  FIX_REFUTED / RIG_ROT; host config changes.

## Lane plan

```lanes
- name: core
  repo: io-event
  touch:
    - ext/io/event/selector/selector.c
    - ext/io/event/selector/selector.h
    - lib/io/event/selector/select.rb
    - test/io/event/selector.rb
    - build/I92-raise-fix-core/scratch/**
    - build/I92-raise-fix-core/report.md
    - build/land/io-event-pr-body-*.md
```

Landing: the integrator merges the lane onto the fork's integration
branch **`project/io-event-raise-patch`** (created from `6cc4bfd`;
the lane record's `integration_branch` is set accordingly at
provision/integration — the driving session owns that mechanics).
No pushes — the owner pushes and files the PR.

Effort: high at dispatch (production C + a dual-platform measurement
protocol with a frozen evidence standard; judgment confined to house
style, the dispatch-idiom choice within the frozen pair, and
protocol execution).

## Acceptance Criteria

# I92 acceptance criteria — raise-fix

Property-level, each independently judgeable. The frozen ```gates
block below (11 bespoke gates, era prefix t92, mktemp-only scratch —
no repo-local gate residue) is the runnable floor. Calibration: the
base literals (suite 320/21/341; the four repo SHAs) are
exactness-frozen; the patched literal (323/21/344) and the
regression test's RED/GREEN behavior were MEASURED at spec time with
the exact frozen fix+test on a disposable copy (Grounds probe 2) —
they are measurements, not extrapolations.

## AC preamble — declared states at base `6cc4bfd`

- Base: `repos/io-event` @
  `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8` (fork main = upstream
  main, clean). Suite literals measured again this session: **320
  passed / 21 skipped / 341 total (1034 assertions)**; build ~5 s;
  artifacts gitignored.
- `build`, `scope`, `container-preflight` — GREEN-expected at base
  (all verified standalone this session / carried from I91).
- `suite` — declared **RED at base**: the gate greps the PATCHED
  literal (`323 passed 21 skipped out of 344 total`); base prints
  320/21/341.
- `regression-green`, `regression-red-control`, `deterministic-leg`,
  `protocol-darwin-record`, `protocol-linux-record`, `fix-shape`,
  `pr-body` — declared **RED at base**: the deliverables (the fix,
  the test, the lane scratch records, the PR body) do not exist
  before the lane runs.
- Expected rehearsal vector at base: **3 GREEN / 8 RED**, every RED
  on its declared absent/drifted-deliverable leg.
- No carried flake preamble: io-event's suite is fast (~2 s) and
  showed no flake classes in spec-time or I91 runs. The
  regression test is deterministic by the Grounds GVL argument; its
  patched wall is milliseconds against a 1 s bound under a 5 s
  select — a load flake would need > 1 s of GVL starvation on an
  otherwise idle test.

## AC1 — the minimal fix, frozen shape, shared path

The diff implements Law 1 exactly: (a) the blocked-gated wakeup in
`IO_Event_Selector_ready_push` (selector.c; primary `rb_funcall`
idiom or the itemize-and-defended fallback; selector.h touched ONLY
if the fallback needs it); (b) the symmetric `Select#push` wakeup
(select.rb). kqueue.c / epoll.c / uring.c / pidfd.c byte-frozen; no
new/removed `rb_define_method`; no version bump; no `releases.md`;
no CI/gemspec changes; house style; compiles clean via
`bundle exec bake build`; no rig/tart bytes in the tracked diff;
diff within the frozen budgets (C ≤ 40 added lines; select.rb ≤ 8
added / ≤ 2 deleted; test ≤ 45 added / ≤ 2 deleted). Carried by:
`build`, `fix-shape`, `scope`.

## AC2 — the regression test, RED on unpatched / GREEN on patched

`test/io/event/selector.rb` carries the Law-2 test with the
byte-exact description `it "wakes up when a fiber is pushed from
another thread"` inside the shared `Selector` block's
`with "#wakeup"` section — every backend instantiation, no guards,
exactly 2 assertions. GREEN on the patched tree (`sus
test/io/event/selector.rb` ec=0, file literal `113 passed 5 skipped
out of 118 total`); RED on unpatched canon via the gate's mktemp
overlay (the lane's test file on canon's unpatched C/Ruby MUST fail,
and the failure output MUST name the frozen description).
Deterministic per the Grounds GVL argument; bounded (5 s select)
always. Carried by: `regression-green`, `regression-red-control`.

## AC3 — the existing suite green at the new literal

`BUNDLE_GEMFILE=gems.rb bundle exec sus` on the patched tree: ec=0
and exactly **323 passed / 21 skipped / 344 total** — growth over
base EXACTLY +3 runs (the spec-time-measured 1040-assertion shape).
Carried by: `suite`.

## AC4 — the deterministic leg flips

Lane scratch carries a copy of I91's `deterministic.rb` and both
arms' logs: CANON (`repos/io-event`, unpatched) prints
`SWALLOW_DETERMINISTIC` (the control — the construction still
detects the defect) and the LANE (patched) prints `DELIVERED`, both
with `DETERMINISTIC_BOOT io-event=1.22.3 …
backend=IO::Event::Selector::KQueue` boot lines. Carried by:
`deterministic-leg`.

## AC5 — darwin frozen protocol: PATCH_VERIFIED

Law 5 ran with its records: interleaved P/C rounds, 100-iteration
batches, 300 s watchdogs, continuous verified 8-way steal, per-batch
WANT_PIN=1.22.3 + `loaded_from=` (lane worktree for P, canon for C)
+ `backend=IO::Event::Selector::KQueue` assertion lines, firing
JSONs preserved immediately and ring-classified (I91 Law 2).
`scratch/VERDICT`: `verdict=PATCH_VERIFIED` with
`patched_iterations ≥ 300`, `patched_firings=0`, `control_firings ≥
2` (every counted control firing backed by a preserved ring-bearing
JSON), `control_iterations=` and `rounds=` recorded. A counted
patched-arm firing is FIX_REFUTED — loud AC failure, never a
verdict-input fudge. A control shortfall is RIG_ROT — escalation,
never a pass. Carried by: `protocol-darwin-record`; the judge MAY
re-run the lane's `scratch/driver.sh`.

## AC6 — Linux leg: PATCH_VERIFIED on epoll

Law 6 ran (or the escalation path was taken and recorded):
`scratch/linux/` carries the verbatim re-runnable recipe
(`run_linux.sh` + `inner.sh`), the patched gem built from the lane
source and compiled in-container (build log preserved), image
tag+digest + in-container `ruby -v`, per-batch WANT_PIN +
BACKEND=EPoll assertions, in-container steal, and
`scratch/linux/VERDICT` with the frozen fields —
`verdict=PATCH_VERIFIED` requiring `patched_iterations ≥ 300`,
`patched_firings=0`, `control_firings ≥ 2` with preserved
ring-bearing JSONs. FIX_REFUTED / RIG_ROT semantics identical to
AC5. Carried by: `protocol-linux-record`, `container-preflight`;
the judge MAY re-run `run_linux.sh` verbatim.

## AC7 — the PR body

`build/land/io-event-pr-body-<UTC ts>.md` exists with the frozen
Law-7 inventory: the mechanism (naming `IO_Event_Selector_raise` /
`IO_Event_Selector_ready_push` with selector.c line refs), the
two-file diff summary, the regression test (byte-exact description),
the dual-platform control-vs-patched verification table +
deterministic before/after, the `<ISSUE-NUMBER>` placeholder (no
fabricated number), the dossier reference, the Select::Waiter
caveat, and the 1.22.1 ≡ 1.22.3 note. No `gh`, no push — the owner
files everything. Carried by: `pr-body`; architect-read of the
content.

## AC8 — the constraint AC (scope)

Zero commits and zero out-of-touch-set changes at the lane tree
(HEAD = `6cc4bfd…`; `git diff --name-only HEAD` ⊆ the four frozen
repo paths); canon `repos/io-event` clean at `6cc4bfd…`; `repos/tart`
tracked tree frozen at `48c34de5…` (untracked `t90*` tolerated);
both socketry clones untouched at their Grounds SHAs; space-tree
writes confined to `build/I92-raise-fix-core/**` and
`build/land/io-event-pr-body-*.md`; no pushes, no upstream
interaction, no host config changes; no rig-specific or
tart-specific bytes in tracked files. Carried by: `scope`,
`fix-shape`; report PHASE 0.

```gates
---
# I92 gate battery — bespoke, 11 gates, era prefix t92 (mktemp-only
# scratch; no repo-local gate residue). Base literals frozen from this
# session's spec-time measurements at repos/io-event @ 6cc4bfd; the
# patched literals (323/21/344, selector.rb 113/5/118) MEASURED with
# the exact frozen fix+test on a disposable copy (Grounds probe 2).
# /bin/sh: no set -e — every leg chains its own exit; every gate ends
# in a sentinel echo + stdout_match. Dual-tree: gates rehearse at
# repos/io-event and run at the lane worktree at judge time;
# CANON/S/SP path fallbacks resolve both. Eight gates are declared RED
# at base (deliverables absent / patched literal) — see the preamble.
- id: build
  ac: AC1
  cwd: repos/io-event
  cmd: |-
    # The house build bar: the tree under test compiles clean via the
    # sanctioned mechanics. GREEN at base.
    BUNDLE_GEMFILE=gems.rb bundle install --quiet || { echo "FAIL build: bundle install"; exit 1; }
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > /tmp/t92build.$$.log 2>&1 || { echo "FAIL build: bake build"; tail -8 /tmp/t92build.$$.log; rm -f /tmp/t92build.$$.log; exit 1; }
    rm -f /tmp/t92build.$$.log
    echo BUILD_OK
  expect:
    exit_code: 0
    stdout_match: BUILD_OK
- id: suite
  ac: AC3
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (the gate greps the PATCHED literal; base
    # prints 320/21/341 — preamble). The patched suite: ec=0 and
    # exactly 323 passed / 21 skipped / 344 total — growth over base
    # exactly +3 (the new test's three darwin instantiations).
    BUNDLE_GEMFILE=gems.rb bundle install --quiet
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > /dev/null 2>&1 || { echo "FAIL suite: bake build"; exit 1; }
    out=$(BUNDLE_GEMFILE=gems.rb bundle exec sus 2>&1); ec=$?
    echo "$out" | grep -E "passed|failed" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL suite: sus ec=$ec"; exit 1; }
    echo "$out" | grep -q "323 passed 21 skipped out of 344 total" || { echo "FAIL suite: literal drift (want '323 passed 21 skipped out of 344 total'; base is '320 passed 21 skipped out of 341 total')"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: regression-green
  ac: AC2
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (the test is absent — preamble). The
    # regression test exists with its byte-exact description and the
    # selector test file is fully GREEN on the tree under test, at
    # the spec-time-measured patched file literal.
    grep -q 'it "wakes up when a fiber is pushed from another thread"' test/io/event/selector.rb || { echo "FAIL regression-green: regression test absent (declared at base)"; exit 1; }
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > /dev/null 2>&1 || { echo "FAIL regression-green: bake build"; exit 1; }
    out=$(BUNDLE_GEMFILE=gems.rb bundle exec sus test/io/event/selector.rb 2>&1); ec=$?
    echo "$out" | grep -E "passed|failed" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL regression-green: sus ec=$ec (the new test must be GREEN on the patched tree)"; echo "$out" | tail -15; exit 1; }
    echo "$out" | grep -q "113 passed 5 skipped out of 118 total" || { echo "FAIL regression-green: file literal drift (want '113 passed 5 skipped out of 118 total')"; exit 1; }
    echo REGRESSION_GREEN_OK
  expect:
    exit_code: 0
    stdout_match: REGRESSION_GREEN_OK
- id: regression-red-control
  ac: AC2
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (the test is absent in the tree under
    # test — preamble). The honest RED leg: a pristine mktemp copy of
    # CANON (UNPATCHED C + Ruby) overlaid with ONLY the tree-under-
    # test's test file — the new test MUST fail there, and the
    # failure output MUST name the frozen description. Proves the
    # test pins the defect, never a vacuous green. Spec-time-measured
    # control literal: '110 passed 3 failed 5 skipped out of 118
    # total' (all three darwin instantiations fail the duration leg).
    grep -q 'it "wakes up when a fiber is pushed from another thread"' test/io/event/selector.rb || { echo "FAIL regression-red-control: regression test absent in tree under test (declared at base)"; exit 1; }
    if [ -d ../../../repos/io-event ]; then CANON=../../../repos/io-event; else CANON=.; fi
    [ "$(git -C "$CANON" rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL regression-red-control: canon HEAD moved"; exit 1; }
    [ -z "$(git -C "$CANON" status --porcelain)" ] || { echo "FAIL regression-red-control: canon not clean"; exit 1; }
    tmp=$(mktemp -d /tmp/t92red.XXXXXX) || { echo "FAIL regression-red-control: mktemp"; exit 1; }
    rsync -a --exclude .git "$CANON/" "$tmp/" || { echo "FAIL regression-red-control: rsync"; exit 1; }
    cp test/io/event/selector.rb "$tmp/test/io/event/selector.rb" || { echo "FAIL regression-red-control: overlay"; exit 1; }
    (cd "$tmp" && BUNDLE_GEMFILE=gems.rb bundle install --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build > build.log 2>&1) || { echo "FAIL regression-red-control: canon copy build"; tail -8 "$tmp/build.log"; exit 1; }
    out=$(cd "$tmp" && BUNDLE_GEMFILE=gems.rb bundle exec sus test/io/event/selector.rb 2>&1); ec=$?
    [ "$ec" -ne 0 ] || { echo "FAIL regression-red-control: the new test PASSES on unpatched canon — it does not pin the defect"; exit 1; }
    echo "$out" | grep -q "wakes up when a fiber is pushed from another thread" || { echo "FAIL regression-red-control: failure does not name the regression test"; echo "$out" | tail -12; exit 1; }
    echo "$out" | grep -qE "[1-9][0-9]* failed" || { echo "FAIL regression-red-control: no failed count in sus output"; echo "$out" | tail -6; exit 1; }
    echo "control RED confirmed: $(echo "$out" | grep -E "failed" | tail -1)"
    echo REGRESSION_RED_CONTROL_OK
  expect:
    exit_code: 0
    stdout_match: REGRESSION_RED_CONTROL_OK
- id: deterministic-leg
  ac: AC4
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (lane scratch absent — preamble). The
    # ENTRY 1 deterministic seed, both directions: the LANE (patched)
    # tree MUST print DELIVERED; CANON (unpatched) MUST print
    # SWALLOW_DETERMINISTIC (the control). Log files, never piped $?
    # (Grounds probe 5: deterministic.rb exits 1 on DELIVERED, 0 on
    # SWALLOW).
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I92-raise-fix-core/scratch; fi
    [ -f "$S/deterministic.rb" ] || { echo "FAIL deterministic-leg: $S/deterministic.rb absent (declared at base)"; exit 1; }
    if [ -d ../../../repos/io-event ]; then CANON=../../../repos/io-event; else CANON=.; fi
    tmp=$(mktemp -d /tmp/t92det.XXXXXX) && mkdir -p /tmp/i91-cycles || { echo "FAIL deterministic-leg: mktemp"; exit 1; }
    DEFDIR=$(ruby -e 'print Gem.default_dir')
    BUNDLE_GEMFILE=gems.rb bundle exec bake build > /dev/null 2>&1 || { echo "FAIL deterministic-leg: lane bake build"; exit 1; }
    printf 'source "https://rubygems.org"\ngem "async", "2.46.0"\ngem "io-event", path: "%s"\n' "$PWD" > "$tmp/GemfileP"
    BUNDLE_GEMFILE="$tmp/GemfileP" GEM_PATH="$DEFDIR" bundle install --quiet || { echo "FAIL deterministic-leg: patched bundle install"; exit 1; }
    BUNDLE_GEMFILE="$tmp/GemfileP" GEM_PATH="$DEFDIR" bundle exec ruby -I"$PWD/ext" "$S/deterministic.rb" 2 > "$tmp/patched.log" 2>&1
    grep -q "DETERMINISTIC_BOOT io-event=1.22.3 " "$tmp/patched.log" && grep -q "backend=IO::Event::Selector::KQueue" "$tmp/patched.log" || { echo "FAIL deterministic-leg: patched boot line/backend"; tail -5 "$tmp/patched.log"; exit 1; }
    grep -q "^DELIVERED" "$tmp/patched.log" || { echo "FAIL deterministic-leg: patched tree did not deliver (the fix does not cure the deterministic swallow)"; tail -5 "$tmp/patched.log"; exit 1; }
    (cd "$CANON" && BUNDLE_GEMFILE=gems.rb bundle install --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build > /dev/null 2>&1) || { echo "FAIL deterministic-leg: canon bake build"; exit 1; }
    printf 'source "https://rubygems.org"\ngem "async", "2.46.0"\ngem "io-event", path: "%s"\n' "$(cd "$CANON" && pwd)" > "$tmp/GemfileC"
    BUNDLE_GEMFILE="$tmp/GemfileC" GEM_PATH="$DEFDIR" bundle install --quiet || { echo "FAIL deterministic-leg: control bundle install"; exit 1; }
    (cd "$CANON" && BUNDLE_GEMFILE="$tmp/GemfileC" GEM_PATH="$DEFDIR" bundle exec ruby -I"$CANON/ext" "$S/deterministic.rb" 2) > "$tmp/control.log" 2>&1
    grep -q "DETERMINISTIC_BOOT io-event=1.22.3 " "$tmp/control.log" || { echo "FAIL deterministic-leg: control boot line"; tail -5 "$tmp/control.log"; exit 1; }
    grep -q "^SWALLOW_DETERMINISTIC" "$tmp/control.log" || { echo "FAIL deterministic-leg: control no longer swallows — RIG ROT (the construction cannot detect the defect; a silent control is not a fix)"; tail -5 "$tmp/control.log"; exit 1; }
    echo "patched=DELIVERED control=SWALLOW_DETERMINISTIC"
    echo DETERMINISTIC_LEG_OK
  expect:
    exit_code: 0
    stdout_match: DETERMINISTIC_LEG_OK
- id: protocol-darwin-record
  ac: AC5
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — preamble). The
    # Law-5 darwin record, structural: VERDICT with the frozen
    # fields, per-batch assertion lines, preserved ring-bearing
    # control firing JSONs, steal verification in the protocol log.
    # The judge may re-run the lane's scratch/driver.sh to
    # corroborate; this gate never drives the protocol.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I92-raise-fix-core/scratch; fi
    [ -f "$S/VERDICT" ] || { echo "FAIL protocol-darwin-record: VERDICT absent (declared at base)"; exit 1; }
    verdict=$(grep -E "^verdict=" "$S/VERDICT" | head -1 | cut -d= -f2)
    case "$verdict" in
      PATCH_VERIFIED) ;;
      FIX_REFUTED) echo "FAIL protocol-darwin-record: FIX_REFUTED — a counted ring-match firing on the PATCHED arm (loud AC5 failure)"; exit 1 ;;
      RIG_ROT) echo "FAIL protocol-darwin-record: RIG_ROT — the control arm stopped firing (escalation, never a pass)"; exit 1 ;;
      *) echo "FAIL protocol-darwin-record: verdict field invalid: '$verdict'"; exit 1 ;;
    esac
    pi=$(grep -E "^patched_iterations=" "$S/VERDICT" | head -1 | cut -d= -f2)
    pf=$(grep -E "^patched_firings=" "$S/VERDICT" | head -1 | cut -d= -f2)
    cf=$(grep -E "^control_firings=" "$S/VERDICT" | head -1 | cut -d= -f2)
    ci=$(grep -E "^control_iterations=" "$S/VERDICT" | head -1 | cut -d= -f2)
    [ -n "$pi" ] && [ "$pi" -ge 300 ] 2>/dev/null || { echo "FAIL protocol-darwin-record: patched_iterations '$pi' < 300 (the frozen floor)"; exit 1; }
    [ "$pf" = "0" ] || { echo "FAIL protocol-darwin-record: patched_firings='$pf' (must be 0)"; exit 1; }
    [ -n "$cf" ] && [ "$cf" -ge 2 ] 2>/dev/null || { echo "FAIL protocol-darwin-record: control_firings '$cf' < 2 (the rig-still-reproduces proof)"; exit 1; }
    [ -n "$ci" ] && [ "$ci" -ge 1 ] 2>/dev/null || { echo "FAIL protocol-darwin-record: control_iterations missing"; exit 1; }
    n=$(find "$S/firings" -name "C-*.json" 2>/dev/null | wc -l | tr -d ' ')
    [ "$n" -ge "$cf" ] || { echo "FAIL protocol-darwin-record: $n control firing JSONs < control_firings=$cf"; exit 1; }
    for f in "$S"/firings/C-*.json; do
      [ -f "$f" ] || continue
      ruby -rjson -e 'j = JSON.parse(File.read(ARGV[0])); abort "malformed" unless j["ring"].is_a?(Array) && j.key?("iter")' "$f" || { echo "FAIL protocol-darwin-record: firing JSON malformed: $f"; exit 1; }
    done
    grep -rl "loaded_from=" "$S"/logs/ 2>/dev/null | head -1 | grep -q . || { echo "FAIL protocol-darwin-record: no batch log carries the loaded_from pin assertion"; exit 1; }
    grep -rl "backend=IO::Event::Selector::KQueue" "$S"/logs/ 2>/dev/null | head -1 | grep -q . || { echo "FAIL protocol-darwin-record: no batch log carries the native BACKEND assertion"; exit 1; }
    grep -qi "steal" "$S/protocol.log" 2>/dev/null || { echo "FAIL protocol-darwin-record: protocol.log carries no steal verification"; exit 1; }
    echo "VERDICT: patched ${pf} firings / ${pi} iters; control ${cf} firings / ${ci} iters"
    echo PROTOCOL_DARWIN_RECORD_OK
  expect:
    exit_code: 0
    stdout_match: PROTOCOL_DARWIN_RECORD_OK
- id: protocol-linux-record
  ac: AC6
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — preamble). The
    # Law-6 linux record, structural: the re-runnable recipe, the
    # VERDICT with frozen fields, the in-container patched build log,
    # and preserved ring-bearing control firing JSONs. The judge may
    # re-run run_linux.sh verbatim; this gate never drives the
    # container.
    if [ -d ../scratch ]; then S=../scratch; else S=../../build/I92-raise-fix-core/scratch; fi
    [ -f "$S/linux/run_linux.sh" ] && [ -f "$S/linux/inner.sh" ] || { echo "FAIL protocol-linux-record: recipe absent (declared at base)"; exit 1; }
    [ -f "$S/linux/VERDICT" ] || { echo "FAIL protocol-linux-record: VERDICT absent"; exit 1; }
    verdict=$(grep -E "^verdict=" "$S/linux/VERDICT" | head -1 | cut -d= -f2)
    case "$verdict" in
      PATCH_VERIFIED) ;;
      FIX_REFUTED) echo "FAIL protocol-linux-record: FIX_REFUTED — a counted ring-match firing on the PATCHED arm (loud AC6 failure)"; exit 1 ;;
      RIG_ROT) echo "FAIL protocol-linux-record: RIG_ROT — the control arm stopped firing (escalation, never a pass)"; exit 1 ;;
      *) echo "FAIL protocol-linux-record: verdict field invalid: '$verdict'"; exit 1 ;;
    esac
    grep -qE "^image=" "$S/linux/VERDICT" || { echo "FAIL protocol-linux-record: image field missing"; exit 1; }
    grep -qE "^ruby=" "$S/linux/VERDICT" || { echo "FAIL protocol-linux-record: in-container ruby field missing"; exit 1; }
    pi=$(grep -E "^patched_iterations=" "$S/linux/VERDICT" | head -1 | cut -d= -f2)
    pf=$(grep -E "^patched_firings=" "$S/linux/VERDICT" | head -1 | cut -d= -f2)
    cf=$(grep -E "^control_firings=" "$S/linux/VERDICT" | head -1 | cut -d= -f2)
    [ -n "$pi" ] && [ "$pi" -ge 300 ] 2>/dev/null || { echo "FAIL protocol-linux-record: patched_iterations '$pi' < 300 (the frozen floor)"; exit 1; }
    [ "$pf" = "0" ] || { echo "FAIL protocol-linux-record: patched_firings='$pf' (must be 0)"; exit 1; }
    [ -n "$cf" ] && [ "$cf" -ge 2 ] 2>/dev/null || { echo "FAIL protocol-linux-record: control_firings '$cf' < 2"; exit 1; }
    n=$(find "$S/linux" -name "C-*.json" 2>/dev/null | wc -l | tr -d ' ')
    [ "$n" -ge "$cf" ] || { echo "FAIL protocol-linux-record: $n control firing JSONs < control_firings=$cf"; exit 1; }
    for f in $(find "$S/linux" -name "C-*.json" | head -5); do
      ruby -rjson -e 'j = JSON.parse(File.read(ARGV[0])); abort "malformed" unless j["ring"].is_a?(Array) && j.key?("iter")' "$f" || { echo "FAIL protocol-linux-record: firing JSON malformed: $f"; exit 1; }
    done
    grep -rlE "Building native extensions|Successfully built" "$S"/linux/results/*.log 2>/dev/null | head -1 | grep -q . || { echo "FAIL protocol-linux-record: no in-container patched build log"; exit 1; }
    echo "LINUX VERDICT: patched ${pf}/${pi}; control ${cf} firings"
    echo PROTOCOL_LINUX_RECORD_OK
  expect:
    exit_code: 0
    stdout_match: PROTOCOL_LINUX_RECORD_OK
- id: fix-shape
  ac: AC1
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (no diff — the fix is absent — preamble).
    # The frozen fix shape, static: the diff is confined to the four
    # frozen repo paths; the C fix is the blocked-gated wakeup;
    # backend files byte-frozen; no API changes; budgets; no rig/tart
    # bytes in tracked files.
    files=$(git diff --name-only HEAD)
    [ -n "$files" ] || { echo "FAIL fix-shape: no diff (the fix is absent — declared at base)"; exit 1; }
    extra=$(echo "$files" | grep -vE '^(ext/io/event/selector/selector\.c|ext/io/event/selector/selector\.h|lib/io/event/selector/select\.rb|test/io/event/selector\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL fix-shape: out-of-touch-set files:"; echo "$extra"; exit 1; }
    echo "$files" | grep -q "^ext/io/event/selector/selector\.c$" || { echo "FAIL fix-shape: selector.c untouched (Law 1a absent)"; exit 1; }
    echo "$files" | grep -q "^lib/io/event/selector/select\.rb$" || { echo "FAIL fix-shape: select.rb untouched (Law 1b absent)"; exit 1; }
    echo "$files" | grep -q "^test/io/event/selector\.rb$" || { echo "FAIL fix-shape: test file untouched (Law 2 absent)"; exit 1; }
    if echo "$files" | grep -qE "kqueue\.c|epoll\.c|uring\.c|pidfd\.c"; then echo "FAIL fix-shape: backend file touched (backend-local fix ruled out)"; exit 1; fi
    if git diff HEAD -- ext/ | grep -E "^[+-]" | grep -q "rb_define_method"; then echo "FAIL fix-shape: rb_define_method added/removed (API change)"; exit 1; fi
    git diff HEAD -- ext/io/event/selector/selector.c | grep -E "^\+" | grep -q "blocked" || { echo "FAIL fix-shape: selector.c adds no blocked gate"; exit 1; }
    git diff HEAD -- ext/io/event/selector/selector.c | grep -E "^\+" | grep -q "wakeup" || { echo "FAIL fix-shape: selector.c adds no wakeup call"; exit 1; }
    git diff HEAD -- test/io/event/selector.rb | grep -q 'it "wakes up when a fiber is pushed from another thread"' || { echo "FAIL fix-shape: test description missing from the diff"; exit 1; }
    added_c=$(git diff HEAD --numstat -- ext/io/event/selector/selector.c ext/io/event/selector/selector.h | awk '{s+=$1} END {print s+0}')
    added_r=$(git diff HEAD --numstat -- lib/io/event/selector/select.rb | awk '{s+=$1} END {print s+0}')
    deleted_r=$(git diff HEAD --numstat -- lib/io/event/selector/select.rb | awk '{s+=$2} END {print s+0}')
    added_t=$(git diff HEAD --numstat -- test/io/event/selector.rb | awk '{s+=$1} END {print s+0}')
    deleted_t=$(git diff HEAD --numstat -- test/io/event/selector.rb | awk '{s+=$2} END {print s+0}')
    [ "$added_c" -le 40 ] || { echo "FAIL fix-shape: C diff +$added_c > 40"; exit 1; }
    [ "$added_r" -le 8 ] && [ "$deleted_r" -le 2 ] || { echo "FAIL fix-shape: select.rb diff +$added_r/-$deleted_r exceeds +8/-2"; exit 1; }
    [ "$added_t" -le 45 ] && [ "$deleted_t" -le 2 ] || { echo "FAIL fix-shape: test diff +$added_t/-$deleted_t exceeds +45/-2"; exit 1; }
    if git diff HEAD | grep -nE "(^|[^A-Za-z])[Tt]art([^A-Za-z]|$)|[^A-Za-z]I9[12][^0-9]|build/" | head -3 | grep -q .; then echo "FAIL fix-shape: rig/tart bytes in the tracked diff"; git diff HEAD | grep -nE "(^|[^A-Za-z])[Tt]art([^A-Za-z]|$)|[^A-Za-z]I9[12][^0-9]|build/" | head -5; exit 1; fi
    echo "diff shape: C +$added_c, select.rb +$added_r/-$deleted_r, test +$added_t/-$deleted_t"
    echo FIX_SHAPE_OK
  expect:
    exit_code: 0
    stdout_match: FIX_SHAPE_OK
- id: pr-body
  ac: AC7
  cwd: repos/io-event
  cmd: |-
    # DECLARED RED AT BASE (deliverable absent — preamble). The PR
    # body exists with the frozen Law-7 inventory tokens. Content
    # judgment is the architect's; this gate is the skeleton.
    if [ -d ../../../build/land ]; then L=../../../build/land; else L=../../build/land; fi
    f=$(ls "$L"/io-event-pr-body-*.md 2>/dev/null | head -1)
    [ -n "$f" ] || { echo "FAIL pr-body: $L/io-event-pr-body-*.md absent (declared at base)"; exit 1; }
    for token in "IO_Event_Selector_ready_push" "IO_Event_Selector_raise" "selector.c" "select.rb" "wakes up when a fiber is pushed from another thread" "KQueue" "EPoll" "<ISSUE-NUMBER>" "upstream-dossier.md" "Select::Waiter" "1.22.1"; do
      grep -qF "$token" "$f" || { echo "FAIL pr-body: token missing: $token"; exit 1; }
    done
    grep -qE "patched_firings|patched arm|patched" "$f" || { echo "FAIL pr-body: verification table absent"; exit 1; }
    echo "PR body: $f"
    echo PR_BODY_OK
  expect:
    exit_code: 0
    stdout_match: PR_BODY_OK
- id: scope
  ac: AC8
  cwd: repos/io-event
  cmd: |-
    # THE constraint gate. GREEN at base. Tree under test: HEAD at
    # the frozen base (no commits) and any diff confined to the four
    # frozen repo paths (the untracked build/I92 scratch lives in the
    # SPACE repo, not here). Canon clean at base; tart tracked-frozen;
    # both socketry clones untouched.
    [ "$(git rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope: HEAD moved (no-commit protocol)"; exit 1; }
    files=$(git diff --name-only HEAD)
    extra=$(echo "$files" | grep -vE '^(ext/io/event/selector/selector\.c|ext/io/event/selector/selector\.h|lib/io/event/selector/select\.rb|test/io/event/selector\.rb)$' || true)
    [ -z "$extra" ] || { echo "FAIL scope: tracked diff outside the frozen touch set:"; echo "$extra"; exit 1; }
    staged=$(git diff --cached --name-only)
    [ -z "$staged" ] || { echo "FAIL scope: staged changes (builders never stage/commit):"; echo "$staged"; exit 1; }
    untracked=$(git status --porcelain | grep "^??" | grep -v "^?? build/" || true)
    [ -z "$untracked" ] || { echo "FAIL scope: unexpected untracked files in the io-event tree:"; echo "$untracked" | head -5; exit 1; }
    if [ -d ../../../repos/io-event ]; then CANON=../../../repos/io-event; else CANON=.; fi
    [ "$(git -C "$CANON" rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope: canonical repos/io-event HEAD moved"; exit 1; }
    [ -z "$(git -C "$CANON" status --porcelain)" ] || { echo "FAIL scope: canonical repos/io-event not clean"; git -C "$CANON" status --porcelain | head -10; exit 1; }
    if [ -d ../tart ]; then TART=../tart; else TART=../../../repos/tart; fi
    [ "$(git -C "$TART" rev-parse HEAD)" = "48c34de59140bd566420f1f75321688c46eb0b2c" ] || { echo "FAIL scope: repos/tart HEAD moved (tart is frozen for this program)"; exit 1; }
    [ -z "$(git -C "$TART" diff --name-only HEAD)" ] && [ -z "$(git -C "$TART" diff --cached --name-only)" ] || { echo "FAIL scope: repos/tart tracked tree modified"; exit 1; }
    [ "$(git -C "$HOME/architect/src/github.com/socketry/io-event" rev-parse HEAD)" = "6cc4bfd62bea33f7b35726b71e4ab698051bdbf8" ] || { echo "FAIL scope: io-event reference clone moved"; exit 1; }
    [ -z "$(git -C "$HOME/architect/src/github.com/socketry/io-event" status --porcelain)" ] || { echo "FAIL scope: io-event reference clone dirty"; exit 1; }
    [ "$(git -C "$HOME/architect/src/github.com/socketry/async" rev-parse HEAD)" = "d8f59c95c3083558aa543101ee5fdcc006054f4d" ] || { echo "FAIL scope: async reference clone moved"; exit 1; }
    [ -z "$(git -C "$HOME/architect/src/github.com/socketry/async" status --porcelain)" ] || { echo "FAIL scope: async reference clone dirty"; exit 1; }
    echo SCOPE_OK
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: container-preflight
  ac: AC6
  cwd: repos/io-event
  cmd: |-
    # The Linux leg's environment preflight (I91 verbatim): the Apple
    # container CLI exists and its system service is running. NO
    # image pull here. GREEN at base.
    [ -x /opt/homebrew/bin/container ] || { echo "FAIL container-preflight: CLI missing"; exit 1; }
    out=$(/opt/homebrew/bin/container system status 2>&1); ec=$?
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL container-preflight: system status ec=$ec (escalation path — see Law 8)"; exit 1; }
    echo "$out" | grep -qi "running" || { echo "FAIL container-preflight: service not running (escalation path — see Law 8)"; exit 1; }
    echo CONTAINER_PREFLIGHT_OK
  expect:
    exit_code: 0
    stdout_match: CONTAINER_PREFLIGHT_OK
```

## Builder Prompt

### core

# Lane core — raise-fix (I92) — Builder Prompt

You are the builder for lane **core** of iteration **raise-fix**
(repo `io-event`). Your worktree is the provisioned lane tree at
`build/I92-raise-fix-core/wt`; your scratch is
`build/I92-raise-fix-core/scratch/`; your report is
`build/I92-raise-fix-core/report.md`. **Never commit, never push,
never create branches, never `gh` — anywhere.** Read the frozen
`architecture/I92-raise-fix.md` (Grounds / Specification /
Acceptance Criteria) first — it is the contract; this prompt is the
orientation.

## The mission

Ship the upstream-ready fix for the swallowed-cancellation defect
I91 caught line-level. The mechanism (settled, do not re-litigate):
a foreign-thread `Task#stop` → async `Task#cancel` →
`Fiber.scheduler.raise` → io-event `IO_Event_Selector_raise`
(selector.c:320) → `rb_fiber_raise` REFUSED cross-thread → async
rescues `FiberError` → `Cancel::Later` via `Scheduler#push` →
io-event `IO_Event_Selector_ready_push` (selector.c:323) links the
INTERNAL entry **without waking the parked selector** → the reactor
sleeps in kevent/epoll for the target's own park (3599.8 s in the
caught trace) → the cancel RETURNED but the target's ensure NEVER
runs. Permanent loss.

Your deliverables: (1) the minimal fix — the blocked-gated wakeup in
`IO_Event_Selector_ready_push` PLUS the symmetric one-line
`Select#push` wakeup (Law 1 — the frozen shape, BOTH halves); (2)
the regression test (Law 2 — byte-exact description, shared
examples, every backend); (3) the suite green at the new literal
323/21/344 (Law 3); (4) the deterministic leg both directions
(Law 4); (5) the darwin frozen protocol PATCH_VERIFIED with a live
control arm (Law 5); (6) the Linux container leg PATCH_VERIFIED
(Law 6); (7) the PR body (Law 7).

## The ground truth you inherit

- The frozen fix+test were SPEC-TIME MEASURED both directions
  (Grounds probe 2): unpatched + test → all 3 darwin instantiations
  RED at ~5.0 s vs the `< 1` bound (`110 passed 3 failed 5 skipped
  out of 118 total`); patched + test → full suite `323 passed 21
  skipped out of 344 total (1040 assertions)`; `deterministic.rb`
  DELIVERED on patched, SWALLOW_DETERMINISTIC on canon. Your job is
  to reproduce that shape in the lane tree with house-style polish,
  not to re-derive it.
- The ILLUSTRATIVE sketch
  (`build/I91-raise-mechanism/scratch/FIX-SHAPE-SKETCH.md`) is the
  design note; the spec-time probe compiled and passed with the
  `rb_funcall(backend->self, id_wakeup, 0)` idiom (`static ID
  id_wakeup`, interned in `Init_IO_Event_Selector` — the
  `id_fileno`/`id_wait` precedent; NOTE: the static declaration must
  precede `Init_IO_Event_Selector`, which sits at selector.c:143 —
  the probe's first attempt ordered it wrong).
- The wakeup makes the blocking select RETURN; the queued entry is
  dispatched by the flush at the NEXT select entry (kqueue.c
  select flow, Grounds probe 4) — hence the test's
  `selector.select(0)` + `fiber.count` assertion after the duration
  assertion.
- I91 assets to COPY (read-only sources, never edit):
  `build/I91-raise-mechanism/scratch/{repro.rb, deterministic.rb,
  classify_firing.rb, driver.sh, batch.sh, law4_state.rb}` and
  `…/linux/{run_linux.sh, inner.sh}`. Adapt the driver/batch/state
  machinery to arms P (lane worktree) / C (canon `repos/io-event`)
  and the I92 stop rule (Law 5) — I91's stop rule is different.
- io-event house mechanics (verified): `BUNDLE_GEMFILE=gems.rb` on
  EVERY bundler invocation; `bundle install --quiet`,
  `bundle exec bake build` (~5 s, artifacts gitignored),
  `bundle exec sus` (~2 s). Repo has NO `.ruby-version`, NO tracked
  lockfile — ruby is ambient mise 4.0.9.
- Path-gem arm recipe (verified): bake-build the tree; scratch
  Gemfile `source` + `gem "async", "2.46.0"` + `gem "io-event",
  path: "<tree>"`; `bundle install` with GEM_PATH anchored on
  `Gem.default_dir`; run with `-I<tree>/ext` — WITHOUT the `-I` the
  require silently falls back to pure-ruby Select (harness rot,
  never data; the BACKEND boot assertion is the guardrail).

## The laws (frozen in the Specification — restated as discipline)

- **Law 0 — scope.** Touch ONLY your four repo files (selector.c;
  selector.h ONLY if the fallback idiom; select.rb;
  test/io/event/selector.rb) + your scratch + report + the one
  `build/land/io-event-pr-body-*.md`. No commits/branches/pushes.
  Canon, tart, and the socketry clones stay frozen. No rig/tart/I9x
  bytes or `build/` paths in tracked files (the fix-shape gate
  greps). No version bump, no releases.md, no CI/gemspec edits.
- **Law 1 — the fix.** C: after `queue_push` in ready_push, wake when
  `backend->blocked` (primary rb_funcall idiom; fallback = shared C
  dispatcher, itemize-and-defended). Ruby: `Select#push` calls
  `wakeup` after enqueueing. kqueue/epoll/uring/pidfd byte-frozen.
  No `rb_define_method` changes. Budgets: C ≤ +40 lines; select.rb
  ≤ +8/−2; test ≤ +45/−2.
- **Law 2 — the test.** Byte-exact description `it "wakes up when a
  fiber is pushed from another thread"` in the shared `Selector`
  block's `with "#wakeup"` section; the frozen body contract
  (status-poll pusher thread, NO explicit wakeup, `select(5)` under
  `have_duration(be < 1)`, then `select(0)` + `fiber.count == 1`,
  `ensure thread.join`); exactly 2 assertions; every backend, no
  guards.
- **Law 3 — suite literal.** 323/21/344 exactly; growth +3 only.
- **Law 4 — deterministic leg.** Copy of I91's deterministic.rb in
  scratch; CANON run prints SWALLOW_DETERMINISTIC (control), LANE
  run prints DELIVERED (cure); `mkdir -p /tmp/i91-cycles` first; log
  files, never piped `$?` (exit codes are INVERTED: 0=swallow,
  1=delivered).
- **Law 5 — darwin protocol.** Interleaved P/C rounds, 100-iter
  batches, 300 s watchdogs, continuous verified 8-way steal killed
  on EVERY exit path, immediate firing preservation at
  `scratch/firings/P-<batch>.json` / `C-<batch>.json`, I91 Law-2 ring
  classification. Stop rule: P ≥ 300 iterations with ZERO counted
  ring-match firings AND C ≥ 2 counted ring-match firings; caps 10
  rounds/arm. Any counted P firing → `verdict=FIX_REFUTED` (stop,
  loud, preserve the JSON); C shortfall at cap → `verdict=RIG_ROT`
  (escalation, never a pass). `scratch/VERDICT` fields: verdict /
  patched_iterations / patched_firings / control_iterations /
  control_firings / rounds. Batch logs at `scratch/logs/*.log` carry
  the `io-event=<v> loaded_from=<path>` pin assertion + REPRO_BOOT
  backend lines (the I91 batch.sh shape).
- **Law 6 — linux leg.** Adapt I91's `linux/run_linux.sh` +
  `inner.sh`; ONLY lane scratch mounted; the patched source enters
  as a disposable copy under `scratch/linux/patched-io-event/`
  (mounted read-only, copied to /tmp inside, `gem build` + `gem
  install --local` — epoll compiles from source in-container, build
  log preserved under `scratch/linux/results/`); control = rubygems
  io-event 1.22.3. Same stop rule; control firing JSONs named
  `C-*.json`; `scratch/linux/VERDICT` fields: verdict / image /
  ruby / patched_iterations / patched_firings / control_iterations /
  control_firings. Container privilege demands or pull failures:
  STOP and escalate.
- **Law 7 — PR body.** `build/land/io-event-pr-body-<UTC ts>.md` —
  EXACTLY ONE such file at report time. The frozen 9-item inventory
  (Law 7): mechanism line-level, both-file diff summary, regression
  test, dual-platform control-vs-patched table + deterministic
  before/after, `<ISSUE-NUMBER>` placeholder (never fabricate),
  dossier reference, the Select::Waiter caveat (mandatory), the
  1.22.1 ≡ 1.22.3 note, async-side alternatives as discussion only.
- **Law 8 — honesty.** Contradictions with frozen Grounds facts,
  FIX_REFUTED, RIG_ROT, container failures: STOP and declare. All
  other deviations itemize-and-defend in the report.

## PHASE 0

Before writing anything: read the frozen Grounds/Specification/AC
end to end + the I91 report's CAUGHT MECHANISM and FIX-SHAPE
sections. Verify the Grounds SHAs and suite literals at your tree
(canon `6cc4bfd…` clean; tart `48c34de5…`; socketry clones; suite
320/21/341). Any contradiction: declare it in PHASE 0 BEFORE
proceeding — a contradiction is a stop-and-declare event.

## The report (the deliverable alongside the diff)

`build/I92-raise-fix-core/report.md`, frozen sections in order:
`STATUS:` line; PHASE 0 declarations; THE FIX (both diffs
summarized, the dispatch-idiom choice + defense,
itemize-and-defend); REGRESSION TEST (shape + RED evidence on the
unpatched overlay + GREEN evidence); SUITE RECORD (before/after
literals); DETERMINISTIC LEG (both arms' logs); DARWIN PROTOCOL
RECORD (per-round tables: arm, batch, pin/loaded-from/BACKEND lines,
iterations, first-firing or clean, wall, firing JSON name); LINUX
RECORD (recipe, verdict, tables); PR BODY (path + inventory
checklist); ENVIRONMENT (host + in-container, gem versions per arm,
load averages, steal verification); ARTIFACT INDEX (every scratch
file, one line each). Every claim backed by a preserved artifact.

## House discipline

/bin/sh has NO `set -e` — chain `&&` / explicit exits. NEVER nohup.
Scratch gem homes anchor on `Gem.default_dir`. Gates rehearse at
`repos/io-event` and run at your worktree — your scratch therefore
lives at `build/I92-raise-fix-core/scratch/` (the `../scratch`
fallback from your worktree). The frozen 11-gate battery is the
runnable floor: 3 gates are GREEN at base (`build`, `scope`,
`container-preflight`); the other 8 are declared RED at base and
must be GREEN at your tree at judge time — with two semantics to
internalize: `regression-red-control` greens by proving the new test
FAILS on unpatched canon, and a counted ring-match firing on the
PATCHED arm is a loud FIX_REFUTED, never a pass.

## Builder Report

### core

# I92 builder report — raise-fix (lane core, repo io-event)

STATUS: COMPLETE_WITH_CONCERNS

Concerns (each detailed in its section below):
1. **The frozen `deterministic-leg` GATE has a latent path bug that makes it un-GREEN-able at the lane worktree (the judge-time cwd) — the deliverable it gates is GREEN and proven by preserved artifacts.** Gate line 7 resolves `S=../scratch` relative to the invoking cwd; line 21 runs the control leg inside `(cd "$CANON" && … ruby … "$S/deterministic.rb")`, so at the lane tree `$S` becomes `space/repos/scratch` (nonexistent) → `LoadError: No such file or directory -- ../scratch/deterministic.rb` → the gate's control-leg grep fails. Rehearsal never surfaced this because at the rehearsal cwd (`repos/io-event`) the gate dies earlier on its declared absent-deliverable leg. Supervisor ruling on record (contact_supervisor, 2026-10-31T03:5xZ, after one timeout + one retry): **gate stays frozen as written; this report documents the bug + evidence verbatim; judge rules intent-vs-text.** Evidence that the gated deliverable satisfies the gate's own assertions: (a) the gate's PATCHED leg passes verbatim at the lane tree; (b) the control leg re-run VERBATIM with `$S` resolved to its intended target prints `SWALLOW_DETERMINISTIC` (preserved: `scratch/logs/deterministic-control-absolute-path.log`); (c) both directions preserved: `scratch/logs/deterministic-patched.log` (`DELIVERED`, raw ec 1) and `scratch/logs/deterministic-control.log` (`SWALLOW_DETERMINISTIC`, raw ec 0).

## PHASE 0 declarations

Grounds verification (all at dispatch, before any edit or measurement):

| Fact | Verified value | Verdict |
|------|----------------|---------|
| lane worktree HEAD | `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, porcelain empty at dispatch | MATCH |
| canon `repos/io-event` | `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, porcelain empty (re-verified again at report time) | MATCH |
| `repos/tart` | HEAD `48c34de59140bd566420f1f75321688c46eb0b2c`, tracked diff empty, only standing untracked `t90*` residue | MATCH |
| socketry io-event clone | `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, clean | MATCH |
| socketry async clone | `d8f59c95c3083558aa543101ee5fdcc006054f4d`, clean | MATCH |
| base suite literal at the lane tree | `320 passed 21 skipped out of 341 total (1034 assertions)`, ec 0, porcelain clean after `bake build` | MATCH (measured this session) |
| container preflight | `container system status` = running, client 1.5.0; image `docker.io/library/ruby:4.0` digest `sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b` already present (Grounds probe 6) | MATCH |
| host | macOS 26.7.1 arm64-darwin25, 16 cores, `ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM` (ambient mise; no `.ruby-version`, no tracked lockfile) | MATCH |
| Grounds line refs at the tree | `IO_Event_Selector_raise` selector.c:320, `IO_Event_Selector_ready_push` selector.c:323, `Init_IO_Event_Selector` selector.c:143, `blocked` doc selector.h:99-101; select.rb push :104-108 / wakeup :37-46; shared block :35, `with "#wakeup"` :102, instantiations :987 (constants loop) + :1056 (`Debug::Selector`) | MATCH |

No frozen Grounds fact contradicted the tree. PHASE 0 disagreements with the task spec: **none** — the frozen fix shape, test contract, suite literals, budgets, and protocols are internally consistent and spec-time-measured; every literal I measured matched the frozen value exactly. Judgment calls made inside frozen discretion, itemized:

1. **`static ID id_wakeup` placement** (Law 1a leaves house-style choice): declared adjacent to the existing `static VALUE rb_IO_Event_Selector` / `static ID id_process_wait` block at selector.c:134-136 — before `Init_IO_Event_Selector` (:143) per the spec-time gotcha; interned immediately after `id_process_wait = rb_intern("process_wait")`. The `id_fileno`/`id_wait` static-ID precedent followed.
2. **New test placement**: appended as the LAST test inside `with "#wakeup"` (after "doesn't block when readying another fiber"), matching the frozen contract ("in the shared block's `with "#wakeup"` section").
3. **Law-2 `main.status` poll**: implemented as `main = Thread.current` captured in the test body + `sleep(0.001) until main.status == "sleep"` — the interruptable.rb:57 house pattern applied to the main test thread (it reports "sleep" while parked in the native select on every backend, including pure-ruby Select).
4. **selector.h NOT touched** (the primary `rb_funcall` idiom needs no declaration there) — the frozen boundary explicitly permits zero-change.
5. **Linux arms run as two sequential disposable container runs** (patched, then control) rather than interleaved inside one run — see LINUX RECORD, deviation note D1 (gem-home isolation makes per-arm floors the clean adaptation of the frozen Law-6 stop rule).
6. **Pre-protocol machinery smoke batches** (`P-R99`/`C-R99`, before the driver's `results.tsv` truncation): kept and disclosed in DARWIN PROTOCOL RECORD + ARTIFACT INDEX; their C-R99 firing JSON is a ring-MATCH control firing from the smoke batch, preserved at `scratch/firings/C-R99.json` (not counted in any VERDICT; protocol totals come exclusively from `scratch/results.tsv` R1-R3).

## THE FIX

Law 1, both halves, primary idioms (no fallback needed; selector.h untouched). Full diff = +30/−0 across three files (numstat: selector.c +7/−0, select.rb +3/−0, test/io/event/selector.rb +20/−0 — all inside the frozen budgets C ≤ +40, select.rb ≤ +8/−2, test ≤ +45/−2).

**selector.c (+7):**

```c
 static VALUE rb_IO_Event_Selector = Qnil;
 static ID id_process_wait;
+static ID id_wakeup;
```
```c
 	id_process_wait = rb_intern("process_wait");
+	id_wakeup = rb_intern("wakeup");
```
```c
 	queue_push(backend, waiting);
+	
+	// If the selector is currently blocked in a system call, wake it up so that the queued fiber is processed promptly. Otherwise, the entry may wait for the next unrelated wakeup (which may never come).
+	if (backend->blocked) {
+		rb_funcall(backend->self, id_wakeup, 0);
+	}
 }
```

Dispatch-idiom choice: **PRIMARY** (`rb_funcall(backend->self, id_wakeup, 0)`; the file-static `ID` interned in `Init_IO_Event_Selector`, exactly the `id_fileno`/`id_wait` precedent). Defense of the primary: spec-time-compiled and suite-green (Grounds probe 2); KQueue/EPoll/URing all define `wakeup` on the selector object, so the polymorphic Ruby dispatch reaches the right backend wakeup with zero new C surface — no selector.h change, no function pointer table, no signature change, `rb_define_method` set untouched. Compiles with **zero new warnings** (`bake build` log grep -ic warning = 0; preserved at report-time only as the gate outcome `build` ec=0 — the build log itself is /tmp-volatile by gate design; the gate re-runs clean).

Behavior when `blocked == 0` (reactor-side pushes, the hot path): unchanged — the gate is exactly `if (backend->blocked)`. kqueue.c/epoll.c/uring.c/pidfd.c byte-frozen (fix-shape gate: no backend file in the diff). No rig/tart/I9x/`build/` bytes in the tracked diff (fix-shape gate grep clean, re-verified by hand at report time).

**select.rb (+3):**

```ruby
 			# Append the given fiber into the ready list.
 			def push(fiber)
 				@ready.push(fiber)
+				
+				# If the selector is currently blocked, wake it up so that the fiber is resumed promptly:
+				wakeup
 			end
```

Same mechanism in the pure-ruby backend (Grounds: identical push/blocked/wakeup triad); `wakeup` returns true/false without raising; the method's return value stays unspecified (callers ignore it — the C `push` returns Qnil today).

## REGRESSION TEST

Law 2 contract, byte-exact description, in `test/io/event/selector.rb` inside the shared `Selector = Sus::Shared("a selector")` block's `with "#wakeup"` section (the +20 diff, verbatim):

```ruby
		it "wakes up when a fiber is pushed from another thread" do
			fiber = FakeFiber.new
			main = Thread.current
			
			thread = Thread.new do
				sleep(0.001) until main.status == "sleep"
				selector.push(fiber)
			end
			
			expect do
				selector.select(5)
			end.to have_duration(be < 1)
			
			selector.select(0)
			
			expect(fiber.count).to be == 1
		ensure
			thread.join
		end
```

Exactly 2 assertions per instantiation (duration + count); no skips, no backend guards — runs on EVERY backend (KQueue, Select, Debug on darwin; EPoll elsewhere). NO explicit `selector.wakeup` — that is the property under test. The `select(0)` leg exists because the wakeup returns the blocking select without flushing in-call (Grounds probe 4: the queued entry dispatches at the next select entry).

**RED on unpatched** (my test file overlaid on a pristine mktemp rsync of canon, unpatched C+Ruby, `bake build` in the copy): `110 passed 3 failed 5 skipped out of 118 total (308 assertions)`, ec=1 — all three darwin instantiations fail the duration leg at ~5.00 s vs the `be < 1` bound, and the failure output names the frozen description. Preserved verbatim: `scratch/logs/red-control.log` (selected lines):

```
110 passed 3 failed 5 skipped out of 118 total (308 assertions)
describe IO::Event::Selector::Select ... it wakes up when a fiber is pushed from another thread ...
	expect 5.0053600003011525 to be < 1  ✗ assertion failed test/io/event/selector.rb:164
describe IO::Event::Selector::KQueue ... ✗ 5.00094800023362 ...
describe IO::Event::Debug::Selector ...  ✗ 5.002121000085026 ...
```

(The count assertion passes on unpatched because `select(0)` after the 5 s expiry flushes the queued entry — the defect is the 5 s PARK, which is exactly what fails.)

**GREEN on patched**: file run `113 passed 5 skipped out of 118 total (308 assertions)` ec=0 (regression-green gate output, preserved in the SUITE RECORD below).

Determinism (Grounds GVL argument, restated from the frozen spec, not re-derived): the pusher's C `push` needs the GVL; the selecting thread releases it only inside `IO_Event_Selector_blocking_operation` AFTER `blocked = 1`; the select-entry flush covers the pre-entry case. The status-poll lands the push in the blocked window with a 5 s margin; bounded wall-time always (select(5)).

## SUITE RECORD

| Run | Command (cwd = lane tree) | Result |
|-----|---------------------------|--------|
| base (pre-edit) | `BUNDLE_GEMFILE=gems.rb bundle install --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build && BUNDLE_GEMFILE=gems.rb bundle exec sus` | `320 passed 21 skipped out of 341 total (1034 assertions)`, ec 0 |
| patched (full) | same | **`323 passed 21 skipped out of 344 total (1040 assertions)`**, ec 0 — growth exactly +3 runs / +6 assertions |
| patched (file) | `BUNDLE_GEMFILE=gems.rb bundle exec sus test/io/event/selector.rb` | `113 passed 5 skipped out of 118 total (308 assertions)`, ec 0 |
| build | `BUNDLE_GEMFILE=gems.rb bundle exec bake build` | ec 0, zero warnings, porcelain clean after (artifacts gitignored) |

Gate battery at the lane tree (all 11 extracted verbatim from the frozen ```gates block, run with cwd = lane worktree, 2026-10-31T03:4xZ):

| Gate | ec | Key output |
|------|----|-----------|
| build | 0 | BUILD_OK |
| suite | 0 | 323 passed 21 skipped out of 344 total (1040 assertions) / SUITE_OK |
| regression-green | 0 | 113 passed 5 skipped out of 118 total (308 assertions) / REGRESSION_GREEN_OK |
| regression-red-control | 0 | `control RED confirmed` (failure names the frozen description) / REGRESSION_RED_CONTROL_OK |
| deterministic-leg | **1** | FAIL at the control leg: `No such file or directory -- ../scratch/deterministic.rb` — **the frozen gate's own path bug** (CONCERN 1; deliverable proven by artifacts, supervisor ruling on record) |
| protocol-darwin-record | 0 | VERDICT: patched 0 firings / 300 iters; control 3 firings / 105 iters |
| protocol-linux-record | 0 | LINUX VERDICT: patched 0/300; control 2 firings |
| fix-shape | 0 | diff shape: C +7, select.rb +3/-0, test +20/-0 / FIX_SHAPE_OK |
| pr-body | 0 | PR body: ../../../build/land/io-event-pr-body-20261031T032858Z.md / PR_BODY_OK |
| scope | 0 | SCOPE_OK |
| container-preflight | 0 | CONTAINER_PREFLIGHT_OK |

10/11 GREEN; the 1 RED is CONCERN 1 (gate bug, not deliverable).

## DETERMINISTIC LEG

I91's `deterministic.rb` copied verbatim into lane scratch (read-only source, never edited). Recipe per the frozen Law 4 / path-gem arm recipe: scratch Gemfile (`source` + `gem "async", "2.46.0"` + `gem "io-event", path: <tree>`), `GEM_PATH` anchored on `Gem.default_dir`, `mkdir -p /tmp/i91-cycles` first, `-I<tree>/ext`, wait arg 2, output to LOG FILES (pipeline ec masking avoided; raw exit codes recorded here from the unpiped process).

| Arm | Tree | Boot line | Outcome line | raw ec |
|-----|------|-----------|--------------|--------|
| patched (LANE) | lane worktree, bake-built | `DETERMINISTIC_BOOT io-event=1.22.3 async=2.46.0 backend=IO::Event::Selector::KQueue` | `DELIVERED (a wake flushed the deferral — not the deterministic swallow)` | 1 (delivered) |
| control (CANON) | `repos/io-event` @ 6cc4bfd, bake-built | `DETERMINISTIC_BOOT io-event=1.22.3 async=2.46.0 backend=IO::Event::Selector::KQueue` | `SWALLOW_DETERMINISTIC cancel_returned=true cancelled_after=false ensure_ran=false target_alive=true` | 0 (swallow) |

Logs preserved: `scratch/logs/deterministic-patched.log`, `scratch/logs/deterministic-control.log`. Control re-run through the frozen gate's own command shape with `$S` absolute (CONCERN 1 evidence): `scratch/logs/deterministic-control-absolute-path.log` — same `SWALLOW_DETERMINISTIC`.

## DARWIN PROTOCOL RECORD

Machinery (adapted from I91, copied read-only then adapted): `scratch/repro.rb` + `scratch/classify_firing.rb` VERBATIM copies; `scratch/batch.sh` adapted (arms P/C, loaded-from asserted on BOTH arms, batch ids `P-R<n>`/`C-R<n>`, firing JSONs `firings/P-R<n>.json`/`firings/C-R<n>.json` preserved IMMEDIATELY + ring-classified by the I91 Law-2 classifier); `scratch/law5_state.rb` (new; the I92 stop-rule evaluator: REFUTED on any counted P firing; YES at P ≥ 300 zero-firing AND C ≥ 2 counted; ROT/CAP_ANOMALY at the 10-round cap); `scratch/driver.sh` (interleaved P/C rounds, continuous 8-way `ruby -e 'loop {}'` steal started before round 1, verified 8-alive per round, re-spawned if lapsed, killed on every exit path via trap, VERDICT writer). Arms: P = lane worktree (path-gem, `-I<wt>/ext`, gemhomeP); C = canon `repos/io-event` @ 6cc4bfd (path-gem, `-I<canon>/ext`, gemhomeC). Both arms WANT_PIN=1.22.3 + loaded-from-tree assertion + native-KQueue boot assertion in every batch log. NEVER nohup; foreground throughout.

Per-round table (protocol batches; `results.tsv` is the primary record):

| Arm | Batch | Pin / loaded_from (batch log line) | Iterations | First-firing iter | Wall | Ring class | Firing JSON |
|-----|-------|-----------------------------------|-----------|-------------------|------|-----------|-------------|
| P | P-R1 | 1.22.3 / …/build/I92-raise-fix-core/wt | 100 | clean (BATCH_CLEAN, ec 0) | 24 s | — | — |
| C | C-R1 | 1.22.3 / …/repos/io-event | 26 | 25 | 10 s | MATCH | firings/C-R1.json |
| P | P-R2 | 1.22.3 / …/build/I92-raise-fix-core/wt | 100 | clean (BATCH_CLEAN, ec 0) | 24 s | — | — |
| C | C-R2 | 1.22.3 / …/repos/io-event | 46 | 45 | 14 s | MATCH | firings/C-R2.json |
| P | P-R3 | 1.22.3 / …/build/I92-raise-fix-core/wt | 100 | clean (BATCH_CLEAN, ec 0) | 24 s | — | — |
| C | C-R3 | 1.22.3 / …/repos/io-event | 33 | 32 | 12 s | MATCH | firings/C-R3.json |

Every batch body carries `REPRO_BOOT io-event=1.22.3 async=2.46.0 backend=IO::Event::Selector::KQueue ruby=ruby 4.0.9 … tart_free=true spin_rate=…it/ms`. Zero anomalies; all control firings ring-MATCH (classifier outputs in each batch log). Stop rule settled at round 3.

**`scratch/VERDICT` (verbatim):**
```
verdict=PATCH_VERIFIED
patched_iterations=300
patched_firings=0
control_iterations=105
control_firings=3
rounds=3
```

Steal verification (`scratch/protocol.log`): started before round 1, 8/8 alive at start; 8/8 at every round start (loads 2.25→8.14 1-min avg across rounds); killed at protocol end (`steal killed at protocol end`).

Deviations / disclosures (itemize-and-defend):
- **D0 (smoke batches)**: before launching the driver I smoke-tested both arms once (`batch.sh P 99` / `batch.sh C 99`) — P: 100 iters clean 25 s; C: fired iter 32, ring-MATCH, preserved `firings/C-R99.json` (+ logs `P-R99.log/.body`, `C-R99.log/.body`). The driver then truncated `results.tsv` per its frozen header-reset, so R99 TSV rows are not in the protocol record by design; the artifacts remain for inspection. Not counted anywhere.
- The driver's stealer cleanup prints `Killed: 9` lines from the shell job tracker on the exit path (expected kill -9 of the 8 stealers; visible in the session transcript, harmless).

## LINUX RECORD

Recipe (adapted from I91's pair, both in `scratch/linux/`, re-runnable verbatim by the judge): `run_linux.sh` (host: preflight, refresh of the disposable patched-source copy `scratch/linux/patched-io-event/` = rsync of the lane tree minus .git/darwin build artifacts, image inspect, TWO sequential `container run --rm` arms, each mounting ONLY lane scratch — `/work` read-only, `scratch/linux/results` read-write at `/results`; NEVER the repo, NEVER the worktree) + `inner.sh <patched|control>` (inside: env record, install, WANT_PIN=1.22.3 + loaded-from + BACKEND=EPoll assertions on every batch, 8-way IN-CONTAINER steal with trap cleanup, 100-iter batches under 300 s watchdogs, per-arm stop floors, firing JSONs via the mount as `firings/P-R*.json`/`firings/C-R*.json`).

- **Patched arm**: disposable copy → /tmp inside → signing metadata (`spec.cert_chain`/`spec.signing_key`) stripped from THE DISPOSABLE COPY ONLY (deviation D2 below) → `gem build io-event.gemspec` → `gem install --local ./io-event-1.22.3.gem --no-document` — the epoll native ext compiled FROM SOURCE in-container (build log preserved: `linux/results/build-io-event.log`, carries `Building native extensions. This could take a while...` + `Successfully installed io-event-1.22.3`).
- **Control arm**: `gem install io-event -v 1.22.3 --no-document` from rubygems (== canon bytes per the frozen spec decision; the image pre-ships NO io-event — probed fresh container: empty `gem list io-event`) + async 2.46.0.

Per-batch table (`linux/results/results.tsv` primary):

| Arm | Batch | Pin / loaded_from | Iterations | First-firing iter | Wall | Ring class | Firing JSON |
|-----|-------|-------------------|-----------|-------------------|------|-----------|-------------|
| P | P-R1 | 1.22.3 / /usr/local/bundle/gems/io-event-1.22.3 | 100 | clean (ec 0) | 26 s | — | — |
| P | P-R2 | 1.22.3 / same | 100 | clean (ec 0) | 26 s | — | — |
| P | P-R3 | 1.22.3 / same | 100 | clean (ec 0) | 27 s | — | — |
| C | C-R1 | 1.22.3 / /usr/local/bundle/gems/io-event-1.22.3 | 36 | 35 | 12 s | MATCH | firings/C-R1.json |
| C | C-R2 | 1.22.3 / same | 22 | 21 | 10 s | MATCH | firings/C-R2.json |

Every batch log carries `REPRO_BOOT io-event=1.22.3 async=2.46.0 backend=IO::Event::Selector::EPoll ruby=ruby 4.0.9 … [aarch64-linux] tart_free=true spin_rate=…it/ms` + the pin probe line. All control firings ring-MATCH. Steal: 8-way in-container, started/killed per arm (`linux/results/linux-protocol.log`).

**`scratch/linux/VERDICT` (verbatim):**
```
verdict=PATCH_VERIFIED
image=docker.io/library/ruby:4.0 digest=sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b
ruby=ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [aarch64-linux]
patched_iterations=300
patched_firings=0
control_iterations=58
control_firings=2
```

Image digest identical to the Grounds probe 6 record. In-container kernel 6.18.15 aarch64, nproc=5 (`linux/results/environment.txt`).

Deviations (itemize-and-defend):
- **D1 (two sequential container runs, not in-container interleaving)**: the two arms install the same gem version (1.22.3) into the same in-container gem home; one run cannot hold both without GEM_HOME isolation tricks. Law 6 freezes per-arm batch shape/watchdogs/classification/stop rule and the `C-*.json` naming — all preserved — and does not freeze linux-side interleaving (that is Law 5's darwin discipline). Arms ran back-to-back, same host, same session, same image, no other heavy work; gem shadowing is structurally impossible this way, which the loaded-from assertions corroborate.
- **D2 (signing metadata stripped from the disposable copy)**: `gem build io-event.gemspec` on an unmodified copy FAILS in-container — `Errno::ENOENT: No such file or directory @ rb_sysopen - /root/.gem/socketry-release.pem` (Gem::Security::Signer#initialize; captured in `linux/run_linux.log` from the probe run). The upstream release signing key cannot and must not exist in a disposable container. The strip touches the disposable scratch copy ONLY; the tracked gemspec is byte-untouched. The frozen recipe's build commands (`gem build` + `gem install --local`) run literally.
- The patched-source copy refresh (`rsync --delete`) runs host-side on every `run_linux.sh` invocation, so a judge re-run measures the current lane tree bytes.

## PR BODY

Path: `build/land/io-event-pr-body-20261031T032858Z.md` — the ONLY `io-event-pr-body-*.md` in `build/land/` (verified: glob returns exactly one). Copy for the ARTIFACT INDEX: `scratch/pr-body-final.md`.

Frozen Law-7 inventory checklist:

| # | Item | Present |
|---|------|---------|
| 1 | Title + one-paragraph summary (unwoken ready-queue deferral behind a parked selector; fix = wake on push when blocked) | ✓ |
| 2 | Mechanism line-level (`IO_Event_Selector_raise` selector.c:320 → refused cross-thread → `Cancel::Later` via `Scheduler#push` → `IO_Event_Selector_ready_push` selector.c:323 without wakeup → parked for the target's own park; `blocked` documented purpose selector.h:99-101) | ✓ |
| 3 | Both-file diff summary (selector.c ready_push; select.rb push), no API change, no behavior change outside the swallow window | ✓ |
| 4 | Regression test (byte-exact description) + RED/GREEN evidence | ✓ |
| 5 | Dual-platform control-vs-patched table (darwin AND linux, iterations/firings/rates) + deterministic before/after (`SWALLOW_DETERMINISTIC` → `DELIVERED`) | ✓ |
| 6 | `<ISSUE-NUMBER>` placeholder (no fabricated number) + dossier reference (`build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`) + ENTRY 1 report (`build/I91-raise-mechanism/report.md`) | ✓ |
| 7 | `Select::Waiter` caveat (I91 verdict ruling #4, mandatory; fix covers BOTH C backends and pure-ruby Select) | ✓ |
| 8 | 1.22.1 ≡ 1.22.3 note (raise path byte-identical across A/B pins; darwin rates 3/83 vs 3/91) | ✓ |
| 9 | House honesty: no claim async changes; async-side alternatives as discussion only | ✓ |

## ENVIRONMENT

- Host: macOS 26.7.1 (arm64-darwin25), 16 cores, 128 GB; `ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM` (ambient mise). Load averages: darwin protocol rounds 2.25 / 5.81 / 8.14 (1-min, under the 8-way steal); at report time 1.54 2.23 2.64.
- Gem versions per arm (all asserted in preserved logs):
  - darwin P: io-event **1.22.3** loaded from the lane worktree (path gem + `-I<wt>/ext`) + async 2.46.0 (scratch GemfileP/gemhomeP).
  - darwin C: io-event **1.22.3** loaded from `repos/io-event` (path gem + `-I<canon>/ext`) + async 2.46.0 (scratch GemfileC/gemhomeC).
  - linux P: io-event **1.22.3** installed from the in-container `gem build` of the lane source (`/usr/local/bundle/gems/io-event-1.22.3`) + async 2.46.0.
  - linux C: io-event **1.22.3** from rubygems (`/usr/local/bundle/gems/io-event-1.22.3`) + async 2.46.0.
  - deterministic/red-control legs: same path-gem recipes; boot lines record io-event=1.22.3 async=2.46.0 backend=KQueue (all four logs preserved).
- Container: Apple `container` CLI 1.5.0, system running; image `docker.io/library/ruby:4.0` digest `sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b` (== Grounds probe 6); in-container `ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [aarch64-linux]`, kernel 6.18.15 aarch64, nproc=5; mounts: scratch → /work (ro), scratch/linux/results → /results (rw).
- Steal verification: darwin — 8/8 `ruby -e 'loop {}'` stealers alive at protocol start and at every round start, killed on every exit path (`scratch/protocol.log`); linux — 8-way IN-CONTAINER per arm, started/killed per arm (`scratch/linux/results/linux-protocol.log`).

## ARTIFACT INDEX

| Artifact | One line |
|----------|----------|
| `scratch/repro.rb` | I91's Law-1 rig, VERBATIM copy (WANT_PIN/FIRING_JSON/REPRO_BOOT/BATCH_CLEAN/FIRING contract) |
| `scratch/deterministic.rb` | I91's deterministic swallow, VERBATIM copy (the Law-4 seed) |
| `scratch/classify_firing.rb` | I91's Law-2 ring classifier, VERBATIM copy (exit 0 MATCH / 1 ANOMALY / 2 malformed) |
| `scratch/batch.sh` | I92 batch runner: arms P/C, pin+loaded-from assertions BOTH arms, 300 s watchdog, immediate firing preservation, TSV record |
| `scratch/law5_state.rb` | I92 stop-rule evaluator (REFUTED / YES / ROT / CAP_ANOMALY / NO) |
| `scratch/driver.sh` | interleaved P/C rounds under 8-way steal, traps, VERDICT writer |
| `scratch/GemfileP` / `GemfileC` (+ `.lock`) | path-gem arm recipes (lane worktree / canon) |
| `scratch/gemhomeP/` / `gemhomeC/` | scratch GEM_HOMEs anchored on Gem.default_dir |
| `scratch/results.tsv` | darwin protocol records, 6 batches (P-R1..3, C-R1..3) |
| `scratch/protocol.log` | darwin protocol log (steal verification 8/8, per-round state, stop-rule trace, VERDICT write) |
| `scratch/VERDICT` | darwin verdict: PATCH_VERIFIED, P 0/300, C 3/105, rounds=3 |
| `scratch/logs/P-R1..3.log` + `.body`, `C-R1..3.log` + `.body` | per-batch logs (pin/loaded-from lines, REPRO_BOOT, TALLY, classification) + raw bodies |
| `scratch/logs/P-R99.log` + `.body`, `C-R99.log` + `.body` | pre-protocol machinery smoke batches (disclosure D0) |
| `scratch/firings/C-R1.json`, `C-R2.json`, `C-R3.json` | preserved darwin control firing rings (all ring-MATCH) |
| `scratch/firings/C-R99.json` | smoke-batch control firing (ring-MATCH; not counted in any VERDICT) |
| `scratch/logs/red-control.log` | RED evidence: my test file on unpatched canon overlay — 110 passed 3 failed 5 skipped out of 118 |
| `scratch/logs/deterministic-patched.log` | LANE tree → `DELIVERED` (raw ec 1) + DETERMINISTIC_BOOT |
| `scratch/logs/deterministic-control.log` | CANON → `SWALLOW_DETERMINISTIC` (raw ec 0) + DETERMINISTIC_BOOT |
| `scratch/logs/deterministic-control-absolute-path.log` | the frozen gate's control leg re-run verbatim with `$S` absolute → `SWALLOW_DETERMINISTIC` (CONCERN 1 evidence) |
| `scratch/linux/run_linux.sh` | host recipe (verbatim judge re-runnable): preflight, copy refresh, 2 container arms, VERDICT merge |
| `scratch/linux/inner.sh` | in-container runner (patched/control modes): build-or-install, assertions, steal, batches, per-arm state |
| `scratch/linux/patched-io-event/` | disposable patched-source copy (refreshed per run by run_linux.sh; darwin build artifacts excluded) |
| `scratch/linux/VERDICT` | linux verdict: PATCH_VERIFIED + image digest + in-container ruby + P 0/300 + C 2/58 |
| `scratch/linux/image-inspect.txt` | image tag + digest record |
| `scratch/linux/run_linux.log` | host-side leg log incl. the signing-key ENOENT probe evidence (D2) |
| `scratch/linux/results/image.txt` | image + digest (verbatim fields) |
| `scratch/linux/results/environment.txt` | per-arm in-container ruby/uname/nproc |
| `scratch/linux/results/build-io-event.log` | patched gem built in-container, epoll ext from source ("Building native extensions…", "Successfully installed io-event-1.22.3") |
| `scratch/linux/results/build-control.log` | control arm rubygems install log |
| `scratch/linux/results/results.tsv` | linux per-batch records (P-R1..3, C-R1..2) |
| `scratch/linux/results/linux-protocol.log` | in-container steal + stop-rule trace |
| `scratch/linux/results/patched.state` / `control.state` | per-arm floors (ok=YES iters=300 firings=0 / ok=YES iters=58 firings=2) |
| `scratch/linux/results/logs/*.log` + `.body` | linux batch logs (REPRO_BOOT backend=EPoll, pin lines) + raw bodies |
| `scratch/linux/results/firings/C-R1.json`, `C-R2.json` | preserved linux control firing rings (both ring-MATCH) |
| `scratch/pr-body-final.md` | copy of the final PR body (Law 7 index copy) |
| `build/land/io-event-pr-body-20261031T032858Z.md` | the PR body (exactly one `io-event-pr-body-*.md` at report time) |
| `build/I92-raise-fix-core/report.md` | this report |

## Scope-zero end-state (report time)

Lane worktree: HEAD `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8`, NO commits, nothing staged, tracked diff = exactly `ext/io/event/selector/selector.c` (+7), `lib/io/event/selector/select.rb` (+3), `test/io/event/selector.rb` (+20); `ext/io/event/selector/selector.h` untouched (primary idiom). Canon `repos/io-event` clean at `6cc4bfd…`; `repos/tart` tracked-frozen at `48c34de5…` (standing `t90*` untracked only); both socketry clones at their Grounds SHAs, clean. No pushes, no `gh`, no branches, no host config changes; container images left in place (sanctioned). Tracked diff contains zero `tart`/`I91`/`I92`/`build/` bytes (fix-shape gate + manual grep).

```acceptance-report
{
  "criteriaSatisfied": [
    {
      "id": "criterion-1",
      "status": "satisfied",
      "evidence": "Concise result: all seven deliverables landed and measured — fix (selector.c +7, select.rb +3, primary rb_funcall idiom, zero warnings), regression test (+20, byte-exact description, 2 assertions, every backend), suite 323/21/344 (1040) GREEN, deterministic leg flipped both directions, darwin PATCH_VERIFIED (P 0/300, C 3/105 ring-MATCH), linux PATCH_VERIFIED (P 0/300, C 2/58 ring-MATCH), PR body with the full 9-item inventory. Residual risks: (1) the frozen deterministic-leg gate has a latent relative-path bug un-GREEN-able at the lane worktree (judge-time cwd) — deliverable proven by preserved artifacts, supervisor ruled gate-stays-frozen + document + judge rules intent-vs-text; (2) linux arms ran as two sequential disposable runs rather than in-container interleaved (deviation D1, disclosed); (3) signing metadata stripped from the disposable in-container gemspec copy only (deviation D2, tracked gemspec untouched)."
    }
  ],
  "changedFiles": [
    "build/I92-raise-fix-core/wt/ext/io/event/selector/selector.c",
    "build/I92-raise-fix-core/wt/lib/io/event/selector/select.rb",
    "build/I92-raise-fix-core/wt/test/io/event/selector.rb",
    "build/I92-raise-fix-core/scratch/** (protocol machinery, logs, firings, verdicts, recipes)",
    "build/I92-raise-fix-core/report.md",
    "build/land/io-event-pr-body-20261031T032858Z.md"
  ],
  "testsAddedOrUpdated": [
    "build/I92-raise-fix-core/wt/test/io/event/selector.rb — it \"wakes up when a fiber is pushed from another thread\" in the shared Selector block's with \"#wakeup\" section"
  ],
  "commandsRun": [
    {
      "command": "BUNDLE_GEMFILE=gems.rb bundle exec bake build && BUNDLE_GEMFILE=gems.rb bundle exec sus (lane tree)",
      "result": "passed",
      "summary": "build ec 0 zero warnings; suite 323 passed 21 skipped out of 344 total (1040 assertions)"
    },
    {
      "command": "BUNDLE_GEMFILE=gems.rb bundle exec sus test/io/event/selector.rb",
      "result": "passed",
      "summary": "113 passed 5 skipped out of 118 total (308 assertions)"
    },
    {
      "command": "regression-red-control overlay: lane test file on pristine canon rsync copy",
      "result": "passed",
      "summary": "110 passed 3 failed 5 skipped out of 118 total; all 3 darwin instantiations fail the duration leg at ~5.0s; failure names the frozen description"
    },
    {
      "command": "deterministic.rb via path-gem recipe, both trees",
      "result": "passed",
      "summary": "LANE DELIVERED (ec 1); CANON SWALLOW_DETERMINISTIC (ec 0); boot lines backend=KQueue io-event=1.22.3"
    },
    {
      "command": "scratch/driver.sh (interleaved P/C rounds, 8-way steal)",
      "result": "passed",
      "summary": "PATCH_VERIFIED at round 3: P 300 iters 0 firings; C 3 counted ring-MATCH firings / 105 iters"
    },
    {
      "command": "scratch/linux/run_linux.sh (two disposable container arms)",
      "result": "passed",
      "summary": "PATCH_VERIFIED: P 300 iters 0 firings (EPoll compiled from source in-container); C 2 counted ring-MATCH firings / 58 iters"
    },
    {
      "command": "frozen 11-gate battery at the lane worktree (extracted verbatim from architecture/I92-raise-fix.md)",
      "result": "passed",
      "summary": "10/11 GREEN; deterministic-leg RED solely on the gate's own relative-path bug (control leg cd's to canon then resolves S=../scratch); gate's patched leg passes; control leg with S absolute prints SWALLOW_DETERMINISTIC"
    },
    {
      "command": "scope verification: git rev-parse/status at worktree, canon, tart, both socketry clones",
      "result": "passed",
      "summary": "worktree HEAD 6cc4bfd, 3-file diff, nothing staged; canon clean; tart 48c34de t90-only; clones at Grounds SHAs clean"
    }
  ],
  "validationOutput": [
    "suite: 323 passed 21 skipped out of 344 total (1040 assertions) — growth exactly +3/+6 over base 320/21/341 (1034)",
    "file: 113 passed 5 skipped out of 118 total (308 assertions)",
    "red-control: 110 passed 3 failed 5 skipped out of 118 total (308 assertions)",
    "fix-shape: diff shape: C +7, select.rb +3/-0, test +20/-0 (budgets C<=+40, ruby<=+8/-2, test<=+45/-2)",
    "scratch/VERDICT: verdict=PATCH_VERIFIED patched_iterations=300 patched_firings=0 control_iterations=105 control_firings=3 rounds=3",
    "scratch/linux/VERDICT: verdict=PATCH_VERIFIED image=docker.io/library/ruby:4.0 digest=sha256:dd87233ce44e8362fed00a1fd590c01e3dd8f8eb0001ea4a2c8a071388e9185b ruby=4.0.9 aarch64-linux patched_iterations=300 patched_firings=0 control_iterations=58 control_firings=2"
  ],
  "residualRisks": [
    "frozen deterministic-leg gate cannot pass at the lane worktree (its own relative-path bug, CONCERN 1) — judge must rule intent-vs-text using the preserved artifacts",
    "linux arms sequential not interleaved (D1) and in-container signing strip on the disposable copy (D2) — both itemized-and-defended in the report",
    "pre-protocol smoke batch artifacts (R99, incl. firings/C-R99.json) retained and disclosed; excluded from all VERDICT counts by design"
  ],
  "noStagedFiles": true,
  "diffSummary": "io-event lane tree, uncommitted on 6cc4bfd: selector.c +7 (blocked-gated rb_funcall wakeup in IO_Event_Selector_ready_push via static id_wakeup interned in Init), select.rb +3 (Select#push calls wakeup after enqueue), test/io/event/selector.rb +20 (the frozen regression test, shared examples, every backend); selector.h untouched; kqueue/epoll/uring/pidfd byte-frozen; zero tracked bytes outside the four-path touch set",
  "reviewFindings": [
    "blocker (gate, not deliverable): architecture/I92-raise-fix.md AC block, deterministic-leg gate lines 'S=../scratch' + '(cd \"$CANON\" && … ruby \"$S/deterministic.rb\")' — relative S breaks at the lane-worktree cwd; evidence scratch/logs/deterministic-control-absolute-path.log",
    "no blockers in the deliverable diff"
  ],
  "manualNotes": "Supervisor ruling on record (after one timeout + retry): gate stays frozen; report documents; STATUS COMPLETE_WITH_CONCERNS; judge rules intent-vs-text. All 10 other frozen gates GREEN at the lane tree. PR body is the only io-event-pr-body-* in build/land. The judge may re-run scratch/driver.sh and scratch/linux/run_linux.sh verbatim (run_linux.sh refreshes the patched-source copy from the lane tree on each invocation).",
  "notes": ""
}
```

## Verdict

# Verdict — I92 raise-fix (lane core)

- **Disagreement rulings** —
  - **CONCERN 1 (escalated mid-run, supervisor ruling on record): the frozen `deterministic-leg` gate has a relative-path bug — `S=../scratch` is resolved after `(cd "$CANON" && …)` for the control leg, so at the lane-worktree cwd it resolves to `space/repos/scratch` → LoadError.** Ruling: **ACCEPT — judge on intent.** The gate text is defective (latent at rehearsal: at the rehearse cwd the gate died earlier on its declared absent-deliverable leg, so the buggy line never ran). The gate's *intent* (AC4: patched tree prints `DELIVERED`, unpatched canon prints `SWALLOW_DETERMINISTIC`, both with `DETERMINISTIC_BOOT io-event=1.22.3 … backend=KQueue`) is satisfied and **judge-verified fresh this session**: I re-ran both arms myself with `$S` at its intended absolute path — lane → `DELIVERED`, canon → `SWALLOW_DETERMINISTIC cancel_returned=true cancelled_after=false ensure_ran=false` (judge logs `/tmp/t92judge.*`), matching the builder's preserved logs (`scratch/logs/deterministic-{patched,control,control-absolute-path}.log`) byte-for-byte on outcome. In the failed cold gate run, the gate's own patched leg passed (the run reached the control leg before dying). Per the supervisor ruling the frozen text stands unamended; the defect is recorded here and in the builder report, never silently re-frozen.
  - **Grounds open question 1 (the spec's Select-backend scope extension beyond the plan's letter "minimal fix in the shared C path"):** **ACCEPT.** Same mechanism source-cited in `select.rb` (`push` enqueues without waking; parks with `@blocked = true`); I89's firing legs carry the `Select::Waiter` caveat the owner must disclose; Select is the only backend on Windows CI; the shared regression test cannot be GREEN everywhere otherwise. One fix shape, two symmetric halves — not a drive-by. The plan's adversarial-review checkpoint is discharged here: uncontested after review.
  - **Grounds open question 2 (dispatch idiom):** builder used the frozen PRIMARY `rb_funcall(backend->self, id_wakeup, 0)`; no fallback defense required. **N/A — primary confirmed in the diff** (`static ID id_wakeup` interned in `Init_IO_Event_Selector`, gated on `backend->blocked`, one call site).
  - **Deviation D1 (linux arms as two sequential disposable container runs, not in-container interleaved):** **ACCEPT.** Law 6 freezes per-arm batch shape/watchdogs/classification/stop rule and the `C-*.json` naming — all preserved; interleaving is Law 5's darwin discipline. Same-version gem-home collision makes single-run interleave structurally impossible without isolation hacks; arms ran back-to-back, same host/session/image, loaded-from assertions corroborate no shadowing.
  - **Deviation D2 (signing metadata stripped from the disposable in-container gemspec copy only):** **ACCEPT.** `gem build` fails in-container on the absent upstream signing key; the tracked gemspec is byte-untouched; the strip is confined to the scratch copy the recipe itself creates.
  - **Disclosure D0 (pre-protocol smoke batches P-R99/C-R99 retained, C-R99 ring-MATCH firing preserved but not counted in any VERDICT):** **ACCEPT.** Honest disclosure; protocol totals come exclusively from `results.tsv` R1–R3; the smoke firing only strengthens the rig-still-reproduces evidence.
  - Builder PHASE 0 disagreements with the frozen spec: **none declared**; all frozen Grounds facts re-verified MATCH at the tree. Judgment calls 1–4 (static-ID placement before `Init_IO_Event_Selector`, test appended last in `with "#wakeup"`, `main.status` poll per the interruptable.rb house pattern, selector.h untouched) are inside frozen discretion — **ACCEPT**.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze: `architect verify raise-fix` PASS (frozen sections untouched, no builder commits, scratch report exists, in-bounds); `git diff eb48d8a HEAD -- architecture/I92-raise-fix.md` empty apart from the appended Builder Prompt/Report (append-only sections); `git -C build/I92-raise-fix-core/wt log 6cc4bfd..` empty (lanes commit nothing); lane HEAD = `6cc4bfd62bea33f7b35726b71e4ab698051bdbf8` with exactly the 3 expected modified files, nothing staged.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | `build` PASS, `fix-shape` PASS cold (diff: C +7, select.rb +3/−0, test +20/−0 — budgets C≤+40 / ≤+8−2 / ≤+45−2). Judge-read diff: exactly the Law-1 frozen shape — blocked-gated `rb_funcall(backend->self, id_wakeup, 0)` after `queue_push` in `IO_Event_Selector_ready_push`; `Select#push` calls `wakeup` after enqueue; selector.h untouched; kqueue/epoll/uring/pidfd byte-frozen; no `rb_define_method` delta; no rig/tart/I9x/`build/` bytes | Spec Law 0/1 | **PASS** |
| AC2 | `regression-green` PASS (113 passed 5 skipped out of 118 total), `regression-red-control` PASS cold (mktemp overlay on unpatched canon: ec≠0, `110 passed 3 failed …`, failure names the frozen description). Byte-exact `it "wakes up when a fiber is pushed from another thread"` in the shared block's `with "#wakeup"`; exactly 2 assertions; every backend, no guards | Spec Law 2 | **PASS** |
| AC3 | `suite` PASS cold: `323 passed 21 skipped out of 344 total`, ec=0 — growth over base exactly +3 | Spec Law 3 | **PASS** |
| AC4 | `deterministic-leg` gate FAIL on the gate's own relative-path bug (CONCERN 1, ruled ACCEPT on intent above). Deliverable proven: builder logs + **judge's fresh re-run of both arms** → lane `DELIVERED`, canon `SWALLOW_DETERMINISTIC`, boot lines `io-event=1.22.3 async=2.46.0 backend=IO::Event::Selector::KQueue`; `deterministic.rb` verified byte-identical to the I91 source | Spec Law 4 | **PASS** |
| AC5 | `protocol-darwin-record` PASS cold: VERDICT `PATCH_VERIFIED`, patched 0 firings / 300 iters, control 3 ring-MATCH firings / 105 iters / rounds=3. Spot-verified: `results.tsv` 6 rows consistent; 3 control firing JSONs well-formed ring-bearing (iters 25/45/32); `protocol.log` steal 8/8 at every round start, killed at end; batch logs carry `loaded_from=` (wt vs canon) + `backend=KQueue` + pin 1.22.3 lines | Spec Law 5 | **PASS** |
| AC6 | `protocol-linux-record` PASS + `container-preflight` PASS cold: linux VERDICT `PATCH_VERIFIED`, patched 0/300, control 2 ring-MATCH / 58 iters; image digest == Grounds probe 6 (`sha256:dd87…9185b`); in-container ruby 4.0.9 aarch64-linux; epoll ext compiled from source in-container (`build-io-event.log`: "Building native extensions…" / "Successfully installed io-event-1.22.3"); EPoll boot lines; in-container 8-way steal started/killed per arm; re-runnable recipe preserved | Spec Law 6 | **PASS** |
| AC7 | `pr-body` PASS cold; architect-read of `build/land/io-event-pr-body-20261031T032858Z.md`: all 9 Law-7 items present — line-level mechanism (selector.c:320/:323, selector.h:99-101), two-file diff summary, byte-exact test description + RED/GREEN evidence, dual-platform control-vs-patched table + deterministic before/after, `<ISSUE-NUMBER>` placeholder (no fabrication), dossier + ENTRY 1 references, the mandatory `Select::Waiter` caveat, the 1.22.1 ≡ 1.22.3 note, async-side alternatives as discussion only. Exactly one `io-event-pr-body-*.md` in `build/land/` | Spec Law 7 | **PASS** |
| AC8 | `scope` PASS cold; `architect verify` PASS: zero commits, zero out-of-touch-set changes, canon clean at `6cc4bfd…`, tart frozen at `48c34de5…`, both socketry clones untouched at Grounds SHAs, space-tree writes confined to the lane paths + the one PR body; no pushes/`gh`/upstream interaction | Spec Law 0/8 | **PASS** |

- **Iteration** — **CONTINUE.** 8/8 ACs PASS (7 by cold gates, AC4 by judge-fresh evidence under the intent ruling on the defective frozen gate text). The diff is byte-faithful to the frozen Law-1/Law-2 shape, both platforms PATCH_VERIFIED with live ring-MATCH control arms, and the PR body is file-ready. The single decisive reason: the fix cures the deterministic swallow on demand (judge re-ran it) while the unpatched control still swallows — the exact property the whole program exists to prove.
