# Spec digest — I110 gfm-tables FROZEN (2026-11-22T22:25Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 7 (`notes/plan-20261121T012301Z-kb-port-resize-tables-repin.md`);
the previous digest is
`notes/spec-digest-20261122T201034Z-ratatui-event-fd-seam.md`, whose
conventions are ALL carried forward binding, on top of the I108/I105 lists.)

## The frozen iteration

- Iteration `gfm-tables` (ordinal 110), arch file
  `architecture/I110-gfm-tables.md`. Freeze SHA (space.yaml):
  **`3ab459c557e7b3f74387501980093edcd0745b6f`** (= the prompt-record
  commit, the I108/I109 pattern; the sha-recording commit is `7844905`).
  ONE lane `core`, repo tart (3-path touch set).
- Operative rehearsal stamp (the declared vector, produced from the frozen
  bytes): **`build/rehearse/I110-gfm-tables-20261122T152409.326965.md`** =
  **7 GREEN / 1 RED** — RED exactly on the one declared-new gate
  (`converter-units`, the 22-pin name-filtered leg: 0 runs at base = the
  declared RED, mechanics proven); GREEN on `marked-oracle`,
  `md-battery-hold`, `suite-par`, `scope`, `s19-rig`, `parity-sweep`,
  `wire-golden`. The stamp's "no path operand / unsupported flag(s): v"
  lines are the runner's STATIC grep-usage analyzer choking on piped greps —
  advisory noise, NOT gate results (the I108/I109-recorded class).
- Base: repos/tart @ **`8ec7510`** on the standing branch
  **`project/ratatui-event-fd-seam`** (the I109 integrated tip — NOT main
  `ccb9e7b`; I108 still stranded per the I109 base-ruling lineage; touch
  sets disjoint). Integration goes `--into project/ratatui-event-fd-seam`.
  NO PUSH. Porcelain at freeze: ^t[0-9] caches only (+ the one-line
  Gemfile.lock heal while gates run — see the seat law below).
- Sections recorded via `architect section` (ZERO direct arch-file edits);
  all three sections + the recorded `### core` prompt subsection
  byte-verified IDENTICAL against their scratches (321-line prompt). Prompt
  recorded pre-freeze via `prompt --append --lane core`.

## The deliverable's shape (one paragraph, the frozen contract)

`Render::Markdown` gains the four ENTRY-7 constructs: GFM tables (marked
18.0.11's recognition — header+delimiter pair, equal cell counts, the
`[:|]` delimiter guard so a bare `---` underline is NEVER a delimiter row,
pipeless headers, `\|` escapes, body rows to the blank/block boundary,
paragraph interruption, in-quote recursion — plus pi v1.1.0 `renderTable`
:852-1015's width arithmetic: 3n+1 overhead, natural/min-word(≤30)/
proportional-shrink sizing, `┌─┬─┐/├─┼─┤/└─┴─┘` borders as default-styled
spans, bold nil-fg header cells, cell wrapping via `Text.wrap_row`, the
too-narrow raw-source fallback); setext underlines (`=+`→h1, `-+`→h2)
converting ONLY an immediately-preceding paragraph (ATX-identical render);
angle autolinks (`<scheme:…>` text==href, `<email>` mailto) riding the
existing link letter's no-suffix comparison; titled links (all three title
shapes + whitespace-tolerant parens + angle-wrapped dest, title parsed and
discarded). Task markers HOLD (I68 R8 — already landed, no new work).
22 declared pins in `test/markdown_test.rb`, 0 superseded, membership
**1662 → 1684** (the suite-par gate self-derives `want = 1662 + new` via the
family-token def grep `_table_|setext|autolink|titled|angle_wrapped|
task_list_marker_hold` — verified 0 matches at base).

## MATERIAL facts recorded (the judge must know)

- **The fork-override seat law is LOAD-BEARING and was BROKEN at session
  start**: without `bundle config set --local local.ratatui_ruby <fork>`,
  the Gemfile's git pin resolves to a CLEAN `10dd180` bundler-cache copy
  (no seam — `RatatuiRuby.input_wait_fds` absent, measured `seam=false`) and
  tart @ `8ec7510` cannot boot. The override was ABSENT at repos/tart this
  session (no `.bundle/config`); restored per the I109-documented mechanics,
  re-measured `seam=true` VERSION 1.5.2 `input_wait_fds → {wake: 7}`. Every
  bundle-executing gate body sets the override ITSELF (conditional on the
  fork clone sitting on `event-fd-seam`). At the LANE worktree the builder
  must set it too (the prompt's first hazard).
- **The fork branch is now COMMITTED**: repos/RatatuiRuby sits on
  `event-fd-seam` @ **`4ad78c5`** ("event-fd-seam: expose the input event
  source as waitable fds"), tree CLEAN, never pushed (the owner's post-I109
  commit). Consequence: under the override, bundler rewrites the lock's GIT
  revision `10dd180… → 4ad78c5…` — exactly one line, at every seat, on
  every `bundle exec`. The scope gate tolerates `Gemfile.lock` BY NAME
  (never sha-frozen); the lane must NEVER commit it.
- **The marked letter is LIVE-verified, not read from the minified source**:
  19 decision cases executed against the vendored module (marked 18.0.11,
  pi v1.1.0's pin at `repos/pi/node_modules/marked`) — the decision table is
  Grounds §1; the `marked-oracle` gate re-runs it at judge time (the
  oracle-drift tripwire, GREEN at base by design). Key findings: `Title
  \n---` is a setext h2 NEVER a table (the `[:|]` guard); a table INTERRUPTS
  a paragraph; alignment cells are recognized (`align` array) but v1.1.0's
  renderTable NEVER reads them (rendered left — D-align); titled links drop
  the title at token level; bare URLs DO autolink under marked gfm (OUT of
  this entry — D-bare-URL, the ENTRY-10 surface; origin/main has since added
  CJK stops there).
- **The regression surface is measured CLEAN**: zero of the 48 battery cases
  carry setext/pipe/angle/titled shapes; no rig scenario forms a two-line
  table/setext shape (probed); the `---` in test files is YAML front matter
  on non-markdown paths. So the no-regression law is: battery fixture
  byte-held (`4ecd9cc2…`) + every existing test green UNEDITED + 20-row
  frozen-neighbor sha table (Grounds §4).
- **The task-checkbox ask is a HOLD**: I68's R8 already folded `[x] `/`[ ] `
  into the listBullet span (markdown.rb `list_rows`); ENTRY 7 adds one hold
  pin, nothing more. The plan's ledger line "task checkboxes → ENTRY 7"
  predates the R8 landing's discovery — no gap exists.

## Verification commands actually used (exact, tested this session)

- The measurement prefix (every suite-bearing leg): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`. Cold at
  base: `PARALLEL_OK runs=1662 assertions=12056 failures=0 errors=0
  skips=5 workers=8 wall=34.8s` + `COVERAGE_OK 1662/1662`.
- The name-filtered minitest legs (both proven ec=0 at base):
  `bundle exec ruby -Ilib -Itest -e 'ARGV.replace(["-n", "/_table_|setext|
  autolink|titled|angle_wrapped|task_list_marker_hold/"]); require_relative
  "test/markdown_test"'` (0 runs at base; 22 delivered) and the same with
  `/md_battery/` (48 runs).
- The marked oracle probe (any cwd; node resolves under the stripped PATH —
  verified): `node --input-type=module` importing the MACHINE-PINNED
  `/Users/eric/architect/spaces/20261009-pi-port/repos/pi/node_modules/marked/
  lib/marked.esm.js`; version checked against its package.json (18.0.11).
- The fork override: `FORK=/Users/eric/architect/spaces/20261009-pi-port/
  repos/RatatuiRuby; bundle config set --local local.ratatui_ruby "$FORK"`
  (idempotent; `.bundle/` is gitignored at tart — line 1 of .gitignore).
- Gate extraction: `ruby /tmp/t110u/extract.rb <arch-or-scratch>
  /tmp/t110u/gates` (LAST ```gates fence, `YAML.safe_load(body,
  permitted_classes: [Symbol], aliases: true)` — symbol keys ride the YAML
  dump), `sh -n` each, then run each at repos/tart. ALL 8 bodies ran cold
  at base before rehearse; the round-trip (fence → cmd files) byte-compared
  against the authoring sources.
- The carried rig/wire gates were EXTRACTED from I109's arch fence and
  prefix-swapped `t109→t110` by script — never retyped (the programmatic-
  copy law); the wire BODY `25b2d9e9…c1ced` / TOOLS `af3bf2d7…` / params
  `d4cc39c6…` / SESSION_GOLDEN_OK all re-verified byte-exact cold at
  `8ec7510` this session.
- CLI sequence (exact): `architect new gfm-tables` → 3 × `architect section
  … --from <scratch> -m "…"` (grounds, specification, acceptance-criteria)
  → prompt assembled BY SCRIPT to `/tmp/t110u/prompt-core.md`, copied
  byte-identical (sha `b28a020fb7d5e3b61deceeb589b21c0e7e1082ee3eef2822f92
  ea34b05246607`, verified both seats) to
  `build/I110-gfm-tables-core/prompt.md`, recorded via `prompt --append
  --lane core --from` → `architect rehearse gfm-tables --color never` →
  `architect freeze gfm-tables`. Run as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT.

## Repo seams this iteration touches or discovered

- Touching (the lane's 3 paths): `lib/tart/render/markdown.rb`,
  `test/markdown_test.rb`, `CHANGELOG.md`.
- Frozen-neighbor table = the scope gate's 20 rows (all measured at
  `8ec7510`): the 12 I109-era render rows MINUS markdown.rb (now touch)
  PLUS `lib/tart/render/{chat,transcript}.rb` (the wrap-interplay seam),
  `lib/tart/core/loop.rb` (I109 bytes), `Gemfile`, `tart.gemspec`,
  `test/fixtures/markdown_battery.json`,
  `test/render/transcript_test.rb`, `test/chat_test.rb`. Gemfile.lock
  NEVER sha-freezes (the override-heal class).
- Discovered — `lib/tart/render/markdown.rb` line facts for the builder:
  `parse_blocks` dispatch order (space/fence/ATX-heading/hr/quote/list/
  paragraph) with NO table case; `HR` matches `---` (so setext-under-dashes
  currently = paragraph+hr); `===` currently JOINS the paragraph (not in
  BLOCK_START); `link_dest_end` rejects whitespace (titled forms fail);
  `Transcript.markdown_lines` (transcript.rb:540-557) passes
  `content_width` and re-wraps via `Text.wrap_row` (identity arm for
  width-bounded rows — tables need NO transcript change).
- Discovered — the tart tree carries UNTRACKED `t104cache/ t105cache/
  t108cache/ t109cache/` at repos/tart (standing ^t[0-9] exempt class; the
  I104 cache idiom accumulates per era; the suite-par cache adds
  `t110cache/`).
- Carried — the wire BODY literal `25b2d9e9…c1ced` is the canonical-cwd
  (repos/tart) measurement; the lane-seat BODY judges by the same-path
  swap. The s9 lane-worktree layout artifact judges by canonical-path
  re-prove.
- Carried — `parse_lanes` reads only the Specification body: the lanes
  fence lives under `## Lane plan` INSIDE the Specification (verified
  present pre-freeze; space.yaml recorded the 3-path touch set).

## House conventions the next spec must honor (deltas; the I105/I108/I109 lists carry)

- **The override/heal seat law (this session's headline)**: any
  bundle-executing gate or builder at a tart tree must set the fork local
  override FIRST; the lock's one-line revision heal is tolerated BY NAME
  and never committed; any consumer assuming a published gem fails loudly
  (correct behavior — the branch is unpushed until the owner lands).
- **The F-C gate-authoring correctives were APPLIED and held**: prefix-
  stripped porcelain confinement (`sed 's/^...//'` BEFORE the tolerance
  regex — and remember porcelain directory lines carry a trailing `/`),
  single-token greps only (no wrapped-phrase legs), shas generated into the
  gate body BY SCRIPT from shasum output, no bundler-metadata window greps.
  The cold pre-run caught TWO authoring defects before freeze (an oracle
  assert comparing token OBJECTS instead of `.text`; the trailing-slash
  porcelain miss) — the cold run remains the instrument.
- **Carried gates are extracted, never retyped**: pull the previous arch
  file's ```gates fence, script the era-prefix swap, `sh -n`, cold-run.
- **YAML round-trip proof for authored fences**: assemble the fence BY
  SCRIPT (string keys; the array dump form `gates.to_yaml`), then re-extract
  and byte-compare every cmd — catches quoting/indent drift before the CLI
  ever sees it.
- The declared-RED law (guarded probe, clean FAIL line, executable `-e`
  form, 0-runs-ec=0 proven at base); the absent-arm cache idiom
  (T110_CACHE/t110cache); rehearsal-stamp analyzer noise is advisory; the
  Summary vector is operative. `architect freeze` records CURRENT HEAD —
  record the prompt BEFORE freeze (held: `3ab459c5` = prompt commit =
  freeze SHA).

## Decisions taken (one-line reasons)

- D1 base = `8ec7510` on the standing branch (the I109 lineage; I108
  stranded; touch sets disjoint — a later I108 landing merges clean).
- D2 ONE lane, 3-path touch set (the whole entry is one converter file +
  its test family + CHANGELOG; transcript/chat provably need nothing).
- D3 the recognition letter = marked 18.0.11's LIVE decisions (19 cases
  executed against the vendored module; the guard `[:|]` explained; the
  `marked-oracle` gate re-proves at judge time).
- D4 D-align: alignment recognized, rendered left (v1.1.0 renderTable never
  reads `token.align` — the parity pin is 1.1.0).
- D5 D-bare-URL: bare URLs stay plain text (the owner's enumeration is the
  angle forms; origin/main's CJK bare-URL handling is the ENTRY-10 surface).
- D6 D-border-style: borders/body default-styled spans, header bold (pi's
  renderTable emits unstyled borders + theme.bold header; the prose-recolor
  consequence declared, panel-only).
- D7 D-setext-rows + D-quote-width + D-angle-dest: the standing soft-break
  law governs setext content; in-quote tables size at the content width
  (the quote seam never re-threaded width, the hr's own posture); the
  angle-wrapped dest rides the same marked production as titles.
- D8 no new rig scenario (gate economy, the I108 D8 cut — unit + oracle
  pins carry it; s19/sweep/wire are the fixed-width no-regression net).
- D9 the task-marker HOLD (I68 R8 already landed; one hold pin, no gap).
- D10 the too-narrow table fallback = raw source wrapped plain (pi's own
  `token.raw` fallback letter).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the recognition letter (marked 18.0.11 live
   decisions incl. the `[:|]` guard + paragraph interruption).
2. OQ-2 (frozen): ratify the rendering letter (renderTable arithmetic +
   border vocabulary mapped to Spans; D-align/D-border-style).
3. OQ-3 (frozen): ratify D-bare-URL + D-setext-rows (the named deviations).
4. OQ-4 (frozen): ratify the base ruling + the fork-override seat law (the
   override in every gate body; the lock heal tolerated by name).
5. OQ-5 (frozen): ratify the no-new-rig cut + the task-marker HOLD.
6. Watch: the delivered suite want = 1684 EXACTLY (1662 + 22; any other
   number is drift — F1-class arithmetic, itemize-and-defend).
7. Watch: suite-par/s19/parity/wire at the LANE worktree need the override
   set by the body (it is) — if the owner lands and moves the fork clone
   off `event-fd-seam` mid-loop, the conditional preamble stops setting the
   override and the gate either resolves remotely (post-push) or reds
   loudly (correct).
8. Watch: `architect verify` in-bounds will flag `Gemfile.lock` at judge
   time (the heal) — the standing adjudication class; `--accept-bounds`
   with the recorded reason if it exceeds nothing else.
9. Watch: the builder may propose pins beyond the 22 (e.g. an in-list
   setext case) — the units gate freezes EXACTLY 22 family-token runs;
   extra pins need a PHASE 0 entry, not silence.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at
  **`/tmp/t110u/prompt-core.md`** (321 lines: header/hazards/touch-set
  composed fresh — the override hazard first — + the frozen Specification
  scratch `/tmp/t110u/SPEC-body.md` embedded verbatim with headings
  downshifted one level + the report-path footer), copied byte-identical
  (sha `b28a020fb7d5e3b61deceeb589b21c0e7e1082ee3eef2822f92ea34b05246607`,
  shasum-verified at both seats) to the dispatch path
  **`build/I110-gfm-tables-core/prompt.md`**, recorded via
  `architect section … prompt --append --lane core --from` (commit
  `3ab459c` = the freeze SHA). The recorded `### core` subsection
  re-extracted from the arch file and diffed against the scratch:
  IDENTICAL (321/321 lines).
- Section scratch sources: `/tmp/t110u/grounds.md`,
  `/tmp/t110u/SPEC-body.md` (Specification + Lane plan + the ```lanes
  fence), `/tmp/t110u/AC-body.md` (6 prose ACs + the 8-gate ```gates
  fence). Gate scratch under `/tmp/t110u/gates-src/*.sh` (the cold-verified
  bodies — byte-source of the recorded fence; the round-trip extraction
  proved byte-identity). The scope want-table rows were generated INTO the
  gate body by script from shasum output (never re-typed); the carried
  rig/wire bodies were extracted from I109's arch fence and prefix-swapped
  by script.
- Post-landing: the driver provisions (`architect provision gfm-tables`) +
  dispatches lane `core` as a TART SUBAGENT (the I108 dispatch correction —
  `architect dispatch` is retired; effort HIGH; routing `zai/glm-5.3-flash`
  builder per architect.yaml standing, the spawn pin overrides the
  playbook's stale pin); next spec per the amended queue order: ENTRY 8
  (osc8-hyperlinks) — at the then-current base, re-grounding the I108/
  I110-landing state first.
