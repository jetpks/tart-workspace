# Spec digest — I111 osc8-hyperlinks FROZEN (2026-11-23T00:38Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 8 (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`);
the previous digest is
`notes/spec-digest-20261122T222530Z-gfm-tables.md`, whose conventions are
ALL carried forward binding, on top of the I108/I109 lists.)

## The frozen iteration

- Iteration `osc8-hyperlinks` (ordinal 111), arch file
  `architecture/I111-osc8-hyperlinks.md`. Freeze SHA (space.yaml):
  **`141ca1b236d7bd88588752a7471b61591267edf9`** (= the prompt-record
  commit; the sha-recording commit is `7b164f8`). ONE lane `core`, repo
  tart (17-path touch set).
- Operative rehearsal stamp (the declared vector, produced from the frozen
  bytes): **`build/rehearse/I111-osc8-hyperlinks-20261122T173801.245802.md`**
  = **7 GREEN / 1 RED** — RED exactly on the one declared-new gate
  (`osc8-units`, the two-leg 24-pin name filter: 0 runs at base = the
  declared RED, both legs' mechanics proven ec=0); GREEN on
  `marked-oracle`, `md-battery-hold`, `suite-par`, `scope`, `s19-rig`,
  `parity-sweep`, `wire-golden`. The stamp's "unsupported flag(s): v / no
  path operand" lines are the runner's STATIC grep-usage analyzer choking
  on piped greps — advisory noise, NOT gate results (the I108/I109/I110
  class).
- Base: repos/tart @ **`cf26f84`** on the standing branch
  **`project/ratatui-event-fd-seam`** (the I110 integrated tip). The lane
  cuts from `cf26f84`; integration goes `--into
  project/ratatui-event-fd-seam`. NO PUSH.
- Sections recorded via `architect section` (ZERO direct arch-file edits);
  the recorded `### core` prompt subsection byte-verified IDENTICAL
  against its scratch (406/406 lines; sha
  `eb8bab4068221e2084f8e0285cea4fafc619589f23a00000b7396ee9173f8c14`).

## The deliverable's shape (one paragraph, the frozen contract)

A **post-flush OSC-8 overlay** (the supervisor-ruled mechanism; the plan's
"via the CellCmd mechanism" premise is FALSIFIED — see MATERIAL facts): the
buffer renders link rows PLAIN; after `RatatuiRuby.draw` returns,
`Session#draw` writes per visible link
`\e[{y};{x}H` + SGR(fg,modifiers) + `\e]8;;{url}\e\` + clipped text +
`\e]8;;\e\` + `\e[0m` to stdout (the osc52_copy idiom, injectable writer),
delta-keyed on **(row-object identity, y)** at a geometry epoch — static
frames emit ZERO escapes; sweep-rebuilt rows and any terminal-size change
re-emit at the new positions. A new `Capabilities` module ports pi
`terminal-image.ts:50-175`'s hyperlinks detection (tmux
`client_termfeatures` probe, the env matrix with herdr→TRUE before the
leak-prone vars, unknown→false, `TART_HYPERLINKS=1|0` override, cached
once, reset/inject seam). `Markdown::Span` gains `href`; when capable the
`" (href)"` fallback span is NOT appended; when OFF the converter is
byte-identical to today; href survives the wrap re-grouping
(`Text.styled_row`/`span_row` — measured: they DROP unknown fields today).
The edit header + read/write call rows attach `file://` hrefs (pi
`linkPath`: resolved-absolute + percent-encoded; display unchanged).
`TUI.markdown_line` is the single carrier seam (a tart-owned ivar on the
produced ratatui span); `Chat#transcript_widget` submits the final window
rows; test_helper pins `ENV["TART_HYPERLINKS"] ||= "0"` (rail determinism).
24 declared pins in 7 files, 0 superseded, membership
**1684 → 1708** (family token `osc8|capabilit`, 0 defs at base).

## MATERIAL facts recorded (the judge must know)

- **The falsified premise, re-verified cold this session**: ratatui-core
  0.1.0's `Buffer#diff`
  (`…/ratatui-core-0.1.0/src/buffer/buffer.rs:490-544`) reassigns
  `to_skip = current.symbol().width()-1` per cell (:538) and blocks
  emission while `to_skip != 0` (:501) — an OSC-8-wrapped cell symbol has
  unicode width ~28, so contiguous wrapped runs emit ONLY their first
  cell (successors dropped), a one-cell link erases its following plain
  cell, and the `invalidated` window re-emits a blank tail EVERY frame
  (per-frame churn). Re-derived pty captures (probe scripts
  `tmp/t111probe/`, re-run this session — never trust the dead session's
  captures): `pty_out_adjacent_per_char.bin` (300 B) shows "Link"
  rendering as "L"; `pty_out_wrapped_then_plain.bin` (300 B) shows
  "Link tail" → "Lnk tail"; `pty_out_one_cell_whole_link.bin` (309 B)
  shows the corrupted cursor jump. The gem's own test
  (`test/ratatui_ruby/test_text.rb:196-233`) shape-dodges all three
  (isolated cells, buffer readback only, no stream inspection).
- **The supervisor ruling (frozen, do not re-litigate)**: (A) the
  tart-side post-flush overlay ADOPTED; (B) fork-side emission and (C)
  rescope/park REJECTED. Framing: pi-shaped — pi writes OSC-8 directly
  into its output stream (markdown.ts:703-706 `hyperlink(styledLink, …)`,
  terminal-image.ts:732-734, terminal.ts:94); tart's buffer stays plain, a
  stream-side writer wraps.
- **The residual stale-fragment bound (recorded deviation)**: the delta's
  leave-half departs SILENTLY; if every cell under a departed link zone is
  byte-identical under the incoming row, the terminal never rewrites
  those cells and the stale wrap persists (identical text, departed URL —
  cosmetic). Zone-rewrites-from-current-rows are a PHASE 0 surface.
- **The owner-routed note**: the Buffer::diff evidence feeds the
  fork/upstream hyperlink story (jetpks/RatatuiRuby#1 + jetpks/tart#31,
  owner-reviewing) — OUT of this iteration's touch set; the overlay is
  independent of that story's outcome.
- **The lock-heal class is CLOSED at this base**: `Gemfile.lock` @
  `cf26f84` already records `4ad78c5`; the override preamble remains in
  every gate body (belt), and the scope gate still tolerates the lock BY
  NAME (the clone could move).

## Verification commands actually used (exact, tested this session)

- The measurement prefix (every suite-bearing leg): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`. Cold at
  base: `PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0
  skips=5 workers=8 wall=35.6s` + `COVERAGE_OK 1684/1684`.
- **The rig-bearing legs' NEW caps law (I111)**: in addition to the
  standing HERDR_* scrub (`H=` prefix), every rig leg scrubs the
  capability-detection env — `V=$(env | grep -E
  '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|
  WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_
  SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')` — and
  passes `TART_HYPERLINKS=0`: `env $H $V -u BUNDLE_GEMFILE
  TART_HYPERLINKS=0 TERM=xterm-256color …` (the rig stays deterministically
  capability-off regardless of the driving seat's terminal).
- The fork override: `FORK=/Users/eric/architect/spaces/20261009-pi-port/
  repos/RatatuiRuby; bundle config set --local local.ratatui_ruby "$FORK"`
  (idempotent; `.bundle/` gitignored; present in repos/tart's `.bundle/config`
  this session).
- The declared-RED legs (both proven at base, ec=0, 0 runs):
  `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]);
  ["test/capabilities_test", "test/link_overlay_test"].each { |f|
  require_relative f if File.exist?("#{f}.rb") }'` (leg A — the NEW files;
  existence-guarded) and `… -e 'ARGV.replace(["-n", "/osc8|capabilit/"]);
  %w[test/markdown_test test/render/text_test test/render/edit_block_test
  test/tui_test test/chat_test].each { |f| require_relative "#{f}.rb" }'`
  (leg B — the existing files). **`require_relative` from `-e` resolves
  against the cwd — paths must carry the `test/` prefix** (this session's
  one cold-caught authoring defect).
- Gate extraction: `ruby /tmp/t110u/extract.rb <arch-or-scratch>
  /tmp/t111u/gates` (LAST ```gates fence, `YAML.safe_load(body,
  permitted_classes: [Symbol], aliases: true)`), `sh -n` each, then run
  each at repos/tart. ALL 8 bodies ran COLD at base before rehearse; the
  round-trip (fence → cmd files) byte-compared against the authoring
  sources. The carried gates (marked-oracle, md-battery-hold, s19-rig,
  parity-sweep, wire-golden) were EXTRACTED from I110's arch fence and
  era-swapped `t110→t111` + caps-law-amended BY SCRIPT — never retyped;
  the scope want-table was generated INTO the gate body from `shasum`
  output at `cf26f84` (18 rows).
- CLI sequence (exact): `architect section osc8-hyperlinks grounds
  --from /tmp/t111u/grounds.md` → `… specification --from
  /tmp/t111u/SPEC-body.md` → `… acceptance-criteria --from
  /tmp/t111u/AC-body.md` → prompt assembled BY SCRIPT to
  `/tmp/t111u/prompt-core.md`, copied byte-identical (sha `eb8bab40…`,
  verified both seats) to `build/I111-osc8-hyperlinks-core/prompt.md`,
  recorded via `prompt --append --lane core --from` → `architect rehearse
  osc8-hyperlinks --color never` → `architect freeze osc8-hyperlinks`. Run
  as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT
  (**the agent socket was UNSET at this seat's boot — export it before any
  space-repo commit or the gpg-signed commit hangs**).

## Repo seams this iteration touches or discovered

- Touching (the lane's 17 paths): NEW `lib/tart/capabilities.rb`,
  NEW `lib/tart/link_overlay.rb`, `lib/tart/tui.rb` (Session#draw
  emission + markdown_line carrier + writer injection),
  `lib/tart/render/markdown.rb` (Span.href + the :link case arm),
  `lib/tart/render/text.rb` (styled_row/span_row href propagation),
  `lib/tart/render/file_blocks.rb` + `lib/tart/render/edit_block.rb`
  (the I18 cut un-cut), `lib/tart/render/chat.rb` (transcript_widget
  submission), `test/test_helper.rb` (force-off), NEW
  `test/capabilities_test.rb`, NEW `test/link_overlay_test.rb`,
  `test/markdown_test.rb`, `test/render/text_test.rb`,
  `test/render/edit_block_test.rb`, `test/tui_test.rb`,
  `test/chat_test.rb`, `CHANGELOG.md`.
- Frozen-neighbor table = the scope gate's 18 rows (all measured at
  `cf26f84`): the I110 render neighbors MINUS the now-touch paths PLUS
  `lib/tart/render/motd.rb`, `lib/tart/theme.rb`,
  `test/render/bash_block_test.rb`, `test/render/selection_test.rb`.
- Discovered — the seam map for the builder (all line numbers at
  `cf26f84`): `Session#draw` tui.rb:326-329; `osc52_copy` :627-637 (the
  idiom); `TUI.markdown_line` :585-587 (the SINGLE Markdown::Span→ratatui
  conversion — every markdown site flows through it); `Span` struct
  markdown.rb:44-49; `render_nodes` :link case :1080-1086; FG[:link]
  = :light_blue (:53); `Text.styled_row` text.rb:56-61 (drops unknown
  fields — href MUST be propagated); `Chat#transcript_widget`
  chat.rb:2088-2107 (the window rows + per-row index; transcript = the
  layout's TOP child → screen y = origin + i); `display_lines` :2452;
  `flush_scrollback` transcript.rb:393-396 ("insert_before retired — the
  buffer is drawn wholesale every frame" → the leave-half needs no
  scrollback story); `draw_frame` loop.rb:454-463 (renderer.call THEN
  session.draw — the ordering already exists; loop.rb NOT touched);
  `transcript_widget`'s rail/flash/pill compose INTO the window rows
  before submission (positions from the FINAL rows are exact);
  file_blocks tool_path_display :186-199, wrapped_call_rows :124-140;
  edit_block header_rows :112-118; the osc52 $stdout-swap capture
  precedent test/tui_test.rb:242-250.
- Discovered — pi letter cites (oracle-v1.1.0): detection
  terminal-image.ts:50-175 (probe :50-64; env matrix :70-139; override
  :146-160; cache :37/:163-175); `hyperlink()` :732-734; the link case
  markdown.ts:699-719 (no inline URL when capable; mailto-strip
  comparison); `linkPath` render-utils.ts:19-23 + `shortenPath` :10-17 +
  `renderToolPath` :104-110; `resolvePath` paths.ts:103-107; wrapped links
  re-open per line utils.ts:756.
- Carried — the wire BODY literal `25b2d9e9…c1ced` / TOOLS `af3bf2d7…` /
  params `d4cc39c6…` / SESSION_GOLDEN_OK all re-verified byte-exact cold at
  `cf26f84` this session (with the V-scrub legs). The s9 lane-worktree
  layout artifact judges by canonical-path re-prove (the I110 D3 class).

## House conventions the next spec must honor (deltas; the I105–I110 lists carry)

- **The family-token law (I110 D1/D2 corrective, extended)**: any gate
  def-grep or minitest filter token must be verified to (a) match ZERO
  defs at base and (b) match EVERY frozen pin name — BEFORE freeze. I111's
  `osc8|capabilit` was verified both ways cold (the legacy
  `test_link_with_text_equal_to_href_has_no_url_suffix` deliberately does
  NOT match — `href` alone is NOT a family token).
- **The caps-determinism law (NEW, I111)**: any gate or builder leg that
  boots REAL tart (rig children) must scrub the capability-detection env
  AND pass `TART_HYPERLINKS=0`; any in-suite leg relies on the test-helper
  force-off. ENTRY 9 (terminal images) EXTENDS `Capabilities` — its gates
  inherit both the V-scrub shape and the helper law, and its image arms
  ride the SAME module (no second matrix — the plan's binding letter).
- **The carrier-seam precedent**: tart-owned ivars on gem-produced objects
  (set at `TUI.markdown_line`) are the sanctioned metadata channel — the
  Rust render never reads them; do not thread registries through
  transcript.rb for want of a channel.
- The declared-RED law (guarded probe, clean FAIL line, executable `-e`
  form, 0-runs-ec=0 proven at base — BOTH legs this time); the
  absent-arm cache idiom (T111_CACHE/t111cache); rehearsal-stamp analyzer
  noise is advisory; the Summary vector is operative; carried gates are
  extracted + era-swapped by script, never retyped; shas generated INTO
  gate bodies from shasum output; `architect freeze` records CURRENT HEAD —
  record the prompt BEFORE freeze (held: `141ca1b` = prompt commit =
  freeze SHA).
- **`require_relative` from `-e` resolves against the cwd** — test-file
  paths in gate legs MUST carry their `test/` prefix (this session's
  cold-caught authoring defect; a leg that raises LoadError is NOT a clean
  declared RED).

## Decisions taken (one-line reasons)

- D-ruling-A: the post-flush overlay in Session#draw (CellCmd falsified by
  Buffer::diff measurement; pi-shaped framing; B/C supervisor-rejected).
- D-SGR: the emission's text is the STYLED text (SGR + visible text +
  `\e[0m`) — the flush ends at default SGR, so a plain re-write would strip
  the link's color/underline; pin literals frozen; SGR verified live at
  build time only.
- D-geometry-epoch: any terminal-size change re-bases the emitted set (the
  resize repaint destroys wraps even when identity+y hold — the anti-stale
  belt; conservative per binding condition 5).
- D-clip: the emission's text is clipped to the row's remaining width (a
  post-edge write wraps onto the next row and clobbers it).
- D-leave-silent: departing keys emit nothing; the residual stale-fragment
  class recorded as a bounded deviation (zone-rewrites = PHASE 0 surface).
- D-carrier: `TUI.markdown_line` sets a tart-owned href ivar on the
  produced ratatui span (single conversion seam; no transcript.rb
  threading; the chat surface submits final window rows).
- D-census-24: exactly 24 pins at the frozen §g names across 7 files;
  membership 1684 + 24 = 1708.
- D-helper-force-off: `ENV["TART_HYPERLINKS"] ||= "0"` in test_helper —
  seat-independent goldens; ON-arm pins use the reset/inject seam.
- D-herdr-arm: pi's TERM_PROGRAM=herdr→TRUE ports verbatim (checked BEFORE
  the leak-prone kitty/iterm vars) — the daily driver gets links live.
- D-no-rig-scenario: gate economy — the carried rig/wire battery proves
  default-safety; unit pins against the injected writer carry the ON arm.

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the ruling's mechanism (A) + binding conditions.
2. OQ-2 (frozen): ratify D-SGR (the styled emission + frozen literals).
3. OQ-3 (frozen): ratify the geometry-epoch belt + the residual
   stale-fragment bound.
4. OQ-4 (frozen): ratify the carrier seam (markdown_line ivar) as the
   minimal-touch design.
5. OQ-5 (frozen): ratify the census (24) and membership 1708 EXACTLY (any
   other number is drift — F1-class arithmetic, itemize-and-defend).
6. OQ-6 (frozen): ratify the test-rail force-off law + the gates'
   caps-determinism scrub.
7. Watch: the SGR literals the builder freezes must match the gem's flush
   presentation for the same styles (build-time live verification in
   §sgr) — a mismatch is a visible-style defect, not a gate red.
8. Watch: ENTRY 9 must EXTEND `lib/tart/capabilities.rb` (image arms) —
   never build a second matrix; its gates inherit the V-scrub + helper law.
9. Watch: if the owner lands PR jetpks/RatatuiRuby#1 and the fork clone
   moves off `event-fd-seam`, the gate override preambles stop setting the
   override and either resolve remotely or red loudly (correct behavior —
   the standing class).
10. Watch: the builder may propose pins beyond the 24 — the gates freeze
    EXACTLY 24 family-token runs; extra pins need a PHASE 0 entry, not
    silence.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at
  **`/tmp/t111u/prompt-core.md`** (406 lines: header/hazards/touch-set
  composed fresh — the override hazard, the capability-determinism
  hazard, the RULING hazard, the census law — + the frozen Specification
  scratch `/tmp/t111u/SPEC-body.md` embedded verbatim with headings
  downshifted one level + the report-path footer), copied byte-identical
  (sha `eb8bab4068221e2084f8e0285cea4fafc619589f23a00000b7396ee9173f8c14`,
  shasum-verified at both seats) to the dispatch path
  **`build/I111-osc8-hyperlinks-core/prompt.md`**, recorded via
  `architect section … prompt --append --lane core --from` (commit
  `141ca1b` = the freeze SHA). The recorded `### core` subsection
  re-extracted from the arch file and diffed against the scratch:
  IDENTICAL (406/406 lines).
- Section scratch sources: `/tmp/t111u/grounds.md`,
  `/tmp/t111u/SPEC-body.md` (Specification + the ```lanes fence),
  `/tmp/t111u/AC-prose.md` + `/tmp/t111u/assemble-ac.rb` →
  `/tmp/t111u/AC-body.md` (6 prose ACs + the 8-gate ```gates fence).
  Gate scratch under `/tmp/t111u/gates-src/*.sh` (the cold-verified
  bodies — byte-source of the recorded fence; the round-trip extraction
  proved byte-identity for all 8). The scope want-table rows were
  generated INTO the gate body by script from shasum output at `cf26f84`;
  the carried gate bodies were extracted from I110's arch fence and
  era-swapped + caps-law-amended by script (`/tmp/t111u/prep-carried.rb`).
- Post-landing: the driver provisions (`architect provision
  osc8-hyperlinks`) + dispatches lane `core` as a TART SUBAGENT (the I108
  dispatch correction; effort HIGH; routing `zai/glm-5.3-flash` builder
  per architect.yaml standing, the spawn pin overrides the playbook's
  stale pin); next spec per the amended queue order: ENTRY 9
  (terminal-images) — at the then-current base, re-grounding the
  ENTRY-8-landed capability seam first (it EXTENDS this iteration's
  `Capabilities` module; its spec reads this digest's caps-determinism
  law and the D-carrier/D-census conventions).
