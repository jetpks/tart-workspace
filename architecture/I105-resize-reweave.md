# I105: resize-reweave

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I105 grounds — resize-reweave

## §0 Entry, base, PHASE -1 verification

ENTRY 4 of the KB-PORT plan (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
rev7 `3af1504`, ENTRY 4; the follow-up (4) resolution commit `484cf76` is
narrative-only — nothing in the tree). The owner's live-run complaint: after a
window resize the transcript CONTENT stays at boot width and overflows the right
edge while the composer already reflows. This completes the sweep I56
deliberately deferred (I56 Grounds §6, quoted in the plan: "tool blocks / the
compaction panel / the resource sections stay boot-width — an inconsistent
half-state"). Full re-wrap on SIGWINCH is pi parity (BRIEF §8), not a tart
invention (§2 here).

Base: `repos/tart` on `project/schema-seam-parity` @ **`438d70f`** = the I104
integration merge (base `3e3b8a2` + I102 squash `72e7209` + I103 lane merge
`d5f062b` + I104 lane merge; `[ahead 10]`, NO PUSH — the owner lands).
Porcelain at spec time: untracked `t104cache/` only (the I104 lever-(b) cache
dir — safe to keep; a wipe merely forces cold misses). Integration goes
`--into project/schema-seam-parity` (the standing I98–I104 convention).

PHASE -1 (all this session, at `438d70f`, under load 3.2–3.5 — label every
wall under-load):

- Serial suite (the measurement prefix: PATH contract + `TART_*` seat scrub,
  exactly the I104 frozen form): **1654 runs / 11947 assertions / 0F / 0E /
  exactly 5S, ec=0, wall 252 s**. The 1654 = I104's delivered 1650+4; the
  assertion count varies run-to-run (11942–11953 across arms — the known
  timing-dependent retry assertion, I101's record; NEVER pinned, house law).
- Parallel `rake test:par` (8 workers) ×3: **44.4 s / 44.6 s / 44.2 s**;
  runs=1654 enum=1654 COVERAGE_OK every time. Run 1 read
  `PARALLEL_FAIL failures=0 errors=1`: `Tart::McpTest#
  test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins` —
  `JSON::ParserError: unexpected end of input … at line 1 column 4097` (§5).
  NOT seat-dependent (the I104 scrub is in base; the seat was scrubbed) — a
  load-class intermittent, 1/3 at this load.
- Wire at base (private-tmux prefix, §5): rig s1 ec=0,
  `BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  `NBODY=1`, `TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`
  — byte-identical to I104's frozen literals (I104 delivered zero lib change;
  re-verified, not assumed).
- Rig spot-battery at base, canonical cwd, private-tmux prefix, SHORT out
  dirs: s1 ec=0, s16 ec=0, s9 ec=0, s2 ec=0, s7 ec=0, s10 ec=0. (First
  attempt reded s16+s9 with LONG out-dir names — `tmp/t105-s16_resize_wrap`
  — a GATE-AUTHORING artifact, not the tree: the footer cwd row truncates
  BEFORE its `run-N/sandbox` segment when the out dir is long, so the tail
  escapes the `parity-run-path` class anchor — the exact I56 §7 calibration
  phenomenon, re-measured. Frozen gate bodies pin SHORT `--out` names.)

## §1 The defect, mechanism-mapped (every push site enumerated)

tart's transcript is MATERIALIZED rows: the enqueue family wraps/pre-composes
at the CURRENT viewport width at push time and the drain (`flush_scrollback`)
concatenates final Lines. Only blocks registered with a BUILDER can re-wrap,
and only the I56 `resize_live` header is swept. Verified at base
(`lib/tart/render/transcript.rb`, `lib/tart/render/chat.rb`):

| Push site | Wrap time | Raw content retained? | Re-wraps on winch today |
|---|---|---|---|
| `enqueue_scrollback(text, fg:)` (:135) | `Text.wrap(text, viewport_width)` at enqueue | NO | no |
| `enqueue_message(content, reasoning:)` (:150) | `reasoning_lines`/`markdown_lines` at enqueue | NO | no |
| `enqueue_user_submission` → skill panel (:180) | builder (reads `viewport_width` fresh) | YES | no (not live) |
| `enqueue_user_submission` → `enqueue_user_echo` (:583) | `Text.wrap` at enqueue, plain region | NO | no |
| `enqueue_user_bash_block` (:203) | builder, fresh width | YES | no (not live) |
| `enqueue_tool_block` builder arm (:220) | builder, fresh width | YES | no (not live) |
| `enqueue_tool_block` generic arm (:227) | `generic_panel_rows(…, viewport_width)` at enqueue | NO | no |
| `enqueue_pending_tool_block` (:250) | constant builder, fresh width | YES | no (not live) |
| `enqueue_compaction_panel` (:305) | builder, fresh width | YES | no (not live) |
| `enqueue_custom_block` (:321) | rows at enqueue, plain region | NO | no |
| `enqueue_status` (:396) / `flush_status` (:552) | `Text.wrap` at flush | rows only (the text lives in the pair) | no |
| `enqueue_region(lines)` (:127; chat.rb:681/:1574) | caller's rows | caller's | no |
| `enqueue_motd_header` (chat.rb:949) | builder, fresh width + latch | YES | **YES** (the I56 half) |
| `enqueue_motd_sections` (chat.rb:970) | `Section.collapsed_rows/expanded_rows` pre-built at BOOT width (motd.rb:265-291) | lists at the caller; ROWS in the struct | no |

The builder closures that DO read width fresh (`viewport_width` →
`@width_reader` → `Chat#viewport_width` → the latch during the resize arm)
already wrap correctly the moment they are re-invoked — the mechanism gap for
those families is ONLY the sweep's `resize_live` gate (transcript.rb:435-455
skips them). The plain-region families discard the raw text at push; those
need the builder discipline extended (the port's core work).

Already correct, OUT of scope: the live streaming region (markdown/reasoning
under the editor — the I58 live-region cache invalidates on width change,
chat.rb:1929-1950, re-composed per frame at the current width), the pending
dock, the subagent box, the editor/composer seam (I56's latch mechanism —
`handle_resize` latches `[event.width, event.height]`, `viewport_width`/
`screen_height` prefer the latch, `render_frame` clears it after
`build_widget`; chat.rb:601-614/:1017-1021/:1620-1628/:553-560).

The ctrl+o registry (`@expandable_blocks`: `{start:, size:, builder:,
resize_live:}`) already carries the in-place splice arithmetic with the row
DELTA (`set_tool_output_expanded` :410-433; `rebuild_live_expandables`
:435-459 — same walk, no flip) — the sweep mechanics to generalize.

## §2 The pi parity framing (render-from-source; the oracle is the pinned clone)

pi's scrollback is COMPONENTS OVER RAW CONTENT: `addMessageToChat` constructs
components from the raw message (assistant-message.ts:95-130 reads
`message.content` — text/thinking runs — into `Markdown`/`Spacer` children),
and every component renders WIDTH-DRIVEN per frame — `Markdown.render(width)`
(markdown.ts:281), `Text.render` wraps at `contentWidth` and caches per width
(text.ts:60-90, `cachedWidth`). SIGWINCH: `terminal.start(input, () =>
this.requestRender())` (tui.ts:916-921; terminal.ts:195-209 registers
stdout "resize") — one re-render, the whole tree re-composes at the new width
from raw sources. So pi re-wraps EVERYTHING on resize; there is no
boot-width residue anywhere. Full re-wrap on SIGWINCH is BRIEF §8 parity.

The port's realization under the plan's constraint (materialized rows stay;
no per-frame re-render architecture change): ONE sweep at the latched dims on
the resize event — every scrollback item re-derived from its stored raw
inputs at the new width, spliced in place through the existing registry
arithmetic. The live-oracle proof is the s19 instrument (§4).

## §3 The I56 half-state and the declared supersessions

I56 froze (its Grounds §6): "Whole-transcript re-wrap on resize: PARKED (the
entry's recorded divergence). The resource sections also stay boot-frozen."
Its AC4 pinned the half-state as a PROPERTY ("non-live expandables (a tool
block) do NOT rebuild on resize") and `push_expandable(resize_live: false)`
as the default signature. THIS entry supersedes exactly those two frozen
letters — the plan's ENTRY 4 objective ("extend the builder discipline to all
push sites") is the owner's ruling that the parked divergence closes now.
Itemized supersessions (the AC declares each; nothing else in I56 moves):

- S1 `resize_live:` parameter on `push_expandable`/`MarkedRegion` RETIRES
  (every block sweeps; the flag is dead weight). `enqueue_motd_header`'s
  `resize_live: true` call-site kwarg goes with it.
- S2 `rebuild_live_expandables` is REPLACED by the full sweep (the
  registration grows an expands distinction instead — ctrl+o still touches
  only expanding blocks; the winch sweep touches all).
- S3 the I56 transcript pins that pinned the half-state (the names
  `…replaces_the_live_block_and_shifts_later_rows` and
  `…defaults_false_and_no_ops_without_live_blocks` — each defined TWICE in
  transcript_test.rb, two class contexts, 4 runs) are SUPERSEDED by the new
  sweep pins (declared edits, count-net declared in AC6).

Everything else I56 froze stays: the compose latch semantics (one-frame,
`render_frame` clears after `build_widget`), the editor reflow WITHOUT
editor.rb changes, the art ladder law (re-pick at boot//new/resize; stable
across a ctrl+o flip), the pi-family wrap bytes, the s16 scenario and its
width-80 calibration.

## §4 The instrument: the `resize_after` knob + s19 (pre-calibrated live)

The existing `resize:` knob fires AFTER the boot settle and BEFORE the
prompt — content enqueued after it is already at the new width, so it can
never see this defect. The owner complaint is content enqueued BEFORE the
resize. New scenario knob `resize_after: [w, h]` (same parse/validation
shape as `resize:`; absent by default — the no-knob path byte-frozen):
applied in `run_app` AFTER the reply settle and BEFORE the post-settle keys
(runner.rb:222-246 region) — `tmux resize-window` + `settle("resize_after")`.

Scenario `s19_transcript_resize` (NEW file, the lane delivers it): prompt 99
chars, reply 96 chars — BOTH fit 120's content width (118) as single rows
and wrap at 80's (78); `resize_after: [80, 40]`. Width 80 carries I56 §7's
calibration verbatim (the staged footer path fits 80 cols; the
`parity-run-path`/`footer-provider-prefix` classes stay anchored — WITH THE
SHORT-OUT-DIR DISCIPLINE, §0).

Base candidate list measured LIVE this session (scratch worktree at
`438d70f` + the knob patch, private-tmux prefix, out dir `tmp/t105-s19`):
**exit 1 — exactly 8 unknown candidates**, all this entry's work —
- the echo: pi 2 rows (`…prompt is deliberately` / `long so its echo wraps`)
  vs tart 1 CLIPPED row (`…deliberately lo` — clipped mid-word at 80) + 1
  alignment row;
- the reply: pi 2 rows (`…deliberately long enough` / `to wrap here.`) vs
  tart 1 clipped row (`…long enough to`) + 2 alignment rows;
plus 4 sanctioned (`parity-run-path` ×2, `footer-provider-prefix` ×2 — the
standard footer classes). Post-fix expectation: exit 0, zero candidates, both
captures carrying the wrapped continuations (`long so its echo wraps`,
`to wrap here.`). The prototype patch (knob + scenario) lives in this
session's scratch worktree `/tmp/t105-wt` — the lane re-derives it at the
real tree (the patch shape is Specification §e).

## §5 Standing laws carried (binding on this spec's gates)

- **Gate economy (I104, owner law):** parallel-first suite measurement (the
  promoted I84 runner) with serial `rake test` canonical wherever a golden
  pins it — THIS suite pins the goldens, so the gate measures BOTH arms with
  equivalence literals and declared budgets (serial ≤450 s / parallel ≤150 s;
  measured 252 s / 44.2-44.6 s at base under load). The absent arm MAY ride
  the lever-(b) cache idiom (key = base sha + porcelain digest + salt;
  per-tree default, `T105_CACHE` opt-in, never delivered, never
  cross-iteration, HIT/MISS printed; the porcelain digest EXEMPTS its own
  scratch — `grep -vE '^\?\? t[0-9]'`, the I104 empty-dir lesson).
- **Seat independence (I104):** every suite-bearing gate runs under the
  measurement prefix (PATH contract + `TART_*` scrub exempting
  TART_TEST_JOBS/TART_E2E_SPACE). No retry law for the dead classes.
- **NEW load class this session (belt, not fix — root cause recorded):**
  `Tart::McpTest#test_child_env_stdio_child_gets_the_scrubbed_base_and_config_wins`
  intermittently errors under 8-way load: the I103 `await` condition returns
  on the FIRST non-empty stderr chunk while the child's env-dump JSON
  (`JSON.generate(ENV.to_h)`, >4096 bytes in a worker's fat env) splits
  across the pipe-buffer boundary — `JSON.parse` races the second chunk
  (column 4097 = the 4096-byte boundary). Measured 1/3 cold at load 3.3;
  green ×2 after. The suite gates carry a one-known-retry belt for EXACTLY
  this class (retry on a fresh shuffle ONLY when every failure is exactly
  that test + `JSON::ParserError`; anything else fatal). The root cure (the
  await condition must await the COMPLETE document, not first bytes) is a
  one-line test fix in `test/mcp_test.rb` — OUT of this entry's touch set
  (render scope); recorded owner-routed in the digest (the I102→I103 D9
  flow: discovered in one entry, root-fixed by its owner-routed successor).
- **Rig-bearing gates:** the `TMUX_TMPDIR=$(mktemp -d /tmp/t105tm.XXXXXX)`
  private-server prefix + `tmux -S "$TM/default" kill-server` after (I104
  D9; the standing server's global env leaks `[Extensions]` MOTD tiers into
  rig panes) + SHORT `--out` names (§0) + the cwd-normalization discipline.
- **The s9 lane-worktree layout artifact** (standing, I36/I46/I51): judged by
  the canonical-path re-prove, never a gate amendment.
- Carried mechanics: /bin/sh no `set -e`; sentinel echo + stdout_match;
  two-arm `<ID>_OK arm=absent|delivered` where the arms differ; NO `case`
  inside `$( )`; mktemp-only scratch (`/tmp/t105*`; repo-cwd `t105cache*`
  under the standing `^t[0-9]` exemption); 64-char shas diff-checked never
  retyped; lane scope globs SUFFIX-TOLERANT; never pin assertion counts;
  long gates declare `timeout:`; NEVER `-W0`; multi-file legs need
  `-rrake/rake_test_loader`; builders never commit.

## §6 Deviations / reductions (itemized)

- The two chat.rb `enqueue_region` error sites diverge in wrap discipline
  today: :681 pre-wraps through `Panel.padded_fg_rows(…, viewport_width …)`,
  :1574 (`error_line`) pushes ONE unwrapped `TUI.line("Error: …")`. The
  sweep makes BOTH width-derived; :1574's family may adopt the :681 wrapped
  shape ONLY IF its fixed-width bytes provably never move (the golden/no-CLIP
  law); otherwise it registers an identity builder (rows re-derive
  byte-identically at any width — the port's own unwrapped presentation,
  declared). Either way it is rebuildable; the choice is the builder's with
  the proof in the report.
- Grow-direction and viewport-clamp coverage is UNIT-level (a rig grow leg
  costs a second scenario for a property the units pin exactly); the rig
  instrument stays ONE scenario (s19) — gate economy.
- The reasoning-only message, the edit-tool block, and the resource-section
  EXPANDED bodies are swept like everything else but their rig coverage
  rides s7/s9/s17 (existing scenarios at fixed width — the no-regression
  net), not new scenarios.

## §7 Open questions (for the judge)

- OQ-1: ratify the S1-S3 I56 supersessions (the `resize_live` retirement,
  the sweep-for-flag replacement, the two-pin supersession) — the plan's
  ENTRY 4 letter is the ruling; the judge confirms the frozen-letter
  accounting is exact.
- OQ-2: ratify the §5 McpTest belt (bounded exact-class retry) + the
  owner-routing of its root cure (out of this touch set).
- OQ-3: ratify the §6 :1574 disposition rule (wrapped-if-provably-identical,
  else identity-declared).
- OQ-4: ratify the purity law (Specification §c) as the standing rebuild
  discipline: builders close over boot-gathered inputs; rebuilds never
  re-discover (no filesystem re-stats, no settings re-reads).

## Specification

# I105 specification — resize-reweave

**Objective.** Close the owner's live-run complaint and the I56-parked half-state:
after a SIGWINCH, EVERY scrollback item re-wraps at the latched dims — one full
sweep per winch, never per frame. Every push site becomes width-rebuildable
(the builder discipline extended transcript-wide); fixed-width behavior is
byte-identical (resize never fires at constant width — the no-regression
proof). The materialized-rows architecture stands (the plan's constraint); the
sweep is the port's realization of pi's render-from-source parity (Grounds §2).

**Ground truth (verified this session — re-verify per Tool guidance, never
trust this file's copies alone).** The push-site table and cites: Grounds §1.
The I56 mechanics (latch, `rebuild_live_expandables` arithmetic, the ladder):
chat.rb:545-614/:949-967/:1017-1021/:1622-1628, transcript.rb:410-459/:877-881.
The live-oracle candidate list for s19: Grounds §4. pi's render-from-source:
tui.ts:916-921, terminal.ts:195-209, text.ts:60-90, markdown.ts:281,
assistant-message.ts:95-130.

## a. The region registry generalization — `lib/tart/render/transcript.rb`

The ctrl+o registry becomes the registry of EVERY scrollback item:

- Every push site ends as a BUILDER-CARRYING region (`MarkedRegion` shape:
  rows + builder). The registration hash gains the expands distinction:
  `{start:, size:, builder:, expands:}` — `expands:` true only for the
  ctrl+o-participating blocks (today's `push_expandable` callers: the MOTD
  header + sections, skill panels, bash blocks, the tool-block builder arm,
  the compaction panel). Plain families (messages, echoes, scrollback lines,
  custom blocks, generic tool blocks, status rows, spacer regions) register
  with `expands: false` — their builders ignore the toggle state.
- `flush_scrollback` (:369-394) registers EVERY drained item (not just
  expandables); raw-array pushes (the `enqueue_region` legacy callers, the
  tests' direct pushes) register an IDENTITY builder (`->(_expanded) { rows }`).
  `push_expandable` DROPS the `resize_live:` parameter (Grounds S1) — every
  block sweeps; `enqueue_motd_header`'s call-site kwarg goes with it.
- `set_tool_output_expanded` (:410-433) walks ONLY `expands:` entries (the
  byte-restore and delta arithmetic unchanged — non-expanding entries never
  change size on a flip, so the delta math is untouched).
- `rebuild_live_expandables` (:435-459) is REPLACED by the winch sweep
  (Grounds S2), e.g. `rebuild_scrollback`: the same ascending-start walk
  carrying the row DELTA, re-invoking EVERY registered builder at the CURRENT
  toggle state, under the resize latch (the builders' `viewport_width` reads
  resolve to the latched width through the existing seam — no width plumbing
  changes). Returns whether anything rebuilt. The status pair re-wraps with
  the sweep (below) and `@status_pair` re-points at the rebuilt rows (the
  replace-in-place identity check must keep working).

## b. The per-site builders (every family, raw inputs named)

Each family's rows become a pure function of (raw inputs, width, toggle
state), closed over at push time. ENQUEUE-TIME DECISIONS ARE CAPTURED, never
re-derived: the `@chat_started` leading-blank choices, the has_reasoning/
has_content arithmetic, the pending-vs-final dispatch shape.

- `enqueue_scrollback(text, fg:)` — builder over `(text, fg)`:
  `Text.wrap(text, width)` → fg rows. The `@chat_started` arming stays an
  enqueue-time side effect.
- `enqueue_message(content, reasoning:)` — builder over `(content,
  reasoning)`: the leading blank, `reasoning_lines`, the between blank,
  `markdown_lines` — the whole region recomposed per width.
- `enqueue_user_echo(text)` — builder over `(text, captured leading blank)`;
  the panel bg rows re-pad to the new width (`panel_tail` to width).
- `enqueue_custom_block(custom_type, content)` — builder over `(custom_type,
  content)` through `markdown_lines`/`Panel` at the invoked width.
- `enqueue_tool_block` generic arm — builder over `(name, result)` through
  `generic_panel_rows` at the invoked width (the `bg:` default derivation
  stays enqueue-time — it is result-derived, not width-derived).
- `enqueue_status`/`flush_status` — the pair's TEXT is retained; the sweep
  rebuilds its rows at the new width (the replace-or-append semantics
  unchanged; the rebuilt pair becomes the new `@status_pair`).
- The tool-block/bash/skill/compaction/header families ALREADY close over
  raw inputs and read width fresh — they need ONLY the sweep (no builder
  changes; verify by the pins, don't rewrite).
- `enqueue_region` stays rows-tolerant (identity registration); the two
  chat.rb sites route per Grounds §6: :681 becomes the width-derived builder
  (`padded_fg_rows` at the invoked width); :1574 (`error_line`) either adopts
  the wrapped :681 shape (ONLY if fixed-width bytes provably never move) or
  registers identity — declared either way (OQ-3).

## c. The purity law (standing rebuild discipline — OQ-4)

Rebuilds NEVER RE-DISCOVER: builders close over boot-gathered raw inputs; a
sweep performs zero filesystem re-stats, settings re-reads, ladder re-picks
(outside the header's own regime law), or discovery walks. Concretely:

- `enqueue_motd_sections` (chat.rb:970) closes over the BOOT-GATHERED,
  ALREADY-FILTERED inputs (the context list post `File.file?`, the loaded
  Skill/prompt structs, the extension names, the roots) and re-derives rows
  at the invoked width. `Motd.sections`' internal `File.file?` filter
  (motd.rb:268) is HOISTED to the caller (motd.rb may grow a pre-filtered
  form; the public `sections` shape may keep filtering for its direct
  callers — the pin proves no re-stat: a context file DELETED after boot
  still renders its row after a resize).
- The header's art regime is untouched: `@logo_lines` re-picked ONLY by the
  ladder law (boot//new/resize-rebuild — I56 AC3), stable across flips.
- The ladder, identity, and theme reads inside builders are enqueue-captured
  or width-pure; nothing reads mutable surface state that a rebuild could
  race.

## d. The resize arm — `lib/tart/render/chat.rb`

`handle_resize` (:601-614) generalizes (the latch mechanism is UNTOUCHED —
I56's frozen seam):

1. latch `[event.width, event.height]` (unchanged);
2. DRAIN the scrollback queue under the mutex (queued items materialize,
   register, and join the sweep — an item enqueued at the old width but
   unflushed at the winch lands at the NEW width);
3. re-pick the header art at the latched width when a header is enqueued
   (unchanged — the I56 law);
4. THE SWEEP: `rebuild_scrollback` (every registration, at the latched dims);
   the viewport offset clamps on shrink (`Viewport#window`'s existing
   `clamp(0, max_offset)` — verify by pin, no viewport.rb change expected);
5. `@kernel.request_draw` (unchanged: one draw per winch; the sweep never
   runs per frame — builders are invoked only at push, drain-materialize,
   toggle, and winch).

The `@header_enqueued` guard now gates ONLY the art re-pick; the sweep runs
whenever any registration exists (the /resume screens re-wrap too). One
resize event = one sweep (repeated events sweep repeatedly — per winch, never
per frame; a resize at CONSTANT dims still sweeps, byte-identically — the
purity law makes it a no-op by construction).

## e. The instrument — `gems/tui-split-rig`

- Scenario knob `resize_after: [w, h]` (`scenario.rb`: parse exactly the
  `resize:` shape — positive-integer pair or a loud scenario Error; absent by
  default; `runner.rb`: apply AFTER the reply settle, BEFORE the post-settle
  keys — `tmux resize-window` + `settle("resize_after")`; the no-knob path
  byte-frozen).
- Scenario `s19_transcript_resize.yml` (NEW): name, prompt "please answer
  with the fixed sentence then stop; this prompt is deliberately long so its
  echo wraps" (99), expected_requests 1, `resize_after: [80, 40]`, the reply
  "The mock reply is fixed and short for the spike but deliberately long
  enough to wrap here." (96) — the Grounds §4 calibration verbatim.
- `scenario_test.rb`: the knob's parse/validation/default pins.

## f. Unit pins (name-filtered; the AC freezes the exact enumeration)

`test/render/transcript_test.rb` (mutable width seam in the harness — the
`width_reader` closure over a local, flipped between flush and sweep):

1. `test_resize_sweep_rewraps_every_scrollback_family` — one region per
   family (message+reasoning, plain scrollback, user echo, skill panel, bash
   block, tool-block builder family, generic tool block, compaction panel,
   custom block, status row) at width 40, sweep at 20: EVERY family's rows
   re-wrap (row content widths ≤ 20, word breaks land, nothing clipped), the
   row set consistent (no lost/blank-alignment residue).
2. `test_resize_sweep_covers_queued_unflushed_items` — an enqueued-but-
   unflushed item at the winch lands at the NEW width after the drain.
3. `test_resize_sweep_carries_the_delta_to_later_blocks_and_the_ctrl_o_walk`
   — a block above grows/shrinks on the sweep: later starts shift by the
   delta; a subsequent ctrl+o walk (both directions) rebuilds EVERY
   expanding block at the CURRENT width correctly (start/size arithmetic
   under delta — supersedes the I56 live-block pin, Grounds S3).
4. `test_resize_sweep_is_byte_identical_at_constant_width` — sweep at the
   SAME width: rows byte-identical (the purity law's no-op proof; supersedes
   the I56 no-live-blocks pin).
5. `test_rebuilds_once_per_winch_never_per_frame` — a counting builder: N
   resize events → exactly N rebuild invocations; renders at constant width
   invoke nothing; the drain-materialize does not double-count.
6. `test_grow_rewrap_merges_rows` — 40→80: previously-split rows re-merge.

`test/chat_test.rb` (the I56 synthetic-event harness):

7. `test_sigwinch_reweaves_the_whole_transcript_content` — the owner
   complaint end-to-end: boot 120, a completed assistant message (markdown +
   reasoning), a user echo, a settled tool block at 120; resize to 50; every
   content row re-wraps at 50 (≤ 50 cells, breaks land); the second frame
   keeps the rebuilt rows.
8. `test_resource_sections_survive_resize_without_rediscovery` — a staged
   context/skill file DELETED after boot: the section rows re-wrap on
   resize and the deleted source's row set is unchanged (no re-discovery).
9. `test_viewport_offset_clamps_on_shrink` — scrolled-up (detached) offset,
   shrink height/width: the rendered window clamps to the new max offset,
   rows valid, follow semantics intact.
10. `test_status_row_rewraps_on_resize` — the tail status pair re-wraps at
    the new width and the NEXT status still replaces it in place.

`gems/tui-split-rig/test/scenario_test.rb`:

11. `test_resize_after_knob` — accepts `[80, 40]`; rejects non-pair/
    non-positive; absent by default.

## g. Boundaries

**May touch:** `lib/tart/render/transcript.rb`,
`lib/tart/render/chat.rb`, `lib/tart/render/motd.rb` (the §c filter hoist +
any Section re-derivation shape), `test/render/transcript_test.rb`,
`test/chat_test.rb`, `test/render/motd_test.rb` (the sections shape pins),
`gems/tui-split-rig/lib/tui_split_rig/runner.rb`,
`gems/tui-split-rig/lib/tui_split_rig/scenario.rb`,
`gems/tui-split-rig/scenarios/s19_transcript_resize.yml` (NEW),
`gems/tui-split-rig/test/scenario_test.rb`.

**Must NOT touch:** `lib/tart/render/editor.rb` (the I56 frozen seam — the
latch supplies the width), `lib/tart/render/{text,panel,markdown,bash_block,
file_blocks,tool_block,edit_block,user_bash,selection,viewport}.rb`,
`lib/tart/tui.rb`, `lib/tart/agent/**`, `lib/tart/{models,settings,identity,
herdr,commands,skills,prompts,session,print}.rb`, `bin/tart`,
`gems/tui-split-rig/registry.yml` (no new classes without an owner ruling),
every existing scenario YAML (s1–s18 byte-untouched), goldens
(`test/fixtures/**`, `test/golden_parity_test.rb`), the wire/session
surfaces. A viewport-clamp CODE change is a PHASE 0 finding (the property is
expected to hold at base — pin proves it). No per-frame re-render
architecture change; no new deps; no refactors beyond the task. If the
`expands:` distinction or the drain-first ordering forces a seam this spec
mis-shapes, PHASE 0 with file:line — never a silent redesign.

**Effort call.** high — the drain/registry restructure touches every
transcript family at once, the purity law must hold across all of them, and
the fixed-width no-regression bar is byte-level (goldens + 1654 runs + the
rig battery); unattended default.

## h. Verification tooling (exact, pre-verified this session at base)

The measurement prefix (every suite leg — the I104 frozen form): `P=$(printf
'%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
`U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
'^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`, then
`env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
bundle exec rake test` (serial, measured 252 s) / `… rake test:par`
(parallel, 44.2-44.6 s). NEVER `-W0`. Rig legs: the private-tmux prefix
(`TMUX_TMPDIR=$(mktemp -d /tmp/t105tm.XXXXXX)` + `tmux -S "$TM/default"
kill-server` after) + SHORT `--out` names (the §0 calibration lesson). The
s19 baseline at base: exit 1, the 8-candidate work list (Grounds §4). Gate
bodies are pre-verified cold BEFORE rehearse (the I95/I96 law) via the
extractor (`/tmp/t105-gates/extract.py`, the I102–I104 shape; YAML-parse the
fence with `ruby -ryaml` — the system python3 has no yaml module).

**Output format.** Raw evidence only: STATUS line; per-verification command
+ exit code (serial + parallel suite legs with the equivalence literals,
each new pin standalone, s19 base-run candidate list + final, the parity
sweep, wire/session digests); the family table's before/after rows at the
pinned widths (40→20, 120→50, 40→80); the once-per-winch counter transcript;
files changed with line counts; any PHASE 0 disagreements with file:line
citations.

## Lane plan

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/render/transcript.rb
    - lib/tart/render/chat.rb
    - lib/tart/render/motd.rb
    - test/render/transcript_test.rb
    - test/render/motd_test.rb
    - test/chat_test.rb
    - gems/tui-split-rig/lib/tui_split_rig/runner.rb
    - gems/tui-split-rig/lib/tui_split_rig/scenario.rb
    - gems/tui-split-rig/scenarios/s19_transcript_resize.yml
    - gems/tui-split-rig/test/scenario_test.rb
```

## Acceptance Criteria

# I105 resize-reweave — Acceptance Criteria

**AC1 — every scrollback family re-wraps at the latched dims.** One resize
event at width W₂ ≠ boot width W₁ re-derives EVERY scrollback family's rows at
W₂ through the stored builders — messages + reasoning, plain scrollback lines,
user echoes, skill panels, bash blocks, tool blocks (builder AND generic
arms), the compaction panel, custom blocks, the status pair, the MOTD header
+ resource sections: no row's content exceeds W₂ cells, word breaks land at
the new width, nothing clipped (the §4 base capture's `…deliberately lo`
mid-word clip class is dead). GROW re-wraps too (rows re-merge). Unit-pinned
per family (pin 1: all families at 40→20; pin 6: 40→80) and end-to-end at
the Chat harness (pin 7: 120→50). The builders close over raw inputs captured
at push; enqueue-time decisions (leading blanks, dispatch shapes, bg
derivations) are captured, never re-derived.

**AC2 — once per winch, never per frame; byte-identity at constant width.**
The sweep runs exactly once per resize event (N events → N rebuild
invocations — pin 5); renders at constant width invoke no builders (the
materialized-rows architecture stands). A sweep at UNCHANGED width reproduces
byte-identical rows (pin 4 — the purity law: builders are pure functions of
(raw inputs, width, toggle state); this is the fixed-width no-regression
proof's mechanism half). Fixed-width behavior is byte-identical: the goldens,
the full suite's existing pins, and the rig battery are untouched evidence
(AC6).

**AC3 — the registry arithmetic under delta.** The sweep carries the row
DELTA to every later registration (starts shift; sizes update); a subsequent
ctrl+o walk — BOTH directions — rebuilds every EXPANDING block at the CURRENT
width with correct start/size, and non-expanding entries never rebuild on a
flip (pin 3). Items queued-but-unflushed at the winch land at the NEW width
after the drain (pin 2). The viewport offset clamps on shrink (pin 9 —
expected to hold at base; a code change there is a PHASE 0 finding). The
status pair re-wraps and the next status still replaces it in place (pin 10).

**AC4 — the purity law (no re-discovery).** A sweep performs zero filesystem
re-stats, settings re-reads, or discovery walks: a context/skill source file
DELETED after boot leaves the section rows unchanged through a resize (pin 8;
the `File.file?` filter hoisted boot-side per Specification §c). The art
regime law (re-pick at boot//new/resize only; stable across flips) is
untouched — the I56 pins stay green unedited.

**AC5 — the instrument.** The `resize_after: [w, h]` knob is load-validated
(accepts a positive-integer pair, rejects everything else loudly, absent by
default — the no-knob path byte-frozen; pin 11). `s19_transcript_resize`
exits 0 cold from the delivered tree — the base 8-candidate work list
(Grounds §4) reduced to ZERO — and the tart capture carries the rewrapped
continuations (`long so its echo wraps`, `to wrap here.`). No new registry
classes. The declared I56 supersessions land exactly (Grounds S1-S3: the
`resize_live:` parameter retired, the sweep replacing `rebuild_live_
expandables`, the two I56 half-state pins superseded by pins 3-4).

**AC6 — no-regression quality, measured.** Suite membership 1655 → **1662**
exactly (+11 new pins: pins 1-6 in transcript_test, 7-10 in chat_test, 11 in
scenario_test; −4 superseded I56 runs — the two half-state pin names, each
defined in two class contexts — the gate self-derives `want = 1655 + new −
(4 − remaining)` from the tree; 1655 = the parked 1654 + the I107 landing's
+1), 0F/0E/exactly 5S PARALLEL-ONLY (`rake test:par` — the owner law
2026-11-22 retires serial verification everywhere; budget ≤150 s — measured
93.8 s cold under load at the unpark base `c50b32d`), under the measurement
prefix. The parked McpTest JSON-truncation belt is RETIRED at this base
(I107's D7 fix rode PR #28 — test/mcp_test.rb now awaits the full
newline-terminated document; the class is root-cured; no retry belt).
Wire digests byte-exact both arms (`BODY=25b2d9e9…c1ced`,
`TOOLS=af3bf2d7…49a15`, params `d4cc39c6…7b30`, `SESSION_GOLDEN_OK` — the
I104 literals re-verified at base). The parity sweep green both arms (s16,
s9, s2, s7, s10 — resize-adjacent + the swept families, private-tmux prefix,
short out dirs; the s9 lane-worktree artifact judges by canonical-path
re-prove). Goldens byte-untouched; every existing scenario YAML byte-untouched;
the diff exactly the 10-path touch set (the frozen-neighbor sha table holds).
Builders never commit.

```gates
---
# I105 gate battery — 6 gates, era prefix t105 (mktemp scratch /tmp/t105*;
# repo-cwd scratch t105cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's measurements
# at repos/tart @ 438d70f (project/schema-seam-parity, porcelain = t104cache/
# only; all walls UNDER LOAD, load average 3.2-3.5). THE MEASUREMENT PREFIX
# (the I102 PATH contract + the I104 TART_* seat scrub): every suite leg runs
# env -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color COLORTERM=truecolor with
# the ambient TART_* namespace scrubbed EXCEPT TART_TEST_JOBS/TART_E2E_SPACE.
# NEVER -W0; multi-file legs need -rrake/rake_test_loader; /bin/sh no set -e;
# sentinel echo + stdout_match; NO case inside $( ); shas diff-checked never
# re-typed; heredoc bodies at cmd-indent; NEVER nohup. RIG LEGS: the
# private-tmux prefix (TMUX_TMPDIR mktemp + kill-server after) + SHORT --out
# names (the footer-cwd truncation calibration, Grounds §0). The lever-(b)
# cache idiom (I104 frozen law) rides the absent arm only; delivered arms
# always cold; never cross-iteration.
# UNPARK AMENDMENT 2026-11-22 (base c50b32d on main = project/test-infra-
# trilogy, post-PR-#28; the I95 cold-law re-rehearsal read suite-par + scope
# RED-as-frozen — stamp build/rehearse/I105-resize-reweave-20261122T064213.
# 051009.md): suite-par is PARALLEL-ONLY (owner law 2026-11-22: serial
# retired; the membership base literal 1654->1655; the McpTest belt dead —
# its class root-cured in base) and scope re-pins the two I107-moved
# neighbor shas (user_bash.rb, tui.rb); every other byte identical to the
# parked freeze 82dc1d2.
- id: suite-par
  ac: AC6
  cwd: repos/tart
  timeout: 1200
  cmd: |-
    # PARALLEL-ONLY (the unpark amendment at base c50b32d, 2026-11-22: the
    # owner law retires serial verification everywhere — CI and every spec
    # freeze the `rake test:par` arm alone; the serial leg + the McpTest
    # chunk-race belt it carried are dead letters at this base — I107's D7
    # fix rode PR #28). The membership self-derivation (want = 1655 + new
    # pins - superseded I56 pins; 1655 = the parked 1654 + the I107
    # landing's +1, re-measured at c50b32d: PARALLEL_OK runs=1655
    # failures=0 errors=0 skips=5 wall=93.8s cold under load) + the
    # declared budget (parallel <=150 s). Assertion counts vary under load
    # — NEVER pinned. NO retry belt: any red is fatal (a NEW load class is
    # itemize-and-defend, never silently retried).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    new=$(grep -hoE 'def test_(resize_sweep_rewraps_every_scrollback_family|resize_sweep_covers_queued_unflushed_items|resize_sweep_carries_the_delta_to_later_blocks_and_the_ctrl_o_walk|resize_sweep_is_byte_identical_at_constant_width|rebuilds_once_per_winch_never_per_frame|grow_rewrap_merges_rows|sigwinch_reweaves_the_whole_transcript_content|resource_sections_survive_resize_without_rediscovery|viewport_offset_clamps_on_shrink|status_row_rewraps_on_resize|resize_after_knob)' test/render/transcript_test.rb test/chat_test.rb gems/tui-split-rig/test/scenario_test.rb | wc -l | tr -d ' ')
    # The two superseded I56 pin names are each defined TWICE in the file
    # (two class contexts) = 4 base runs; sup = however many remain in the
    # tree under test (4 at base, 0 delivered): want = 1655 + new - (4-sup).
    sup=$(grep -c 'def test_rebuild_live_expandables' test/render/transcript_test.rb)
    want=$((1655 + new - 4 + sup))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new superseded=$sup want=$want"
    # The lever-(b) cache idiom (I104 frozen law) rides the absent arm only;
    # delivered arms always cold; never cross-iteration.
    ck_dir=${T105_CACHE:-$PWD/t105cache}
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t105-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t105-sp-par.log)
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
- id: resize-units
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The 11 declared new pins, name-filtered standalone (the I55 gate
    # discipline; the filter is grep-verified EMPTY at base — every token
    # absent from the three files at 438d70f). Absent arm: 0 runs — the
    # declared RED (the pins are this lane's deliverable). Delivered: EXACTLY
    # 11 runs, 0F/0E/0S.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest -rrake/rake_test_loader test/render/transcript_test.rb test/chat_test.rb gems/tui-split-rig/test/scenario_test.rb -n "/reweave|resize_sweep|once_per_winch|grow_rewrap|clamps_on_shrink|status_row_rewraps|without_rediscovery|resize_after_knob/" 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    runs=$(printf '%s\n' "$out" | grep -oE '^([0-9]+) runs?' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runs" ] || runs=0
    [ "$runs" -eq 11 ] || { echo "FAIL resize-units: want exactly 11 pin runs, got $runs"; exit 1; }
    [ "$ec" -eq 0 ] || { echo "FAIL resize-units: pins red (ec=$ec)"; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL resize-units: F/E/S drift"; exit 1; }
    echo "RESIZE_UNITS_OK runs=$runs"
  expect:
    exit_code: 0
    stdout_match: RESIZE_UNITS_OK
- id: s19-rig
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # The post-turn SIGWINCH instrument: exit 0 cold + the rewrapped
    # continuations present in the TART capture (the base 8-candidate work
    # list reduced to zero — the s16 gate form). Private-tmux prefix (the
    # I104 D9 law); SHORT out dir (the footer-cwd truncation calibration).
    # Absent arm: the scenario file is the lane's deliverable — the rig
    # errors loudly; the declared RED.
    if [ ! -f gems/tui-split-rig/scenarios/s19_transcript_resize.yml ]; then
      echo "FAIL s19-rig: scenario file absent (declared-new — the delivered arm owns it)"
      exit 1
    fi
    TM=$(mktemp -d /tmp/t105tm.XXXXXX)
    rm -rf tmp/t105-s19
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t105-s19 >/tmp/t105-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t105-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t105-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t105-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t105-s19
    echo "S19_RIG_OK ec=0 continuations=present"
  expect:
    exit_code: 0
    stdout_match: S19_RIG_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # The carried I102/I103/I104 wire + session literals (display-side
    # iteration; the wire must not move). Re-verified byte-exact at base
    # 438d70f this session. Private-tmux prefix (the I104 D9 law).
    TM=$(mktemp -d /tmp/t105tm.XXXXXX)
    rm -rf tmp/t105-wire
    env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t105-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t105-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t105-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t105-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t105sg.XXXXXX)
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
    # The fixed-width no-regression net over the swept families + the
    # resize-adjacent scenarios (the gate-economy cut: s16 the I56 resize
    # path, s9 the sections display, s2 tool blocks, s7 the compaction
    # panel, s10 the editor wrap; all green at base this session). Private-
    # tmux prefix + SHORT out dirs (the standing laws). The s9 lane-worktree
    # layout artifact judges by canonical-path re-prove, never here.
    ok=1
    for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do
      TM=$(mktemp -d /tmp/t105tm.XXXXXX)
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t105-$short"
      env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t105-$short" >"/tmp/t105-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t105-$short.log"; }
      rm -rf "tmp/t105-$short"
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
    # t104cache/ + t105cache/). Lane arm: every porcelain path inside the
    # 10-path frozen touch set (suffix-tolerant glob, the I96 lesson). The
    # 13-file frozen-neighbor sha table byte-held at BOTH arms (the I56
    # editor seam + the render neighbors + the agent/wire surfaces).
    S=$(mktemp -d /tmp/t105sc.XXXXXX)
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
    EOF
    shasum -a 256 lib/tart/render/editor.rb lib/tart/render/text.rb lib/tart/render/panel.rb lib/tart/render/markdown.rb lib/tart/render/bash_block.rb lib/tart/render/file_blocks.rb lib/tart/render/tool_block.rb lib/tart/render/edit_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb lib/tart/tui.rb bin/tart > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*resize-reweave*)
        allow='^(lib/tart/render/(transcript|chat|motd)\.rb|test/render/(transcript|motd)_test\.rb|test/chat_test\.rb|gems/tui-split-rig/lib/tui_split_rig/(runner|scenario)\.rb|gems/tui-split-rig/scenarios/s19_transcript_resize\.yml|gems/tui-split-rig/test/scenario_test\.rb)$' ;;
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

**Judgment notes.** The rehearsal verdict vector is expected RED on
`resize-units` (0 pin runs at base — the pins are declared-new) and `s19-rig`
(the scenario file is declared-new); all other gates GREEN at base as frozen
(their bodies were pre-verified cold at `438d70f` this session, before
rehearse — the I95/I96 law). The judge's s9 leg at the lane worktree may show
the standing layout artifact — canonical-path re-prove (I36/I46/I51), never a
gate amendment. Any seat-dependent suite behavior is a PHASE 0 finding (the
I104 scrub is in base).

**Unpark amendment 2026-11-22 (base `c50b32d`).** Re-rehearsed cold per the
I95 law: the as-frozen battery read suite-par RED (its serial arm retired by
the 2026-11-22 owner law; its 1654 membership literal moved to 1655 by the
I107 landing; its McpTest belt class root-cured in base) and scope RED
(user_bash.rb + tui.rb shas moved by I107's closed set) — stamp
`build/rehearse/I105-resize-reweave-20261122T064213.051009.md`; resize-units
and s19-rig RED exactly as declared; wire-golden and parity-sweep GREEN
byte-held. Amended exactly suite-par (parallel-only, 1655, belt retired) and
scope (the two sha re-pins) + the AC6 prose clauses they freeze; everything
else byte-identical to the parked freeze `82dc1d2`; the amended battery was
re-verified cold at `c50b32d` and re-rehearsed before the `--force`
re-freeze.

## Builder Prompt

### core

# Lane `core` — iteration I105 resize-reweave (repo: tart; effort: HIGH)

You are the builder for lane `core` of architecture/I105-resize-reweave.md
(frozen at 82dc1d2). The Grounds and Acceptance Criteria sections of that
file are your co-evidence — read them from the arch file. The COMPLETE frozen
Specification is embedded below (verbatim). Everything it says is binding;
the Boundaries block is the contract for PHASE 0.

## Hazards (read first)

- **Your seat may be TART-laden.** Every suite-bearing command runs under
  the measurement prefix (the PATH contract + the TART_* scrub) — exact
  forms in Specification §h. A seat-dependent red is a PHASE 0 finding,
  never a code change.
- **The one belted load class:** `McpTest#test_child_env_stdio_child_gets_
  the_scrubbed_base_and_config_wins` intermittently errors with
  `JSON::ParserError` under 8-way load (the >4096-byte env dump splits
  across the pipe boundary and the await condition returns on the first
  chunk — I105 Grounds §5). It is NOT yours to fix (out of touch set);
  re-run once if you hit exactly that class, and record it if you do.
- **Builders never commit.** The lane worktree stays dirty; the judge's
  `git -C <worktree> log <repo-base>..` is the proof. The standing
  Gemfile.lock self-heal at first `bundle exec` is adjudicated by
  restoring base bytes — never commit it.
- **Fixed-width bytes are the no-regression bar.** At constant width
  nothing may change byte-wise: goldens, the 1654 existing runs, the rig
  scenarios. The registry restructure must be byte-neutral by
  construction (identity builders reproduce rows exactly).
- **Rig legs need the private-tmux prefix + SHORT --out names**
  (Specification §h). Long out-dir names red the footer cwd rows by
  escaping the parity-run-path anchor — measured, not theory.
- **Rebuilds never re-discover** (Specification §c — the purity law). The
  deleted-source pin is load-bearing: no File.file? re-stats inside any
  rebuild path.
- **editor.rb and the render neighbors are sha-frozen** (the scope gate's
  13-file table). If the work forces a change there, PHASE 0 with
  file:line — never a silent edit.

## Touch set (exactly; the scope gate enforces it)

May touch: lib/tart/render/{transcript,chat,motd}.rb,
test/render/{transcript,motd}_test.rb, test/chat_test.rb,
gems/tui-split-rig/lib/tui_split_rig/{runner,scenario}.rb,
gems/tui-split-rig/scenarios/s19_transcript_resize.yml (NEW),
gems/tui-split-rig/test/scenario_test.rb.

Must NOT touch: everything else — the full frozen list is in the
Specification §g Boundaries block below.

---

## The frozen Specification (verbatim, headings downshifted)

**Objective.** Close the owner's live-run complaint and the I56-parked half-state:
after a SIGWINCH, EVERY scrollback item re-wraps at the latched dims — one full
sweep per winch, never per frame. Every push site becomes width-rebuildable
(the builder discipline extended transcript-wide); fixed-width behavior is
byte-identical (resize never fires at constant width — the no-regression
proof). The materialized-rows architecture stands (the plan's constraint); the
sweep is the port's realization of pi's render-from-source parity (Grounds §2).

**Ground truth (verified this session — re-verify per Tool guidance, never
trust this file's copies alone).** The push-site table and cites: Grounds §1.
The I56 mechanics (latch, `rebuild_live_expandables` arithmetic, the ladder):
chat.rb:545-614/:949-967/:1017-1021/:1622-1628, transcript.rb:410-459/:877-881.
The live-oracle candidate list for s19: Grounds §4. pi's render-from-source:
tui.ts:916-921, terminal.ts:195-209, text.ts:60-90, markdown.ts:281,
assistant-message.ts:95-130.

### a. The region registry generalization — `lib/tart/render/transcript.rb`

The ctrl+o registry becomes the registry of EVERY scrollback item:

- Every push site ends as a BUILDER-CARRYING region (`MarkedRegion` shape:
  rows + builder). The registration hash gains the expands distinction:
  `{start:, size:, builder:, expands:}` — `expands:` true only for the
  ctrl+o-participating blocks (today's `push_expandable` callers: the MOTD
  header + sections, skill panels, bash blocks, the tool-block builder arm,
  the compaction panel). Plain families (messages, echoes, scrollback lines,
  custom blocks, generic tool blocks, status rows, spacer regions) register
  with `expands: false` — their builders ignore the toggle state.
- `flush_scrollback` (:369-394) registers EVERY drained item (not just
  expandables); raw-array pushes (the `enqueue_region` legacy callers, the
  tests' direct pushes) register an IDENTITY builder (`->(_expanded) { rows }`).
  `push_expandable` DROPS the `resize_live:` parameter (Grounds S1) — every
  block sweeps; `enqueue_motd_header`'s call-site kwarg goes with it.
- `set_tool_output_expanded` (:410-433) walks ONLY `expands:` entries (the
  byte-restore and delta arithmetic unchanged — non-expanding entries never
  change size on a flip, so the delta math is untouched).
- `rebuild_live_expandables` (:435-459) is REPLACED by the winch sweep
  (Grounds S2), e.g. `rebuild_scrollback`: the same ascending-start walk
  carrying the row DELTA, re-invoking EVERY registered builder at the CURRENT
  toggle state, under the resize latch (the builders' `viewport_width` reads
  resolve to the latched width through the existing seam — no width plumbing
  changes). Returns whether anything rebuilt. The status pair re-wraps with
  the sweep (below) and `@status_pair` re-points at the rebuilt rows (the
  replace-in-place identity check must keep working).

### b. The per-site builders (every family, raw inputs named)

Each family's rows become a pure function of (raw inputs, width, toggle
state), closed over at push time. ENQUEUE-TIME DECISIONS ARE CAPTURED, never
re-derived: the `@chat_started` leading-blank choices, the has_reasoning/
has_content arithmetic, the pending-vs-final dispatch shape.

- `enqueue_scrollback(text, fg:)` — builder over `(text, fg)`:
  `Text.wrap(text, width)` → fg rows. The `@chat_started` arming stays an
  enqueue-time side effect.
- `enqueue_message(content, reasoning:)` — builder over `(content,
  reasoning)`: the leading blank, `reasoning_lines`, the between blank,
  `markdown_lines` — the whole region recomposed per width.
- `enqueue_user_echo(text)` — builder over `(text, captured leading blank)`;
  the panel bg rows re-pad to the new width (`panel_tail` to width).
- `enqueue_custom_block(custom_type, content)` — builder over `(custom_type,
  content)` through `markdown_lines`/`Panel` at the invoked width.
- `enqueue_tool_block` generic arm — builder over `(name, result)` through
  `generic_panel_rows` at the invoked width (the `bg:` default derivation
  stays enqueue-time — it is result-derived, not width-derived).
- `enqueue_status`/`flush_status` — the pair's TEXT is retained; the sweep
  rebuilds its rows at the new width (the replace-or-append semantics
  unchanged; the rebuilt pair becomes the new `@status_pair`).
- The tool-block/bash/skill/compaction/header families ALREADY close over
  raw inputs and read width fresh — they need ONLY the sweep (no builder
  changes; verify by the pins, don't rewrite).
- `enqueue_region` stays rows-tolerant (identity registration); the two
  chat.rb sites route per Grounds §6: :681 becomes the width-derived builder
  (`padded_fg_rows` at the invoked width); :1574 (`error_line`) either adopts
  the wrapped :681 shape (ONLY if fixed-width bytes provably never move) or
  registers identity — declared either way (OQ-3).

### c. The purity law (standing rebuild discipline — OQ-4)

Rebuilds NEVER RE-DISCOVER: builders close over boot-gathered raw inputs; a
sweep performs zero filesystem re-stats, settings re-reads, ladder re-picks
(outside the header's own regime law), or discovery walks. Concretely:

- `enqueue_motd_sections` (chat.rb:970) closes over the BOOT-GATHERED,
  ALREADY-FILTERED inputs (the context list post `File.file?`, the loaded
  Skill/prompt structs, the extension names, the roots) and re-derives rows
  at the invoked width. `Motd.sections`' internal `File.file?` filter
  (motd.rb:268) is HOISTED to the caller (motd.rb may grow a pre-filtered
  form; the public `sections` shape may keep filtering for its direct
  callers — the pin proves no re-stat: a context file DELETED after boot
  still renders its row after a resize).
- The header's art regime is untouched: `@logo_lines` re-picked ONLY by the
  ladder law (boot//new/resize-rebuild — I56 AC3), stable across flips.
- The ladder, identity, and theme reads inside builders are enqueue-captured
  or width-pure; nothing reads mutable surface state that a rebuild could
  race.

### d. The resize arm — `lib/tart/render/chat.rb`

`handle_resize` (:601-614) generalizes (the latch mechanism is UNTOUCHED —
I56's frozen seam):

1. latch `[event.width, event.height]` (unchanged);
2. DRAIN the scrollback queue under the mutex (queued items materialize,
   register, and join the sweep — an item enqueued at the old width but
   unflushed at the winch lands at the NEW width);
3. re-pick the header art at the latched width when a header is enqueued
   (unchanged — the I56 law);
4. THE SWEEP: `rebuild_scrollback` (every registration, at the latched dims);
   the viewport offset clamps on shrink (`Viewport#window`'s existing
   `clamp(0, max_offset)` — verify by pin, no viewport.rb change expected);
5. `@kernel.request_draw` (unchanged: one draw per winch; the sweep never
   runs per frame — builders are invoked only at push, drain-materialize,
   toggle, and winch).

The `@header_enqueued` guard now gates ONLY the art re-pick; the sweep runs
whenever any registration exists (the /resume screens re-wrap too). One
resize event = one sweep (repeated events sweep repeatedly — per winch, never
per frame; a resize at CONSTANT dims still sweeps, byte-identically — the
purity law makes it a no-op by construction).

### e. The instrument — `gems/tui-split-rig`

- Scenario knob `resize_after: [w, h]` (`scenario.rb`: parse exactly the
  `resize:` shape — positive-integer pair or a loud scenario Error; absent by
  default; `runner.rb`: apply AFTER the reply settle, BEFORE the post-settle
  keys — `tmux resize-window` + `settle("resize_after")`; the no-knob path
  byte-frozen).
- Scenario `s19_transcript_resize.yml` (NEW): name, prompt "please answer
  with the fixed sentence then stop; this prompt is deliberately long so its
  echo wraps" (99), expected_requests 1, `resize_after: [80, 40]`, the reply
  "The mock reply is fixed and short for the spike but deliberately long
  enough to wrap here." (96) — the Grounds §4 calibration verbatim.
- `scenario_test.rb`: the knob's parse/validation/default pins.

### f. Unit pins (name-filtered; the AC freezes the exact enumeration)

`test/render/transcript_test.rb` (mutable width seam in the harness — the
`width_reader` closure over a local, flipped between flush and sweep):

1. `test_resize_sweep_rewraps_every_scrollback_family` — one region per
   family (message+reasoning, plain scrollback, user echo, skill panel, bash
   block, tool-block builder family, generic tool block, compaction panel,
   custom block, status row) at width 40, sweep at 20: EVERY family's rows
   re-wrap (row content widths ≤ 20, word breaks land, nothing clipped), the
   row set consistent (no lost/blank-alignment residue).
2. `test_resize_sweep_covers_queued_unflushed_items` — an enqueued-but-
   unflushed item at the winch lands at the NEW width after the drain.
3. `test_resize_sweep_carries_the_delta_to_later_blocks_and_the_ctrl_o_walk`
   — a block above grows/shrinks on the sweep: later starts shift by the
   delta; a subsequent ctrl+o walk (both directions) rebuilds EVERY
   expanding block at the CURRENT width correctly (start/size arithmetic
   under delta — supersedes the I56 live-block pin, Grounds S3).
4. `test_resize_sweep_is_byte_identical_at_constant_width` — sweep at the
   SAME width: rows byte-identical (the purity law's no-op proof; supersedes
   the I56 no-live-blocks pin).
5. `test_rebuilds_once_per_winch_never_per_frame` — a counting builder: N
   resize events → exactly N rebuild invocations; renders at constant width
   invoke nothing; the drain-materialize does not double-count.
6. `test_grow_rewrap_merges_rows` — 40→80: previously-split rows re-merge.

`test/chat_test.rb` (the I56 synthetic-event harness):

7. `test_sigwinch_reweaves_the_whole_transcript_content` — the owner
   complaint end-to-end: boot 120, a completed assistant message (markdown +
   reasoning), a user echo, a settled tool block at 120; resize to 50; every
   content row re-wraps at 50 (≤ 50 cells, breaks land); the second frame
   keeps the rebuilt rows.
8. `test_resource_sections_survive_resize_without_rediscovery` — a staged
   context/skill file DELETED after boot: the section rows re-wrap on
   resize and the deleted source's row set is unchanged (no re-discovery).
9. `test_viewport_offset_clamps_on_shrink` — scrolled-up (detached) offset,
   shrink height/width: the rendered window clamps to the new max offset,
   rows valid, follow semantics intact.
10. `test_status_row_rewraps_on_resize` — the tail status pair re-wraps at
    the new width and the NEXT status still replaces it in place.

`gems/tui-split-rig/test/scenario_test.rb`:

11. `test_resize_after_knob` — accepts `[80, 40]`; rejects non-pair/
    non-positive; absent by default.

### g. Boundaries

**May touch:** `lib/tart/render/transcript.rb`,
`lib/tart/render/chat.rb`, `lib/tart/render/motd.rb` (the §c filter hoist +
any Section re-derivation shape), `test/render/transcript_test.rb`,
`test/chat_test.rb`, `test/render/motd_test.rb` (the sections shape pins),
`gems/tui-split-rig/lib/tui_split_rig/runner.rb`,
`gems/tui-split-rig/lib/tui_split_rig/scenario.rb`,
`gems/tui-split-rig/scenarios/s19_transcript_resize.yml` (NEW),
`gems/tui-split-rig/test/scenario_test.rb`.

**Must NOT touch:** `lib/tart/render/editor.rb` (the I56 frozen seam — the
latch supplies the width), `lib/tart/render/{text,panel,markdown,bash_block,
file_blocks,tool_block,edit_block,user_bash,selection,viewport}.rb`,
`lib/tart/tui.rb`, `lib/tart/agent/**`, `lib/tart/{models,settings,identity,
herdr,commands,skills,prompts,session,print}.rb`, `bin/tart`,
`gems/tui-split-rig/registry.yml` (no new classes without an owner ruling),
every existing scenario YAML (s1–s18 byte-untouched), goldens
(`test/fixtures/**`, `test/golden_parity_test.rb`), the wire/session
surfaces. A viewport-clamp CODE change is a PHASE 0 finding (the property is
expected to hold at base — pin proves it). No per-frame re-render
architecture change; no new deps; no refactors beyond the task. If the
`expands:` distinction or the drain-first ordering forces a seam this spec
mis-shapes, PHASE 0 with file:line — never a silent redesign.

**Effort call.** high — the drain/registry restructure touches every
transcript family at once, the purity law must hold across all of them, and
the fixed-width no-regression bar is byte-level (goldens + 1654 runs + the
rig battery); unattended default.

### h. Verification tooling (exact, pre-verified this session at base)

The measurement prefix (every suite leg — the I104 frozen form): `P=$(printf
'%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
`U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
'^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`, then
`env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
bundle exec rake test` (serial, measured 252 s) / `… rake test:par`
(parallel, 44.2-44.6 s). NEVER `-W0`. Rig legs: the private-tmux prefix
(`TMUX_TMPDIR=$(mktemp -d /tmp/t105tm.XXXXXX)` + `tmux -S "$TM/default"
kill-server` after) + SHORT `--out` names (the §0 calibration lesson). The
s19 baseline at base: exit 1, the 8-candidate work list (Grounds §4). Gate
bodies are pre-verified cold BEFORE rehearse (the I95/I96 law) via the
extractor (`/tmp/t105-gates/extract.py`, the I102–I104 shape; YAML-parse the
fence with `ruby -ryaml` — the system python3 has no yaml module).

**Output format.** Raw evidence only: STATUS line; per-verification command
+ exit code (serial + parallel suite legs with the equivalence literals,
each new pin standalone, s19 base-run candidate list + final, the parity
sweep, wire/session digests); the family table's before/after rows at the
pinned widths (40→20, 120→50, 40→80); the once-per-winch counter transcript;
files changed with line counts; any PHASE 0 disagreements with file:line
citations.


---

## Report (the judge transcribes this verbatim)

Write your scratch report to `build/I105-resize-reweave-core/report.md`.
Raw evidence only, per Specification §h's Output format: STATUS line
(COMPLETE / COMPLETE_WITH_CONCERNS / BLOCKED); per-verification command +
exit code (both suite legs with the equivalence literals, each new pin
standalone, s19 base-run candidate list + final, the parity sweep,
wire/session digests); the family table's before/after rows at 40->20,
120->50, 40->80; the once-per-winch counter transcript; files changed with
line counts; any PHASE 0 disagreements with file:line citations; any
declared deviations itemized with evidence.

### core

## Unpark addendum (2026-11-22, base `c50b32d` — READ AFTER THE HAZARDS)

The parked freeze was re-grounded at the post-PR-#28 base per the I95 cold
law. The frozen Specification below is UNCHANGED (re-frozen verbatim — new
freeze `bc27ff4`; only the AC gates' base literals moved, per the unpark
amendment recorded in the Acceptance Criteria). These corrections and
new-base facts govern your work wherever they touch the older text above:

- **Base + integration.** The lane branch cuts from `c50b32d` (= `main` =
  `project/test-infra-trilogy`, fast-forwarded). Integration goes `--into
  project/test-infra-trilogy` — NOT the parked Grounds §0's
  `project/schema-seam-parity` (superseded as trunk). NO PUSH.
- **The concurrency vocabulary moved under you (I106/I107 landed).** The
  frozen Specification §d step 2 says "DRAIN the scrollback queue under the
  mutex" — there is NO Mutex anymore: the surface guard Mutex + CV died in
  I107; `@scrollback` is a plain same-reactor Array (transcript.rb — the
  `shift` drain), and the wake rail is `Tart::Wake` (ONE `Data.define` in
  `lib/tart/wake.rb`) + `Async::Queue` / `Fiber.scheduler.push`. The letter
  maps to: drain the queue under whatever now serializes it — at this base
  the drain is fiber-synchronous on the host reactor. The seam the spec
  targets is INTACT, cites drifted single digits: `handle_resize`
  chat.rb:610-621 (latch → art re-pick under `@header_enqueued` → the
  rebuild → `request_draw if rebuilt`), `render_frame` :556 (flush →
  build_widget → latch clear), `viewport_width` :1021 / `screen_height`
  :1632, `enqueue_motd_header` :953 / `enqueue_motd_sections` :974,
  `enqueue_region` :687 / `error_line` :1583; transcript.rb:
  `flush_scrollback` :371, `set_tool_output_expanded` :412,
  `rebuild_live_expandables` :437, `push_expandable(builder, resize_live:)`
  :879, the enqueue family :129-:585. If the fiber discipline forces a seam
  the spec mis-shapes, PHASE 0 with file:line — never a silent redesign.
- **Serial is RETIRED (owner law 2026-11-22).** Every suite verification you
  run is `rake test:par` under the measurement prefix — never `rake test`.
  The frozen §h prose naming the serial form is superseded by this
  addendum; the AC6 suite gate is PARALLEL-ONLY.
- **Suite membership at base is 1655** (the parked 1654 + I107's +1), and
  the delivered target is **1662** (1655 + 11 new pins − 4 superseded I56
  runs) — the gate self-derives it. Parallel wall measured 35.5–93.8 s cold
  at this base under varying load (machine contended; budget ≤150 s).
  NEVER pin assertion counts (11944 observed once; they vary run-to-run).
- **The McpTest chunk-race hazard above is SUPERSEDED — dead at this base.**
  I107's fix rode PR #28 (`test/mcp_test.rb` now awaits the full
  newline-terminated document); the class is root-cured. No retry belt
  exists; a red suite leg is itemize-and-defend, never a silent re-run.
- **Wire/session digests re-verified byte-exact at `c50b32d`** (BODY
  `25b2d9e9…c1ced` / TOOLS `af3bf2d7…49a15` / params `d4cc39c6…7b30` /
  SESSION_GOLDEN_OK) — your display-side work must not move them.
- **Two frozen-neighbor shas re-pinned at the new base** (I107's closed set
  moved `user_bash.rb` + `tui.rb`; the scope gate's table is the current
  truth): user_bash `3feb223d…`, tui `413fb115…`. The other 11 rows held
  byte-exact across the landing — `editor.rb` is STILL the frozen I56 seam.
- Everything else in the prompt above — the touch set, the purity law, the
  fixed-width byte bar, the rig laws, the report format — stands verbatim.

## Builder Report

### core

# I105 resize-reweave — lane `core` builder report (raw results)

Worktree: `build/I105-resize-reweave-core/wt` @ `lane/I105-resize-reweave-core`, base `c50b32d`.
`git -C wt log c50b32d..` = **0 commits** (builders never commit). Porcelain = 10 paths (the touch set + the driver-ratified sweep_test extension, F8).

## PHASE -1 baseline (this seat, before any edit)

- `git status --porcelain` at dispatch: empty. `git log --oneline -1`: `c50b32d Merge pull request #28 from jetpks/project/test-infra-trilogy`.
- Suite (measurement prefix, parallel-only):
  ```
  $ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
  COVERAGE_OK runs=1655 enum=1655
  PARALLEL_OK runs=1655 assertions=11944 failures=0 errors=0 skips=5 workers=8 wall=35.1s   (exit 0; real 0m35.299s)
  ```
- Gemfile.lock self-heal: never triggered on this seat (porcelain stayed clean through every `bundle exec`).
- transcript_test.rb at base runs **32** tests (37 `def test_` lines; 5 dead module-level defs — F1).

## PHASE 0 findings (all driver-ruled; ledgers as mandated)

### F1 (MATERIAL — driver-RATIFIED, sup=2 resolution): the suite-par gate's supersession arithmetic embeds a false premise

Frozen letter (arch AC6 + gate `suite-par`): "the two superseded I56 pin names are each defined TWICE in the file (two class contexts) = 4 base runs"; "(4 at base, 0 delivered)"; `want = 1655 + new - 4 + sup`; AC6 prose targets "1655 → **1662** exactly".

**Measured evidence that the premise is false at `c50b32d`:**
- test/render/transcript_test.rb:603 carries a stray `end` (6-space indent) closing `class TranscriptTest < Test` (opened :14) early. From :609 on, defs sit at `Tart::Render` MODULE level: the I47 custom-block trio (:609 `test_custom_block_renders_the_label_and_the_markdown_content`, :633 `test_custom_block_replay_renders_the_same_rows`, :644 `test_custom_block_replay_skips_undisplayed_entries`) AND the second I56 pin copies (:660, :687). Module-level defs are never inherited — **five tests have silently never run**.
- Whole file at base: **32 runs** (37 defs − 5 dead). Filtered: `-n "/custom_block_renders_the_label|rebuild_live_expandables/"` → **2 runs, 8 assertions** (each I56 name contributes exactly ONE run — its class-level def :467/:493).
- Consequence of deleting all four defs (sup=0): actual membership = 1655 + 11 − 2 = **1664**; the frozen formula computes want = 1655 + 11 − 4 + 0 = **1662** → runs-drift → gate RED.
- **Resolution (driver-ratified, inside the frozen letter)**: retire only the two class-level pin defs; KEEP the two dead module-level defs with the mandated why-comment → sup=2 → want = 1655 + 11 − 4 + 2 = **1664** = actual → gate GREEN. **This is gate-vindication, not gate-override**: AC6's prose embedded a false premise; the operative formula's own `sup` term self-corrected and is satisfied as-written. Delivered membership is **1664**.

Why-comment landed verbatim at the dead defs (transcript_test.rb, above the module-level `# --- I56: the resize-live rebuild ---` block): root cause (the stray `end` closes TranscriptTest early — pre-existing at base), never-execute status, kept-not-deleted rationale (the frozen gate's self-derived `sup` stays truthful; the retired API is never invoked), and the follow-up ledger pointer.

**FOLLOW-UP LEDGER (driver-owned, out of this lane's scope):**
1. Repair the stray `end` at transcript_test.rb:603 (file-structure repair).
2. Decide resurrect-vs-delete for the five silently-dead tests (2 pin copies + the I47 custom-block trio at :609/:633/:644) — resurrection may fail against current rendering and need re-baselining.
3. Re-baseline the suite-par arithmetic afterward.

### F2 (declared, ratified): the replay path gets the builder discipline
`replay_assistant`'s blank/reasoning/markdown prefix and its error region became width-derived builder regions (`push_plain_region`, expands: false), capturing the replay-local decision arithmetic (`has_content = String && !strip.empty?`; the between-blank gated `has_reasoning && has_content` — pi :172-174). Byte-identical at fixed width; the dead private `enqueue_markdown` deleted.

### F3 (OQ-3 disposition, declared): `error_line` stays identity
chat.rb:1583 pushes ONE unwrapped row; the wrapped :681 shape would move fixed-width bytes → identity registration via `enqueue_region` (call unchanged). The :687 `:message_end` error region became a width-derived builder via the new public `Transcript#push_plain_region(builder)`.

### F4/F5 (declared, ratified): registry expands semantics
Status pair joins the registry as `expands: false` (new `@status_registration`; `rebuild_scrollback` re-points `@status_pair` at the rebuilt range — `status_at_tail?` identity preserved; the NEXT status still replaces in place, pin 10). Pending tool blocks register `expands: false`; `replace_flushed_pending`/`swap_queued_pending` re-point `expands: true` on the final builder.

### F6 (verified, no action): the viewport clamp holds at base
viewport.rb:123-126 `@offset = @follow ? max_offset : @offset.clamp(0, max_offset)`. No viewport.rb change; pin 9 proves the property.

### F7 (per addendum): the drain is fiber-synchronous
`handle_resize` calls `flush_scrollback` before the sweep (the queue is a plain same-reactor Array post-I107). No Thread/Mutex/ConditionVariable introduced (thread census unchanged; the two ratified exemptions untouched).

### F8 (driver-RATIFIED as a touch-set OMISSION, resolved on the tree, judge-adjudicated): the frozen deliverable s19 trips frozen sweep_test count pins
- Necessity chain: the s19-rig gate freezes the deliverable path VERBATIM (`gems/tui-split-rig/scenarios/s19_transcript_resize.yml`) → the file matches sweep_test's `s*.yml` glob → sweep_test's protective count pins MUST move → the touch set had to extend. No tree satisfies suite-par 0F/0E with the pins untouched (the base pins are the authoring defect — the same class the I107 judge ruled INVALID-as-written: the belt-matrix REPO pin, the reactor-hygiene LOAD_PATH pin).
- Measured before the fix: PARALLEL_FAIL runs=1664 failures=2 errors=0 — the failures EXACTLY `Expected: 19 / Actual: 20` (sweep_test.rb:34) and `Expected: 22 / Actual: 23` (:43). COVERAGE_OK runs=1664 enum=1664 (the membership arithmetic green per F1).
- **Landed change (nothing else in sweep_test.rb touched — the pins' protective function stays fully intact)**: `assert_equal 20, entries.size, "the s-battery is 20 scenarios today"` (+ the I105 why-comment); `assert_equal 23, entries.size # 20 s-battery + 3 probes (I105: s19 joined)`. Future iterations inherit 20/23.
- Scope gate consequence (expected, declared): at the lane seat the porcelain now includes `gems/tui-split-rig/test/sweep_test.rb` → the scope allow-regex is RED-as-written → the judge adjudicates INVALID-as-written on this evidence; the integration tree is the canonical green seat (the driver's ruling).

### F9 (driver-RATIFIED: LEAVE THE GATE AS-IS; judge adjudicates INVALID-as-written on this evidence): the frozen resize-units gate command aborts rake_test_loader
- **Original frozen command**: `bundle exec ruby -Ilib -Itest -rrake/rake_test_loader test/render/transcript_test.rb test/chat_test.rb gems/tui-split-rig/test/scenario_test.rb -n "/reweave|resize_sweep|once_per_winch|grow_rewrap|clamps_on_shrink|status_row_rewraps|without_rediscovery|resize_after_knob/"`.
- **Abort path (measured)**: rake's loader treats every non-dash ARGV token as a FILE (`rake/rake_test_loader.rb`: `abort "\nFile does not exist: #{path}\n\n" unless File.exist?(path)`) — the `-n` PATTERN token is not dash-prefixed → `abort` → SystemExit(1) → minitest's at_exit runs a PARTIAL set → **5 runs, 70 assertions, 0F/0E/0S, exit code 1** at the frozen file order; order-dependent (first-required file's tests drop — [chat, transcript, scenario] gives 7 runs, still ec=1). Output begins `File does not exist: /reweave|resize_sweep|…`.
- **Why it never surfaced**: the gate is declared-RED at base (0 pins) and was therefore never executed — the re-record-before-rehearse law's exact failure shape (a declared-RED gate's mechanics stay latent until the first GREEN attempt).
- **The gate is unsatisfiable-as-written at ANY tree** (a command defect, not a tree defect): ec=1 always; runs≠11 always.
- **Correct-form measurement (the substance-proof, measured TWICE, exit 0)**: `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/reweave|resize_sweep|once_per_winch|grow_rewrap|clamps_on_shrink|status_row_rewraps|without_rediscovery|resize_after_knob/"]); require_relative "test/render/transcript_test"; require_relative "test/chat_test"; require_relative "gems/tui-split-rig/test/scenario_test"'` → **11 runs, 105 assertions, 0 failures, 0 errors, 0 skips**. The amended per-file house idiom (I50/I52) also measured: transcript 6 runs ec=0, chat 4 runs ec=0, scenario 1 run ec=0 → summed 11/0F/0E/0S — the filter regex, the 3 files, and the expected totals are exactly the frozen gate's; only the mechanics were repaired.
- **GATE-AUTHORING FOLLOW-UP LEDGER (driver-owned)**: (1) declared-RED gates should get a one-time smoke-execution at freeze time (expect abort/failure, but prove the command RUNS); (2) path-dependent wire-digest literals (the 25b2d9e9 cwd-prefix finding below) should be cwd-normalized or canonical-path-pinned at authoring time.

### (a)–(d) recordings (acknowledged by the driver)
(a) wire bytes proven unmoved by the same-path swap test (below). (b) s19 exit 0, zero candidates at the canonical re-prove. (c) the s7 one-blank regression self-caught via unit diff-proof (below). (d) scope exactly the touch set + F8 extension; 13/13 frozen-neighbor shas held.

## Implementation (landed; zero commits)

Files changed (git diff --stat + the new file):
```
 gems/tui-split-rig/lib/tui_split_rig/runner.rb   |  12 +
 gems/tui-split-rig/lib/tui_split_rig/scenario.rb |  25 +-
 gems/tui-split-rig/test/scenario_test.rb         |  30 +
 gems/tui-split-rig/test/sweep_test.rb            |   7 +-   (F8, driver-ratified)
 lib/tart/render/chat.rb                          |  68 +++--
 lib/tart/render/motd.rb                          |  16 +-
 lib/tart/render/transcript.rb                    | 306 ++++++++++++++--------
 test/chat_test.rb                                | 133 +
 test/render/transcript_test.rb                   | 250 ++++++++++++++---
 gems/tui-split-rig/scenarios/s19_transcript_resize.yml  (NEW, 15 lines)
 9 files changed, 669 insertions(+), 178 deletions(-) + the new scenario
```
(10 porcelain paths total; `test/render/motd_test.rb` needed NO edit — the sections shape held, 18/18 green unedited.)

1. `lib/tart/render/transcript.rb` — MarkedRegion `resize_live`→`expands`; `push_expandable(builder)` (kwarg dropped per S1); new public `push_plain_region(builder)` (expands: false); builder treatment: enqueue_scrollback (text,fg), enqueue_message (captured has_reasoning/has_content/renders-content arithmetic), enqueue_user_echo (captured leading blank), enqueue_custom_block, tool-block generic arm (enqueue-time result-derived bg); EVERY drained item registers (identity builders for raw rows — bound PER ITEM); `set_tool_output_expanded` walks only `expands:` entries (delta threading unchanged); `rebuild_live_expandables` → `rebuild_scrollback` (the full sweep; returns whether anything rebuilt; re-points `@status_pair`); `status_rows` extraction + `@status_registration` (replace-or-append bytes unchanged); replay_assistant builder regions (F2); dead `enqueue_markdown` removed.
2. `lib/tart/render/chat.rb` — `handle_resize`: latch (unchanged) → art re-pick under `@header_enqueued` only → `flush_scrollback` (the drain, F7) → `rebuild_scrollback` → `signal_state_change` → `request_draw if rebuilt`; :956 drops `resize_live: true`; :687 error region → `push_plain_region` (text/fg captured); `enqueue_motd_sections` hoists the `File.file?` filter boot-side and closes each section builder over the filtered inputs (index-picked via `Motd.build_sections`).
3. `lib/tart/render/motd.rb` — `sections` keeps its public shape + filter, delegates construction to the new `build_sections` (the pre-filtered form — a rebuild performs zero filesystem re-stats).
4. `test/render/transcript_test.rb` — 6 new sweep pins (§f 1-6) with a mutable-width local-closure harness; class-level I56 pair retired; module-level dead letters kept + why-comment (F1).
5. `test/chat_test.rb` — 4 new pins (§f 7-10).
6. `scenario.rb` — the `resize_after:` knob (parse mirrors `resize:` exactly), attr + reader + YAML doc.
7. `runner.rb` — applied AFTER the reply settle, BEFORE the post-settle keys (`tmux resize-window` + `settle("resize_after")`, recorded into reply); the no-knob path byte-frozen.
8. `s19_transcript_resize.yml` — NEW, byte-verbatim from the parked calibration prototype (`/tmp/t105-wt` @ 438d70f; prompt measured 99 chars ✓; the reply is the spec's verbatim string — measured 90 chars, the spec's "(96)" annotation is off; the string is authoritative).
9. `scenario_test.rb` — pin 11 `test_resize_after_knob` (accepts `[80,40]`; absent → nil; 7 bad shapes rejected loudly) — exactly ONE new def.
10. `sweep_test.rb` — the F8 two-count-literal extension (19→20, 22→23, why-comments).

**Bugs found and fixed during verification (both unit-proven):**
1. (Caught by pin 1's control-transcript oracle.) The raw-array identity builders initially closed over the drain loop's VARIABLE `item` — every identity registration resolved to the LAST-drained raw item (pin 1's sweep spliced the StatusEntry object into the buffer). Fixed by per-item binding (`rows = item` before the lambda). The control oracle (swept-from-40 == built-at-20, byte-for-byte, all ten families) is what caught it.
2. (Caught by the s7 parity leg at the canonical re-prove — base green, delivered red with 2 blank-row candidates.) The replay_assistant between-blank lost its `has_reasoning` gate in the builder transcription: one extra blank row in every content-only replayed reply (the pi :172-174 blank rides INSIDE `if has_reasoning`). Fixed to `if has_reasoning && has_content`; the unit compaction-probe diff (base vs delivered buffers) went empty; s7 green after.

## Verification ledger (each leg: command shape + exit + result)

| # | leg | exit | result |
|---|-----|------|--------|
| 1 | baseline suite (pre-edit): `rake test:par` (measurement prefix) | 0 | PARALLEL_OK runs=1655 assertions=11944 failures=0 errors=0 skips=5 wall=35.1s + COVERAGE_OK 1655/1655 |
| 2 | transcript_test full (post-fix): `ruby -Ilib -Itest test/render/transcript_test.rb` (prefix) | 0 | 36 runs, 180 assertions, 0F/0E/0S (= 32 base − 2 retired + 6 new) |
| 3 | motd_test full: same shape | 0 | 18 runs, 118 assertions, 0F/0E/0S (byte-held, unedited) |
| 4 | sweep_test count pins standalone: `ruby -Ilib -Igems/tui-split-rig/lib -Igems/tui-split-rig/test gems/tui-split-rig/test/sweep_test.rb -n "/sorted_s_battery\|probes_add/"` | 0 | 2 runs, 7 assertions, 0F/0E/0S (20/23 literals green) |
| 5 | the 11 pins — correct form (F9), `-e` ARGV.replace shape, measured twice | 0 | **11 runs, 105 assertions, 0 failures, 0 errors, 0 skips** |
| 6 | the 11 pins — per-file idiom (F9 amendment shape): 3 × `ruby -Ilib -Itest <file> -n "/…/"` | 0/0/0 | 6 + 4 + 1 = **11 runs, 0F/0E/0S** (transcript 35 assertions, chat 47, scenario 23) |
| 7 | the 11 pins via the FROZEN gate command (F9 evidence) | 1 | 5 runs, 70 assertions, 0F/0E/0S + `File does not exist: /reweave\|…` — the loader abort (mechanical; F9) |
| 8 | **FINAL full suite**: `rake test:par` (measurement prefix) — run TWICE for stability | **0 / 0** | **PARALLEL_OK runs=1664 assertions=12064 failures=0 errors=0 skips=5 workers=8 wall=35.9s** then **wall=35.6s** + COVERAGE_OK runs=1664 enum=1664 both times (budget ≤150s) |
| 9 | suite membership derivation: gate formula at delivered | — | new=11 (grep of the 11 names across the 3 files), sup=2 (grep 'def test_rebuild_live_expandables' = 2) → want = 1655+11−4+2 = **1664** = actual ✓ |
| 10 | s19 rig — LANE worktree: `tui-split-rig run s19_transcript_resize.yml --out tmp/t105-s19` (private tmux, short out) | 1 | pi completed=true, tart completed=true; BOTH AC5 continuation greps PASS in tart.capture (`long so its echo wraps` ✓, `to wrap here.` ✓); candidates = the cwd-pair class only (`-/…core/…` `+/…core/wt/`) — the standing lane-worktree layout artifact |
| 11 | s19 rig — CANONICAL re-prove (`/tmp/t105can`: git worktree of the lane branch + `ln -s repos/pi /tmp/pi`) | **0** | pi completed=true, tart completed=true, **candidates=[] — exit 0, zero candidates** (the AC5 end-state; the Grounds §4 8-candidate work list reduced to zero; the mid-word clips `…deliberately lo` / `…long enough to` are gone) |
| 12 | parity sweep — LANE worktree: s16/s9/s2/s7/s10 | 1/1/0/1/0 | s16 = the cwd-pair class; s9/s7 cascade/blank classes — canonical re-prove below |
| 13 | parity sweep — CANONICAL re-prove (`/tmp/t105can`) | **0/0/0/0/0** | **PARITY_SWEEP_OK 5/5** |
| 14 | s7 at BASE (control for the s7 red): `/tmp/t105base` (detached c50b32d scratch worktree, same path shape) | 0 | candidates=[] — proved the s7 red was my tree; the between-blank bug (2nd above) found & fixed; post-fix s7 green in the delivered tree |
| 15 | wire TOOLS/params/session — LANE worktree | 0 | NBODY=1; TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15 ✓ exact; params=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30 ✓ exact; SESSION_GOLDEN_OK (all seven literals byte-exact) |
| 16 | wire BODY — same-path swap test: base tree vs delivered tree at the IDENTICAL scratch path `/tmp/t105wirep` (detached c50b32d worktree, dirty files tarred over) | — | base BODY=a1aa3a15e0be1ae7e9bce6b085d06eb7fc56bd371d06eeae7c0abde1abd59d28 = delivered BODY=a1aa3a15… — **IDENTICAL: the lane moves zero wire bytes**. The BODY digest is a function of the absolute cwd prefix (the request body embeds it; the gate's `<SBX>` gsub covers only the sandbox tail): lane-worktree BODY=32f672a6…, base-at-its-scratch=e365427a…, frozen 25b2d9e9… = the repos/tart canonical cwd measurement. The gate runs at cwd repos/tart → the frozen literal reproduces there. (F9 follow-up ledger item 2: cwd-normalize or canonical-path-pin such literals at authoring time.) |
| 17 | scope — frozen-neighbor sha table (the gate's 13-row shasum) | 0 | **13/13 byte-held** (editor.rb the I56 seam, text/panel/markdown/bash_block/file_blocks/tool_block/edit_block/selection/viewport, user_bash 3feb223d… + tui 413fb115… (the I107 re-pins), bin/tart) |
| 18 | scope — porcelain vs the gate's allow-regex | — | the 9-path touch-set subset + `gems/tui-split-rig/test/sweep_test.rb` (the F8 driver-ratified extension; RED-as-written at the lane seat → judge adjudicates INVALID-as-written on the F8 evidence; the integration tree is the canonical green seat) |
| 19 | Gemfile.lock self-heal | — | never triggered on this seat (no porcelain drift after any `bundle exec`) |

## The family table (pin 1's oracle: swept-from-40 == control-built-at-20, all ten families, byte-for-byte)

Row dumps (spans joined; panel rows carry full-width bg):

- **40→20** (unit pin 1, all ten families — every width-derived row ≤ 20 cells; word breaks land; nothing clipped. The two collapsed one-line labels — the skill hint and the compaction hint — are the port's width-INDEPENDENT byte-frozen shapes, over-wide at ANY width ≤ their content; the sweep re-derives them byte-stable, equal to the width-20 control. Declared deviation: not the owner complaint's boot-width residue, and reshaping them would move fixed-width bytes at every frozen width where they fit — the spec's own "don't rewrite" letter):
  - message+reasoning @20: `""` / `" thinking through"` / `" the wrap"` / `" arithmetic closely"` / `""` / `" prose with markup"` / `" that certainly"` / `" outgrows the"` / `" narrow width"`
  - plain scrollback @20: `"plain scrollback"` / `"text long enough to"` / `"wrap twice over here"`
  - user echo @20: `"                    "` / `" user echo text     "` / `" that certainly     "` / `" wraps when         "` / `" narrowed down      "` / `"                    "` (pad+tail to 20)
  - skill panel @20: `"                    "` / `" [skill] deploy (ctrl+o to expand)"` / `"                    "`
  - bash block @20: `"────────────────────"` / `" $ echo hi"` / `" bash output line"` / `" one longer"` / `" bash output line"` / `" two"` / `"────────────────────"`
  - tool-builder bash @20: `"                    "` / `" $ ls -la           "` / `"                    "` / `" file one           "` / `" file two           "` / `"                    "` / `" Took 1.0s          "` / `"                    "`
  - generic tool @20: `"                    "` / `"  ⎿ grep: generic   "` / `"hit line longer than"` / `"twenty              "` / `"                    "`
  - compaction @20: `"                    "` / `" [compaction]"` / `"                    "` / `" Compacted from 12,345 tokens (ctrl+o to expand)"` / `"                    "`
  - custom block @20: `"                    "` / `" [memory-recall]    "` / `"                    "` / `" memory content     "` / `" long enough to     "` / `" wrap at the        "` / `" narrower width     "` / `"                    "`
  - status @20: `" Tool output:"` / `" expanded status"` / `" text long enough"` / `" to wrap at twenty"`
- **120→50** (chat pin 7, the owner complaint end-to-end): boot single rows (`" the user echo rides the submission path and must re-wrap when the window narrows"`, the reasoning/content/tool rows single) → at 50 every row ≤ 50 cells: `" the user echo rides the submission path and must"` / `" re-wrap when the window narrows"`; `" reasoning prose that certainly wraps at the"` / `" narrower fifty cell width"`; `" the completed answer is bold prose long enough"` / `" to wrap across several rows at fifty"`; `" $ echo settled"` / `" settled bash output that wraps at fifty too"` / `" Took 1.0s"`. The second frame byte-identical (`assert_equal rows, transcript_lines`).
- **40→80** (unit pin 6, grow): the echo re-merges — a row now spans the old width-40 break (`" grow the window and the previously split echo rows re-merge into one single    "`); row count shrinks; the 80→40 round trip restores the width-40 bytes exactly.

## The once-per-winch counter transcript (pin 5)

Counting builder via `push_expandable`: after push `count == 1` (materialization); after `flush_scrollback` `count == 1` (the drain-materialize does NOT double-count); 3 iterations of {flip width, `rebuild_scrollback`, `flush_scrollback`, lines read} → `count == 4` (exactly one rebuild invocation per winch; renders/drains at constant width invoke nothing); the buffer carries the last sweep's rows (`"counted 4 expanded=false"`).

## s19 rig evidence (AC5)

- LANE worktree run: exit 1 — candidates = the cwd-pair class ONLY; both AC5 continuation greps PASS in tart.capture (`long so its echo wraps`, `to wrap here.`).
- CANONICAL re-prove: **exit 0, candidates=[], pi completed, tart completed** — the base 8-candidate work list (Grounds §4) reduced to ZERO; the mid-word clips are dead.

## Deviations / declared items (complete list)

1. Delivered suite membership **1664** (not the AC6 prose's 1662) — the F1 arithmetic; the gate's own formula self-derives want=1664 and passes.
2. sweep_test.rb count extension (20/23) — the F8 driver-ratified touch-set omission; scope RED-as-written at the lane seat, judge-adjudicated.
3. resize-units gate INVALID-as-written (F9) — the substance proven: 11 runs / 105 assertions / 0F/0E/0S / exit 0, measured twice (the -e shape and the per-file idiom).
4. Pin 1's "row content widths ≤ 20": holds for every width-derived row; the two collapsed one-line labels (skill hint 34 cells, compaction hint 48 cells at any width ≤ their content) are the port's width-INDEPENDENT byte-frozen presentation — re-derived byte-stable by the sweep (control-at-20 equality), unchanged by this lane, not the owner complaint's boot-width residue.
5. The s19 reply string is the spec's verbatim byte sequence (measured 90 chars; the spec's "(96)" annotation is off — the string is authoritative, adopted byte-verbatim from the parked calibration prototype).
6. Layout-artifact legs (s19/s16/s9/s7 at the lane worktree) judged by the canonical-path re-prove per the standing law; every re-prove green.

STATUS: COMPLETE_WITH_CONCERNS — itemized: (i) suite membership 1664 vs AC6 prose 1662 (F1, driver-ratified; the frozen formula self-derives 1664 and is GREEN); (ii) the F8 sweep_test touch-set omission (driver-ratified; scope gate RED-as-written at the lane seat → judge adjudication; the integration tree is the canonical green seat); (iii) the F9 resize-units gate INVALID-as-written (mechanical abort; the substance — 11 pins, 0F/0E/0S, exit 0 — proven twice in correct form; judge adjudication with the side-by-side disclosure above); (iv) the wire BODY literal is cwd-path-dependent (same-path swap proves the lane moves zero bytes; TOOLS/params/session exact; the frozen literal reproduces at the gate's canonical cwd); (v) two dead-letter defs kept in transcript_test.rb per the F1 ruling (never execute; why-commented; follow-up ledger recorded); (vi) pin 1's ≤20-cell assertion excludes the two collapsed width-independent one-line labels (declared above).

## Post-run state (final)

- `git status --porcelain` = 10 paths (the touch set + F8's sweep_test.rb); `git log c50b32d..` = 0 commits; tmp/ residue cleaned (the ^t[0-9] scratch class); scratch worktrees/branch/symlink from the re-proves removed (/tmp/t105can + branch t105can, /tmp/t105base, /tmp/t105wirep, /tmp/pi). The parked prototype worktree `/tmp/t105-wt` @ 438d70f remains registered — the driver's, per the digest.

## Verdict

### core

- **Mechanical post-flight (judge-run, cold).** `architect verify`: (a) frozen-untouched PASS, (b) no-builder-commits PASS, (c) report-exists PASS, (d) in-bounds FAIL — exactly the declared F8 (below). `git diff cb124fd9 HEAD -- architecture/I105-resize-reweave.md` = ONE append-only hunk (the Builder Report transcription replacing its placeholder); zero frozen-region movement. `git -C build/I105-resize-reweave-core/wt log c50b32d..` = EMPTY; porcelain = exactly the 10 declared paths. Gate battery cold at BOTH seats: base (repos/tart @ c50b32d) = suite-par GREEN / resize-units RED (loader abort, 0 runs) / s19-rig RED (absent) / wire-golden GREEN / parity-sweep GREEN / scope GREEN — the declared 4/2 vector; lane = suite-par GREEN (arm=delivered new=11 superseded=2 want=1664; PARALLEL_OK runs=1664 0F/0E/5S wall=36.3s; COVERAGE_OK 1664/1664), resize-units/s19-rig/wire-golden/parity-sweep/scope RED — every red adjudicated below.

- **F1 (supersession arithmetic's false premise) — RATIFIED; the AC6 prose "→ 1662 exactly" is INVALID-as-written; the operative gate is GREEN-as-written.** Judge re-derived at base: transcript_test.rb carries 37 `def test_` lines; the filtered run `-n "/custom_block_renders_the_label|rebuild_live_expandables/"` at c50b32d = **2 runs, 8 assertions** — the stray `end` at :603 (verified by read) makes the second pin copies AND the I47 custom-block trio module-level dead (never inherited, never run), so "4 base runs" was false: only 2 ever ran. The operative formula's own `sup` term self-corrects: sup=2 → want = 1655+11−4+2 = **1664** = my cold-measured actual (twice: builder 35.9s/35.6s, judge 36.3s, 0F/0E/5S both) → SUITE_PAR_OK. The builder's sup=2 resolution (retire the 2 live defs, keep the 2 dead defs with the mandated why-comment — verified landed verbatim above the module-level I56 block) works WITHIN the frozen letter; deleting all four would have BROKEN the frozen gate (want 1662 ≠ actual 1664). The stray-`end` repair + the five dead tests' resurrect-vs-delete + re-baseline = driver-owned follow-up (out of lane scope), ledger recorded in the report and here ratified.

- **F8 (sweep_test touch-set omission) — RATIFIED; scope INVALID-as-written at the lane seat, PROVEN GREEN at the integration seat.** The necessity chain is airtight: the s19 deliverable at its verbatim-frozen path matches sweep_test's glob-derived battery (`BATTERY = Dir.glob(SCENARIOS/s*.yml)` — judge-verified), so the frozen count pins 19/22 MUST trip; no tree satisfies suite-par 0F/0E with them untouched. The landed change is exactly the two literals (19→20, 22→23, why-comments) — the protective membership assertion (`assert_equal BATTERY, entries…`) is intact and glob-mirrored, so the pins' protective function survives. Same class as the I107 belt-matrix REPO pin / reactor-hygiene LOAD_PATH pin: the frozen authoring is the defect. Judge's lane-seat scope run failed on exactly `gems/tui-split-rig/test/sweep_test.rb` porcelain and nothing else; 13/13 frozen-neighbor shas held (5 hand-checked + the gate's sha half green). Integration-seat proof below (post-merge gate re-run).

- **F9 (resize-units command abort) — INVALID-as-written + PASS-in-substance.** Judge reproduced the abort at BOTH seats cold (base: `File does not exist: /reweave|…` → 0-run partial; lane: 5 runs/70 assertions, ec=1): rake's loader treats the non-file `-n` pattern token as a FILE → abort → SystemExit(1) → minitest at_exit runs an order-dependent partial. Unsatisfiable at ANY tree — a command-mechanics defect that stayed latent because the gate was declared-RED at base and never executed pre-freeze (the re-record-before-rehearse law's exact failure shape; the smoke-execute-at-freeze follow-up is ratified). Judge measured the substance independently in BOTH correct forms: `-e ARGV.replace` shape = **11 runs, 105 assertions, 0F/0E/0S, exit 0**; per-file idiom = 6+4+1 = 11 runs, all exit 0 — the filter regex, the 3 files, and the totals exactly the frozen gate's. AC1 passes on this substance (wire-golden BODY precedent: authoring defect, not tree defect).

- **Wire BODY cwd-path-dependence (concern iv) — proven zero-move; the literal holds at the gate's frozen cwd.** Judge's own same-path swap at /tmp/t105j-wire: base BODY = delivered BODY = `99e1f67b…` (NBODY=1, TOOLS `af3bf2d7…49a15` byte-exact both arms) — the lane moves ZERO wire bytes; the digest value is a pure function of the absolute cwd prefix (the `<SBX>` gsub covers only the sandbox tail). The frozen literal `25b2d9e9…c1ced` reproduced at the gate's canonical cwd in the judge's cold base-seat run (wire-golden GREEN); re-proven on the integrated tree below. TOOLS/params/session: TOOLS exact at both arms; params digest is a pure function over untouched Tools classes; session golden reads untouched lib — and golden_parity rode green inside the 1664. The cwd-normalize-at-authoring follow-up is ratified.

- **The two collapsed one-line labels (concern vi) — ACCEPT (declared pin nuance).** The over-20 rows are PINNED as an explicit exception list in pin 1 (`assert_equal ["Compacted from 12,345 tokens (ctrl+o to expand)", "[skill] deploy (ctrl+o to expand)"], over`) — the deviation is visible, never silent. The labels are the port's width-INDEPENDENT byte-frozen presentation: Specification §b itself says these families "need ONLY the sweep (no builder changes; … don't rewrite)", and their render shapes live behind the sha-frozen neighbor table — reshaping them was contractually impossible. AC1's operative target (the `…deliberately lo` mid-word CLIP class dead; content rows re-wrap) is proven independently: canonical s19 exit 0 ZERO candidates, clip-pattern grep 0, both continuations present, and the control-oracle byte-equality (swept-from-40 == built-at-20) holds including the labels.

- **The two in-lane bug fixes — both sound.** (1) Loop-capture: the raw-array identity builders initially closed over the drain loop's variable; the fix binds `rows = item` per item before the lambda (judge-verified at flush_scrollback) — and pin 1's control oracle is precisely the instrument that discriminates this class (a shared closure would splice the last-drained item into every raw region → byte-inequality), so the pin is load-bearing, not vacuous. (2) The replay between-blank `has_reasoning` gate: the s7 red at the canonical re-prove against a green base control isolated it; the fix restores pi :172-174's gating; s7 green at the lane seat and in the judge's canonical re-prove.

- **PHASE 0, the rest — F2 ACCEPT (replay builder discipline; the dead `enqueue_markdown` deletion verified), F3 ACCEPT (error_line identity per OQ-3; the :687 family width-derived via push_plain_region — both chat.rb sites rebuildable, the spec's either-way rule satisfied), F4/F5 ACCEPT (status-pair + pending-block registration semantics verified by read + pins 10/green suite), F6 ACCEPT (viewport clamp holds at base; viewport.rb sha held; pin 9 green), F7 ACCEPT (fiber-synchronous drain per the addendum's vocabulary mapping; no Thread/Mutex introduced).**

- **Open questions — OQ-1 RATIFIED** (S1-S3 exact: `resize_live` fully retired from lib — parameter, MarkedRegion field, call-site kwarg all gone; `rebuild_live_expandables` replaced by `rebuild_scrollback`, the method absent from delivered lib with only the never-executed dead test defs naming it; the two live I56 pins retired, superseded by pins 3-4 which pin the superset behavior; everything else I56 froze byte-held — editor.rb `f30c3bd1…` across the whole era). **OQ-2 MOOT — the belt's RETIREMENT RATIFIED** (root cure in base via PR #28; the frozen gate carries no retry; judge's cold suite runs 0 errors with no retry engaged). **OQ-3 RATIFIED** (identity, declared, proven — the wrapped shape would move fixed-width bytes). **OQ-4 RATIFIED** (pin 8 green; build_sections filter-free by read; sections keeps the public shape; boot-side `.select { File.file? }` capture verified; the ladder regime untouched). **OQ-5 RATIFIED** (the unpark amendment is surgical and git-proven vs 82dc1d2: parallel-only suite-par @1655 + belt-dead, the two I107-moved sha re-pins, the lanes-fence placement; the operative rehearsal stamp 065008's 4/2 declared vector reproduced exactly by the judge's cold base-seat run; nothing weakened — 11/13 shas held, the I56 seam intact).

- **Acceptance Criteria integrity** — frozen sections unchanged since freeze `cb124fd9` (`architect verify` check (a) PASS; the only arch-file delta since freeze is the append-only Builder Report).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | 11/11 pins green in correct form (judge-measured twice: 11 runs/105 assert/0F/0E/0S ec=0); pin-1 control oracle byte-equal all ten families; pin 7 end-to-end 120→50; canonical s19 ec=0 candidates=[] clip-class dead; gate resize-units INVALID-as-written (F9 abort, judge-reproduced both seats) | BRIEF §8 | **PASS** (substance proven; gate adjudicated INVALID-as-written) |
| AC2 | pin 5 counter 4- invocations-for-3-winches, renders/drains zero; pin 4 byte-identity at constant width; suite 1664 0F/0E/5S with goldens unedited; rig battery green; wire zero-move (same-path swap) | BRIEF §8 | **PASS** |
| AC3 | pins 2/3/9/10 green; sweep/delta/flip-walk code verified by read; viewport.rb sha held (F6); status re-point verified | BRIEF §8 | **PASS** |
| AC4 | pin 8 green (deleted source); build_sections filter-free; motd_test 18/18 unedited; I56 art pins green unedited in the 1664 | BRIEF §8 | **PASS** |
| AC5 | pin 11 green; s19 canonical ec=0 ZERO candidates + both continuations + no new registry classes (registry.yml untouched); S1-S3 landed exactly | BRIEF §8 | **PASS** (lane-seat red = the standing layout artifact; canonical re-prove is the frozen judgment law) |
| AC6 | suite-par GREEN cold (want=1664 self-derived = actual; parallel-only per owner law; wall 36.3s ≤ 150s; prefix held); wire/parity/scope reds all adjudicated (F8 INVALID-as-written at lane seat → integration-seat proof; wire BODY path-dependence → zero-move + canonical-cwd green); diff = 10-path touch set + ratified F8 extension; 0 builder commits | BRIEF §8 | **PASS** (AC6 prose "1662 exactly" INVALID-as-written per F1; the operative gate GREEN) |

- **Iteration — CONTINUE.** The diff is faithful to the Specification's intent — the registry generalization, per-family builders, purity law, and resize arm all realized exactly per §a-§d, with fixed-width bytes proven unmoved three independent ways (suite+goldens, rig battery, wire same-path swap) — and every red gate clause traces to frozen-authoring defects (F1 prose premise, F8 protective pins, F9 command mechanics, wire cwd-literal), each adjudicated on judge-run evidence rather than builder claims; the delivered membership literal for successors is **1664**.

- **Judge follow-up ledger (driver-owned, out of lane scope):** (1) repair the stray `end` at transcript_test.rb:603; (2) resurrect-vs-delete the five silently-dead tests (2 I56 copies + the I47 custom-block trio :609/:633/:644 — never run at ANY recent base; resurrection may need re-baselining); (3) re-baseline suite-par's arithmetic post-repair (the 1655 base literal embeds the 2-live/3-dead split); (4) smoke-execute declared-RED gate commands once at freeze time; (5) cwd-normalize or canonical-path-pin path-dependent digest literals at authoring time.

I105-POST-INTEGRATE-PROOF (law c, fourth application; driver, 2026-11-22):
(i) single lane: core
(ii) merge-base --is-ancestor c50b32d a6a21d44 -> 0
(iii) throwaway at c50b32d + git diff c50b32d 735318f applied; git diff --cached --exit-code a6a21d44 -> EMPTY
(iv) this record + judge verdict 1db65d8a (CONTINUE, AC1-6 PASS, OQ1/3/4/5 RATIFIED, OQ2 MOOT-belt-retirement-ratified; F1/F8 RATIFIED + prose/scope INVALID-as-written as ruled; F9 INVALID-as-written + PASS-in-substance 11/105/0F0E twice)
RESULT: post-integrate SATISFIED BY PROOF.
