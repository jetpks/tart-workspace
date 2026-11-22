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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section resize-reweave specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision resize-reweave`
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
`architect rehearse resize-reweave` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze resize-reweave` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse resize-reweave` — before the freeze, while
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
subsection per lane. A copy is written to build/I105-resize-reweave-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section resize-reweave prompt --append --lane <lane> --from build/I105-resize-reweave-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I105-resize-reweave-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence resize-reweave --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section resize-reweave verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify resize-reweave`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
