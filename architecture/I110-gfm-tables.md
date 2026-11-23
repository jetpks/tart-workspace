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

## Acceptance Criteria — I110 gfm-tables

> Calibrated to the property (SKILL.md §4): exactness only where the bytes
> ARE the deliverable (the bordered-shape pin, the battery sha, the wire
> literals); floors elsewhere. Gate-pass is necessary, not sufficient — the
> judge reads the diff against BRIEF §2/§8 and the plan's ENTRY-7 letter.

**AC1 — Recognition letter (oracle-pinned).** The converter recognizes GFM
tables EXACTLY as the vendored marked 18.0.11 does (Grounds §1's
live-verified decision table): header+delimiter pair with equal cell counts,
the `[:|]` delimiter guard (a bare `---`/`===` underline is NEVER a
delimiter row), pipeless headers, escaped `\|` in cells, alignment cells
recognized, body rows to the blank/block boundary, table-interrupts-paragraph,
tables inside blockquotes — and NON-tables stay non-tables (count mismatch →
raw paragraph). Proven by `marked-oracle` (the live oracle re-decides the
frozen cases at judge time) + the recognition pins (`converter-units`).

**AC2 — Table rendering letter (v1.1.0 renderTable).** A recognized table
renders through the Span vocabulary per pi v1.1.0 `renderTable`
(markdown.ts :852-1015): the 3n+1 border arithmetic, the
natural/min-word(≤30)/proportional-shrink column sizing against the content
width, cell wrapping to the column, `┌─┬─┐`/`├─┼─┤`/`└─┴─┘` borders as
default-styled spans, bold nil-fg header cells, plain body cells, inline
markup live inside cells, `""` spacing after, and the too-narrow fallback
(raw source, wrapped, plain). The exact small-table shape is PINNED
byte-exact; the wide-table behavior is property-pinned (bounded from the
defect side: no row exceeds the width, `│` columns align, every cell byte
present in order, header bold). Proven by `converter-units`.

**AC3 — Setext + autolinks + titled links + the hold.** Setext underlines
(`=+`→h1, `-+`→h2) convert ONLY an immediately-preceding paragraph (byte-
identical to the ATX render; multi-line content per the standing soft-break
law; after blank/quote/list the underline is an hr/text — marked-verified).
Angle autolinks (`<scheme:…>`, `<email>`) render as styled links with the
standing no-suffix comparison (mailto stripped); non-autolink angle brackets
stay literal. Titled links parse with the title discarded (all three title
shapes + whitespace-tolerant parens + angle-wrapped dest per D-angle-dest),
rendering byte-identically to the untitled form; the rest of R6 unchanged.
The task-marker letter HOLDS byte-for-byte (I68 R8). Proven by
`converter-units`.

**AC4 — Suite health (parallel-only).** The parallel suite is green at BOTH
arms with membership self-derived (`want = 1662 + new`): base 1662, delivered
1684 (exactly the 22 declared pins, 0 superseded), 0F/0E/exactly 5 skips,
COVERAGE exact, runner wall ≤ 150 s (declared budget, measured — never a
wall-clock synchronization assert). Proven by `suite-par`.

**AC5 — The no-regression law.** Every pre-existing test green UNEDITED; the
48-case battery fixture byte-held (sha `4ecd9cc2…`) and green unedited;
every frozen neighbor (Grounds §4's 20 rows) byte-identical; the converter
gem-neutral; the new constructs flow through `markdown_lines` with zero
per-site work (chat.rb/transcript.rb byte-held). Proven by
`md-battery-hold` + `scope` + `suite-par` (the unedited-suite leg).

**AC6 — Goldens, rig, discipline.** s19 + the 5-scenario parity sweep green
(fixed-width no-regression net); wire/session goldens byte-exact (the
display-side-only claim); the lane's porcelain confined to the 3-path touch
set with Gemfile.lock tolerated by name (the declared seat-heal class, never
committed); a fresh CHANGELOG "Unreleased" entry; ZERO commits by the
builder (`git log 8ec7510..` empty at the lane worktree). Proven by
`s19-rig` + `parity-sweep` + `wire-golden` + `scope` (+ the judge's
post-flight log check).

```gates
---
# I110 gate battery — 8 gates, era prefix t110 (mktemp scratch /tmp/t110*;
# repo-cwd scratch t110cache* under the standing ^t[0-9] exemption; no other
# repo-local residue). Base literals frozen from this session's cold
# measurements at repos/tart @ 8ec7510 (project/ratatui-event-fd-seam, the
# I109 integrated tip; porcelain = ^t[0-9] caches only) with the fork
# override law enforced in-body (Grounds 0). THE MEASUREMENT PREFIX (I102
# PATH contract + I104 TART_* seat scrub): every suite-bearing leg runs env
# -u BUNDLE_GEMFILE PATH=$P TERM=xterm-256color COLORTERM=truecolor with the
# ambient TART_* namespace scrubbed EXCEPT TART_TEST_JOBS/TART_E2E_SPACE.
# NEVER -W0; /bin/sh no set -e; sentinel echo + stdout_match; NO case inside
# $( ); shas generated programmatically never re-typed; heredoc bodies at
# cmd-indent; NEVER nohup; the builder never commits. THE FORK OVERRIDE
# PREAMBLE: FORK=<machine-pinned fork clone>; bundle config set --local
# local.ratatui_ruby "$FORK" whenever the fork clone sits on event-fd-seam
# (it does — @ 4ad78c5, clean, never pushed; WITHOUT the override the pin
# resolves to the clean 10dd180 bundler-cache copy and tart @ 8ec7510 cannot
# boot: seam=false, measured). No gate assumes a published gem. THE
# DECLARED-RED SMOKE-EXECUTION LAW: every gate body ran COLD at base before
# freeze — the one declared-new gate (converter-units) RED on its
# discriminating leg with the command mechanics PROVEN (0 runs, ec=0); the
# seven carried/base-green gates GREEN (marked-oracle + md-battery-hold are
# declared regression guards measuring the oracle and the freeze).
# THE I109-VERDICT F-C CORRECTIVES APPLIED: prefix-stripped porcelain
# confinement (scope), diff/prefix-aware tolerance matching, no
# multi-line-wrapped phrase greps (every grep here is single-token), no
# bundler-metadata window greps.
- id: converter-units
  ac: AC1 AC2 AC3
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The 22 declared pins (SPEC g), name-filtered standalone (THE EXECUTABLE
    # FORM — rake's loader never sees the pattern token). Smoke-executed cold at
    # base: 0 runs, ec=0, no loader abort (the declared RED — the pins are this
    # lane's deliverable). Delivered: EXACTLY 22 runs, 0F/0E/0S. The family
    # tokens match ZERO existing defs at base (verified cold).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold/"]); require_relative "test/markdown_test"' 2>&1)
    ec=$?
    printf '%s\n' "$out" | tail -3
    runs=$(printf '%s\n' "$out" | grep -oE '^[0-9]+ runs' | tail -1 | grep -oE '[0-9]+')
    [ -n "$runs" ] || runs=0
    [ "$runs" -eq 22 ] || { echo "FAIL converter-units: want exactly 22 pin runs, got $runs (0 = the declared RED at base — the pins are this lane's deliverable)"; exit 1; }
    [ "$ec" -eq 0 ] || { echo "FAIL converter-units: pins red (ec=$ec)"; printf '%s\n' "$out" | tail -8; exit 1; }
    printf '%s\n' "$out" | grep -q ' 0 failures, 0 errors, 0 skips' || { echo "FAIL converter-units: F/E/S drift"; exit 1; }
    echo "CONVERTER_UNITS_OK runs=$runs"
  expect:
    exit_code: 0
    stdout_match: CONVERTER_UNITS_OK
- id: marked-oracle
  ac: AC1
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
  ac: AC4
  cwd: repos/tart
  timeout: 1200
  cmd: |
    # PARALLEL-ONLY (owner law 2026-11-22). Membership self-derivation:
    # want = 1662 + new. 1662 = the 8ec7510 base membership, measured cold this
    # session at the canonical seat under the fork override (PARALLEL_OK
    # runs=1662 assertions=12056 failures=0 errors=0 skips=5 wall=34.8s +
    # COVERAGE_OK 1662/1662). new = the declared pin defs (the family-token
    # def grep in test/markdown_test.rb; 0 at base, verified cold) ->
    # want=1662 at base, 1684 delivered (22 pins, 0 superseded). Assertion
    # counts vary — NEVER pinned. No retry belt: any red is fatal
    # (itemize-and-defend). The fork override is set FIRST (the pin resolves
    # to a clean 10dd180 cache copy without it and tart @ 8ec7510 cannot
    # boot — Grounds 0); Gemfile.lock heals one revision line, the declared
    # seat class, never committed.
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    new=$(grep -cE 'def test_[a-z_]*(_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold)' test/markdown_test.rb)
    want=$((1662 + new))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new want=$want"
    ck_dir=${T110_CACHE:-$PWD/t110cache}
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t110-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t110-sp-par.log)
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
    # inside the 3-path frozen touch set. The 20-file frozen-neighbor sha table
    # byte-held at BOTH arms (every sha generated programmatically at 8ec7510 —
    # never re-typed). Gemfile.lock never sha-freezes (the seat/override heal).
    S=$(mktemp -d /tmp/t110sc.XXXXXX)
    cat > "$S/want" <<'EOF'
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
    465f064314a8f31c9ffc980caa16d4b4159c4c823ccf1ada1647ed8a014fbf5a  Gemfile
    3329366e9367694acefe3cf6ee7498f907f4f1deedbe534c4593ed346d1a859a  tart.gemspec
    4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883  test/fixtures/markdown_battery.json
    16e62ae506c9447d468fb5017c722ee3e76dfd34959fba528b03d9a0d784c108  test/render/transcript_test.rb
    6054d8bb5ab95b65226ea72150a772e79158cac7075bd58ab37216361c58116a  test/chat_test.rb
    EOF
    shasum -a 256 lib/tart/render/chat.rb lib/tart/render/transcript.rb lib/tart/render/editor.rb lib/tart/render/text.rb lib/tart/render/panel.rb lib/tart/render/bash_block.rb lib/tart/render/file_blocks.rb lib/tart/render/tool_block.rb lib/tart/render/edit_block.rb lib/tart/render/user_bash.rb lib/tart/render/selection.rb lib/tart/render/viewport.rb bin/tart lib/tart/core/loop.rb Gemfile tart.gemspec test/fixtures/markdown_battery.json test/render/transcript_test.rb test/chat_test.rb > "$S/got"
    diff "$S/want" "$S/got" >/dev/null || { echo "FAIL scope: frozen-neighbor sha drift:"; diff "$S/want" "$S/got"; exit 1; }
    rm -rf "$S"
    branch=$(git rev-parse --abbrev-ref HEAD)
    arm=base
    case "$branch" in
      lane/*gfm-tables*) arm=lane ;;
    esac
    echo "ARM=$arm branch=$branch"
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE '^(Gemfile\.lock|t[0-9][a-zA-Z0-9._-]*/?)$' || true)
    if [ "$arm" = lane ]; then
      bad=$(printf '%s\n' "$bad" | grep -vE '^(lib/tart/render/markdown\.rb|test/markdown_test\.rb|CHANGELOG\.md)$' || true)
    fi
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-set porcelain ($arm arm):"; printf '%s\n' "$bad"; exit 1; fi
    echo "SCOPE_OK arm=$arm neighbors=20 porcelain=clean"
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
    TM=$(mktemp -d /tmp/t110tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t110-s19
    env $H -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s19_transcript_resize.yml --out tmp/t110-s19 >/tmp/t110-s19-rig.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s19-rig: rig ec=$ec"; tail -5 /tmp/t110-s19-rig.log; exit 1; }
    grep -q 'long so its echo wraps' tmp/t110-s19/run-1/tart.capture || { echo "FAIL s19-rig: the echo continuation row missing"; exit 1; }
    grep -q 'to wrap here.' tmp/t110-s19/run-1/tart.capture || { echo "FAIL s19-rig: the reply continuation row missing"; exit 1; }
    rm -rf tmp/t110-s19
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
      TM=$(mktemp -d /tmp/t110tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      short=$(printf '%s' "$s" | cut -c1-3)
      rm -rf "tmp/t110-$short"
      env $H -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "tmp/t110-$short" >"/tmp/t110-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      echo "$s ec=$ec"
      [ "$ec" -eq 0 ] || { ok=0; tail -5 "/tmp/t110-$short.log"; }
      rm -rf "tmp/t110-$short"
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
    TM=$(mktemp -d /tmp/t110tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t110-wire
    env $H -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t110-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t110-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t110-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t110-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t110sg.XXXXXX)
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

# I110 gfm-tables — lane `core` builder prompt

You are the builder for lane `core` of iteration `gfm-tables` (ordinal 110),
KB-port plan ENTRY 7. Repo: **tart** at
`/Users/eric/architect/spaces/20261009-pi-port/repos/tart` (or your lane
worktree — the harness message names it). **Base = `8ec7510`** on the
standing branch `project/ratatui-event-fd-seam` (the I109 integrated tip).
The whole iteration is YOURS: implement, test, verify, report. Work
incrementally and report progress as you go.

## Hazards (read first)

- **The ratatui_ruby pin resolves ONLY under the bundler local override.**
  The Gemfile pins `github: jetpks/RatatuiRuby, branch: "event-fd-seam"` —
  a branch that was NEVER PUSHED. Without the override, bundler resolves a
  CLEAN base-revision cache copy (no `RatatuiRuby.input_wait_fds`) and the
  tart suite at this base CANNOT BOOT (measured: `seam=false`). Before any
  `bundle exec` at a tart tree:
  `bundle config set --local local.ratatui_ruby /Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby`
  (the fork clone sits on `event-fd-seam` @ `4ad78c5`, clean — do NOT touch
  it, do NOT commit there, this lane has NO fork work). The override heals
  Gemfile.lock's GIT revision line (`10dd180…` → `4ad78c5…`) — that one-line
  movement is the declared seat class: NEVER commit it, restore nothing,
  just leave it dirty (the gates tolerate it by name). `.bundle/` is
  gitignored.
- **NEVER push, NEVER `gh`, NEVER commit** — anywhere (tart, the fork, the
  space). Builders never commit; the judge's `git -C <worktree> log
  8ec7510..` is the authoritative proof. The owner lands everything.
- **The measurement prefix** for every suite-bearing command:
  `P=$(printf '%s' "$PATH" | tr ':' '
' | grep -v '/mise/shims$' | paste -sd: -)`
  and `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '
' ' ')`, then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`. PARALLEL-ONLY (serial runs are retired —
  owner law). NEVER `-W0`.
- **The frozen battery fixture is DATA** (`test/fixtures/
  markdown_battery.json`, sha `4ecd9cc2…`): never regenerate, never edit,
  never extend — your new pins live in `test/markdown_test.rb` as plain
  defs.
- **May touch EXACTLY three paths** (the scope gate enforces, prefix-stripped
  porcelain): `lib/tart/render/markdown.rb`, `test/markdown_test.rb`,
  `CHANGELOG.md`. Everything else — the render neighbors, the rig scenarios,
  the fixtures, Gemfile/gemspec/lock-as-commits, bin/, the fork repo — is
  FROZEN (Grounds §4's 20-row sha table).
- **Gem-neutrality**: `lib/tart/render/markdown.rb` must never name
  `RatatuiRuby` (the tui-seam gate scans all of lib; width goes through
  `TUI.text_width`).
- **The oracle is LIVE, not remembered**: re-run the marked decision table
  against the vendored module (`node --input-type=module` importing
  `/Users/eric/architect/spaces/20261009-pi-port/repos/pi/node_modules/marked/
  lib/marked.esm.js`) whenever a recognition case is in doubt. The pinned
  version is 18.0.11. pi's renderer: `repos/pi/packages/tui/src/components/
  markdown.ts` @ oracle-v1.1.0 (read-only reference; never modify).
- **No wall-clock synchronization in tests** (owner law); no Threads/Mutex/
  ConditionVariable/Queue (the converter is pure); no new runtime deps.
- **Named frozen deviations you must NOT "fix"**: bare URLs stay plain text
  (D-bare-URL); alignment is recognized but rendered left (D-align); border
  spans are default-styled (D-border-style); in-quote tables size against
  the content width (D-quote-width); setext content rows follow the standing
  soft-break law (D-setext-rows). OSC-8 emission is ENTRY 8's — the linkUrl
  fallback stays.
- **Disagreements with the frozen letter go to the PHASE 0 docket** in your
  report — itemized, never silently resolved (a frozen-gate defect is
  presented raw for judge adjudication; the underlying property proven).

## Touch set (exactly; the scope gates enforce it)

- `lib/tart/render/markdown.rb`
- `test/markdown_test.rb`
- `CHANGELOG.md`

## The frozen Specification (verbatim)

### Specification — I110 gfm-tables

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

### Lane plan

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

## Report

Write your report to `build/I110-gfm-tables-core/report.md` (create the
dir; the architect transcribes it verbatim). REQUIRED SECTIONS (raw
evidence, tables and command output, no narrative):
- **§status** — your STATUS line: `COMPLETE` / `COMPLETE_WITH_CONCERNS` /
  `BLOCKED`.
- **§phase0** — the docket: every disagreement with the frozen letter
  (spec defect, unsatisfiable gate, under-counted touch set), each with the
  evidence; empty is a valid answer.
- **§recognition** — the marked-oracle re-run output at YOUR tree (the
  frozen case table) + any additional cases you probed.
- **§pins** — the 22 delivered pins, file:line, with the standalone
  name-filtered run output (exactly 22 runs, 0F/0E/0S).
- **§suite** — the parallel suite legs (absent arm optional if cached,
  delivered arm required): exact PARALLEL_OK/COVERAGE_OK lines.
- **§battery-hold** — the fixture sha + the 48-case filter output at your
  tree.
- **§diff-map** — per-file diff summaries for the three touch paths (and a
  statement that NOTHING else moved: porcelain + the neighbor table).
- **§changelog** — the CHANGELOG "Unreleased" entry text.

Incremental reports as you land each construct are welcome (the same path,
appended). The cold gate battery lives in the arch file's ```gates fence —
every gate body is self-contained; run them at your tree before reporting
COMPLETE.

## Builder Report

### core

# I110 gfm-tables — lane `core` builder report

Worktree: `build/I110-gfm-tables-core/wt` (branch `lane/I110-gfm-tables-core`),
base `114ea3f` (= `8ec7510` + the one-line lock refresh; the lane's only
pre-existing delta). No commits anywhere — `git log 114ea3f..` is empty
(verified below). Porcelain = exactly the 3 declared touch paths.

## §status

COMPLETE_WITH_CONCERNS — the four ENTRY-7 constructs are implemented,
oracle-verified, and pinned (22/22 §g names verbatim, all green); the full
parallel suite is 1684 = 1662 + 22 with 0F/0E/0S; battery sha-held; scope
green. Concerns (all PHASE 0 docketed, all frozen-letter defects, none in
the delivered code):

1. The frozen `converter-units` gate filters out the §g-frozen hold-pin
   NAME (`task_list_marker_hold` is not a substring of
   `test_task_list_marker_folds_into_the_bullet_span_hold`) → it measures
   21 runs against its own `want exactly 22`. RED at the delivered arm for
   a filter/pin-name contradiction inside the frozen contract; the pins
   themselves are 22/22 green (corrected-token proof in §pins).
2. The frozen `suite-par` gate's def-grep cannot count any
   `def test_table_*` line (`def test_[a-z_]*(_table_|…)` can never match —
   the literal `test_` consumes the underscore `_table_` needs) → it
   self-derives `want = 1662 + 10 = 1672` while the delivered suite is
   1684 = 1662 + 22. RED for a grep/arithmetic defect in the frozen gate
   body; the digest's own OQ-6 binding ("want = 1684 EXACTLY") confirms the
   author's intended value.
3. The three rig-bearing gates (`s19-rig`, `parity-sweep`'s s16 leg,
   `wire-golden`'s BODY literal) RED at the LANE WORKTREE seat on the
   digest's own recorded seat-artifact class (the cwd path is longer at
   `build/I110-gfm-tables-core/wt` than at `repos/tart` and enters the
   footer render / request body). Proven not-mine three ways (§suite):
   base-converter lane-seat RED (identical candidates), canonical-seat
   GREEN, wire BODY byte-exact-after-seat-path-swap.

## §phase0 — the docket

### D1 — the converter-units gate is unsatisfiable against the §g-frozen pin names (unsatisfiable gate)

- §g freezes the hold pin's name VERBATIM:
  `test_task_list_marker_folds_into_the_bullet_span_hold`
  (prompt §g, "HOLD (1)").
- The frozen gate filters minitest with
  `-n "/_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold/"`
  (arch file gates fence, converter-units body) and requires
  `[ "$runs" -eq 22 ]`.
- The name contains `task_list_marker_FOLDS_into_the_bullet_span_hold` —
  the literal token `task_list_marker_hold` is NOT a substring; no other
  alternative matches either. Empirical: the frozen filter yields
  **21 runs** (the hold pin absent); a corrected token
  (`task_list_marker`) yields **22 runs, 0F/0E/0S** (§pins).
- Underlying property proven: all 22 §g pins exist at the §g names, all
  green, and the 22nd is the hold pin
  (`test/markdown_test.rb:548`). Evidence: §pins.
- Adjudication options: (a) amend the gate token to
  `task_list_marker` (a one-word fence amendment, the HERDR-class
  pre-dispatch amendment); or (b) ratify renaming the pin to carry the
  token (spec-side change). I did NOT silently take either.

### D2 — the suite-par gate's def-grep cannot count `def test_table_*` defs (frozen-gate arithmetic defect)

- The frozen gate derives membership with
  `new=$(grep -cE 'def test_[a-z_]*(_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold)' test/markdown_test.rb)`,
  `want=$((1662 + new))`.
- ERE mechanics: in `def test_[a-z_]*(_table_|…)`, the literal `test_`
  consumes the underscore, so the alternative `_table_` needs a SECOND
  underscore adjacent to the name's head — `def test_table_basic_…` (the
  §g-frozen table-pin spelling) can never match; same for
  `task_list_marker_hold` vs the §g hold name. Empirical at my tree:
  `grep -cE '…'` = **10** (4 setext + 3 autolink + 2 titled + 1
  angle_wrapped; 0 of the 11 `_table_` pins; 0 hold).
- The gate at my tree therefore printed `ARM=delivered new=10 want=1672`
  and failed `PARALLEL_OK runs=1684` against it, while the digest binds
  the delivered want to "1684 EXACTLY (1662 + 22)" (spec-digest OQ-6) —
  the author's intent is unambiguous; the grep is the defect.
- Underlying property proven: the delivered suite IS 1662 + 22 = 1684
  (§suite), i.e. exactly the 22 §g pins added, 0 superseded.
- Adjudication options: (a) amend the gate's def-grep to a form that
  counts the §g names (e.g. drop the leading `test_` literal anchor:
  `grep -cE '^    def test_[a-z_]*(table|setext|autolink|titled|angle_wrapped|task_list_marker_hold)'`
  — verified counts 22 at my tree); or (b) rename pins to match the
  broken grep. I did NOT silently take either. (Option (a)'s verified
  count: `grep -cE '^    def test_[a-z_]*(table|setext|autolink|titled|angle_wrapped|task_list_marker_hold)'`
  → 22.)

### D3 — spec §a's table-body stoppers enumerate fewer interrupters than marked's pattern (spec-vs-reality note, frozen enumeration implemented)

- §a: "Body rows: every following line until a blank line or a line
  opening another block (fence, ATX heading, hr, quote, list)."
- marked's gfmTable body capture also stops at indented code
  (`(?: {4}| {0,3}\t)[^\n]`) and type-6 html (rules.ts, the `code`/`html`
  replacements). Live probe J
  (`| a |\n| --- |\n| 1 |\n    code\n`) → `["table","code"]` in marked.
- I implemented the FROZEN enumeration verbatim (blank + fence/ATX/hr/
  quote/list): a 4-space-indented body line stays a body row in the house.
  The deviation is unobservable on all frozen content (the §2 audit is
  clean — no battery case, rig scenario, or fixed-format caller carries a
  table shape) and on every pin. Also note the house has no indented-code
  block class, so marked's downstream shape (table ∥ code) is not
  representable here anyway.

### D4 — §b3's row list omits the between-body-row separators the oracle emits (spec-abridgment note, oracle implemented)

- §b3 lists "top border; header rows; separator; body rows; bottom
  border" without mentioning separators BETWEEN body rows.
- pi v1.1.0 renderTable pushes `separatorLine` between consecutive body
  rows (markdown.ts:1004-1006,
  `if (rowIndex < token.rows.length - 1)`). §b's own header names the
  oracle as the letter ("pi v1.1.0 renderTable :852-1015"), so I
  implemented the separators; pin 7 freezes them
  (`test_table_body_rows_run_until_a_blank_line`).

### D5 — marked's lheading lacks an hr content-stopper (marked-quirk note, frozen §c letter implemented)

- marked's lheadingCore content stopper is
  `bull |blockCode |fences |blockquote |heading |html |pipe-row` — NO hr
  alternative, so live probe BD `para\n***\n---` → marked absorbs BOTH
  lines into one h2 ("para\n***"); the frozen §c letter ("immediately
  following a PARAGRAPH block"; "after a quote or a list block is an hr")
  makes `***` an hr and the `---` that follows it an hr, NOT an underline.
  House: paragraph ∥ hr ∥ hr. The house letter governs; zero frozen
  content carries the shape.

### D6 — standing list-continuation posture deviation surfaced by the setext letter (standing-law note, minimal marked-faithful tightening implemented)

- The I68-era `list_block` swallowed ANY unindented non-marker line as
  item continuation. marked ends the item at unindented block-openers
  (live probe BA: `- item\n---` → `["list","hr"]`; BC `- item\n***` same;
  BE `- item\n| --- |` → the table pair DOES continue into the item).
  Pin 15's frozen demand ("after list → hr") requires the marked shape, so
  I tightened the continuation branch: a line matching BLOCK_START at
  indent ≤ base indent ends the list; table-pair lines and deeper-indented
  lines still continue (BE + the battery's `list_code_item` indented-fence
  case stay byte-green — verified by the 48-case battery + full suite).
  Marked's hr-is-not-a-lheading-stopper quirk (D5) does NOT extend here:
  marked's list tokenizer itself ends the item at the hr.

### D7 — the angle-dest arm keeps escapes raw (letter-consistency note)

- marked's angle href arm allows `\\.` escapes inside `<…>`
  (`<(?:\\.|[^\n<>\\])+>`) and keeps them raw post-strip; the house bare
  dest keeps escapes raw too (the frozen R6 posture). House angle-dest
  skips escapes when scanning for the closer and keeps the raw bytes as
  href. No pin or frozen content carries an escaped angle-dest; noted for
  the record.

## §recognition — the marked oracle at my tree

The frozen gate `marked-oracle` (vendored marked 18.0.11,
`repos/pi/node_modules/marked`, pi v1.1.0's pin) re-run at my worktree:

```
MARKED_ORACLE_OK version=18.0.11 cases=19
(ec=0)
```

Additional probes executed live against the same vendored module
(`node --input-type=module`, marked 18.0.11 — outputs verbatim):

```
--- FROZEN 19-CASE DECISION TABLE ---
1  Title\n---        : ["heading:d2:\"Title\""]
2  Title\n===        : ["heading:d1:\"Title\""]
3  foo\nbar\n===      : ["heading:d1:\"foo\\nbar\""]
4  > quote\n---      : ["blockquote","hr"]
5  mismatch 2v1      : ["paragraph"]
6  para+table        : ["paragraph","table"]
7  align cells       : {"type":"table","align":["center","right"],"header":["a","b"],"rows":[["c","d"]],…}
8  pipeless header   : {"type":"table","align":[null,null],"header":["a","b"],"rows":[["1","2"]],…}
9  escaped pipe      : {"type":"table","align":[null],"header":["a"],"rows":[["| x"]],…}
10 body until blank  : [["row2",""],["row3",""]]
11 quote table       : ['blockquote', 'table']
12 titled dquote     : [["a","url"]]
13 titled squote     : [["a","url"]]
14 titled paren      : [["a","url"]]
15 ws parens         : [["a","url"]]
16 angle dest        : [["a","url with space"]]
17 uri autolink      : [["https://example.com/a?b=c","https://example.com/a?b=c"]]
18 email autolink    : [["foo@bar.com","mailto:foo@bar.com"]]
19 no autolink       : []

--- EXTRA PROBES ---
A  Title\n| --- |     (table beats setext?): ["table"]
B  Title\n:---        (colon delim = table?): {"type":"table","align":["left"],"header":["Title"],"rows":[],…}
C  para\nTitle\n---    (setext absorbs the whole para): ["heading:d2:\"para\\nTitle\""]
D  para mismatch int : ["paragraph","paragraph"]
E  1-col guard pipe  : {"type":"table","align":[null],"header":["a"],"rows":[["1"]],…}
F  Title\n--- x       (trailing text): ["paragraph"]
G  Title\n- - -       (dashed hr): ["paragraph","hr"]
H  para\n---          : ["heading:d2:\"para\""]
I  pipeless interrupt: ["paragraph","table"]
J  body stops at indented code: ["table","code"]   → see docket D3
K  body stops at list: ["table","list"]
L  body stops at ATX : ["table","heading"]
M  pad/truncate rows : {"header":["a","b"],"rows":[["1",""],["1","2"]],…}
N  escaped pipe hdr  : {"header":["| a","b"],…}
O  no leading pipe d : {"header":["a","b"],"rows":[["1","2"]],…}
P  Title\n=          (single =): ["heading:d1:\"Title\""]
Q  in-list setext    : ["heading:d1:\"item\""]
R  table+trailing blanks: ["table","space","paragraph"]
S  delim interior ws  : "paragraph"          (`| --- : |` — the space before `:` kills it)
T  4-space header     : ["code"]             (marked; the house has no code class → paragraph text)
U  <a:1> one-char scheme: []
V  <foo@bar> no dot   : []
W  <http://a b> ws    : [["http://a","http://a"]]   (marked's gfm BARE-url autolink — D-bare-URL, OUT)
X  [a]() empty dest   : [["a",""]]           (marked links it; the house R6 letter keeps it literal — frozen)
Y  <foo@bar.com-_>    : [["foo@bar.co","mailto:foo@bar.co"]]  (marked's gfm bare-email machinery — D-bare-URL, OUT)
Z  Title\n\t---       : ["paragraph"]        (marked sees no tab preprocessing; pi's markdown.ts:261 tab→3-space law runs FIRST in the house → h2, as pi)
AA - a | b + pipe delim  : ["list:items=[[\"text\"]]"]      (list beats table — house dispatch order ✓)
AB > a + > --- (in-quote setext): ["heading:d2"]           (house quote re-parse ✓)
AC para+pair+underline   : ["paragraph","table","hr"]       (the pipe-row blocker at work)
AD para+VALIDpair+underline: ["paragraph","table","hr"]
AE para+pair+blank+underline: ["paragraph","table","space","hr"]
AF para+pair+ATX+underline: ["paragraph","table","heading:d1:\"h\"","hr"]
AG para+pair+pseudo-underline: ["paragraph"]
BA - item\n---        : ["list:items=[[\"text\"]]","hr"]     → docket D6
BB - item\n  ---      : ["list:items=[[\"heading\"]]"]
BC - item\n***        : ["list:items=[[\"text\"]]","hr"]
BD para\n***\n---     : ["heading:d2:\"para\\n***\""]        → docket D5
BE - item\n| --- |    : ["list:items=[[\"table\"]]"]         (the pair continues INTO the item; house ✓)
BF quote item\n ---   : ["blockquote:inner=[\"list\",\"hr\"]"]
```

Mechanics sourced from the vendored module's sourcemap (rules.ts /
Tokenizer.ts / helpers.ts — the minified lib is unreadable, the .map's
`sourcesContent` is the authored source): `gfmTable` pattern,
`lheadingGfm` (incl. the `table` content-blocker
` {0,3}\|?(?:[:\- ]*\|)+[\:\- ]*\n` — the house PIPE_ROW), the
`[:|]` guard (`other.tableDelimiter`), `splitCells` (helpers.ts: space-
before-unescaped-pipe, `" |"` split, edge drops, trim, `\|` unescape,
count pad/truncate), the align read
(`cap[2].replace(/^\||\| *$/g,'').split('|')` + right/center/left/none),
the inline `autolink` rule, the inline `link` rule with the
`(title)?` arm, and `Tokenizer.autolink` (one plain-text child).

The lheading-blocker discovery (probes AC–AF) is load-bearing: setext
content may neither START on nor CROSS a pipe-row line, which is why
`para\nTitle\n---` is ONE h2 while `para\n| a |\n| --- |\n---` is
paragraph ∥ table ∥ hr. Implemented as `setext_extent` (a dispatch-time
scan before the paragraph build) + `PIPE_ROW`.

## §pins — the 22 delivered pins

All in `test/markdown_test.rb` (§g names VERBATIM, 0 superseded). File:line:

| # | pin | line |
|---|-----|------|
| 1 | test_table_basic_renders_the_bordered_shape | 284 |
| 2 | test_table_recognizes_a_pipeless_header_row | 299 |
| 3 | test_table_delimiter_without_colon_or_pipe_is_not_a_table | 313 |
| 4 | test_table_cell_count_mismatch_renders_the_source_raw | 320 |
| 5 | test_table_alignment_syntax_is_recognized_and_rendered_left | 329 |
| 6 | test_table_escaped_pipe_unescapes_within_the_cell | 343 |
| 7 | test_table_body_rows_run_until_a_blank_line | 357 |
| 8 | test_table_interrupts_a_paragraph | 375 |
| 9 | test_table_wraps_cells_to_the_available_width | 383 |
| 10 | test_table_too_narrow_renders_the_raw_source_wrapped | 430 |
| 11 | test_table_inside_a_blockquote_renders | 441 |
| 12 | test_setext_equals_underline_renders_the_h1_shape | 457 |
| 13 | test_setext_dashes_underline_renders_the_h2_shape | 464 |
| 14 | test_setext_covers_a_multi_line_paragraph | 471 |
| 15 | test_setext_requires_an_immediately_preceding_paragraph | 480 |
| 16 | test_angle_autolink_uri_renders_a_styled_link_without_url_suffix | 496 |
| 17 | test_angle_autolink_email_renders_a_mailto_link | 505 |
| 18 | test_angle_brackets_that_do_not_autolink_stay_literal | 514 |
| 19 | test_titled_link_parses_and_ignores_the_title | 523 |
| 20 | test_titled_link_accepts_every_title_shape_and_inner_whitespace | 531 |
| 21 | test_link_angle_wrapped_destination_parses | 539 |
| 22 | test_task_list_marker_folds_into_the_bullet_span_hold | 548 |

Every assertion message cites its markdown.ts/marked source.

Standalone name-filtered runs:

- The FROZEN gate filter (converter-units body verbatim):
```
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -Ilib -Itest \
    -e 'ARGV.replace(["-n", "/_table_|setext|autolink|titled|angle_wrapped|task_list_marker_hold/"]); require_relative "test/markdown_test"'
21 runs, 134 assertions, 0 failures, 0 errors, 0 skips
→ the gate fails: FAIL converter-units: want exactly 22 pin runs, got 21  (docket D1)
```
- The corrected-token run (the same filter with the hold token broadened to
  `task_list_marker` — the underlying-property proof):
```
$ env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest \
    -e 'ARGV.replace(["-n", "/_table_|setext|autolink|titled|angle_wrapped|task_list_marker/"]); require_relative "test/markdown_test"'
22 runs, 135 assertions, 0 failures, 0 errors, 0 skips
```
- The whole markdown family at my tree: `101 runs, 283 assertions, 0
  failures, 0 errors, 0 skips` (79 pre-existing + 22 new, none edited).

## §suite

Delivered arm (the frozen measurement prefix, parallel-only, at my
worktree):

```
$ P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
$ U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
$ env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par
worker=6 files=72 shard=210 runs=210 seed=12351 ec=0 ok
worker=7 files=72 shard=210 runs=210 seed=12352 ec=0 ok
COVERAGE_OK runs=1684 enum=1684
PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0 skips=5 workers=8 wall=32.4s
```

1684 = 1662 (the cold base membership, digest-recorded) + 22 (the §g pins,
0 superseded) — the digest's OQ-6 binding satisfied exactly. Assertion
counts never pinned.

The frozen suite-par GATE body at my tree (its own grep-derived want):

```
ARM=delivered new=10 want=1672
COVERAGE_OK runs=1684 enum=1684
PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0 skips=5 wall=32.3s
FAIL suite-par: parallel runs drift (want 1672)
(ec=1 — docket D2: the gate's def-grep counts 10 of the 22)
```

Absent arm not re-run: the cache idiom (T110_CACHE/t110cache) applies to
the base arm only; the delivered arm above is the required leg.

## §battery-hold

```
BATTERY_SHA=4ecd9cc2a5937dda7254c6553c6b9927b7af725e111ea02acf9226c2e01ac883
48 runs, 48 assertions, 0 failures, 0 errors, 0 skips
MD_BATTERY_HOLD_OK sha=4ecd9cc2 runs=48
(ec=0 — the frozen gate body verbatim at my tree)
```

Fixture UNEDITED (the sha is the gate's programmatic check against the
frozen literal). Converter gem-neutrality holds (the gate greps
`RatatuiRuby` in markdown.rb — absent). Every existing test green
UNEDITED (101-run family above; full suite 1684 with the same 1662 base
population + 22).

## §diff-map

Porcelain at report time (prefix-stripped):

```
 M CHANGELOG.md
 M lib/tart/render/markdown.rb
 M test/markdown_test.rb
```

NO other path moved (the scope gate's 20-file frozen-neighbor sha table is
byte-held — `SCOPE_OK arm=lane neighbors=20 porcelain=clean`, ec=0; the
fence's `want` table diffed clean against live shasum output).
`git log 114ea3f..` is EMPTY (no commits — verified:

```
$ git log 114ea3f.. --oneline | head -3
(no output)
```
).

Per-file numstat:

```
CHANGELOG.md                |   2 +
lib/tart/render/markdown.rb | 461 +++++++++++++++++++++++++++++++++++++++++---
test/markdown_test.rb       | 279 +++++++++++++++++++++++++++
3 files changed, 715 insertions(+), 27 deletions(-)
2	0	CHANGELOG.md
434	27	lib/tart/render/markdown.rb
279	0	test/markdown_test.rb
```

markdown.rb (729 → 1136 lines) — what moved, by region:

- class doc comment: the construct list extended (tables, setext,
  task markers, titled/angle links, autolinks).
- constants: `MAX_UNBROKEN_WORD_WIDTH = 30`, `TABLE_DELIM`, `SETEXT`,
  `PIPE_ROW`, `AUTOLINK_URI`, `AUTOLINK_EMAIL` added.
- `BORING_RUN`: `<` added to the exclusion set (the autolink probe
  pre-gates on it; merge_adjacent re-coalesces, byte-neutral).
- `tokenize_inline`: one `<` probe added (StringScanner-anchored like
  del_token).
- `autolink_token` added; `link_token` re-seated on `link_href`;
  `link_dest_end` replaced by `bare_dest` (the R6 walker, stop-at-ws
  variant for the title arm) + `angle_dest` + `skip_title` added.
- `parse_blocks`: the `else` arm became `table_block(line, lines) ||
  paragraph_block(line, lines)`.
- `paragraph_block`: the lheading claim (`setext_extent`) + the
  table-pair interrupt peek.
- `setext_extent`, `table_shape?`, `table_block`, `split_cells`,
  `slash_run_odd?`, `table_aligns` added.
- `list_block`: the continuation branch gained the unindented
  block-opener break (docket D6).
- `render_block`: the `:table` case.
- `table_rows`, `table_widths`, `note_cell`, `regrown_minimums`,
  `shrunk_columns`, `bordered_cell_rows`, `table_cell_lines`,
  `raw_fallback_rows` added (the renderTable port).
- No neighbor file touched; `Render::Markdown`'s public surface
  (`Markdown.rows(text, width:)`, the Span/FG vocabulary) unchanged.

## §changelog

The Unreleased → Added entry, verbatim (prepended to the existing Added
list):

```markdown
- **Markdown gains GFM tables, setext headings, angle autolinks, and titled links (I110 — the last markdown-scope gap of the owner's revisal).** `Render::Markdown` recognizes tables under marked 18.0.11's letter (header + `[:|]`-guarded delimiter row, equal cell counts, `\|` escapes, pipeless headers, body rows to the blank/block boundary, paragraph interruption, in-quote/list recursion) and renders them per pi v1.1.0's `renderTable`: bordered `┌─┬─┐/├─┼─┤/└─┴─┘` rows in the Span vocabulary sized against the content width (natural/min-word ≤ 30/proportional-shrink arithmetic, bold nil-fg header cells, cell wrapping via `Text.wrap_row`, the too-narrow raw-source fallback; alignment is recognized but rendered left — pi v1.1.0 never reads `token.align`). Setext underlines (`===`/`---` immediately after a paragraph) convert to the ATX-identical h1/h2 shapes. Angle autolinks (`<scheme:…>`, `<user@host.tld>` → mailto) render through the existing link letter with the URL suffix suppressed; titled links (`[a](url "title")`, all three title shapes + whitespace-tolerant parens + angle-wrapped destinations) parse with the title discarded. Task-list markers hold byte-for-byte (I68 R8). All of it lands inside the pure converter — zero per-site work for messages, reasoning, and panels; bare URLs stay plain text (deferred to the origin/main-era entry).
```

## Appendix — the rig-bearing gates at the lane seat (evidence for concern 3)

All runs used the frozen gate bodies verbatim (extracted from the arch
fence, `sh -n` clean). Lane seat = `build/I110-gfm-tables-core/wt`;
canonical seat = `repos/tart` @ `114ea3f` (identical content base; my
3-file delta does not touch any rig-rendered path).

```
s19-rig        (lane seat):   FAIL rig ec=1 — footer cwd candidate
   candidates: ["-…/wt/t...", "+…/wt/tmp/"]   (line 39 of both captures: the cwd)
   capture diff (FULL): only lines 39-40 differ (footer path + squeezed model cell)
   lane seat with the BASE converter (git show 114ea3f:… swapped in): FAIL ec=1, IDENTICAL candidates
   canonical seat (repos/tart): ec=0; both continuation rows present (greps hit 1/1)
parity-sweep   (lane seat):   s16_resize_wrap ec=1 (footer cwd candidate, same pair);
                              s9_startup_help ec=0; s2_tool_turn ec=0; s7_compaction ec=0; s10_editor_wrap ec=0
   s16 lane seat with the BASE converter: FAIL ec=1 (same candidate)
   s16 canonical seat: ec=0
wire-golden    (lane seat):   FAIL "message-body bytes moved": BODY=bfd36fbb… vs frozen 25b2d9e9…
                              TOOLS=af3bf2d7… ✓  NBODY=1 ✓  params d4cc39c6… ✓ (rerun separately)
   SAME-DAY SWAP PROOF: normalizing the request with the lane worktree path replaced by
   /Users/eric/architect/spaces/20261009-pi-port/repos/tart yields
   BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced — the FROZEN literal,
   byte-exact ("swap matches frozen: true").
   session-golden probe (seat-independent): SESSION_GOLDEN_OK (ec=0)
```

The digest's own recorded law covers this class: "the s9 lane-worktree
layout artifact judges by canonical-path re-prove" and "the lane-seat BODY
judges by the same-path swap" — both re-proves executed above, both green.

STATUS: COMPLETE_WITH_CONCERNS

## Verdict

- **Disagreement rulings** — every PHASE 0 item, ACCEPT / REJECT / MODIFY + one line of reasoning; the judge re-proved each premise cold at the lane worktree (`build/I110-gfm-tables-core/wt`, base `114ea3f`) before ruling (BRIEF §2/§8 in tension where cited):
  - **D1 converter-units filter/pin-name contradiction — ACCEPT (gate INVALID-as-written; property PASS).** Verified cold: the frozen filter yields 21 runs (gate transcript: `21 runs, 134 assertions, 0F/0E/0S` → `FAIL want exactly 22 pin runs, got 21`) because `task_list_marker_hold` is not a substring of §g's frozen `test_task_list_marker_folds_into_the_bullet_span_hold`; the corrected token `task_list_marker` yields **22 runs, 135 assertions, 0F/0E/0S** (judge re-run), all 22 §g names present verbatim (byte-census). Corrective ratified: option (a), the one-word gate-token broadening to `task_list_marker` — the §g pin name is the frozen deliverable and stays.
  - **D2 suite-par def-grep — ACCEPT the defect, MODIFY the corrective.** Verified cold: the frozen grep counts **10** at the lane (4 setext + 3 autolink + 2 titled + 1 angle_wrapped; `def test_[a-z_]*(_table_|…)` can never match a `def test_table_*` spelling) and self-derives `want=1672` against the delivered `PARALLEL_OK runs=1684` — while the digest's OQ-6 binds 1684 EXACTLY (intent unambiguous). **Judge finding:** the builder's own proposed corrective grep keeps `task_list_marker_hold` and counts **21, not the claimed 22** (measured) — the same root token as D1; the correct form is the `task_list_marker` token in the def-grep as well (judge-measured: 22 at the lane, 0 at base `114ea3f`). Underlying property proven: 1684 = 1662 + 22 exactly, `COVERAGE_OK runs=1684 enum=1684`, 0F/0E/skips=5, wall 33.2 s ≤ 150 s.
  - **D3 table-body stoppers narrower than marked — ACCEPT (note-only).** The frozen §a enumeration was implemented verbatim; marked's extra indented-code/html stoppers are unobservable here (the house has no indented-code class; zero frozen content carries a table shape — §2 audit), and the freeze governs.
  - **D4 between-body-row separators — ACCEPT (the oracle governs).** pi v1.1.0 emits `separatorLine` between consecutive body rows (markdown.ts:1004-1006, judge-read); §b3's row list abridged it while §b's header pins renderTable :852-1015 as the letter — implementing the oracle is the faithful reading; pin 7 freezes it.
  - **D5 marked lheading lacks an hr content-stopper — ACCEPT (note-only).** A marked quirk (`para\n***\n---` → one h2 there, para ∥ hr ∥ hr in the house); the frozen §c letter governs, zero frozen content carries the shape.
  - **D6 list-continuation tightening — ACCEPT.** Required by §c's frozen demand ("after list → hr"; marked: `- item\n---` → list ∥ hr); the tightening is marked-faithful, docketed not silent, and the 48/48 battery + 1684-run suite prove no frozen observable moved.
  - **D7 angle-dest escapes raw — ACCEPT (note-only).** Letter-consistent with the R6 posture; no pin or frozen content carries an escaped angle-dest.
  - **Concern 3 lane-seat rig artifacts (s19/s16/wire BODY) — ACCEPT the class (gates GREEN at the canonical seat; lane-seat REDs are seat-caused).** Judge-reproduced all three re-proves: (1) canonical seat `repos/tart` @ `114ea3f`: s19 `S19_RIG_OK`, sweep `PARITY_SWEEP_OK 5/5`, wire `BODY=25b2d9e9…c1ced` byte-exact + `SESSION_GOLDEN_OK`; (2) lane seat with the BASE converter swapped in: s19 ec=1 with identical candidate classes, capture **byte-identical** to the delivered-converter capture (0 diff lines) — the converter delta is invisible to the rig; (3) wire BODY same-path swap: lane `bfd36fbb…` → path-swapped `25b2d9e9…` = the frozen literal (`MATCH_FROZEN=true`; the seat path appears only in the request `content` field). The standing canonical-path re-prove class (I105 F9 adjudication, digest-recordd law).
- **The pre-dispatch HERDR_* amendment (f716b6f) — RATIFIED.** Mechanism verified cold end to end: `bin/tart:437` (`extensions << "herdr-agent-state" if Herdr.enabled?(ENV)`) keys on `HERDR_ENV==1 && HERDR_SOCKET_PATH && HERDR_PANE_ID` (herdr.rb:37-40), and the rig's `staged_env` is `env.merge(scenario)` rendered into the pane's `exec env K=V …` — parent-seat `HERDR_*` passes through verbatim (the I104-digest finding resolving I103, here named). The scrub (`env $H -u …` over every `HERDR_*` at the three rig invocations) is generic, semantics-preserving (a no-op at HERDR-clean seats — the judge's), and post-amendment cold verification is now supplied by the judge's own runs at both seats (all three amended bodies executed to completion, GREEN at canonical). No gate semantics changed (diff: 3× the `H=` prefix only).
- **The base movement `8ec7510 → 114ea3f` — RATIFIED.** Judge-verified: the `8ec7510..114ea3f` delta is EXACTLY the one-line Gemfile.lock GIT revision refresh (`10dd180…` → `4ad78c5…`), the declared lock-heal class committed by the owner on the standing branch; consequence: the lane base needs no lock movement under the override, and AC6's no-builder-commits literal is operative as `git log 114ea3f..` (verified EMPTY; porcelain = exactly the 3-path touch set).
- **Judge-found (advisory, no AC impact):** the scope gate's echo literal and AC5's prose say "20 rows" but §4 lists 17 and the gate's machine-checked want table enforces **19** (17 + Gemfile + tart.gemspec) — the diff-of-tables is the operative check (PASS) and porcelain confinement independently guards movement; cosmetic bookkeeping drift, recorded for the next gate-authoring pass. The builder's report repeats the literal without counting.

- **Acceptance Criteria integrity** — frozen sections unchanged since the operative freeze (`architect verify gfm-tables`: (a) frozen-untouched PASS, (b) no builder commits PASS, (c) report exists PASS, (d) in-bounds PASS; `git diff f716b6f HEAD` touches ONLY the Report/Verdict append region).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | marked-oracle PASS (19/19 live, version 18.0.11); converter-units INVALID-as-written (D1, 21 runs) — corrected leg 22/22 green; recognition code judge-read against the live oracle | §8 | PASS |
| AC2 | pins 1–11 green; width arithmetic judge-spot-checked against pi's own shapes — natural-fit [3,2], regrow+shrink [6,5] at width 18 (hand-computed pi arithmetic, byte-match), too-narrow raw fallback at width 8; separators-between-rows (D4); D-align rendered left | §8 | PASS |
| AC3 | pins 12–22 green; setext ≡ ATX byte-identity pinned; angle autolinks no-suffix (mailto comparison) pinned; titled links all three shapes + ws-parens + angle-dest, title discarded; R8 hold pin byte-exact | §2, §8 | PASS |
| AC4 | suite-par INVALID-as-written (D2, want=1672) — property proven from the same transcript: `PARALLEL_OK runs=1684 assertions=12235 failures=0 errors=0 skips=5 wall=33.2s` + `COVERAGE_OK 1684/1684` = 1662+22 exactly, 22-name census verified, markdown_test.rb diff purely additive (279/0) | §2 | PASS |
| AC5 | md-battery-hold PASS (sha `4ecd9cc2…` byte-held, 48/48, gem-neutral); scope PASS (19-row table byte-held, porcelain clean); every existing test green unedited (family 101 = 79+22) | §2 | PASS |
| AC6 | s19-rig/parity-sweep/wire-golden GREEN at the canonical seat (judge-run, frozen literals byte-exact); lane-seat REDs = the standing canonical-path re-prove class (judge-reproduced); CHANGELOG Unreleased entry present; ZERO builder commits (`114ea3f..` empty) | §2, §8 | PASS |

- **Iteration** — **CONTINUE** — the diff is faithful to the frozen letter (recognition re-decided by the live marked 18.0.11 oracle; the renderTable port byte-matches pi's own width arithmetic on judge-computed cases; the hold letter byte-held), every gate RED is an adjudicated frozen-gate authoring defect (D1/D2, INVALID-as-written with the property proven) or the standing lane-seat canonical-path class (concern 3, re-proved green at the canonical seat), and the no-regression law holds on every machine-checked surface (battery sha, 19-row neighbor table, 1684-run parallel suite, wire/session literals).
