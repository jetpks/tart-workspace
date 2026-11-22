# I108: resize-sweep-scheduling

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I108 grounds — resize-sweep-scheduling

## §0 Entry, base, PHASE -1 verification

ENTRY 1 (the only entry) of the operator plan
`notes/plan-20261122T175051Z-resize-sweep-scheduling.md` — an owner-directed
insert into the standing queue (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`):
this entry jumps ENTRY 11 (ratatui-event-fd-seam); the standing plan's
execution order is amended to `… ENTRY 4 (landed, I105) → THIS → ENTRY 11 →
ENTRY 7 → …`. The owner-priority fast-follow to I105: PR #29 is open on
exactly this surface and the owner's live-run testing found the delivered
sweep unusably slow at very long scrollback. Whether this folds into PR #29 or
follows it is the owner's landing call, not the loop's.

Base: `repos/tart` @ **`0d93c61`** — the pre-iteration integrated tip
(`c50b32d` PR #28 ← `a6a21d44` the I105 integration merge ← `735318f` the lane
commit ← `0d93c61` the CI assert-wrap commit), on `project/test-infra-trilogy`.
Porcelain at spec time: untracked `t104cache/` + `t105cache/` only (the ^t[0-9]
scratch class). Integration goes `--into project/test-infra-trilogy`; NO PUSH
(owner lands).

PHASE -1 (all cold at `0d93c61` this session, under the measurement prefix):

- Parallel `rake test:par`: **1664 runs / 12064 assertions / 0F / 0E / exactly
  5S, wall 35.6–36.1 s** (twice), COVERAGE_OK 1664/1664. The stray-`end`
  defect (I105 F1) is STILL PRESENT, now at transcript_test.rb:763 (the
  doubled `end` before the I47 comment block); the five dead defs (:767/:791/
  :802/:830/:857 — the I47 trio + the two I56 copies) remain module-level;
  **pin 5 (`test_rebuilds_once_per_winch_never_per_frame`, :617) is LIVE**
  (the filtered run: 3 runs / 12 assertions / 0F/0E/0S). The driver-owned
  repair ledger is unchanged (Grounds §5).
- Scope: 13/13 I105 frozen-neighbor shas byte-held; wire BODY
  `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced` / NBODY 1
  / TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15` /
  params `d4cc39c6…7b30` / SESSION_GOLDEN_OK — all exact (canonical cwd);
  s19-rig ec=0, both continuations present; parity sweep 5/5 (s16, s9, s2,
  s7, s10; private-tmux prefix, short out dirs).
- The four declared-new gate bodies ran cold and RED on exactly their
  discriminating legs (§1; the smoke-execution law — every gate body runs
  cold before freeze; sweep-units via the executable `-e` form, 0 runs, no
  loader abort — the I105 F9 / PR-#29 follow-up authored here from the start).

## §1 The measured defect (the committed bench numbers — session facts, cited not re-litigated)

I105's `handle_resize` (chat.rb:618-626) runs the drain + the FULL
`rebuild_scrollback` synchronously per event, and the kernel's `frame_loop`
`drain_native` (loop.rb:409-413) processes EVERY queued native event
back-to-back, drawing only after the drain (loop.rb:382-407 — the idle arm
pops one event, the drain arm empties the queue first); the poller
(core/poller.rb:67-82) bridges one native event per intermediate size — a
window drag emits one SIGWINCH per size, so a drag costs (events × full
sweep) BEFORE the first visible change. Measured (bench
`build/i105-bench/sweep_bench.rb` + `burst_bench.rb` — scratch, gitignored;
the numbers are the durable record):

| scrollback | registrations | rows 120→80 | one sweep | 12-event drag |
|---|---|---|---|---|
| 200 turns | 501 | 5201→7001 | 0.14 s | 1.8 s |
| 1000 turns | 2501 | 26001→35001 | 0.75 s | 9.2 s |
| 3000 turns | 7501 | 78001→105001 | 2.64 s | 29.2 s |

Builders ≈ 90 % of sweep time (markdown re-parse + re-wrap); splice
secondary. Two independent terms: burst amplification (no coalescing) and the
single sweep's O(N) — the iteration addresses BOTH. Cold-probe confirmation
this session: 3 queued winches at base → each counting registration invoked
1+3 = 4 times, all before the first draw (`AFTER_EVENTS=[4,4]`).

## §2 The owner rulings (this session, `/architect-discuss`)

1. **Coalesce at the FRAME BOUNDARY — NOT a time-debounce.** `handle_resize`
   becomes cheap: latch dims, art re-pick under `@header_enqueued`, drain the
   scrollback queue, MARK the sweep pending, request the draw — no builder
   work. The sweep runs at the FRAME boundary (`render_frame`, chat.rb:556,
   where the flush already lives), gated on the pending flag: at most one
   sweep-slice pass per frame, at the NEWEST latched dims. A queued burst of K
   winch events collapses to one sweep's worth of work with zero added latency
   for single events. No timers. This is pi's shape — resize → requestRender →
   one re-render per frame at the latest dims (`repos/pi/packages/tui/src/
   tui.ts:916-921` — `terminal.start(input, () => this.requestRender())`;
   `terminal.ts:195-209` — `stdout.on("resize", …)`). A time-debounce is not.
2. **Incremental window-first sweep.** Registrations gain a stale flag; the
   winch marks all stale. The first post-winch frame rebuilds ONLY the
   contiguous stale range intersecting the viewport window (locally
   consistent — the prefix is untouched), then draws: the visible screen is
   correct immediately. Continuation slices sweep the remaining stale
   registrations ASCENDING from the front across subsequent frames, each
   slice bounded by a deterministic budget (an injected slice/counter seam —
   never wall-clock), reusing the existing delta-carrying walk where
   already-clean registrations take the shift-only branch
   (`set_tool_output_expanded`, transcript.rb:450, already has it). Spinner
   and input stay live throughout; every registration still reaches the
   new-width rows — the I105 semantics are preserved EXACTLY, only the
   schedule changes.

## §3 The frozen-letter supersessions this spec records (+ what survives)

- **S1** — I105's schedule law "one sweep per winch, never per frame;
  builders run only at push, drain-materialize, toggle, and winch" becomes
  **"at most one bounded sweep slice per frame; builders run at push,
  drain-materialize, toggle, winch, and sweep continuation; every
  registration eventually re-wraps"** (the plan's verbatim letter).
- **S2** — I105 Specification §d's handle_resize letter (drain + full sweep
  inside the handler, `request_draw if rebuilt`) becomes the deferred form of
  §2 ruling 1 (mark pending; the frame runs the slice).
- **S3** — the I105 pin `test_rebuilds_once_per_winch_never_per_frame`
  (transcript_test.rb:617, LIVE at base) is SUPERSEDED: its name pins S1's
  old letter. Retired; its counting discipline moves to the new
  frame-boundary pins (chat pin 8). Count-net declared in AC6 (−1 run).
- **S4** — the I105 chat pin
  `test_sigwinch_reweaves_the_whole_transcript_content` (chat_test.rb:2082)
  keeps its name and end-state property; its MECHANICS are re-derived: drive
  frames to completion (the pending drain) before the whole-transcript
  assertions — a single post-winch draw no longer presents the whole
  transcript re-wrapped (that is the deliverable). Count-neutral.
- **SURVIVES unchanged** — (c) the I56 latch law: the latched dims still
  drive the first composed frame — the first slice runs INSIDE it; (d) the
  I105 purity law (OQ-4, ratified): no slice re-discovers anything; plus the
  registry arithmetic, the every-family builder discipline, the motd filter
  hoist, the art regime, and the viewport offset semantics (follow parks at
  the buffer tail; the clamp inside `Viewport#window`).

## §4 Standing laws carried (binding on this spec's gates)

From the I105 digest (binding house style): parallel-only suite verification
(owner law 2026-11-22 — serial retired everywhere; CI runs only
`bundle exec rake test:par`); the measurement prefix (PATH contract +
`TART_*` seat scrub, exact I105 form) on every suite-bearing leg; NO
wall-clock synchronization asserts anywhere (owner law; deterministic
observables only — injected budgets/counters/pending flags, the I37
clock-seam precedent); fibers/async exclusively (the poller thread the ONE
ratified exemption); no push, no `gh` — the owner lands; gate economy (every
baseline actually run this session; assertion counts never pinned; budgets
declared); mktemp-only gate scratch (`/tmp/t108*` era); 64-char shas COPIED
PROGRAMMATICALLY never retyped (re-learned this session: two hand-typed
literals in gate drafts were caught by the cold re-run — the programmatic
copy is the law); lane scope globs suffix-tolerant; long gates declare
`timeout:`; never `-W0`; multi-file name-filtered legs use the executable
`-e 'ARGV.replace(["-n", PATTERN])'` form (the I105 F9 cure — rake's loader
never sees the pattern); the declared-RED smoke-execution law (every gate
body runs cold before freeze — a declared-RED gate still proves its command
RUNS); the lanes fence lives INSIDE `## Specification` under a
`## Lane plan` heading (the I105/I107 discovery — provision reads only the
Specification body); the s9 lane-worktree layout artifact judged by
canonical-path re-prove, never a gate amendment; never nohup; builders never
commit.

## §5 Deviations / reductions (itemized)

- NO new rig scenario: the burst/window/identity properties are unit- and
  probe-pinned deterministically (gate economy, the I105 §6 cut); s19 + the
  5-scenario parity sweep are the fixed-width no-regression net.
- The default slice budget's NUMBER is builder-chosen with a measured
  rationale at the bench shape (the SEAM is frozen in the Specification; the
  constant is declared in the report, never frozen here).
- OUT of scope, named (the plan's list): `display_lines`' O(N) full-array
  concat per drawn frame (backlog candidate — same neighborhood, separate
  entry); the dead I47/I56 pins at transcript_test.rb:763+ and the stray
  `end` repair (driver-owned I105 judge ledger; moves membership arithmetic —
  routed separately in PR #29's follow-ups; NOT this lane's, even though the
  file is in the touch set); lazy-on-view rebuild (the natural successor if
  slices prove insufficient at extreme N — named, not built).
- Serial suite retired everywhere; no new Mutex/Thread/Queue in lib/ (the
  poller exemption is untouched).

## §6 Open questions (for the judge)

- OQ-1: ratify the S1–S4 supersession accounting (the schedule law, the
  deferred handler letter, pin 5's retirement, pin 7's mechanics
  re-derivation) — the plan's letters are the ruling; the judge confirms the
  frozen-letter accounting is exact.
- OQ-2: ratify the frame-boundary seat (`render_frame`, post-flush,
  pre-`build_widget`) as the sweep's schedule point, and the SELF-PUMPING
  continuation (each frame that leaves work pending requests its own
  successor draw — event-driven, no timers, no threads).
- OQ-3: ratify the window-first local-consistency posture: the prefix is
  untouched until continuation reaches it; mid-sweep totals are internally
  consistent by construction (starts/sizes always coherent — the walk's own
  invariant).
- OQ-4: ratify the budget seam (an Integer registration-count budget,
  injectable at Chat/Transcript construction, never wall-clock; the default
  constant declared-with-measurement in the report, not frozen).
- OQ-5: ratify the scope table's two NEW frozen neighbors (`core/loop.rb`,
  `core/poller.rb` — the frame machinery this iteration sits ON, added so a
  forced change there surfaces as drift, i.e. a PHASE 0).

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section resize-sweep-scheduling specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision resize-sweep-scheduling`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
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
`architect rehearse resize-sweep-scheduling` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze resize-sweep-scheduling` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse resize-sweep-scheduling` — before the freeze, while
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
subsection per lane. A copy is written to build/I108-resize-sweep-scheduling-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section resize-sweep-scheduling prompt --append --lane <lane> --from build/I108-resize-sweep-scheduling-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I108-resize-sweep-scheduling-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence resize-sweep-scheduling --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section resize-sweep-scheduling verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify resize-sweep-scheduling`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
