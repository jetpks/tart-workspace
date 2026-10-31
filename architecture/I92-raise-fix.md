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
(one file; the lane also copies it into its scratch for the ARTIFACT
INDEX). Frozen inventory, every item present:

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
`architect rehearse raise-fix` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze raise-fix` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse raise-fix` — before the freeze, while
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
subsection per lane. A copy is written to build/I92-raise-fix-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section raise-fix prompt --append --lane <lane> --from build/I92-raise-fix-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I92-raise-fix-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence raise-fix --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section raise-fix verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify raise-fix`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
