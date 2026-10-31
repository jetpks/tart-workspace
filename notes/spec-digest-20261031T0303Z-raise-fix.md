# Spec digest — I92 raise-fix (2026-10-31T0303Z)

Facts for the next spec / the judge / the driver. No narrative.

## The frozen iteration

- Iteration: `raise-fix` (ordinal 92), arch file
  `architecture/I92-raise-fix.md`, freeze SHA
  **`eb48d8a244db2edd0bccc1899c3871cb943f7783`** (the Builder Prompt
  commit; the frozen region is unchanged from the Law-7 amendment
  `e4974f4`; freeze-record commit `6f30e35` "I92: record freeze sha",
  working tree clean after).
- space.yaml: verdict pending, ONE lane `core` (repo **io-event**),
  touch set = the four repo paths
  (`ext/io/event/selector/selector.c`,
  `ext/io/event/selector/selector.h` [fallback idiom only],
  `lib/io/event/selector/select.rb`, `test/io/event/selector.rb`)
  + space-tree paths (`build/I92-raise-fix-core/scratch/**`,
  `build/I92-raise-fix-core/report.md`,
  `build/land/io-event-pr-body-*.md`).
- Plan: `notes/plan-20261030T181034Z-io-event-raise-patch.md`
  ENTRY 2 of 2 — THE LAST ENTRY. Upstream-ready fix per the I91
  caught mechanism (unwoken `Cancel::Later` deferral behind a parked
  selector; blocked-gated wakeup in `IO_Event_Selector_ready_push`).
  Landing branch: **`project/io-event-raise-patch`** on the fork —
  the lane record's `integration_branch` is EMPTY in the frozen
  lanes block; the driver sets it at provision/integration (I86
  precedent: the tooling normalizes — the driver should verify the
  lane record reads `project/io-event-raise-patch`, NOT the
  space-wide `project/pi-port`). No pushes — the owner pushes and
  files the PR.
- Arch file: Grounds / Specification (Laws 0–8) / AC (8 ACs +
  declared-states preamble) + a frozen 11-gate bespoke ```gates
  block (era prefix t92, mktemp-only scratch).

## The rehearsal vector (the fresh stamp)

Rehearsal #2 (the operative one, after the Law-7 amendment;
transcript
`build/rehearse/I92-raise-fix-20261030T210218.318143.md`): **3 GREEN /
8 RED** — exactly the frozen preamble. GREEN: `build`, `scope`,
`container-preflight`. RED ×8, each on its DECLARED leg (verified
line-by-line in the transcript): `suite` (greps the PATCHED literal
323/21/344; base prints 320/21/341), `regression-green` +
`regression-red-control` (test absent), `deterministic-leg` (lane
scratch absent), `protocol-darwin-record` (VERDICT absent),
`protocol-linux-record` (recipe absent), `fix-shape` (no diff),
`pr-body` (glob absent). Rehearsal #1 (`…205919.633412.md`) preceded
the Law-7 one-file clause; identical vector. The static-analyzer
notes ("no path operand", "unsupported flag(s): v", "unresolved
shell variable") are the known grep-analyzer limits vs pipelines +
dual-tree path fallbacks (I91 precedent) — informational.

## Spec-time measurements the judge relies on (made this session, 2026-10-30)

- Base re-verified: `repos/io-event` @ `6cc4bfd…` clean; suite
  **320 passed / 21 skipped / 341 total (1034 assertions)**; build
  ~5 s; porcelain clean after `bake build`.
- **The exact frozen fix+test were applied to a disposable rsync
  copy of canon (`/tmp/t92probe.M6CYxB`) and measured BOTH ways** —
  the frozen literals are measurements, not extrapolations:
  - Test WITHOUT fix: `sus test/io/event/selector.rb` →
    `110 passed 3 failed 5 skipped out of 118 total`; all 3 darwin
    instantiations (KQueue, Select, Debug) fail the duration
    assertion at ~5.002 s vs `be < 1`; the failure output NAMES the
    frozen description. Wall ~16 s.
  - Test WITH fix (C: `static ID id_wakeup` interned in
    `Init_IO_Event_Selector` + `if (backend->blocked)
    rb_funcall(backend->self, id_wakeup, 0);` after `queue_push` in
    `ready_push`; Ruby: `Select#push` calls `wakeup` after
    `@ready.push(fiber)`): file green `113 passed 5 skipped out of
    118 total (308 assertions)`; full suite **`323 passed 21 skipped
    out of 344 total (1040 assertions)`** — growth exactly +3 runs /
    +6 assertions.
  - I91 `deterministic.rb`: patched copy → `DELIVERED`; canon →
    `SWALLOW_DETERMINISTIC` (exit 0). Control and cure both measured.
- darwin `IO::Event::Selector.constants` = `[:KQueue, :Select]`
  (probed); the shared `Selector` block is instantiated at
  test/io/event/selector.rb:1051 (constants loop) + :1069
  (`Debug::Selector`) → +3 runs per new shared-block test.
- **GVL determinism argument (spec-verified):** the pushing thread's
  C push needs the GVL; the selecting thread releases it only inside
  `IO_Event_Selector_blocking_operation` AFTER `blocked = 1`
  (selector.c:37-60); the flush at select entry (kqueue.c:1057)
  covers the pre-entry case. `sleep(0.001) until main.status ==
  "sleep"` is the house pattern (interruptable.rb:57).
- **The wakeup returns but does NOT flush in-call** (kqueue.c
  1045-1104): the queued entry is dispatched at the NEXT select
  entry — the test's `select(0)` + `fiber.count == 1` leg exists
  for this reason.
- **Probe gotcha (fixed in-flight, recorded for the builder):**
  `static ID id_wakeup;` must be declared BEFORE
  `Init_IO_Event_Selector` (selector.c:143) — first probe attempt
  declared it lower and failed `use of undeclared identifier`.
- **Pipeline ec trap:** `deterministic.rb` exits 0 on SWALLOW, 1 on
  DELIVERED; `ruby … | tail` reports tail's ec. Gates redirect to
  log files and grep the lines.
- Sus failure summary shape (gate-grep dependency): line 1 =
  `110 passed 3 failed 5 skipped out of 118 total (308 assertions)`;
  failing test descriptions appear in the failure listing.

## The frozen decisions (one-line reasons)

- **Fix shape = guarantee-delivery, blocked-gated wakeup in
  `ready_push`** — I91's recommendation; invalidate-stale-entry
  rejected against the caught mechanism (no delivery to hook onto).
- **Scope extension: symmetric `Select#push` wakeup INCLUDED**
  (plan letter says "shared C path") — the mechanism is identical in
  the pure-ruby backend (select.rb:105-108 push / :38-47 wakeup /
  :379-384 blocked); I89's firing legs carry the Select::Waiter
  caveat (I91 verdict ruling #4); CI runs windows-latest where
  Select is the ONLY backend; the shared-examples test must be green
  on every backend. **Flagged as the plan's adversarial-review
  checkpoint (Grounds open question 1) — judge may contest.**
- **C dispatch idiom: PRIMARY `rb_funcall(backend->self, id_wakeup,
  0)`** (spec-time compiled + green; selector.c `id_fileno`/`id_wait`
  static-ID precedent; works for KQueue/EPoll/URing — all define
  `wakeup`); FALLBACK shared C dispatcher only with
  itemize-and-defend.
- **Protocol floor: patched ≥ 300 iterations ZERO ring-match
  firings + control ≥ 2 counted firings, both platforms** — no-op
  survival at I91's measured r≈0.034: 0.966³⁰⁰ ≈ 3×10⁻⁵; control
  shortfall at the 10-round cap ≈ 9×10⁻¹⁶ = RIG_ROT (escalation,
  never a pass). Plan floor (I89's 16/67 exposure) exceeded.
- **Lane scratch/report at `build/I92-raise-fix-core/{scratch,
  report.md}`** (lane-suffixed) — kills the I91 judge path-bridge
  (spec froze `build/I91-raise-mechanism/scratch` while provision
  registered `-forensics/wt`; the `../scratch` fallback from the wt
  now resolves directly).
- **Control arm = canon `repos/io-event` @ 6cc4bfd built locally**
  (darwin) / rubygems io-event 1.22.3 (linux, == canon bytes) —
  "unpatched control still fires on the same rig" per the plan.
- **Firing JSON naming frozen `P-<batch>.json` / `C-<batch>.json`;
  batch logs `scratch/logs/*.log` with the I91-shaped
  `io-event=<v> loaded_from=<path>` pin lines** — the protocol gates
  grep these.
- **PR body carries `<ISSUE-NUMBER>` placeholder** — the owner
  files the issue first; no fabricated numbers; the Select::Waiter
  caveat is mandatory content.

## Verification commands actually used (exact, tested this session)

- House bar (cwd = tree): `BUNDLE_GEMFILE=gems.rb bundle install
  --quiet && BUNDLE_GEMFILE=gems.rb bundle exec bake build &&
  BUNDLE_GEMFILE=gems.rb bundle exec sus` → 320/21/341 (1034) at
  base; 323/21/344 (1040) patched.
- One file: `BUNDLE_GEMFILE=gems.rb bundle exec sus
  test/io/event/selector.rb` → patched `113 passed 5 skipped out of
  118 total (308 assertions)`; control-overlay RED `110 passed 3
  failed 5 skipped out of 118 total`.
- Control-overlay leg (tested): `rsync -a --exclude .git "$CANON/"
  "$tmp/"` + overlay ONLY the lane's `test/io/event/selector.rb` +
  `bundle install --quiet && bake build` in the copy + `sus
  test/io/event/selector.rb` (expect ec≠0, failure names the test).
- Deterministic leg (tested both directions): scratch Gemfile
  `source` + `gem "async", "2.46.0"` + `gem "io-event", path:
  "<tree>"`; `GEM_PATH=$(ruby -e 'print Gem.default_dir')`;
  `mkdir -p /tmp/i91-cycles`; `bundle exec ruby -I<tree>/ext
  deterministic.rb 2 > log 2>&1`; grep `^DELIVERED` (patched) /
  `^SWALLOW_DETERMINISTIC` (canon).
- Sections: `architect section raise-fix grounds|specification|
  acceptance-criteria --from tmp/t92-spec/<file> -m "…"`; prompt
  `architect section raise-fix prompt --append --lane core --from
  build/I92-raise-fix/prompt.md -m "…"` (commit `eb48d8a`).
- Rehearse: `architect rehearse raise-fix --color never`
  (foreground, ~3.5 min — the RED-control gate builds a copy).
- Freeze: `architect freeze raise-fix --color never` (exit 0; fresh
  rehearsal-#2 stamp matched; no --skip-rehearse).

## House conventions the next spec must honor

- Carried verbatim (I88–I91 digests): /bin/sh no `set -e`; NEVER
  nohup; builders never commit/stage; scratch gem homes anchor on
  `Gem.default_dir`; dual-tree gates use the CANON/S/TART path
  fallbacks; itemize-and-defend; `BUNDLE_GEMFILE=gems.rb` on every
  io-event bundler call; sus summary literal shape `"<n> passed <n>
  skipped out of <n> total (<n> assertions)"`; bake artifacts
  gitignored (porcelain gates safe across builds — including gates
  that bake CANON).
- New this spec: a gate that needs the LANE's test file on CANON's
  unpatched code = mktemp rsync-overlay (never touch canon);
  pipeline ec masking — always log-file + grep; suite-literal gates
  re-freeze on test growth (growth = exactly the new pins × shared-
  example instantiations — count instantiations, not just tests).

## Lane + Builder Prompt provenance

- ONE lane: `core` (repo io-event; touch set per the frozen lanes
  block above).
- Scratch prompt assembled by this run at
  **`build/I92-raise-fix/prompt.md`**; recorded into the arch file
  Builder Prompt section in commit `eb48d8a`. The driver copies it
  to `build/I92-raise-fix-core/prompt.md` for dispatch (I91
  pattern).
- Section scratch sources: `tmp/t92-spec/{grounds,specification,
  acceptance}.md` (assembled here, committed via `architect
  section`; the arch file is authoritative).

## Known unknowns / open items for the judge

1. **The Select-backend scope extension** (frozen decision #2) —
   the plan's anticipated adversarial-review checkpoint. If the
   judge contests, the alternative shape is C-only + a native-guard
   on the test (`unless klass == IO::Event::Selector::Select`,
   queue.rb:356 precedent) — that leaves Windows/pure-ruby unfixed
   and the I89-caveat backend unpatched.
2. If the builder used the FALLBACK C dispatch idiom, the judge
   reviews the itemize-and-defend (Grounds open question 2).
3. The patched literals were spec-time measured with the EXACT
   frozen test+fix; the judge re-verifies at the lane tree cold
   (suite 323/21/344; selector.rb file 113/5/118; control overlay
   3 failed).
4. A counted ring-match firing on the PATCHED arm at ANY exposure
   is FIX_REFUTED (loud AC failure) — the protocol gates encode it;
   the judge should not adjudicate it into a pass.
5. The I91 lane worktree `build/I91-raise-mechanism-forensics/wt` +
   branch `lane/I91-raise-mechanism-forensics` are STILL REGISTERED
   in repos/io-event despite the I91 verdict's teardown note —
   harmless leftover; housekeeping for the driver/integrator (do not
   confuse it with the I92 lane).
6. The lane record's `integration_branch` must be
   `project/io-event-raise-patch` — the frozen lanes block leaves it
   empty; the driver sets/verifies it (I86 normalization precedent).
