# Plan — resize-sweep-scheduling (collapse the winch burst; make the re-wrap incremental, window-first)

Operator plan 2026-11-22 (owner rulings in `/architect-discuss`, same session:
diagnosis measured live; coalesce-at-frame-boundary ruling; incremental
window-first ruling). Repo in scope: **tart**. One iteration, one ENTRY.

**Queue position.** Owner-directed insert into the standing queue
(`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`): this ENTRY
jumps ahead of ENTRY 11 (ratatui-event-fd-seam) — the standing plan's
execution order is amended to `… ENTRY 4 (landed, I105) → THIS → ENTRY 11 →
ENTRY 7 → …`. It is the owner-priority fast-follow to I105: PR #29 is open on
exactly this surface, and the owner's live-run testing found the delivered
sweep unusably slow at very long scrollback. Whether this folds into PR #29 or
follows it is the owner's landing call, not the loop's.

## Standing context (every spec reads this)

- **The measured defect (this session, real seams, committed numbers).** I105's
  `handle_resize` (lib/tart/render/chat.rb:618) runs the FULL
  `rebuild_scrollback` synchronously per event, and the kernel's `frame_loop`
  `drain_native` (lib/tart/core/loop.rb:401) processes EVERY queued native
  event back-to-back, drawing only after the drain. A window drag emits one
  SIGWINCH per intermediate size — so a drag costs (events × full sweep) before
  the FIRST visible change. Bench scripts:
  `build/i105-bench/sweep_bench.rb` + `build/i105-bench/burst_bench.rb`
  (scratch, gitignored — the numbers are the durable record; re-derivation
  shape is in the scripts):

  | scrollback | registrations | rows 120→80 | one sweep | 12-event drag |
  |---|---|---|---|---|
  | 200 turns | 501 | 5201→7001 | 0.14 s | 1.8 s |
  | 1000 turns | 2501 | 26001→35001 | 0.75 s | 9.2 s |
  | 3000 turns | 7501 | 78001→105001 | 2.64 s | 29.2 s |

  Builders ≈ 90 % of sweep time (markdown re-parse + re-wrap); splice
  secondary. Two independent terms: burst amplification (no coalescing) and
  the single sweep's O(N).
- **Verification gate (tart; owner law 2026-11-22 — parallel-only).**
  `bundle exec rake test:par` at `repos/tart`, ALWAYS under the I105 digest's
  measurement prefix (env-scrub: `P` strips mise shims from PATH, `U` strips
  every `TART_*` except `TART_TEST_JOBS`/`TART_E2E_SPACE`, `TERM=xterm-256color`,
  `COLORTERM=truecolor`, never `-W0`). Suite membership self-derives at base
  (the ratified `want = base + new − (4 − sup)` shape; I105 integrated at
  1664/0F/0E/5S — re-measure at the lane base, counts are never pinned).
  Parity battery + `WIRE_BODIES_OK` + `SESSION_GOLDEN_OK` exact commands: the
  freshest handoff, `notes/spec-digest-20261122T135141Z-resize-reweave.md` —
  carry ALL of its conventions forward (they are binding house style now).
- **Owner laws in force.** Fibers/async exclusively (no Mutex/CV/Thread in
  lib/ — the poller is the one ratified exemption); tests measure the thing —
  NO wall-clock synchronization asserts anywhere (deterministic observables
  only: injected clocks/counters, the I37 clock-seam precedent); no push, no
  `gh` — the owner lands PRs; serial suite retired everywhere.
- **Process carry-ins (binding).** Gate bodies pre-verified cold before
  `architect rehearse`; RED is the healthy pre-freeze verdict; lanes fence
  lives INSIDE `## Specification` under a `## Lane plan` heading (the I105
  discovery — provision reads only the Specification body); gate scratch
  mktemp-only (`/tmp/t108*` era); 64-char shas copied programmatically;
  lane scope globs suffix-tolerant; assertion counts never pinned; long gates
  declare `timeout:`; the known lane-worktree layout artifacts (s9 depth,
  wire-bodies path binding) judged by canonical-path re-prove, never amended.

## ENTRY 1 — iteration `resize-sweep-scheduling` (repo: tart, 1 lane `core`)

**Objective.** Make the I105 re-wrap usable at very long scrollback: the
screen responds to a SIGWINCH within one frame even while a drag streams
events, and the full-transcript re-wrap completes incrementally without ever
freezing a frame. Two deliverables, both owner-ruled this session:

1. **Frame-boundary coalescing (NOT a time-debounce).** `handle_resize`
   becomes cheap: latch dims, art re-pick under `@header_enqueued`, drain the
   scrollback queue, MARK the sweep pending, request the draw — no builder
   work. The sweep runs at the FRAME boundary (`render_frame`, chat.rb:556,
   where flush already lives), gated on the pending flag: at most one
   sweep-slice pass per frame, at the NEWEST latched dims. A queued burst of
   K winch events collapses to one sweep's worth of work with zero added
   latency for single events. No timers. This is pi's shape — resize →
   requestRender → one re-render per frame at the latest dims
   (pi packages/tui/src/tui.ts:916-921) — a time-debounce is not.
2. **Incremental window-first sweep.** Registrations gain a stale flag; the
   winch marks all stale. The first post-winch frame rebuilds ONLY the
   contiguous stale range intersecting the viewport window (locally
   consistent — the prefix is untouched), then draws: the visible screen is
   correct immediately. Continuation slices sweep the remaining stale
   registrations ASCENDING from the front across subsequent frames, each
   slice bounded by a deterministic budget (an injected slice/counter seam —
   never wall-clock), reusing the existing delta-carrying walk where
   already-clean registrations take the shift-only branch
   `set_tool_output_expanded` (transcript.rb:450) already has. Spinner and
   input stay live throughout; every registration still reaches the
   new-width rows — the I105 semantics are preserved EXACTLY, only the
   schedule changes.

**Frozen-letter supersessions this spec must record (the I105/I56 laws it
revises).** (a) I105's "one sweep per winch, never per frame; builders run
only at push, drain-materialize, toggle, and winch" becomes "at most one
bounded sweep slice per frame; builders run at push, drain-materialize,
toggle, winch, and sweep continuation; every registration eventually
re-wraps". (b) I105 Specification §d's handle_resize letter (drain + sweep
inside the handler) becomes the deferred form above. (c) The I56 latch law
SURVIVES unchanged: the latched dims still drive the first composed frame —
the first slice runs inside it. (d) The I105 purity law (OQ-4, ratified)
survives untouched: no slice re-discovers anything.

**Grounds to read.** lib/tart/render/chat.rb — `handle_resize` :618,
`render_frame` :556 (flush/build/latch-clear — the sweep's new seat),
`build_widget`, `viewport_width`; lib/tart/render/transcript.rb —
`rebuild_scrollback` :481, `set_tool_output_expanded` :450 (the delta walk +
the shift-only branch), `flush_scrollback` :397, the registration hash
`{start:, size:, builder:, expands:}`; lib/tart/core/loop.rb — `frame_loop`
:382, `drain_native` :401, `process` (the per-event dirty mark), the poller
bridge (lib/tart/core/poller.rb — events arrive one per intermediate size);
lib/tart/render/viewport.rb — `window`/`offset`/`follow` (follow mode parks
at the buffer tail — the common-case window); pi oracle
`repos/pi/packages/tui/src/tui.ts:916-921` + `terminal.ts:195-209` (the
batched re-render being matched); `architecture/I105-resize-reweave.md` (the
letters being revised + every I105 pin that must keep passing);
`architecture/I56-resize-layout.md` (the latch law);
`notes/spec-digest-20261122T135141Z-resize-reweave.md` (the binding handoff);
`build/i105-bench/*.rb` (the reproduction).

**Acceptance direction (spec refines into frozen AC).**
- **Burst collapse, deterministically.** K queued resize events → exactly one
  sweep-equivalent of builder invocations total (count them via the harness
  seam — K never multiplies the work); the first post-burst frame presents at
  the newest dims.
- **Window-first responsiveness.** On one winch at large scrollback, the FIRST
  post-winch frame's viewport window content is re-wrapped at the latched
  dims (window-intersecting registrations rebuilt before that draw; the
  editor/header/footer correct in the same frame — I56 parity held).
- **Eventual completion.** Every registration reaches new-width rows within a
  bounded, deterministic frame count under the injected budget; completion is
  observable (the pending flag drains); nothing stays stale.
- **Byte-identity (the strongest pin).** Buffer + registry end state after a
  staged sweep == end state after a synchronous one-shot sweep at the same
  dims — both toggle states exercised, starts/sizes/pair identity included.
- **Interleavings stay sound.** Enqueue/drain mid-sweep registers and lands
  at the current width without corrupting the walk; ctrl+o mid-sweep
  rebuilds touched registrations at the current width and keeps the delta
  arithmetic consistent; `/new` mid-sweep leaves no stale state; the status
  pair re-point survives slices.
- **I105 stands.** Every I105 AC property holds at end state: the
  queued-unflushed item lands at the new width; constant-width no-op
  byte-identity; every-family re-wrap; the s19 rig scenario green.
- **Fixed-width no-regression.** Resize never fires at constant width; the
  full battery (goldens, s1–s19, `WIRE_BODIES_OK`, `SESSION_GOLDEN_OK`) cold
  and unchanged.

**Constraints.** The materialized-rows architecture stands — this is
scheduling, not a per-frame re-render of everything (each frame's sweep work
is bounded; the bound is a deterministic counter, never ms). No time-based
debounce, no timers, no new threads/mutexes. The purity law untouched. The
I56 editor/composer seam untouched. Viewport offset semantics unchanged
(follow stays at the tail; mid-sweep totals are internally consistent by
construction). Out of scope, named: `display_lines`' O(N) full-array concat
per drawn frame (backlog candidate — same neighborhood, separate entry);
the dead I47 pins at test/render/transcript_test.rb:603 (routed separately
in PR #29's follow-ups — it moves membership arithmetic); lazy-on-view
rebuild (the natural successor if slices prove insufficient at extreme N —
named, not built). Scope gates cut against the pre-iteration integrated tip
(`0d93c61`). The PR-#29 known follow-up "resize-units gate rake-loader
abort" carries HERE: the spec authors that gate in an executable form (the
declared-RED smoke-execution law — every gate body runs cold before freeze).
Routing: all roles `zai/glm-5.3 · high` (architect.yaml standing); builder
effort HIGH.
