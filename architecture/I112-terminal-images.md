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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section terminal-images specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision terminal-images`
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
