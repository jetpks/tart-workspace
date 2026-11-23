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
`architect rehearse terminal-images` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze terminal-images` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse terminal-images` — before the freeze, while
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
subsection per lane. A copy is written to build/I112-terminal-images-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section terminal-images prompt --append --lane <lane> --from build/I112-terminal-images-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I112-terminal-images-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence terminal-images --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section terminal-images verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify terminal-images`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
