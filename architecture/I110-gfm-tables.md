# I110: gfm-tables

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## §0 Entry, base, PHASE −1 verification

- ENTRY 7 of `notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md` (KB-port
  plan; standing context binding), iteration `gfm-tables` (ordinal 110), ONE lane
  `core`, repo **tart**. The plan's ENTRY-7 letter: port pi v1.1.0's GFM table
  rendering into `Render::Markdown`, plus GFM task-list checkboxes, setext
  headings, angle autolinks, and titled-link acceptance (owner markdown-scope
  revisal 2026-11-21 rounds 2–4, consuming the I68 frozen exclusion list).
- **Base = repos/tart @ `8ec7510` on the standing branch
  `project/ratatui-event-fd-seam`** (the I109 integrated tip — deliberately NOT
  main `ccb9e7b`; per the I109 base-ruling lineage the standing branch carries
  I109 only, I108 stays stranded pending the owner's landing, and touch sets
  stay disjoint: I110 touches `render/markdown.rb` + its test + CHANGELOG,
  textually disjoint from I108's `render/{chat,transcript}.rb`). The lane cuts
  from `8ec7510`; integration goes `--into project/ratatui-event-fd-seam`. NO
  PUSH (owner lands).
- **The fork dependency resolves ONLY under the bundler local override** (fresh
  session fact, re-measured cold): the Gemfile pins
  `gem "ratatui_ruby", github: "jetpks/RatatuiRuby", branch: "event-fd-seam"`;
  the branch was never pushed, so a remote/git-cache resolution lands on the
  CLEAN base revision `10dd180` (bundler gems cache,
  `…/bundler/gems/RatatuiRuby-10dd18004dd5`) — measured: `seam=false` (no
  `RatatuiRuby.input_wait_fds`), which cannot boot tart @ `8ec7510`. This
  session restored the I109-documented law
  `bundle config set --local local.ratatui_ruby <fork>` at repos/tart; measured
  after: `seam=true`, VERSION 1.5.2, `input_wait_fds → {wake: 7}` at this
  headless seat. **Every gate that bundle-executes at a tart tree sets the
  override itself** (the I109 override preamble, kept conditional on the fork
  clone sitting on `event-fd-seam`); **any consumer that assumes a published
  gem fails loudly** — by design. The fork clone sits on `event-fd-seam` @
  **`4ad78c5`** ("event-fd-seam: expose the input event source as waitable
  fds" — the owner committed the I109 deliverable post-landing-review; tree
  CLEAN, never pushed), so the override rewrites the lock's GIT revision line
  `10dd180… → 4ad78c5…` — exactly one line, the standing lock-heal class
  (I96/I97/I98/I100/I109 adjudication); the scope gate tolerates `Gemfile.lock`
  BY NAME at both arms and never sha-freezes it.
- **PHASE −1 cold verification this session (all at repos/tart @ `8ec7510`,
  override set):** parallel suite `rake test:par` →
  `PARALLEL_OK runs=1662 assertions=12056 failures=0 errors=0 skips=5 wall=34.8s`
  + `COVERAGE_OK runs=1662 enum=1662` (exactly the I109 delivered membership —
  5 skips = the known 5S). Porcelain at spec time: ^t[0-9] caches only.
  Name-filtered minitest forms proven cold: the new-pin filter
  `/_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold/` over
  `test/markdown_test.rb` → **0 runs, ec=0** (no loader abort); the battery
  filter `/md_battery/` → **48 runs, 0F/0E/0S**. The marked-oracle node probe
  runs from a tart cwd against the machine-pinned vendored module
  (MARKED_ORACLE_OK, below).

## §1 The pi v1.1.0 letter, grounded (oracle = repos/pi @ `abe508e` = oracle-v1.1.0)

**pi's renderer** (`packages/tui/src/components/markdown.ts`, the BRIEF §8
exact-parity pin): `case "table"` **:560-564** delegates to `renderTable`
**:852-1015** (the plan's ":834+" — the doc comment opens :834, the method
:852). The task-list marker `const taskMarker = item.task ? \`[${item.checked
? "x" : " "}] \` : ""` sits at **:782-783**. The link case (the autolink
render rides it) **:699-719**. pi's ONLY tokenizer overrides are
`StrictStrikethroughTokenizer` (:9-21) and the latex extensions (:123-144) —
setext headings, tables, autolinks, and link titles are **marked's own gfm
production**; the plan's "pi's MarkdownTokenizer overrides" phrasing resolves
to: the marked version pi PINS. That is **marked 18.0.11**
(`packages/tui/package.json:56`), vendored installed at
`repos/pi/node_modules/marked` (version re-verified: 18.0.11). Grounds cites
are the vendored `lib/marked.esm.js` (minified; the block/inline rule table at
:13-14, the table/lheading tokenizers at :41-42) PLUS the live decisions
below — every case **executed against the vendored module this session**
(node --input-type=module, `new Marked()`, default gfm:true), which is the
authoritative letter, not the minified-line reading.

**Marked decisions, live-verified (the frozen recognition letter):**

| Source | Decision |
|---|---|
| `Title\n---` | **heading depth 2** — NOT a table |
| `Title\n===` | **heading depth 1** |
| `a \| b\n--- \| ---` | table, align [null,null] (pipeless header OK) |
| `\| a \| b \|` + `\|---\|---\|` + row | table |
| `\| a \| b \|` + `\| :-: \| --: \|` + row | table, align ["center","right"] |
| `\| a \|` + `\| --- \|` + `\| \\\| x \|` | table; the escaped-pipe cell text is `\| x` → `\|` |
| `\| a \| b \|` + `\| --- \|` + `\| 1 \|` | **NOT a table** (count mismatch) → paragraph (raw) |
| `para` then `\| a \| b \|…` | paragraph \| **table** — a table INTERRUPTS a paragraph |
| table rows `row2`,`row3` then blank | both are body rows; the blank ENDS the table |
| `foo\nbar\n===` | ONE heading d1 (multi-line setext content) |
| `> quote\n---` | blockquote \| **hr** (no setext across the quote edge) |
| `  Title\n  ---` | heading d2 (≤3-space indent) |
| `[a](url "title")` / `'t'` / `(t)` | link text "a" href "url" — **title parsed, dropped** |
| `[a](  url  )` | link href "url" (whitespace-tolerant parens) |
| `[a](<url with space>)` | link href "url with space" (angle-wrapped dest) |
| `<https://example.com/a?b=c>` | link text == href (no suffix in pi's fallback) |
| `<foo@bar.com>` | link text "foo@bar.com", href **mailto:foo@bar.com** |
| `<foo bar>` / `<b>` | inline html (pi renders raw text) — NOT autolinks |
| `visit https://example.com now` | **link** text==href (the gfm `url` rule fires on BARE URLs) |
| `visit www.example.com now` | link text "www.example.com", href **http://** … |

**The table guard (why bare `---` is never a delimiter row):** marked's
tokenizer runs `tableDelimiter = /[:|]/` against the delimiter row and returns
no token when it does not match (vendored marked.esm.js:41-42, `table(e){…if(!t
|| !this.rules.other.tableDelimiter.test(t[2]))return;…}`). Cell splitting
(`splitCells`, same lines): unescaped `\|` protects a pipe; cells split on
` \|`; a leading/trailing empty cell (the line's own edge pipes) drops; cells
trim; rows pad with `""` / truncate to the header count. Delimiter cells:
right `^ *-+: *$`, center `^ *:-+: *$`, left `^ *:-+ *$`, else null. Body rows
continue until a blank line or a line opening another block (hr, heading,
blockquote, code, fences, list, html — the `se` regex's negative lookaheads).
**Lheading** (setext): the paragraph-content regex `oe` + gfm build `ae`/
`Se` — content = any lines that neither open a block nor hit a blank, then
`\n {0,3}(=+|-+) *`; depth = the underline char (`=`→1, `-`→2); the lexer
tries table BEFORE lheading, both before paragraph.

**renderTable (:852-1015), the rendering letter:** numCols = header length;
**borderOverhead = 3n+1** (`"│ "` + (n−1)`" │ "` + `" │"`); if
`availableForCells = width − borderOverhead < numCols` → **fallback: the RAW
token source, wrapped, as plain text** (`wrapTextWithAnsi(token.raw,
availableWidth)`), no borders. Else: **maxUnbrokenWordWidth = 30**;
naturalWidths[i] = max visible width over header+cells (from the rendered
inline text); minWordWidths[i] = max(1, min(longest word, 30)); if
ΣminWord > availableForCells → minColumnWidths regrow from 1 by weight
`max(0,w−1)` (floor + leftover round-robin); if Σnatural+overhead ≤ width →
widths = max(natural, min) per column, else shrink: grow each column from its
min by `floor(minDelta/totalGrow · extraWidth)` then distribute the remainder
round-robin to columns still below natural. Borders:
`┌─${"─"*w ─┬─ …}─┐` / separator `├─┼─┤` (same cell dashes) / `└─┴─┘` —
**emitted with NO theme function** (default style, no color); header rows:
`│ ${cells joined " │ "} │` with each cell **theme.bold(padded)** (bold, no
fg); body rows: the same shape, cells padded plain (default style); cells wrap
via `wrapCellText` = `wrapTextWithAnsi(text, max(1,colWidth))` with a
style-reset between fragments (ANSI-specific; the span vocabulary needs no
twin); a trailing `""` row unless a space token follows. **v1.1.0 renderTable
never reads `token.align`** (verified: zero `align` hits in markdown.ts) —
alignment is RECOGNIZED (a `:---:` delimiter row makes a valid table) but
RENDERED left. (origin/main has since evolved this code — CJK tokenizer,
`TABLE_DELIMITER_ROW_REGEX`, bare-URL CJK stops — that drift belongs to ENTRY
10's re-diff, NOT here.)

## §2 tart's converter today (repos/tart @ `8ec7510`)

`lib/tart/render/markdown.rb` (729 lines, sha `1f273ec2…`): the I06/I68
hand-rolled converter — pure Span-row vocabulary (`Span = text+fg+modifiers`,
gem-neutral, `FG` role table), `rows(text, width:)` public entry; block parser
`parse_blocks` dispatches space/fence/ATX-heading/hr/quote/list/paragraph —
**no table case**; `HEADING = /\A {0,3}([#]{1,6})\s+(.*)\z/` (ATX-only);
`---`/`***` lines are HR (so `Title\n---` today = paragraph row + hr row, and
`Title\n===` = ONE paragraph with a literal `===` row — both change shape);
`link_token`/`link_dest_end` (the I68 R6 law) reject whitespace inside the
parens, so `[a](url "title")` and `[a](  url  )` render raw today; `<` is a
boring char, so angle autolinks render literally. The task-list marker IS
already landed (I68 R8, `list_rows`: `/\A\[([ xX])\] /` folds `[x] `/`[ ] `
into the listBullet span) — ENTRY 7's checkbox ask is a HOLD, not new work.
The inline seam rides `Transcript.markdown_lines` (transcript.rb:540-557):
`content_width = width − 2·OUTPUT_PAD` → `Render::Markdown.rows(text, width:
content_width)` → `Text.wrap_row(row, content_width)` per row (rows that fit
pass UNCHANGED — table rows are width-bounded by construction, so the re-wrap
is the identity arm). Width measurement is `TUI.text_width` → the gem's
`RatatuiRuby::Text.width` (unicode-aware; the standing hr/quote borders `─`/
`│` already render width-1 through the frozen goldens). The test family:
`test/markdown_test.rb` (31 defs: unit pins citing markdown.ts lines + the
owner-payload regression trio + gem-neutrality) and the frozen 48-case
`test/fixtures/markdown_battery.json` (sha `4ecd9cc2a5937dda7254c6553c6b9927b
7af725e111ea02acf9226c2e01ac883`, the I68 spec-frozen oracle capture, "DATA,
copied verbatim, never regenerated"). **The regression surface is measured
clean**: zero battery cases carry setext/pipe/angle/titled shapes (probed this
session); zero rig scenarios form a two-line table/setext shape (probed);
the `---` in test files is YAML front matter on non-markdown paths.

## §3 Standing laws carried (binding)

The I105 digest list + I108/I109 deltas, all carried: parallel-only suite
(`rake test:par`, the frozen gate literal; serial retired); the measurement
prefix (PATH minus mise shims, ambient `TART_*` scrubbed except
TART_TEST_JOBS/TART_E2E_SPACE, TERM=xterm-256color COLORTERM=truecolor, NEVER
`-W0`); /bin/sh no set -e → sentinel echo + stdout_match; no wall-clock
asserts; declared-RED via guarded probe with a clean FAIL line (the
name-filtered executable `-e` form is the authored-in shape — 0 runs ec=0
proven at base); gates pre-verified cold before rehearse; 64-char shas copied
programmatically, never re-typed (the scope want-table below was generated
from shasum output); builders never commit (the judge's `git log 8ec7510..`
at the lane worktree is the proof); lanes fence INSIDE `## Specification`
under `## Lane plan`; multi-repo cwd passthrough; **the I109-verdict F-C
gate-authoring correctives apply**: multi-line-tolerant phrase greps (none
needed here — every grep is single-token), prefix-form confinement (the scope
porcelain filter strips the git status prefix before matching),
`bundle info --path` where bundler metadata is probed (not needed — no
integration-shape gate), diff-prefix-aware exclusion sets (the lock tolerance
matches the porcelain status prefix). Rehearsal-stamp grep-analyzer noise is
advisory; the Summary vector is operative.

## §4 Frozen neighbors (the scope gate's sha table — programmatically derived at `8ec7510` this session)

```
e8061ca23966c05a0ae38b80884098224e9f7aed7e4543cf29ebc0dae9a59809  lib/tart/render/chat.rb
b515a1f62116c4a69dfb9a734b509097bf8c225eeff6b949904ac4eeded9cf14  lib/tart/render/transcript.rb
f30c3bd18525dd1c062ae6ed5425cdad5ae3720e715ad6b56e7d446782a7e962  lib/tart/render/editor.rb
743e42f2e56323f5f19fa8477a887aae814dffd63afbf456a3783ccc4af053ac  lib/tart/render/text.rb
e708ddb06d395d54f8596ca7a1ffa1e5fca468a748a703a6a3d1469043c72073  lib/tart/render/panel.rb
27c63c373aad76507af94be8f67088a17b5f2d034061e34c7763bab896ecb19e  lib/tart/render/bash_block.rb
e79a9cb39cf91a778f637207f33ad0216652d5e89f2b5d4756fd50bdcf4cfd2e  lib/tart/render/file_blocks.rb
1960ba14d68c6c2843bc4672ac322197e2ab9691d76ee36a946e6a798d541bc3  lib/tart/render/tool_block.rb
474907872c1dd5d25aba8050f9b398f6682baacc7a676907602afa85d7dfc97b  lib/tart/render/edit_block.rb
3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38  lib/tart/render/user_bash.rb
52993b615c02d42b8eb2fe70de08e15cc1b8863fa04a8801b908a8bc983fadb1  lib/tart/render/selection.rb
e3f84849535e6feb3db55110edf08ef413ff6849681ff14d5e44c71615977366  lib/tart/render/viewport.rb
daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d  bin/tart
7e275ca67122a38359a4f979d0b41f284f936cdc0536a5fd5d7904b0e304e1bd  lib/tart/core/loop.rb
4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883  test/fixtures/markdown_battery.json
16e62ae506c9447d468fb5017c722ee3e76dfd34959fba528b03d9a0d784c108  test/render/transcript_test.rb
6054d8bb5ab95b65226ea72150a772e79158cac7075bd58ab37216361c58116a  test/chat_test.rb
```

(`lib/tart/render/markdown.rb` @ `1f273ec2…` and `test/markdown_test.rb` are
the TOUCH SET — they leave the neighbor table. Gemfile/tart.gemspec ride the
porcelain confinement; **Gemfile.lock never sha-freezes** — the override-heal
class.)

## §5 Deviations / named reductions (itemized; the judge ratifies)

- **D-bare-URL: GFM bare-URL autolinking is OUT.** marked 18 gfm fires the
  `url` rule on bare `https://…`/`www.…` (live-verified above), so pi v1.1.0
  renders them as styled links; the owner's enumeration for ENTRY 7 is the
  ANGLE forms ("autolinks `<…>`"), and origin/main's bare-URL CJK stops are
  exactly the ENTRY-10 re-diff surface. Tart keeps rendering bare URLs as
  plain text. Recorded for ENTRY 10's triage.
- **D-align: alignment recognized, rendered left.** v1.1.0 renderTable never
  reads `token.align` (§1); the port reproduces THAT (the parity pin is 1.1.0,
  BRIEF §8). A `:---:`/`---:` delimiter row makes a valid table; every cell
  renders left-aligned.
- **D-border-style: table borders/body are default-styled spans (nil fg),
  header cells nil fg + `:bold`.** pi emits border chars with no theme fn and
  bolds only the header row. Consequence declared: under the prose-recolor
  contexts (`markdown_lines prose_fg:` — reasoning/panels) tart's BORDER spans
  recolor where pi's borders stay bare; cell text rides the default style in
  both (pi's `renderInlineTokens` applies the default style context). Cosmetic,
  panel-only.
- **D-quote-width: a table inside a blockquote sizes against the converter's
  content width, not width−2.** tart's quote seam does not re-thread width for
  ANY construct at base (the in-quote hr falls back to the 80 cap — same
  class). Recursion works (marked-verified: blockquote { table }); the width
  posture is the standing one.
- **D-setext-rows: multi-line setext content renders one heading-styled row
  per source line.** The standing I06/I68 soft-break law (paragraph soft
  breaks render as separate rows; codespans line-bound) governs heading
  content lines; marked keeps the `\n` inside the heading text and pi's
  wrapper splits at render.
- **D-angle-dest: `[a](<url with space>)` is IN** (marked's href first
  alternative — the same production that carries titles; one pin covers it).
  Reference links `[a][b]`, link reference definitions, and images stay OUT
  (I68 exclusions; images are ENTRY 9's adjacent surface, definitions never
  ported).

## §6 Verification tooling (exact, pre-verified cold at base this session)

- Suite: the measurement prefix + `bundle exec rake test:par` (§0 numbers).
  Name-filtered legs: `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n",
  "<pattern>"]); require_relative "test/markdown_test"'` (0-run and 48-run
  forms both proven ec=0).
- The marked oracle probe: `node --input-type=module -e 'import {Marked} from
  "/Users/eric/architect/spaces/20261009-pi-port/repos/pi/node_modules/marked/
  lib/marked.esm.js"; …'` (machine-pinned absolute, the I59 pinned-oracle
  precedent; runs from any cwd — proven from repos/tart).
- Gate extraction: `ruby /tmp/t110u/extract.rb <arch-or-scratch>
  /tmp/t110u/gates` (the I108/I109 ruby shape — LAST ```gates fence,
  `YAML.safe_load`, `doc = doc["gates"] if doc.is_a?(Hash)`, writes `<id>.sh`),
  then `sh -n` each, then run each at repos/tart.
- The fork override: `FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/
  RatatuiRuby; bundle config set --local local.ratatui_ruby "$FORK"` (idempotent;
  the lock revision heal is the declared class). Rig legs: private-tmux prefix
  + SHORT `--out` names (I105/I108/I109 shape).
- CLI sequence: `architect section gfm-tables <name> --from <scratch> -m …`
  per section; prompt via `prompt --append --lane core --from`; rehearse
  `--color never`; freeze. Run as `unset BUNDLE_GEMFILE` from the space root.

## §7 Open questions (for the judge)

1. **OQ-1** Ratify the recognition letter: marked 18.0.11's live decisions
   (§1 table) as tart's frozen letter, including the `[:|]`-guard (bare `---`
   never a delimiter) and paragraph-interruption-by-table.
2. **OQ-2** Ratify the rendering letter: v1.1.0 renderTable's width
   arithmetic + border vocabulary mapped to the Span vocabulary, with
   D-align/D-border-style as named deviations (alignment rendered left;
   borders default-styled).
3. **OQ-3** Ratify D-bare-URL (bare URLs stay plain text; ENTRY 10 re-diff
   surface) and D-setext-rows (the standing soft-break law governs setext
   content).
4. **OQ-4** Ratify the base ruling (ENTRY 7 on the standing branch tip
   `8ec7510`, I108 stranded, per the I109 lineage) and the fork-override
   seat law (every bundle-executing gate sets the local override; Gemfile.lock
   tolerated by name, never sha-frozen).
5. **OQ-5** Ratify the no-new-rig-scenario cut (gate economy, the I108 §6/D8
   precedent: the converter is unit-pinned + oracle-pinned; s19/sweep/wire
   stay the fixed-width no-regression net) and the task-marker HOLD (no new
   checkbox work — the I68 R8 letter + battery pin stand).

## Specification

## Specification — I110 gfm-tables

- **Objective** — Close the last markdown-scope gap of the owner's revisal
  (plan ENTRY 7): GFM tables render as pi v1.1.0 renders them (the BRIEF §8
  exact-parity pin; BRIEF §2 — the markdown subsystem is ours, no runtime
  deps), setext headings resolve to their ATX-equivalent levels, angle
  autolinks render as links, titled links parse with the title ignored, and
  the standing task-marker letter holds. All of it lands INSIDE
  `Render::Markdown` (the pure, gem-neutral Span-row converter) and flows to
  every consumer (messages, reasoning, panels) through `markdown_lines` with
  ZERO per-site work. The oracle letter is pi v1.1.0's renderer
  (`repos/pi/packages/tui/src/components/markdown.ts` @ `abe508e`) + the
  marked 18.0.11 it pins (vendored at `repos/pi/node_modules/marked`) —
  origin/main's evolved table/bare-URL code belongs to ENTRY 10, never here.
- **Output format** — the lane delivers: (1) `lib/tart/render/markdown.rb`
  extended with the four constructs; (2) `test/markdown_test.rb` + the 22
  declared pins (§g) citing markdown.ts/marked line references in their
  assertions; (3) a CHANGELOG "Unreleased" entry. Report tables: the cold
  suite legs (before/after), the pin leg standalone, the marked-oracle
  output, the battery-hold proof, per-file diff summaries.
- **Tool guidance** — verify against the LIVE oracles before writing code:
  `node --input-type=module` importing the vendored
  `repos/pi/node_modules/marked/lib/marked.esm.js` for every recognition
  case you touch (the §1 decision table is the frozen baseline — re-run it,
  do not trust memory); markdown.ts `renderTable` :852-1015, `case "table"`
  :560-564, taskMarker :782-783, link case :699-719 for the render letter.
  Suite legs: the measurement prefix + `bundle exec rake test:par` at
  repos/tart; the fork override MUST be set first
  (`bundle config set --local local.ratatui_ruby /Users/eric/architect/
  spaces/20261009-pi-port/repos/RatatuiRuby` — the pin resolves to a clean
  10dd180 cache copy without it and tart @ `8ec7510` cannot boot: measured
  `seam=false`). Never assume a published gem.

### §a GFM tables — recognition (marked 18.0.11's letter, live-verified)

The block parser gains a table branch, recognized when a line pair matches
header + delimiter under ALL of: (1) header = any non-blank line (leading/
trailing `|` optional); (2) delimiter = a ` {0,3}`-indented row of `-` runs
with optional `:` prefixes/suffixes, pipe-separated, whose cell count EQUALS
the header's; (3) **the delimiter row contains at least one `:` or `|`**
(marked's `[:|]` guard — a bare `---`/`===` underline is NEVER a delimiter
row and falls to §b). Cells split per marked's `splitCells`: a `\`-escaped
pipe does not split; cells trim; the row's own leading/trailing edge pipes
produce no empty edge cells; body rows pad with empty cells / truncate to the
header count. Body rows: every following line until a blank line or a line
opening another block (fence, ATX heading, hr, quote, list). A table
INTERRUPTS a paragraph (marked's gfm paragraph interrupt set includes table —
verified: `para` then `| a | b |…` → paragraph ∥ table). Inside a blockquote
the same recognition fires (marked-verified: blockquote { table }).
Alignment cells (`:---`, `:---:`, `---:`) are recognized — they make the
delimiter row valid — and the `align` array is captured but NOT rendered
(§b/D-align).

### §b GFM tables — rendering (pi v1.1.0 `renderTable`, :852-1015)

One `[:table, header_cells, align, body_rows, raw]` block renders as bordered
rows in the Span vocabulary, sized against the converter's content width
(`rows(text, width:)`; **nil width = the natural-fit arm** — columns at
natural widths, cells unwrapped — the display path always passes a width):

1. `numCols = header.length`; `borderOverhead = 3*numCols + 1`;
   `availableForCells = width − borderOverhead`. If
   `availableForCells < numCols`: **fallback** — the block's RAW source
   lines render as plain (nil-fg) spans wrapped to width, exactly pi's
   `wrapTextWithAnsi(token.raw, …)` fallback; no borders.
2. Else compute per column: `natural` = the widest rendered cell/header text
   (visible width over the row's spans — `TUI.text_width` per span text,
   summed); `minWord` = max(1, min(longest whitespace-delimited word, 30))
   (`maxUnbrokenWordWidth = 30`). If `ΣminWord > availableForCells`: regrow
   minimums from 1 by weight `max(0, w−1)` (floor of the share of the
   remainder, leftover distributed round-robin). If
   `Σnatural + borderOverhead ≤ width`: `widths[i] = max(natural[i],
   min[i])`. Else shrink: each column grows from its min by
   `floor(minDelta/totalGrow · extraWidth)`, then the remainder goes
   round-robin to columns still below natural.
3. Rows, in order: top border `┌─` + (`─`*w joined by `─┬─`) + `─┐`; one
   header row per wrapped line: `│ ` + cells joined ` │ ` + ` │`, each cell
   = its inline spans wrapped to the column width (via the house
   `Text.wrap_row`, min width 1) and right-padded to the column width, with
   `:bold` added (nil fg — pi's `theme.bold(padded)`); separator `├─` + …
   `─┼─` … + `─┤`; body rows same without bold; bottom `└─` … `─┴─` … `─┘`.
   Border rows are single default-styled spans (nil fg, no modifiers).
4. Cell content renders through the EXISTING inline machinery
   (`inline_spans`) — a cell may carry emphasis/links/codespans; escaped
   `\|` unescapes to `|` in the cell text before inline parse.
5. Spacing: `""` row after the table unless a space block follows (the
   existing `rows` spacing law; tables are NOT lists — the no-trailing-space
   list carve-out does not apply).

### §c Setext headings

A ` {0,3}(=+|-+) *` line immediately following a PARAGRAPH block (no blank
between) converts that paragraph into a heading of level 1 (`=`) or 2 (`-`)
and renders through the existing `heading_rows` (h1 = heading bold+underline,
h2 = bold, no `#` prefix — byte-identical to the ATX form; the observable
pin: `Title\n---` renders EXACTLY as `## Title` does). The underline
attaches ONLY to a paragraph: after a blank line the `---` stays an hr; a
`---`/`===` following a quote or a list block is an hr/paragraph text
(marked-verified `> quote\n---` → blockquote ∥ hr). Multi-line paragraph
content keeps its newlines and renders one heading-styled row per line (the
standing soft-break law, D-setext-rows). The paragraph consumer must STOP at
the underline (today `===` joins the paragraph text and `---` terminates it
into an hr — both change shape; no frozen content carries either form, §2).
Inside list-item/quote re-parses the same rule fires (marked allows setext
in item content).

### §d Autolinks and titled links (the inline seam)

- **Angle autolinks** (marked's `autolink` rule): `<scheme:rest>` where
  scheme = `[a-zA-Z][a-zA-Z0-9+.-]{1,31}` and rest has no whitespace/control/
  `<>` → a link node with text == href; `<local@domain.tld>` (the marked
  email shape) → a link node with text = the address and href =
  `mailto:` + the address. Both render through the EXISTING link letter
  (`render_nodes` :link): styled label + underline; the `" (href)"` fallback
  suffix is suppressed exactly when the standing comparison says so (text ==
  href, or text == href minus the `mailto:` prefix) — so both forms render
  as the styled address with NO suffix. Anything else in angle brackets
  stays literal text (`<foo bar>`, `<b>` — pi renders html raw; unchanged).
- **Titled links**: the inline-link production (the I68 R6 law, SUPERSEDED
  in these two arms) accepts `\s*` after the opening `(`, an optional title
  after the destination (`"…"` / `'…'` / `(…)`) and `\s*` before the `)`
  — the title is parsed and DISCARDED (never rendered, never appended);
  `[a](url "title")` renders byte-identically to `[a](url)`. The destination
  may be angle-wrapped (`[a](<url with space>)` → href `url with space`,
  D-angle-dest). Bare-URL autolinking stays OUT (D-bare-URL).
- The R6 letter is otherwise UNCHANGED (balanced parens, the closer `)`,
  no-match → literal `[`).

### §e Task-list markers — HOLD

The standing I68 R8 letter is the deliverable and MUST survive byte-for-byte
in behavior: a list item beginning `[ ] `/`[x] `/`[X] ` folds the marker
into the listBullet-styled span (checked normalizes to `x`), the item text
loses the marker, the continuation prefix follows the full marker width
(markdown.ts :782-783). One hold pin re-freezes it beside the new work; the
battery's `list_task` case and the existing unit family stay green unedited.

### §f The no-regression law (machine-checked)

Every construct OUTSIDE the four new shapes renders byte-identically: the
48-case battery fixture stays byte-held (sha `4ecd9cc2…`) and green
UNEDITED; every existing test in the tree stays green UNEDITED (the suite
grows ONLY the 22 declared pins); `lib/tart/render/{chat,transcript}.rb` and
every other render neighbor stays byte-identical (the scope gate's sha
table); the converter stays gem-neutral (no `RatatuiRuby` token in
markdown.rb); wire/session goldens and the s19/sweep rig battery stay green
(display-side change only — no new rig scenario, the I108 D8 cut). Frozen
content audit is clean (§2): no battery case, rig scenario, or fixed-format
caller carries a setext/table/angle/titled shape.

### §g The deliverable pins (declared; the gates grep these names)

All in `test/markdown_test.rb`, each citing its markdown.ts/marked source in
the assertion message (the plan's letter). TABLES (11):
`test_table_basic_renders_the_bordered_shape` (the exact small-table rows —
natural-fit widths, header bold, borders default-styled);
`test_table_recognizes_a_pipeless_header_row`;
`test_table_delimiter_without_colon_or_pipe_is_not_a_table` (the `[:|]`
guard — `Title\n---` is the §c h2, never a table);
`test_table_cell_count_mismatch_renders_the_source_raw`;
`test_table_alignment_syntax_is_recognized_and_rendered_left` (D-align);
`test_table_escaped_pipe_unescapes_within_the_cell`;
`test_table_body_rows_run_until_a_blank_line`;
`test_table_interrupts_a_paragraph`;
`test_table_wraps_cells_to_the_available_width` (property pin at a fixed
narrow width: no row exceeds the width, borders/`│` columns align across
rows, header bold, every cell byte present in order);
`test_table_too_narrow_renders_the_raw_source_wrapped`;
`test_table_inside_a_blockquote_renders`. SETEXT (4):
`test_setext_equals_underline_renders_the_h1_shape`; `test_setext_dashes_
underline_renders_the_h2_shape` (≡ the ATX rows);
`test_setext_covers_a_multi_line_paragraph`; `test_setext_requires_an_
immediately_preceding_paragraph` (after blank → hr; after quote → hr; after
list → hr). AUTOLINKS (3): `test_angle_autolink_uri_renders_a_styled_link_
without_url_suffix`; `test_angle_autolink_email_renders_a_mailto_link`;
`test_angle_brackets_that_do_not_autolink_stay_literal`. TITLED LINKS (3):
`test_titled_link_parses_and_ignores_the_title`;
`test_titled_link_accepts_every_title_shape_and_inner_whitespace`;
`test_link_angle_wrapped_destination_parses`. HOLD (1):
`test_task_list_marker_folds_into_the_bullet_span_hold`. **22 pins, 0
superseded** — suite membership 1662 → 1684 (the suite-par gate self-derives
`want = 1662 + new`).

### Boundaries

- **May touch (exactly — the scope gates enforce):** `lib/tart/render/
  markdown.rb`, `test/markdown_test.rb`, `CHANGELOG.md`. NOTHING else — not
  `transcript.rb`/`chat.rb` (the rows flow through the existing
  `markdown_lines` wrap identity arm), not the battery fixture, not
  Gemfile/gemspec/lock (the override preamble's lock movement is seat-state,
  never committed).
- **Must not touch:** every §4 frozen neighbor; `test/fixtures/
  markdown_battery.json`; the wire/session golden surface; the rig
  scenarios; the fork repo (NO fork work in this entry); bin/.
- **Out of scope:** bare-URL autolinking (D-bare-URL); rendered alignment
  (D-align); OSC-8 emission (ENTRY 8 owns the capability seam — autolinks
  here are SYNTAX-level, the linkUrl fallback stays); terminal images /
  `isImageLine` passthrough (ENTRY 9); latex (backlog); origin/main's
  evolved table code (ENTRY 10); reference links/definitions (I68
  exclusions). No new runtime deps (BRIEF §2); no Threads/Mutex/CV/Queue
  (the converter is pure); no wall-clock anything.

## Lane plan

ONE lane `core` (repo tart). Objective: the whole ENTRY-7 letter above, one
converter, one test family, one CHANGELOG bullet. File-touch set (the
machine-readable declaration below): `lib/tart/render/markdown.rb`,
`test/markdown_test.rb`, `CHANGELOG.md`. Effort at dispatch: HIGH (a
hand-rolled parser extension with oracle-pinned recognition + nontrivial
width arithmetic — the I68 lane's class).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/render/markdown.rb
    - test/markdown_test.rb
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
`architect rehearse gfm-tables` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze gfm-tables` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse gfm-tables` — before the freeze, while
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
subsection per lane. A copy is written to build/I110-gfm-tables-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section gfm-tables prompt --append --lane <lane> --from build/I110-gfm-tables-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I110-gfm-tables-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence gfm-tables --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section gfm-tables verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify gfm-tables`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
