# I112: terminal-images

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Grounds — I112 terminal-images (ENTRY 9 of the KB-port plan)

## §0 Entry, base, PHASE −1 verification

- ENTRY 9 of `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`
  (KB-port plan; standing context binding), iteration `terminal-images`
  (ordinal 112), ONE lane `core`, repo **tart**. The plan's ENTRY-9 letter:
  inline terminal images in tart's transcript — kitty family (incl. ghostty,
  wezterm, warp) + iterm2, per pi's own detection matrix
  (`terminal-image.ts:95-113`); image transmission (kitty APC + iterm2 OSC
  1337); placement in tool-result rendering (the read-image preview the
  user sees); the markdown `isImageLine` passthrough (`markdown.ts:328/:344`
  — lines already carrying an image escape sequence ride through, never
  re-wrapped). NOT URL fetching: markdown `![alt](url)` syntax stays
  outside this entry's letter (pi does not render it either). Image
  lifetime under scrolling is OWNER-RULED: **erase/redraw** (owner
  2026-11-21 — images do not live in the scrollback buffer; pi's exact
  erase/redraw mechanics grounded in §2 and frozen in the Specification
  and AC; alternative lifetimes are out).
- **Base = repos/tart @ `7ce2928` on the standing branch
  `project/ratatui-event-fd-seam`** (the I111 integrated tip `ca3d2b8` +
  the driver's D3+D4 test-infra integrate-fix; suite green ×3 at the
  harshest seat per the I111 index entry). The lane cuts from `7ce2928`;
  integration goes `--into project/ratatui-event-fd-seam`. NO PUSH (owner
  lands).
- **The fork override seat law (I109–I111, re-verified this session):** the
  Gemfile pins `github: jetpks/RatatuiRuby, branch: "event-fd-seam"`; the
  fork clone sits on `event-fd-seam` @ `4ad78c5` (committed, tree clean,
  never pushed — PRs jetpks/RatatuiRuby#1 + jetpks/tart#31 OPEN,
  owner-reviewing), and `Gemfile.lock` @ `7ce2928` already records the
  revision, so resolution requires the bundler local override
  `bundle config set --local local.ratatui_ruby <fork>` (present in
  `.bundle/config` this session; idempotent). Without it the pin resolves
  to the clean `10dd180` cache copy and tart cannot boot (`seam=false`,
  the I109 measurement). `Gemfile.lock` is tolerated BY NAME at the scope
  gate, never committed.
- **PHASE −1 cold verification this session (all at repos/tart @ `7ce2928`,
  override present):** parallel suite
  `env … TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → `PARALLEL_OK runs=1708 assertions=12369 failures=0 errors=0 skips=5
  workers=8 wall=40.7s` + `COVERAGE_OK runs=1708 enum=1708` (exactly the
  I111 delivered membership — the D4 cure changed no test bodies; 5 skips
  = the known 5S). Porcelain at spec time: `?? t[0-9] caches` only. The
  new-pin family token `termimg` matches **0** `def test_` names at base
  across the test tree (verified cold). Every gate body below ran COLD at
  base before the freeze (the stamp is the record).
- **Commit law (standing):** `export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` is LOAD-BEARING for
  every space-repo commit (gpgsign=true via ssh-keygen; without the agent
  every commit hangs).

## §1 The seam ENTRY 9 extends — `Tart::Capabilities` at `7ce2928`

- `lib/tart/capabilities.rb` (I111, landed) is the ONLY capability matrix
  this entry may extend (the plan's binding letter: "ENTRY 9 extends this
  seam with the image arms rather than building a second one"; the file's
  own comment: "ENTRY 9 (terminal images) extends this module's arms
  additively: the cache is a capabilities HASH, never a bare boolean, and
  the override parse is shared"). Its shape at `7ce2928`:
  `hyperlinks?` :27; `capabilities` :35 (the cached hash
  `{images: nil, true_color:, hyperlinks:}`); `reset!` :41; the injectable
  `probe` seam; `detect_capabilities` :65 with every arm in pi's order
  (:70-139); `parse_boolean` :127 (pi `parseBooleanCapabilityOverride`
  :142-145); the images value is `nil` in EVERY arm today (:123) — this
  entry's deliverable.
- **pi's images letter (oracle-v1.1.0,
  `repos/pi/packages/tui/src/terminal-image.ts`):**
  `detectCapabilitiesFromEnvironment` :70-139 — TMUX/TERM `tmux*` →
  `{images: null, …}` (:74-77, "Image protocols are unreliable under
  tmux"); TERM `screen*` → images null (:81-83); `herdr` → images null
  (:86-89, checked BEFORE the leak-prone vars); KITTY_WINDOW_ID / kitty →
  **`images: "kitty"`** (:91-93); ghostty → "kitty" (:95-97); wezterm →
  "kitty" (:99-101); Warp → "kitty" (:103-106); ITERM_SESSION_ID /
  iterm.app → **`images: "iterm2"`** (:108-110); WT_SESSION → null
  (:112-114); alacritty/vscode/zed → null (:116-118); jetbrains-jediterm
  → null (:120-122); Windows console → null (:125-133); unknown → null
  (:134-139). The **trueColor nuance**: the family arms and the
  jediterm/Windows arms hardcode `trueColor: true` (:92/:96/:100/:105/
  :109/:113/:117/:121/:130); the tmux/screen/herdr/unknown arms carry the
  `hasTrueColorHint` value (:79 — COLORTERM truecolor|24bit or
  TERM `-direct` suffix). tart today computes the hint value in EVERY arm
  (capabilities.rb:76/:123) — the family-arms hardcode is THIS entry's
  correction (the I111 file comment names it: "the windows/jediterm arms'
  hardcoded trueColor nuance is that entry's work").
  `detectCapabilities` :146-160 — the override env
  **`PI_IMAGE_PROTOCOL`** (tart's namespaced analog: `TART_IMAGE_PROTOCOL`):
  `"kitty"|"iterm2"` (after `toLowerCase`) forces the protocol; `"none"|`
  `"0"` forces null; anything else falls through to detection — the
  override beats the matrix, and composes independently of
  `PI_HYPERLINKS`/`TART_HYPERLINKS`.
- **The caps-determinism law (I111 digest, binding):** any gate or builder
  leg that boots REAL tart (rig children) scrubs the capability-detection
  env (the `V=` prefix — TERM_PROGRAM, TERMINAL_EMULATOR, KITTY_WINDOW_ID,
  GHOSTTY_RESOURCES_DIR, WEZTERM_PANE, ITERM_SESSION_ID, WT_SESSION,
  WARP_SESSION_ID, WARP_TERMINAL_SESSION_UUID) AND passes the rail kill
  switch. This entry adds the second rail var `TART_IMAGE_PROTOCOL=none`
  alongside `TART_HYPERLINKS=0` in every rig-bearing leg; in-suite legs
  rely on the test-helper force-off. **The D4 law (I111 integrate-fix,
  binding):** capability-rail env vars are SEAT_SCRUB_EXEMPT by design —
  `test/test_helper.rb:11`'s `ENV["TART_HYPERLINKS"] ||= "0"` is protected
  by `SEAT_SCRUB_EXEMPT` (:94, currently `%w[TART_TEST_JOBS TART_E2E_SPACE
  TART_HYPERLINKS]`); the new force-off
  `ENV["TART_IMAGE_PROTOCOL"] ||= "none"` MUST join the exempt list or the
  I104 require-time seat-scrub (:331-era) deletes it as a non-exempt
  TART_* key (the D4 mechanism: the force-off never works, benign seats
  mask it, a herdr/tmux seat goes 13-red).

## §2 pi's transmission, placement, and erase/redraw mechanics (the letter this entry ports)

All cites at `repos/pi/packages/tui/src/terminal-image.ts` @ oracle-v1.1.0
unless noted. tart's analog of pi's alt-screen fullscreen-redraw surface
is the ratatui frame loop + the I111 post-flush overlay idiom
(`Session#draw` writes escapes to stdout AFTER `RatatuiRuby.draw` returns,
tui.rb:346-353 at this base — the link overlay's proven shape).

- **`isImageLine` :207-219:** a line starting with (or containing)
  `\x1b_G` (kitty) or `\x1b]1337;File=` (iterm2). The markdown consumer:
  `markdown.ts:328` (wrap skip — an image line is pushed UNWRAPPED) and
  `:344` (margin skip — pushed UNPADDED, `contentLines.push(line);
  continue`). The alt-screen also never line-resets image lines
  (tui.ts:1417) and never composites over them (tui.ts:422).
- **`allocateImageId` :221-224:** random id in `[1, 0xffffffff]`.
- **`encodeKitty` :226-274:** params `a=T,f=100,q=2`, then `C=1` when
  moveCursor false, then `c={columns}`, `r={rows}`, `i={imageId}` as
  given; payload chunked at **4096** base64 chars: first chunk
  `\x1b_G{params},m=1;{chunk}\e\\`, middle `\x1b_Gm=1;{chunk}\e\\`, last
  `\x1b_Gm=0;{chunk}\e\\`; single-chunk payloads ride
  `\x1b_G{params};{data}\e\`.
- **The kitty erase commands :276-291:** `deleteKittyImage(id)` =
  `\x1b_Ga=d,d=I,i={id},q=2\e\\` (frees data); `deleteAllKittyImages` =
  `\x1b_Ga=d,d=A,q=2\e\\`; `deleteAllKittyPlacements` =
  `\x1b_Ga=d,d=a,q=2\e\\` (frees placements, retains data).
- **`encodeITerm2` :293-319:** `\x1b]1337;File={params}:{base64}\x07` with
  `inline=1`, `size=` (decoded byte length), optional `width={cells}`,
  `height=auto`, base64 `name=`, `preserveAspectRatio=0` only when
  disabled. The Image component passes `width={columns}, height="auto"`
  (image.ts:131-133).
- **Metadata registry + transmission generation :321-467:**
  `registerKittyImageMetadata` (columns, rows, widthPx, heightPx,
  imageId) with a 1000-entry bound; each registration bumps a
  `transmissionGeneration`; `getKittyImagePlacement` :422-456 builds the
  PLACEMENT-ONLY re-emit — `\x1b_Ga=p,q=2,{controls filtered to the
  placement keys i,p,x,y,w,h,X,Y,c,r,C,U,z,P,Q,H,V}\e\\` — and the
  `replacementLine` (the original transmission replaced by the placement
  command). `getKittyImagePlacementRows` :413-419 reads the covered row
  count without scanning the payload.
- **The erase/redraw law (pi's fullscreen surface,
  `tui-alt-screen.ts:1690-1770`):** a frame redraws images when
  `fullRedraw` (geometry change / first frame) or `imagesNeedRedraw` (any
  changed row that is or was an image line, tui-alt-screen.ts:1707-1711).
  Kitty: `deleteAllKittyPlacements()` then re-emit every visible image
  line — already-transmitted images re-emit as the PLACEMENT-ONLY command
  (prepareKittyScreen :428-479 swaps `replacementLine` in when the
  transmissionGeneration matches the cache); a full redraw with cached
  images uses `deleteAllKittyPlacements`, without them
  `deleteAllKittyImages`. iterm2: `\x1b[2J` + re-emit the full inline
  sequences (no placement protocol exists). Transmission cache bounds
  (tui-alt-screen.ts:78-80): at most **16 cached offscreen images / 32 MiB
  transmission bytes / 64 MiB estimated decoded bytes**; eviction (beyond
  the bounds, offscreen images first) emits `deleteKittyImage(id)`.
  Terminal stop deletes all kitty images (beforeTerminalStop :396-401,
  tui-alt-screen.ts). Images do NOT live in the terminal scrollback —
  the alt screen IS the whole visible surface, placements are re-derived
  per redraw (the owner's erase/redraw ruling is pi's own architecture).
- **Geometry :472-527:** `calculateImageCellSize` — scale to fit
  `maxWidthCells` (and optional maxHeightCells) at the CELL dimensions
  (`getCellDimensions`, default **9×18 px**, :41-48; the live cell-size
  query is `ESC[16t` consumed at tui.ts:1180-1195 — pi refines at runtime,
  defaulting 9×18), `columns = max(1, min(maxWidth, ceil(scaledWidthPx /
  widthPx)))`, `rows = max(1, ceil(scaledHeightPx / heightPx))`, and for
  kitty an aspect-optimizing pass (`chooseLessDistortedCellCount` :472-479)
  that may trade one row/column for less distortion.
  `calculateImageRows` :521-527 is the rows-only form.
- **Dimension sniffers :529-668:** PNG (signature + IHDR at :16/:20,
  BE u32), JPEG (marker scan 0xC0-0xC2, BE u16), GIF (LE u16 at :6/:8),
  WebP (VP8 / VP8L / VP8X forms). `getImageDimensions` :654-668 dispatches
  by mime; **bmp has no sniffer** (pi's Mime detects bmp; the dimensions
  stay unknown → null).
- **`renderImage` :670-730:** capability-gated (`!caps.images → null`);
  size = `calculateImageCellSize(…, optimizeAspectRatio: caps.images ===
  "kitty")`; kitty → registers metadata (when an imageId is given) and
  encodes with `moveCursor` passthrough; iterm2 → encodes inline with
  `width={columns}, height="auto"`. The Image component (image.ts:116-146)
  renders at `maxWidthCells = imageWidthCells` (the coding-agent setting,
  default **60 cells** — settings-manager.ts:59) and passes
  `moveCursor: false`.
- **The kitty PNG letter (image.ts:103-111):** pi TRANSCODES every
  non-PNG to PNG for kitty (`toPng`, the photon native dep) because
  `f=100` is PNG-only. tart has no transcoder and the no-new-deps law
  stands → the frozen deviation below (§4).
- **`imageFallback` :750-762:** `[Image: {parts}]` where parts =
  the `~/`-shortened filename (OSC-8 `file://`-linked when hyperlinks
  capable AND the path absolute), `[mime]`, and `WxH` when dimensions
  are known — truncated to width by the caller (image.ts:152-160).

## §3 Where the image rides in pi's tool-result rendering (the placement surface)

- pi's read tool returns an IMAGE content block alongside the text note
  (read.ts:130-150: `[text: "Read image file [mime]", image: {data,
  mimeType}]`); the ToolExecution component renders every result image
  block as an Image component AFTER the text content
  (tool-execution.ts:344-381: spacer + image, cached per source identity),
  GATED on `caps.images && showImages` (:347), at `imageWidthCells`
  (default 60). The component's lines letter (image.ts:116-146): kitty →
  the transmission line + (`rows - 1`) EMPTY lines (the row reservation);
  iterm2 → (`rows - 1`) empty lines + a final `\x1b[{rows-1}A` + sequence
  line (cursor up then image); fallback → the truncated imageFallback row.
- **pi's write tool has NO image content** (verified cold:
  `packages/coding-agent/src/core/tools/write.ts` contains zero image
  references) — the "read/write image previews" of the plan's prose
  resolve to the READ tool's result blocks plus clipboard/user
  attachments, which are NOT this entry's surfaces. The frozen placement
  surface is the READ tool block.
- **tart's side channel already exists (I57/I102):** the read tool
  detects the image via the ENTRY-1 mime sniff (`Mime.detect_from_file`,
  read.rb:67-68 — the sniff itself is FROZEN by this entry's constraints)
  and records `{image: {mime_type:, bytes:, path:}}` in `@details`
  (read.rb:76-82); the details ride the recorded/replayed tool Message
  (agent/chat.rb:295-298/:729-735) and the transcript replays them
  (transcript.rb:382-386). The read BLOCK builder today IGNORES details
  (transcript.rb:866-875: the READ arm passes only `args, result,
  viewport_width`), and `FileBlocks.read_block_rows` (file_blocks.rb:54)
  renders call rows + (expanded) result text + error — the result text
  for an image read is the note `"Read image file [image/png]"`
  (read.rb:81), which is today's OFF-arm byte shape.

## §4 tart's seams today (all line numbers measured at `7ce2928`)

- `lib/tart/tui.rb` — `Session#draw` :346-353 (the post-flush overlay
  hook: `RatatuiRuby.draw(widget)` then `emit_link_overlay`); the
  injectable `writer` :339; `submit_link_rows` :356-359 (the chat
  surface's per-frame row submission, capability-gated at the caller);
  `emit_link_overlay` :365-380 (the capability/submission gates + the
  geometry epoch); `TUI.markdown_line` :642+ (the SINGLE
  `Render::Markdown::Span`-row → ratatui Line conversion — the I111 href
  carrier resolution lives here); `TUI.run` :507-537 (the terminal
  acquire/restore pair — the exit-cleanup seam: the ensure path restores
  the terminal; pi's beforeTerminalStop letter deletes kitty images at
  stop). `osc52_copy` :700 (the direct-write idiom).
- `lib/tart/link_overlay.rb` (I111, a FROZEN NEIGHBOR of this entry) —
  the WeakRef identity-registry carrier pattern (`.compare_by_identity`,
  synchronous compaction, `file_url`), the per-session delta state, the
  SGR/color code tables, and the geometry-epoch law. The image overlay is
  its sibling, NOT its edit.
- `lib/tart/render/chat.rb` — `transcript_widget` :2088-2119: builds the
  FINAL window rows (selection highlight → rail → flash → jump pill) and
  submits them at :2116-2117 when `Capabilities.hyperlinks?`; the
  transcript area is the fullscreen layout's TOP child — screen origin
  (0, 0).
- `lib/tart/render/file_blocks.rb` — `read_block_rows` :54-77 (the read
  block: blanks, call rows, result/error rows, closing pad);
  `read_call_rows` :160; `tool_path_href` :206-213 (the capability-gated
  `file://` helper — the fallback row's filename link reuses it);
  `wrapped_call_rows` :124-140 (the call-row wrap family).
- `lib/tart/render/transcript.rb` — `markdown_lines` :540-551 (the
  markdown row pipeline: `Render::Markdown.rows` → `Text.wrap_row` →
  the themed re-span → `Panel.padded_row`; the re-span DROPS unknown
  fields — the passthrough anchor must special-case here);
  `tool_block_builder` :866-875 (the READ arm must thread `details`);
  the sweep registration discipline (I105/I108 — every scrollback
  family's rows re-derive at any width; tool blocks are a registered
  family, so resize re-derives the image reservation automatically).
- `lib/tart/render/markdown.rb` — `Span` :44-49 (`text/fg/modifiers/bg/
  href`; the vocabulary takes fields additively — `href` is the I111
  precedent); `Render::Markdown.rows` :100+ (`blocks` + `render_block`);
  the converter already consults `Capabilities.hyperlinks?` at the :link
  case (:1091) — the capability-gated-anchor precedent.
- `lib/tart/render/text.rb` (a FROZEN NEIGHBOR) — `wrap_row` :44-54:
  rows whose visible text fits pass through UNCHANGED (`return [row] if
  row.empty? || … <= width`) — a zero-width anchor row never enters the
  `styled_row` regrouping (:56-61, the field-dropping hazard the I111
  href law fixed for href); no text.rb change is needed for a
  zero-visible-width passthrough anchor.
- `lib/tart/tools/read.rb` + `lib/tart/tools/support/mime.rb` — FROZEN
  by this entry's constraints (the ENTRY-1 port; the details side channel
  is the contract this entry consumes; `auto_resize_images` is the
  recorded parity placeholder — the port sends original bytes).
- `test/test_helper.rb` — the rail :11 (`ENV["TART_HYPERLINKS"] ||=
  "0"`), `SEAT_SCRUB_EXEMPT` :94, the capability inject convenience :39+.
- The `$stdout`-swap injected-writer precedent: test/tui_test.rb:242-250
  (`test_osc52_copy`); the I111 overlay pins' shape (computation + bytes
  against an INJECTED writer — no pty capture, no wall-clock) is this
  entry's pin discipline.

## §5 The frozen design (this entry's ruling, grounded in §2)

The ratatui buffer cannot carry escape sequences (cells), and the I111
measurement (ratatui-core `Buffer#diff`, Grounds §1 of I111) already
proved buffer-carried multi-byte sequences break the diff — so the image
mechanism is the I111 post-flush overlay's sibling, and the OWNER's
erase/redraw ruling maps onto it naturally:

- The BUFFER renders the image region as BLANK reserved rows (the tool
  block) or a single blank row (the markdown passthrough) — ZERO escapes
  in any buffer cell, zero escapes persisted in scrollback state (the
  registry holds the anchor metadata, the transmission cache holds the
  encoded bytes; both are per-session render state, never transcript
  content).
- `Session#draw`, after the link overlay, walks the submitted window rows
  and emits image escapes through the SAME injectable writer. Kitty:
  transmit once per content generation, re-place with placement-only
  commands; any frame whose visible anchor set changed (identity moved,
  entered, departed, geometry epoch changed, generation changed) emits
  `deleteAllKittyPlacements` first, then re-places every visible anchor.
  iterm2: re-emit the CACHED encoded sequence at the new (y, x) (no
  re-encode, no re-base64); erase happens by construction — iterm2 inline
  images are in-flow cells, and any departure moves/rewrites the rows
  under them (the ratatui diff), while kitty placements float and REQUIRE
  the explicit delete (this asymmetry is pi's own, §2).
- A static frame (identity-, position-, geometry-, generation-stable)
  emits ZERO bytes — the I111 delta law, carried.

**The recorded deviations (bounded, itemized — the judge reads them):**

- D-PNG-ONLY-KITTY: pi transcodes every non-PNG image to PNG for kitty
  (photon, a native dep); tart transmits PNG (f=100) only — JPEG, GIF,
  WebP, and BMP images render the fallback row on kitty-family
  terminals. iterm2 takes every ENTRY-1 mime type inline (iterm2 decodes
  itself; pi's letter sends the original mimeType there). Reason: the
  no-new-deps law; ENTRY 10's re-pin re-prices the transcode.
- D-NO-CELL-QUERY: pi refines the cell dimensions at runtime via the
  `ESC[16t` response (tui.ts:1180-1195); tart FREEZES the default 9×18 px
  (pi's own default) with an injectable setter. Reason: the live query
  rides the input path (the fd seam) with response-interleaving risk;
  the 9×18 default is pi's shipped fallback and aspect error is bounded
  by kitty's cell-fit scaling. PHASE 0 surface.
- D-FALLBACK-ONLY-CAPABLE: pi renders the imageFallback row on
  null-protocol terminals; tart's OFF arm must be TODAY'S bytes exactly
  (the entry's own acceptance letter + the goldens law) — the fallback
  row renders ONLY when images are capable but the specific image is not
  transmittable (kitty + non-PNG, or over the byte cap).
- D-CAP: pi caps only the offscreen cache (16/32 MiB/64 MiB); tart
  additionally caps INLINE TRANSMISSION at 8 MiB raw file bytes (base64
  ≈10.7 MiB, under pi's 32 MiB cache bound) — above the cap the
  fallback row renders. Reason: the plan's allocation-bounded letter ("no
  base64 of unbounded payloads on the render path") — the base64 happens
  once per generation, never per frame, and is bounded outright.
- D-HEADER-READ: the dimension sniffers read at most the first 64 KiB of
  the file (pi scans the whole decoded buffer; a malicious EXIF-laden
  JPEG would otherwise scan unbounded). Bounded parse, same letter.
- D-PASSTHROUGH-GATED: pi's markdown isImageLine passthrough is
  capability-agnostic (its lines are strings); tart's converter gates the
  passthrough production on `Capabilities.images?` so the OFF arm is
  byte-identical for EVERY input, goldens or not.
- D-UNDER-EMISSION (carried residual, the I111 class): anchors under the
  selection highlight / rail / flash / jump-pill composition are rebuilt
  rows — identity-lost for that frame, not placed (cosmetic, zero wrong
  bytes; the same under-emission residual class I111 recorded).

## §6 Open questions for the judge (frozen)

- OQ-1: ratify the post-flush image-overlay mechanism (§5) and the
  erase/redraw delta law as the owner ruling's faithful port (kitty
  delete-placements-then-replace per changed frame; iterm2 cached
  re-emit; static frames zero bytes).
- OQ-2: ratify the seven §5 deviations (D-PNG-ONLY-KITTY, D-NO-CELL-QUERY,
  D-FALLBACK-ONLY-CAPABLE, D-CAP, D-HEADER-READ, D-PASSTHROUGH-GATED,
  D-UNDER-EMISSION) as bounded, itemized, and necessary.
- OQ-3: ratify the pin census (28 §g names, EXACTLY) and membership
  1708 + 28 = **1736** (any other number is drift — itemize-and-defend).
- OQ-4: ratify the rail law extension: `TART_IMAGE_PROTOCOL` joins
  `TART_HYPERLINKS` in the helper force-off AND `SEAT_SCRUB_EXEMPT` (the
  D4 law), and every rig-bearing gate leg passes
  `TART_IMAGE_PROTOCOL=none` alongside `TART_HYPERLINKS=0`.
- OQ-5: ratify the touch set (15 paths, §Specification lanes fence) —
  in particular that `lib/tart/render/transcript.rb` (frozen neighbor
  in I111) now moves INTO the touch set (the details threading + the
  passthrough row special-case), while `lib/tart/render/text.rb` and
  `lib/tart/link_overlay.rb` stay frozen neighbors.
- OQ-6: ratify D-no-rig-scenario (gate economy, the I111 precedent): the
  carried rig/wire battery proves the OFF arm's byte-identity; the ON arm
  is carried by deterministic injected-writer pins; live decode on
  kitty/ghostty is the owner's own check (the ENTRY's "kitty + ghostty
  owner-side; iterm2 via CI/probe where feasible" is an owner-side
  verification surface, not a frozen gate).

## Specification

## Specification — I112 terminal-images

## Objective

Inline terminal images in tart's transcript (owner ruling 2026-11-21:
kitty/iterm2/ghostty — and pi's own matrix maps ghostty, wezterm, and
warp onto the kitty protocol, terminal-image.ts:95-113, so the kitty
family + iterm2 IS the full ask). The mechanism is the I111 post-flush
overlay's sibling (Grounds §5): the ratatui buffer renders image regions
as BLANK reserved rows; `Session#draw` writes the image escapes to the
session's writer AFTER `RatatuiRuby.draw` returns, erase/redraw per the
owner's lifetime ruling (images never live in the scrollback buffer;
Grounds §2). `Tart::Capabilities` gains the images arm (the ENTRY-8
extension point — no second matrix); the read tool block renders the
image preview from the I57 details side channel; the markdown converter
passes image-escape lines through as anchors. NOT URL fetching — markdown
`![alt](url)` syntax stays outside the letter. This closes the I68
frozen-exclusion list's "images" row (the last consumed entry; latex
stays the cut backlog item).

## The contract, part by part

**1. The capability seam's images arm — `lib/tart/capabilities.rb`
(extend the I111 module; ONE namespace, no second matrix).**

- `images?` → `"kitty"`, `"iterm2"`, or `nil` — the CACHED first-read
  value from the existing capabilities hash (:35); the hyperlinks arm,
  the override parse, the probe seam, and `reset!` stay byte-held in
  behavior.
- The arm values land per pi `terminal-image.ts:70-139` (Grounds §1):
  tmux arm / screen / herdr / WT_SESSION / alacritty-vscode-zed /
  jetbrains-jediterm / Windows console / unknown → `images: nil`
  (byte-held); KITTY_WINDOW_ID / kitty → `"kitty"`; ghostty →
  `"kitty"`; wezterm → `"kitty"`; Warp → `"kitty"`; ITERM_SESSION_ID /
  iterm.app → `"iterm2"`.
- **The trueColor family hardcodes** (the I111 file comment's named
  residue): the kitty/ghostty/wezterm/warp/iterm/WT_SESSION/
  alacritty-vscode-zed/jetbrains-jediterm/Windows-console arms return
  `true_color: true` (pi :92-:130 hardcodes true); the tmux/screen/
  herdr/unknown arms keep the `hasTrueColorHint` value (pi :79).
- The override env **`TART_IMAGE_PROTOCOL`** (pi `PI_IMAGE_PROTOCOL`,
  :151-156): `"kitty"`/`"iterm2"` (case-insensitive) force the protocol;
  `"none"`/`"0"` force nil; anything else/absent falls through to
  detection. It beats the matrix and composes independently of
  `TART_HYPERLINKS`.
- Stdlib only; no Thread/Mutex/CV; the module comment's ENTRY-9 contract
  (cached hash, shared override parse) is now discharged in kind.

**2. The transmission module — `lib/tart/terminal_images.rb` (NEW),
`Tart::TerminalImages` (pure functions + module state; never named by
`render/markdown.rb`'s output bytes).** Port of terminal-image.ts's
protocol letter (Grounds §2):

- `image_escape_line?(line)` — pi `isImageLine` :207-219: the line
  starts with (fast path) or contains (slow path) `\e_G` or
  `\e]1337;File=`.
- `encode_kitty(data_b64, columns:, rows:, image_id:, move_cursor:
  false)` — pi :226-274: `a=T,f=100,q=2` + `C=1` (moveCursor false) +
  `c=` + `r=` + `i=`; 4096-char base64 chunking, `m=1` first/middle and
  `m=0` last chunks, each `\e_G…\e\\`; single-chunk rides one command.
- The erase commands — `delete_kitty_image(id)` (`a=d,d=I,i=,q=2`),
  `delete_all_kitty_images` (`a=d,d=A,q=2`),
  `delete_all_kitty_placements` (`a=d,d=a,q=2`), pi :276-291 byte-exact.
- `kitty_placement(sequence)` — pi `getKittyImagePlacement` :422-456 over
  the registered metadata: the placement-only command
  `\e_Ga=p,q=2,{controls filtered to the placement keys}\e\\` + the
  covered row count. Registration (`register_kitty_metadata`,
  pi :349-357): imageId, columns, rows, widthPx, heightPx, a
  transmission generation counter, the 1000-entry bound.
- `encode_iterm2(data_b64, columns:, name: nil)` — pi :293-319 +
  image.ts:131-133: `inline=1`, `size=` (decoded byte length),
  `width={columns}`, `height=auto`, optional base64 `name=`; the
  terminator is BEL (`\x07`).
- `image_dimensions(path, mime_type)` — the four pi sniffers (:529-668)
  over a BOUNDED 64 KiB header read (D-HEADER-READ): PNG (signature +
  IHDR BE u32 at 16/20), JPEG (0xC0-0xC2 marker scan, BE u16),
  GIF87a/89a (LE u16 at 6/8), WebP (VP8/VP8L/VP8X). bmp → nil (pi has
  no bmp sniffer). Dimensions feed the geometry + the fallback row.
- `cell_dimensions` / `cell_dimensions=` — the pi `getCellDimensions`/
  `setCellDimensions` seam (:41-48), default `{width_px: 9, height_px:
  18}` (D-NO-CELL-QUERY).
- `calculate_cell_size(dims, max_width_cells, max_height_cells: nil,
  optimize_aspect: false)` — pi :481-519 EXACTLY, incl.
  `choose_less_distorted_cell_count` (:472-479); `calculate_rows` is the
  rows-only form (:521-527).
- `crop_placement_rows(metadata, visible_rows)` — pi `cropKittyImageLine`
  :458-470 arithmetic: `source_y = floor(height_px * hidden /
  rows)`, `source_end = ceil(height_px * (hidden + visible) / rows)`,
  `h = max(1, min(height_px, source_end) - source_y)`, `r = visible`
  (tart's window clips at the BOTTOM edge only — hidden = 0; Grounds §5).
- `fallback_row(image_details, width, cwd: Dir.pwd)` — pi
  `imageFallback` :750-762: `[Image: {parts}]` with the `~/`-shortened
  filename (an OSC-8 `file://` span via `LinkOverlay.file_url` when
  `Capabilities.hyperlinks?` and the raw path absolute —
  `tool_path_href`'s letter), `[mime]`, `WxH` when dimensions are known;
  clipped to width (pi `truncateToWidth`, image.ts:152-160).
- The inline byte cap **8 MiB raw** (D-CAP): exported as a constant; the
  callers gate transmission on it.

**3. The tool-block placement — `lib/tart/render/file_blocks.rb` +
`lib/tart/render/transcript.rb` (details threading).**

- `tool_block_builder`'s READ arm (transcript.rb:873-874) threads
  `details` into `read_block_rows` (the I57 side channel; the replay
  path already carries it, transcript.rb:382-386).
- `read_block_rows` (file_blocks.rb:54-77), when
  `Capabilities.images?` AND the result's `details[:image]` exists AND
  the result is not an error: after the result rows (both collapsed and
  expanded — pi's Image component renders independently of the text
  cap, tool-execution.ts:344-381), append the image region —
  - dimensions via `TerminalImages.image_dimensions` (the raw path from
    `details[:image][:path]`, the mime from `[:mime_type]`); the
    reservation `rows = calculate_rows(dims, min(60, content_width))`
    (pi's `imageWidthCells` default 60, settings-manager.ts:59; the
    width is the panel content width);
  - kitty + PNG + bytes ≤ the 8 MiB cap → `rows` BLANK panel rows
    (`Panel.panel_blank_line(width, bg)`), the FIRST of them registered
    as the image anchor (the registry carries the anchor spec: the raw
    path, mime, bytes, dimensions, the placement x offset =
    `Panel::OUTPUT_PAD`'s length, and the reserved row count);
  - iterm2 + any ENTRY-1 mime + bytes ≤ cap → the same reserved shape;
  - otherwise (kitty + non-PNG, or over cap, or unknown dimensions on
    kitty) → the `fallback_row` rows instead (D-PNG-ONLY-KITTY +
    D-FALLBACK-ONLY-CAPABLE; dims absent → the mime-only fallback
    shape);
  - the result text note (`"Read image file [mime]"`) STAYS in every
    arm (pi renders the note AND the image; the OFF arm is today's
    bytes).
- The OFF arm (`images?` nil): `read_block_rows` output is BYTE-IDENTICAL
  to today's for every input (no reservation, no fallback row, no
  registration).
- The reserved rows re-derive at any width through the existing sweep
  registration (the tool block is a registered family — I105/I108; no
  new registration machinery).
- The PENDING read block never reserves (no result exists; pi renders the
  call alone, transcript.rb:891).

**4. The markdown passthrough — `lib/tart/render/markdown.rb` +
`lib/tart/render/transcript.rb`.**

- `Markdown::Span` gains `image` (default nil; the raw escape-sequence
  line it carries — additive, the `href` precedent).
- `Markdown.rows`' block production: a source line matching
  `TerminalImages.image_escape_line?` becomes an `[:image_line, line]`
  block — ONLY when `Capabilities.images?` (D-PASSTHROUGH-GATED; OFF →
  the line parses as today, byte-identical). `render_block` emits
  `[Span.new(text: "", image: line)]` — zero visible width, so
  `Text.wrap_row` passes the row through UNCHANGED (text.rb:44-54's
  fits-in-width arm; NO text.rb change).
- `Transcript.markdown_lines` (transcript.rb:540-551): a row carrying an
  image span becomes the ANCHOR row — it bypasses the themed re-span
  map and `Panel.padded_row` (pi markdown.ts:344: no margins), producing
  an UNPADDED line through `TUI.markdown_line`, which registers
  (produced Line → sequence) in the image anchor registry. The anchor
  reserves exactly ONE row (pi's markdown passthrough reserves none —
  the image floats over the rows below; pi markdown.ts:328).
- The converter itself never emits an escape; `markdown.rb` stays free of
  the gem's name (the md-battery-hold gate scans).

**5. The overlay — `lib/tart/image_overlay.rb` (NEW),
`Tart::ImageOverlay` + the `Session#draw` emission + the chat
submission.**

- **The anchor registry** (the LinkOverlay carrier pattern, frozen
  neighbor): a WeakRef identity map (produced Line → anchor spec),
  `compare_by_identity`, synchronous compaction at every evaluation —
  the I111 growth law carried. `TUI.markdown_line` records passthrough
  anchors; `FileBlocks` records the tool-block anchor (spec + x offset
  + reserved rows).
- **The chat submission** (chat.rb:2116-2117's sibling): when
  `Capabilities.images?` and the session answers it, submit the SAME
  final window rows via a NEW additive seam `submit_image_rows(rows,
  y0:, x0:)` (the `submit_link_rows` seam and its frozen pins stay
  byte-held).
- **`Session#draw`** (tui.rb:346-353): after `emit_link_overlay`, the
  image overlay flush — capability-gated, submission-gated, through the
  SAME injectable writer. Entries: walk the submitted rows in order;
  every registered row yields an anchor entry at y = y0 + index (the
  reserved count from the spec; the passthrough count 1), x = x0 + the
  registered offset (the tool block's content pad; 0 for passthrough).
- **The delta (erase/redraw, the owner ruling frozen as the AC law):**
  the per-session state is {last epoch, last visible anchor set
  (identities → y, rows, generation), the transmission cache}. A frame
  is STATIC — emits ZERO bytes — when the visible anchor set, the
  geometry epoch (the session viewport's width/height, the I111 epoch
  law), and every generation are unchanged. Any change (anchor
  entered/departed/moved, epoch changed, generation changed):
  - kitty: emit `delete_all_kitty_placements` FIRST (pi
    tui-alt-screen.ts:1734-1739's letter), then per visible anchor in
    (y, x) order `\e[{y};{x}H` + the TRANSMISSION (first sighting of
    this content generation) or the PLACEMENT-ONLY command
    (`\e_Ga=p,q=2,C=1,c=,r=,i=\e\\` — the filtered-control letter,
    §2/contract-2). A bottom-clipped anchor places with the CROPPED r/y/h
    (contract-2's crop arithmetic, visible rows only).
  - iterm2: emit `\e[{y};{x}H` + the CACHED encoded sequence per visible
    anchor (no re-encode — D-CAP bounds the cache; erase is by
    construction, Grounds §5).
- **The transmission cache:** keyed on the anchor spec's content
  identity (`[path, bytes, mime]`), value {imageId (random, pi :221-224),
  encoded sequence, generation}. Bounds: at most **16 cached
  transmissions / 32 MiB transmission bytes / 64 MiB estimated decoded
  bytes** (pi tui-alt-screen.ts:78-80); eviction (offscreen generations
  first) emits `delete_kitty_image(id)`. The base64 happens ONCE per
  generation — never per frame (the allocation-bounded letter).
- **The exit cleanup** (pi beforeTerminalStop :396-401): `TUI.run`'s
  ensure path (tui.rb:507-537, BOTH arms), before the terminal restore,
  best-effort emits `delete_all_kitty_images` through the session's
  writer when images were ever capable (guarded to never raise).
- Capability-off → neither the submission nor the overlay ever runs
  (zero cost, zero bytes); no wall-clock anywhere in the module.

**6. The test rail — `test/test_helper.rb` + the pin census.**

- The helper gains `ENV["TART_IMAGE_PROTOCOL"] ||= "none"` beside the
  I111 force-off (:11) and the key joins `SEAT_SCRUB_EXEMPT` (:94 — the
  D4 law); the inject convenience covers the images arm.
- **§g — the frozen pin census (EXACTLY these 28 names; extra pins need
  a PHASE 0 entry, a missing name is a defect):**

  - `test/capabilities_test.rb` (+4):
    `test_termimg_capability_matrix_images_kitty_family_iterm2_null`,
    `test_termimg_capability_override_env_forces_protocol_and_none`,
    `test_termimg_capability_images_share_cached_hash_and_reset`,
    `test_termimg_capability_true_color_family_hardcodes`.
  - `test/terminal_images_test.rb` (NEW, 8):
    `test_termimg_is_image_line_matches_kitty_and_iterm2_sequences`,
    `test_termimg_encode_kitty_letter_params_and_chunking`,
    `test_termimg_kitty_erase_commands_image_placements_all`,
    `test_termimg_encode_iterm2_file_letter_params`,
    `test_termimg_dimensions_png_jpeg_gif_webp_sniffers`,
    `test_termimg_calculate_cell_size_and_rows_letter`,
    `test_termimg_crop_visible_rows_arithmetic`,
    `test_termimg_fallback_row_bytes_and_link_when_capable`.
  - `test/image_overlay_test.rb` (NEW, 12):
    `test_termimg_overlay_transmits_once_then_places_per_change`,
    `test_termimg_overlay_static_frame_emits_zero_bytes`,
    `test_termimg_overlay_scroll_erases_and_replaces_at_new_y`,
    `test_termimg_overlay_geometry_epoch_rebases_visible_set`,
    `test_termimg_overlay_departed_anchor_leaves_silently`,
    `test_termimg_overlay_bottom_clip_crops_kitty_placement`,
    `test_termimg_overlay_iterm2_reemits_cached_sequence`,
    `test_termimg_overlay_byte_cap_falls_back_to_fallback_row`,
    `test_termimg_transmission_cache_reuses_content_generation`,
    `test_termimg_read_block_reserves_image_rows_when_capable`,
    `test_termimg_read_block_off_arm_bytes_held`,
    `test_termimg_markdown_passthrough_rides_escape_line_unwrapped`.
  - `test/tui_test.rb` (+3):
    `test_termimg_session_draw_emits_nothing_when_images_off`,
    `test_termimg_session_draw_places_visible_images_post_flush`,
    `test_termimg_session_exit_deletes_kitty_images_best_effort`.
  - `test/chat_test.rb` (+1):
    `test_termimg_chat_frame_submits_image_rows_when_capable`.

  Every name carries the family token `termimg` (0 defs at base,
  verified cold; the gates' def-grep and minitest filter match EXACTLY
  these). Overlay/session pins assert COMPUTATION and BYTES against an
  INJECTED writer only — deterministic, no pty capture, no wall-clock
  (the I111 binding condition carried). The dimension sniffer pins use
  INLINE base64 literals (no new fixture files — the fixture tree stays
  byte-held).

- **Membership law:** 1708 (base, measured) + 28 = **1736** delivered,
  0F/0E/5S parallel-only; any other number is drift (itemize-and-defend).

## Output format

- All 28 §g pins green standalone (the name-filtered forms in the gates);
  the full parallel suite `PARALLEL_OK runs=1736 … skips=5` +
  `COVERAGE_OK runs=1736 enum=1736`.
- The report carries: the transmitted byte literals for the canonical
  shapes (a 3×5 PNG at known dimensions through `encode_kitty` and
  `encode_iterm2`); the overlay's frame-by-frame byte transcript for the
  scroll scenario (transmit → static zero → delete+place at new y); the
  cache-eviction probe; per-file diff summaries.
- CHANGELOG "Unreleased" entry: the capability images arm + the inline
  image overlay, the erase/redraw ruling cited, the default-safe
  posture, the PNG-only-kitty + no-cell-query deviations recorded; no
  gem/fork/upstream claims.

## Tool guidance (exact verification commands)

- The measurement prefix (every suite-bearing leg; the standing law +
  the V-scrub), then `env $U $V -u BUNDLE_GEMFILE PATH="$P"
  TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` for manual rig/battery
  runs. NEVER `-W0`.
- The fork override FIRST at any tart tree (Grounds §0).
- The name-filtered minitest legs (the executable `-e` form; the
  `require_relative`-from-`-e` cwd law: paths carry the `test/`
  prefix):
  `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/termimg/"]); …require…'`.
- The frozen gate battery's exact bodies: the ```gates fence below
  (the carried gates extracted from I111's fence by script, era-swapped,
  the new rail var amended in — never retyped freehand).

## Boundaries

- **May touch (the lane's frozen 15-path set — the ```lanes fence is the
  machine-readable source of truth):** the two NEW lib files
  (`terminal_images.rb`, `image_overlay.rb`), `capabilities.rb`,
  `tui.rb`, `render/markdown.rb`, `render/transcript.rb`,
  `render/file_blocks.rb`, `render/chat.rb`, `test/test_helper.rb`,
  `test/capabilities_test.rb`, the two NEW test files,
  `test/tui_test.rb`, `test/chat_test.rb`, `CHANGELOG.md`.
- **Must NOT touch:** `lib/tart/tools/read.rb` +
  `lib/tart/tools/support/mime.rb` (the ENTRY-1 port — the details side
  channel is the contract, unchanged), `lib/tart/link_overlay.rb` +
  `lib/tart/render/text.rb` + `lib/tart/render/edit_block.rb` (frozen
  neighbors; `wrap_row`'s fits-arm passes anchor rows through by
  construction), `lib/tart/core/loop.rb`, the rig harness and every
  scenario file, `test/fixtures/markdown_battery.json` (byte-held;
  sniffer pins use inline literals),
  `Gemfile`/`tart.gemspec`/lock (no new deps — stdlib only), every
  frozen neighbor in the scope gate's sha table.
- No new runtime deps; no image transcoding (D-PNG-ONLY-KITTY); no
  escape byte ever enters a buffer cell, `Render::Markdown` OUTPUT
  bytes, or the transcript scrollback state; no `Draw::CellCmd`; no
  pty-byte capture in the frozen battery; no wall-clock synchronization
  (no cell-size query — D-NO-CELL-QUERY); no Threads/Mutex/CV in lib/.
- Frozen surfaces otherwise byte-intact: the wire/session goldens
  (`WIRE_BODIES_OK`-class literals — the read tool's schema, wire
  shape, and details recording are UNCHANGED; this entry is
  display-side only), the battery fixture, the frozen-neighbor table,
  the 5 known skips, the I111 link-overlay pins (byte-held — the new
  seam is additive).
- Builders never commit (the judge's `git -C <worktree> log 7ce2928..`
  is the proof).

## Lane plan

ONE lane `core` (repo tart). Objective: the whole ENTRY-9 letter above —
the capability images arm, the transmission module, the tool-block
placement, the markdown passthrough, the overlay + erase/redraw
lifetime, the 28 pins, the CHANGELOG. File-touch set: the 15 paths
below (overlap-checked — one lane, no overlap possible). Effort at
dispatch: HIGH (a new overlay mechanism with frozen byte contracts, a
protocol encoder, a capability-arm extension, and a 28-pin census
across five test files).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/capabilities.rb
    - lib/tart/terminal_images.rb
    - lib/tart/image_overlay.rb
    - lib/tart/tui.rb
    - lib/tart/render/markdown.rb
    - lib/tart/render/transcript.rb
    - lib/tart/render/file_blocks.rb
    - lib/tart/render/chat.rb
    - test/test_helper.rb
    - test/capabilities_test.rb
    - test/terminal_images_test.rb
    - test/image_overlay_test.rb
    - test/tui_test.rb
    - test/chat_test.rb
    - CHANGELOG.md
```

## Acceptance Criteria

## Acceptance Criteria — I112 terminal-images

> Calibrated to the property (SKILL.md §4): exactness only where the bytes
> ARE the deliverable (the transmission literals, the membership
> arithmetic, the fixture, the neighbor/wire literals); floors elsewhere.
> Gate-pass is necessary, not sufficient — the architect also reads the
> diff against the BRIEF §8 pi-parity intent and the Grounds §5 ruling
> before the verdict. A presence-grep is a tripwire, never the proof.

**AC1 — the capability seam's images arm (the ENTRY-8 seam extended,
no second matrix).** `Capabilities` lands the images values per pi
terminal-image.ts:70-139 (tmux/screen/herdr/WT/alacritty-vscode-zed/
jetbrains/Windows/unknown → nil — byte-held; kitty/ghostty/wezterm/warp
→ "kitty"; iterm → "iterm2"), the `TART_IMAGE_PROTOCOL` override
("kitty"/"iterm2" force, "none"/"0" nil, case-insensitive, beats
detection), the trueColor family hardcodes (family + jediterm +
Windows arms → true; the hint value stays in the tmux/screen/herdr/
unknown arms), the shared cached hash + `reset!`/inject covering the
images arm, and the hyperlinks arm's behavior byte-held. Floor: the 4
capability pins green; no new deps.

**AC2 — the transmission module (the protocol letter, allocation-
bounded).** `Tart::TerminalImages` ports the pi letter: the
`image_escape_line?` predicate (fast prefix + slow contain), the kitty
transmission (`a=T,f=100,q=2,C=1,c,r,i` + the 4096-char chunking with
`m=1`/`m=0`), the three erase commands, the placement-only re-emit
(filtered-control letter) + the metadata registry (generation counter,
1000-entry bound), the iterm2 1337 letter (`inline=1`,`size=`,
`width=`,`height=auto`, BEL terminator), the four bounded dimension
sniffers (bmp → nil), the cell-size/rows geometry (default 9×18,
injectable; the aspect-optimizing pass), the bottom-clip crop
arithmetic, and the fallback row (`[Image: …]` with the hyperlinked
shortened filename when capable). The base64 of any payload happens at
most ONCE per content generation and only for payloads ≤ the 8 MiB cap
(D-CAP); sniffers read ≤ 64 KiB. Floor: the 8 terminal_images pins
green, byte-literal assertions on the canonical shapes.

**AC3 — the tool-block placement (the read-image preview).** The read
block builder threads `details`; when images capable and the details
carry an image, the block appends the reserved rows (dimensions-derived,
`min(60, content_width)` wide) with the first row registered as the
anchor (spec + x offset + count), or the fallback rows when the image
is not transmittable (kitty + non-PNG, over-cap, unknown dims on
kitty); the text note stays in every arm; the reservation re-derives at
any width via the existing sweep registration. The OFF arm is
BYTE-IDENTICAL to today for every input; the pending block never
reserves. Floor: the reserve pin + the off-arm pin green.

**AC4 — the markdown passthrough.** When images capable, a markdown
source line carrying a kitty or iterm2 escape sequence rides through as
an anchor: one row, never wrapped, never padded, never themed; the
sequence reaches the overlay verbatim through the anchor registry; the
converter emits no escape and stays gem-neutral. When OFF, the line
parses exactly as today (D-PASSTHROUGH-GATED). Floor: the passthrough
pin green; the battery fixture byte-held (48 cases render the OFF arm
under the helper force-off).

**AC5 — the overlay lifetime (the owner's erase/redraw ruling, frozen).
** `Session#draw`, after the link overlay, walks the submitted window
rows and writes image escapes through the injectable writer: kitty —
`delete_all_kitty_placements` then re-place every visible anchor
(transmit once per content generation, placement-only thereafter,
cropped r/y/h at the bottom edge); iterm2 — the cached sequence at each
visible anchor's (y,x), no re-encode. A static frame (identity-,
position-, geometry-, generation-stable) emits ZERO bytes; any change
re-emits (the geometry-epoch law carried). The transmission cache is
bounded (16 / 32 MiB / 64 MiB) with offscreen eviction deleting image
data; the exit path best-effort deletes all kitty images. Capability-off
= neither the submission nor the overlay ever runs. Floor: the 12
image_overlay pins + the 3 session pins + the chat pin green, all
against an INJECTED writer — no pty capture, no wall-clock.

**AC6 — default-safety, membership, and confinement.** The rail pins
images OFF deterministically (`TART_IMAGE_PROTOCOL ||= "none"` + the
SEAT_SCRUB_EXEMPT membership — the D4 law); every existing test green
UNEDITED (the I111 pins byte-held — the new seam is additive);
membership is EXACTLY 1708 + 28 = **1736** parallel-only 0F/0E with the
known 5 skips (any other number is drift — itemize-and-defend); the
frozen-neighbor sha table byte-held; porcelain confined to the 15-path
touch set at the lane arm (Gemfile.lock tolerated BY NAME, never
committed); the battery fixture sha byte-held.

**AC7 — the no-regression instruments (recognition + rig + wire).**
The marked-oracle tripwire green (the recognition letter unchanged);
the rig battery green with the rig DETERMINISTICALLY images-off (the
V-scrub + BOTH rail kill switches): s19 resize scenario + the
5-scenario parity sweep + the wire goldens (BODY/TOOLS/params/
SESSION_GOLDEN) byte-exact — this entry is display-side only and
touches no wire byte, no read-tool byte, no mime-sniff byte.

```gates
---
# I112 gate battery — 8 gates, era prefix t112 (mktemp scratch /tmp/t112*;
# repo-cwd scratch t112cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's cold
# measurements at repos/tart @ 7ce2928 (project/ratatui-event-fd-seam, the
# I111 integrated tip + the D3+D4 test-infra cures; porcelain = ^t[0-9]
# caches only) with the fork override law enforced in-body (Grounds 0).
# THE MEASUREMENT PREFIX (I102 PATH contract + I104 TART_* seat scrub):
# every suite-bearing leg runs env -u BUNDLE_GEMFILE PATH=$P
# TERM=xterm-256color COLORTERM=truecolor with the ambient TART_*
# namespace scrubbed EXCEPT TART_TEST_JOBS/TART_E2E_SPACE. NEVER -W0;
# /bin/sh no set -e; sentinel echo + stdout_match; NO case inside
# $( ); shas generated programmatically never re-typed; heredoc bodies at
# cmd-indent; NEVER nohup; the builder never commits. THE FORK OVERRIDE
# PREAMBLE: FORK=<machine-pinned fork clone>; bundle config set --local
# local.ratatui_ruby "$FORK" whenever the fork clone sits on event-fd-seam
# (it does — @ 4ad78c5, committed, never pushed; WITHOUT the override the
# pin resolves to the clean 10dd180 bundler-cache copy and tart @ 7ce2928
# cannot boot: seam=false, the I109 measurement). No gate assumes a
# published gem. THE HERDR_* LAW (standing): every rig-bearing leg scrubs
# the ambient HERDR_* namespace (the H= prefix) — an inheriting seat grows
# tart's MOTD [Extensions] tier and breaks rig parity. THE CAPS LAW
# (I111, extended by I112): every rig-bearing leg scrubs the
# capability-detection env (the V= prefix: TERM_PROGRAM/TERMINAL_EMULATOR/
# KITTY_WINDOW_ID/GHOSTTY_RESOURCES_DIR/WEZTERM_PANE/ITERM_SESSION_ID/
# WT_SESSION/WARP_*) AND passes BOTH rail kill switches —
# TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none — the rig stays
# deterministically capability-off regardless of the driving seat's
# terminal (Grounds 1). THE DECLARED-RED SMOKE-EXECUTION LAW: every gate
# body ran COLD at base before freeze — the one declared-new gate
# (termimg-units) RED on its discriminating leg with the command
# mechanics PROVEN (0 runs, ec=0, both legs); the seven carried/base-green
# gates GREEN (marked-oracle + md-battery-hold are declared regression
# guards measuring the oracle and the freeze). THE FAMILY-TOKEN LAW
# honored: `termimg` verified 0 def test_ names at base and matching all
# 28 §g names. The carried gates were extracted from I111's frozen fence
# and era-swapped + rail-var-amended BY SCRIPT — never retyped; the
# scope want-table rows were generated INTO the gate body from shasum
# output at 7ce2928 (24 rows).
- id: termimg-units
  ac: AC1 AC2 AC3 AC4 AC5
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The 28 declared §g pins, name-filtered standalone in TWO legs (the
    # executable -e form — rake's loader never sees the pattern token). Leg A =
    # capabilities_test (EXISTS; the family token matches 0 of its defs at
    # base, verified cold) + the two NEW test files (existence-guarded
    # requires: 0 runs, ec=0 at base = the declared RED — the pins are this
    # lane's deliverable); leg B = the two EXISTING files (0 matching defs at
    # base). Delivered: EXACTLY 24 + 4 = 28 runs, 0F/0E/0S. The family token
    # `termimg` matches ZERO def test_ names at base across the tree.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    outA=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/termimg/"]); require_relative "test/capabilities_test" if File.exist?("test/capabilities_test.rb"); ["test/terminal_images_test", "test/image_overlay_test"].each { |f| require_relative f if File.exist?("#{f}.rb") }' 2>&1)
    ecA=$?
    printf '%s\n' "$outA" | tail -3
    outB=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/termimg/"]); %w[test/tui_test test/chat_test].each { |f| require_relative "#{f}.rb" }' 2>&1)
    ecB=$?
    printf '%s\n' "$outB" | tail -3
    runsA=$(printf '%s\n' "$outA" | grep -oE '^[0-9]+ runs' | tail -1 | grep -oE '[0-9]+')
    runsB=$(printf '%s\n' "$outB" | grep -oE '^[0-9]+ runs' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runsA" ] || runsA=0
    [ -n "$runsB" ] || runsB=0
    runs=$((runsA + runsB))
    [ "$runs" -eq 28 ] || { echo "FAIL termimg-units: want exactly 28 pin runs (24 leg A + 4 leg B), got $runs (0 = the declared RED at base — the pins are this lane's deliverable)"; exit 1; }
    [ "$ecA" -eq 0 ] && [ "$ecB" -eq 0 ] || { echo "FAIL termimg-units: a leg red (ecA=$ecA ecB=$ecB)"; printf '%s\n' "$outA" "$outB" | tail -12; exit 1; }
    printf '%s\n' "$outA" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL termimg-units: leg A F/E/S drift"; exit 1; }
    printf '%s\n' "$outB" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL termimg-units: leg B F/E/S drift"; exit 1; }
    echo "TERMIMG_UNITS_OK runs=$runs legs=$runsA+$runsB"
  expect:
    exit_code: 0
    stdout_match: TERMIMG_UNITS_OK
- id: marked-oracle
  ac: AC7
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
  ac: AC6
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
  ac: AC6
  cwd: repos/tart
  timeout: 1200
  cmd: |
    # PARALLEL-ONLY (owner law 2026-11-22). Membership self-derivation:
    # want = 1708 + new. 1708 = the 7ce2928 base membership, measured cold this
    # session at the canonical seat under the fork override (PARALLEL_OK
    # runs=1708 assertions=12369 failures=0 errors=0 skips=5 wall=40.7s +
    # COVERAGE_OK 1708/1708). new = the declared §g pin defs (the family-token
    # def grep `termimg` over the five pin-bearing files, existence-
    # guarded; 0 at base, verified cold) -> want=1708 at base, 1736 delivered
    # (28 pins, 0 superseded)./ Assertion counts vary — NEVER pinned. No retry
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
    for f in test/capabilities_test.rb test/terminal_images_test.rb test/image_overlay_test.rb test/tui_test.rb test/chat_test.rb; do
      if [ -f "$f" ]; then
        n=$(grep -cE 'def test_[a-z_]*termimg' "$f" 2>/dev/null || true)
        [ -n "$n" ] || n=0
        new=$((new + n))
      fi
    done
    want=$((1708 + new))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new want=$want"
    ck_dir=${T111_CACHE:-$PWD/t112cache}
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t112-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t112-sp-par.log)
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
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |
    # GREEN at the base tree. Base (*) arm: porcelain tolerance = ONLY the
    # standing Gemfile.lock override-heal class + the ^t[0-9] scratch caches
    # (prefix-stripped matching — the I109-verdict F-C corrective: the git
    # status prefix is stripped BEFORE the tolerance/exclusion match, never a
    # $-anchored alternation). Lane arm: every porcelain path additionally
    # inside the 15-path frozen touch set. The 24-file frozen-neighbor sha
    # table byte-held at BOTH arms (every sha generated programmatically at
    # 7ce2928 — never re-typed). Gemfile.lock never sha-freezes (the
    # seat/override heal class).
    S=$(mktemp -d /tmp/t112sc.XXXXXX)
    cat > "$S/want" <<'EOF'
    f30c3bd18525dd1c062ae6ed5425cdad5ae3720e715ad6b56e7d446782a7e962  lib/tart/render/editor.rb
    e708ddb06d395d54f8596ca7a1ffa1e5fca468a748a703a6a3d1469043c72073  lib/tart/render/panel.rb
    27c63c373aad76507af94be8f67088a17b5f2d034061e34c7763bab896ecb19e  lib/tart/render/bash_block.rb
    1960ba14d68c6c2843bc4672ac322197e2ab9691d76ee36a946e6a798d541bc3  lib/tart/render/tool_block.rb
    3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
    52993b615c02d42b8eb2fe70de08e15cc1b8863fa04a8801b908a8bc983fadb1  lib/tart/render/selection.rb
    e3f84849535e6feb3db55110edf08ef413ff6849681ff14d5e44c71615977366  lib/tart/render/viewport.rb
    1fbf284bf87c372eedd1df005d3140102a1eadb2b94ffd82b69df6b3f10addc5  lib/tart/render/motd.rb
    0eaf4b3f1efb5b8bd622d0289363b4def08fb10376699f2ec0fa93970afdd6e1  lib/tart/render/text.rb
    500f9d4189236a8bcdee92273fc75bffb75e76e0e7982b44c4d69f6f648c1a8a  lib/tart/render/edit_block.rb
    7e275ca67122a38359a4f979d0b41f284f936cdc0536a5fd5d7904b0e304e1bd  lib/tart/core/loop.rb
    9a429da3866fc2911f59e0254a1382b5485f07892facb0fff97b09bdab686c2a  lib/tart/theme.rb
    509668fd8a142c5c44fcbcf1b4ef9a853beae97fd6fb25cb6219228b131c5ec1  lib/tart/link_overlay.rb
    daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
    465f064314a8f31c9ffc980caa16d4b4159c4c823ccf1ada1647ed8a014fbf5a  Gemfile
    3329366e9367694acefe3cf6ee7498f907f4f1deedbe534c4593ed346d1a859a  tart.gemspec
    4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883  test/fixtures/markdown_battery.json
    16e62ae506c9447d468fb5017c722ee3e76dfd34959fba528b03d9a0d784c108  test/render/transcript_test.rb
    1c3b002ffdf752f720db334a323e8a6d6f81465c12f97712851d4b827402bd47  test/render/bash_block_test.rb
    bb1edcbeac7113f7ba2aa834f9fc151f7a194cbba0af43a04d2b007f474a6872  test/render/selection_test.rb
    9d642f931baf1dea3dea88db5c1533c96904081ffd18ffe57b54fd7b07ad9d3b  test/markdown_test.rb
    c87accb45814211c5030f3cfddf5ece3878bd9e171f4cd1c841c2409519bfcc8  test/link_overlay_test.rb
    b1a157e74110f5de5967d4684f8b9f04360b4ad7e6fa9c7ef7bae9500e732211  test/render/text_test.rb
    81daee443b51ffb7cee5c2dab477d0b0976569fb434991c499b02c8c723dfa9c  test/render/edit_block_test.rb
    EOF
    shasum -a 256 lib/tart/render/editor.rb lib/tart/render/panel.rb lib/tart/render/bash_block.rb lib/tart/render/tool_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb lib/tart/render/motd.rb lib/tart/render/text.rb lib/tart/render/edit_block.rb lib/tart/core/loop.rb lib/tart/theme.rb lib/tart/link_overlay.rb bin/tart Gemfile tart.gemspec test/fixtures/markdown_battery.json test/render/transcript_test.rb test/render/bash_block_test.rb test/render/selection_test.rb test/markdown_test.rb test/link_overlay_test.rb test/render/text_test.rb test/render/edit_block_test.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    arm=base
    case "$branch" in
      lane/*terminal-images*) arm=lane ;;
    esac
    echo "ARM=$arm branch=$branch"
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(Gemfile\.lock|t[0-9][a-zA-Z0-9._-]*/?)$' || true)
    if [ "$arm" = lane ]; then
      bad=$(printf '%s\n' "$bad" | grep -vE '^(lib/tart/capabilities\.rb|lib/tart/terminal_images\.rb|lib/tart/image_overlay\.rb|lib/tart/tui\.rb|lib/tart/render/markdown\.rb|lib/tart/render/transcript\.rb|lib/tart/render/file_blocks\.rb|lib/tart/render/chat\.rb|test/test_helper\.rb|test/capabilities_test\.rb|test/terminal_images_test\.rb|test/image_overlay_test\.rb|test/tui_test\.rb|test/chat_test\.rb|CHANGELOG\.md)$' || true)
    fi
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-set porcelain ($arm arm):"; printf '%s\n' "$bad"; exit 1; fi
    echo "SCOPE_OK arm=$arm neighbors=24 porcelain=clean"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: s19-rig
  ac: AC7
  cwd: repos/tart
  timeout: 300
  cmd: |
    # Carried from I111's frozen fence (the fixed-width no-regression
    # instrument; era-swapped t112->t112 + the TART_IMAGE_PROTOCOL rail var
    # amended in by script; re-verified GREEN cold at 7ce2928 this session
    # — ec=0, both continuation rows). Private-tmux prefix + SHORT out dir. The
    # delivered tree runs the REAL pty input path through the fd seam.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t112tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t112-s19
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t112-s19 >/tmp/t112-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t112-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t112-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t112-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t112-s19
    echo "S19_RIG_OK ec=0 continuations=present"
  expect:
    exit_code: 0
    stdout_match: S19_RIG_OK
- id: parity-sweep
  ac: AC7
  cwd: repos/tart
  timeout: 900
  cmd: |
    # Carried from I111's frozen fence (all 5 green cold at 7ce2928 this
    # session; era-swapped + the TART_IMAGE_PROTOCOL rail var amended in
    # by script). Private-tmux prefix + SHORT out dirs. The s9 lane-worktree
    # layout artifact judges by canonical-path re-prove.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    for s in s16_resize_wrap s9_startup_help s2_tool_turn s7_compaction s10_editor_wrap; do
      TM=$(mktemp -d /tmp/t112tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t112-$short"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t112-$short" >"/tmp/t112-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t112-$short.log"; }
      rm -rf "tmp/t112-$short"
    done
    [ "$ok" -eq 1 ] || { echo "FAIL parity-sweep: a scenario red (candidates above)"; exit 1; }
    echo "PARITY_SWEEP_OK 5/5"
  expect:
    exit_code: 0
    stdout_match: PARITY_SWEEP_OK
- id: wire-golden
  ac: AC7
  cwd: repos/tart
  timeout: 600
  cmd: |
    # Carried from I111's frozen fence (all four literals re-verified
    # byte-exact cold at 7ce2928 this session — the BODY literal is the
    # canonical-cwd repos/tart measurement per the I105 F9 adjudication;
    # the lane-seat BODY judges by the same-path swap; era-swapped + the
    # TART_IMAGE_PROTOCOL rail var amended in by script). Private-tmux prefix.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t112tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t112-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t112-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t112-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t112-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t112-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t112sg.XXXXXX)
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

# I112 terminal-images — lane `core` builder prompt

You are the builder for lane `core` of iteration `terminal-images`
(ordinal 112), KB-port plan ENTRY 9. Repo: **tart** at
`/Users/eric/architect/spaces/20261009-pi-port/repos/tart` (or your lane
worktree — the harness message names it). **Base = `7ce2928`** on the
standing branch `project/ratatui-event-fd-seam` (the I111 integrated
tip + the D3+D4 test-infra cures). The whole iteration is YOURS:
implement, test, verify, report. Work incrementally and report progress
as you go.

## Hazards (read first)

- **The ratatui_ruby pin resolves ONLY under the bundler local override.**
  The Gemfile pins `github: jetpks/RatatuiRuby, branch: "event-fd-seam"` —
  a branch that was NEVER PUSHED. Without the override, bundler resolves a
  CLEAN base-revision cache copy and the tart suite at this base CANNOT
  BOOT (the I109 measurement: `seam=false`). Before any `bundle exec` at a
  tart tree:
  `bundle config set --local local.ratatui_ruby /Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (the fork clone sits on `event-fd-seam` @ `4ad78c5`, committed, clean —
  do NOT touch it, do NOT commit there, this lane has NO fork work). The
  lock already records `4ad78c5`; if the clone ever moves, the override
  rewrites exactly one lock line — NEVER commit `Gemfile.lock`, leave it
  dirty (the gates tolerate it by name). `.bundle/` is gitignored.
- **NEVER push, NEVER `gh`, NEVER commit** — anywhere (tart, the fork, the
  space). Builders never commit; the judge's `git -C <worktree> log
  7ce2928..` is the authoritative proof. The owner lands everything.
- **The measurement prefix** for every suite-bearing command:
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`
  and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. PARALLEL-ONLY (serial
  runs are retired — owner law). NEVER `-W0`. Manual rig/battery runs
  scrub the capability-detection env (the V= prefix) AND pass BOTH rail
  kill switches: `TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`.
- **Capability determinism is LOAD-BEARING, twice over.** (1) The test
  rail force-off (`ENV["TART_IMAGE_PROTOCOL"] ||= "none"` beside the
  I111 `TART_HYPERLINKS` one, test_helper.rb:11) keeps every existing
  golden green regardless of the seat's terminal; (2) the D4 law — the
  new key MUST join `SEAT_SCRUB_EXEMPT` (test_helper.rb:94) or the I104
  require-time seat-scrub DELETES your force-off at every seat and a
  herdr/tmux seat goes red (the I111 integrate-fix's exact mechanism).
  Never make a non-injecting test read ambient detection env; force the
  ON arm only through the reset/inject seam.
- **The lifetime mechanism is RULED (owner 2026-11-21) — do not
  re-litigate.** Images do NOT live in the scrollback buffer:
  erase/redraw. The buffer renders image regions as BLANK reserved rows;
  `Session#draw` writes the escapes post-flush (the I111 link-overlay
  idiom); kitty frames delete all placements then re-place on any
  change; iterm2 re-emits the cached sequence; static frames emit ZERO
  bytes. NO `Draw::CellCmd`, no buffer-carried escape, no gem/fork
  change, no per-frame base64.
- **The seven frozen deviations are BOUNDS, not defects to fix**
  (Grounds §5): D-PNG-ONLY-KITTY (no transcoder — no new deps),
  D-NO-CELL-QUERY (default 9×18, injectable setter), D-FALLBACK-ONLY-
  CAPABLE (the OFF arm is TODAY'S bytes — no fallback row on
  null-protocol terminals), D-CAP (8 MiB inline transmission cap),
  D-HEADER-READ (64 KiB bounded sniffer reads), D-PASSTHROUGH-GATED
  (the markdown passthrough only when images capable),
  D-UNDER-EMISSION (selection/rail/flash-composed rows lose anchors for
  that frame — the I111 residual class, cosmetic).
- **`lib/tart/tools/read.rb` + `lib/tart/tools/support/mime.rb` are
  FROZEN.** The details side channel (`details[:image]` =
  {mime_type:, bytes:, path:}) is the contract you consume; the wire
  bytes, the tool schema, and the mime sniff stay byte-identical.
- **Gem-neutrality**: `lib/tart/render/markdown.rb` must never name
  `RatatuiRuby` and its OUTPUT BYTES must never contain an escape
  sequence — the image field is a CARRIER (the overlay emits), and the
  passthrough production is capability-gated (OFF = today's parse).
- **The frozen battery fixture is DATA**
  (`test/fixtures/markdown_battery.json`, sha `4ecd9cc2…`): never
  regenerate, never edit, never extend; your dimension-sniffer pins use
  INLINE base64 literals in the test files (no new fixture files).
- **May touch EXACTLY the 15 paths** in the touch set below (the scope
  gate enforces, prefix-stripped porcelain, a 24-row frozen-neighbor sha
  table — `lib/tart/link_overlay.rb`, `lib/tart/render/text.rb`, and
  `lib/tart/render/edit_block.rb` are FROZEN NEIGHBORS; the I111
  link-overlay pins stay byte-held — your seams are ADDITIVE).
- **The pin census is EXACTLY 28 at the §g names** (family token
  `termimg` — 0 defs at base, verified cold). Extra pins need a PHASE 0
  entry; a missing name is a defect. The gates' def-grep and minitest
  filter match EXACTLY these.
- **No pty-byte capture in the frozen battery**: overlay/session pins
  assert computation and bytes against an INJECTED writer (the
  `$stdout`-swap precedent, tui_test.rb:242-250). No wall-clock
  synchronization anywhere in tests; no Threads/Mutex/CV in lib/ (the
  probe seam stays the I111 IO/wait idiom).
- **The oracles are LIVE, read-only references**: pi v1.1.0
  (`repos/pi/packages/tui/src/terminal-image.ts` — the detection matrix
  :70-160, the encoder :204-530, the crop :458-470, the fallback
  :750-762; `components/image.ts:96-160`; `components/markdown.ts:328/:344`;
  `modes/interactive/components/tool-execution.ts:344-381`;
  `core/settings-manager.ts:59` — the 60-cell default). Never modify them.
- **Disagreements with the frozen letter go to the PHASE 0 docket** in
  your report — itemized, never silently resolved (a frozen-gate defect
  is presented raw for judge adjudication; the underlying property
  proven).

## Touch set (exactly; the scope gates enforce it)

- `lib/tart/capabilities.rb` (the images arm — extend, never a second matrix)
- `lib/tart/terminal_images.rb` (NEW — the transmission module)
- `lib/tart/image_overlay.rb` (NEW — the per-session overlay)
- `lib/tart/tui.rb`
- `lib/tart/render/markdown.rb`
- `lib/tart/render/transcript.rb`
- `lib/tart/render/file_blocks.rb`
- `lib/tart/render/chat.rb`
- `test/test_helper.rb`
- `test/capabilities_test.rb`
- `test/terminal_images_test.rb` (NEW)
- `test/image_overlay_test.rb` (NEW)
- `test/tui_test.rb`
- `test/chat_test.rb`
- `CHANGELOG.md`

## The frozen Specification (verbatim)

### Specification — I112 terminal-images

### Objective

Inline terminal images in tart's transcript (owner ruling 2026-11-21:
kitty/iterm2/ghostty — and pi's own matrix maps ghostty, wezterm, and
warp onto the kitty protocol, terminal-image.ts:95-113, so the kitty
family + iterm2 IS the full ask). The mechanism is the I111 post-flush
overlay's sibling (Grounds §5): the ratatui buffer renders image regions
as BLANK reserved rows; `Session#draw` writes the image escapes to the
session's writer AFTER `RatatuiRuby.draw` returns, erase/redraw per the
owner's lifetime ruling (images never live in the scrollback buffer;
Grounds §2). `Tart::Capabilities` gains the images arm (the ENTRY-8
extension point — no second matrix); the read tool block renders the
image preview from the I57 details side channel; the markdown converter
passes image-escape lines through as anchors. NOT URL fetching — markdown
`![alt](url)` syntax stays outside the letter. This closes the I68
frozen-exclusion list's "images" row (the last consumed entry; latex
stays the cut backlog item).

### The contract, part by part

**1. The capability seam's images arm — `lib/tart/capabilities.rb`
(extend the I111 module; ONE namespace, no second matrix).**

- `images?` → `"kitty"`, `"iterm2"`, or `nil` — the CACHED first-read
  value from the existing capabilities hash (:35); the hyperlinks arm,
  the override parse, the probe seam, and `reset!` stay byte-held in
  behavior.
- The arm values land per pi `terminal-image.ts:70-139` (Grounds §1):
  tmux arm / screen / herdr / WT_SESSION / alacritty-vscode-zed /
  jetbrains-jediterm / Windows console / unknown → `images: nil`
  (byte-held); KITTY_WINDOW_ID / kitty → `"kitty"`; ghostty →
  `"kitty"`; wezterm → `"kitty"`; Warp → `"kitty"`; ITERM_SESSION_ID /
  iterm.app → `"iterm2"`.
- **The trueColor family hardcodes** (the I111 file comment's named
  residue): the kitty/ghostty/wezterm/warp/iterm/WT_SESSION/
  alacritty-vscode-zed/jetbrains-jediterm/Windows-console arms return
  `true_color: true` (pi :92-:130 hardcodes true); the tmux/screen/
  herdr/unknown arms keep the `hasTrueColorHint` value (pi :79).
- The override env **`TART_IMAGE_PROTOCOL`** (pi `PI_IMAGE_PROTOCOL`,
  :151-156): `"kitty"`/`"iterm2"` (case-insensitive) force the protocol;
  `"none"`/`"0"` force nil; anything else/absent falls through to
  detection. It beats the matrix and composes independently of
  `TART_HYPERLINKS`.
- Stdlib only; no Thread/Mutex/CV; the module comment's ENTRY-9 contract
  (cached hash, shared override parse) is now discharged in kind.

**2. The transmission module — `lib/tart/terminal_images.rb` (NEW),
`Tart::TerminalImages` (pure functions + module state; never named by
`render/markdown.rb`'s output bytes).** Port of terminal-image.ts's
protocol letter (Grounds §2):

- `image_escape_line?(line)` — pi `isImageLine` :207-219: the line
  starts with (fast path) or contains (slow path) `\e_G` or
  `\e]1337;File=`.
- `encode_kitty(data_b64, columns:, rows:, image_id:, move_cursor:
  false)` — pi :226-274: `a=T,f=100,q=2` + `C=1` (moveCursor false) +
  `c=` + `r=` + `i=`; 4096-char base64 chunking, `m=1` first/middle and
  `m=0` last chunks, each `\e_G…\e\\`; single-chunk rides one command.
- The erase commands — `delete_kitty_image(id)` (`a=d,d=I,i=,q=2`),
  `delete_all_kitty_images` (`a=d,d=A,q=2`),
  `delete_all_kitty_placements` (`a=d,d=a,q=2`), pi :276-291 byte-exact.
- `kitty_placement(sequence)` — pi `getKittyImagePlacement` :422-456 over
  the registered metadata: the placement-only command
  `\e_Ga=p,q=2,{controls filtered to the placement keys}\e\\` + the
  covered row count. Registration (`register_kitty_metadata`,
  pi :349-357): imageId, columns, rows, widthPx, heightPx, a
  transmission generation counter, the 1000-entry bound.
- `encode_iterm2(data_b64, columns:, name: nil)` — pi :293-319 +
  image.ts:131-133: `inline=1`, `size=` (decoded byte length),
  `width={columns}`, `height=auto`, optional base64 `name=`; the
  terminator is BEL (`\x07`).
- `image_dimensions(path, mime_type)` — the four pi sniffers (:529-668)
  over a BOUNDED 64 KiB header read (D-HEADER-READ): PNG (signature +
  IHDR BE u32 at 16/20), JPEG (0xC0-0xC2 marker scan, BE u16),
  GIF87a/89a (LE u16 at 6/8), WebP (VP8/VP8L/VP8X). bmp → nil (pi has
  no bmp sniffer). Dimensions feed the geometry + the fallback row.
- `cell_dimensions` / `cell_dimensions=` — the pi `getCellDimensions`/
  `setCellDimensions` seam (:41-48), default `{width_px: 9, height_px:
  18}` (D-NO-CELL-QUERY).
- `calculate_cell_size(dims, max_width_cells, max_height_cells: nil,
  optimize_aspect: false)` — pi :481-519 EXACTLY, incl.
  `choose_less_distorted_cell_count` (:472-479); `calculate_rows` is the
  rows-only form (:521-527).
- `crop_placement_rows(metadata, visible_rows)` — pi `cropKittyImageLine`
  :458-470 arithmetic: `source_y = floor(height_px * hidden /
  rows)`, `source_end = ceil(height_px * (hidden + visible) / rows)`,
  `h = max(1, min(height_px, source_end) - source_y)`, `r = visible`
  (tart's window clips at the BOTTOM edge only — hidden = 0; Grounds §5).
- `fallback_row(image_details, width, cwd: Dir.pwd)` — pi
  `imageFallback` :750-762: `[Image: {parts}]` with the `~/`-shortened
  filename (an OSC-8 `file://` span via `LinkOverlay.file_url` when
  `Capabilities.hyperlinks?` and the raw path absolute —
  `tool_path_href`'s letter), `[mime]`, `WxH` when dimensions are known;
  clipped to width (pi `truncateToWidth`, image.ts:152-160).
- The inline byte cap **8 MiB raw** (D-CAP): exported as a constant; the
  callers gate transmission on it.

**3. The tool-block placement — `lib/tart/render/file_blocks.rb` +
`lib/tart/render/transcript.rb` (details threading).**

- `tool_block_builder`'s READ arm (transcript.rb:873-874) threads
  `details` into `read_block_rows` (the I57 side channel; the replay
  path already carries it, transcript.rb:382-386).
- `read_block_rows` (file_blocks.rb:54-77), when
  `Capabilities.images?` AND the result's `details[:image]` exists AND
  the result is not an error: after the result rows (both collapsed and
  expanded — pi's Image component renders independently of the text
  cap, tool-execution.ts:344-381), append the image region —
  - dimensions via `TerminalImages.image_dimensions` (the raw path from
    `details[:image][:path]`, the mime from `[:mime_type]`); the
    reservation `rows = calculate_rows(dims, min(60, content_width))`
    (pi's `imageWidthCells` default 60, settings-manager.ts:59; the
    width is the panel content width);
  - kitty + PNG + bytes ≤ the 8 MiB cap → `rows` BLANK panel rows
    (`Panel.panel_blank_line(width, bg)`), the FIRST of them registered
    as the image anchor (the registry carries the anchor spec: the raw
    path, mime, bytes, dimensions, the placement x offset =
    `Panel::OUTPUT_PAD`'s length, and the reserved row count);
  - iterm2 + any ENTRY-1 mime + bytes ≤ cap → the same reserved shape;
  - otherwise (kitty + non-PNG, or over cap, or unknown dimensions on
    kitty) → the `fallback_row` rows instead (D-PNG-ONLY-KITTY +
    D-FALLBACK-ONLY-CAPABLE; dims absent → the mime-only fallback
    shape);
  - the result text note (`"Read image file [mime]"`) STAYS in every
    arm (pi renders the note AND the image; the OFF arm is today's
    bytes).
- The OFF arm (`images?` nil): `read_block_rows` output is BYTE-IDENTICAL
  to today's for every input (no reservation, no fallback row, no
  registration).
- The reserved rows re-derive at any width through the existing sweep
  registration (the tool block is a registered family — I105/I108; no
  new registration machinery).
- The PENDING read block never reserves (no result exists; pi renders the
  call alone, transcript.rb:891).

**4. The markdown passthrough — `lib/tart/render/markdown.rb` +
`lib/tart/render/transcript.rb`.**

- `Markdown::Span` gains `image` (default nil; the raw escape-sequence
  line it carries — additive, the `href` precedent).
- `Markdown.rows`' block production: a source line matching
  `TerminalImages.image_escape_line?` becomes an `[:image_line, line]`
  block — ONLY when `Capabilities.images?` (D-PASSTHROUGH-GATED; OFF →
  the line parses as today, byte-identical). `render_block` emits
  `[Span.new(text: "", image: line)]` — zero visible width, so
  `Text.wrap_row` passes the row through UNCHANGED (text.rb:44-54's
  fits-in-width arm; NO text.rb change).
- `Transcript.markdown_lines` (transcript.rb:540-551): a row carrying an
  image span becomes the ANCHOR row — it bypasses the themed re-span
  map and `Panel.padded_row` (pi markdown.ts:344: no margins), producing
  an UNPADDED line through `TUI.markdown_line`, which registers
  (produced Line → sequence) in the image anchor registry. The anchor
  reserves exactly ONE row (pi's markdown passthrough reserves none —
  the image floats over the rows below; pi markdown.ts:328).
- The converter itself never emits an escape; `markdown.rb` stays free of
  the gem's name (the md-battery-hold gate scans).

**5. The overlay — `lib/tart/image_overlay.rb` (NEW),
`Tart::ImageOverlay` + the `Session#draw` emission + the chat
submission.**

- **The anchor registry** (the LinkOverlay carrier pattern, frozen
  neighbor): a WeakRef identity map (produced Line → anchor spec),
  `compare_by_identity`, synchronous compaction at every evaluation —
  the I111 growth law carried. `TUI.markdown_line` records passthrough
  anchors; `FileBlocks` records the tool-block anchor (spec + x offset
  + reserved rows).
- **The chat submission** (chat.rb:2116-2117's sibling): when
  `Capabilities.images?` and the session answers it, submit the SAME
  final window rows via a NEW additive seam `submit_image_rows(rows,
  y0:, x0:)` (the `submit_link_rows` seam and its frozen pins stay
  byte-held).
- **`Session#draw`** (tui.rb:346-353): after `emit_link_overlay`, the
  image overlay flush — capability-gated, submission-gated, through the
  SAME injectable writer. Entries: walk the submitted rows in order;
  every registered row yields an anchor entry at y = y0 + index (the
  reserved count from the spec; the passthrough count 1), x = x0 + the
  registered offset (the tool block's content pad; 0 for passthrough).
- **The delta (erase/redraw, the owner ruling frozen as the AC law):**
  the per-session state is {last epoch, last visible anchor set
  (identities → y, rows, generation), the transmission cache}. A frame
  is STATIC — emits ZERO bytes — when the visible anchor set, the
  geometry epoch (the session viewport's width/height, the I111 epoch
  law), and every generation are unchanged. Any change (anchor
  entered/departed/moved, epoch changed, generation changed):
  - kitty: emit `delete_all_kitty_placements` FIRST (pi
    tui-alt-screen.ts:1734-1739's letter), then per visible anchor in
    (y, x) order `\e[{y};{x}H` + the TRANSMISSION (first sighting of
    this content generation) or the PLACEMENT-ONLY command
    (`\e_Ga=p,q=2,C=1,c=,r=,i=\e\\` — the filtered-control letter,
    §2/contract-2). A bottom-clipped anchor places with the CROPPED r/y/h
    (contract-2's crop arithmetic, visible rows only).
  - iterm2: emit `\e[{y};{x}H` + the CACHED encoded sequence per visible
    anchor (no re-encode — D-CAP bounds the cache; erase is by
    construction, Grounds §5).
- **The transmission cache:** keyed on the anchor spec's content
  identity (`[path, bytes, mime]`), value {imageId (random, pi :221-224),
  encoded sequence, generation}. Bounds: at most **16 cached
  transmissions / 32 MiB transmission bytes / 64 MiB estimated decoded
  bytes** (pi tui-alt-screen.ts:78-80); eviction (offscreen generations
  first) emits `delete_kitty_image(id)`. The base64 happens ONCE per
  generation — never per frame (the allocation-bounded letter).
- **The exit cleanup** (pi beforeTerminalStop :396-401): `TUI.run`'s
  ensure path (tui.rb:507-537, BOTH arms), before the terminal restore,
  best-effort emits `delete_all_kitty_images` through the session's
  writer when images were ever capable (guarded to never raise).
- Capability-off → neither the submission nor the overlay ever runs
  (zero cost, zero bytes); no wall-clock anywhere in the module.

**6. The test rail — `test/test_helper.rb` + the pin census.**

- The helper gains `ENV["TART_IMAGE_PROTOCOL"] ||= "none"` beside the
  I111 force-off (:11) and the key joins `SEAT_SCRUB_EXEMPT` (:94 — the
  D4 law); the inject convenience covers the images arm.
- **§g — the frozen pin census (EXACTLY these 28 names; extra pins need
  a PHASE 0 entry, a missing name is a defect):**

  - `test/capabilities_test.rb` (+4):
    `test_termimg_capability_matrix_images_kitty_family_iterm2_null`,
    `test_termimg_capability_override_env_forces_protocol_and_none`,
    `test_termimg_capability_images_share_cached_hash_and_reset`,
    `test_termimg_capability_true_color_family_hardcodes`.
  - `test/terminal_images_test.rb` (NEW, 8):
    `test_termimg_is_image_line_matches_kitty_and_iterm2_sequences`,
    `test_termimg_encode_kitty_letter_params_and_chunking`,
    `test_termimg_kitty_erase_commands_image_placements_all`,
    `test_termimg_encode_iterm2_file_letter_params`,
    `test_termimg_dimensions_png_jpeg_gif_webp_sniffers`,
    `test_termimg_calculate_cell_size_and_rows_letter`,
    `test_termimg_crop_visible_rows_arithmetic`,
    `test_termimg_fallback_row_bytes_and_link_when_capable`.
  - `test/image_overlay_test.rb` (NEW, 12):
    `test_termimg_overlay_transmits_once_then_places_per_change`,
    `test_termimg_overlay_static_frame_emits_zero_bytes`,
    `test_termimg_overlay_scroll_erases_and_replaces_at_new_y`,
    `test_termimg_overlay_geometry_epoch_rebases_visible_set`,
    `test_termimg_overlay_departed_anchor_leaves_silently`,
    `test_termimg_overlay_bottom_clip_crops_kitty_placement`,
    `test_termimg_overlay_iterm2_reemits_cached_sequence`,
    `test_termimg_overlay_byte_cap_falls_back_to_fallback_row`,
    `test_termimg_transmission_cache_reuses_content_generation`,
    `test_termimg_read_block_reserves_image_rows_when_capable`,
    `test_termimg_read_block_off_arm_bytes_held`,
    `test_termimg_markdown_passthrough_rides_escape_line_unwrapped`.
  - `test/tui_test.rb` (+3):
    `test_termimg_session_draw_emits_nothing_when_images_off`,
    `test_termimg_session_draw_places_visible_images_post_flush`,
    `test_termimg_session_exit_deletes_kitty_images_best_effort`.
  - `test/chat_test.rb` (+1):
    `test_termimg_chat_frame_submits_image_rows_when_capable`.

  Every name carries the family token `termimg` (0 defs at base,
  verified cold; the gates' def-grep and minitest filter match EXACTLY
  these). Overlay/session pins assert COMPUTATION and BYTES against an
  INJECTED writer only — deterministic, no pty capture, no wall-clock
  (the I111 binding condition carried). The dimension sniffer pins use
  INLINE base64 literals (no new fixture files — the fixture tree stays
  byte-held).

- **Membership law:** 1708 (base, measured) + 28 = **1736** delivered,
  0F/0E/5S parallel-only; any other number is drift (itemize-and-defend).

### Output format

- All 28 §g pins green standalone (the name-filtered forms in the gates);
  the full parallel suite `PARALLEL_OK runs=1736 … skips=5` +
  `COVERAGE_OK runs=1736 enum=1736`.
- The report carries: the transmitted byte literals for the canonical
  shapes (a 3×5 PNG at known dimensions through `encode_kitty` and
  `encode_iterm2`); the overlay's frame-by-frame byte transcript for the
  scroll scenario (transmit → static zero → delete+place at new y); the
  cache-eviction probe; per-file diff summaries.
- CHANGELOG "Unreleased" entry: the capability images arm + the inline
  image overlay, the erase/redraw ruling cited, the default-safe
  posture, the PNG-only-kitty + no-cell-query deviations recorded; no
  gem/fork/upstream claims.

### Tool guidance (exact verification commands)

- The measurement prefix (every suite-bearing leg; the standing law +
  the V-scrub), then `env $U $V -u BUNDLE_GEMFILE PATH="$P"
  TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par` for manual rig/battery
  runs. NEVER `-W0`.
- The fork override FIRST at any tart tree (Grounds §0).
- The name-filtered minitest legs (the executable `-e` form; the
  `require_relative`-from-`-e` cwd law: paths carry the `test/`
  prefix):
  `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/termimg/"]); …require…'`.
- The frozen gate battery's exact bodies: the ```gates fence below
  (the carried gates extracted from I111's fence by script, era-swapped,
  the new rail var amended in — never retyped freehand).

### Boundaries

- **May touch (the lane's frozen 15-path set — the ```lanes fence is the
  machine-readable source of truth):** the two NEW lib files
  (`terminal_images.rb`, `image_overlay.rb`), `capabilities.rb`,
  `tui.rb`, `render/markdown.rb`, `render/transcript.rb`,
  `render/file_blocks.rb`, `render/chat.rb`, `test/test_helper.rb`,
  `test/capabilities_test.rb`, the two NEW test files,
  `test/tui_test.rb`, `test/chat_test.rb`, `CHANGELOG.md`.
- **Must NOT touch:** `lib/tart/tools/read.rb` +
  `lib/tart/tools/support/mime.rb` (the ENTRY-1 port — the details side
  channel is the contract, unchanged), `lib/tart/link_overlay.rb` +
  `lib/tart/render/text.rb` + `lib/tart/render/edit_block.rb` (frozen
  neighbors; `wrap_row`'s fits-arm passes anchor rows through by
  construction), `lib/tart/core/loop.rb`, the rig harness and every
  scenario file, `test/fixtures/markdown_battery.json` (byte-held;
  sniffer pins use inline literals),
  `Gemfile`/`tart.gemspec`/lock (no new deps — stdlib only), every
  frozen neighbor in the scope gate's sha table.
- No new runtime deps; no image transcoding (D-PNG-ONLY-KITTY); no
  escape byte ever enters a buffer cell, `Render::Markdown` OUTPUT
  bytes, or the transcript scrollback state; no `Draw::CellCmd`; no
  pty-byte capture in the frozen battery; no wall-clock synchronization
  (no cell-size query — D-NO-CELL-QUERY); no Threads/Mutex/CV in lib/.
- Frozen surfaces otherwise byte-intact: the wire/session goldens
  (`WIRE_BODIES_OK`-class literals — the read tool's schema, wire
  shape, and details recording are UNCHANGED; this entry is
  display-side only), the battery fixture, the frozen-neighbor table,
  the 5 known skips, the I111 link-overlay pins (byte-held — the new
  seam is additive).
- Builders never commit (the judge's `git -C <worktree> log 7ce2928..`
  is the proof).

### Lane plan

ONE lane `core` (repo tart). Objective: the whole ENTRY-9 letter above —
the capability images arm, the transmission module, the tool-block
placement, the markdown passthrough, the overlay + erase/redraw
lifetime, the 28 pins, the CHANGELOG. File-touch set: the 15 paths
below (overlap-checked — one lane, no overlap possible). Effort at
dispatch: HIGH (a new overlay mechanism with frozen byte contracts, a
protocol encoder, a capability-arm extension, and a 28-pin census
across five test files).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/capabilities.rb
    - lib/tart/terminal_images.rb
    - lib/tart/image_overlay.rb
    - lib/tart/tui.rb
    - lib/tart/render/markdown.rb
    - lib/tart/render/transcript.rb
    - lib/tart/render/file_blocks.rb
    - lib/tart/render/chat.rb
    - test/test_helper.rb
    - test/capabilities_test.rb
    - test/terminal_images_test.rb
    - test/image_overlay_test.rb
    - test/tui_test.rb
    - test/chat_test.rb
    - CHANGELOG.md
```


## Report

Write your report to `build/I112-terminal-images-core/report.md` (raw
evidence only — tables, numbers, byte literals, command output): the
per-file diff summary; the canonical transmission byte literals (a
3×5 PNG at known dimensions through `encode_kitty` and
`encode_iterm2`); the overlay frame-by-frame byte transcript for the
scroll scenario (transmit → static zero → delete+place at the new y);
the cache-eviction probe; the D4 seat-scrub proof (the force-off
survives a simulated seat scrub); your PHASE 0 docket (itemized
disagreements with the frozen letter, each with the evidence); and a
final `STATUS: COMPLETE` / `STATUS: COMPLETE_WITH_CONCERNS` /
`STATUS: BLOCKED` line.

## Builder Report

### core

# I112 terminal-images — lane `core` builder report

Worktree: `build/I112-terminal-images-core/wt` (branch `lane/I112-terminal-images-core`, base `7ce2928`).
Incremental raw evidence only.

## PHASE 0 — seam verification + disagreement docket

### Seams verified against the base tree (all confirmed, file:line at `7ce2928`)

| Letter cite | Verified |
|---|---|
| `Session#draw` tui.rb:346-353; `writer` :339; `submit_link_rows` :356-359; `emit_link_overlay` :365-380 | ✓ (read; the post-flush idiom + injectable writer confirmed) |
| `TUI.markdown_line` :642; `TUI.run` :507-537 (ensure/restore both arms) | ✓ |
| chat.rb `transcript_widget` :2088-2119, submission :2116-2117 | ✓ (`Capabilities.hyperlinks? && respond_to?(:submit_link_rows)` — the additive sibling shape) |
| file_blocks `read_block_rows` :54-77; `tool_path_href` :206-213; `wrapped_call_rows` :124-140 | ✓ |
| transcript `markdown_lines` :540-551; `tool_block_builder` :866-875 (READ arm :873-874 drops `details` today); replay details :382-386 | ✓ |
| capabilities hyperlinks? :27, `capabilities` :35, `reset!` :41, `detect_capabilities` :65, true_color :76, hash :123 | ✓ |
| test_helper rail :11, `SEAT_SCRUB_EXEMPT` :94, inject convenience :39+, `$stdout`-swap precedent tui_test.rb:242-250 | ✓ |
| `read.rb` details side channel: `@details = {image: {mime_type:, bytes: data.bytesize, path:}}` (read.rb:82) — **`bytes` is the byte COUNT, not the data** | ✓ (shapes the transmission design, see D-0.2) |
| pi oracle: detection matrix terminal-image.ts:70-160, `isImageLine` :207-219, `allocateImageId` :221-224, `encodeKitty` :226-274, erase :276-291, `encodeITerm2` :293-319, metadata/placement :321-456, `cropKittyImageLine` :458-470, cell size :472-527, sniffers :529-668, `renderImage` :670-730, `imageFallback` :750-762 | ✓ (all read verbatim; the letter matches) |
| image.ts:96-160 (60-cell width, default maxHeight, PNG transcode gate), markdown.ts:328/:344, tool-execution.ts:344-381, tui-alt-screen.ts:78-80/:396-401/:1690-1770 | ✓ |
| Pin census: `grep -rn "def test_[a-z_]*termimg" test/` at base = **0 defs**; the 28 §g names all carry the token | ✓ |
| Touch set: 15 paths (2 NEW lib, 2 NEW test) — none conflict with the 24-row frozen-neighbor sha table | ✓ |

### PHASE 0 docket — itemized disagreements / interpretations (none blocking; all resolved IN the letter's favor)

**D-0.1 — the reservation omits pi's default max-height bound (letter rules; flagged for adjudication).**
The frozen letter (§3): "the reservation `rows = calculate_rows(dims, min(60, content_width))`". `calculate_rows`
is the rows-only form (pi `calculateImageRows` :521-527) — **no `maxHeightCells`**. But pi's live Image component
(components/image.ts:122-130) computes `maxHeight = options.maxHeightCells ?? max(1, ceil(maxWidth*cellW/cellH))`
(≈30 rows at width 60) and passes it into `calculateImageCellSize`. A very tall PNG (e.g. 200×2000 px) at the
letter's form reserves `ceil`-scaled rows with **no cap** (hundreds of blank rows); pi caps it near 30.
Evidence: repos/pi/packages/tui/src/components/image.ts:122-130 vs the letter's `calculate_rows`.
**Resolution: implemented the frozen letter exactly** (no height cap in the read-block reservation) — the letter
is the contract; the deviation is presented raw for judge adjudication. Not covered by any of the seven §5
deviations (it is a new, un-enumerated letter-vs-oracle divergence).

**D-0.2 — the transmission reads image data from the anchor's `path` at emission time (forced by the frozen side channel).**
`details[:image]` (read.rb:82, FROZEN) carries `{mime_type:, bytes:, path:}` — `bytes` is the byte COUNT, no image
data rides the channel. The letter's transmission cache ("keyed on `[path, bytes, mime]`", "the base64 happens
ONCE per generation") is therefore satisfied by reading the file at `spec[:path]` once per content generation at
first emission. Consistent with the letter; recorded so the judge sees the data path.

**D-0.3 — the anchor registry carries `columns` beyond the letter's enumerated list.**
The letter (§3) enumerates the registry spec as "the raw path, mime, bytes, dimensions, the placement x offset,
and the reserved row count" — but the kitty transmission needs `c=` (columns) too, and `rows` alone cannot derive
it. I add `columns` (computed at build time by the same `calculate_cell_size` call whose `.rows` is the
reservation) to the spec. Additive to the letter's minimum list; no behavior surface conflicts.

**D-0.4 — a bottom-clipped anchor's FIRST sighting transmits the full geometry (uncropped); the crop applies to
placements only.** The letter: "the TRANSMISSION (first sighting of this content generation) or the
PLACEMENT-ONLY command … A bottom-clipped anchor places with the CROPPED r/y/h". `encode_kitty`'s letter
(pi :226-274) has no `y=/h=` parameters, so the transmission cannot carry the crop; kitty clips the overflow at
the screen bottom (and pi's own alt-screen path renders the transmission line uncropped and lets the terminal
clip). Placements (every sighting after the first) use `crop_placement_rows` per the letter. Letter-consistent
reading; recorded.

**D-0.5 — a passthrough (markdown) kitty anchor whose transmission carries an unregistered `i=` re-emits the raw
sequence on change** (pi `getKittyImagePlacement` returns undefined without registered metadata :428-433; there is
no `c=/r=` geometry to re-place with). Tool-block anchors always register metadata at transmission, so
placement-only applies there. Letter-consistent (the letter's placement-only letter is defined "over the
registered metadata").

No spec-vs-reality blocker found: every named seam exists at the cited lines; the details side channel, the
battery fixture sha, the frozen-neighbor table, and the 0-def `termimg` census all verified cold.

## Progress log

- PHASE 0 complete. Proceeding to implementation.

### Implementation — lib/ complete, smoke-proven

All 8 lib files implemented (capabilities arm, terminal_images, image_overlay, tui wiring, markdown carrier,
transcript threading, file_blocks region, chat submission) + test_helper rails. Cold smoke probe results
(`bundle exec ruby -Ilib -e`, images injected `kitty`):

- `Capabilities.capabilities` under `TART_IMAGE_PROTOCOL=kitty`: `{images: "kitty", true_color: false, hyperlinks: false}`; `=nil` → `{images: nil, …}` (the override composes independently).
- `image_dimensions("/tmp/t112smoke.png","image/png")` → `{width_px: 3, height_px: 5}`.
- `encode_kitty("aGVsbG8=", columns: 3, rows: 5, image_id: 7)` →
  `"\e_Ga=T,f=100,q=2,C=1,c=3,r=5,i=7;aGVsbG8=\e\\"`.
- `encode_iterm2("aGVsbG8=", columns: 3)` →
  `"\e]1337;File=inline=1;size=5;width=3;height=auto:aGVsbG8=\a"`.
- Markdown passthrough (images ON): `"text\n<esc>\nmore"` → `["text"]`, `[Span(text: "", image: <esc>)]`, `["more"]`
  (the escape line interrupts the paragraph — the block-level arm alone never sees continuation lines; the
  paragraph-interrupt arm added in `paragraph_block`, OFF parses byte-identically). Images OFF: the escape
  renders as today's paragraph text (byte-held).
- Overlay delta on a 3×5 PNG anchor (spec `{path, mime, bytes, 3×5 px, columns: 3, rows: 5, x_offset: 1}`),
  epoch `[40, 10]`, anchor at window index 1 — the verbatim transcript is in the Final verification
  section below.

### Pin census — legs A/B (final)

- Leg A (capabilities + terminal_images + image_overlay, name filter `/termimg/`): **24 runs, 222 assertions, 0F/0E/0S**.
- Leg B (tui + chat, name filter `/termimg/`): **4 runs, 11 assertions, 0F/0E/0S**.
- Def census (`grep -cE 'def test_[a-z_]*termimg'`): capabilities 4, terminal_images 8, image_overlay 12,
  tui 3, chat 1 = **28** — EXACTLY the §g names.
- Def-grep `termimg` at base: 0 (cold-verified at PHASE 0).

## Final verification results

### The full parallel suite (the frozen measurement prefix, lane worktree)

```
PARALLEL_OK runs=1736 assertions=12660 failures=0 errors=0 skips=5 workers=8 wall=37.5s
COVERAGE_OK runs=1736 enum=1736
```

- Membership: 1708 (base, cold) + 28 (the §g pins, def-grep-derived) = **1736** — exact.
- 0 failures / 0 errors / 5 skips (the known skips, unedited).
- Suite-par gate: `ARM=delivered new=28 want=1736 … SUITE_PAR_OK arm=delivered want=1736 parallel_wall=37s`.

### The 8 frozen gates (extracted from the arch fence by script, run at the lane tree)

| Gate | Result | Evidence |
|---|---|---|
| termimg-units | GREEN | `TERMIMG_UNITS_OK runs=28 legs=24+4` (leg A 24 runs 0F/0E/0S; leg B 4 runs 0F/0E/0S) |
| marked-oracle | GREEN | `MARKED_ORACLE_OK version=18.0.11 cases=19` |
| md-battery-hold | GREEN | `MD_BATTERY_HOLD_OK sha=4ecd9cc2 runs=48` (fixture sha held; markdown.rb gem-neutral) |
| suite-par | GREEN | `SUITE_PAR_OK arm=delivered want=1736 parallel_wall=37s` |
| scope | GREEN | `SCOPE_OK arm=lane neighbors=24 porcelain=clean` |
| s19-rig | GREEN at the short-path re-prove | `S19_RIG_OK ec=0 continuations=present` |
| parity-sweep | GREEN at the short-path re-prove | `PARITY_SWEEP_OK 5/5` (s16/s9/s2/s7/s10 all ec=0) |
| wire-golden | GREEN modulo the path-derived BODY (same-path swap proof) | see below |

**The s19/parity rig artifact (the standing D3 layout class).** At the lane worktree
(`…/build/I112-terminal-images-core/wt`, a 79-char path) the s19 rig reports 2 unknown-candidate
lines (the footer cwd row + the footer provider prefix) — the frozen scenario letter at long tree
paths, NOT lane work (the I111 report's identical artifact: `build/I111-osc8-hyperlinks-core/report.md`
§s19). Re-prove: the lane tree copied to the short path `/tmp/t112short` runs `S19_RIG_OK ec=0
continuations=present` and `PARITY_SWEEP_OK 5/5`. The judge re-proves at the canonical repos/tart
path post-integration (the digest's standing class).

**The wire-golden BODY (the I105 F9 same-path adjudication class).** The BODY literal is cwd-embedded:

- Lane tree at `/tmp/t112short`: `BODY=067e8d014735fa28d4a12806faa9695282e0144eebf63ae707b5f3544ac01c3e`,
  `NBODY=1`, `TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`.
- BASE tree (repos/tart @ 7ce2928) copied to the SAME path `/tmp/t112short`:
  `BODY=067e8d014735fa28d4a12806faa9695282e0144eebf63ae707b5f3544ac01c3e` — **IDENTICAL to the lane
  tree at the identical path** ⇒ the lane adds ZERO wire bytes; the frozen `25b2d9e9…` literal is the
  canonical-path measurement (the judge re-proves there).
- The parameters digest at the lane tree: `PARAMS=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30`
  → **PARAMS_OK** (byte-held).
- The session golden at the lane tree: **SESSION_GOLDEN_OK** (all seven recorder digests byte-held).
- The gate runs `TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none` — no capability byte enters any wire body.

### Porcelain at the lane tree (never committed)

```
 M CHANGELOG.md
 M lib/tart/capabilities.rb
 M lib/tart/render/chat.rb
 M lib/tart/render/file_blocks.rb
 M lib/tart/render/markdown.rb
 M lib/tart/render/transcript.rb
 M lib/tart/tui.rb
 M test/capabilities_test.rb
 M test/chat_test.rb
 M test/test_helper.rb
 M test/tui_test.rb
?? lib/tart/image_overlay.rb
?? lib/tart/terminal_images.rb
?? test/image_overlay_test.rb
?? test/terminal_images_test.rb
```

Exactly the 15-path touch set (11 modified + 4 new). `git log 7ce2928..` is empty (no commits).
Gemfile.lock UNTOUCHED (the override resolved without a lock movement). No new fixture files
(the sniffer pins use inline base64 literals).

## Canonical transmission byte literals (a 3×5 PNG, 28 raw bytes)

`PNG_3X5 = "iVBORw0KGgoAAAANSUhEUgAAAAMAAAAFAAAAAA=="` (sig + IHDR len 13 + "IHDR" + BE u32 3 + BE u32 5 + CRC):

```
encode_kitty(PNG_3X5, columns: 3, rows: 5, image_id: 7)
  → "\e_Ga=T,f=100,q=2,C=1,c=3,r=5,i=7;iVBORw0KGgoAAAANSUhEUgAAAAMAAAAFAAAAAA==\e\\"

encode_iterm2(PNG_3X5, columns: 3)
  → "\e]1337;File=inline=1;size=28;width=3;height=auto:iVBORw0KGgoAAAANSUhEUgAAAAMAAAAFAAAAAA==\x07"
```

The erase commands (byte-exact):

```
delete_kitty_image(42)        → "\e_Ga=d,d=I,i=42,q=2\e\\"
delete_all_kitty_images       → "\e_Ga=d,d=A,q=2\e\\"
delete_all_kitty_placements   → "\e_Ga=d,d=a,q=2\e\\"
```

The placement-only letter (from the registered metadata, controls filtered to the placement key set):

```
kitty_placement("\e_Ga=T,f=100,q=2,C=1,c=18,r=6,i=21633447;<b64>\e\\")
  → { sequence: "\e_Ga=p,q=2,C=1,c=18,r=6,i=21633447\e\\", rows: 6, image_id: 21633447 }
```

## The overlay's frame-by-frame byte transcript (the scroll scenario)

A 3×5 PNG anchor (spec `{path, mime, bytes, 3×5 px, columns: 3, rows: 5, x_offset: 1}`) submitted at
window index 1; epoch [40, 10]; images injected `kitty` (verbatim re-run, `bundle exec ruby -Ilib -e`):

```
F1 (transmit): "\e_Ga=d,d=a,q=2\e\\\e[2;2H\e_Ga=T,f=100,q=2,C=1,c=3,r=5,i=1944724746;iVBORw0KGgoAAAANSUhEUgAAAAMAAAAFAAAAAA==\e\\"
F2 (static):   ""
F3 (scrolled to index 0):
               "\e_Ga=d,d=a,q=2\e\\\e[1;2H\e_Ga=p,q=2,C=1,c=3,r=5,i=1944724746\e\\"
```

(transmit ONCE per content generation → static zero → delete-all-placements + placement-only at the
new y. The pins use the 720×480 fixture: `…c=18,r=6,i=<random>…`; the bottom-clip pin's cropped
placement is `\e_Ga=p,q=2,C=1,c=18,i=<id>,y=0,h=320,r=4\e\\`.)

## The cache-eviction probe (the pi bounds law, tui-alt-screen.ts:78-80)

17 distinct content generations entered/departed one per frame (720×(480+n) PNGs; epoch [40, 10]):

```
f1…f16: each frame = clear + one transmission (107 bytes), evicted=[]
f17   : bytes=136 evicted=["1864227599"] has_transmission=true
        → the 17th insert exceeds MAX_CACHED_TRANSMISSIONS(16); the OLDEST OFFSCREEN generation
          (anchor 0's upload, id 1864227599) evicts and `delete_kitty_image(1864227599)`
          ("\e_Ga=d,d=I,i=1864227599,q=2\e\\") rides the frame bytes
cache after: size=16, generations span [2, 17]
```

## The D4 seat-scrub proof (the force-off survives a simulated seat scrub)

Probe: a herdr-style seat (`TERM_PROGRAM=herdr`, no rail vars set), require test_helper, then the
I104 require-time scrub:

```
=== with the exemption (the delivered shape) ===
after_require: HYPERLINKS="0" IMAGE_PROTOCOL="none"
after_scrub:   HYPERLINKS="0" IMAGE_PROTOCOL="none"   ← the force-off SURVIVES
capabilities:  images=nil hyperlinks=false            ← the OFF arm at every seat

=== control: the pre-fix exempt list (no TART_IMAGE_PROTOCOL — the I111 failure shape) ===
control_after_scrub: IMAGE_PROTOCOL=nil (DELETED = the force-off died)
```

The control reproduces the I111 integrate-fix mechanism exactly: without the exempt membership the
require-time scrub deletes the force-off and ambient detection shapes every non-injecting test.

## Per-file diff summaries

| File | Change |
|---|---|
| `lib/tart/capabilities.rb` | The images arm lands in the ONE cached hash: `images?` (:27-area), the per-arm `{images, true_color, hyperlinks}` triples (the family/WT/alacritty-vscode-zed/jediterm/Windows arms hardcode `true_color: true` per pi :92-:130; tmux/screen/herdr/unknown keep the hint), `TART_IMAGE_PROTOCOL` override parse (`parse_protocol_override`, `:unset` sentinel), the final spread composes both rails independently. The probe seam, `reset!`, and the tmux probe are untouched. |
| `lib/tart/terminal_images.rb` (NEW, 468 lines) | `image_escape_line?`, `encode_kitty` (chunking letter), the three erase commands, `encode_iterm2`, the four bounded sniffers (+ `image_dimensions(path, mime)` over a 64 KiB read), `cell_dimensions`/`cell_dimensions=` (default 9×18), `choose_less_distorted_cell_count` + `calculate_cell_size` + `calculate_rows`, `register_kitty_metadata` (generation counter, 1000-entry bound), `kitty_placement` (the filtered-control placement letter over the multi-chunk walk), `crop_placement_rows` (bottom-edge crop, hidden=0), `fallback_row` (the `[Image: …]` row with the hyperlinked `~/`-shortened filename, clipped), `INLINE_BYTE_CAP` (8 MiB). Stdlib only; no Thread/Mutex/CV. |
| `lib/tart/image_overlay.rb` (NEW, 281 lines) | The class-level WeakRef identity anchor registry (record/lookup/compact/anchor_count) + the per-session delta state: `emissions(rows, y0:, x0:, epoch:)` (static → `""`; any change → kitty clear-first + per-anchor transmit-or-place, iterm2 cached-sequence re-emit), the transmission cache (content-keyed, 16/32 MiB/64 MiB bounds, offscreen-first eviction emitting `delete_kitty_image`), the bottom-clip crop control rewrite, the random image ids. |
| `lib/tart/tui.rb` | `Session` gains `@image_overlay`, `submit_image_rows`, `emit_image_overlay` (after the link overlay, same injectable writer + epoch law; marks the session for cleanup when capable), `image_exit_cleanup` (best-effort `delete_all_kitty_images`, never raises), `draw` flushes both overlays; `TUI.markdown_line` records the passthrough anchor (produced Line → spec, one `respond_to?(:image)` check per span); `TUI.run`'s ensure calls the exit cleanup BEFORE the restore, BOTH arms. Requires for the two new lib files (lib/tart.rb byte-held). |
| `lib/tart/render/markdown.rb` | `Span` gains `image` (additive, the `href` precedent); `parse_blocks` gains the gated `[:image_line, line]` arm (after the structural matches, before the paragraph fallback) and the paragraph-interrupt arm in `paragraph_block` (pi checks RENDERED lines; an escape line ends the paragraph and becomes its own block); `render_block` emits `[Span.new(text: "", image: line)]` — zero visible width, the escape never enters a cell. OFF parses byte-identically; the file never names RatatuiRuby. |
| `lib/tart/render/transcript.rb` | `tool_block_builder`'s READ arm threads `details` into `read_block_rows`; `markdown_lines` special-cases image-carrying rows BEFORE the themed re-span map — the anchor row bypasses theming/padding and rides `TUI.markdown_line` unpadded (pi markdown.ts:328/:344). |
| `lib/tart/render/file_blocks.rb` | `read_block_rows` gains `details: nil` and appends `read_image_region` between the result rows and the final pad: dims via the bounded sniffer, reservation `calculate_cell_size(dims, min(60, content_width))` blank panel rows with the FIRST registered as the anchor (spec + x offset + count), or the fallback row (over-cap / kitty-non-PNG / dims-absent); both toggle states; the pending block never reaches it; OFF renders nothing. |
| `lib/tart/render/chat.rb` | The additive submission beside the frozen link submission: `Capabilities.images? && respond_to?(:submit_image_rows)` → `submit_image_rows(window, y0: 0, x0: 0)`. |
| `test/test_helper.rb` | `ENV["TART_IMAGE_PROTOCOL"] ||= "none"` beside the I111 force-off; the key joins `SEAT_SCRUB_EXEMPT` (the D4 law); the `with_images` inject convenience (the `with_hyperlinks` sibling). |
| `test/capabilities_test.rb` | +4 pins (the §g names); `DETECTION_KEYS` gains `TART_IMAGE_PROTOCOL` (the pins scrub it — the detection matrix never reads ambient env). |
| `test/terminal_images_test.rb` (NEW, 254 lines) | The 8 §g pins; inline base64 literals only. |
| `test/image_overlay_test.rb` (NEW, 289 lines) | The 12 §g pins; per-row identity lookups only (the D3 law); direct overlay calls + injected writers, no pty, no wall-clock. |
| `test/tui_test.rb` | +3 session pins (the `$stdout`-swap precedent; the raising-writer best-effort arm). |
| `test/chat_test.rb` | +1 chat pin (the full-frame submission through the passthrough anchor). |
| `CHANGELOG.md` | The Unreleased/Changed entry: the capability images arm + the inline image overlay, the erase/redraw ruling cited, the default-safe posture, the four recorded deviations, no gem/fork/upstream claims. |


## Notes for the judge

- The D-PASSTHROUGH-GATED parse gating rides `parse_blocks` AND `paragraph_block`'s continuation
  loop: pi's isImageLine checks the RENDERED lines (markdown.ts:328 — the passthrough applies
  wherever the escape line lands), so a source escape line must interrupt a paragraph too, or the
  block-level arm never sees it (measured: `"text\n<esc>\nmore"` parsed as ONE paragraph before the
  interrupt arm). OFF parses byte-identically in both arms (the battery + the full suite prove it).
- The I111 link-overlay pins, the markdown battery, the frozen neighbors, the wire goldens (TOOLS /
  params / session), and the 5 skips are all byte-held UNEDITED (the full suite + gates prove it).
- The `t112cache` scratch under the worktree is the suite-par gate's own absent-arm cache idiom
  (excluded by the scope gate's `^t[0-9]` tolerance; the delivered arm bypasses the cache).

STATUS: COMPLETE_WITH_CONCERNS
- D-0.1 (PHASE 0 docket): the frozen letter's read-block reservation (`calculate_rows`, no height
  cap) diverges from pi's Image component (components/image.ts:122-130 caps rows at
  ~maxWidth·cellW/cellH ≈ 30) — a very tall PNG reserves proportionally many blank rows. Implemented
  in the letter's favor (the letter is the contract); flagged raw for adjudication. None of the
  seven §5 deviations covers it.
- The s19/parity rigs report unknown-candidate artifacts at the 79-char lane-worktree path — the
  standing D3 layout class (I111-identical), cured by the short-path re-prove with the FULL lane
  tree (S19_RIG_OK, PARITY_SWEEP_OK 5/5); the judge re-proves at the canonical path post-integration.
- The wire-golden BODY literal is cwd-embedded: the frozen `25b2d9e9…` is the canonical-path
  measurement; the same-path swap at `/tmp/t112short` proves BASE ≡ LANE byte-for-byte
  (`067e8d01…` both) — the lane adds zero wire bytes. TOOLS/params/session goldens exact at the
  lane tree directly.

## Verdict

### Disagreement rulings (every PHASE 0 docket item adjudicated; premises re-verified at base + the pi oracle)

- **D-0.1 (reservation omits pi's max-height bound) — ACCEPT.** The premise verifies at the oracle: pi's Image component computes `maxHeight = options.maxHeightCells ?? max(1, ceil(maxWidth·cellW/cellH))` (image.ts:99-101, ≈30 rows at width 60 on 9×18 cells) and passes it into `calculateImageCellSize`, while pi's own `calculateImageRows` (terminal-image.ts:521-527 — the letter's exact citation) passes NO height bound. The frozen letter names the rows-only form; the builder implemented the letter exactly and itemized the divergence raw rather than silently "fixing" it — the correct posture under the freeze law (BRIEF §8: the spec letter is the contract mid-iteration). The divergence is worst-case cosmetic (a very tall image reserves proportionally many blank rows; zero wrong bytes, no allocation hazard — the rows are cheap blank Lines). Recorded for the ENTRY-10 re-pin, where pi-parity gaps are re-priced. Not a defect against any AC: AC3's floor IS the letter's reservation form, and the reserve pin asserts it.
- **D-0.2 (transmission reads the file at `spec[:path]` once per generation) — ACCEPT.** Forced by the frozen side channel: read.rb:82 (FROZEN, untouched) records `bytes:` as the byte COUNT — no image data rides `details`. The letter's cache key `[path, bytes, mime]` and its "base64 ONCE per content generation" are satisfied by the once-per-generation file read at first emission; every re-sighting rides the cache (pinned: the re-entry never re-transmits). Letter-consistent; the data path is now judge-visible.
- **D-0.3 (the registry spec carries `columns` beyond the letter's enumerated list) — ACCEPT.** `encode_kitty`'s `c=` control cannot be derived from `rows` alone; the columns value is computed by the same `calculate_cell_size` call whose `.rows` is the reservation. Additive to the letter's minimum spec; no behavior surface conflicts.
- **D-0.4 (bottom-clipped first sighting transmits uncropped; crop applies to placements only) — ACCEPT.** pi's `encodeKitty` (:226-274) has no `y=`/`h=` controls — the transmission cannot carry a crop; pi's own alt-screen renders the transmission line uncropped and lets the terminal clip. The crop (`crop_placement_rows`, hidden=0 — the bottom-edge-only clip) applies to every placement sighting, exactly as the letter's placement arm reads. Letter-consistent.
- **D-0.5 (a passthrough kitty anchor without registered metadata re-emits the raw sequence) — ACCEPT.** pi `getKittyImagePlacement` returns undefined without registered metadata (:428-433); the letter defines the placement-only command "over the registered metadata". Tool-block anchors always register at transmission; the raw-sequence re-emit is the only letter-consistent behavior for authored-in passthrough lines.

**COMPLETE_WITH_CONCERNS docket beyond §phase0 — both adjudicated as the standing classes, no lane defect:**
- **s19/parity red at the 79-char lane worktree — the standing D3 lane-path layout class (I111-identical).** Independently cured by the judge: the FULL lane tree copied to a short path runs `S19_RIG_OK ec=0 continuations=present` and `PARITY_SWEEP_OK 5/5` (both rail kill switches + the H/V scrubs per the digest's law). Canonical-path re-prove happens post-integrate at repos/tart.
- **wire-golden BODY cwd-embedding — the I105 F9 same-path class.** Independently proven: the same-path swap at `/tmp/t112j` gives BASE ≡ LANE byte-for-byte (`BODY=11655284…` both, `TOOLS=af3bf2d7…` = the frozen literal) — the lane adds ZERO wire bytes; and the frozen canonical literal itself re-proves at repos/tart @ 7ce2928 (`BODY=25b2d9e9…`, `NBODY=1`). TOOLS/params/session goldens green at the lane tree directly.

### Acceptance Criteria integrity

`architect verify terminal-images`: 4×PASS (frozen sections untouched since freeze `886cc68`; no builder commits — `git -C wt log 7ce2928..` empty; scratch report present; in-bounds). The arch-file diff since the freeze is append-only (the Builder Report transcription; the template placeholder comment removed). Gate battery run COLD at the lane worktree: termimg-units, marked-oracle, md-battery-hold, suite-par, scope GREEN; the three rig-bearing legs red only on the lane-path class, cured above.

### Per-AC rollup (from the cold gate transcripts + the diff)

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 — the capability images arm (ONE cached hash, shared override parse, independent composition, trueColor hardcodes, hyperlinks byte-held) | TERMIMG_UNITS_OK legs 24+4; the 4 capability pins green; the diff lands per-arm triples exactly per pi :70-139; `TART_IMAGE_PROTOCOL=kitty` + `TART_HYPERLINKS=0` pinned composing independently; hostile-seat suite green (ambient detection shapes nothing) | §8 | PASS |
| AC2 — the transmission module (the pi protocol letter, allocation-bounded) | The 8 terminal_images pins green; byte literals verified (`\e_Ga=T,f=100,q=2,C=1,c=3,r=5,i=7;…`, 4096-char chunking m=1/m=0, the three erase commands, the iterm2 BEL letter); INLINE_BYTE_CAP = 8 MiB + HEADER_READ_BYTES = 64 KiB in code; base64 once per generation (pinned + the judge's eviction probe: the 17th insert evicts the oldest offscreen generation with `d=I` riding the frame) | §2, §8 | PASS |
| AC3 — the read-block placement (details threading, reservation/fallback, OFF byte-identity) | The reserve pin + the off-arm pin green (both toggle states, byte-identical, no registration); the note stays in every arm; the pending path (`pending_read_block_rows`) never reaches the region; the sweep family re-derives at any width | §8 | PASS |
| AC4 — the markdown passthrough (gated, unpadded, one row, gem-neutral) | The passthrough pin green (ONE row, zero-width, registered verbatim, never wrapped/padded/themed); md-battery-hold GREEN (fixture sha `4ecd9cc2…` byte-held, 48/48); markdown.rb names no gem and emits no escape — the carrier field only | §8 | PASS |
| AC5 — the overlay lifetime (erase/redraw, static zero, bounded cache, exit cleanup, capability-off = nothing) | The 12 overlay pins + 3 session pins + the chat pin green, all injected-writer; static frame ZERO bytes pinned; kitty clear-first + transmit-once/place pinned (the scroll transcript reproduced: transmit → static zero → delete+place at the new y); iterm2 cached re-emit pinned; the exit cleanup both run arms incl. the raising writer; capability-off pinned zero bytes | §8 | PASS |
| AC6 — default-safety, membership, confinement | Suite-par GREEN: `PARALLEL_OK runs=1736 … 0F/0E skips=5` + `COVERAGE_OK 1736/1736` — want 1708+28 derived in-gate, delivered exact; re-proved at a hostile seat (ambient TART_* kept, TERM_PROGRAM=herdr + every leak-prone detection var): 1736 green — the D4 law held (micro-probe both arms: with the exemption the force-off survives the scrub; the pre-I112 control list deletes it — the I111 failure shape reproduced); scope GREEN lane arm (24-row neighbor table byte-held, porcelain = exactly the 15-path set, Gemfile.lock untouched) | §2, §8 | PASS |
| AC7 — the no-regression instruments | marked-oracle GREEN (18.0.11, 19 cases); s19 + parity 5/5 GREEN at the judge's short-path re-prove (both kill switches, deterministically images-off); wire goldens: TOOLS `af3bf2d7…` + params `d4cc39c6…` + session digests byte-exact at the lane tree; BODY same-path swap BASE ≡ LANE `11655284…` + the canonical literal `25b2d9e9…` re-proved at repos/tart @ base — display-side only, zero wire bytes | §8 | PASS |

### Frozen OQs

OQ-1 RATIFIED (the post-flush overlay + erase/redraw delta is the owner ruling's faithful port — verified in code, pins, and probes). OQ-2 RATIFIED (all seven §5 deviations implemented as bounded and itemized; D-UNDER-EMISSION remains the carried I111 residual class). OQ-3 RATIFIED (census EXACTLY 28 §g names — def-grep 4+8+12+3+1; membership 1708+28=1736 delivered exact). OQ-4 RATIFIED (the rail law extended; D4 proven at the hostile seat). OQ-5 RATIFIED (the 15-path touch set; transcript.rb in, text.rb/link_overlay.rb neighbors byte-held — the scope table proves it). OQ-6 RATIFIED (D-no-rig-scenario per the I111 gate-economy precedent; the ON arm carried by deterministic injected-writer pins; live decode stays owner-side).

### Iteration

**CONTINUE.** The diff is faithful to the frozen Specification end to end — the capability arm rides the ONE cached hash with independent override composition, the transmission module is pi's letter byte-exactly with both allocation bounds, the erase/redraw delta emits zero bytes on static frames and deletes-placements-then-replaces per change, and the OFF arm is byte-identical at every seat — with membership arithmetic exact (1736) and the three lane-path gate artifacts cured as the standing classes. Judge notes for the record (not defects): the D-0.1 pi-parity gap (no reservation height cap vs pi's ~30-row default) is the one genuine letter-vs-oracle divergence to re-price at ENTRY 10; the image-id range `rand(1..0xfffffffe)` sits one value short of pi's [1, 0xffffffff] (no byte contract depends on it).
