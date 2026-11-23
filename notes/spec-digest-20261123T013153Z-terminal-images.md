# Spec digest — I112 terminal-images FROZEN (2026-11-23T01:31Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 9 (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`);
the previous digest is
`notes/spec-digest-20261123T003851Z-osc8-hyperlinks.md`, whose conventions
are ALL carried forward binding, on top of the I108–I111 lists.)

## The frozen iteration

- Iteration `terminal-images` (ordinal 112), arch file
  `architecture/I112-terminal-images.md`. Freeze SHA (space.yaml):
  **`886cc6847df3888c779bda5b0d25ac594b1281f8`** (= the prompt-record
  commit; the sha-recording commit is `0035b85`). ONE lane `core`, repo
  tart (15-path touch set).
- Operative rehearsal stamp (the declared vector, produced from the
  frozen bytes): **`build/rehearse/I112-terminal-images-20261122T183102.303888.md`**
  = **7 GREEN / 1 RED** — RED exactly on the one declared-new gate
  (`termimg-units`, the two-leg 28-pin name filter: 0 runs at base = the
  declared RED, both legs' mechanics proven ec=0, clean discriminating
  FAIL line); GREEN on `marked-oracle`, `md-battery-hold`, `suite-par`,
  `scope`, `s19-rig`, `parity-sweep`, `wire-golden`. The stamp's
  "unsupported flag(s): v / no path operand" lines are the runner's
  STATIC grep-usage analyzer choking on piped greps — advisory noise,
  NOT gate results (the I108–I111 class).
- Base: repos/tart @ **`7ce2928`** on the standing branch
  **`project/ratatui-event-fd-seam`** (the I111 integrated tip `ca3d2b8`
  + the driver's D3+D4 test-infra integrate-fix). The lane cuts from
  `7ce2928`; integration goes `--into project/ratatui-event-fd-seam`. NO
  PUSH.
- Sections recorded via `architect section` (ZERO direct arch-file
  edits); the recorded ```gates fence round-trips byte-identically against
  the cold-verified gate sources (the three `cmd: |-`-heritage carried
  gates modulo the single standard trailing newline — verified
  programmatically); the recorded ```lanes fence byte-identical against
  the Specification scratch; the recorded `### core` prompt subsection
  byte-identical against its scratch modulo the CLI's trailing separator
  line.

## The deliverable's shape (one paragraph, the frozen contract)

**The I111 post-flush overlay's SIBLING for images, erase/redraw per the
owner's 2026-11-21 ruling** (images never live in the scrollback
buffer): the ratatui buffer renders image regions as BLANK reserved rows
(read-tool block: `rows = calculate_rows(dims, min(60, content_width))`
blank panel rows, first one the registered anchor; markdown passthrough:
ONE unpadded row per image-escape line, pi markdown.ts:328/:344);
`Session#draw` — after the link overlay, through the same injectable
writer — emits per changed frame: kitty → `delete_all_kitty_placements`
then re-place every visible anchor (transmit ONCE per content generation
`[path, bytes, mime]`, placement-only `\e_Ga=p,q=2,C=1,c=,r=,i=\e\\`
thereafter, cropped r/y/h at the bottom edge); iterm2 → the CACHED
encoded sequence at each visible anchor's (y,x) (no re-encode; erase by
construction — iterm2 inline images are in-flow cells); static frames
(identity-, position-, geometry-epoch-, generation-stable) emit ZERO
bytes. `Tart::Capabilities` gains the images arm (kitty/ghostty/wezterm/
warp → "kitty"; iterm → "iterm2"; every other arm nil — byte-held), the
`TART_IMAGE_PROTOCOL` override ("kitty"/"iterm2" force, "none"/"0" nil,
case-insensitive), and the trueColor family hardcodes (family+jediterm+
Windows arms → true; tmux/screen/herdr/unknown keep the hint) — NO
second matrix. `TerminalImages` (NEW) ports the protocol letter:
`encode_kitty` (a=T,f=100,q=2,C=1 + 4096-char chunking), the three erase
commands, the placement-extraction letter, `encode_iterm2`
(inline=1,size=,width=,height=auto,BEL), the four bounded dimension
sniffers, the 9×18-default cell geometry with the aspect-optimizing
pass, the crop arithmetic, `imageFallback` (`[Image: …]`, hyperlinked
filename when capable). The read-block placement consumes the FROZEN
I57 details side channel (read.rb/mime.rb untouched); the OFF arm is
byte-identical to today for every input. 28 declared pins in 5 files, 0
superseded, membership **1708 → 1736** (family token `termimg`, 0 defs
at base).

## MATERIAL facts recorded (the judge must know)

- **The seven frozen deviations (Grounds §5, each with its reason):**
  D-PNG-ONLY-KITTY (no transcoder — the no-new-deps law; kitty gets PNG
  f=100 only; iterm2 takes every ENTRY-1 mime inline; ENTRY 10 re-prices
  the transcode), D-NO-CELL-QUERY (the `ESC[16t` live query CUT — input-
  path interleaving risk; default 9×18 px injectable), D-FALLBACK-ONLY-
  CAPABLE (pi renders the fallback row on null terminals; tart's OFF arm
  must be today's bytes — the fallback renders only when capable but not
  transmittable), D-CAP (8 MiB inline transmission cap — pi caps only
  the offscreen cache 16/32 MiB/64 MiB, which tart ALSO ports), 
  D-HEADER-READ (64 KiB bounded sniffer reads), D-PASSTHROUGH-GATED
  (pi's markdown passthrough is capability-agnostic; tart gates it so
  the OFF arm is byte-identical for every input), D-UNDER-EMISSION
  (anchors under selection/rail/flash/pill composition are identity-lost
  for that frame — the I111 residual class, cosmetic).
- **The trueColor family hardcode is IN this entry's scope** (the I111
  capabilities.rb file comment named it: "the windows/jediterm arms'
  hardcoded trueColor nuance is that entry's work") — pi :92-:130
  hardcodes `trueColor: true` in the family/jediterm/Windows arms; tart
  computed the hint everywhere (capabilities.rb:76/:123 at base).
- **The D4 law is IN the deliverable**: `ENV["TART_IMAGE_PROTOCOL"] ||=
  "none"` in test_helper AND the key in `SEAT_SCRUB_EXEMPT` (:94 at
  base) — without the exempt membership the I104 require-time scrub
  deletes the force-off at every seat (the I111 integrate-fix mechanism:
  benign seats mask it, a herdr/tmux seat goes 13-red).
- **The frozen-neighbor table MOVED**: `lib/tart/render/transcript.rb`
  was an I111 neighbor, is now IN the touch set (the READ-builder details
  threading + the passthrough row special-case in `markdown_lines`);
  `lib/tart/render/text.rb` (I111 touch) and `lib/tart/link_overlay.rb`
  (I111 deliverable) are now 24-row-table NEIGHBORS (held). `wrap_row`
  needs NO change: a zero-visible-width anchor row passes through
  `return [row] if row.empty? || … <= width` (text.rb:44-54).
- **pi's write tool has NO image content** (verified cold — write.ts has
  zero image references): the plan's "read/write image previews" resolve
  to the READ tool's result blocks; the frozen placement surface is the
  read tool block only.
- **The submission seam is ADDITIVE**: `submit_image_rows(rows, y0:,
  x0:)` beside the frozen `submit_link_rows` (the I111 chat pins stay
  byte-held); `transcript_widget` submits when `Capabilities.images?`
  too. The exit cleanup rides `TUI.run`'s ensure (tui.rb:507-537, both
  arms) — best-effort `delete_all_kitty_images` before the restore (pi
  beforeTerminalStop :396-401).

## Verification commands actually used (exact, tested this session)

- The measurement prefix (every suite-bearing leg): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`. Cold at
  base: `PARALLEL_OK runs=1708 assertions=12369 failures=0 errors=0
  skips=5 workers=8 wall=40.7s` + `COVERAGE_OK 1708/1708`.
- **The rig-bearing caps law (extended by I112)**: `H=` (HERDR_* scrub)
  + `V=` (the detection-env scrub: TERM_PROGRAM, TERMINAL_EMULATOR,
  KITTY_WINDOW_ID, GHOSTTY_RESOURCES_DIR, WEZTERM_PANE, ITERM_SESSION_ID,
  WT_SESSION, WARP_SESSION_ID, WARP_TERMINAL_SESSION_UUID) AND **BOTH
  rail kill switches** — `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color …`.
- The fork override (idempotent, present in `.bundle/config`):
  `FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby;
  bundle config set --local local.ratatui_ruby "$FORK"`.
- The declared-RED legs (both proven at base, ec=0, 0 runs, clean FAIL):
  leg A `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n",
  "/termimg/"]); require_relative "test/capabilities_test" if
  File.exist?("test/capabilities_test.rb"); ["test/terminal_images_test",
  "test/image_overlay_test"].each { |f| require_relative f if
  File.exist?("#{f}.rb") }'`; leg B `… -e 'ARGV.replace(["-n",
  "/termimg/"]); %w[test/tui_test test/chat_test].each { |f|
  require_relative "#{f}.rb" }'`. **`require_relative` from `-e` resolves
  against the cwd — paths carry the `test/` prefix.**
- Gate extraction + round-trip: `ruby /tmp/t112u/extract.rb
  architecture/I111-osc8-hyperlinks.md /tmp/t112u/gates-src` (LAST
  ```gates fence, `YAML.safe_load(permitted_classes: [Symbol], aliases:
  true)`), era-swap + amend via `/tmp/t112u/prep-carried.rb` (targeted
  gsub patches, each hit-count printed — never retyped), `sh -n` each,
  then run each at repos/tart. ALL 8 bodies ran COLD at base before
  rehearse: 7 GREEN + termimg-units RED-as-declared. The new gate bodies
  were authored fresh at `/tmp/t112u/gates-src/termimg-units.cmd` +
  `scope.cmd` (the 24-row want-table generated INTO the body from
  `shasum -a 256` output at `7ce2928`).
- CLI sequence (exact): `architect section terminal-images grounds
  --from /tmp/t112u/grounds.md` → `… specification --from
  /tmp/t112u/SPEC-body.md` → `… acceptance-criteria --from
  /tmp/t112u/AC-body.md` → prompt assembled BY SCRIPT to
  `/tmp/t112u/prompt-core.md` (sha
  `69631ee9184e4f4aa1287b1ec5f876fc842a452e5ed16206536057d0c1fd15f0`),
  copied byte-identical to
  `build/I112-terminal-images-core/prompt.md`, recorded via `prompt
  --append --lane core --from` (commit `886cc68` = the freeze SHA) →
  `architect rehearse terminal-images --color never` → `architect freeze
  terminal-images`. Run as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT
  (the agent socket is LOAD-BEARING for every gpg-signed commit).

## Repo seams this iteration touches or discovered

- Touching (the lane's 15 paths): `lib/tart/capabilities.rb` (images
  arm), NEW `lib/tart/terminal_images.rb`, NEW `lib/tart/image_overlay.rb`,
  `lib/tart/tui.rb` (Session#draw second overlay + submit_image_rows +
  markdown_line anchor registration + run-exit cleanup),
  `lib/tart/render/markdown.rb` (Span.image + the gated `[:image_line]`
  block production), `lib/tart/render/transcript.rb` (READ-builder
  details threading at :866-875 + the markdown_lines :540-551 passthrough
  special-case), `lib/tart/render/file_blocks.rb` (read_block_rows image
  region), `lib/tart/render/chat.rb` (the second submission),
  `test/test_helper.rb` (force-off + SEAT_SCRUB_EXEMPT), the two NEW
  test files, `test/capabilities_test.rb` (+4), `test/tui_test.rb` (+3),
  `test/chat_test.rb` (+1), `CHANGELOG.md`.
- Frozen-neighbor table = the scope gate's 24 rows (all measured at
  `7ce2928`): the I111 18-row table MINUS `transcript.rb` (now touched)
  PLUS `lib/tart/render/text.rb`, `lib/tart/render/edit_block.rb`,
  `lib/tart/link_overlay.rb`, `test/markdown_test.rb`,
  `test/link_overlay_test.rb`, `test/render/text_test.rb`,
  `test/render/edit_block_test.rb`.
- Discovered — the seam map for the builder (line numbers at `7ce2928`):
  `Session#draw` tui.rb:346-353; `writer` :339; `submit_link_rows`
  :356-359; `emit_link_overlay` :365-380; `TUI.markdown_line` :642;
  `TUI.run` :507-537; `osc52_copy` :700; chat.rb `transcript_widget`
  :2088-2119 (the :2116-2117 submission site); file_blocks
  `read_block_rows` :54-77, `read_call_rows` :160, `tool_path_href`
  :206-213, `wrapped_call_rows` :124-140; transcript.rb `markdown_lines`
  :540-551, `tool_block_builder` :866-875 (READ arm :873-874 drops
  details today), the replay details flow :382-386; capabilities.rb
  hyperlinks? :27, capabilities :35, reset! :41, detect_capabilities
  :65, true_color :76, the hash :123; test_helper rail :11,
  SEAT_SCRUB_EXEMPT :94, the inject convenience :39+; the $stdout-swap
  precedent test/tui_test.rb:242-250.
- Discovered — pi letter cites (oracle-v1.1.0): detection
  terminal-image.ts:70-160 (images matrix :91-139; trueColor hardcodes
  :92-:130; the PI_IMAGE_PROTOCOL override :151-156);
  `isImageLine` :207-219; `allocateImageId` :221-224; `encodeKitty`
  :226-274; erase commands :276-291; `encodeITerm2` :293-319; the
  metadata registry + placement extraction :321-456 (placement keys
  :392-411); `cropKittyImageLine` :458-470;
  `calculateImageCellSize` :481-527 (aspect pass :472-479; default cell
  9×18 :41-48); the dimension sniffers :529-668; `renderImage` :670-730;
  `imageFallback` :750-762. The Image component
  components/image.ts:96-160 (the PNG transcode :103-111, the row
  reservation :122-146, the 60-cell width settings-manager.ts:59). The
  markdown passthrough markdown.ts:328/:344. The tool-result placement
  tool-execution.ts:344-381. The alt-screen erase/redraw +
  cache bounds tui-alt-screen.ts:78-80, :1690-1770, :396-401,
  :428-479.
- Carried — the wire BODY literal `25b2d9e9…c1ced` / TOOLS `af3bf2d7…` /
  params `d4cc39c6…` / SESSION_GOLDEN_OK all re-verified byte-exact cold
  at `7ce2928` this session (with the V-scrub + BOTH rail vars; the
  t111→t112 era-swap renamed the sandbox path consistently inside the
  digester, so the BODY literal is unchanged). The s9 lane-worktree
  layout artifact judges by canonical-path re-prove (the standing class).

## House conventions the next spec must honor (deltas; the I105–I111 lists carry)

- **The rail-var law (extended):** the capability rail now has TWO kill
  switches (`TART_HYPERLINKS`, `TART_IMAGE_PROTOCOL`); every rig-bearing
  gate leg passes BOTH; every force-off rail var must join
  `SEAT_SCRUB_EXEMPT` (the D4 law — the I104 require-time scrub deletes
  non-exempt TART_* keys, killing the force-off silently).
- **The family-token law**: `termimg` verified (a) 0 defs at base, (b)
  matches all 28 §g names. Membership self-derivation: 1708 + def-grep.
- **The carried-gate discipline, repeated**: extract from the prior
  iteration's fence BY SCRIPT, era-swap + amend by targeted gsub with
  hit-counts printed, `sh -n`, run COLD at base, round-trip the recorded
  fence byte-identity. `cmd: |-`-heritage bodies re-record as `cmd: |`
  (single trailing-newline difference — verify modulo that newline).
- **String-literal authoring hazard (this session's cold-caught defect ×2):**
  a missing closing quote in a Ruby patch-script string cascades phantom
  parse errors lines away; a sed escape mismatch silently no-ops. After
  every scripted patch, VERIFY hit-counts and re-parse.
- The declared-RED law; the absent-arm cache idiom (T112_CACHE/t112cache);
  rehearsal-stamp analyzer noise is advisory; the Summary vector is
  operative; shas generated INTO gate bodies; `architect freeze` records
  CURRENT HEAD — record the prompt BEFORE freeze (held: `886cc68` =
  prompt commit = freeze SHA).
- `require_relative` from `-e` resolves against the cwd — `test/`
  prefixes mandatory.

## Decisions taken (one-line reasons)

- D-mechanism: the post-flush image overlay, erase/redraw (the owner
  ruling; the I111 idiom's sibling; Buffer::diff already proves cells
  cannot carry escapes).
- D-kitty-letter: deleteAllKittyPlacements-then-replace on any change;
  transmit-once-per-content-generation `[path, bytes, mime]`; placement
  controls filtered per pi's key set; static frames zero bytes.
- D-iterm2-letter: cached-sequence re-emit at (y,x); erase by
  construction (in-flow cells + the diff) — pi's `\x1b[2J` is
  alt-screen-specific and would nuke the ratatui frame.
- D-read-surface: the READ tool block only (pi's write has no image
  content — measured); the I57 details side channel consumed, read.rb/
  mime.rb frozen.
- D-reserve-both-states: the image region renders collapsed AND expanded
  (pi's Image component is independent of the text cap).
- D-anchor-x: the tool-block anchor registers the panel content offset
  (`OUTPUT_PAD`); the passthrough anchor is unpadded (pi :344).
- D-census-28: exactly 28 pins at the frozen §g names across 5 files;
  membership 1708 + 28 = 1736.
- D-no-rig-scenario: gate economy (the I111 precedent); the carried rig/
  wire battery proves OFF-arm byte-identity; live decode on kitty/
  ghostty is owner-side; iterm2 probe "where feasible" is owner-side too.
- D-scope-table: 24 neighbor rows (transcript.rb moves in; text.rb,
  edit_block.rb, link_overlay.rb + the I111 test files move to
  neighbors).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the erase/redraw mechanism + delta law.
2. OQ-2 (frozen): ratify the seven §5 deviations as bounded.
3. OQ-3 (frozen): ratify the census (28) and membership 1736 EXACTLY.
4. OQ-4 (frozen): ratify the rail law extension (both kill switches +
   the D4 exempt membership).
5. OQ-5 (frozen): ratify the touch set — transcript.rb in, text.rb/
   link_overlay.rb frozen neighbors.
6. OQ-6 (frozen): ratify D-no-rig-scenario (owner-side live decode).
7. Watch: the builder may propose transmitting JPEG via kitty `f=32` —
   the frozen letter is PNG-only (D-PNG-ONLY-KITTY); f=32 support varies
   across the kitty family and was NOT verifiable offline. A PHASE 0
   entry can re-price it.
8. Watch: if the owner lands PR jetpks/RatatuiRuby#1 and the fork clone
   moves off `event-fd-seam`, the gate override preambles stop setting
   the override and either resolve remotely or red loudly (the standing
   class).
9. Watch: ENTRY 10 (pi-1.6-repin-feasibility) is NEXT — it is a
   SPIKE (investigate-only, no production code); its spec re-reads this
   digest's measurement prefix and the 1708→1736 membership.
10. Watch: the builder may find the iterm2 bottom-edge clip behaves
    terminal-dependently (pi renders the full escape and lets the
    terminal clip) — the frozen letter matches pi (uncropped iterm2).

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at
  **`/tmp/t112u/prompt-core.md`** (494 lines: header/hazards/touch-set
  composed fresh at `/tmp/t112u/prompt-head.md` — the override hazard,
  the double capability-determinism hazard (force-off + D4 exempt
  membership), the RULED erase/redraw mechanism hazard, the seven
  frozen-deviation bounds, the census law, the frozen read.rb/mime.rb
  contract, the additive-seam law — + the frozen Specification scratch
  `/tmp/t112u/SPEC-body.md` embedded verbatim with headings downshifted
  one level + the report-path footer), copied byte-identical (sha
  `69631ee9184e4f4aa1287b1ec5f876fc842a452e5ed16206536057d0c1fd15f0`,
  cmp-verified) to the dispatch path
  **`build/I112-terminal-images-core/prompt.md`**, recorded via
  `architect section … prompt --append --lane core --from` (commit
  `886cc68` = the freeze SHA). The recorded `### core` subsection
  re-extracted from the arch file and byte-compared against the scratch:
  IDENTICAL (494/494 lines, modulo the CLI's trailing separator line).
- Section scratch sources: `/tmp/t112u/grounds.md`,
  `/tmp/t112u/SPEC-body.md` (Specification + the ```lanes fence),
  `/tmp/t112u/AC-prose.md` + `/tmp/t112u/gates-fence.yaml` (assembled by
  `/tmp/t112u/assemble-fence.rb` with the round-trip proof) →
  `/tmp/t112u/AC-body.md` (7 prose ACs + the 8-gate ```gates fence).
  Gate scratch under `/tmp/t112u/gates-src/*.cmd` (the cold-verified
  bodies — byte-source of the recorded fence); the carried gate bodies
  were extracted from I111's arch fence and era-swapped + rail-var-
  amended by script (`/tmp/t112u/prep-carried.rb`); the scope want-table
  rows were generated INTO the gate body from shasum output at `7ce2928`
  (24 rows).
- Post-landing: the driver provisions (`architect provision
  terminal-images`) + dispatches lane `core` as a TART SUBAGENT (the
  I108 dispatch correction; effort HIGH; the spawn pin overrides the
  playbook's stale pin); next per the standing plan: ENTRY 10
  (pi-1.6-repin-feasibility, SPIKE) specs at the then-current base,
  re-grounding this digest's conventions first.
