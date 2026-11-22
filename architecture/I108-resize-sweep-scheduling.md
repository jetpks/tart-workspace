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

# I108 specification — resize-sweep-scheduling

**Objective.** Make the I105 re-wrap usable at very long scrollback: the
screen responds to a SIGWINCH within one frame even while a drag streams
events, and the full-transcript re-wrap completes incrementally without ever
freezing a frame. Two owner-ruled deliverables: frame-boundary coalescing
(NOT a time-debounce) and an incremental window-first sweep. The
materialized-rows architecture stands — this is SCHEDULING, not a per-frame
re-render of everything; the I105 semantics are preserved EXACTLY (every
registration still reaches the new-width rows; both toggle states; byte
end-state identity) — only the schedule changes.

**Ground truth (re-verified this session — re-verify per Tool guidance, never
trust this file's copies alone).** chat.rb: `handle_resize` :618-626 (latch →
art re-pick under `@header_enqueued` → `flush_scrollback` →
`rebuild_scrollback` → `signal_state_change` → `request_draw if rebuilt`),
`render_frame` :556-583 (escalate guard → motd → `flush_scrollback` →
`build_widget` → latch clear — THE SWEEP'S NEW SEAT), `on_event` :591,
`viewport_width` :1045 (latch-first), `screen_height` :1656, `enqueue_motd`
:950, `transcript_area_rows` :1669, `build_widget` :1892; transcript.rb:
`flush_scrollback` :397 (registers `{start:, size:, builder:, expands:}`),
`enqueue_status` :434, `set_tool_output_expanded` :450 (the ascending
delta-carrying walk + the shift-only branch for non-`expands` entries),
`rebuild_scrollback` :481 (the one-shot sweep; its ONLY caller is
handle_resize :624), `reset` :509, `flush_status` :604, `status_at_tail?`
:638, `push_plain_region` :952, `push_expandable` :963; loop.rb:
`frame_loop` :382 (drain_synthetic → `drain_native` → `draw_frame`),
`drain_native` :409 (back-to-back, draw only after), `process` :421 (the
per-event `@dirty` mark), `draw_frame` (the `@dirty || animating?` gate);
core/poller.rb :67-82 (one native event per intermediate size); viewport.rb
:123-126 (`window` — follow parks at `max_offset`; the clamp). pi oracle:
`tui.ts:916-921`, `terminal.ts:195-209` (the batched re-render being
matched). Bench: `build/i105-bench/{sweep_bench,burst_bench}.rb` (the
Grounds §1 numbers).

## a. The cheap winch arm — `lib/tart/render/chat.rb` `handle_resize`

The handler becomes O(1)-in-scrollback — NO builder work:

1. latch `[event.width, event.height]` (UNCHANGED — the I56 law survives;
   the first composed frame runs under the latch, and with it the FIRST
   slice);
2. re-pick the header art at the latched width under `@header_enqueued`
   (UNCHANGED);
3. `flush_scrollback` — the drain (UNCHANGED: queued items materialize at the
   latched width and register — the I105 pin-2 property survives; new
   registrations arrive CLEAN per §c);
4. MARK the sweep pending — every registration stale (the new Transcript
   seam, §c);
5. `request_draw` — unconditional (the frame is where the sweep runs; the
   kernel's per-event dirty mark is the second rail).

The `rebuild_scrollback` call at :624 dies (its only base caller). A resize
at constant dims still marks + sweeps (byte-identical no-op by purity).
`signal_state_change` keeps firing (the I103 stat discipline).

## b. The sweep's seat — `render_frame`, at the frame boundary

After the flush, BEFORE `build_widget`, gated on the pending flag:

- **First slice (window-first):** the contiguous stale range intersecting the
  current viewport window — the row window `Viewport#window` yields at the
  rows `transcript_area_rows` affords (follow parks at the buffer tail — the
  common case; a detached offset's window otherwise; the existing clamp, no
  viewport.rb change). Runs INSIDE the latch — the latched dims drive this
  compose (Grounds §3 c).
- **Continuation slices:** ascending from the front (lowest start first —
  the delta-carrying walk's order), budget-bounded, across subsequent frames
  (the latch already cleared; the builders' width reads resolve through the
  live seam — on a real terminal the drawn frame's autoresize has refreshed
  the area; a later winch re-marks everything stale, so quiescence ends at
  the newest dims).
- **At most ONE slice pass per frame.** Each frame that leaves work pending
  REQUESTS ITS OWN SUCCESSOR DRAW (the self-pumping continuation —
  event-driven, no timers, no threads; the spinner/input rails keep firing
  meanwhile: bounded per-frame work IS the liveness mechanism).
- The status-pair re-point and `signal_state_change` ride the slice path (a
  slice that rebuilt signals).

## c. The stale-flag registry + the slice walk — `lib/tart/render/transcript.rb`

- The registration hash gains `stale`: `{start:, size:, builder:, expands:,
  stale:}`. NEW registrations (the flush, every enqueue path) register CLEAN
  — they were built at the current width.
- `mark_sweep_pending` — every registration stale + the pending flag armed
  (the winch's mark; idempotent).
- `sweep_pending?` — the public observable (Chat delegates it:
  `Chat#sweep_pending?`; completion is observable, the AC3 letter).
- `sweep_slice(budget:, window: nil)` — ONE bounded pass:
  `set_tool_output_expanded`'s arithmetic (ascending, delta-carrying) where a
  registration rebuilds ONLY if stale AND (window nil OR intersecting the
  window — the first pass); already-clean registrations take the SHIFT-ONLY
  branch (`start += delta`, builder NOT invoked). The budget is an INTEGER
  count of registrations rebuilt per slice, injected via the
  `sweep_slice_budget` seam (a Transcript accessor + a Chat constructor
  kwarg `sweep_slice_budget:`, threaded through; default a named constant,
  measured at the Grounds §1 bench shape, declared in the report). Returns
  the count rebuilt (0 when nothing stale); clears the pending flag when no
  stale registration remains.
- `rebuild_scrollback` REMAINS the synchronous one-shot API (mark-all +
  drain-all-slices, or the direct walk — either, BYTE-IDENTICAL, each
  registered builder invoked exactly once per call, leaving the sweep state
  CLEAN). The I105 unit pins 1-4/6 drive it UNEDITED; the byte-identity
  property uses it as the comparator.
- `reset` clears the sweep state with the registry (no stale residue —
  `/new` mid-sweep).
- **Interleavings** (fiber-synchronous: the slice runs at the frame boundary;
  enqueues/flips happen between frames, never mid-walk — no registry
  mutation during an ascending walk): enqueue/drain mid-sweep registers CLEAN
  and lands at the current width without corrupting the walk; ctrl+o
  mid-sweep (`set_tool_output_expanded`) rebuilds touched registrations at
  the CURRENT width, leaves them CLEAN (the flip's own delta arithmetic
  unchanged); the status pair's replace-in-place survives slices
  (`@status_pair` re-pointed after each slice that moved its range).

## d. Untouched laws (the parity + purity frame)

The purity law survives whole: no slice re-discovers ANYTHING (zero
filesystem re-stats, settings re-reads, ladder re-picks outside the header's
own regime, discovery walks — boot-gathered raw inputs only; a
constant-width staged sweep is byte-identical by construction). The I56
latch/editor seam untouched (the editor composes from the latch — the first
frame's chrome correct). Viewport offset semantics unchanged. NO timers, NO
new threads/mutexes/CVs/Queues, NO wall-clock anywhere in the schedule or
the tests (the budget is a counter; the I37/I103 owner law).

## e. Unit pins (name-filtered; the AC freezes the exact enumeration)

`test/render/transcript_test.rb` (the mutable-width seam — the
`width_reader` closure over a local, flipped between flush and slice):

1. `test_sweep_slices_are_bounded_and_eventually_complete` — budget B,
   R > B stale registrations: each slice rebuilds ≤ B; the drain completes in
   ≤ ceil(R/B)+1 slices; every registration at the new width; pending false;
   exactly R builder invocations total (once each; clean registrations never
   re-invoked).
2. `test_staged_sweep_is_byte_identical_to_one_shot` — staged (a window-first
   slice + budget-bounded continuation) == one-shot `rebuild_scrollback`:
   buffer bytes, registry starts/sizes/expands, status-pair identity — BOTH
   toggle states.
3. `test_winch_marks_all_stale_and_the_first_slice_covers_the_window` — the
   mark arms pending + all stale; the first slice rebuilds exactly the
   window-intersecting stale range (out-of-window registrations untouched,
   builders uninvoked); clean registrations take the shift-only branch
   (builder uninvoked, start moves by the delta).
4. `test_enqueue_mid_sweep_registers_clean_at_current_width` — mid-drain
   enqueue + flush: registers clean, lands at the current width, walk
   uncorrupted, completion exact.
5. `test_ctrl_o_mid_sweep_rebuilds_at_current_width_and_keeps_deltas` — the
   flip while pending: expanding blocks rebuilt at the CURRENT width, left
   clean; the remaining stale complete exactly; starts/sizes consistent
   through the interleaving.
6. `test_new_mid_sweep_clears_all_sweep_state` — `reset` mid-sweep: registry,
   pending, stale all clear.
7. `test_constant_width_staged_sweep_is_byte_identical_no_op` — mark + drain
   at the SAME width: bytes identical (the staged purity no-op).

`test/chat_test.rb` (the I56 synthetic-event harness):

8. `test_winch_burst_collapses_to_one_sweep_at_the_frame_boundary` —
   (SUPERSEDES pin 5, Grounds S3) K=3 queued winches (a drag shape), NO
   draws between: the handlers invoke ZERO builders; the first post-burst
   frame presents at the newest dims; after the pending drain each counting
   registration invoked EXACTLY ONCE total across the burst; renders at
   constant width invoke nothing.
9. `test_first_post_winch_frame_presents_the_window_at_new_dims` — large
   scrollback, ONE winch: the FIRST frame's viewport window rows at the
   latched width (nothing over), the chrome (editor/header/footer) correct
   in the same frame (I56 parity held); the far out-of-window registration
   UNTOUCHED at that draw; completion reaches it exactly once.
10. `test_resize_sweep_completion_observable_and_input_liveness_holds` — the
    pending observable drains within the deterministic slice bound (the
    budget arithmetic); every frame's render returns during the sweep; the
    editor accepts input mid-sweep (a key event between frames processes
    without error).

Plus the S4 mechanics re-derivation, IN PLACE, name kept: chat pin
`test_sigwinch_reweaves_the_whole_transcript_content` drives frames to
completion (the pending drain) before its whole-transcript ≤50 assertions;
the second-frame stability assert kept; count-neutral.

## f. Boundaries

**May touch:** `lib/tart/render/chat.rb`, `lib/tart/render/transcript.rb`,
`test/render/transcript_test.rb`, `test/chat_test.rb`.

**Must NOT touch:** `lib/tart/core/loop.rb` and `lib/tart/core/poller.rb`
(the frame machinery this iteration sits ON — sha-frozen neighbors; a forced
change there is a PHASE 0 with file:line), `lib/tart/render/{editor,viewport,
motd,text,panel,markdown,bash_block,file_blocks,tool_block,edit_block,
user_bash,selection}.rb`, `lib/tart/tui.rb`, `lib/tart/agent/**`,
`lib/tart/{models,settings,identity,herdr,commands,skills,prompts,session,
print}.rb`, `bin/tart`, `gems/**` (NO new rig scenarios — s19 is the net;
registry.yml untouched), goldens (`test/fixtures/**`,
`test/golden_parity_test.rb`), the wire/session surfaces. No new deps; no
timers; no threads/mutexes/CVs; no wall-clock asserts; no per-frame
re-render architecture change; no refactors beyond the task. The stray
`end` repair (transcript_test.rb:763) and the dead-def resurrect-vs-delete
stay DRIVER-OWNED (the I105 judge ledger) — out of this lane EVEN THOUGH the
file is in the touch set (the membership arithmetic depends on the dead defs
staying dead; touching them is a PHASE 0). If the frame-boundary seat or the
stale bookkeeping forces a seam this spec mis-shapes, PHASE 0 with
file:line — never a silent redesign.

**Effort call.** high — the schedule restructure moves the I105 sweep's
execution point and adds interleaved-state machinery (stale/delta/pending)
to a registry every transcript family rides on, while the fixed-width bar
stays byte-level (goldens + 1664 runs + the rig battery) and the I105 pins
must survive unedited; unattended default.

## g. Verification tooling (exact, pre-verified cold at base this session)

The measurement prefix (every suite-bearing leg — the I105 digest form):
`P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd:
-)` and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
'^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`, then
`env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
bundle exec rake test:par` (measured 35.6–36.1 s cold at base; budget
≤150 s). NEVER `-W0`. Multi-file name-filtered legs use the EXECUTABLE form
(the I105 F9 cure, measured at base this session — 0 runs, no loader abort):
`bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/PATTERN/"]);
require_relative "test/render/transcript_test"; require_relative
"test/chat_test"'`. Rig legs: the private-tmux prefix
(`TMUX_TMPDIR=$(mktemp -d /tmp/t108tm.XXXXXX)` + `tmux -S "$TM/default"
kill-server` after) + SHORT `--out` names. Gate bodies are pre-verified cold
BEFORE rehearse (the I95/I96 law) — all nine ran at `0d93c61` this session:
five GREEN, four RED on exactly their declared-new discriminating legs.

**Output format.** Raw evidence only: STATUS line; per-verification command
+ exit code (the suite leg with the self-derived want; each new pin
standalone via the executable filter form; the burst/window/identity probe
outputs verbatim; the parity sweep; wire/session digests); the
slice/frame transcript (builder-invocation counts per frame, per-slice
rebuild counts, the completion frame index under the injected budget); the
staged-vs-one-shot byte tables at both toggle states; files changed with
line counts; any PHASE 0 disagreements with file:line citations.

## Lane plan

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/render/chat.rb
    - lib/tart/render/transcript.rb
    - test/render/transcript_test.rb
    - test/chat_test.rb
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
