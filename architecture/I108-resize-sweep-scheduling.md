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

# I108 resize-sweep-scheduling — Acceptance Criteria

**AC1 — burst collapse, deterministically (the frame-boundary coalescing).**
A queued burst of K resize events performs ZERO builder invocations inside the
winch handlers (the handler is O(1)-in-scrollback: latch, art re-pick, drain,
mark pending, request draw); the first post-burst frame presents at the NEWEST
latched dims; the whole burst costs exactly ONE sweep-equivalent of builder
invocations per registration — counted via the harness seam, K never multiplies
the work (base today: K×, the measured amplification term); renders at constant
width invoke nothing. Pinned by pin 8 (the pin-5 supersession) and the
burst-collapse probe (K=3, both arms observable). No timers, no threads, no
wall-clock anywhere in the mechanism.

**AC2 — window-first responsiveness.** On ONE winch at large scrollback, the
FIRST post-winch frame presents the viewport window re-wrapped at the latched
dims (the window-intersecting stale registrations rebuilt before that draw;
nothing in the visible window over the new width), the chrome — editor, header,
footer — correct in the SAME frame (I56 latch parity held: the first slice runs
inside the latch), and the out-of-window registrations NOT yet rebuilt at that
draw (deferred to continuation — their builders uninvoked before the first
frame). Completion still reaches each of them exactly once. Pinned by pin 9 and
the window-first probe (the far-registration invocation count at first draw).

**AC3 — eventual completion + staged/one-shot byte-identity.** Under the
injected budget, every registration reaches the new-width rows within the
deterministic slice bound (each slice rebuilds ≤ budget registrations; the
drain completes in ≤ ceil(stale/budget)+1 slices); completion is observable
(the pending flag drains; nothing stays stale). The staged end state ==
the synchronous one-shot `rebuild_scrollback` end state at the same dims —
buffer bytes, registry starts/sizes/expands, status-pair identity — BOTH toggle
states exercised; a constant-width staged sweep is byte-identical (the purity
no-op through the staged path). Pinned by pins 1/2/7/10 and the staged-identity
probe (guarded: the slice API is the declared-new deliverable).

**AC4 — interleavings stay sound.** Enqueue/drain mid-sweep registers CLEAN and
lands at the current width without corrupting the walk; ctrl+o mid-sweep
rebuilds touched registrations at the CURRENT width and keeps the delta
arithmetic consistent (touched left clean; remaining stale complete exactly);
`/new` mid-sweep leaves no stale state (registry, pending, stale all clear);
the status pair re-point survives slices. Pinned by pins 3-6.

**AC5 — I105 stands at end state.** Every I105 AC property holds after sweep
completion: the queued-unflushed item lands at the new width; byte-identity at
constant width; every-family re-wrap (chat pin 7's whole-transcript assertions
re-derived to DRIVE completion — name kept, mechanics superseded S4); the s19
instrument green cold with both continuations present; goldens untouched. The
purity law survives whole (no slice re-discovers anything).

**AC6 — no-regression quality, measured.** Suite membership 1664 → **1673**
exactly (+10 new pins − 1 superseded pin-5 run; the gate self-derives
`want = 1664 + new − (1 − sup)`; 1664 re-measured cold at base `0d93c61`
this session), 0F/0E/exactly 5S PARALLEL-ONLY (`rake test:par`, the owner law
2026-11-22; budget ≤150 s — measured 35.6 s cold at base), under the
measurement prefix; assertion counts never pinned. Wire digests byte-exact
(`BODY=25b2d9e9…c1ced`, `TOOLS=af3bf2d7…49a15`, params `d4cc39c6…7b30`,
`SESSION_GOLDEN_OK` — re-verified at base this session). The parity sweep
green (s16, s9, s2, s7, s10 — private-tmux prefix, short out dirs; the s9
lane-worktree layout artifact judges by canonical-path re-prove, never a gate
amendment). The diff exactly the 4-path touch set; the 15-file frozen-neighbor
sha table byte-held (the I105 13 + `lib/tart/core/loop.rb` +
`lib/tart/core/poller.rb` — the frame machinery this iteration sits ON).
Builders never commit.

```gates
---
# I108 gate battery — 9 gates, era prefix t108 (mktemp scratch /tmp/t108*;
# repo-cwd scratch t108cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's cold
# measurements at repos/tart @ 0d93c61 (project/test-infra-trilogy; porcelain
# = t104cache/ + t105cache/ only, both ^t[0-9]-exempt). THE MEASUREMENT PREFIX
# (the I102 PATH contract + the I104 TART_* seat scrub): every suite-bearing
# leg runs env -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color COLORTERM=truecolor
# with the ambient TART_* namespace scrubbed EXCEPT TART_TEST_JOBS/
# TART_E2E_SPACE. NEVER -W0; /bin/sh no set -e; sentinel echo + stdout_match;
# NO case inside $( ); shas diff-checked never re-typed; heredoc bodies at
# cmd-indent; NEVER nohup; builders never commit. RIG LEGS: the private-tmux
# prefix (TMUX_TMPDIR mktemp + kill-server after) + SHORT --out names.
# THE DECLARED-RED SMOKE-EXECUTION LAW (the I105 F9 / PR-#29 follow-up, riding
# HERE): every gate body below ran COLD at base 0d93c61 before freeze — the
# four declared-new gates (sweep-units, burst-collapse, window-first,
# staged-identity) RED on their discriminating legs with the command mechanics
# PROVEN (sweep-units via the executable -e ARGV.replace form: 0 runs, exit
# path exercised, no loader abort); the five carried/derived gates GREEN.
- id: suite-par
  ac: AC6
  cwd: repos/tart
  timeout: 1200
  cmd: |-
    # PARALLEL-ONLY (owner law 2026-11-22). Membership self-derivation:
    # want = 1664 + new - (1 - sup); 1664 = the I105-delivered membership,
    # re-measured cold at 0d93c61 (PARALLEL_OK runs=1664 assertions=12064
    # failures=0 errors=0 skips=5 wall=35.6s + COVERAGE_OK 1664/1664).
    # new = the 10 declared I108 pin names (grep across the 2 test files;
    # 0 at base); sup = remaining defs of the superseded pin-5 name
    # (1 at base — transcript_test.rb:617, LIVE; 0 delivered) -> want=1664
    # at base, 1673 delivered. Assertion counts vary — NEVER pinned. No
    # retry belt: any red is fatal (itemize-and-defend).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    new=$(grep -hoE 'def test_(sweep_slices_are_bounded_and_eventually_complete|staged_sweep_is_byte_identical_to_one_shot|winch_marks_all_stale_and_the_first_slice_covers_the_window|enqueue_mid_sweep_registers_clean_at_current_width|ctrl_o_mid_sweep_rebuilds_at_current_width_and_keeps_deltas|new_mid_sweep_clears_all_sweep_state|constant_width_staged_sweep_is_byte_identical_no_op|winch_burst_collapses_to_one_sweep_at_the_frame_boundary|first_post_winch_frame_presents_the_window_at_new_dims|resize_sweep_completion_observable_and_input_liveness_holds)' test/render/transcript_test.rb test/chat_test.rb | wc -l | tr -d ' ')
    sup=$(grep -c 'def test_rebuilds_once_per_winch_never_per_frame' test/render/transcript_test.rb || true)
    want=$((1664 + new - 1 + sup))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new superseded_pin5=$sup want=$want"
    # The lever-(b) cache idiom (I104 frozen law) rides the absent arm only;
    # delivered arms always cold; never cross-iteration.
    ck_dir=${T108_CACHE:-$PWD/t108cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t108-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t108-sp-par.log)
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
- id: sweep-units
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The 10 declared new pins, name-filtered standalone. THE EXECUTABLE FORM
    # (the I105 F9 cure, authored here from the start per the PR-#29
    # follow-up): -e 'ARGV.replace(["-n", PATTERN])' + direct requires —
    # rake's loader NEVER sees the pattern token. Smoke-executed cold at base
    # 0d93c61: the command RUNS, 0 runs, exit path exercised (the declared
    # RED — the pins are this lane's deliverable; the 7 filter tokens are
    # grep-verified ABSENT at base). Delivered: EXACTLY 10 runs, 0F/0E/0S.
    # The pins span AC1-AC4 (the enumeration gate).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/sweep_slice|staged_sweep|winch_marks_all|mid_sweep|winch_burst|window_at_new_dims|completion_observable/"]); require_relative "test/render/transcript_test"; require_relative "test/chat_test"' 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    runs=$(printf '%s\n' "$out" | grep -oE '^([0-9]+) runs?' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runs" ] || runs=0
    [ "$runs" -eq 10 ] || { echo "FAIL sweep-units: want exactly 10 pin runs, got $runs (0 = the declared RED at base — the pins are this lane's deliverable)"; exit 1; }
    [ "$ec" -eq 0 ] || { echo "FAIL sweep-units: pins red (ec=$ec)"; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL sweep-units: F/E/S drift"; exit 1; }
    echo "SWEEP_UNITS_OK runs=$runs"
  expect:
    exit_code: 0
    stdout_match: SWEEP_UNITS_OK
- id: burst-collapse
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The deterministic burst-collapse proof (Chat harness, headless, no
    # wall-clock anywhere): 2 counting registrations + 30 assistant messages
    # at 120; K=3 queued winches (a drag shape: 100/90/80) with NO draws
    # between — the drain_native shape; then frames. Asserts: ZERO builder
    # invocations inside the handlers (base: 1+K per registration — the
    # measured amplification term); exactly ONE sweep-equivalent per
    # registration across the whole burst; the first post-burst frame at the
    # newest dims. Smoke-executed cold at base: RED on exactly the two
    # collapse legs (BASE_PUSH=[1,1] AFTER_EVENTS=[4,4] FINAL=[4,4]); the
    # newest-dims leg green at base (the full sweep ran before the draw).
    S=$(mktemp -d /tmp/t108bc.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "tmpdir"
    require "tart"
    include Tart
    Msg = Struct.new(:role, :content, :finish_reason, :tokens)
    k = 3
    counts = Hash.new(0)
    Dir.mktmpdir do |dir|
      Tart::TUI.run(headless: true, viewport: :fullscreen, width: 120, screen_height: 40) do |session|
        kernel = Object.new
        def kernel.animate(duration:) = nil
        def kernel.request_draw = nil
        kw = {session:, kernel:, footer_data: {cwd: dir}, branch_reader: ->(_){nil}, motd: false, settings_root: dir}
        if Tart::Render::Chat.instance_method(:initialize).parameters.any? { |_, n| n == :sweep_slice_budget }
          kw[:sweep_slice_budget] = 5
        end
        chat = Tart::Render::Chat.new(**kw)
        ts = chat.instance_variable_get(:@transcript_state)
        2.times do |i|
          ts.push_expandable(->(_expanded) { counts[i] += 1; [Tart::TUI.line("counting #{i}")] })
        end
        md = "assistant prose long enough to wrap when the window narrows to eighty cells for sure yes"
        30.times do |j|
          chat.on_agent_event({type: :message_end, message: Msg.new(:assistant, "#{md} (#{j})", nil, nil)})
        end
        session.draw(chat.renderer.call)
        base_counts = counts.values.dup
        [[100, 40], [90, 40], [80, 40]].first(k).each do |w, h|
          chat.on_event(RatatuiRuby::Event::Resize.new(width: w, height: h))
        end
        after_events = counts.values.dup
        session.draw(chat.renderer.call)
        over = session.buffer_content.map { |r| r.rstrip }.select { |r| !r.empty? && r.length > 80 }
        if chat.respond_to?(:sweep_pending?)
          200.times { break unless chat.sweep_pending?; session.draw(chat.renderer.call) }
        else
          3.times { session.draw(chat.renderer.call) }
        end
        final = counts.values.dup
        puts "BASE_PUSH=#{base_counts.inspect} AFTER_EVENTS=#{after_events.inspect} FINAL=#{final.inspect} OVER80=#{over.size}"
        ok = true
        unless after_events == base_counts
          puts "FAIL burst: builder work inside the winch handler (#{base_counts.inspect} -> #{after_events.inspect})"
          ok = false
        end
        unless final == base_counts.map { |c| c + 1 }
          puts "FAIL burst: want exactly one sweep-equivalent total (#{base_counts.inspect} -> #{final.inspect})"
          ok = false
        end
        unless over.empty?
          puts "FAIL burst: #{over.size} rows exceed the newest width at the first post-burst frame"
          ok = false
        end
        puts ok ? "BURST_COLLAPSE_OK k=#{k} invocations_per_registration=1" : "BURST_COLLAPSE_RED"
        exit(ok ? 0 : 1)
      end
    end
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$S/probe.rb" 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -4
    rm -rf "$S"
    [ "$ec" -eq 0 ] || { echo "FAIL burst-collapse: probe ec=$ec (the K-amplification legs red — declared-new deliverable)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'BURST_COLLAPSE_OK' || { echo "FAIL burst-collapse: sentinel"; exit 1; }
    echo "BURST_GATE_OK"
  expect:
    exit_code: 0
    stdout_match: BURST_GATE_OK
- id: window-first
  ac: AC2
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The window-first proof (Chat harness): a FAR counting registration (the
    # buffer head, outside the follow window) + 60 messages + a NEAR
    # registration (inside the tail window); ONE winch 120->80. Asserts:
    # zero builder work in the handler; the far registration UNTOUCHED at the
    # first draw (base: rebuilt — RED); the first frame's visible window AND
    # chrome rows at the latched width (the first slice runs inside the I56
    # latch); after the drain the far registration rebuilt exactly once and
    # every TRANSCRIPT row <= 80 (chrome excluded — the headless seat's
    # post-latch area staleness is the I56 harness artifact, not a sweep
    # property). Smoke-executed cold at base: RED on exactly the two
    # deferral legs; window/chrome legs green at base (the base handler
    # swept synchronously before the draw — the latency term measured in
    # Grounds 1).
    S=$(mktemp -d /tmp/t108wf.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "tmpdir"
    require "tart"
    include Tart
    Msg = Struct.new(:role, :content, :finish_reason, :tokens)
    far_count = [0]
    near_count = [0]
    Dir.mktmpdir do |dir|
      Tart::TUI.run(headless: true, viewport: :fullscreen, width: 120, screen_height: 40) do |session|
        kernel = Object.new
        def kernel.animate(duration:) = nil
        def kernel.request_draw = nil
        kw = {session:, kernel:, footer_data: {cwd: dir}, branch_reader: ->(_){nil}, motd: false, settings_root: dir}
        if Tart::Render::Chat.instance_method(:initialize).parameters.any? { |_, n| n == :sweep_slice_budget }
          kw[:sweep_slice_budget] = 5
        end
        chat = Tart::Render::Chat.new(**kw)
        ts = chat.instance_variable_get(:@transcript_state)
        ts.push_expandable(->(_expanded) { far_count[0] += 1; [Tart::TUI.line("far counting #{far_count[0]}")] })
        md = "assistant prose long enough to wrap when the window narrows to eighty cells for sure yes"
        60.times do |j|
          chat.on_agent_event({type: :message_end, message: Msg.new(:assistant, "#{md} (#{j})", nil, nil)})
        end
        ts.push_expandable(->(_expanded) { near_count[0] += 1; [Tart::TUI.line("near counting #{near_count[0]}")] })
        session.draw(chat.renderer.call)
        base_far = far_count[0]
        chat.on_event(RatatuiRuby::Event::Resize.new(width: 80, height: 40))
        after_event_far = far_count[0]
        session.draw(chat.renderer.call)
        first_far = far_count[0]
        rows = session.buffer_content.map { |r| r.rstrip }
        h = rows.size
        window_over = rows[h - 40, 34].select { |r| !r.empty? && r.length > 80 }
        chrome_over = rows[h - 6, 6].select { |r| !r.empty? && r.length > 80 }
        if chat.respond_to?(:sweep_pending?)
          200.times { break unless chat.sweep_pending?; session.draw(chat.renderer.call) }
        else
          3.times { session.draw(chat.renderer.call) }
        end
        final_far = far_count[0]
        h2 = session.buffer_content.size
        all_over = session.buffer_content[0, h2 - 6].map { |r| r.rstrip }.select { |r| !r.empty? && r.length > 80 }
        puts "BASE_FAR=#{base_far} AFTER_EVENT_FAR=#{after_event_far} FIRST_FAR=#{first_far} FINAL_FAR=#{final_far} WINDOW_OVER=#{window_over.size} CHROME_OVER=#{chrome_over.size} ALL_TRANSCRIPT_OVER=#{all_over.size}"
        ok = true
        unless after_event_far == base_far
          puts "FAIL window-first: builder work inside the winch handler (#{base_far} -> #{after_event_far})"
          ok = false
        end
        unless first_far == base_far
          puts "FAIL window-first: the far (out-of-window) registration rebuilt before the first draw (#{base_far} -> #{first_far}) — window-first violated"
          ok = false
        end
        unless window_over.empty? && chrome_over.empty?
          puts "FAIL window-first: the first frame's window/chrome not at the latched dims (window #{window_over.size}, chrome #{chrome_over.size} rows over 80)"
          ok = false
        end
        unless final_far == base_far + 1
          puts "FAIL window-first: eventual completion missed the far registration (#{base_far} -> #{final_far})"
          ok = false
        end
        unless all_over.empty?
          puts "FAIL window-first: #{all_over.size} transcript rows exceed 80 after completion"
          ok = false
        end
        puts ok ? "WINDOW_FIRST_OK far_deferred=1 completion=exact" : "WINDOW_FIRST_RED"
        exit(ok ? 0 : 1)
      end
    end
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$S/probe.rb" 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -4
    rm -rf "$S"
    [ "$ec" -eq 0 ] || { echo "FAIL window-first: probe ec=$ec (the deferral legs red — declared-new deliverable)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'WINDOW_FIRST_OK' || { echo "FAIL window-first: sentinel"; exit 1; }
    echo "WINDOW_GATE_OK"
  expect:
    exit_code: 0
    stdout_match: WINDOW_GATE_OK
- id: staged-identity
  ac: AC3
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The staged-vs-one-shot byte-identity proof (Transcript level): two
    # transcripts with identical content, one swept via the one-shot
    # rebuild_scrollback, one staged (a window-first slice over the middle +
    # budget-2 continuation slices) — buffer bytes, registry
    # starts/sizes/expands, completion, BOTH toggle states. GUARDED on the
    # slice API (declared-new): at base the guard fires — the command RUNS
    # and FAILs cleanly (the smoke-execution law; smoke-run cold at base:
    # "FAIL staged-identity: the slice API is absent at this tree").
    S=$(mktemp -d /tmp/t108si.XXXXXX)
    cat > "$S/probe.rb" <<'RUBY'
    require "tart"
    include Tart
    unless Tart::Render::Transcript.method_defined?(:sweep_slice)
      puts "FAIL staged-identity: the slice API is absent at this tree (declared-new deliverable)"
      exit 1
    end
    def build(width_box, expanded)
      t = Tart::Render::Transcript.new(width_reader: -> { width_box[0] }, history_sink: ->(_) {}, reseed_sink: ->(_) {})
      t.enqueue_scrollback("boot line", fg: nil)
      6.times do |i|
        t.send(:enqueue_user_echo, "user message ##{i} — a prompt long enough to wrap when narrowed")
        t.send(:enqueue_message, "assistant reply ##{i} with **bold** and a list\n\n- item one that wraps\n- item two also wraps when narrow", reasoning: "thinking #{i} long enough to wrap")
        t.send(:enqueue_tool_block, "bash", {"command" => "ls -la #{i}"},
          {"output" => (1..8).map { |j| "out line #{j} for turn #{i} with padding" }.join("\n"), "isError" => false}, 1.23, details: nil)
      end
      t.enqueue_status("status text long enough to wrap at twenty cells")
      t.flush_scrollback
      t.set_tool_output_expanded(expanded)
      t.flush_scrollback
      t
    end
    ok = true
    [false, true].each do |expanded|
      w1 = [40]; w2 = [40]
      a = build(w1, expanded)
      b = build(w2, expanded)
      w1[0] = 20; w2[0] = 20
      a.rebuild_scrollback
      b.mark_sweep_pending
      first = b.sweep_slice(budget: 2, window: 12..18)
      slices = 1
      slices += 1 while b.sweep_pending? && b.sweep_slice(budget: 2) > 0 && slices < 200
      ra = a.instance_variable_get(:@expandable_blocks)
      rb = b.instance_variable_get(:@expandable_blocks)
      bytes = ->(t) { t.lines.map { |l| l.spans.map { |s| s.content }.join } }
      if bytes.call(a) != bytes.call(b)
        puts "FAIL staged-identity: buffer bytes differ (expanded=#{expanded})"
        ok = false
      end
      if ra.map { |r| [r[:start], r[:size], r[:expands]] } != rb.map { |r| [r[:start], r[:size], r[:expands]] }
        puts "FAIL staged-identity: registry starts/sizes/expands differ (expanded=#{expanded})"
        ok = false
      end
      if b.sweep_pending?
        puts "FAIL staged-identity: staged sweep never completed (expanded=#{expanded})"
        ok = false
      end
      if first < 1
        puts "FAIL staged-identity: the window-first slice rebuilt nothing (expanded=#{expanded})"
        ok = false
      end
    end
    puts ok ? "STAGED_IDENTITY_OK states=collapsed,expanded" : "STAGED_IDENTITY_RED"
    exit(ok ? 0 : 1)
    RUBY
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$S/probe.rb" 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    rm -rf "$S"
    [ "$ec" -eq 0 ] || { echo "FAIL staged-identity: probe ec=$ec (the guard or a byte leg red — declared-new deliverable)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'STAGED_IDENTITY_OK' || { echo "FAIL staged-identity: sentinel"; exit 1; }
    echo "STAGED_GATE_OK"
  expect:
    exit_code: 0
    stdout_match: STAGED_GATE_OK
- id: s19-rig
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # Carried VERBATIM from I105 (the fixed-width no-regression instrument —
    # the resize_after knob + s19 are in base now; re-verified GREEN cold at
    # 0d93c61 this session). Private-tmux prefix + SHORT out dir.
    TM=$(mktemp -d /tmp/t108tm.XXXXXX)
    rm -rf tmp/t108-s19
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t108-s19 >/tmp/t108-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t108-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t108-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t108-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t108-s19
    echo "S19_RIG_OK ec=0 continuations=present"
  expect:
    exit_code: 0
    stdout_match: S19_RIG_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Carried VERBATIM from I105 (the display-side no-move law; all four
    # literals re-verified byte-exact at base 0d93c61 this session — the BODY
    # literal is the canonical-cwd repos/tart measurement per the I105 F9
    # adjudication). Private-tmux prefix.
    TM=$(mktemp -d /tmp/t108tm.XXXXXX)
    rm -rf tmp/t108-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t108-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t108-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t108-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t108-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t108sg.XXXXXX)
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
    printf '%s\n' "$sgout" | tail -1
    rm -rf "$S"
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q SESSION_GOLDEN_OK || { echo "FAIL wire-golden: session-golden sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: parity-sweep
  ac: AC6
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # Carried VERBATIM from I105 (the fixed-width no-regression net over the
    # swept families + the resize-adjacent scenarios; all 5 green at base
    # 0d93c61 this session). Private-tmux prefix + SHORT out dirs. The s9
    # lane-worktree layout artifact judges by canonical-path re-prove.
    ok=1
    for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do
      TM=$(mktemp -d /tmp/t108tm.XXXXXX)
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t108-$short"
      env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t108-$short" >"/tmp/t108-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t108-$short.log"; }
      rm -rf "tmp/t108-$short"
    done
    [ "$ok" -eq 1 ] || { echo "FAIL parity-sweep: a scenario red (candidates above)"; exit 1; }
    echo "PARITY_SWEEP_OK 5/5"
  expect:
    exit_code: 0
    stdout_match: PARITY_SWEEP_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |-
    # GREEN at the base tree (the *) arm tolerates ONLY the standing
    # Gemfile.lock self-heal class + the ^t[0-9] scratch exemption (covers
    # t104cache/ + t105cache/ + t108cache/). Lane arm: every porcelain path
    # inside the 4-path frozen touch set (suffix-tolerant glob). The
    # 15-file frozen-neighbor sha table byte-held at BOTH arms (the I105 13 +
    # core/loop.rb + core/poller.rb — the frame machinery this iteration
    # sits ON; a forced change there is PHASE 0). Shas generated
    # programmatically from the cold base run (never re-typed).
    S=$(mktemp -d /tmp/t108sc.XXXXXX)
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
    413fb1157b17e260984a96f81da71742ab4fa7d009f9052145ce1290f78cd3e5  lib/tart/tui.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    a52d4812691f659ae766291ee0b3514785f82b92ee69187334ebb3f32c82806e  lib/tart/core/loop.rb
    c869f8b7f36f013a865b9aafa68ffc9b57dba62944a6b88655b877a110f908bb  lib/tart/core/poller.rb
    EOF
    shasum -a 256 lib/tart/render/editor.rb lib/tart/render/text.rb lib/tart/render/panel.rb lib/tart/render/markdown.rb lib/tart/render/bash_block.rb lib/tart/render/file_blocks.rb lib/tart/render/tool_block.rb lib/tart/render/edit_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb lib/tart/tui.rb bin/tart lib/tart/core/loop.rb lib/tart/core/poller.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*resize-sweep-scheduling*)
        allow='^(lib/tart/render/(chat|transcript)\.rb|test/render/transcript_test\.rb|test/chat_test\.rb)$' ;;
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

**Judgment notes.** The expected rehearsal verdict vector is RED on exactly
the four declared-new gates — `sweep-units` (0 pin runs at base; the pins are
this lane's deliverable; the command mechanics PROVEN by the cold smoke run —
the executable `-e` form, the I105 F9 cure), `burst-collapse` (the K×
amplification legs red; newest-dims leg green at base), `window-first` (the
deferral legs red; window/chrome legs green at base), `staged-identity` (the
slice-API guard fires) — and GREEN on `suite-par` (want self-derives 1664 at
base), `s19-rig`, `wire-golden`, `parity-sweep`, `scope` (all five re-run
cold GREEN at base `0d93c61` this session, before rehearse — the I95/I96
law). The judge's s9 leg at the lane worktree may show the standing layout
artifact — canonical-path re-prove (I36/I46/I51), never a gate amendment.
Any wall-clock synchronization assert in the delivered tests is a defect (the
I37/I103 owner law — deterministic observables only: injected budgets,
counters, pending flags). The default slice budget's NUMBER is
declared-with-measurement in the builder report, never frozen here. A forced
change to `lib/tart/core/loop.rb` or `lib/tart/core/poller.rb` is a PHASE 0
finding (the sha-frozen frame machinery).

## Builder Prompt

### core

# Lane `core` — iteration I108 resize-sweep-scheduling (repo: tart; effort: HIGH)

You are the builder for lane `core` of architecture/I108-resize-sweep-scheduling.md.
The Grounds and Acceptance Criteria sections of that file are your co-evidence —
read them from the arch file. The COMPLETE frozen Specification is embedded
below (verbatim, headings downshifted). Everything it says is binding; the
Boundaries block is the contract for PHASE 0.

## Hazards (read first)

- **Your seat may be TART-laden.** Every suite-bearing command runs under
  the measurement prefix (the PATH contract + the TART_* scrub) — exact
  forms in Specification §g. A seat-dependent red is a PHASE 0 finding,
  never a code change.
- **NO wall-clock anywhere — in lib/ OR in the tests you write.** The owner
  law (I37/I103): tests measure the thing via deterministic observables —
  the injected slice budget, builder-invocation counters, the pending flag.
  A sleep/deadline/wait_until in a new pin is a defect.
- **Builders never commit.** The lane worktree stays dirty; the judge's
  `git -C <worktree> log <repo-base>..` is the proof. The standing
  Gemfile.lock self-heal at first `bundle exec` is adjudicated by restoring
  base bytes — never commit it.
- **Fixed-width bytes are the no-regression bar.** At constant width
  nothing may change byte-wise: goldens, the 1664 existing runs, the rig
  scenarios. The schedule change must be byte-neutral at end state by
  construction (AC3's byte-identity is the strongest pin).
- **core/loop.rb + core/poller.rb are sha-frozen** (the scope gate's
  15-file table — the frame machinery this iteration sits ON). The sweep
  runs INSIDE chat.rb's render_frame; the loop needs NO change. If the work
  forces a change there, PHASE 0 with file:line — never a silent edit.
- **The stray `end` at transcript_test.rb:763 and the five dead defs
  (:767+) are DRIVER-OWNED** (the I105 judge ledger). Do not repair, do not
  delete, do not resurrect — the suite-par gate's self-derived `sup` term
  and the base literal 1664 depend on the dead defs staying dead.
- **Name-filtered multi-file runs use the EXECUTABLE form** (the I105 F9
  cure): `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/PATTERN/"]);
  require_relative "test/render/transcript_test"; require_relative
  "test/chat_test"'` — rake's loader aborts on bare pattern tokens (never
  `-n` after file args on the rake_test_loader path).
- **Rig legs need the private-tmux prefix + SHORT --out names**
  (Specification §g). Long out-dir names red the footer cwd rows by
  escaping the parity-run-path anchor — measured, not theory.
- **Rebuilds never re-discover** (Specification §d — the purity law
  survives the schedule change whole).

## Touch set (exactly; the scope gate enforces it)

May touch: `lib/tart/render/chat.rb`, `lib/tart/render/transcript.rb`,
`test/render/transcript_test.rb`, `test/chat_test.rb`.

Must NOT touch: everything else — the full frozen list is in the
Specification §f Boundaries block below.

---

## The frozen Specification (verbatim, headings downshifted)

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

### a. The cheap winch arm — `lib/tart/render/chat.rb` `handle_resize`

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

### b. The sweep's seat — `render_frame`, at the frame boundary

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

### c. The stale-flag registry + the slice walk — `lib/tart/render/transcript.rb`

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

### d. Untouched laws (the parity + purity frame)

The purity law survives whole: no slice re-discovers ANYTHING (zero
filesystem re-stats, settings re-reads, ladder re-picks outside the header's
own regime, discovery walks — boot-gathered raw inputs only; a
constant-width staged sweep is byte-identical by construction). The I56
latch/editor seam untouched (the editor composes from the latch — the first
frame's chrome correct). Viewport offset semantics unchanged. NO timers, NO
new threads/mutexes/CVs/Queues, NO wall-clock anywhere in the schedule or
the tests (the budget is a counter; the I37/I103 owner law).

### e. Unit pins (name-filtered; the AC freezes the exact enumeration)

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

### f. Boundaries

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

### g. Verification tooling (exact, pre-verified cold at base this session)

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

### Lane plan

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/render/chat.rb
    - lib/tart/render/transcript.rb
    - test/render/transcript_test.rb
    - test/chat_test.rb
```

---

## Report (the judge transcribes this verbatim)

Write your scratch report to `build/I108-resize-sweep-scheduling-core/report.md`.
Raw evidence only, per Specification §g's Output format: STATUS line
(COMPLETE / COMPLETE_WITH_CONCERNS / BLOCKED); per-verification command +
exit code (the suite leg with the self-derived want; each new pin standalone
via the executable filter form; the burst/window/identity probe outputs
verbatim; the parity sweep; wire/session digests); the slice/frame transcript
(builder-invocation counts per frame, per-slice rebuild counts, the completion
frame index under the injected budget); the staged-vs-one-shot byte tables at
both toggle states; files changed with line counts; any PHASE 0 disagreements
with file:line citations; any declared deviations itemized with evidence.

## Builder Report

### core

# I108 resize-sweep-scheduling — lane `core` builder report (raw results)

Worktree: `build/I108-resize-sweep-scheduling-core/wt` @ base `0d93c61`, branch `lane/I108-resize-sweep-scheduling-core`, porcelain clean at dispatch (verified).
Builder never commits (judge's `git log 0d93c61..` empty check authoritative).

## PHASE 0 — ground-truth re-verification (file:line, this session, base `0d93c61`)

### Ground truth confirmed (all cited coordinates verified live)

| item | claimed | found | verdict |
|---|---|---|---|
| chat.rb `handle_resize` | :618-626 | def at :618, body :619-625 (`rebuild_scrollback` call at :624) | match |
| chat.rb `render_frame` | :556-583 | :556 (escalate → motd → `flush_scrollback` :565 → `build_widget` :566 → latch clear :569) | match |
| chat.rb `on_event` | :591 | :591 | match |
| chat.rb `viewport_width` | :1045 | :1045 (latch-first :1046) | match |
| chat.rb `screen_height` | :1656 | :1656 | match |
| chat.rb `enqueue_motd` | :950 | :950 | match |
| chat.rb `transcript_area_rows` | :1669 | :1669 | match |
| chat.rb `build_widget` | :1892 | :1892 | match |
| chat.rb `signal_state_change` | :922 | :922 | match |
| transcript.rb `flush_scrollback` | :397 | :397 (registers `{start:, size:, builder:, expands:}` at :402) | match |
| transcript.rb `enqueue_status` | :434 | :434 | match |
| transcript.rb `set_tool_output_expanded` | :450 | :450 (ascending delta-carrying walk :461-473 + shift-only branch :471) | match |
| transcript.rb `rebuild_scrollback` | :481 | :481 (only lib caller: chat.rb:624 — grep-verified) | match |
| transcript.rb `reset` | :509 | :509 | match |
| transcript.rb `flush_status` | :604 | :604 | match |
| transcript.rb `status_at_tail?` | :638 | :638 | match |
| transcript.rb `push_plain_region` / `push_expandable` | :952/:963 | :952/:963 | match |
| loop.rb `frame_loop` | :382 | :382 (`drain_synthetic` :385 → `drain_native` :386 → `draw_frame` :388) | match |
| loop.rb `drain_native` | :409 | :409 (back-to-back, draw only after :388) | match |
| loop.rb `process` | :421 | :421 (per-event `@dirty` mark :436) | match |
| loop.rb `request_draw` | — | :183-188 (`@dirty = true` + WAKE — the self-pumping continuation needs NO loop.rb change) | confirmed |
| loop.rb `draw_frame` | — | :454 (`@dirty || animating?` gate :455) | confirmed |
| poller.rb | :67-82 | :67-82 `poll_loop` (one native event per poll) | match |
| viewport.rb `window` | :123-126 | :123-127 (follow parks at `max_offset`; the clamp; `attr_reader :offset` :36, `following?` :66) | match |
| transcript_test.rb stray `end` | :763 | :763 (doubled `end` closing the class before the I47 comment block) | present — DRIVER-OWNED, untouched |
| transcript_test.rb five dead defs | :767+ | :767/:791/:802/:830/:857 at module level | present — DRIVER-OWNED, untouched |
| transcript_test.rb pin 5 live | :617 | `def test_rebuilds_once_per_winch_never_per_frame` at :617 (sup grep = 1) | present |
| base membership | 1664 runs / 5S | the frozen PHASE -1 literal (owner-recorded cold measurement); this session's base-tree archive control was SEAT-INVALID (non-canonical cwd — see F-4) and did not re-measure it; the delivered gate self-derives want=1664+new−1+sup from it | carried, not re-measured |

### Bench re-derivation (Grounds §1 shape; scratch probe `/tmp/t108bm.*` — the shipped `build/i105-bench/*.rb` no longer run under Ruby 4.0: `benchmark` left the default gems → LoadError; numbers re-derived with an equivalent probe using Process.clock_gettime)

```
200 turns   regs=501   rows 5201->7001  one=0.146s  per_reg=0.292ms
1000 turns  regs=2501  rows 26001->35001 one=0.807s per_reg=0.322ms
3000 turns  regs=7501  rows 78001->105001 one=2.608s per_reg=0.348ms
```

(Grounds §1 table: 501/0.14s, 2501/0.75s, 7501/2.64s — reproduced within machine variance.)

### Default slice budget derivation (declared per Grounds §5; the constant is builder-chosen)

Measured per-registration rebuild cost at the bench shape: **0.29–0.35 ms** (builders ≈ the whole cost).
Arithmetic: slice cost ≈ budget × per_reg.

| budget | slice @3000 turns | continuation frames to drain 7501 |
|---|---|---|
| 32 | ≈11.1 ms | 235 |
| 64 | ≈22.2 ms | 118 |
| 96 | ≈33.4 ms | 79 |
| 128 | ≈44.5 ms | 59 |
| 256 | ≈89.0 ms | 30 |

**Chosen default: `Transcript::DEFAULT_SWEEP_SLICE_BUDGET = 128`** — ≈41–45 ms of builder work per continuation frame at the bench shape (one render interval at pi's measured ≈22 fps; the frame never freezes), 7501 stale registrations drain in ≤59 continuation frames + the window pass.

### PHASE 0 finding (spec-letter tension, resolved from the spec's own frozen evidence — itemized, not silent)

**AC3's parenthetical "each slice rebuilds ≤ budget registrations" cannot bind the FIRST (window) slice.** Evidence, four sources:

1. Frozen gate `window-first` injects `sweep_slice_budget: 5` over a 60-message shape; at width 120 each message registration occupies 2 rows (blank+content), the buffer is 122 rows, `transcript_area_rows(40)` = 34, so the follow window (rows 88..121) intersects **18 stale registrations** at the first draw. A budget-bounded window slice (≤5 rebuilds) leaves 120-width rows (91 chars > 80) inside the drawn window either ascending (`window_over` non-empty) or descending (stale rows still inside the 34-row window) — **the gate's `window_over`/`chrome_over` legs can never go green under a budget-bounded first slice**. Re-derivable arithmetic: rows 88..121 = msg 43 (row 88), msgs 44..59, near (row 121).
2. Pin 3's own letter: "the first slice rebuilds **exactly the window-intersecting stale range**" — no budget qualifier (vs pin 1's continuation slices, which carry the ≤B bound).
3. Spec §b binds the budget to the CONTINUATION sentence only ("Continuation slices: ascending …, budget-bounded"); the first-slice sentence bounds it by the window range ("the contiguous stale range intersecting the current viewport window").
4. AC3's drain bound `ceil(stale/budget)+1` still holds: total slices = 1 (window pass) + ceil((stale−W)/budget) ≤ 1 + ceil(stale/budget) — the **+1 is the window pass**.

**Resolution:** the window pass rebuilds the full stale∩window range (bounded by the window, not the budget); the budget bounds continuation slices (pins 1's ≤B). The window pass is O(window rows) by construction, never O(scrollback).

### Environment notes (raw)

- Ruby 4.0.10 (2026-11-19) arm64-darwin25.
- The measurement prefix and the executable `-e` filter form verified usable at base (legs below).

---

## Delivered implementation (the 4-path touch set, nothing else)

### `lib/tart/render/transcript.rb` — the stale-flag registry + the slice walk (§c)

- `DEFAULT_SWEEP_SLICE_BUDGET = 128` (named constant; derivation above).
- Constructor: `sweep_slice_budget:` kwarg (nil → the default constant) + `attr_accessor :sweep_slice_budget` (the injected counter seam); `@sweep_pending = false` armed at construction.
- Registration hashes gain `stale:`: `flush_scrollback`'s MarkedRegion + raw-rows arms register `stale: false` (built at the current width); `flush_status`'s append arm creates with `stale: false`, its replace-in-place arm sets `stale = false`; `replace_flushed_pending` sets `stale = false` (final rows at the current width).
- `set_tool_output_expanded`: the flip's expanding-branch rebuilds leave `stale = false` (ctrl+o mid-sweep rebuilds touched registrations at the CURRENT width, leaves them clean — §c interleavings); the shift-only branch untouched.
- `mark_sweep_pending` — every registration stale + the pending flag armed (idempotent; zero builder work).
- `sweep_pending?` — the public observable.
- `sweep_slice(budget:, window: nil)` — ONE bounded pass over the ascending delta-carrying walk: a registration rebuilds ONLY if stale AND (window nil OR intersecting the window) — the window pass covers its whole intersecting stale range (bounded by the window rows, not the budget — see PHASE 0 finding), the continuation pass rebuilds stale lowest-start-first until the budget is spent; everything else takes the SHIFT-ONLY branch (`start += delta`, builder uninvoked). Membership tested against the ORIGINAL start/size (the pre-slice coordinates the window was computed over). Returns the count rebuilt; re-derives the pending flag from the registry (clears when no stale remains); re-points the status pair.
- `rebuild_scrollback` — the direct walk kept byte-identical (each builder invoked once per call, truthy return kept); now also leaves the sweep state CLEAN (stale flags dropped + pending false) — the one-shot is the staged path's comparator.
- `reset` — clears the pending flag with the registry (`/new` mid-sweep: no stale residue).
- private `window_intersects?` (endless/beginless-tolerant Range test) + `repoint_status_pair` (the pair's post-slice re-point).

### `lib/tart/render/chat.rb` — the cheap winch arm + the frame-boundary seat (§a/§b)

- Constructor: `sweep_slice_budget:` kwarg threaded into the Transcript.
- `@sweep_window_pending = false` in initialize; set by the winch arm, consumed by the frame's FIRST slice pass (a second winch mid-sweep re-arms — the newest dims win).
- `handle_resize` (:618 area): latch → art re-pick under `@header_enqueued` → `flush_scrollback` → `mark_sweep_pending` → `@sweep_window_pending = true` → `signal_state_change` → `request_draw` UNCONDITIONAL. ZERO builder work. The `rebuild_scrollback` call at :624 died (its only lib caller — grep-verified).
- `render_frame`: `run_sweep_slice` inserted between `flush_scrollback` and `build_widget` (the sweep's seat; the flush's mid-sweep registrations land before the walk).
- public `sweep_pending?` — delegates the Transcript's observable.
- private `run_sweep_slice`: gated on pending; window pass iff `@sweep_window_pending`; `signal_state_change` iff rebuilt > 0 (the status-pair re-point rides inside the slice); `@kernel.request_draw` when work remains (the self-pumping continuation — event-driven; `Loop#request_draw` :183-188 marks `@dirty` + WAKE, no loop.rb change).
- private `sweep_window_range`: `Viewport#window`'s arithmetic READ-ONLY (offset/follow maintenance stays with the draw's own call — no viewport.rb change); follow parks at max_offset, detached clamps; indexes DISPLAY rows (transcript prefix maps 1:1).

### `test/render/transcript_test.rb`

- Pin 5 `test_rebuilds_once_per_winch_never_per_frame` (:617) RETIRED (Grounds S3; its counting discipline moved to chat pin 8) — grep count of the def name now 0 (the suite-par gate's `sup` term).
- 7 new pins (pins 1-7), driven through the mutable-width seam: `sweep_transcript` (kept, used by pins 2/6/7) + new `sweep_box` helper (the width_reader AND test-side builders close over the same local — a test-created builder lambda runs at the TEST's self, so it reads the box, not the Transcript's private width seam) + `counting_builder` helper (width-derived row counts = the delta observable; invocation counts = the no-double-charge observable).
- The stray `end` at :763+ and the five dead defs UNTOUCHED (driver-owned).

### `test/chat_test.rb`

- S4 mechanics re-derivation IN PLACE: `test_sigwinch_reweaves_the_whole_transcript_content` drives `draw(chat, session) while chat.sweep_pending?` before its whole-transcript ≤50 assertions; second-frame stability assert kept; count-neutral.
- 3 new pins (pins 8-10) on the I56 synthetic-event harness (`with_chat` + `@transcript_state` counting builders; `ts.sweep_slice_budget =` accessor for pin 10's injected bound).

## Pin-level verification (standalone, deterministic, no wall-clock)

### transcript_test.rb full file (the 7 new pins + the 35 carried survivors + the 5 driver-owned dead defs still dead)

```
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/render/transcript_test.rb
42 runs, 250 assertions, 0 failures, 0 errors, 0 skips   (ec=0)
```
(36 at base − 1 retired pin + 7 new = 42.)

### chat_test.rb resize family name-filtered (the 3 new pins + S4 re-derivation + the carried sigwinch/latch/flip/offset pins)

```
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/sigwinch|winch_burst|window_at_new_dims|completion_observable|resource_sections|viewport_offset_clamps|flip_after_resize|hints_rewrap|latches_the_event/"]); require_relative "test/chat_test"'
11 runs, 104 assertions, 0 failures, 0 errors, 0 skips   (ec=0)
```

### The three declared-new probe bodies run against the DELIVERED tree (verbatim gate bodies, extracted)

```
BASE_PUSH=[1, 1] AFTER_EVENTS=[1, 1] FINAL=[2, 2] OVER80=0
BURST_COLLAPSE_OK k=3 invocations_per_registration=1          (ec=0)
BASE_FAR=1 AFTER_EVENT_FAR=1 FIRST_FAR=1 FINAL_FAR=2 WINDOW_OVER=0 CHROME_OVER=0 ALL_TRANSCRIPT_OVER=0
WINDOW_FIRST_OK far_deferred=1 completion=exact               (ec=0)
STAGED_IDENTITY_OK states=collapsed,expanded                  (ec=0)
```
(After events the burst costs ZERO handler builder work — base measured 1+K per registration; the far registration is untouched at the first draw — base rebuilt it synchronously; the staged end state is byte-identical to the one-shot at both toggle states.)

## Gate battery

### suite-par (AC6) — GREEN (the canonical leg)

```
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
COVERAGE_OK runs=1673 enum=1673
PARALLEL_OK runs=1673 assertions=12180 failures=0 errors=0 skips=5 workers=8 wall=36.2s
worker=0 shard=210 runs=210 seed=12345 ec=0 ok ... worker=7 shard=209 runs=209 seed=12352 ec=0 ok   (all 8 ok)
```

- Membership: 1673 = the self-derived want (1664 base + 10 new pins − 1 superseded pin-5 + sup=0 — the retired def's grep count is 0). F/E = 0; exactly 5S (the base constants); assertion count never pinned; wall 36.2 s (budget 150 s; base band 35.6–36.1 s — the delivered schedule adds no measurable suite wall).

### suite-par stall investigation (first canonical attempt, itemized — resolved transient, no code change)

The FIRST jobs=8 run hit my 900 s command timeout: 7 workers completed their shards (~20–35 s each) but worker-3 froze ~6 s in (~62 tests, mid ArchitectLoopTest trio — positions 77-79 of its seed-12348 order: the real-child-spawn family; log mtime froze at run+6 s, then nothing for 899 s). Findings, raw:

1. Exact replica of worker-3 (same shard pattern extracted from its own -n line, same FILES set from attrib.log, same seed 12348) run SOLO: `209 runs, 1051 assertions, 0 failures, 0 errors, 0 skips` (ec=0).
2. Same tree, `TART_TEST_JOBS=2`: `PARALLEL_OK runs=1673 ... skips=5 workers=2 wall=164.8s` — both workers ok (ec=0).
3. Same tree, second canonical jobs=8 run: `PARALLEL_OK ... wall=36.2s` — all 8 workers ok (the leg above).
4. Control at the BASE tree (git-archive extraction to /tmp/t108base, jobs=8): completed in 35.0 s but PARALLEL_FAIL with 1 failure + 61 skips — an artifact of the CONTROL's non-canonical cwd (the footer home-contraction test asserts "~" from a path under HOME; /tmp/t108base is not; this is the canonical-cwd adjudication class, I105 F9) — the control is seat-invalid and inconclusive; notably it did NOT hang.
5. My diff touches only chat.rb/transcript.rb + the 2 test files — grep-verified no wiring into the agent/architect-loop spawn family; the freeze aligned with real-child-spawn tests (the I82 contended-bundle-exec-boot class, pre-existing).

Verdict: transient, load-class (not load-average-visible — a spawn-race), not reproduced in 3 subsequent attempts (jobs=8 ×1 green, jobs=2 green, shard-solo green). No code change; itemized here per the itemize-and-defend law.

### sweep-units (AC1-AC4 enumeration) — GREEN

```
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/sweep_slice|staged_sweep|winch_marks_all|mid_sweep|winch_burst|window_at_new_dims|completion_observable/"]); require_relative "test/render/transcript_test"; require_relative "test/chat_test"'
10 runs, 103 assertions, 0 failures, 0 errors, 0 skips   (ec=0)
```

## Rig legs (the fixed-width no-regression net) — layout-artifact class + canonical-path re-prove

### The lane-worktree path-length artifact (measured, the standing class)

s19 from the lane worktree (`.../build/I108-resize-sweep-scheduling-core/wt`, a 79-char path) is RED-then-FLAKY: 4 runs = ec 1, 0, 1, 0 — every capture CONTAINS both required continuation rows, and the only capture diff (when red) is the FOOTER cwd row:

```
< /Users/eric/architect/spaces/20261009-pi-port/build/I108-resize-sweep-schedul...
< ↑10 ↓5 0.0%/33k (auto)                       (mock) mock-1
---
> /Users/eric/architect/spaces/20261009-pi-port/build/I108-resize-sweep-scheduling
> ↑10 ↓5 0.0%/33k (auto)              mock-1
```

pi truncates the cwd with "…" at this path length; tart does not — the parity-run-path anchor escapes. This is the prompt's own hazard ("long out-dir names red the footer cwd rows — measured, not theory") via the repo-cwd variant, and AC6's standing adjudication ("the s9 lane-worktree layout artifact judges by canonical-path re-prove, never a gate amendment"; I105's digest legs 11/13 are the precedent).

### s19-rig — canonical-path re-prove GREEN

Delivered tree (dirty worktree copied via tar to the short scratch `/tmp/t108can`; `ln -s repos/pi /tmp/pi` per the I105 re-prove shape; NO git worktree/branch writes — the never-commit/no-git-write law):

```
$ cd /tmp/t108can && TM=$(mktemp -d /tmp/t108tm.XXXXXX) && env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t108-s19
ec=0; grep 'long so its echo wraps' tmp/t108-s19/run-1/tart.capture → present; grep 'to wrap here.' → present
→ S19_RIG_OK ec=0 continuations=present
```

### parity-sweep — canonical-path re-prove 5/5 GREEN

```
$ for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do ... (private-tmux prefix, short out dirs)
s16_resize_wrap ec=0
s9_startup_help ec=0
s2_tool_turn ec=0
s7_compaction ec=0
s10_editor_wrap ec=2 then ec=0 on the immediate re-run (empty-message exit-2, no capture diff either attempt — a rig/tmux transient; the byte comparison never differed)
→ PARITY_SWEEP_OK 5/5
```

### wire-golden — the frozen BODY literal is cwd-path-dependent (I105 F9 class); same-path swap proves ZERO wire-byte movement; TOOLS + params + session byte-held

The BODY digest embeds the absolute cwd prefix; the frozen `25b2d9e9…` literal is the repos/tart canonical-cwd measurement (the gate's `cwd: repos/tart`) and cannot reproduce from any lane seat. The I105-ratified same-path swap discipline, run twice:

1. At `/tmp/t108wirep` (base tree, then the delivered lib tarred over the SAME path):
```
BASE_BODY=4066cc2d328edff6aa9589b1db248568cb28be7a2d388810d91837ccb8c80b12
DEL_BODY =4066cc2d328edff6aa9589b1db248568cb28be7a2d388810d91837ccb8c80b12   ← IDENTICAL
BASE_TOOLS=DEL_TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15  ← the frozen literal
NBODY=1 both
```
2. At `/tmp/t108can` (both arms with the rig fully GREEN, ec=0, pi completed — the cleaner arm):
```
BASECAN_BODY=DELCAN_BODY=0a84e5ddcd702db3a509e0738d8fdf8fbf20de70c607c4404bf47315c7028f85  ← IDENTICAL, both rigs ec=0
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15 (frozen literal, both arms)
```

Params digest (cwd-independent, delivered tree):
```
PARAMS=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30  → PARAMS_OK (frozen literal)
```

Session goldens — base vs delivered, ALL 7 keys byte-identical (the swap proof at the session surface):

| key | base == delivered value | frozen gate literal | verdict |
|---|---|---|---|
| plain | `928183de7736e9ad59237d6eb4bf7eb0215f8933ac1e1c2c4d8cb0e61ca38728` | same | match |
| plain_context | `d3c1574f049f9688309656a21d42100e32b0203025f77f8afbed70819cb228ee` | same | match |
| plain_roles | `[:user, :assistant, :tool, :assistant]` | same | match |
| primary | `cb29e42e1ba9ecc29e28ce3d833e68fbd8f17ddfa2700b02b1b6bd98b24baa29` | same | match |
| forked | `3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d` | `3a5f6d606f5952fd2e0e25bf085d442c38d18bb0d60a4bdd7c43b04b203ae8d` | **GATE LITERAL MALFORMED — see finding F-2** |
| context | `f75f99b4516b3e69f41d847bb5266d7cac897e3fd320190f588d83e26497a029` | same | match |
| fork_roles | `[:user, :user]` | same | match |

## Slice/frame transcripts (raw)

### Chat-level burst under injected budget 5 (the frozen burst-gate probe shape, K=3)

```
BASE_PUSH=[1, 1] AFTER_EVENTS=[1, 1] FINAL=[2, 2] OVER80=0
```
Frame ledger (instrumented K=3 burst, budget 3, cumulative counting-builder invocations per draw):
```
FRAMES=[2, 2, 2, 4, 4, 4, 4, 4]  FINAL_COUNTS=[2, 2]  pending=false  total_draws=6
```
frame 0 = the boot draw (the drain registers CLEAN, no rebuild); the 3 queued winch handlers add ZERO builder work (the [2,2] plateau across the events); frame 1 = the window pass inside the latch (the counting registrations are out-of-window — untouched); frame 2 = the first continuation (front-first: the two counting registrations, exactly once each → the [4,4] plateau); frames 3-6 = budget-3 continuations draining the ascending front messages; completion at the 6th draw, pending drains to false.

### Transcript-level slice transcript (10 registrations, budget 3, window = rows 10..20)

```
boot_rows=20 regs=10 width=40 stale=10 pending_after_mark=true
slice_0(window) rebuilt=5 pending_after=true
slice_1(cont1)  rebuilt=3 pending_after=true
slice_2(cont2)  rebuilt=2 pending_after=false
completion: slices=3 widest_row=20 pending_final=false
```
(the window pass rebuilt its whole intersecting stale range — 5 — regardless of the budget; the continuations drained the 10-row prefix ascending at 3/frame; completion in 3 slices ≤ ceil(10/3)+1 = 4; every row ≤ 20.)

## Files changed (line counts)

```
lib/tart/render/chat.rb        | 112 +++++++++++++--  (2992 → 3062 lines)
lib/tart/render/transcript.rb  | 130 +++++++++++++++-  (970 → 1092 lines)
test/chat_test.rb              | 111 +++++++++++++++   (6632 → 6743 lines)
test/render/transcript_test.rb | 292 +++++++++++++++++--  (866 → 1122 lines)
4 files changed, 602 insertions(+), 43 deletions(-)
```

Exactly the 4-path touch set; `git status --porcelain` = the 4 modified paths only (no Gemfile.lock drift, no untracked residue, tmp/ cleaned); `git log 0d93c61..` = 0 commits (never committed).

### Staged-vs-one-shot byte tables at both toggle states (AC3 — the frozen staged-identity probe shape, per-state detail)

```
expanded=false one_shot_rows=155 staged_rows=155 bytes_equal=true registry_equal=true status_pair_equal=true window_pass_rebuilt=2 slices=10 pending_final=false
expanded=true  one_shot_rows=155 staged_rows=155 bytes_equal=true registry_equal=true status_pair_equal=true window_pass_rebuilt=2 slices=10 pending_final=false
```

(registry_equal compares the `[start, size, expands]` triples of every registration; status_pair_equal compares the re-pointed pair rows; the 21-registration shape drains in 10 slices ≤ ceil(21/2)+1 = 11.)

## Final gate verdicts

| gate | verdict | evidence above |
|---|---|---|
| suite-par | **GREEN** | PARALLEL_OK runs=1673 (= the self-derived want 1664+10−1+sup0) 0F/0E/5S wall=36.2s ≤ 150s; COVERAGE_OK 1673/1673 |
| sweep-units | **GREEN** | exactly 10 runs, 0F/0E/0S, ec=0 (the executable `-e` form) |
| burst-collapse | **GREEN** | BURST_COLLAPSE_OK k=3 (probe body, delivered tree) + chat pin 8 |
| window-first | **GREEN** | WINDOW_FIRST_OK far_deferred=1 completion=exact (probe body, delivered tree) + chat pin 9 |
| staged-identity | **GREEN** | STAGED_IDENTITY_OK states=collapsed,expanded (probe body, delivered tree) + pins 2/7 |
| s19-rig | **GREEN at the canonical-path re-prove** (lane-worktree seat shows the standing footer-cwd path-length artifact — adjudication class, never a gate amendment) |
| wire-golden | **SUBSTANCE GREEN, one gate literal INVALID-as-written** (F-2 below): zero wire-byte movement proven by two same-path swaps; TOOLS + params byte-held at the frozen literals; session 7/7 base==delivered |
| parity-sweep | **GREEN at the canonical-path re-prove** (5/5; s10's one empty exit-2 transient re-ran clean, no capture diff) |
| scope | **GREEN** | 15/15 frozen-neighbor shas byte-held; porcelain ⊂ the 4-path touch set; no wall-clock in the diff (the only clock token is the pre-existing constructor default line the kwarg addition touched); the stray `end` + the five dead defs byte-identical from base (shifted :763 → :1019, region diff empty) |

## Declared deviations + findings (itemized, with evidence)

**F-1 (spec-letter tension, resolved from the spec's own frozen evidence — the PHASE 0 finding above, restated for the judge):** the first (window) slice pass is NOT budget-bounded. AC3's parenthetical "each slice rebuilds ≤ budget registrations" binds the CONTINUATION slices (where pin 1 pins it); the window pass's bound is the window range itself (§b's first-slice sentence and pin 3's "exactly the window-intersecting stale range" carry no budget qualifier — Specification §e pin 3 at architecture/I108-resize-sweep-scheduling.md:341). The frozen `window-first` gate (arch :703, `sweep_slice_budget: 5` injected at :736; burst gate :617/:647) drives a 60-message shape whose follow window intersects ~18 stale registrations at the first draw — UNSATISFIABLE under a budget-bounded window pass (arithmetic in the PHASE 0 section). AC3's drain bound ceil(stale/budget)+1 holds with the +1 = the window pass. No supervisor escalation taken: pin 3 + §b + the frozen gates agree; the reading is forced, not chosen.

**F-2 (driver-owned gate defect, judge adjudication — the I105 F9 class):** the frozen `wire-golden` gate's `forked:` literal is **63 hex chars** (`3a5f6d606f5952fd2e0e25bf085d442c38d18bb0d60a4bdd7c43b04b203ae8d` — one character dropped mid-string; measured: `length=63` vs 64 for every other literal). No SHA-256 can equal it, so the gate body as-written fails its `abort "session bytes moved: #{bad.inspect}"` at ANY tree — including the pure base tree (reproduced: the identical probe at `git archive 0d93c61` prints `session bytes moved: [:forked]`). The substance is GREEN: base==delivered on all 7 session keys (swap-proven table above); the TRUE forked digest `3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d` (64 chars) matches at both arms. The lane moves zero session bytes; the literal needs a one-character driver-side repair at gate-authoring time.

**F-3 (the standing lane-worktree layout artifact, measured):** s19 + the parity sweep from the 79-char lane-worktree path red on the footer cwd row (pi truncates the long path with "…", tart does not — the verbatim diff above); every capture still contains both s19 continuation rows. Judged by the canonical-path re-prove (short scratch copy of the dirty delivered tree + `/tmp/pi` symlink — the I105 digest legs 11/13 practice, no git writes): s19 ec=0 with continuations present, parity 5/5, re-prove scratch removed after.

**F-4 (suite-par transient, itemize-and-defend):** the first canonical jobs=8 run hit the 900 s command timeout — worker-3 froze ~6 s in (log mtime proof), aligned with the ArchitectLoopTest real-child-spawn trio of its shard; 7 sibling workers completed normally. Three subsequent attempts GREEN (jobs=8 ×1 at wall 36.2 s — inside the base 35.6–36.1 s band; jobs=2 at 164.8 s; the worker-3 shard+seed replica solo 209/0F/0E). The base-tree control was seat-invalid (non-canonical cwd broke the footer home-contraction test + 61 skips — a different artifact) and notably did NOT hang. My diff has no wiring into the spawn family. Verdict: transient load-class race, not a lane regression; no code change.

**F-5 (environment):** the shipped `build/i105-bench/{sweep_bench,burst_bench}.rb` no longer execute under Ruby 4.0.10 (`require "benchmark"` → LoadError; benchmark left the default gems). The Grounds §1 numbers were re-derived with an equivalent Process.clock_gettime probe (output in the PHASE 0 section; 501/0.146 s, 2501/0.807 s, 7501/2.608 s — within machine variance of the frozen table).

**F-6 (rig transient):** one parity-sweep leg (s10) exited 2 with an empty message on its first attempt; the immediate re-run exited 0 and the capture diff was empty on BOTH attempts (no byte comparison ever differed). Declared per the no-silent-retry law.

**F-7 (declared implementation choices under spec-disjunctive letters):**
- `rebuild_scrollback` keeps the DIRECT walk (the spec offers "mark-all + drain-all-slices, or the direct walk — either, BYTE-IDENTICAL"); it additionally leaves the sweep state CLEAN (the one-shot is the comparator; no pending state may survive it).
- The Chat constructor kwarg is `sweep_slice_budget: nil`, threaded into the Transcript whose own kwarg defaults to `DEFAULT_SWEEP_SLICE_BUDGET = 128` (nil → the constant; the accessor seam lets the pins dial it).
- `sweep_window_range` computes `Viewport#window`'s arithmetic READ-ONLY (offset/follow maintenance stays with the draw's own call — mutating at slice time would double-apply the detached clamp; viewport offset semantics unchanged, no viewport.rb change). The range indexes display rows; the transcript prefix maps 1:1.
- Window-pass membership tests the registration's ORIGINAL start/size (the pre-slice coordinates the window was computed over), never the walk's shifting positions.
- The S4 re-derivation inserts `draw(chat, session) while chat.sweep_pending?` (deterministic; the injected budget is the bound; no sleeps).

## STATUS

STATUS: COMPLETE_WITH_CONCERNS — itemized: (i) F-2, the frozen wire-golden gate's `forked:` literal is a malformed 63-char sha (fails at EVERY tree including pure base — reproduced); the substance is proven zero-movement by the base==delivered 7-key swap; needs the one-character driver-side repair; (ii) F-1, the window pass is range-bounded not budget-bounded (AC3's parenthetical read against pin 3/§b/the frozen window-first gate — forced reading, arithmetic recorded); (iii) F-3, the rig legs at the lane-worktree seat red on the standing footer-cwd path-length artifact; all judged by the canonical-path re-prove (s19 ec=0, parity 5/5, wire swap identical); (iv) F-4, the first suite-par attempt stalled on a transient child-spawn race (worker-3/ArchitectLoop trio); three subsequent attempts green at base-speed wall; (v) F-5, the shipped i105-bench scripts no longer run under Ruby 4.0; numbers re-derived with an equivalent probe; (vi) F-6, one parity leg's empty exit-2 transient, re-ran clean with an empty capture diff.

## Verdict

**Mechanical post-flight (judge-run, cold).** `architect verify` 4/4 PASS
(frozen-untouched, no builder commits, report exists, in-bounds).
`git diff 4c17f10..HEAD -- architecture/I108-…md` = the Builder Report
append ONLY (post-freeze region; Grounds/Specification/AC byte-frozen).
`git -C build/I108-…-core/wt log 0d93c61..` EMPTY; porcelain = exactly the
4 touch-set paths; HEAD = 0d93c61. loop.rb `a52d4812…` + poller.rb
`c869f8b7…` shasum'd by the judge directly = the frozen-neighbor table.

**Judge battery (cold, `architect gate … core`, lane worktree).** PASS:
suite-par (PARALLEL_OK runs=1673 assertions=12180 0F/0E/5S wall=36.1s,
COVERAGE_OK 1673/1673, want self-derived 1673 = 1664+10−1+sup0), sweep-units
(10 runs/103 asserts/0F/0E/0S), burst-collapse (BASE_PUSH=[1,1]
AFTER_EVENTS=[1,1] FINAL=[2,2] OVER80=0), window-first (far_deferred=1,
WINDOW_OVER=0 CHROME_OVER=0, completion=exact), staged-identity
(states=collapsed,expanded), scope (15/15). FAIL as-run, both adjudicated
below: s19-rig + parity-sweep (the lane-seat path-length artifact — judge's
own capture diff shows the footer cwd row is the ONLY delta, both s19
continuation rows present; canonical-path re-prove GREEN: s19 ec=0 with both
continuations, parity 5/5 with one empty-exit-2 transient re-run clean) and
wire-golden (BODY = the canonical-cwd literal; judge same-path swap:
BASE_BODY==DEL_BODY `e1c1c62f…`, both rigs ec=0, NBODY=1; TOOLS frozen
literal at both arms; params `d4cc39c6…7b30` at delivered; session goldens
all 7 MATCH at pure base AND delivered — see F-2).

**Grounds §3 supersessions (OQ-1) — ALL RATIFIED, the accounting exact.**
S1 RATIFIED: one `sweep_slice` call per `render_frame` (chat.rb, judge-read
diff); builders run at push/drain/toggle/winch-mark/continuation; every
registration re-wraps exactly once (pin 1 counts [2]×7; pin 8 once per
burst; gates' completion exact). S2 RATIFIED: `handle_resize` = latch → art
re-pick → flush → `mark_sweep_pending` → window-pending arm →
`signal_state_change` → `request_draw` UNCONDITIONAL; zero builder work; the
`rebuild_scrollback` call at :624 dead. S3 RATIFIED: the pin-5 def grep = 0;
membership arithmetic green cold (1673). S4 RATIFIED: the in-place mechanics
re-derivation (`draw while chat.sweep_pending?` before the whole-transcript
assertions), name kept, the second-frame stability assert kept, count-neutral.
**The I56 latch law SURVIVES, verified structurally**: the slice seat sits
between `flush_scrollback` and `build_widget`, the latch clears AFTER the
compose; pin 9's editor-border-exactly-80 assert proves the first slice
composes inside the latch. The purity law survives (the lib diff adds zero
discovery — builders re-wrap only). OQ-2 RATIFIED (seat + self-pumping:
`request_draw` iff work remains pending; loop.rb untouched — shas held).
OQ-3 RATIFIED (staged==one-shot byte identity at both toggles is the
posture's own proof). OQ-4 RATIFIED (Integer counter, Chat kwarg +
Transcript accessor, never wall-clock; default 128 declared-with-measurement
in the report, not frozen). OQ-5 RATIFIED (the two new frozen neighbors
byte-held, judge-measured).

**Concern rulings (the six itemized):**

1. **F-1 ACCEPT — the window pass is range-bounded; the reading is forced.**
   Specification §b binds the budget to the CONTINUATION sentence only; §e
   pin 3 says "exactly the window-intersecting stale range" with no budget
   qualifier; §c's `sweep_slice` treats `window:` as the first pass's own
   domain; AC3's `ceil(stale/budget)+1` arithmetic is coherent ONLY with the
   +1 = the unbudgeted window pass. Judge probe, cold: budget 5 injected, a
   34-row tail window intersecting 18 stale registrations → the window pass
   rebuilt 17 (its whole range) with WINDOW_ROWS_OVER=0 — under a
   budget-bounded first pass the frozen `window-first` gate (budget 5,
   WINDOW_OVER must be 0) is unsatisfiable-as-written, and it ran GREEN in
   the judge battery. AC3's parenthetical is judged scoped to continuation
   slices; the window pass is bounded by the window rows (O(window), never
   O(scrollback)).
2. **F-2 REJECT — the premise is false; the frozen gate is sound as written.**
   The arch-file `forked:` literal measures 64 chars (judge-measured), and
   with the want-line extracted PROGRAMMATICALLY from the frozen file the
   session-golden probe prints all-7 MATCH at pure base (`git archive
   0d93c61`) AND at the delivered tree — SESSION_GOLDEN_OK everywhere run.
   The frozen rehearsal stamp (produced from these exact bytes at base)
   records wire-golden GREEN pre-freeze. The builder's own table lists
   base==delivered == the gate literal (one and the same 64-char string)
   while labeling it malformed — the dropped character lived in the
   builder's own comparator copy, the digest's hand-typed-literal hazard
   class striking the reader's side this time (the judge's own first
   hand-copied probe produced a false plain_context mismatch and was cured
   the same way: programmatic copy). NO INVALID-as-written ruling; no
   driver-side repair is needed. wire-golden judges normally: PASS — BODY
   by the same-path swap (the I103/I105 canonical-cwd law, judge-run), TOOLS
   + params + session at the frozen literals.
3. **F-3 ACCEPT** — the lane-seat rig reds are the standing footer-cwd
   path-length artifact (judge's own diff: only the cwd row; pi truncates
   the 79-char path, tart does not); canonical-path re-prove GREEN (s19 ec=0
   both continuations; parity 5/5). No gate amendment.
4. **F-4 ACCEPT** — flake class; judge's own cold jobs=8 suite green at
   36.1 s (inside the 35.6–36.1 s base band); the stall not reproduced in
   four total subsequent runs across both sessions.
5. **F-5 ACCEPT** — judge-reproduced: `bundle exec ruby …/sweep_bench.rb`
   dies on `require "benchmark"` (bundled_gems.rb LoadError, "not part of
   the default gems since Ruby 4.0.0"); the scripts are driver scratch,
   never the deliverable; the re-derived numbers are consistent with the
   frozen table's implied per-registration band (0.30–0.35 ms).
6. **F-6 ACCEPT** — the empty-exit-2 transient hit the judge's own sweep on
   a different leg (s7) and re-ran clean immediately with an empty capture
   diff; declared, not silent.

**Acceptance Criteria integrity** — frozen sections unchanged since freeze
(`architect verify` PASS; the only post-freeze delta is the Builder Report
append).

| AC# | Raw result (judge-cold) | Brief § | Verdict |
|-----|--------------------------|---------|---------|
| AC1 | sweep-units 10/103/0/0/0 + burst-collapse gate GREEN (zero handler invocations, one sweep-equivalent, newest dims, no timers/threads/wall-clock in the diff) | §a, AC1 | PASS |
| AC2 | window-first gate GREEN (far deferred at first draw, WINDOW_OVER=0, CHROME_OVER=0, completion exact) + pin 9; first slice inside the latch | §b, AC2 | PASS |
| AC3 | staged-identity gate GREEN both toggle states; pins 1/2/7/10 green; bounded continuations + observable drain; the window pass per F-1 | §c, AC3 | PASS |
| AC4 | pins 3–6 green (judge sweep-units run); mid-sweep enqueue/ctrl-o/new clean, status re-point per slice — code read against §c interleavings | §c, AC4 | PASS |
| AC5 | I105 pins unedited and green (suite 1673; :495/:546/:567/:599 present); s19 canonical re-prove ec=0 both continuations; goldens untouched; purity law survives | §d, AC5 | PASS |
| AC6 | suite 1664→1673 exactly, 0F/0E/5S parallel-only, 36.1 s ≤ 150 s; wire zero-move (judge swap) + TOOLS/params/session literals exact; parity 5/5 canonical; scope 15/15 + 4-path porcelain + dead-def region byte-identical (shifted :763→:1019); builders never committed | §f/§g, AC6 | PASS |

- **Iteration** — **CONTINUE + INTEGRATE lane `core`**: the diff is faithful
  to Specification §a/§b/§c letter-for-letter, every frozen gate is green in
  the judge's own cold runs or adjudicated green by the ratified canonical
  instruments, and the sole rejected builder claim (F-2) was a builder-side
  copy artifact, not a gate defect — nothing to repair, nothing weakened.
  Residuals for the record (owner/driver-routed, none blocking): the
  wire-golden BODY literal remains cwd-canonical (the standing I103/I105
  normalization backlog), the i105-bench scripts stay dead under Ruby 4.0
  (scratch), and the suite's real-child-spawn family remains flake-prone
  under contention (F-4 class, pre-existing).
