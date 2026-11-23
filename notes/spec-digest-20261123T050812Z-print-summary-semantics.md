# Spec digest — I116 print-summary-semantics FROZEN (2026-11-23T05:08Z)

Facts for the judge / the driver / the next spec. No narrative. (pi-1.6-repin plan
`notes/plan-20261123T030434Z-pi-1.6-repin.md` ENTRY 3, ordinal 116; the previous digest is
`notes/spec-digest-20261123T040955Z-gem-wire-1.6.md` (I115), whose conventions are ALL
carried forward binding, as are I113's/I114's.)

## The frozen iteration

- Iteration `print-summary-semantics` (ordinal 116), arch file
  `architecture/I116-print-summary-semantics.md`. **Freeze SHA (space.yaml):**
  **`a1cda992b8cce11baf007869ebc7cc221f412d97`** (the prompt-recording commit, auto-labeled
  "I116: dispatched" by the CLI; the sha-recording commit is `b2962ef`). ONE lane `core`
  (repo tart, 6-path touch set: `lib/tart/print.rb`, `lib/tart/agent/loop.rb`,
  `lib/tart/agent/chat.rb`, `test/print_test.rb`, `test/agent_loop_test.rb`, `CHANGELOG.md`).
  The lane worktree is ALREADY cut: `build/I116-print-summary-semantics-core/wt` @ `af3b04a`
  on branch `lane/I116-print-summary-semantics-core` (the CLI provisioned it at freeze).
- Operative rehearsal stamp (all eight gates cold at base `repos/tart @ af3b04a`):
  **`build/rehearse/I116-print-summary-semantics-20261122T220621.453236.md`** = **3 GREEN /
  5 RED** — GREEN exactly on the three standing guards (`oracle-pins`, `wire-golden` BODY
  `d7bb1b19…`, `battery-sweep` 13/13); RED exactly on the five declared-RED gates, each with
  the clean discriminating line quoted verbatim in the arch file's rehearsal declaration
  (`print-truncate` "…got 0"; `sum-cap` "[0, 1]"; `s7-wire` "tart summarize cap 0 != oracle
  same-run cap 1"; `suite-par` "declared def … missing"; `core-scope` "def count is 70
  (want 71)"). All five REDs trace to the two new pins. The stamp's analyzer lines ("no
  path operand", "unsupported flag(s): v", "could not locate a recognizable grep") are the
  standing advisory-noise class (I108–I115 precedent).
- Sections recorded via `architect section` (ZERO direct arch-file edits); the recorded
  ```gates fence round-trips byte-identical against ALL EIGHT cold-verified gate sources
  (`/tmp/t116/gates-src/*.cmd`, assembler `/tmp/t116/assemble-fence.rb` with the round-trip
  proof); the recorded ```lanes fence parses with the 6 touch paths; the recorded
  `### core` prompt subsection is byte-identical to its scratch (222/222 lines).

## The contract (one paragraph)

The ENTRY-3 semantics ports: **#10799** print-mode truncation (a `"length"` stop still lands
the text on stdout, then the EXACT v1.6.0 warn on stderr + exit 1 — pi `print-mode.ts:163-166`,
the warn AFTER the text; error/aborted precedence byte-held) and **#9512** summarize
output-limit semantics (the `min(floor(0.8·reserve_tokens), model max)` cap DIES with its
method; the summary one-shot sets NO per-call cap — the wire cap is the gem's existing
`clamp_max_tokens`, the pi clampMaxTokensToContext port, ZERO gem changes) — converging the
s7 `max_completion_tokens` wire field (the I113 census's one new wire class) to the oracle's
same-run shape. The compaction TRIGGER arithmetic is NOT this entry's (start-time gating is
reserveTokens' surviving job); the gem is fenced out (0.10.0 stands); print's other exits
byte-held; LaTeX GATED. Mapped-surface tally NETS 4 → 2 standalone (7 at I113 → I115 closed
3 → this closes #10799+#9512 → ENTRY 4's #10785+#9276 remain).

## MATERIAL facts recorded (the judge must know)

- **The s7 convergence, measured both arms this session:** at base `af3b04a` the rig s7 leg
  reads oracle caps `[1, 1]`, tart caps `[1, 0]` — tart's summarize request (the one whose
  leading system message starts `You are a context summarization assistant.`) carries
  `max_completion_tokens: 0`, the pre-fix `floor(0.8·reserve=0)` echo. **Ruby-0 nuance:** 0
  is TRUTHY, so the gem EMITS the key at 0 where pi's JS falsy-OMITS — the base red is a
  0-valued key, never an absent one. At the delivered arm (probe worktree + both fixes):
  tart `[1, 1]` == oracle `[1, 1]`.
- **The blast radius is ZERO existing pins** (measured, full suite at a fixed probe
  worktree): the only summarize-cap-sensitive pins (agent_loop_test Pin 6
  `test_zai_summarization_request_carries_max_tokens_and_thinking`, Pin 8
  `test_compat_nil_summarization_request_keeps_todays_shapes`) assert key PRESENCE — the key
  still appears post-fix because the wire model's `max_tokens` is always an Integer and the
  gem clamps it. agent_loop_test at the fixed arm: 70/0F. The re-seat class is EMPTY this
  entry; only the loop.rb comment re-points.
- **Delivered-arm pre-verification (before the freeze, the I115 discipline):** a space-seat
  probe worktree at `af3b04a` + the two fixes + the two declared pins ran the full suite
  **1741/0F/0E/5S wall 36.7 s** (the frozen want literal is MEASURED, not derived) and the
  three new gates GREEN. A `/tmp`-seat fixed worktree read exactly ONE red —
  `chat_test.rb:1366` `test_resize_repaints_the_full_surface_at_the_new_geometry`, the
  footer ~-shortening SEAT-GEOMETRY class (the seat, never the arm; space seats are
  ~-shortenable, `/tmp` seats are not).
- **wire-golden at a non-canonical seat:** the delivered-arm probe read RED solely on the
  I105-F9 `<cwd>` seat pointer (one occurrence; swapping `…/build/t116probe/` for
  `…/repos/tart/` yields `d7bb1b19…` EXACT) — the recorded I114/I115 adjudication class,
  re-proven at this entry's delivered shape. Judge re-proves at the canonical seat (GREEN at
  base, measured).
- **The truncation seam needs NO gem change:** the gem maps provider `finish_reason
  "length"` → `:length` (`protocol.rb` map_stop_reason, pi mapStopReason :1562-1589) and the
  loop's Message normalizes it to the string `"length"`
  (`agent/message.rb:248-252` FINISH_REASONS). The print pin injects via the mock's raw
  `chunks:` deltas (D4).
- **Frozen neighbor table in `core-scope`:** 12 shas generated programmatically at
  `af3b04a` (compaction.rb, agent/message.rb, agent/session.rb, bin/tart, models.rb,
  agent/system_prompt.rb, compaction_test.rb, e2e_session_test.rb, mock_llm_server.rb,
  session_sink_test.rb, scenarios/s7_compaction.yml, version.rb). Def-count asserts:
  agent_loop_test 70 → 71, print_test 8 → 9.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT — the socket is
  LOAD-BEARING for every section/freeze commit (the I115 lesson; no hang struck this
  session, kept the export anyway).
- CLI sequence (exact): `architect new print-summary-semantics` (scaffold `2efc3b3`) →
  `architect section print-summary-semantics grounds --from /tmp/t116/grounds.md`
  (`275ece7`) → `… specification --from /tmp/t116/SPEC-body.md` (`74be3c2`) → `…
  acceptance-criteria --from /tmp/t116/AC-body.md` (`362955d`; the fence assembled by
  `/tmp/t116/assemble-fence.rb` — ROUND_TRIP_OK gates=8) → prompt built BY SCRIPT
  (`/tmp/t116/build-prompt.rb`: fresh lane header + the frozen Specification extracted
  verbatim, headings downshifted one) to `/tmp/t116/prompt-core.md`, copied cmp-verified
  (sha `455eae58…`) to `build/I116-print-summary-semantics-core/prompt.md`, recorded via
  `prompt --append --lane core --from build/I116-print-summary-semantics-core/prompt.md`
  (commit `a1cda99`, the freeze SHA) → `architect rehearse print-summary-semantics
  --color never` (3G/5R) → `architect freeze print-summary-semantics` (sha-recording
  `b2962ef`). `architect verify print-summary-semantics` at pre-dispatch: (a) frozen
  sections untouched PASS, (b) no builder commits PASS, (d) in-bounds PASS, (c) scratch
  report FAIL = the expected pre-dispatch state.
- The s7 wire leg (the shape the s7-wire gate runs): fork override preamble, then
  `H=$(env | grep '^HERDR_' …)` + detection scrub + `env $H $V -u BUNDLE_GEMFILE
  TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)" gems/tui-split-rig/bin/tui-split-rig run
  gems/tui-split-rig/scenarios/s7_compaction.yml --out tmp/t116-s7`; then read
  `tmp/t116-s7/run-1/{tart,pi}-requests.jsonl`; the summarize request is the one whose
  `body.messages[0].content` starts with `You are a context summarization assistant.`; cap =
  `body["max_completion_tokens"] || body["max_tokens"]` (expect 1 == 1 at delivered).
- The truncation / cap probes: hermetic ruby scripts over the suite's MockLLMServer (see
  the gate bodies in the fence — `print-truncate` uses raw `chunks:` deltas ending
  `finish_reason: "length"`; `sum-cap` runs the Pin-6 turn shape at reserve 1 and 100,
  context_window 14). Both run `bundle exec ruby -Ilib -Itest <probe>` in ~2 s.
- The tart suite prefix: unchanged from I115 (`P=`/`U=` scrubs + `env $U -u BUNDLE_GEMFILE
  PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`; cache dir
  `t116cache/` — the suite-par gate uses `T116_CACHE`/`t116cache`, era-swapped from t115).
- The v1.6.0 sources: `build/pi-oracle-v1.6.0/packages/coding-agent/src/modes/print-mode.ts`
  (:150-168; error :154-156, text :158-161, length warn :163-166) and
  `.../src/core/compaction/compaction.ts` (createSummarizationOptions :595-607, NO maxTokens
  :603-605; :647/:699 reserveTokens UNUSED — the drift report's ":603-605" cite confirmed
  line-exact). NOTE: compaction.ts lives at `src/core/compaction/compaction.ts`, NOT
  `src/core/agent-session/compaction.ts`.

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart): `lib/tart/print.rb` (the truncation branch + the
  v1.1.0→v1.6.0 citation re-point), `lib/tart/agent/loop.rb` (`summarize` drops the cap
  arg; `summarization_max_tokens` REMOVED; :693-696 comment re-point),
  `lib/tart/agent/chat.rb` (`summary_chat`'s `max_output_tokens:` becomes optional — the
  exact signature shape is the builder's; `with_max_output_tokens` itself stays),
  `test/print_test.rb` (+1 def), `test/agent_loop_test.rb` (+1 def), `CHANGELOG.md`.
- Discovered — **`summarization_max_tokens` has NO other caller** (loop.rb:706/:713 only);
  `with_max_output_tokens` has no production caller post-fix (keep it — the chat's public
  seam).
- Discovered — **the gem's 0-truthiness**: `clamp_max_tokens` treats a requested 0 as a
  REAL cap (emits the key at 0) where pi's JS `||` omits it — the mechanism of the base s7
  red. Any future "no cap" path must pass NOTHING, never 0.
- Discovered — **MockLLMServer raw-delta injection**: `{type: :stream, chunks: [{choices:
  [{delta: …}]}, …, {choices: [{delta: {}, finish_reason: "length"}]}]}` is the D4-clean way
  to inject stop reasons; `MockLLMServer::TestChat` is nested as `Tart::Test::TestChat`
  (`test/support/mock_llm_server.rb:395+`, minitest-guarded) — standalone probes build the
  client + `Tart::Agent::Chat` inline instead.
- Discovered — **agent_loop_test's direct multi-file run quirk**: `ruby -Ilib -Itest
  test/a.rb test/b.rb …` ran ONLY the first file's defs (8 runs); single files and
  `rake test:par` are the reliable forms.
- Discovered — **`architect freeze` provisions the lane worktree** at freeze time
  (`build/I116-print-summary-semantics-core/wt` @ af3b04a on
  `lane/I116-print-summary-semantics-core`); the prompt-recording commit is auto-labeled
  "I116: dispatched" and IS the freeze_sha (the tool's guard law: freeze predates results).
- Untouched: repos/pi, repos/fast-llm, pi-extensions, RatatuiRuby, the promoted oracle
  worktree; NOTHING pushed.

## House conventions the next spec must honor (deltas; the I113–I115 lists carry)

- The normalized wire-golden digester is standing (every wire-golden gate carries the
  `<ORACLE_PKG>` normalization + `d7bb1b19…`); the non-canonical-seat `<cwd>` red is the
  recorded seat-swap adjudication class — record, never chase.
- **Gates are cwd-relative** (the lane worktree is the tree under test): a gate body must
  NEVER `cd $S/repos/<repo>` to reach the tree under test — the cwd-relative form is what
  the lane seat executes (struck this session: the first print-truncate/sum-cap drafts
  hardcoded the canonical path and tested the WRONG tree at the probe arm). Absolute paths
  are for OUT-of-scope pins only (the oracle worktree, the sibling repos).
- **Delivered-arm pre-verification before the freeze**: build a probe worktree at the base
  with the fixes + the declared pins, run the suite + the new gates there (the I115
  blast-radius discipline, extended) — the frozen want literal is then MEASURED.
- Membership growth is declared EXACTLY (base + N named defs; def-name greps in suite-par;
  per-file def counts in the scope gate). Declared-RED gates must each trace to a named new
  deliverable with a clean FAIL line quoted verbatim in the arch file's declaration.
- String-literal authoring hazard struck AGAIN (a `#{1,5}` regex interpolation in the
  prompt-builder script — escape `\#{…}` inside regex literals); heredoc terminators
  column-0; SHORT out dirs; /bin/sh; parallel-only; assertion counts never pinned.
- The gem version sequence stays 0.10.0 (published == locked); the next bump is
  0.11.0/1.0.0 and needs the I115 build+install+update mechanics.

## Decisions taken (one-line reasons)

- D-one-lane: the plan's own ENTRY-3 letter (tart-only; the gem fenced — no cross-repo
  dependency, no sequencing).
- D-no-reseat: the measured blast radius is zero pins (Pin 6/8 assert key presence which
  holds post-fix) — no re-seating, only the lib comment re-points.
- D-two-pins-exactly: one def per fix, named, membership 1739+2=1741 (the growth gate owns
  the count; the scope gate owns the placement).
- D-s7-equality-shape: same-run ORACLE equality as the primary assert + the frozen literal
  1 (the strongest convergence form; a future rig move trips only the literal — re-measure,
  never weaken).
- D-trigger-fence: the compaction trigger arithmetic is must-not-touch (#9512's own
  carve-out — start-time gating is reserveTokens' surviving job).
- D-cwd-relative-gates: see the discovered seam above (a gate must test the tree it runs
  in).
- D-tally-net: the honest net 4 → 2 frozen in Grounds §5; the plan letter's "7 → 5"
  recorded as the older count (judge ratifies, OQ-4).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the declared membership growth want=1741 + the two def names.
2. OQ-2 (frozen): ratify the s7 equality+literal shape.
3. OQ-3 (frozen): ratify the zero-reseat blast radius (the pins' key-presence asserts hold).
4. OQ-4 (frozen): ratify the tally arithmetic over the plan letter's "7 → 5".
5. Watch: if PR jetpks/tart#31 lands mid-entry, the lane specs on a fresh standing branch
   off landed main (the PR-#28 precedent) — a new spec, never an amendment.
6. Watch: the chat_test resize footer red is SEAT-GEOMETRY at `/tmp` seats only (the
   ~-shortening class) — a lane/judge seat under the space is green; never adjudicate it as
   an arm failure without the seat check.
7. Watch: s9 remains seat-sensitive at some seats (the I115 s9 finding) — the battery gate's
   canonical-path re-prove is the adjudication shape.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`/tmp/t116/prompt-core.md`** (222 lines:
  the lane header composed fresh — the one-lane intro, the deliverable paragraph, the
  6-path may-touch list, the must-not list incl. the trigger fence + the zero-reseat facts,
  the measured spec-time facts incl. both arms' s7 caps + the truncation/cap probe shapes +
  the delivered-suite 1741 literal, the hazards incl. the 0-vs-nil cap hazard — + the frozen
  Specification section extracted from the arch file verbatim by `/tmp/t116/build-prompt.rb`
  with headings downshifted one level), copied byte-identical (sha
  `455eae581ec9e88a43dd185531817ff0890041511a4c62233a3164cece6aee7a`, cmp-verified) to
  **`build/I116-print-summary-semantics-core/prompt.md`**, recorded via
  `architect section print-summary-semantics prompt --append --lane core --from
  build/I116-print-summary-semantics-core/prompt.md` (commit `a1cda99`). The recorded
  `### core` subsection re-extracted and byte-compared against the scratch: IDENTICAL
  (222/222 lines).
- Section scratch sources: `/tmp/t116/grounds.md`, `/tmp/t116/SPEC-body.md` (Specification +
  the ```lanes fence), `/tmp/t116/AC-prose.md` + the eight gate bodies at
  `/tmp/t116/gates-src/*.cmd` (all cold-verified at BOTH arms this session: base
  `repos/tart @ af3b04a` — oracle-pins/wire-golden/battery-sweep GREEN; print-truncate/
  sum-cap/s7-wire/suite-par/core-scope declared-RED with clean lines; delivered-arm probe —
  print-truncate/sum-cap/s7-wire/core-scope/suite-par GREEN, suite 1741/0F/0E/5S, wire-golden
  seat-swap-proven `d7bb1b19…`) → assembled into `/tmp/t116/AC-body.md` by
  `/tmp/t116/assemble-fence.rb` (ROUND_TRIP_OK gates=8).
- Post-landing: the driver dispatches lane `core` as a TART SUBAGENT (effort HIGH; the
  standing builder routing) into the ALREADY-CUT worktree
  `build/I116-print-summary-semantics-core/wt` (`--base` unnecessary — the provision cut at
  `af3b04a` is the intended base), judges + integrates `--into
  project/ratatui-event-fd-seam` (NO PUSH — the owner lands PRs #1/#31). ENTRY 4
  (`grep-resume-restore`: #9276 + #10785, the last two standalone rows) specs on this lane's
  landing tip — its wire-golden gate carries the normalized digester + `d7bb1b19…`
  unchanged, and its membership gate starts from THIS entry's delivered 1741.
