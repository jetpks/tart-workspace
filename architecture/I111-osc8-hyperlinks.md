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

## Acceptance Criteria — I111 osc8-hyperlinks

> Calibrated to the property (SKILL.md §4): exactness only where the bytes
> ARE the deliverable (the emission literal, the membership arithmetic, the
> battery fixture, the neighbor/wire literals); floors elsewhere. Gate-pass
> is necessary, not sufficient — the architect also reads the diff against
> the BRIEF §8 intent and the Grounds §1 ruling before the verdict. A
> presence-grep is a tripwire, never the proof.

**AC1 — the capability seam (the detection letter, ENTRY 9's extension
point).** `Capabilities` ports pi `terminal-image.ts:50-175`'s hyperlinks
arm: the frozen detection ORDER (tmux→probe; screen→false; herdr→TRUE
before the leak-prone vars; kitty/ghostty/wezterm/warp/iterm/WT_SESSION/
alacritty-vscode-zed→true; jetbrains→false; Windows console→false;
unknown→false), the tmux probe letter (`client_termfeatures` includes
`hyperlinks`; injectable in tests; any error→false; the 250 ms budget is
production-boot-only — NO wall-clock anywhere in the suite), the
`TART_HYPERLINKS=1|0` override beating everything including the probe,
the cached-once first read, and the reset/inject seam the pins use. The
module's shape takes ENTRY 9's image arms additively (no second matrix).
Floor: the 6 capability pins green; no new deps.

**AC2 — the converter arm (href rides the span vocabulary; emission stays
in the TUI seam).** Every link form (inline, titled, angle-wrapped,
autolink, email-autolink) attaches `href` to the rendered
`Markdown::Span`s; when capable the `" (href)"` fallback span is NOT
appended (pi markdown.ts:703-706 — no inline URL); when OFF the converter
output is BYTE-IDENTICAL to today (the mailto-strip comparison unchanged).
`href` survives the wrap re-grouping (`styled_row`/`span_row`). `markdown.rb`
emits no escape sequence and stays free of the gem's name. Floor: the 3
markdown pins + the text pin green; the battery fixture byte-held (its 48
cases render the OFF arm under the helper force-off).

**AC3 — the overlay mechanism (the ruling's frozen contract).**
`Session#draw`, after `RatatuiRuby.draw` returns, writes per visible link
the frozen emission — `\e[{y};{x}H` + SGR(fg, modifiers) + `\e]8;;{url}\e\`
+ the CLIPPED visible text + `\e]8;;\e\` + `\e[0m`, 1-based coords, (y,x)
ascending — through the injectable writer (default `$stdout`, flushed; the
osc52_copy idiom). The delta is keyed on (row-object identity, y) per link
entry at a GEOMETRY EPOCH; static frames emit ZERO escapes; a
sweep-rebuilt row (new identity) and any geometry change re-emit at the
new positions (the resize case named); a wrapped link emits one fragment
per row; the text is clipped to the row's remaining width; capability-off
= neither the submission nor the overlay ever runs (default-safe by
construction). Floor: the 10 link_overlay pins + the 2 session pins + the
chat pin green, all against an INJECTED writer — no pty capture, no
wall-clock.

**AC4 — the tool-path un-cut (the I18 cut retired).** The edit header and
the read/write call rows attach the `file://` href when capable — the RAW
path resolved absolute against cwd, percent-encoded per the file-URL
letter; the DISPLAY stays today's shortened form; OFF = today's bytes
exactly. Floor: the file-url letter pin + the tool-call-rows pin + the
edit-header pin green.

**AC5 — default-safety, membership, and confinement.** The test rail pins
capability OFF deterministically (helper force-off — ambient-terminal-proof
by construction); every existing test green UNEDITED; membership is
EXACTLY 1684 + 24 = **1708** parallel-only 0F/0E with the known 5 skips
(any other number is drift — itemize-and-defend); the 18-row
frozen-neighbor sha table byte-held; porcelain confined to the 17-path
touch set at the lane arm (Gemfile.lock tolerated BY NAME, never
committed); the battery fixture sha byte-held.

**AC6 — the no-regression instruments (recognition + rig + wire).** The
marked-oracle tripwire green (the recognition letter is I110's — this
iteration changes rendering only); the rig battery green with the rig
DETERMINISTICALLY capability-off (the V-scrub + kill-switch class): s19
resize scenario + the 5-scenario parity sweep + the wire goldens
(BODY/TOOLS/params/SESSION_GOLDEN) byte-exact — the display-side change
touches no wire byte.

```gates
---
# I111 gate battery — 8 gates, era prefix t111 (mktemp scratch /tmp/t111*;
# repo-cwd scratch t111cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's cold
# measurements at repos/tart @ cf26f84 (project/ratatui-event-fd-seam, the
# I110 integrated tip; porcelain = ^t[0-9] caches only) with the fork
# override law enforced in-body (Grounds 0). THE MEASUREMENT PREFIX (I102
# PATH contract + I104 TART_* seat scrub): every suite-bearing leg runs env
# -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color COLORTERM=truecolor with the
# ambient TART_* namespace scrubbed EXCEPT TART_TEST_JOBS/TART_E2E_SPACE.
# NEVER -W0; /bin/sh no set -e; sentinel echo + stdout_match; NO case inside
# $( ); shas generated programmatically never re-typed; heredoc bodies at
# cmd-indent; NEVER nohup; the builder never commits. THE FORK OVERRIDE
# PREAMBLE: FORK=<machine-pinned fork clone>; bundle config set --local
# local.ratatui_ruby "$FORK" whenever the fork clone sits on event-fd-seam
# (it does — @ 4ad78c5, committed, never pushed; WITHOUT the override the
# pin resolves to the clean 10dd180 bundler-cache copy and tart @ cf26f84
# cannot boot: seam=false, the I109 measurement). No gate assumes a
# published gem. THE HERDR_* LAW (standing): every rig-bearing leg scrubs
# the ambient HERDR_* namespace (the H= prefix) — an inheriting seat grows
# tart's MOTD [Extensions] tier and breaks rig parity. THE NEW CAPS LAW
# (I111): every rig-bearing leg ALSO scrubs the capability-detection env
# (the V= prefix: TERM_PROGRAM/TERMINAL_EMULATOR/KITTY_WINDOW_ID/
# GHOSTTY_RESOURCES_DIR/WEZTERM_PANE/ITERM_SESSION_ID/WT_SESSION/WARP_*)
# AND passes TART_HYPERLINKS=0 — the rig stays deterministically
# capability-off regardless of the driving seat's terminal (Grounds 4).
# THE DECLARED-RED SMOKE-EXECUTION LAW: every gate body ran COLD at base
# before freeze — the one declared-new gate (osc8-units) RED on its
# discriminating leg with the command mechanics PROVEN (0 runs, ec=0,
# both legs); the seven carried/base-green gates GREEN (marked-oracle +
# md-battery-hold are declared regression guards measuring the oracle and
# the freeze). THE I109-VERDICT F-C CORRECTIVES APPLIED: prefix-stripped
# porcelain confinement (scope), single-token greps, no bundler-metadata
# window greps; THE I110-VERDICT GATE CORRECTIVE honored: no def-grep token
# that a frozen pin name cannot contain (`osc8|capabilit` verified 0 at
# base and matching all 24 §g names).
- id: osc8-units
  ac: AC1 AC2 AC3 AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The 24 declared §g pins, name-filtered standalone in TWO legs (the
    # executable -e form — rake's loader never sees the pattern token). Leg A =
    # the two NEW test files (existence-guarded requires: 0 runs, ec=0 at base
    # = the declared RED — the pins are this lane's deliverable); leg B = the
    # five EXISTING files (0 matching defs at base, verified cold). Delivered:
    # EXACTLY 16 + 8 = 24 runs, 0F/0E/0S. The family token `osc8|capabilit`
    # matches ZERO def test_ names at base across the tree (verified cold;
    # the href-bearing legacy pin name deliberately does not match).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    outA=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]); ["test/capabilities_test", "test/link_overlay_test"].each { |f| require_relative f if File.exist?("#{f}.rb") }' 2>&1)
    ecA=$?
    printf '%s\n' "$outA" | tail -3
    outB=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]); %w[test/markdown_test test/render/text_test test/render/edit_block_test test/tui_test test/chat_test].each { |f| require_relative "#{f}.rb" }' 2>&1)
    ecB=$?
    printf '%s\n' "$outB" | tail -3
    runsA=$(printf '%s\n' "$outA" | grep -oE '^[0-9]+ runs' | tail -1 | grep -oE '[0-9]+')
    runsB=$(printf '%s\n' "$outB" | grep -oE '^[0-9]+ runs' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runsA" ] || runsA=0
    [ -n "$runsB" ] || runsB=0
    runs=$((runsA + runsB))
    [ "$runs" -eq 24 ] || { echo "FAIL osc8-units: want exactly 24 pin runs (16 leg A + 8 leg B), got $runs (0 = the declared RED at base — the pins are this lane's deliverable)"; exit 1; }
    [ "$ecA" -eq 0 ] && [ "$ecB" -eq 0 ] || { echo "FAIL osc8-units: a leg red (ecA=$ecA ecB=$ecB)"; printf '%s\n' "$outA" "$outB" | tail -12; exit 1; }
    printf '%s\n' "$outA" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL osc8-units: leg A F/E/S drift"; exit 1; }
    printf '%s\n' "$outB" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL osc8-units: leg B F/E/S drift"; exit 1; }
    echo "OSC8_UNITS_OK runs=$runs legs=$runsA+$runsB"
  expect:
    exit_code: 0
    stdout_match: OSC8_UNITS_OK
- id: marked-oracle
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The recognition letter LIVE at judge time: the vendored marked 18.0.11
    # (pi v1.1.0's pin, repos/pi @ oracle-v1.1.0) re-decides the frozen case
    # table — the oracle-drift tripwire (a marked bump or a moved vendored
    # module fails loudly). GREEN at base BY DESIGN (a declared regression
    # guard measuring the ORACLE, not the lane's deliverable). Machine-pinned
    # absolute module path (the I59 pinned-oracle precedent); node resolves
    # under the stripped PATH (verified cold).
    node --input-type=module -e '
    import {Marked} from "/Users/eric/architect/spaces/20261009-pi-port/repos/pi/node_modules/marked/lib/marked.esm.js";
    import {readFileSync} from "fs";
    const fail = (msg) => { console.log("FAIL marked-oracle: " + msg); process.exit(1); };
    const ver = JSON.parse(readFileSync("/Users/eric/architect/spaces/20261009-pi-port/repos/pi/node_modules/marked/package.json")).version;
    if (ver !== "18.0.11") fail("vendored marked is " + ver + ", want 18.0.11 (the pi v1.1.0 pin)");
    const m = new Marked();
    const eq = (a, b, msg) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) fail(msg + ": " + x + " != " + y); };
    const types = (src) => m.lexer(src).map(t => t.type + (t.type === "heading" ? ":d" + t.depth : ""));
    eq(types("Title\n---\n"), ["heading:d2"], "bare --- underline is a setext h2, never a table (the [:|] guard)");
    eq(types("Title\n===\n"), ["heading:d1"], "=== underline is h1");
    eq(types("foo\nbar\n===\n"), ["heading:d1"], "multi-line setext content is one heading");
    eq(types("> quote\n---\n"), ["blockquote", "hr"], "no setext across a quote edge");
    eq(types("| a | b |\n| --- |\n| 1 |\n"), ["paragraph"], "cell-count mismatch is not a table");
    eq(types("para\n| a | b |\n| --- | --- |\n| 1 | 2 |\n"), ["paragraph", "table"], "a table interrupts a paragraph");
    const tbl = (src) => { const t = m.lexer(src)[0]; return {type: t.type, align: t.align, header: t.header.map(h => h.text), rows: t.rows.map(r => r.map(c => c.text))}; };
    eq(tbl("| a | b |\n| :-: | --: |\n| c | d |\n"), {type: "table", align: ["center", "right"], header: ["a", "b"], rows: [["c", "d"]]}, "alignment cells recognized");
    eq(tbl("a | b\n--- | ---\n1 | 2\n"), {type: "table", align: [null, null], header: ["a", "b"], rows: [["1", "2"]]}, "pipeless header recognized");
    eq(tbl("| a |\n| --- |\n| \\| x |\n"), {type: "table", align: [null], header: ["a"], rows: [["| x"]]}, "escaped pipe unescapes in the cell");
    eq(m.lexer("| a | b |\n| --- | --- |\nrow2\nrow3\n\npara\n")[0].rows.map(r => r.map(c => c.text)), [["row2", ""], ["row3", ""]], "body rows run until a blank line");
    const bq = m.lexer("> | qh |\n> | --- |\n> | qc |\n")[0];
    eq([bq.type, bq.tokens[0].type], ["blockquote", "table"], "table inside a blockquote");
    const il = (src) => { const out = []; const walk = (ts) => ts.forEach(x => { if (x.type === "link") out.push([x.text, x.href]); if (x.tokens) walk(x.tokens); }); walk(m.lexer(src)[0].tokens || []); return out; };
    eq(il("[a](url \"title\")\n"), [["a", "url"]], "titled link parses, title dropped");
    eq(il("[a](url \x27t\x27)\n"), [["a", "url"]], "single-quoted title shape");
    eq(il("[a](url (t))\n"), [["a", "url"]], "paren title shape");
    eq(il("[a](  url  )\n"), [["a", "url"]], "whitespace-tolerant parens");
    eq(il("[a](<url with space>)\n"), [["a", "url with space"]], "angle-wrapped dest");
    eq(il("<https://example.com/a?b=c>\n"), [["https://example.com/a?b=c", "https://example.com/a?b=c"]], "uri autolink text==href");
    eq(il("<foo@bar.com>\n"), [["foo@bar.com", "mailto:foo@bar.com"]], "email autolink mailto href");
    eq(il("not <foo bar> or <b>\n"), [], "non-autolink angle brackets stay literal");
    console.log("MARKED_ORACLE_OK version=" + ver + " cases=19");
    '
  expect:
    exit_code: 0
    stdout_match: MARKED_ORACLE_OK
- id: md-battery-hold
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The I68 frozen battery is byte-held and green UNEDITED — AC5's core.
    # Fixture sha (programmatically derived, never re-typed) + the 48 md_battery
    # cases standalone + converter gem-neutrality. GREEN at base (a declared
    # regression guard measuring the freeze, not the lane's deliverable).
    sha=$(shasum -a 256 test/fixtures/markdown_battery.json | cut -d' ' -f1)
    echo "BATTERY_SHA=$sha"
    [ "$sha" = "4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883" ] || { echo "FAIL md-battery-hold: fixture bytes moved (re-pin requires a frozen ruling, never silent)"; exit 1; }
    if grep -q 'RatatuiRuby' lib/tart/render/markdown.rb; then echo "FAIL md-battery-hold: markdown.rb lost gem-neutrality (the tui-seam gate scans all of lib)"; exit 1; fi
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/md_battery/"]); require_relative "test/markdown_test"' 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL md-battery-hold: battery red (ec=$ec)"; printf '%s\n' "$out" | tail -8; exit 1; }
    printf '%s\n' "$out" | grep -q '^48 runs, 48 assertions, 0 failures, 0 errors, 0 skips$' || { echo "FAIL md-battery-hold: battery shape drifted (want 48/48/0F/0E/0S)"; exit 1; }
    echo "MD_BATTERY_HOLD_OK sha=4ecd9cc2 runs=48"
  expect:
    exit_code: 0
    stdout_match: MD_BATTERY_HOLD_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 1200
  cmd: |
    # PARALLEL-ONLY (owner law 2026-11-22). Membership self-derivation:
    # want = 1684 + new. 1684 = the cf26f84 base membership, measured cold this
    # session at the canonical seat under the fork override (PARALLEL_OK
    # runs=1684 assertions=12235 failures=0 errors=0 skips=5 wall=35.6s +
    # COVERAGE_OK 1684/1684). new = the declared §g pin defs (the family-token
    # def grep `osc8|capabilit` over the seven pin-bearing files, existence-
    # guarded; 0 at base, verified cold) -> want=1684 at base, 1708 delivered
    # (24 pins, 0 superseded). Assertion counts vary — NEVER pinned. No retry
    # belt: any red is fatal (itemize-and-defend). The fork override is set
    # FIRST; Gemfile.lock heals only if the fork clone moves (tolerated BY
    # NAME at the scope gate, never committed).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    new=0
    for f in test/capabilities_test.rb test/link_overlay_test.rb test/markdown_test.rb test/render/text_test.rb test/render/edit_block_test.rb test/tui_test.rb test/chat_test.rb; do
      if [ -f "$f" ]; then
        n=$(grep -cE 'def test_[a-z_]*(osc8|capabilit)' "$f" 2>/dev/null || true)
        [ -n "$n" ] || n=0
        new=$((new + n))
      fi
    done
    want=$((1684 + new))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new want=$want"
    ck_dir=${T111_CACHE:-$PWD/t111cache}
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t111-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t111-sp-par.log)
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
- id: scope
  ac: AC5
  cwd: repos/tart
  timeout: 120
  cmd: |
    # GREEN at the base tree. Base (*) arm: porcelain tolerance = ONLY the
    # standing Gemfile.lock override-heal class + the ^t[0-9] scratch caches
    # (prefix-stripped matching — the I109-verdict F-C corrective: the git
    # status prefix is stripped BEFORE the tolerance/exclusion match, never a
    # $-anchored alternation). Lane arm: every porcelain path additionally
    # inside the 17-path frozen touch set. The 18-file frozen-neighbor sha
    # table byte-held at BOTH arms (every sha generated programmatically at
    # cf26f84 — never re-typed). Gemfile.lock never sha-freezes (the
    # seat/override heal class).
    S=$(mktemp -d /tmp/t111sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    b515a1f62116c4a69dfb9a734b509097bf8c225eeff6b949904ac4eeded9cf14  lib/tart/render/transcript.rb
    f30c3bd18525dd1c062ae6ed5425cdad5ae3720e715ad6b56e7d446782a7e962  lib/tart/render/editor.rb
    e708ddb06d395d54f8596ca7a1ffa1e5fca468a748a703a6a3d1469043c72073  lib/tart/render/panel.rb
    27c63c373aad76507af94be8f67088a17b5f2d034061e34c7763bab896ecb19e  lib/tart/render/bash_block.rb
    1960ba14d68c6c2843bc4672ac322197e2ab9691d76ee36a946e6a798d541bc3  lib/tart/render/tool_block.rb
    3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
    52993b615c02d42b8eb2fe70de08e15cc1b8863fa04a8801b908a8bc983fadb1  lib/tart/render/selection.rb
    e3f84849535e6feb3db55110edf08ef413ff6849681ff14d5e44c71615977366  lib/tart/render/viewport.rb
    1fbf284bf87c372eedd1df005d3140102a1eadb2b94ffd82b69df6b3f10addc5  lib/tart/render/motd.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    7e275ca67122a38359a4f979d0b41f284f936cdc0536a5fd5d7904b0e304e1bd  lib/tart/core/loop.rb
    9a429da3866fc2911f59e0254a1382b5485f07892facb0fff97b09bdab686c2a  lib/tart/theme.rb
    465f064314a8f31c9ffc980caa16d4b4159c4c823ccf1ada1647ed8a014fbf5a  Gemfile
    3329366e9367694acefe3cf6ee7498f907f4f1deedbe534c4593ed346d1a859a  tart.gemspec
    4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883  test/fixtures/markdown_battery.json
    16e62ae506c9447d468fb5017c722ee3e76dfd34959fba528b03d9a0d784c108  test/render/transcript_test.rb
    1c3b002ffdf752f720db334a323e8a6d6f81465c12f97712851d4b827402bd47  test/render/bash_block_test.rb
    bb1edcbeac7113f7ba2aa834f9fc151f7a194cbba0af43a04d2b007f474a6872  test/render/selection_test.rb
    EOF
    shasum -a 256 lib/tart/render/transcript.rb lib/tart/render/editor.rb lib/tart/render/panel.rb lib/tart/render/bash_block.rb lib/tart/render/tool_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb lib/tart/render/motd.rb bin/tart lib/tart/core/loop.rb lib/tart/theme.rb Gemfile tart.gemspec test/fixtures/markdown_battery.json test/render/transcript_test.rb test/render/bash_block_test.rb test/render/selection_test.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    arm=base
    case "$branch" in
      lane/*osc8-hyperlinks*) arm=lane ;;
    esac
    echo "ARM=$arm branch=$branch"
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(Gemfile\.lock|t[0-9][a-zA-Z0-9._-]*/?)$' || true)
    if [ "$arm" = lane ]; then
      bad=$(printf '%s\n' "$bad" | grep -vE '^(lib/tart/capabilities\.rb|lib/tart/link_overlay\.rb|lib/tart/tui\.rb|lib/tart/render/markdown\.rb|lib/tart/render/text\.rb|lib/tart/render/file_blocks\.rb|lib/tart/render/edit_block\.rb|lib/tart/render/chat\.rb|test/test_helper\.rb|test/capabilities_test\.rb|test/link_overlay_test\.rb|test/markdown_test\.rb|test/render/text_test\.rb|test/render/edit_block_test\.rb|test/tui_test\.rb|test/chat_test\.rb|CHANGELOG\.md)$' || true)
    fi
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-set porcelain ($arm arm):"; printf '%s\n' "$bad"; exit 1; fi
    echo "SCOPE_OK arm=$arm neighbors=18 porcelain=clean"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: s19-rig
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |-
    # Carried VERBATIM from I105/I108 (the fixed-width no-regression
    # instrument; re-verified GREEN cold at dd178bc this session — ec=0,
    # both continuation rows). Private-tmux prefix + SHORT out dir. The
    # delivered tree runs the REAL pty input path through the fd seam.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t111tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t111-s19
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t111-s19 >/tmp/t111-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t111-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t111-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t111-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t111-s19
    echo "S19_RIG_OK ec=0 continuations=present"
  expect:
    exit_code: 0
    stdout_match: S19_RIG_OK
- id: parity-sweep
  ac: AC6
  cwd: repos/tart
  timeout: 900
  cmd: |-
    # Carried VERBATIM from I105/I108 (all 5 green cold at dd178bc this
    # session). Private-tmux prefix + SHORT out dirs. The s9 lane-worktree
    # layout artifact judges by canonical-path re-prove.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do
      TM=$(mktemp -d /tmp/t111tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t111-$short"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t111-$short" >"/tmp/t111-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t111-$short.log"; }
      rm -rf "tmp/t111-$short"
    done
    [ "$ok" -eq 1 ] || { echo "FAIL parity-sweep: a scenario red (candidates above)"; exit 1; }
    echo "PARITY_SWEEP_OK 5/5"
  expect:
    exit_code: 0
    stdout_match: PARITY_SWEEP_OK
- id: wire-golden
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |-
    # Carried VERBATIM from I105/I108 (all four literals re-verified
    # byte-exact cold at dd178bc this session — the BODY literal is the
    # canonical-cwd repos/tart measurement per the I105 F9 adjudication;
    # the lane-seat BODY judges by the same-path swap). Private-tmux prefix.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t111tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t111-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t111-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t111-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t111-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t111-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t111sg.XXXXXX)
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
    rm -rf "$S"
    printf '%s\n' "$sgout" | tail -2
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden probe ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q 'SESSION_GOLDEN_OK' || { echo "FAIL wire-golden: session sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
```

## Builder Prompt

### core

# I111 osc8-hyperlinks — lane `core` builder prompt

You are the builder for lane `core` of iteration `osc8-hyperlinks` (ordinal
111), KB-port plan ENTRY 8. Repo: **tart** at
`/Users/eric/architect/spaces/20261009-pi-port/repos/tart` (or your lane
worktree — the harness message names it). **Base = `cf26f84`** on the
standing branch `project/ratatui-event-fd-seam` (the I110 integrated tip).
The whole iteration is YOURS: implement, test, verify, report. Work
incrementally and report progress as you go.

## Hazards (read first)

- **The ratatui_ruby pin resolves ONLY under the bundler local override.**
  The Gemfile pins `github: jetpks/RatatuiRuby, branch: "event-fd-seam"` —
  a branch that was NEVER PUSHED. Without the override, bundler resolves a
  CLEAN base-revision cache copy (no `RatatuiRuby.input_wait_fds`) and the
  tart suite at this base CANNOT BOOT (the I109 measurement: `seam=false`).
  Before any `bundle exec` at a tart tree:
  `bundle config set --local local.ratatui_ruby /Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (the fork clone sits on `event-fd-seam` @ `4ad78c5`, committed, clean —
  do NOT touch it, do NOT commit there, this lane has NO fork work). At
  this base the lock already records `4ad78c5`; if the clone ever moves,
  the override rewrites exactly one lock line — the declared seat class:
  NEVER commit `Gemfile.lock`, leave it dirty (the gates tolerate it by
  name). `.bundle/` is gitignored.
- **NEVER push, NEVER `gh`, NEVER commit** — anywhere (tart, the fork, the
  space). Builders never commit; the judge's `git -C <worktree> log
  cf26f84..` is the authoritative proof. The owner lands everything.
- **The measurement prefix** for every suite-bearing command:
  `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`
  and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`, then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`. PARALLEL-ONLY (serial runs are retired —
  owner law). NEVER `-W0`.
- **Capability determinism is LOAD-BEARING.** The detection matrix reads
  ambient env (TERM_PROGRAM etc.) at first consult — your deliverable's
  test-helper force-off (`ENV["TART_HYPERLINKS"] ||= "0"`) is what keeps
  every existing golden green REGARDLESS of the seat's terminal. Never
  make a non-injecting test read ambient detection env; force the ON arm
  only through the reset/inject seam. Your manual rig/battery runs scrub
  the detection env exactly like the frozen gates (the V= prefix +
  `TART_HYPERLINKS=0`).
- **The frozen battery fixture is DATA**
  (`test/fixtures/markdown_battery.json`, sha `4ecd9cc2…`): never
  regenerate, never edit, never extend — your new pins are plain defs in
  the named test files.
- **May touch EXACTLY the 17 paths** in the touch set below (the scope
  gate enforces, prefix-stripped porcelain, an 18-row frozen-neighbor sha
  table). Everything else — `lib/tart/core/loop.rb`,
  `lib/tart/render/transcript.rb`, the render neighbors, the rig harness
  and scenarios, the fixtures, Gemfile/gemspec, bin/, the fork repo — is
  FROZEN.
- **The mechanism is RULED (Grounds §1) — do not re-litigate.** The
  buffer renders link rows PLAIN; OSC-8 wraps are written by
  `Session#draw` to stdout AFTER `RatatuiRuby.draw` returns (the
  osc52_copy idiom). NO `Draw::CellCmd`, no buffer-carried escape, no
  fork/gem change (Buffer::diff's multi-width breakage is recorded
  evidence, owner-routed — Grounds §6). Alternatives B (fork-side) and C
  (rescope/park) are REJECTED.
- **Gem-neutrality**: `lib/tart/render/markdown.rb` must never name
  `RatatuiRuby` and must never emit an escape sequence — the OSC-8
  EMISSION lives in the TUI seam only.
- **The pin census is EXACTLY 24 at the §g names** (family token
  `osc8|capabilit`). Extra pins need a PHASE 0 entry; a missing name is a
  defect. The gates' def-grep and minitest filter match EXACTLY these.
- **No pty-byte capture in the frozen battery** (binding condition 3):
  overlay/session pins assert computation and bytes against an INJECTED
  writer. The gem's flush-SGR presentation is verified live at BUILD time
  (headless probe or the gem's Rust mapping) and the pin literals are
  frozen in the tests.
- **No wall-clock synchronization in tests** (owner law); the tmux
  probe's 250 ms budget is production-boot-only and INJECTABLE in tests;
  no Threads/Mutex/ConditionVariable in `lib/` (stdlib IO idioms only).
- **Named frozen bounds you must NOT "fix" past the ruling**: the
  leave-half departs silently with the recorded residual stale-fragment
  bound (Grounds §5 — zone-rewrites are a PHASE 0 proposal surface, not
  silent work); the geometry-epoch belt re-bases on any terminal-size
  change; the emission's text is CLIPPED to the row's remaining width.
- **The oracles are LIVE, read-only references**: pi v1.1.0
  (`repos/pi/packages/tui/src/terminal-image.ts`, `components/markdown.ts`,
  `packages/coding-agent/src/core/tools/render-utils.ts`,
  `…/utils/paths.ts` @ oracle-v1.1.0). Never modify them.
- **Disagreements with the frozen letter go to the PHASE 0 docket** in
  your report — itemized, never silently resolved (a frozen-gate defect is
  presented raw for judge adjudication; the underlying property proven).

## Touch set (exactly; the scope gates enforce it)

- `lib/tart/capabilities.rb` (NEW)
- `lib/tart/link_overlay.rb` (NEW)
- `lib/tart/tui.rb`
- `lib/tart/render/markdown.rb`
- `lib/tart/render/text.rb`
- `lib/tart/render/file_blocks.rb`
- `lib/tart/render/edit_block.rb`
- `lib/tart/render/chat.rb`
- `test/test_helper.rb`
- `test/capabilities_test.rb` (NEW)
- `test/link_overlay_test.rb` (NEW)
- `test/markdown_test.rb`
- `test/render/text_test.rb`
- `test/render/edit_block_test.rb`
- `test/tui_test.rb`
- `test/chat_test.rb`
- `CHANGELOG.md`

## The frozen Specification (verbatim)

### Specification — I111 osc8-hyperlinks

#### Objective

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

#### The contract, part by part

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

#### Output format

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

#### Tool guidance (exact verification commands)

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

#### Boundaries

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

#### Lane plan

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

## Report

Write your report to `build/I111-osc8-hyperlinks-core/report.md` (create
the dir; the architect transcribes it verbatim). REQUIRED SECTIONS (raw
evidence, tables and command output, no narrative):
- **§status** — your STATUS line: `COMPLETE` / `COMPLETE_WITH_CONCERNS` /
  `BLOCKED`.
- **§phase0** — the docket: every disagreement with the frozen letter
  (spec defect, unsatisfiable gate, under-counted touch set), each with
  the evidence; empty is a valid answer.
- **§pins** — the 24 delivered pins, file:line, with the two
  name-filtered leg outputs (leg A = the two new files, 16 runs; leg B =
  the five existing files, 8 runs; both 0F/0E/0S).
- **§suite** — the parallel suite legs (absent arm optional if cached,
  delivered arm required): exact PARALLEL_OK/COVERAGE_OK lines (want
  1708 = 1684 + 24, 0F/0E, the known 5 skips).
- **§battery-hold** — the fixture sha + the 48-case filter output at
  your tree.
- **§sgr** — the live flush-SGR verification: which codes the gem's
  flush presents for `:light_blue` + `:underlined` and for `:accent`,
  and the EXACT frozen emission literals your pins assert (the
  cursor+SGR+OSC byte strings).
- **§mechanism** — the overlay wiring summary: the carrier seam
  (markdown_line ivar), the chat submission site, the Session#draw
  emission point, with file:line and the delta/epoch/clip decisions as
  implemented.
- **§diff-map** — per-file diff summaries for the 17 touch paths (and a
  statement that NOTHING else moved: porcelain + the neighbor table).
- **§changelog** — the CHANGELOG "Unreleased" entry text.

Incremental reports as you land each construct are welcome (the same
path, appended). The cold gate battery lives in the arch file's
```gates fence — every gate body is self-contained; run them at your
tree before reporting COMPLETE (the s9 lane-worktree layout artifact
judges by canonical-path re-prove — the I110 D3 class).

## Builder Report

### core

# I111 osc8-hyperlinks — lane `core` builder report

Worktree: `/Users/eric/architect/spaces/20261009-pi-port/build/I111-osc8-hyperlinks-core/wt` (branch `lane/I111-osc8-hyperlinks-core`, base `cf26f84`). All line numbers at base unless noted. The builder never committed (`git log cf26f84..` is empty — judge-verified).

## §status

COMPLETE_WITH_CONCERNS (list):
1. **D3 (adjudicated)**: the delivered parallel suite carries 1 failure —
   `SubagentsE2ETest#test_leg_f_profiles_end_to_end` — a PRE-EXISTING
   cross-worker hygiene race in a frozen test (full mechanism + worker-log
   evidence in §phase0 D3; supervisor ruling: record as-is at the lane,
   root cure is a driver-owned integrate commit).
2. **Rig-bearing gates at the lane seat**: s19-rig and parity-sweep
   (s16/s9) red at the lane worktree purely on the tree's deep real path
   (the footer pwd/stats rows diverge from pi at long cwd — proven
   PRE-EXISTING by a base-tree A/B at an equally deep real path, §gates
   table); both GREEN at the canonical repos/tart seat. The lane's own
   wire bytes proven equal to base at a swapped identical path (§wire).
3. The suite-par gate's frozen 0F letter is therefore not met as-written;
   the underlying property (no deliverable-caused regression: 1708/1708
   enumeration, 0 errors, 5 known skips, all 24 pins green standalone ×4,
   everything else green in every run) is proven and docketed for judge
   adjudication per the I105/I107 flake precedent.

## §phase0

### D1 — the ivar carrier is impossible: gem `Data` objects are frozen

- Spec (frozen): "`TUI.markdown_line` (tui.rb :585-587) records, for every
  href-carrying source span, the href (and its fg/modifiers) on the
  produced ratatui span **as a tart-owned ivar** the gem's Rust render
  never reads" (OQ-4 "frozen design"); digest convention: "tart-owned
  ivars on gem-produced objects (set at `TUI.markdown_line`) are the
  sanctioned metadata channel".
- Reality: `RatatuiRuby::Text::Span` is `Data.define(:content, :style)`
  (fork clone `lib/ratatui_ruby/text/span.rb:21`). Ruby `Data` instances
  are frozen at construction — verified live:
  ```
  $ ruby -e 'require "./lib/tart"; sp = RatatuiRuby::Text::Span.new(content: "hi", style: nil)
  sp.instance_variable_set(:@tart_href, "x")'
  -e: can't modify frozen RatatuiRuby::Text::Span:
      #<data RatatuiRuby::Text::Span content="hi", style=nil> (FrozenError)
  ```
  `RatatuiRuby::Style::Style` and `Text::Line` are likewise `Data` and
  frozen (verified same run). No ivar can be set on ANY gem-produced
  span/line/style. The "sanctioned precedent" the digest cites has no
  concrete instance in `lib/tart` (`instance_variable_set` appears only on
  tart-owned objects: tui.rb:145, shapes/session.rb:105/:154).
- Underlying property (the ruling's intent) preserved: a tart-only side
  channel the Rust render never reads (§mechanism).

### D2 — the frozen `Transcript.markdown_lines` rebuild drops `href` before the carrier ever sees it

- Spec: markdown links in the chat transcript ride the carrier
  (`markdown_line` is "the SINGLE Markdown::Span→ratatui conversion —
  every markdown site flows through it", digest seam map).
- Reality: the transcript's markdown path is `Transcript.markdown_lines`
  (transcript.rb:540-558) — it REBUILDS every span:
  `Render::Markdown::Span.new(text: span.text, fg:, modifiers:)`
  (:552-554). `href` is not copied → dropped before `Panel.padded_row`
  (panel.rb:36-38) hands the row to `TUI.markdown_line`. transcript.rb is
  sha-row 1 of the frozen scope gate — untouchable.
- Saving fact: the rebuild copies the `modifiers` ARRAY **by reference**
  (the `| prose_modifiers` merge fires only for nil-fg prose spans, never
  structure spans) — the converter's link modifiers-array OBJECT arrives
  at `markdown_line` intact.

### Resolution (supervisor-ratified this session): the side-table carrier

1. `Render::Markdown::Span` gains the `href` field exactly as specified.
2. `markdown.rb`'s :link case (ON arm) additionally records
   (child modifiers-array object → href) into an identity registry owned
   by the hyperlink seam (`lib/tart/link_overlay.rb`); every child span's
   own modifiers array is registered (nested em/strong create fresh
   arrays — each registered), so all descendant fragments resolve.
3. `TUI.markdown_line` resolves href per source span (field first, array
   registry fallback) and records (produced span object → href) into the
   span registry; `Text.span_row`'s regrouping re-registers rebuilt
   fragments. Both registries are WeakRef-keyed AND
   `compare_by_identity` (WeakRef delegates hash/== to the frozen-Data
   target — a plain Hash aliases value-equal spans; found and fixed
   mid-build), compacted synchronously at every overlay evaluation.
4. The overlay matches final-row spans by object identity (`equal?`).

### D3 — pre-existing cross-worker hygiene race in `test_leg_f_profiles_end_to_end` (frozen file; supervisor ruling: recorded, unscored at the lane, root cure at integrate)

- Mechanism: `i49_stage_home` (subagents_e2e_test.rb:871) stages
  `Dir.mktmpdir("i49-e2e-home-")` for BOTH leg E and leg F; leg F's
  teardown bar `assert_i49_hygiene` (:947-950) asserts a GLOBAL glob
  `Dir.glob(Dir.tmpdir + "i49-e2e-*")` is empty. The parallel runner's
  shard law (round-robin over the sorted Klass#method list) can put leg E
  and leg F on DIFFERENT workers; when they overlap, F's assertion
  catches leg E's live scratch dir.
- Evidence (delivered tree): 4/4 parallel runs red on exactly this test;
  1708/1708 enumeration otherwise clean (0 errors, the 5 known skips;
  every other test green in every run). Worker logs of
  t84par-20261122-86002-wieaym prove the overlap: worker-1's filter
  includes `Tart::SubagentsE2ETest#test_leg_e_print_parent_intercom_shape`,
  worker-2's includes `…#test_leg_f_profiles_end_to_end`.
- A/B: base (repos/tart @ cf26f84, same measurement prefix) 3/3 green
  (1684 runs, 0F); serial runs of legs E and F in the delivered tree 3×
  each green, no leftovers. The +24 pins all sort before SubagentsE2E
  (same shard indices — +24 ≡ 0 mod 8), so they shifted worker
  wall-times, not the race's existence.
- Supervisor ruling (this session): (b) — the lane stays untouched; the
  delivered suite-par is recorded AS-IS (1 failure) with this entry; the
  root cure (scope the hygiene assert to the leg's own scratch prefix, or
  serialize E/F) is a driver-owned integrate commit AFTER the judge's
  verdict, proven A/B ×3, per the I51/I53 judge-fix-at-integrate
  precedent.

### Binding-condition folds (supervisor ruling items 1-3; census stays 24)

- NO ALIASING (condition 1): folded into
  `test_osc8_chat_frame_submits_transcript_link_rows` (two links, one
  frame, distinct hrefs at distinct (y,x)) and
  `test_osc8_link_span_carries_href_and_drops_url_suffix_when_capable`
  (two links in one converter row resolve independently). Registration is
  fresh-array-per-link-subtree by construction.
- RESOLUTION ORDER (condition 2): folded into
  `test_osc8_tool_call_rows_carry_file_url_href` — a registered decoy on
  the source span's modifiers array never overrides a field-carrying
  span; the array registry is the fallback channel only.
- BOUNDED REGISTRIES (condition 3): both registries WeakRef-keyed +
  `compare_by_identity`; compaction synchronous at every overlay
  evaluation; the deterministic prune (GC.start + sweep) folded into
  `test_osc8_overlay_geometry_epoch_change_reemits_all_visible`. Growth
  law: entries ≤ live link-bearing objects (the transcript holds them)
  plus dead-but-unGC'd renders since the last GC; compaction never
  resurrects and never retains a dead target.
- GEM-NEUTRALITY (condition 5): markdown.rb names neither RatatuiRuby nor
  any escape byte — the md-battery-hold gate green cold at this tree.

### Recorded under-emission residuals (cosmetic; zero wrong bytes)

Composition sites that rebuild spans (losing the object identity the
overlay matches on) make a link miss ONE frame's emission on the affected
row; departing links leave silently (Grounds §5, ruled):

- selection highlight: `reverse_cells` rebuilds all row spans
  (selection.rb:253-277, frozen);
- rail straddle: `clip_before_rail` rebuilds only the rail-covering span
  (viewport.rb:214+, frozen);
- flash row: `clip_spans` rebuilds only the trailing partial span
  (text.rb:197-215, frozen);
- jump-pill rows: `pill_row`/`pill_group_span` regroup every span
  (chat.rb:2149-2175; touchable but left untouched — minimal-touch);
- bg-panel markdown (skill/custom panels) bypasses `markdown_line`
  entirely (`Panel.panel_markdown_row`, transcript.rb:563, frozen).

### Scope correction caught by the frozen scope gate (fixed during build)

The first scope-gate run failed: `lib/tart.rb` carried the new requires —
**lib/tart.rb is NOT in the 17-path touch set** (an under-counted touch
surface in the plan's wiring, not in the lanes fence). Fix: the requires
moved into `lib/tart/tui.rb` (in the touch set): `require_relative
"capabilities"` + `require_relative "link_overlay"`; lib/tart.rb
restored byte-intact. All entry points load through lib/tart.rb →
tui.rb, verified. Re-run: SCOPE_OK.

### Additional PHASE 0 notes

- The `Suite#draw` emission ordering matches the gem's flush presentation
  (modifier SGR first, then fg) — verified live (§sgr).
- The tool-path cwd seam: pi threads the agent cwd into `linkPath`; the
  frozen tool-block builders don't thread one, so `tool_path_href`
  defaults to `Dir.pwd` (the launcher's cwd — pi's cwd semantic) with an
  injectable `cwd:` kwarg for the pins. Relative paths in real runs
  resolve against the launcher's cwd; absolute paths pass through.

## §pins

24 delivered pins, 0 superseded, all green standalone (verified 4×
including random-seed order changes):

| # | Pin | file:line |
|---|-----|-----------|
| 1 | test_capability_env_matrix_kitty_family_iterm_vscode_herdr | test/capabilities_test.rb:38 |
| 2 | test_capability_tmux_probe_letter_via_injected_probe | test/capabilities_test.rb:63 |
| 3 | test_capability_screen_and_unknown_terminals_stay_off | test/capabilities_test.rb:86 |
| 4 | test_capability_override_env_forces_on_and_off | test/capabilities_test.rb:100 |
| 5 | test_capability_cached_after_first_read | test/capabilities_test.rb:114 |
| 6 | test_capability_reset_seam_restores_detection | test/capabilities_test.rb:126 |
| 7 | test_osc8_overlay_emits_exact_bytes_for_entering_link_row | test/link_overlay_test.rb:29 |
| 8 | test_osc8_overlay_static_frame_emits_zero_bytes | test/link_overlay_test.rb:38 |
| 9 | test_osc8_overlay_row_move_reemits_at_new_y | test/link_overlay_test.rb:48 |
| 10 | test_osc8_overlay_geometry_epoch_change_reemits_all_visible | test/link_overlay_test.rb:62 |
| 11 | test_osc8_overlay_rebuilt_row_identity_reemits_at_new_width | test/link_overlay_test.rb:85 |
| 12 | test_osc8_overlay_wrapped_link_emits_fragment_per_row | test/link_overlay_test.rb:98 |
| 13 | test_osc8_overlay_positions_two_links_with_span_offsets | test/link_overlay_test.rb:122 |
| 14 | test_osc8_overlay_clips_link_text_to_row_width | test/link_overlay_test.rb:135 |
| 15 | test_osc8_file_url_letter_resolves_and_percent_encodes | test/link_overlay_test.rb:146 |
| 16 | test_osc8_tool_call_rows_carry_file_url_href | test/link_overlay_test.rb:161 |
| 17 | test_osc8_link_span_carries_href_and_drops_url_suffix_when_capable | test/markdown_test.rb:197 |
| 18 | test_osc8_link_fallback_bytes_held_when_capability_off | test/markdown_test.rb:214 |
| 19 | test_osc8_autolinks_and_titled_links_carry_href_when_capable | test/markdown_test.rb:226 |
| 20 | test_osc8_wrap_row_propagates_href_through_regrouping | test/render/text_test.rb:113 |
| 21 | test_osc8_edit_header_path_span_carries_file_url | test/render/edit_block_test.rb:282 |
| 22 | test_osc8_session_draw_emits_nothing_when_capability_off | test/tui_test.rb:256 |
| 23 | test_osc8_session_draw_overlays_visible_link_post_flush | test/tui_test.rb:275 |
| 24 | test_osc8_chat_frame_submits_transcript_link_rows | test/chat_test.rb:6213 |

Name-filtered legs (the executable `-e` forms; measurement prefix; each
verified 4× across random seeds):

- Leg A (the two NEW files):
  ```
  bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]);
    ["test/capabilities_test", "test/link_overlay_test"].each { |f| require_relative f if File.exist?("#{f}.rb") }'
  → 16 runs, 62 assertions, 0 failures, 0 errors, 0 skips
  ```
- Leg B (the five existing files):
  ```
  bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/osc8|capabilit/"]);
    %w[test/markdown_test test/render/text_test test/render/edit_block_test
       test/tui_test test/chat_test].each { |f| require_relative "#{f}.rb" }'
  → 8 runs, 22 assertions, 0 failures, 0 errors, 0 skips
  ```
- Gate leg: `OSC8_UNITS_OK runs=24 legs=16+8` (the frozen osc8-units gate
  green at this tree).

## §suite

Delivered arm (measured 4×; the exact lines from run 3, /tmp/t111-sp-par3.log):

```
COVERAGE_OK runs=1708 enum=1708
PARALLEL_FAIL runs=1708 assertions=12369 failures=1 errors=0 skips=5 workers=8 wall=41.5s
```

- 1708 = 1684 (base, measured) + 24 (the §g pins; def-grep census 6+10+3+
  1+1+2+1 = 24, `grep -cE 'def test_[a-z_]*(osc8|capabilit)'` per file).
- The single failure is D3 (§phase0) — `test_leg_f_profiles_end_to_end`,
  the pre-existing cross-worker scratch-glob race; every OTHER test green
  in all 4 runs; 0 errors; the 5 known skips intact.
- Absent arm (base, repos/tart @ cf26f84, same prefix, 3 runs):
  `PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0 skips=5
  workers=8 wall=36.2s / 35.9s / 33.6s` + `COVERAGE_OK runs=1684
  enum=1684`.
- The suite-par gate at this tree: gate body run as-is; its frozen 0F
  letter not met (D3). Everything else in the gate (the membership
  derivation want=1708, the PARALLEL/COVERAGE literal shapes, the
  wall-time budget 41.5s ≤ 150s) holds.

## §battery-hold

- Fixture sha: `4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883` (unchanged).
- 48-case filter at this tree:
  ```
  bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/md_battery/"]); require_relative "test/markdown_test"'
  → 48 runs, 48 assertions, 0 failures, 0 errors, 0 skips
  MD_BATTERY_HOLD_OK sha=4ecd9cc2 runs=48   (the frozen gate, green at this tree)
  ```
- The battery compares field-wise (text/fg/modifiers) and runs the OFF
  arm (test-helper force-off) — the converter's byte-identity to base is
  doubly held.

## §sgr

Live flush verification (build-time; raw pty capture via tmux pipe-pane —
the gem's real CrosstermBackend stream, xterm-256color + COLORTERM=
truecolor, 100×30):

- `:light_blue` + `:underlined` cell — the flush presents:
  `\e[4m\e[38;5;12;49m` (modifier diff FIRST, then SetColors;
  LightBlue → crossterm Blue → indexed 12; the trailing `;49` is the
  flush's bg-reset piggyback inside SetColors). Source mapping read:
  ratatui-crossterm-0.1.0/src/lib.rs:414-417 (LightBlue→Blue) +
  crossterm-0.29.0/src/style/types/colored.rs:140 (`Color::Blue →
  "5;12"`), attribute.rs Underlined = 4.
- `:accent` (`#a798d7`, the Theme hex) — the flush presents:
  `\e[38;2;167;152;215;49m` (RGB truecolor; 0xa7=167, 0x98=152,
  0xd7=215).
- The overlay's emission derives the SAME vocabulary, fg-only (the
  transcript's link cells ride the terminal-default bg; the write ends
  with `\e[0m`, so no bg state leaks):
  - `:light_blue`+`:underlined` → `\e[4m\e[38;5;12m`
  - `#a798d7` (`:accent`) → `\e[38;2;167;152;215m`
  - the chat transcript's markdown-link fg (Theme.md_fg(:light_blue) →
    md_link `#69add0`) → `\e[38;2;105;173;208m`
- The EXACT frozen emission literals the pins assert:
  - markdown link, overlay-level (`test_osc8_overlay_emits_exact_bytes…`,
    pins 7/9/10/11):
    `\e[1;5H\e[4m\e[38;5;12m\e]8;;https://pi.dev\e\pi\e]8;;\e\\e[0m`
  - two links (`…positions_two_links…`, pin 13):
    `\e[1;3H…\e]8;;https://one.dev\e\one\e]8;;\e\\e[0m` +
    `\e[1;11H…\e]8;;https://two.dev\e\two\e]8;;\e\\e[0m`
  - clip (`…clips_link_text…`, pin 14): `\e[1;4H…\e\cdef\e]8;;\e\\e[0m`
    (remaining width 4 from x=3 at epoch width 7)
  - Session#draw post-flush (pin 23): the same single-entry literal
    through the injected writer.
  - chat frame (pin 24): `\e[{y+1};6H\e[4m\e[38;2;105;173;208m\e]8;;
    https://pi.dev\e\pi\e]8;;\e\\e[0m` + `\e[{y+1};13H…\e]8;;
    https://docs.dev\e\docs\e]8;;\e\\e[0m` (COLORTERM=truecolor pinned
    in the pin for seat-independence).

## §mechanism

- **Capability seam** `lib/tart/capabilities.rb` (`Tart::Capabilities`,
  the frozen namespace): pi terminal-image.ts:50-175's hyperlinks arm —
  the detection matrix in pi's exact arm order (tmux→screen→herdr
  BEFORE the leak-prone kitty/iterm vars→kitty→ghostty→wezterm→warp→
  iterm→WT_SESSION→alacritty/vscode/zed→jediterm→windows→unknown→false),
  the tmux probe (`tmux display-message -p '#{client_termfeatures}'`,
  250 ms IO/wait budget — IO.popen + select/read_nonblock deadline loop,
  no Thread/Mutex; ANY error → false), `TART_HYPERLINKS=1|0` overriding
  everything (pi's final spread, :160), the cached capabilities HASH
  (`{images:, true_color:, hyperlinks:}` — ENTRY 9 additive), `reset!` +
  injectable probe.
- **Converter arm** `lib/tart/render/markdown.rb`: `Span` gains `href`
  (:44-53); the :link case (:1080-1107) — ON arm: children keep href on
  every fragment (nested em/strong/table/quote rebuilds propagate it:
  :875, :1017, :1130-1134 with href joined into the merge equality —
  no cross-href coalescing, :1141) and NO ` (href)` fallback span;
  OFF arm: byte-identical to base (the fallback + mailto comparison
  unchanged). The converter never emits an escape and never names the
  gem.
- **Wrap propagation** `lib/tart/render/text.rb`: `styled_row` (:56-65)
  carries `href` through the Markdown::Span regrouping;
  `span_row` (:160-172) re-registers rebuilt ratatui fragments via
  `LinkOverlay.copy_span_href`.
- **Carrier** `lib/tart/tui.rb` `markdown_line` (:591-607): per source
  span — href FIELD first, else the array-identity registry (crossing the
  frozen markdown_lines rebuild via the modifiers array the rebuild
  copies by reference); the resolution lands on the PRODUCED span object
  in the span registry (`LinkOverlay.record_span_href`). The requires
  live here too (lib/tart.rb byte-held).
- **Overlay** `lib/tart/link_overlay.rb` `TUI::LinkOverlay`: per-frame
  `emissions(rows, y0:, x0:, epoch:)` — walks the submitted rows in
  order, y = y0 + row index, x = x0 + cumulative `TUI.text_width`; every
  href-carrying span (identity lookup) yields one entry; the visible
  text is `Render::Text.clip_text`-clipped to the row's remaining width
  (epoch width − x); delta keyed on (row-object identity, y) with the
  PREVIOUS frame's key set (identity-compared pairs — no object_id/GC
  reuse hazard); an epoch (viewport width, height) change re-bases (all
  visible re-emit); departures leave silently. Emission bytes per entry:
  `\e[{y+1};{x+1}H` + SGR(modifiers then fg — the flush's order) +
  `\e]8;;{url}\e\\` + text + `\e]8;;\e\\` + `\e[0m`, sorted (y, x).
  `file_url` (the one URL helper): `File.expand_path(raw, cwd)` +
  byte-wise WHATWG path percent-encoding (unreserved set
  `[A-Za-z0-9\-._~!$&'()*+,;=:@/]` kept; space/%20, UTF-8 bytes, `#`%23,
  `?`%3F, `/` kept).
- **Session wiring** `lib/tart/tui.rb`: `Session#writer` (default
  `$stdout`, the osc52_copy idiom, flushed after), `submit_link_rows`,
  `draw` → after `RatatuiRuby.draw` returns, `emit_link_overlay`
  (capability-gated, submission-gated, epoch from `viewport_area`
  nil-safe [80, 24]).
- **Submission site** `lib/tart/render/chat.rb` `transcript_widget`
  (:2088-2121): after the jump-pill composition, the FINAL window rows go
  to `@session.submit_link_rows(window, y0: 0, x0: 0)` — gated on
  `Capabilities.hyperlinks?` (+ the duck-typed session guard); the
  transcript area is the fullscreen layout's TOP child → origin (0,0).
- **Tool-path un-cut** `lib/tart/render/file_blocks.rb` +
  `lib/tart/render/edit_block.rb`: `tool_path_href(args, cwd: Dir.pwd)`
  (capability-gated, raw path, nil when absent/empty/off) attached to the
  read call row (:113-116), the write call row (:172-177), and the edit
  header (:112-120); the DISPLAY stays today's shortened form.

## §diff-map

Porcelain (prefix-stripped, `git status --porcelain`) — EXACTLY the 17
touch paths, nothing else:

```
CHANGELOG.md                      lib/tart/render/chat.rb
lib/tart/capabilities.rb (NEW)    lib/tart/render/edit_block.rb
lib/tart/link_overlay.rb (NEW)    lib/tart/render/file_blocks.rb
lib/tart/tui.rb                   lib/tart/render/markdown.rb
test/capabilities_test.rb (NEW)   lib/tart/render/text.rb
test/chat_test.rb                 test/test_helper.rb
test/link_overlay_test.rb (NEW)   test/tui_test.rb
test/markdown_test.rb             test/render/text_test.rb
test/render/edit_block_test.rb
```

(Gemfile.lock untouched — the lock already records `4ad78c5`; no heal
needed. No `tmp/` or cache residue at report time.)

Frozen-neighbor discipline: the 18-row sha table re-verified at this
tree — the aggregate sha over all 18 neighbors is byte-identical to the
base tree's (`c63fe26a…` both) — and the frozen scope gate green:
`SCOPE_OK arm=lane neighbors=18 porcelain=clean`.

Per-file diff summaries:

- `lib/tart/capabilities.rb` (NEW, ~170 lines): the detection matrix +
  probe + override + cache/reset/inject.
- `lib/tart/link_overlay.rb` (NEW, ~230 lines): the two identity
  registries (WeakRef + compare_by_identity + synchronous sweep), the
  file-URL builder, the SGR derivation tables, the per-session delta
  overlay (Entry struct + emissions + compute).
- `lib/tart/tui.rb`: the two requires at the top; `markdown_line`'s
  carrier resolution (field → array registry → produced-span record);
  `Session` gains initialize/@link_overlay, writer accessor,
  submit_link_rows, the post-draw emit_link_overlay (private).
- `lib/tart/render/markdown.rb`: Span +href; the :link case rewritten
  (fresh child-modifiers array, capability branch, href registration);
  href threaded through quote_rows/table_cell_lines/merge_adjacent
  (href joins the merge equality)/split_rows.
- `lib/tart/render/text.rb`: styled_row +href; span_row + copy_span_href.
- `lib/tart/render/file_blocks.rb`: tool_path_href helper (with the
  gem-neutrality comment updated); read + write call rows attach href.
- `lib/tart/render/edit_block.rb`: header_rows attaches href (the I18
  cut un-cut comment).
- `lib/tart/render/chat.rb`: transcript_widget's submission block only.
- `test/test_helper.rb`: the `ENV["TART_HYPERLINKS"] ||= "0"` rail +
  `with_hyperlinks` (set/reset/restore).
- `test/capabilities_test.rb` (NEW), `test/link_overlay_test.rb` (NEW):
  the 16 §g pins + the detection-env scrub helper.
- `test/markdown_test.rb` (+3), `test/render/text_test.rb` (+1),
  `test/render/edit_block_test.rb` (+1), `test/tui_test.rb` (+2),
  `test/chat_test.rb` (+1): the 8 §g pins (the chat pin placed in the
  PUBLIC region — the file's `private` directive at :6246 would otherwise
  hide it from minitest discovery; caught because leg B ran 7/8).
- `CHANGELOG.md`: one Unreleased/Added entry (verbatim below).

Gate results at this tree / canonical:

| gate | at the lane worktree | canonical repos/tart (base tree) |
|------|----------------------|----------------------------------|
| osc8-units | GREEN `OSC8_UNITS_OK runs=24 legs=16+8` | n/a (0 runs at base = the declared RED) |
| marked-oracle | GREEN `MARKED_ORACLE_OK version=18.0.11 cases=19` | GREEN |
| md-battery-hold | GREEN `MD_BATTERY_HOLD_OK sha=4ecd9cc2 runs=48` | GREEN |
| scope | GREEN `SCOPE_OK arm=lane neighbors=18 porcelain=clean` | GREEN (base arm) |
| s19-rig | RED — the deep-path footer artifact (§concerns 2) | GREEN `S19_RIG_OK ec=0 continuations=present` |
| parity-sweep | RED on s16+s9 (the same artifact class; s2/s7/s10 GREEN) | GREEN `PARITY_SWEEP_OK 5/5` |
| suite-par | 1 failure = D3 (recorded as-is) | GREEN ×3 |
| wire-golden | BODY moves by cwd (the adjudicated same-path law) — §wire | GREEN `WIRE_GOLDEN_OK body+tools+params+session=exact` |

The deep-path artifact proof (independent of the lane): the BASE tree
copied to an equally deep real path
(`build/t111-probe/deep-a/b/c/tartbase`, zero lane changes) reproduces
the EXACT s19 footer divergence (`unknown-candidate` + 
`footer-provider-prefix`, pi truncates the long pwd with `…` and carries
the `(mock)` provider tag where tart's rows differ) — the artifact is
the frozen scenario letter at long tree paths, cured by the
canonical-path re-prove (the digest's D3-class law), never by lane work.

§wire (the same-path swap A/B for the wire-golden BODY literal):

- At the canonical repos/tart seat (base): `WIRE_GOLDEN_OK
  body+tools+params+session=exact` (BODY `25b2d9e9…`).
- At the lane worktree: BODY = `73b2fa15…` — moved ONLY by the cwd
  embedded in the request body (the I105 F9 same-path adjudication).
- Same-path swap proof: the base tree copied to
  `build/t111-probe/swap/wt` measured BODY `f6c8acf2…` TWICE (stable);
  the LANE tree copied to the SAME path measured BODY `f6c8acf2…` —
  IDENTICAL to base at the identical path. TOOLS `af3bf2d7…` exact at
  the lane tree directly; the parameters digest `d4cc39c6…` exact
  (PARAMS_OK); SESSION_GOLDEN_OK at the lane tree (all seven recorder
  digests byte-held). No OSC-8 byte enters the wire body (the gate runs
  TART_HYPERLINKS=0 and the hashes equal base).

## §changelog

The CHANGELOG "Unreleased" → "Added" entry, verbatim:

- **Markdown links and tool file paths render as OSC-8 hyperlinks when
  the terminal supports them (I111); today's printed-URL fallback is
  byte-intact otherwise.** The mechanism is the supervisor-ruled
  post-flush overlay (pi-shaped, Grounds §1 ruling A): the buffer renders
  link rows PLAIN — no OSC-8 byte ever enters a buffer cell — and after
  `RatatuiRuby.draw` returns, `TUI::Session#draw` writes each visible
  link's wrap (`CUP` + the span's SGR (the same color vocabulary the
  gem's flush presents, modifier-first) + `\e]8;;{url}\e\` + the clipped
  visible text + close + reset) to stdout, the `osc52_copy` direct-write
  idiom, injectable writer. The delta is keyed on (row-object identity,
  y) at a geometry epoch (the session viewport's size): static frames
  emit ZERO escapes, sweep-rebuilt rows re-emit at the new width's
  positions, any terminal-size change re-bases the emitted set, and
  departing links leave silently (a recorded residual stale-fragment
  bound). A new `Tart::Capabilities` seam ports pi
  `terminal-image.ts:50-175`'s hyperlinks detection verbatim (tmux
  `client_termfeatures` probe with a 250 ms IO/wait budget, the env
  matrix with herdr checked before the leak-prone kitty/iterm vars,
  unknown→false, `TART_HYPERLINKS=1|0` override beating everything,
  cached once, a `reset!`/inject seam); the module's shape takes ENTRY
  9's image arms additively. `Markdown::Span` gains `href` — when capable
  the ` (href)` fallback span is not appended, href survives the wrap
  regrouping, and the tool-path spans (read/write call rows, the edit
  header) carry the `file://` URL per pi `linkPath` (raw path resolved
  against the cwd, WHATWG percent-encoding; the ~ contraction stays
  display-only). Because the gem's span objects are frozen `Data` (no
  ivar channel) and the frozen transcript converter rebuild drops the
  href field, the carrier rides tart-only identity registries the Rust
  render never reads (converter link-modifiers arrays → href; produced
  span objects → href), compacted synchronously at every overlay
  evaluation. The chat surface submits its final transcript window rows
  to the session's overlay only when capable (capability-off: zero cost,
  zero bytes); test_helper pins `TART_HYPERLINKS=0` so every existing
  golden stays seat-independent, with the reset/inject seam forcing the
  ON arm in pins. No new runtime dependencies (stdlib only, `weakref`
  included); no gem/fork/upstream change.

STATUS: COMPLETE_WITH_CONCERNS (see §status: the D3 pre-existing flake recorded as-is per the supervisor ruling; the rig-gate deep-path artifact proven pre-existing by A/B; the wire-golden BODY's cwd law proven equal at the swapped identical path)

## Verdict

- **Mechanical post-flight (judge-run, cold):** `architect verify` PASS ×4
  (frozen sections untouched / no builder commits / report exists / in-bounds);
  freeze→HEAD diff on the arch file = ONE hunk (the Builder Report
  transcription, :1508 — every frozen region byte-untouched);
  `git -C build/I111-osc8-hyperlinks-core/wt log cf26f84..` EMPTY; porcelain =
  EXACTLY the 17 touch paths, no residue. Evidence transcribed (495 lines →
  464bfb51).

- **Frozen battery, run cold BY THE JUDGE at the lane worktree:**
  osc8-units GREEN `OSC8_UNITS_OK runs=24 legs=16+8`; marked-oracle GREEN
  (`18.0.11 cases=19`); md-battery-hold GREEN (`sha=4ecd9cc2 runs=48`);
  scope GREEN (`arm=lane neighbors=18 porcelain=clean`); suite-par RED with
  EXACTLY the D3 shape (`ARM=delivered new=24 want=1708`,
  `COVERAGE_OK runs=1708 enum=1708`,
  `PARALLEL_FAIL runs=1708 assertions=12369 failures=1 errors=0 skips=5
  wall=40.4s` — the 1 failure is `SubagentsE2ETest#test_leg_f_profiles_end_to_end`
  on the global `i49-e2e-*` hygiene glob catching a concurrent live scratch
  dir); s19-rig RED and parity-sweep RED on s16+s9 (s2/s7/s10 green) — the
  seat-path artifact class; wire-golden RED on BODY only
  (`73b2fa15…` vs canonical `25b2d9e9…`; TOOLS `af3bf2d7…` exact).
  Canonical seat (repos/tart @ cf26f84, judge-run cold): 7/7 carried gates
  GREEN; osc8-units the declared RED (0 runs) — the discriminating leg
  works.

- **Judge-independent reproductions of the three reds (all three confirmed
  pre-existing, NONE deliverable-caused):**
  - **D3**: the failing assertion is the frozen `assert_i49_hygiene` GLOBAL
    glob (subagents_e2e_test.rb — `i49_stage_home` stages
    `Dir.mktmpdir("i49-e2e-home-")` for BOTH legs E and F; the shard law can
    split them across workers). Judge-run serial legs E and F at the
    DELIVERED tree: green ×1 each, zero leftover scratch. Pre-existing
    cross-worker race, base-green by timing luck, delivered-red from the +24
    pins' wall-time shift (the pins sort before SubagentsE2E and +24 ≡ 0 mod
    8 — same shard indices). **Ruled per the McpTest-flake precedent
    (I105/I107): recorded, UNSCORED at the lane; the root cure is the
    driver-owned integrate commit (I51/I53 precedent), not applied here.**
  - **s19/parity**: the judge copied the PRISTINE base tree to an equally
    deep real path (zero lane changes) and re-ran the frozen s19 body →
    RED (ec=1), reproducing the lane-seat failure class; the canonical seat
    is GREEN (judge-run). Seat-path artifact — the frozen gates' own
    canonical-path re-prove law (the I110 D3 class).
  - **wire-golden BODY**: the judge ran the same-path swap A/B — the base
    tree and the LANE tree at the IDENTICAL path produce the IDENTICAL BODY
    digest (`955079f9…`) — the BODY moves only by the embedded cwd (the I105
    F9 law). TOOLS byte-exact at the lane directly (judge gate run); the
    parameters digest `d4cc39c6…` byte-exact at the lane (PARAMS_OK,
    judge-run); SESSION_GOLDEN_OK at the lane tree (the frozen probe,
    judge-run). No OSC-8 byte enters the wire body.

- **Disagreement rulings (each PHASE 0 item):**
  - **D1 (carrier impossibility) — MODIFY→ACCEPT the substitute.** The
    frozen OQ-4 "tart-owned ivar on the produced ratatui span" is IMPOSSIBLE
    as written: the judge reproduced the FrozenError live
    (`RatatuiRuby::Text::Span` is `Data.define` — frozen at construction;
    `Span.ancestors.include?(Data)` true). The ratified substitute —
    identity-keyed registries — preserves the ruling's underlying property
    (a tart-only side channel the gem's Rust render never reads) with
    minimal-touch breadth (no transcript.rb threading, no buffer scanning).
    The mid-build Hash-key collision defect is REAL and the fix VERIFIED in
    code: `WeakRef` delegates hash/== to the frozen-Data target, so a plain
    Hash WOULD alias value-equal spans; both registries are
    `compare_by_identity` with lookup as an alive-check identity scan
    (`ref.__getobj__.equal?(target)` — never a hash hit), in-place sweep —
    no wall-clock.
  - **D2 (frozen markdown_lines rebuild drops href) — ACCEPT.** Verified:
    `Transcript.markdown_lines` rebuilds spans without href (transcript.rb
    sha-row 1 of the scope table — byte-untouched, judge-verified empty
    diff); the modifiers array IS copied by reference; the array-identity
    registry crosses the rebuild; the resolution order (href FIELD first,
    array registry fallback only) is pinned in `TUI.markdown_line` and in
    pin 16 (a registered decoy never overrides a field-carrying span).
    Frozen files byte-untouched: transcript.rb/panel.rb/selection.rb/
    viewport.rb all empty-diff vs base.
  - **D3 (cross-worker hygiene race) — ACCEPT as adjudicated** (the
    supervisor docket): the lane stays as it stands, the delivered suite-par
    recorded AS-IS with 1 failure, unscored at the lane per the
    I105/I107 McpTest-flake precedent; the root cure (scope the hygiene
    assert to the leg's own scratch prefix, or serialize E/F) is the
    driver-owned integrate commit AFTER this verdict. The lane is NOT
    retried into green.
  - **Scope correction (requires moved lib/tart.rb → tui.rb) — ACCEPT.**
    lib/tart.rb is genuinely NOT in the frozen 17-path touch set (lanes
    fence); the requires live in tui.rb (in-set), lib/tart.rb byte-held
    (judge-verified empty diff), all entry points load through it.
  - **Tool-path cwd default (`Dir.pwd`, injectable `cwd:`) — ACCEPT.** pi's
    linkPath threads the agent cwd; the frozen tool-block builders thread
    none, so the launcher-cwd default IS pi's semantic; the letter is
    pinned via the injectable kwarg.
  - **Binding-condition folds — ACCEPT** (anti-aliasing into pins 17/24;
    resolution order into pin 16; bounded registries into pin 10's
    deterministic prune; gem-neutrality by the held battery sha). The census
    stayed EXACTLY 24.

- **The ruled overlay law's five binding conditions — each verified
  landed:**
  1. Capability-off default = zero code: chat.rb gates the submission on
     `Capabilities.hyperlinks?`; `emit_link_overlay` returns at the guard;
     pin 22 asserts ZERO bytes with a pending frame. Byte-level
     default-safety doubly held: the 48-case battery runs the OFF arm
     (sha held), the canonical rig battery green.
  2. I108 sweep re-emission named: pin 11 (rebuilt row identity re-emits at
     the new width) green; identity-keyed delta by construction.
  3. Computation-only pins against the injected writer: every overlay/
     session pin asserts against `StringIO`/`session.writer`; NO pty
     capture, NO sleep/wall-clock in the pin files (judge-grepped).
  4. Buffer::diff finding recorded owner-routed: Grounds §1 re-derived
     captures + §6 owner-routing in the frozen arch file; ZERO gem/fork/
     upstream files touched (no CellCmd anywhere in lib).
  5. Anti-stale posture declared: the geometry-epoch belt (pin 10) + the
     leave-silent residual bound recorded; the under-emission residual
     classes (selection-highlighted/rail-straddling/flash-clipped/
     jump-pill/bg-panel) recorded in the Builder Report with line claims
     judge-verified against the frozen files (reverse_cells :253,
     clip_before_rail :214, pill_row :2162, panel_markdown_row :563).

- **Frozen OQ rulings:** OQ-1 RATIFY (mechanism A + binding conditions
  frozen; B/C rejected — untouched). OQ-2 RATIFY D-SGR — the literals
  judge-verified against the gem's REAL Rust mapping (ratatui
  LightBlue→crossterm Blue→`"5;12"`; Underlined=4; accent `#a798d7`→
  `38;2;167;152;215`; md_link `#69add0`→`38;2;105;173;208`) — modifier
  SGR first then fg, matching the flush presentation, ending `\e[0m`.
  OQ-3 RATIFY (geometry-epoch belt + residual bounds). OQ-4 MODIFY (the
  ivar carrier superseded by the D1-ruled registry carrier — same
  minimal-touch intent). OQ-5 RATIFY (judge census grep 6+10+3+1+1+2+1 =
  24, zero strays; COVERAGE_OK 1708/1708 measured cold). OQ-6 RATIFY
  (helper force-off `ENV["TART_HYPERLINKS"] ||= "0"` + `with_hyperlinks`
  reset/restore; the gates' V-scrub run green).

- **Acceptance Criteria integrity** — frozen sections unchanged since
  freeze (`architect verify` PASS; the freeze→HEAD diff touches only the
  Builder Report section):

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | 6 capability pins green (leg A cold); pi's exact arm order; override beats all; cached; reset/inject; stdlib IO/wait probe; additive hash; no new deps | Spec 1 / AC1 | PASS |
| AC2 | 3 markdown pins + text pin green; battery 48/48 OFF-arm sha-held; markdown.rb gem-neutral (no name, no escape byte — judge-grepped); OFF arm byte-identical (merge equality degenerates at nil href); href survives styled_row/span_row regrouping | Spec 2 / AC2 | PASS |
| AC3 | 10 link_overlay + 2 session + 1 chat pins green (24 runs 0F/0E/0S, judge-run legs); frozen emission literal verified against the gem's flush vocabulary; delta/epoch/clip/fragment/multi-link all pinned; capability-off default-safe by construction (carrier per the D1/D2-ruled registry substitution) | Spec 3 / AC3 | PASS |
| AC4 | file-url letter pin + tool-call-rows pin + edit-header pin green; `file://` resolved-absolute + WHATWG percent-encoding verified in code; display untouched; OFF = today's bytes (nil-gated href) | Spec 4 / AC4 | PASS |
| AC5 | 1708/1708 enumeration, 0 errors, 5 known skips; EXACTLY 1 failure = D3 (pre-existing cross-worker race, proven NOT deliverable-caused, adjudicated unscored per the I105/I107 precedent — the frozen 0F letter is recorded as not met as-written, docketed); helper force-off; 18-row neighbor table byte-held; porcelain = 17 paths; fixture sha held | Spec 5 / AC5 | PASS (D3 adjudicated, unscored) |
| AC6 | marked-oracle green; the rig battery (s19 + 5-scenario parity + wire goldens) GREEN at the canonical seat (judge-run cold); the lane-seat reds proven pre-existing by judge A/B (pristine base at an equally deep path red; wire BODY identical at the same-path swap `955079f9…`; TOOLS/params/SESSION byte-exact at the lane directly) | Spec 6 / AC6 | PASS (canonical-path re-prove) |

- **Iteration — CONTINUE.** The single decisive reason: the diff is
  faithful to the ruled specification (the pi-shaped post-flush overlay,
  byte-verified against the gem's real presentation, frozen surfaces
  byte-untouched), all 24 pins green cold, and every gate red is a
  judge-independently-reproduced PRE-EXISTING class (the D3 cross-worker
  race — root cure driver-owned at integrate per the docket; the seat-path
  rig artifact; the cwd-law wire BODY) — none caused by the deliverable.
