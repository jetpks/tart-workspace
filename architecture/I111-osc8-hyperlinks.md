# I111: osc8-hyperlinks

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Grounds — I111 osc8-hyperlinks

## §0 Entry, base, PHASE −1 verification

- ENTRY 8 of `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
  (KB-port plan; standing context binding), iteration `osc8-hyperlinks`
  (ordinal 111), ONE lane `core`, repo **tart**. The plan's ENTRY-8 letter:
  clickable links — markdown links and tool file paths render as OSC-8
  hyperlinks when the terminal supports them, today's printed-URL fallback
  byte-intact otherwise. This un-cuts two recorded decisions: the I06
  markdown exclusion ("the linkUrl fallback is always taken") and the I18
  tool-path cut ("the port's TUI carries none" — file_blocks.rb:186-191 /
  edit_block.rb:112-118). The capability seam lands HERE with its hyperlink
  arm; ENTRY 9 (terminal images) extends this seam, it must not build a
  second one.
- **This spec RESUMES a prior session** that died on a provider quota limit
  after its material discovery but before recording any section. The
  discovery, the probe scripts, and the supervisor ruling below carry in;
  every byte capture was RE-DERIVED cold this session (never trusted from
  the dead session's files).
- **Base = repos/tart @ `cf26f84` on the standing branch
  `project/ratatui-event-fd-seam`** (the I110 integrated tip — lane `core`
  squashed at `98ab5d4`, plus the index commit `0aa9be0`; the lane's
  integration target and the lane cut base). The lane cuts from `cf26f84`;
  integration goes `--into project/ratatui-event-fd-seam`. NO PUSH (owner
  lands).
- **The fork override seat law (I109/I110, re-verified):** the Gemfile pins
  `gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`;
  the branch is committed at the fork clone (`event-fd-seam` @ `4ad78c5`,
  tree CLEAN, never pushed — PRs jetpks/RatatuiRuby#1 + jetpks/tart#31 OPEN,
  owner-reviewing), so resolution REQUIRES the bundler local override
  `bundle config set --local local.ratatui_ruby <fork>`. Without it the pin
  resolves to the clean `10dd180` bundler-cache copy (`seam=false`, tart
  cannot boot). At THIS base the lock (`Gemfile.lock` @ `cf26f84`) already
  records revision `4ad78c5` — the I110-era one-line heal is closed; the
  scope gate still tolerates `Gemfile.lock` BY NAME (never sha-frozen) and
  the lane never commits it. Every gate that bundle-executes at a tart tree
  sets the override itself (conditional on the fork clone sitting on
  `event-fd-seam`).
- **PHASE −1 cold verification this session (all at repos/tart @ `cf26f84`,
  override present in `.bundle/config`):** parallel suite
  `env … TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0 skips=5
  workers=8 wall=35.6s` + `COVERAGE_OK runs=1684 enum=1684` (exactly the
  I110 delivered membership — 5 skips = the known 5S). Porcelain at spec
  time: `?? t[0-9] caches` only (`t104cache t105cache t108cache t109cache
  t110cache` — the standing exempt class). The new-pin family token
  `osc8|capabilit` matches **0** `def test_` names at base across the test
  tree (verified cold; note the existing
  `test_link_with_text_equal_to_href_has_no_url_suffix`
  (markdown_test.rb:185) does NOT match it — the `href` token is
  deliberately NOT in the family vocabulary). The three pty probe shapes
  re-run live this session (§1).
- **Commit law (standing):** `export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/
  agent.sock` is LOAD-BEARING for every space-repo commit (gpgsign=true via
  ssh-keygen; without the agent every commit hangs). This seat boots with it
  UNSET — exported before any `architect section` call.

## §1 The falsified ENTRY-8 premise, the re-derived evidence, and the frozen ruling

**ENTRY 8's original mechanism premise — "via the CellCmd mechanism"
(RatatuiRuby `Draw::CellCmd`, `lib/ratatui_ruby/draw.rb:46` — the gem's
`test_custom_widget_can_render_osc8_hyperlinks` at
`test/ratatui_ruby/test_text.rb:196-233` "proves OSC-8 renderable via a
custom cell command") — is FALSIFIED by measurement.** The prior session
probed it with live pty captures; this session RE-RAN the probes
(`tmp/t111probe/pty_runner.rb` + `pty_probe_child.rb`, 11 files survive)
and RE-DERIVED every byte. The root cause is in the vendored
**ratatui-core 0.1.0** (`Cargo.lock` pin; source
`…/registry/src/…/ratatui-core-0.1.0/src/buffer/buffer.rs:490-544`),
`Buffer#diff`:

- **:538** `to_skip = current.symbol().width().saturating_sub(1);` —
  reassigned EVERY cell. An OSC-8-wrapped cell symbol
  (`"\e]8;;https://example.com\e\L\e]8;;\e\"`) has unicode width ~28 (every
  escape byte counts), so after a wrapped cell the next ~27 cells are
  silently dropped from the update stream.
- **:501** the emit guard `… && to_skip == 0` — a wrapped run emits ONLY its
  first cell; every successor is skipped (and each skipped successor
  re-arms `to_skip`, so a contiguous run NEVER emits past cell one).
- **:507-527 + :543** the `invalidated` window (max of current/previous
  symbol width) force-emits the tail cells after a wrapped cell — as it
  happens, re-emitting a blank window EVERY frame.

**Re-derived byte captures (this session, TERM=xterm-256color, 40x10 pty;
`cat -v` forms; files `tmp/t111probe/pty_out_*.bin`):**

1. `adjacent_per_char` (4 contiguous per-char-wrapped cells "L","i","n","k"):
   frame 1 emits `\e[1;1H\e]8;;https://example.com\e\L\e]8;;\e\` then
   `\e[1;6H` + 32 blanks — **the i/n/k wrapped cells NEVER reach the
   terminal**; "Link" renders as "L". Frame 2 (unchanged) re-emits
   `\e[1;6H` + the 32 blanks — **per-frame churn by construction** (the
   invalidated window never settles).
2. `wrapped_then_plain` (one wrapped "L" at x0, plain "ink" at x1-x3,
   "tail" at x5): frame 1 emits the wrapped cell, then `\e[1;3Hnk tail` —
   **the plain "i" at x1 is dropped** ("Link tail" renders "Lnk tail" — the
   one-cell-link tail-erase).
3. `one_cell_whole_link` (the whole link in ONE cell, "tail" at x6): frame 1
   emits the wrapped cell, then `\e[1;3H    tail…` — the cursor arithmetic
   is corrupted by the ~28-wide symbol's skip window.

**The gem's own OSC-8 test shape-dodges all three failure modes**
(test_text.rb:196-233): it wraps two ISOLATED single cells (x0 and x3,
untouched cells between — never a contiguous run), asserts only the
in-BUFFER symbol (`get_cell_at` readback), and never inspects the emitted
pty stream — so buffer-side wrapped symbols exist while the emission is
broken.

**THE SUPERVISOR RULING (steered to the prior session; frozen verbatim —
this spec freezes on exactly these terms):**

- **(A) ADOPTED — the tart-side post-flush overlay.** The buffer renders
  the link row PLAIN (today's byte-correct layout); after `RatatuiRuby.draw`
  returns, `Session#draw` emits, per visible link,
  `\e[{y};{x}H\e]8;;{url}\e\{text}\e]8;;\e\` to stdout — the existing
  `osc52_copy` direct-write idiom (tui.rb:627-637, same fd, ordered
  post-flush). **B (fork-side emission) and C (rescope/park emission) are
  REJECTED — do not revisit.**
- **Framing (carries in Grounds as the mechanism's justification): this is
  the PI-SHAPED mechanism, not a workaround.** pi's own TUI writes OSC-8
  directly to its output stream: `markdown.ts:703-706` builds
  `hyperlink(styledLink, token.href)` INTO the rendered line string, and
  `hyperlink()` (`terminal-image.ts:732-734`) is the raw wrap
  `\e]8;;{url}\e\{text}\e]8;;\e\` — the line flows to `terminal.write`
  (`terminal.ts:94`, process.stdout) with no cell-buffer involvement. pi's
  buffer never carries wraps; a stream-side writer does. tart's difference
  is only that the gem owns the flush, so the stream-side writer runs
  post-flush at the tart seam instead of inline.
- **Binding conditions (all frozen):**
  1. Re-emission keyed on **(row-object identity, y)** entering/leaving the
     visible set; static frames emit ZERO escapes; capability-off = the
     overlay code never runs (default-safe — every existing golden/rig byte
     untouched by construction).
  2. The I108 sweep interaction pinned explicitly: a sweep-rebuilt link row
     gets a new row identity → re-emit at the new width's positions; the
     resize case is named in the pins.
  3. Unit pins assert overlay COMPUTATION only (visible-set delta,
     positions, emitted bytes) against an INJECTED writer — deterministic,
     no pty-byte capture in the frozen battery; the rig stays
     capability-off, no new rig scenario presumed.
  4. The Buffer::diff breakage recorded here with the re-derived byte
     captures; the gem test's shape-dodging; an owner-routed note that this
     evidence feeds the fork/upstream hyperlink story (ratatui upstream's
     open design) — explicitly OUT of this iteration's touch set (§6).
  5. The anti-stale posture declared: any rebuilt row re-wraps its links —
     conservative by design.
- ENTRY 8's own constraint line "no per-frame escape churn (static emission
  at row build)" is preserved in INTENT (the delta emits zero on static
  frames); its "at row build" mechanism phrasing is superseded by the
  ruling.

## §2 The pi v1.1.0 capability-detection letter (the seam this iteration ports)

`repos/packages/tui/src/terminal-image.ts` (pi v1.1.0, oracle-v1.1.0 — the
BRIEF §8 pin), the SAME module that owns image-protocol detection (why
ENTRY 9 extends THIS seam):

- `TerminalCapabilities {images, trueColor, hyperlinks}` (:11-15); cached
  once (`cachedCapabilities`, :37/:163-175); capability OVERRIDES
  (`setCapabilityOverrides` for tests).
- **`probeTmuxHyperlinks` (:50-64):** `tmux display-message -p
  '#{client_termfeatures}'` split on commas must include `hyperlinks`;
  250 ms budget, any error → false. tmux strips OSC-8 unless its client
  advertises the feature — the probe is the only way to know.
- **`detectCapabilitiesFromEnvironment` (:70-139), in order:** TMUX set or
  TERM `tmux*` → hyperlinks = the probe, images null; TERM `screen*` →
  hyperlinks false; TERM_PROGRAM `herdr` → hyperlinks TRUE (checked BEFORE
  the kitty/iterm vars — they leak through herdr panes), images null;
  KITTY_WINDOW_ID / TERM_PROGRAM kitty → true; ghostty (TERM_PROGRAM, TERM
  substring, GHOSTTY_RESOURCES_DIR) → true; WEZTERM_PANE / wezterm → true;
  Warp (WARP_SESSION_ID / WARP_TERMINAL_SESSION_UUID / warpterminal) →
  true; ITERM_SESSION_ID / iterm.app → true; WT_SESSION → true; alacritty /
  vscode / zed → true; TERMINAL_EMULATOR jetbrains-jediterm → FALSE;
  Windows console → false; **unknown terminal → false** ("OSC 8 is rendered
  invisibly as just text on terminals that swallow it… default to the legacy
  `text (url)` behavior").
- **`detectCapabilities` (:146-160):** the env override
  `PI_HYPERLINKS=1|0` (tart's namespaced analog: `TART_HYPERLINKS`) beats
  everything, including the tmux probe.

## §3 The pi v1.1.0 link render + tool-path letter

- **markdown.ts :699-719 (the link case):** when
  `getCapabilities().hyperlinks` → `result += hyperlink(styledLink,
  token.href)` — the STYLED link text (theme.link + underline) wrapped in
  OSC-8, and "The URL is not printed inline, so we always show only the
  link text regardless of whether it matches href". Otherwise the fallback:
  the URL appended in parens unless the raw label equals href — compared
  after stripping a `mailto:` prefix from the href (the existing tart
  comparison at markdown.rb:1083-1085 is this exact letter).
- **render-utils.ts (coding-agent):** `linkPath(styledText, rawPath, cwd)`
  :19-23 — hyperlink-gated `file://` link over the RESOLVED absolute path
  (`resolvePath(rawPath, cwd)`, paths.ts:103-107 — absolute passes through,
  relative resolves against cwd; `pathToFileURL(absolute).href` — WHATWG
  percent-encoding). `shortenPath` :10-17 (the `~/` display contraction —
  display only; the URL always points at the absolute path).
  `renderToolPath` :104-110 — the accent-colored shortened path through
  linkPath (the read/write/edit tool headers).
- **Wrapped links across rows:** pi closes and re-opens the wrap per line
  (`utils.ts:756` — "Active OSC 8 hyperlinks must be closed and re-opened
  on the next line"); a link text split by wrapping is two fragments, each
  wrapped open→text→close.

## §4 tart's seams today (all line numbers measured at `cf26f84`)

- `lib/tart/tui.rb` — **Session#draw :326-329** (the ruling's emission
  point; a thin forward to `RatatuiRuby.draw`); **osc52_copy :627-637** (the
  direct-write idiom: `$stdout.write` + flush, "invisible to the rendered
  buffer: straight to stdout, flushed so it cannot land after the gem's
  terminal restore" — the overlay's shape precedent, same fd, post-flush);
  **TUI.markdown_line :585-587** (the SINGLE `Render::Markdown::Span`-row →
  ratatui Line conversion — every markdown-rendering site flows through it:
  transcript `markdown_lines`, `panel_markdown_row`, the tool-block call
  rows); `TUI.span`/`style` :561-577 (the color-symbol vocabulary).
- `lib/tart/render/markdown.rb` — **Span :44-49** (Struct: text/fg/
  modifiers/bg, custom initialize); **FG :52-63** (`link: :light_blue`,
  `link_url: :gray`); **render_nodes :link case :1080-1086** (children
  rendered at `FG[:link]` + `:underlined`, then the " (href)" fallback span
  unless the label equals href / href-minus-mailto — the capability arm
  slots exactly here); the parser already produces the `:link` Node with
  `href` (:286-308) for every form (inline, titled, angle, autolinks).
- `lib/tart/render/text.rb` — **styled_row :56-61** (the wrap re-grouping:
  builds a NEW `Markdown::Span` per coalesced run carrying text/fg/modifiers
  only — **href must be added to the propagation or wrapping silently drops
  it**); `wrap_row` :44-54; `span_row` :160-169 (the header-family wrap —
  same regrouping over ratatui spans, used by `wrapped_call_rows`).
- `lib/tart/render/file_blocks.rb` — **tool_path_display :186-199** (the ~
  contraction; its comment records the I18 cut "the port's TUI carries
  none") — the read/write call rows build the path span at :113-114/:172-176;
  **wrapped_call_rows :124-140** (call-row wrap through
  `Text.span_row` + `TUI.markdown_line`).
- `lib/tart/render/edit_block.rb` — **header_rows :112-118** (the edit
  header's path span; "The OSC8 hyperlink stays cut (the recorded I18
  cut)").
- `lib/tart/render/chat.rb` — **transcript_widget :2088-2107** (builds the
  window rows: `@viewport.window(lines, rows)` with per-row index i; the
  flash composites at window[0] = "the transcript area's first row" = the
  layout's TOP child at the area origin — the per-row screen y is knowable
  surface-side); `display_lines` :2452-2454 (`@transcript_state.lines +
  live_lines`); the live region re-renders every streaming delta (new Line
  objects per frame by construction).
- `lib/tart/render/transcript.rb` — **:393-396** "The inline insert_before
  path is retired from the interactive surface — the buffer is drawn
  wholesale every frame" (fullscreen viewport; rows leaving the window are
  simply gone — the delta's leave-half needs no scrollback story).
- `lib/tart/core/loop.rb` — **draw_frame :454-463**: `rendered =
  @renderer.call` THEN `@session.draw(…)` — the registration→draw ordering
  the overlay needs already exists; **loop.rb is NOT in the touch set**.
- `test/tui_test.rb:242-250` — the `$stdout`-swap capture precedent
  (test_osc52_copy) — the injected-writer pin shape.
- Test determinism hazard, measured: the driver seat's ambient env carries
  NO TERM_PROGRAM/TERMINAL_EMULATOR/KITTY_WINDOW_ID/… today, but the
  detection matrix READS them at first consult — without a rail-side
  force-off, any golden re-run from a capable terminal (kitty/iTerm/herdr)
  would flip the converter arm and redden the battery. The frozen posture:
  the test rail forces capability OFF deterministically (test_helper),
  never ambient-env-dependent; the pins force the ON arm via the reset +
  inject seam.

## §5 The I108 sweep interaction, the geometry epoch, and the anti-stale bounds

- A winch sweep (I108) re-invokes region builders at the new width →
  rebuilt rows are NEW Line objects → new row identity → the delta
  re-emits at the new width's positions (binding condition 2). The frozen
  pin census names this case (`test_osc8_overlay_rebuilt_row_identity_
  reemits_at_new_width`).
- A terminal-size change ALSO repaints the screen through the gem
  (buffer resize → full redraw of non-blank cells), which DESTROYS any
  previously overlay-written wraps even when rows keep identity and y.
  The delta therefore carries a GEOMETRY EPOCH (the session's viewport
  width×height): any epoch change re-bases the emitted set — all visible
  links re-emit next frame (the conservative anti-stale posture, condition
  5). Pin: `test_osc8_overlay_geometry_epoch_change_reemits_all_visible`.
- The leave-half: a departing key (row left the visible set / moved)
  departs SILENTLY (no bytes — the plain repaint of the incoming row
  overwrites the old zone wherever content changed). Residual bound,
  recorded: if every cell under a departed link zone is byte-identical
  under the incoming row, the terminal never rewrites those cells and the
  stale wrap persists (identical text, departed row's URL — cosmetic, no
  layout corruption; the same class pi avoids by being a line renderer).
  Zone-rewrites-from-current-rows are a PHASE 0 proposal surface, NOT
  frozen work.
- Static frames: the kernel skips re-render when clean (loop.rb:455) and
  the overlay's delta over an unchanged submitted set is empty — ZERO
  escapes (binding condition 1; pin
  `test_osc8_overlay_static_frame_emits_zero_bytes`).

## §6 The owner-routed fork/upstream note (OUT of this iteration's touch set)

The §1 evidence (Buffer::diff's `to_skip`/`invalidated` arithmetic breaks
any multi-byte cell symbol; the re-derived captures; the gem test's
shape-dodge) is ROUTED TO THE OWNER: it feeds the fork/upstream hyperlink
story — ratatui upstream's open design question (how cell buffers should
carry OSC-8), on the jetpks fork's PR line (jetpks/RatatuiRuby#1 +
jetpks/tart#31, owner-reviewing). This iteration touches NO gem file, no
fork branch, no upstream anything; tart's overlay is deliberately
independent of that story's outcome. Explicitly out of scope: any
`Draw::CellCmd`-based widget, any buffer-carried escape, any gem change.

## §7 Open questions for the judge (frozen)

- OQ-1: ratify the ruling's mechanism (A; post-flush overlay in
  Session#draw) and its binding conditions as frozen above (B/C rejected).
- OQ-2: ratify D-SGR — the emission's `{text}` is the STYLED link text
  (SGR codes for the span's fg/modifiers + the visible text + `\e[0m`
  reset), pi-shaped (pi passes `theme.link(underline(text))` into
  `hyperlink()`); the flush ends at default SGR, so a plain re-write would
  strip the link's color/underline — a visible regression. The pin freezes
  the emitted byte literal; the SGR derivation must match the gem's flush
  presentation for the same style (builder verifies live at build time —
  no pty capture in the frozen battery).
- OQ-3: ratify the geometry-epoch belt (§5) and the residual stale-fragment
  bound as the recorded, bounded, owner-visible deviation.
- OQ-4: ratify the carrier seam (Markdown::Span.href → styled_row
  propagation → `TUI.markdown_line` records the href on the produced
  ratatui span — a tart-owned ivar the Rust render never reads → the
  chat surface submits the final window rows → Session#draw walks them)
  as the minimal-touch design; alternatives (registry threading through
  transcript.rb, buffer scanning) rejected for touch-set breadth.
- OQ-5: ratify the pin census (24 new pins, EXACTLY — §Specification §g)
  and membership 1684 → 1708.
- OQ-6: ratify the test-rail force-off law (test_helper pins capability
  OFF for every non-injecting test; the gate measurement prefix scrubs the
  detection env) — the default-safe posture made seat-independent.

## Specification

## Specification — I111 osc8-hyperlinks

### Objective

Clickable links, owner-ruled and supervisor-ratified (Grounds §1): markdown
links and tool file paths render as OSC-8 hyperlinks when the terminal
supports them; today's printed-URL fallback is byte-intact otherwise. The
mechanism is the PI-SHAPED post-flush overlay (Grounds §1 ruling A): the
buffer renders link rows PLAIN, and `TUI::Session#draw` writes the OSC-8
wraps to stdout AFTER `RatatuiRuby.draw` returns — the `osc52_copy`
direct-write idiom. The capability seam (pi `terminal-image.ts` detection
letter, hyperlinks arm) lands here and is ENTRY 9's extension point. This
un-cuts the I06 markdown exclusion and the I18 tool-path cut
(BRIEF §8 exact-parity program; the deviations ledger stays itemized).

### The contract, part by part

**1. The capability seam — `lib/tart/capabilities.rb` (NEW),
`Tart::Capabilities` (or `TUI::Capabilities` — one namespace, frozen in
the delivered code and documented).** Port of pi
`terminal-image.ts:50-175` (Grounds §2), hyperlinks arm only:

- `hyperlinks?` → Boolean, the CACHED first-read value (module-level cache;
  a `reset!` seam for tests; pi's `capabilityOverrides` shape is acceptable
  as the inject alternative).
- Detection order EXACTLY pi's: TMUX/TERM `tmux*` → the tmux probe
  (`tmux display-message -p '#{client_termfeatures}'` includes `hyperlinks`;
  250 ms budget; ANY error → false; the probe is a seam — injectable in
  tests, NO wall-clock in the suite); TERM `screen*` → false;
  TERM_PROGRAM `herdr` → TRUE (before the leak-prone kitty/iterm vars);
  kitty (KITTY_WINDOW_ID / TERM_PROGRAM) → true; ghostty → true; wezterm →
  true; Warp → true; iterm (ITERM_SESSION_ID / iterm.app) → true; WT_SESSION
  → true; alacritty/vscode/zed → true; jetbrains-jediterm → false;
  Windows console → false; **unknown → false**.
- The override env `TART_HYPERLINKS=1|0` (pi's `PI_HYPERLINKS` analog)
  beats detection including the probe.
- No images/trueColor arms (ENTRY 9's work) — but the module's shape (the
  cached capabilities hash + the override parse) must take them additively.
- Stdlib only; the probe's deadline via an IO/wait idiom (no Thread, no
  Mutex — the standing concurrency law).

**2. The converter arm — `lib/tart/render/markdown.rb` (Span + the :link
case) + `lib/tart/render/text.rb` (wrap propagation).**

- `Markdown::Span` (:44-49) gains `href` (default nil; the custom
  initialize updated).
- `render_nodes`' :link case (:1080-1086): the children spans now carry
  `href: node.href`; when `Capabilities.hyperlinks?` the `" (#{href})"`
  fallback span is NOT appended (pi markdown.ts:703-706 — no inline URL when
  capable); when OFF the output is BYTE-IDENTICAL to today (the mailto
  comparison unchanged). The converter NEVER emits an escape sequence — the
  OSC-8 EMISSION lives in the TUI seam only; `markdown.rb` stays free of
  the gem's name (the md-battery-hold gate scans it).
- `Text.styled_row` (:56-61) and the header-family `span_row` (:160-169)
  propagate `href` through the wrap re-grouping (a wrapped link fragment
  keeps its href — Grounds §4's drop-today fact).

**3. The overlay — `lib/tart/link_overlay.rb` (NEW),
`TUI::LinkOverlay` (pure computation) + the `Session#draw` emission
(tui.rb) + the chat-surface submission (chat.rb).**

- **The carrier seam (frozen design, OQ-4):** `TUI.markdown_line` (tui.rb
  :585-587) records, for every href-carrying source span, the href (and its
  fg/modifiers) on the produced ratatui span as a tart-owned ivar the gem's
  Rust render never reads. `Chat#transcript_widget` (chat.rb:2088-2107)
  submits the FINAL window rows (post selection/rail/flash/pill
  composition) in order, with the transcript area's screen-y origin, to the
  session's overlay — ONLY when `Capabilities.hyperlinks?` (capability-off
  → the submission and the overlay never run; zero cost, zero bytes).
- **`Session#draw`** (tui.rb:326-329): after `RatatuiRuby.draw(widget)`
  returns, when `Capabilities.hyperlinks?` and a submitted frame exists,
  compute the overlay delta and write it through the session's WRITER
  (default `$stdout`, flushed after — the osc52_copy idiom, same fd,
  ordered post-flush; the writer is injectable for the pins, the
  `$stdout`-swap precedent tui_test.rb:242-250).
- **Positions:** walk the submitted rows in order — screen y = origin + row
  index; within a row, x = origin-x + the cumulative `TUI.text_width` of the
  preceding spans' content; every href-carrying span yields one link entry
  (text = the span's content CLIPPED to the row's remaining width — a
  post-edge write would wrap onto the next row and clobber it).
- **The emission (frozen byte shape, D-SGR):** per visible link entry, in
  (y, then x) ascending order:
  `\e[{y};{x}H` + the SGR codes for the span's fg/modifiers (derived via
  the same color-symbol vocabulary the gem's flush presents — verified live
  at build time) + `\e]8;;{url}\e\` + the visible text + `\e]8;;\e\` +
  `\e[0m`. y/x are 1-based (CUP). The pins freeze the exact emitted literal
  for the canonical shapes (:light_blue + :underlined markdown link;
  :accent tool path).
- **The delta (binding condition 1):** the emitted set is keyed on
  **(row-object identity, y)** per link entry; a frame emits exactly the
  entries whose key was not emitted in the previous frame AT THAT
  GEOMETRY EPOCH; the epoch = the session viewport's (width, height) — any
  change re-bases the set (every visible link re-emits next frame;
  Grounds §5). Departing keys leave silently (§5's recorded residual
  bound). A frame whose submitted rows are identity-stable and
  geometry-stable emits ZERO escapes — even when the underlying buffer
  redrew cells.
- **Sweep interaction (binding condition 2):** a sweep-rebuilt row is a new
  object → new identity → re-emit at the new width's positions. The live
  region's per-delta rebuilt rows re-emit by the same law (bounded churn,
  matching the region's rebuild cadence).
- **Multiple links / wrapped fragments:** N links per row emitted
  left-to-right; a link split across wrapped rows is N fragments, each
  wrapped open→text→close on its own row (pi utils.ts:756 letter).

**4. The tool-path un-cut — `lib/tart/render/file_blocks.rb` +
`lib/tart/render/edit_block.rb`.** The edit header (edit_block.rb:112-118)
and the read/write call rows (file_blocks.rb:113-114/:172-176) attach
`href:` to the tool-path span when capable — the `file://` URL per pi
`linkPath` (render-utils.ts:19-23): the RAW path resolved absolute against
the session cwd (relative resolves, absolute passes through — pi
paths.ts:103-107), percent-encoded per the WHATWG file-URL letter (space →
`%20`, non-ASCII UTF-8 escapes; `/` kept); the DISPLAY stays today's
shortened form (the ~ contraction is display-only). The URL builder lives
with the hyperlink seam (one helper), stdlib only, its letter pinned
(`test_osc8_file_url_letter_resolves_and_percent_encodes`).

**5. The test rail — `test/test_helper.rb` (force-off) + the pin census.**

- The helper pins `ENV["TART_HYPERLINKS"] ||= "0"` at require (the
  default-safe posture made ambient-proof: every existing golden/battery
  test renders the OFF arm regardless of the seat's terminal) and exposes
  the capability reset/inject convenience the pins use to force the ON arm.
- **§g — the frozen pin census (EXACTLY these 24 names; extra pins need a
  PHASE 0 entry, missing names are a defect):**

  - `test/capabilities_test.rb` (NEW, 6):
    `test_capability_env_matrix_kitty_family_iterm_vscode_herdr`,
    `test_capability_tmux_probe_letter_via_injected_probe`,
    `test_capability_screen_and_unknown_terminals_stay_off`,
    `test_capability_override_env_forces_on_and_off`,
    `test_capability_cached_after_first_read`,
    `test_capability_reset_seam_restores_detection`.
  - `test/link_overlay_test.rb` (NEW, 10):
    `test_osc8_overlay_emits_exact_bytes_for_entering_link_row`,
    `test_osc8_overlay_static_frame_emits_zero_bytes`,
    `test_osc8_overlay_row_move_reemits_at_new_y`,
    `test_osc8_overlay_geometry_epoch_change_reemits_all_visible`,
    `test_osc8_overlay_rebuilt_row_identity_reemits_at_new_width`,
    `test_osc8_overlay_wrapped_link_emits_fragment_per_row`,
    `test_osc8_overlay_positions_two_links_with_span_offsets`,
    `test_osc8_overlay_clips_link_text_to_row_width`,
    `test_osc8_file_url_letter_resolves_and_percent_encodes`,
    `test_osc8_tool_call_rows_carry_file_url_href`.
  - `test/markdown_test.rb` (+3):
    `test_osc8_link_span_carries_href_and_drops_url_suffix_when_capable`,
    `test_osc8_link_fallback_bytes_held_when_capability_off`,
    `test_osc8_autolinks_and_titled_links_carry_href_when_capable`.
  - `test/render/text_test.rb` (+1):
    `test_osc8_wrap_row_propagates_href_through_regrouping`.
  - `test/render/edit_block_test.rb` (+1):
    `test_osc8_edit_header_path_span_carries_file_url`.
  - `test/tui_test.rb` (+2):
    `test_osc8_session_draw_emits_nothing_when_capability_off`,
    `test_osc8_session_draw_overlays_visible_link_post_flush`.
  - `test/chat_test.rb` (+1):
    `test_osc8_chat_frame_submits_transcript_link_rows`.

  Every pin name carries the family token (`osc8` or `capabilit` — the
  gates' def-grep and minitest filter match EXACTLY these; 0 at base,
  verified cold). Overlay/session pins assert COMPUTATION and BYTES against
  an INJECTED writer only — deterministic, no pty capture, no wall-clock
  (binding condition 3). The chat pin boots the headless chat surface with
  the ON arm forced via the inject seam and asserts the session writer's
  captured bytes at the expected (y, x).

- **Membership law:** 1684 (base, measured) + 24 = **1708** delivered,
  0F/0E/5S parallel-only; any other number is drift (itemize-and-defend).

### Output format

- All 24 §g pins green standalone (the name-filtered forms in the gates);
  the full parallel suite `PARALLEL_OK runs=1708 … skips=5` +
  `COVERAGE_OK runs=1708 enum=1708`.
- The report (see below) carries the re-derived probe evidence quote-free
  (the Grounds §1 captures stand), the live SGR verification note (which
  codes the gem's flush presents for `:light_blue`+`:underlined` and
  `:accent`, and the pin literals chosen), and per-file diff summaries.
- CHANGELOG "Unreleased" entry: the capability seam + the OSC-8 overlay, the
  ruling-cited mechanism (post-flush overlay; buffer plain), the
  default-safe posture, no gem/fork/upstream claims.

### Tool guidance (exact verification commands)

- Measurement prefix (every suite-bearing leg; the digest's standing law +
  the NEW detection-env scrub `V`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`,
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`.
- The fork override FIRST at any tart tree (Grounds §0).
- The name-filtered minitest legs (the executable `-e` form; the absent-arm
  guard for the NEW files is part of the frozen gate):
  `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]); …require…'`.
- The gem's flush SGR presentation, verified live at BUILD time only (a
  probe boot of the headless test terminal or a read of the gem's Rust
  color mapping — never a frozen pty capture).
- The carried rig/wire gates' exact bodies: the frozen ```gates fence below
  (extracted from I110's fence by script, era-swapped, the HERDR_* law +
  the detection-env scrub added — never retyped freehand).

### Boundaries

- **May touch (the lane's frozen 17-path set — the ```lanes fence is the
  machine-readable source of truth):** the two NEW lib files
  (`capabilities.rb`, `link_overlay.rb`), `tui.rb`, `render/markdown.rb`,
  `render/text.rb`, `render/file_blocks.rb`, `render/edit_block.rb`,
  `render/chat.rb`, `test/test_helper.rb`, the two NEW test files,
  `test/markdown_test.rb`, `test/render/text_test.rb`,
  `test/render/edit_block_test.rb`, `test/tui_test.rb`, `test/chat_test.rb`,
  `CHANGELOG.md`.
- **Must NOT touch:** `lib/tart/core/loop.rb` (the renderer→draw ordering
  already suffices), `lib/tart/render/transcript.rb` (the carrier seam
  needs nothing there — insert_before is retired, Grounds §4), the gem /
  the fork / anything upstream (Grounds §6), the rig harness and every
  scenario file, `test/fixtures/markdown_battery.json` (byte-held),
  `Gemfile`/`tart.gemspec`/lock (no new deps — stdlib only, `uri` included),
  every frozen neighbor in the scope gate's sha table.
- No new runtime deps; no OSC-8 byte ever enters `Render::Markdown` output
  or any buffer cell; no `Draw::CellCmd` usage anywhere; no pty-byte
  capture in the frozen battery; no wall-clock synchronization (the probe's
  250 ms budget is production-boot-only and injectable in tests); builders
  never commit (BRIEF §2 frozen stack; the judge's `git log <base>..` is
  the proof).
- Frozen surfaces otherwise byte-intact: wire/session goldens
  (`WIRE_BODIES_OK`-class literals), the battery fixture, the 19-row
  neighbor discipline (this iteration's 18-row table), the 5 known skips.

### Lane plan

ONE lane `core` (repo tart). Objective: the whole ENTRY-8 letter above —
the capability seam, the converter arm, the overlay mechanism, the
tool-path un-cut, the 24 pins, the CHANGELOG. File-touch set: the 17 paths
below (overlap-checked — one lane, no overlap possible). Effort at
dispatch: HIGH (a new render mechanism with a frozen byte contract, an
emission-ordering discipline, and a 24-pin census across six test files).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/capabilities.rb
    - lib/tart/link_overlay.rb
    - lib/tart/tui.rb
    - lib/tart/render/markdown.rb
    - lib/tart/render/text.rb
    - lib/tart/render/file_blocks.rb
    - lib/tart/render/edit_block.rb
    - lib/tart/render/chat.rb
    - test/test_helper.rb
    - test/capabilities_test.rb
    - test/link_overlay_test.rb
    - test/markdown_test.rb
    - test/render/text_test.rb
    - test/render/edit_block_test.rb
    - test/tui_test.rb
    - test/chat_test.rb
    - CHANGELOG.md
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
`architect rehearse osc8-hyperlinks` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze osc8-hyperlinks` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse osc8-hyperlinks` — before the freeze, while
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
subsection per lane. A copy is written to build/I111-osc8-hyperlinks-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section osc8-hyperlinks prompt --append --lane <lane> --from build/I111-osc8-hyperlinks-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I111-osc8-hyperlinks-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence osc8-hyperlinks --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section osc8-hyperlinks verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify osc8-hyperlinks`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
