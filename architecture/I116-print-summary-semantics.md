# I116: print-summary-semantics

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## §0 Entry, base, rulings (all measured cold this session)

ENTRY 3 of the ratified REPIN program (`notes/plan-20261123T030434Z-pi-1.6-repin.md`, ordinal
116, iteration `print-summary-semantics`): the two tart-side tool/loop semantics ports —
**#10799** print-mode truncation and **#9512** summarize output-limit semantics — both
STANDALONE re-triage rows with the v1.6.0 source named, plus **the s7
`max_completion_tokens` wire field, THIS entry's deliverable to converge** (the I113 census's
one new wire class; the plan's ENTRY-3 letter names it; the gem side was fenced out of I115
and stays out of this entry — tart-side semantics only). ONE lane `core`, repo tart.

**Base state (measured):** tart standing branch `project/ratatui-event-fd-seam` @
**`af3b04a`** (I115's lock lane integrated; ahead 11 of origin, rides open PR
jetpks/tart#31); suite membership **1739 / 0F / 0E / 5S** wall ~37 s at this seat.
fast-llm main @ **`b21632d`** (PR #12 merged; gem **0.10.0** published — owner `gem push`,
sha `da6ea4cd…` — and tart-locked with the byte-matched checksum; cold seats resolve cleanly,
the `114ea3` recorded-transient class RESOLVED). PRs jetpks/RatatuiRuby#1 (fork) +
jetpks/tart#31 open, owner-reviewing. The standing parity oracle is **v1.6.0**
(`build/pi-oracle-v1.6.0/`, branch `oracle-v1.6.0` = tag `faac58588`, local-only); the
wire-golden BODY literal is the I115 PATH-NORMALIZED **`d7bb1b19…`** (the canonical-seat
law: every future wire-golden gate carries the `<ORACLE_PKG>` normalization + the literal
measured under it). BRIEF §8 is the exact-parity program this entry serves.

## §1 The measured basis (never re-litigated — the drift report is the grounds of record)

`build/I113-pi-1.6-repin-feasibility-core/drift-report.md` — the #10799 and #9512 re-triage
rows + the s7 wire-census row, all re-verified at the v1.6.0 worktree this session:

- **#10799 (fixed in pi 1.2.0).** v1.6.0 `print-mode.ts:150-168`: the last message decides —
  error/aborted → stderr + exitCode 1 (`:154-156`); an assistant's text blocks land on stdout
  (`:158-161`); THEN `if (stopReason === "length")` → `console.error("Response was
  truncated: the model reached its output token limit.")` + `exitCode = 1` (`:163-166`) —
  the warn comes AFTER the text. tart's `print.rb` ports the v1.1.0 tail (the :159-166
  comment cites print-mode.ts:143-158): error/aborted → stderr + `EXIT_ERROR`, assistant text
  → stdout, `EXIT_OK` — **no truncation branch**. The stop reason is already in hand:
  the gem maps provider `finish_reason "length"` → `:length` (`protocol.rb` map_stop_reason,
  pi mapStopReason :1562-1589) and the loop's Message normalizes it to the string
  `"length"` (`agent/message.rb:248-252`, FINISH_REASONS) — no gem change, no new seam.
- **#9512 (fixed in pi 1.4.0).** v1.6.0 `compaction.ts` — `createSummarizationOptions`
  (:595-607) sets **NO maxTokens** (`:603-605` — options are signal/apiKey/headers/env/
  sessionId + `reasoning` only when the model reasons and the level isn't off);
  `generateSummary`/`generateSummaryWithUsage` carry `_reserveTokens` **UNUSED** —
  "summaries use the model's output limit (#9512)" (`:647`, `:699`). tart's
  `agent/loop.rb` `summarize` (:702-710) builds `summary_chat(max_output_tokens:
  summarization_max_tokens)` with the :693-696 documented
  `min(floor(0.8 · reserve_tokens), model max)` — the PRE-FIX semantics; the s7
  `max_completion_tokens` census row is its oracle-side echo.
- **The s7 wire row.** v1.1.0 omitted the field (JS falsy-omit at the floor 0); v1.6.0 emits
  `1` — pi-ai clamps `model.maxTokens=512` to the rig mock's `contextWindow:10` →
  `MIN_MAX_TOKENS=1` (pi-ai simple-options.js:32). The gem's `clamp_max_tokens`
  (`fast-llm protocol.rb:61-71`, the pi `clampMaxTokensToContext` port simple-options.ts
  :13-19) is the SAME clamp — **the delivered shape needs NO gem change** (measured, §2).

## §2 The fresh cold measurements (this session, every leg recorded)

- **The s7 rig leg at base `af3b04a`** (caps prefix, private tmux, both kill switches):
  oracle caps `[1, 1]`, tart caps `[1, 0]` — tart's summarize request carries
  `max_completion_tokens: 0`, the pre-fix `floor(0.8·reserve=0)` echo. NOTE the measured
  nuance: Ruby's `0` is TRUTHY, so the gem EMITS the key at 0 where pi's JS omits it —
  the base red is a `0`-valued key, never an absent one. The leg completes clean otherwise
  (ec 0, `rig_failure` nil).
- **The delivered-arm probe** (a scratch worktree at `af3b04a` + the two fixes + the two
  declared pins): s7 → **tart `[1, 1]` == oracle `[1, 1]`** (converged; the summarize
  request identified by its SUMMARIZATION_SYSTEM_PROMPT leading system message, never by
  index); the full suite **1741 / 0F / 0E / 5S** wall 36.7 s (the two declared defs land
  exactly); the truncation probe GREEN (exit 1, stdout `"partial answer\n"` byte-held,
  stderr the exact v1.6.0 literal); the cap probe `[1, 1]` (reserve-independent).
- **Blast radius — NO existing tart pin moves.** The only summarize-cap-sensitive pins
  (agent_loop_test Pin 6 `:413-437` zai arm, Pin 8 `:461-498` compat-nil arm) assert
  key PRESENCE (`max_tokens` under the zai rename / `max_completion_tokens`) — the key
  still appears post-fix because the wire model's `max_tokens` is always an Integer and the
  gem clamps it (`[1, requested].max` / context clamp); agent_loop_test at the fixed arm:
  **70 runs / 0 failures**. The full suite at a `/tmp` fixed worktree reads exactly ONE
  red — `chat_test.rb:1366` `test_resize_repaints_the_full_surface_at_the_new_geometry`,
  the seat-geometry class (the footer ~-shortens the CWD; a `/tmp` seat has no `~`
  prefix) — **the seat, never the arm** (the I115 s9/s16 adjudication class); at a
  space-seat worktree the suite is fully green (1741/0F/0E/5S, above).
- **wire-golden at the delivered-arm probe:** red SOLELY on the I105-F9 `<cwd>` seat
  pointer — the body embeds `…/build/t116probe/` (occurrences=1); swapping that one path
  for `…/repos/tart/` yields **`d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b`
  EXACT** — the recorded I115 lane-seat adjudication class re-proven at this entry's
  delivered-arm shape (judge re-proves at the canonical seat, where it is GREEN at base:
  measured this session).
- **The standing gates at base `af3b04a` (canonical seat, cold):**
  `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0
  local_only=1`; `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…`,
  TOOLS `af3bf2d7…`, params `d4cc39c6…`, session goldens);
  `BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only`
  (13/13 legs ok). The delivered-arm s7 leg: `candidates=[] style=[] ec=0` — zero screen
  movement (the census's proof: these fields never render on a settled screen; the
  truncation warn is print-mode-only, and the rig legs are interactive).

## §3 NOT work (the plan's closed list — do not re-add) + GATED

- **NOT work:** the 4 already-ported rows (#10868, #11058, #12066, #12062); the s5-wrap
  environmental pair (a named rig-seat backlog candidate); tart's wire/session goldens
  (they pin tart's bytes — byte-held here); session format (zero inventory divergence);
  validation shapes (no tart pins move); pi-extensions (zero consequence); the whole
  deviations ledger (I70/I62/I96, the OSC-8 overlay, the I112 seven — unchanged at
  v1.6.0). **GATED (owner ruling, recorded, never built):** LaTeX rendering. **Backlog
  residue (owner-priced, measured-zero):** the CJK bare-URL stop, image dimension
  sniffing, the I112 D-0.1 height-cap gap.
- **FENCED OUT of this entry:** the GEM (fast-llm @ 0.10.0 — no gem changes; the three
  I115 wire fixes stand); ENTRY 4's surfaces (#10785 resume tool-restore, #9276 grep
  context); the compaction **TRIGGER arithmetic** — start-time gating is reserveTokens'
  SURVIVING job per #9512 (pi compaction.ts :647/:699: reserveTokens only gates when
  compaction starts); only the output-limit semantics move. `threshold_exceeded?`, the
  overflow trigger, `Compaction.prepare`, and `Compaction::Settings` are must-not-touch.
- **print's other exits byte-held:** the error/aborted precedence arm, the assistant-text
  arm, and the print-mode `--tools` flag (ENTRY 4 touches the resume side only) — all
  must-not-touch.

## §4 Standing process laws (binding; the I113–I115 digests carry the full lists)

Builders are TART SUBAGENTS; the HERDR_* gate scrub + dual rail kill switches
(`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) on every rig-bearing gate body + manual rig
run; D4 (ambient detection never shapes a test — the truncation rides the injected stream);
D3; parallel-only (the suite, never serial, never `-W0`); no wall-clock asserts (the 150 s
suite budget is a gate-runner budget); lanes fence INSIDE `## Specification`; gates
pre-verified cold, declared-RED only for genuinely new deliverables (all five declared-RED
gates trace to the two new pins — verified with clean discriminating lines this session);
every gate carries an explicit `cwd:`; SHORT rig out dirs (`tmp/t116-<short>`); /bin/sh gate
authorship (no bashisms; heredoc terminators column-0 in the source, the assembler adds the
fence indent); assertion counts never pinned; membership is pinned with DECLARED growth
(want = 1739 base + exactly the 2 named defs); nothing pushed anywhere (the owner lands PRs
#1/#31); the version-pin shape stands (gem 0.10.0 locked — no bump this entry).

## §5 The mapped-surface tally (honest arithmetic, PHASE 0-visible)

The plan's ENTRY-3 letter says "the mapped-surface tally moves (7 → 5 standalone)". That
counts THIS entry's two closures against the I113 baseline WITHOUT netting I115's three
(#10741/#10995/#11843, all closed by the gem lane). The honest net: **7 at I113 → 4 after
I115 → 2 after this entry → 0 after ENTRY 4** (#10785 + #9276 remain). The spec freezes the
net arithmetic; the plan letter's "7 → 5" is recorded here as the same two closures under
the older count — the judge ratifies the arithmetic, never re-litigates the closures.

## §6 Open questions for the judge (frozen with the spec)

1. **OQ-1:** ratify the DECLARED membership growth — want **1741** = base 1739 + exactly the
   two named defs (`test_print_truncation_warns_and_exits_one` in `test/print_test.rb`;
   `test_summarization_cap_ignores_reserve_tokens` in `test/agent_loop_test.rb`). Any other
   membership move fails the gate.
2. **OQ-2:** ratify the s7-wire convergence shape — same-run ORACLE EQUALITY (tart's
   summarize cap == the v1.6.0 oracle's, the strongest form) AND the frozen literal `1`
   (the rig mock contextWindow:10 clamp; a future rig/mock change that moves BOTH arms
   keeps the equality assert TRUE and trips only the literal — re-measure then, never
   weaken).
3. **OQ-3:** ratify the measured blast radius — NO existing pin re-seats (Pin 6/Pin 8's
   key-presence asserts hold post-fix; the loop.rb :693-696 comment is re-pointed, the
   pins are not). Pins that pinned the pre-fix SHAPE here are the comments, and comments
   ride the lane's lib diff, not the test files.
4. **OQ-4:** ratify the tally arithmetic (§5) over the plan letter's "7 → 5".

## Specification

- **Objective.** Land the ENTRY-3 semantics ports of the ratified REPIN (BRIEF §8 — the
  exact-parity program): **#10799** — print-mode truncation: a `"length"` stop still lands
  the assistant text on stdout, then the EXACT v1.6.0 warning on stderr and exit 1 (pi
  `print-mode.ts:163-166`, the warn AFTER the text; the error/aborted precedence arms
  byte-held); **#9512** — summarize output-limit semantics: the reserve-min floor DIES, the
  summary one-shot rides the model's output cap with NO per-call cap set (pi
  `compaction.ts:603-605` createSummarizationOptions sets no maxTokens; `:647`/`:699`
  reserveTokens is unused for the cap), and **the s7 `max_completion_tokens` wire field
  converges to the oracle's same-run shape** (measured: base tart `0` vs oracle `1`;
  delivered `1 == 1`). Both pinned deterministically (no wall-clock). The mapped-surface
  tally nets 4 → 2 standalone (Grounds §5). The compaction TRIGGER arithmetic is NOT this
  entry's (start-time gating is reserveTokens' surviving job); the gem is FENCED OUT
  (fast-llm 0.10.0 stands, no gem changes); print's other exits byte-held; LaTeX GATED,
  never a build item.

- **Base state (Grounds §0/§1).** tart `af3b04a` on `project/ratatui-event-fd-seam` (I115
  integrated; suite 1739/0F/0E/5S; PR jetpks/tart#31 open). fast-llm main `b21632d`, gem
  0.10.0 published + locked (byte-matched checksum — no lock movement this entry). The
  standing oracle is the promoted v1.6.0 worktree; the wire-golden gate carries the
  PATH-NORMALIZED digester + `d7bb1b19…` unchanged (the I115 standing law).

### Lane `core` contract (repo tart, base af3b04a)

1. **#10799 — the truncation branch.** `lib/tart/print.rb`: after the assistant text lands
   on stdout, a final assistant message whose `finish_reason` is `"length"` (the gem's
   `map_stop_reason` → `:length` → the Message's normalized string) writes the EXACT
   v1.6.0 warning to stderr — `Response was truncated: the model reached its output token
   limit.` with a trailing newline — and returns `EXIT_ERROR`; any other stop returns
   `EXIT_OK`. The error/aborted arm keeps its precedence ABOVE this branch (pi
   :154-156 before :158-166); the last message decides exactly as today (an assistant
   message only; anything else prints nothing and exits as today). Re-point the file's
   tail + module-header citations from the v1.1.0 lines to the v1.6.0 lines
   (print-mode.ts:150-168, the warn :163-166, pi #10799).
2. **#9512 — the summarize cap.** `lib/tart/agent/loop.rb` `summarize`: the
   `max_output_tokens: summarization_max_tokens` argument DIES and the
   `summarization_max_tokens` method is REMOVED (no dead code); the summary one-shot sets
   NO per-call cap — the wire cap is the gem's clamp of the wire model's own `max_tokens`
   (`clamp_max_tokens`, the pi clampMaxTokensToContext port — the s7 convergence measured
   Green with zero gem changes). The :693-696 comment re-points at the v1.6.0 sources
   (compaction.ts:603-605 no maxTokens; :647/:699 reserveTokens unused for the cap —
   "summaries use the model's output limit (#9512)"). `lib/tart/agent/chat.rb`
   `summary_chat` drops its required `max_output_tokens:` (the kwarg becomes optional/nil
   — the exact signature shape is the builder's; the PROPERTY is: no per-call cap on the
   summarize path, `with_max_output_tokens` itself stays for other callers).
3. **The two declared pins (EXACTLY these two new defs — the membership gate freezes
   1739 + 2 = 1741).** In `test/print_test.rb`:
   `test_print_truncation_warns_and_exits_one` — the MockLLMServer injects a stream whose
   final delta carries `finish_reason: "length"` (raw `chunks:` — D4: injected, never
   ambient); asserts `EXIT_ERROR`, stdout `"partial answer\n"` (the text lands BEFORE the
   warning), and the exact stderr literal. In `test/agent_loop_test.rb`:
   `test_summarization_cap_ignores_reserve_tokens` — two compaction runs over the SAME
   scripted turns at `reserve_tokens: 1` and `reserve_tokens: 100` (context_window 14,
   the Pin-6/Pin-8 turn shape); asserts the two summarize requests carry the SAME
   max-token value (reserve-independent), selected by the SUMMARIZATION_SYSTEM_PROMPT
   leading system message, never by index; the assert message cites pi #9512.
4. **CHANGELOG.** One Unreleased entry in `CHANGELOG.md` documenting both visible
   semantics (print truncation warn + exit 1; the summarize cap now the model's output
   cap — pi v1.6.0 #10799/#9512), citing the v1.6.0 sources.
5. **Verification (the lane's own report).** The full battery at the delivered arm:
   the suite (1741/0F/0E/5S — the declared growth), the wire-golden gates (the
   PATH-NORMALIZED `d7bb1b19…` at the canonical seat; at the lane seat the known
   I105-F9 `<cwd>` pointer red is the recorded adjudication class — one occurrence,
   seat-swap-proven), the s7 wire leg (tart cap == oracle cap == 1), and the full
   11-scenario battery sweep (zero screen movement; s9 ×3 cold; the s5 recorded wrap pair
   tolerated). Record every leg's exact summary line + exit codes.

### Output format

The lane writes `build/I116-print-summary-semantics-core/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements (grounds/spec/AC lines
quoted verbatim + the objection), then RAW EVIDENCE ONLY: the truncation pin's transcript
(stdout/stderr/exit), the cap probe's `[1, 100]` cap values at the delivered arm, the s7
leg's cap line (`S7CAP tart=… oracle=…`), the suite/battery legs' exact summary lines, and
every command's exit code.

### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT — the socket
  is load-bearing for signed commits.
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (~37 s at this seat;
  the 150 s gate budget holds). Cache dir `t116cache/` (era-swapped — the t115 cache is
  stale for this iteration).
- The rig-bearing caps prefix (every battery/wire leg): the fork override preamble FIRST;
  then the HERDR_*/detection scrubs + `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after each leg; SHORT out dirs only
  (`tmp/t116-<short>` — the pane-cut path-length hazard).
- The s7 wire leg: `gems/tui-split-rig/bin/tui-split-rig run
  gems/tui-split-rig/scenarios/s7_compaction.yml --out tmp/t116-s7`, then read
  `run-1/{tart,pi}-requests.jsonl`; the summarize request is the one whose
  `body.messages[0].content` starts with `You are a context summarization assistant.` —
  its `max_completion_tokens` must equal the pi-side one (both `1` at the delivered arm).
- The v1.6.0 sources read at `build/pi-oracle-v1.6.0/packages/coding-agent/src/` —
  `modes/print-mode.ts`, `core/compaction/compaction.ts` (NEVER edit the worktree).

### Boundaries

- **May-touch — lane `core`** (6 paths, the frozen ```lanes fence is the contract):
  `lib/tart/print.rb`, `lib/tart/agent/loop.rb`, `lib/tart/agent/chat.rb`,
  `test/print_test.rb`, `test/agent_loop_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** the compaction TRIGGER arithmetic (`threshold_exceeded?`, the
  overflow trigger, `Compaction.prepare`, `Compaction::Settings`, `lib/tart/compaction.rb`)
  — reserveTokens' surviving job per #9512; `agent/message.rb` (the finish_reason
  normalizer already carries `"length"`); `bin/tart` (the `-p` seam rides `Print.run`
  unchanged); the GEM and its lock (fast-llm 0.10.0 stands — `Gemfile`/`Gemfile.lock`
  move in NO lane this entry); the rig, the scenarios (s7 included), `identity.rb`,
  `models.rb`, `agent/system_prompt.rb` (the `<docs>` pointer source); the wire-golden/
  parity/battery GATES (frozen); every existing test def (the re-seat class is EMPTY this
  entry — the measured blast radius is zero pins, Grounds §2); e2e legs (the I42
  instrument stays byte-held — the truncation pin lives in `print_test.rb`).
- **Out-of-scope:** ENTRY 4's surfaces (#10785 resume tool-restore, #9276 grep context);
  the 4 already-ported rows; the s5-wrap pair; session format; validation shapes;
  pi-extensions; the deviations ledger; the backlog residue (CJK / sniffing / D-0.1);
  LaTeX (GATED, never a build item). No `git push` anywhere; no `gem push` (the owner's);
  no publish dependency.

## Lane plan

ONE lane, ONE iteration, ONE repo (the plan's own ENTRY-3 letter; the gem is fenced out —
no cross-repo dependency, no sequencing). The lane's gates run at the frozen checkout; the
declared-RED gates are `print-truncate`, `sum-cap`, `s7-wire`, `suite-par`, `core-scope`
(all five trace to the two new pins — every one verified with a clean discriminating FAIL
line at base this session); `oracle-pins`, `wire-golden`, `battery-sweep` are GREEN at base
(cold-verified this session, the rehearsal stamp is the record).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/print.rb
    - lib/tart/agent/loop.rb
    - lib/tart/agent/chat.rb
    - test/print_test.rb
    - test/agent_loop_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Lane `core` at `high` (the standing builder routing: zai/glm-5.3-flash ·
  high; set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).

## Acceptance Criteria

**AC1.** Print-mode truncation lands EXACTLY pi v1.6.0 #10799 (`print-mode.ts:163-166`): a
final assistant message whose stop reason is `"length"` still lands its text blocks on
stdout FIRST, then writes the exact warning `Response was truncated: the model reached its
output token limit.` (trailing newline) to stderr and returns exit 1; every other stop on an
assistant message returns exit 0 with the text and NO stderr; the error/aborted arms keep
their existing precedence and bytes (stderr + exit 1, no text); a non-assistant last message
behaves exactly as today. No gem change, no new seam — the stop reason arrives through the
existing `map_stop_reason` → `Message#finish_reason` path. (Gate: `print-truncate`.)

**AC2.** Summarize output-limit semantics land EXACTLY pi v1.6.0 #9512
(`compaction.ts:603-605` + `:647`/`:699`): the summary one-shot sets NO per-call output cap
— the `min(floor(0.8 · reserve_tokens), model max)` floor is GONE (the
`summarization_max_tokens` method removed, no dead code), and the wire cap is the gem's
clamp of the wire model's own `max_tokens` (the pi clampMaxTokensToContext port — zero gem
changes, measured). The cap is therefore reserve-INDEPENDENT: two compaction runs over the
same scripted turns at `reserve_tokens: 1` and `: 100` carry the SAME max-token value on
the summarize request (measured: base `[0, 1]`, delivered `[1, 1]`). The compaction TRIGGER
arithmetic is untouched — start-time gating stays reserveTokens' job (the suite's trigger
pins byte-hold). (Gate: `sum-cap`.)

**AC3.** The s7 `max_completion_tokens` wire field — the I113 census's one new wire class,
this entry's deliverable — CONVERGES to the oracle's shape: in the same rig s7 run, tart's
summarize request (selected by its SUMMARIZATION_SYSTEM_PROMPT leading system message)
carries the SAME max-token value as the v1.6.0 oracle's, and that value is the frozen
literal `1` (the pi-ai/gem clamp of the mock's `max_tokens` to the rig `contextWindow:10`).
Measured at base: tart `0` (the pre-fix reserve-floor echo — a `0`-valued key, the
Ruby-truthy emission) vs oracle `1`; at the delivered arm `1 == 1`. The equality with the
same-run oracle is the primary property; the literal re-measures (never weakens) if a
future rig/mock change moves BOTH arms. (Gate: `s7-wire`.)

**AC4.** tart's wire/session goldens are byte-held at the delivered arm under the standing
PATH-NORMALIZED digester: BODY `d7bb1b19…` (the I115 standing law — the `<ORACLE_PKG>`
normalization, pointer-independent), TOOLS `af3bf2d7…`, params `d4cc39c6…`, and the session
goldens unchanged. At a NON-canonical lane seat the gate's known red is solely the I105-F9
`<cwd>` seat pointer (one occurrence; seat-swap re-proves the literal) — the recorded I114/
I115 adjudication class, judge-side; at the canonical seat the gate is GREEN (measured at
base this session). (Gate: `wire-golden`.)

**AC5.** The suite is green with DECLARED growth: `PARALLEL_OK runs=1741 failures=0
errors=0 skips=5` — base 1739 plus EXACTLY the two named defs
(`test_print_truncation_warns_and_exits_one` in `test/print_test.rb`;
`test_summarization_cap_ignores_reserve_tokens` in `test/agent_loop_test.rb`); any other
membership move fails. Parallel-only (no serial leg, no `-W0`, no retry belt — any red is
fatal, itemize-and-defend); assertion counts never pinned; wall within the 150 s gate
budget. Measured at the delivered-arm probe: 1741/0F/0E/5S, wall 36.7 s. (Gate:
`suite-par`.)

**AC6.** Zero screen movement: the full settled-screen battery (s1–s10 + s16, s9 ×3 cold,
the s5 recorded both-arms wrap pair tolerated, the version-banner pair absent) is clean at
the delivered arm against the standing v1.6.0 oracle — the census's proof that these
fields never render on a settled screen (the truncation warn is print-mode-only; the
summarize cap is wire-only), re-proved end-to-end. Measured at base: 13/13 legs ok; the
delivered-arm s7 leg: `candidates=[] style=[] ec=0`. (Gate: `battery-sweep`.)

**AC7.** The standing oracle discipline is byte-held: the retired repos/pi clone
(`oracle-v1.1.0` @ `abe508e1b`, dist 1070 files / tree digest `c486fb88…` / boots 1.1.0)
and the promoted worktree (branch `oracle-v1.6.0` = tag `faac58588`, local-only, boots
1.6.0) never move; retirement ≠ deletion; repos/pi local main stays at the I67 freeze.
(Gate: `oracle-pins`.)

**AC8.** The lane's blast radius is exactly the 6-path fence (`lib/tart/print.rb`,
`lib/tart/agent/loop.rb`, `lib/tart/agent/chat.rb`, `test/print_test.rb`,
`test/agent_loop_test.rb`, `CHANGELOG.md`): every porcelain path inside it, the def counts
move exactly +1 in each pin file (agent_loop 70 → 71, print 8 → 9), the 12-file
frozen-neighbor table (the compaction settings/prompt seam, the finish_reason normalizer,
the session recorder, the bin/tart print wiring, the DEFAULT_DIALECT seam, the `<docs>`
pointer source, the trigger/compaction pin families, the mock server, the s7 scenario,
version.rb) is byte-held at BOTH arms, no existing test def moves or re-seats (the measured
blast radius is zero pins), repos outside tart stay clean, and the gem + its lock move in
NO lane this entry. (Gate: `core-scope`.)

Rehearsal declaration (pre-freeze, all eight gates cold-verified at the base `af3b04a`
this session, canonical seat): GREEN at base — `oracle-pins`, `wire-golden` (BODY
`d7bb1b19…` exact), `battery-sweep` (13/13 legs ok). Declared-RED at base (all five trace
to the two new pins, each with a clean discriminating FAIL line, verified this session) —
`print-truncate` ("truncation must exit 1 (pi #10799 print-mode.ts:163-166), got 0"),
`sum-cap` ("reserve_tokens still shapes the summarize cap: [0, 1]"), `s7-wire` ("tart
summarize cap 0 != oracle same-run cap 1"), `suite-par` ("declared def
test_print_truncation_warns_and_exits_one missing from test/print_test.rb"), `core-scope`
("agent_loop_test.rb def count is 70 (want 71 …)"). The delivered-arm probe (a scratch
worktree at `af3b04a` + the two fixes + the two declared pins) proved the GREEN side before
the freeze: suite 1741/0F/0E/5S wall 36.7 s; `print-truncate` + `sum-cap` + `s7-wire` +
`core-scope` + `suite-par` all GREEN; `wire-golden` red solely the I105-F9 `<cwd>` seat
pointer, seat-swap-proven to `d7bb1b19…` exact (Grounds §2).
```gates
- id: oracle-pins
  ac: AC7
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The retirement + promotion guard (GREEN at base, judge re-proves): the
    # retired v1.1.0 pin NEVER moved and its I67-built dist is BYTE-STABLE
    # (retirement != deletion — the worktree-oracle law), the promoted
    # oracle-v1.6.0 branch == tag v1.6.0 and is LOCAL-ONLY (never pushed),
    # the worktree sits ON that branch and its built cli.js boots 1.6.0, and
    # repos/pi local main stays at the I67 freeze. All paths absolute (the
    # FORK-precedent law — this gate runs from any seat incl. the
    # lane-worktree remap).
    S=/Users/eric/architect/spaces/20261009-pi-port
    PI=$S/repos/pi
    WT=$S/build/pi-oracle-v1.6.0
    CAN=$WT/packages/coding-agent/dist/bundle/cli.js
    RET=$PI/packages/coding-agent/dist/bundle/cli.js
    fail() { echo "FAIL oracle-pins: $1"; exit 1; }
    [ "$(git -C "$PI" branch --show-current)" = "oracle-v1.1.0" ] || fail "repos/pi HEAD moved off the retired pin branch"
    [ "$(git -C "$PI" rev-parse HEAD)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "retired pinned HEAD moved"
    [ "$(git -C "$PI" rev-parse oracle-v1.1.0)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "oracle-v1.1.0 branch moved"
    [ -z "$(git -C "$PI" status --porcelain -uno)" ] || fail "repos/pi tracked tree dirty"
    [ "$(git -C "$PI" rev-parse main)" = "f1b2e77f5b13b2a199b1052cb79c235451afe7d7" ] || fail "repos/pi local main moved (I67 froze f1b2e77f)"
    [ "$(git -C "$PI" rev-parse oracle-v1.6.0)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "promoted branch != tag v1.6.0"
    git -C "$PI" branch -r | grep -q 'oracle-v1.6.0' && fail "promoted branch exists on a remote (pushed!)"
    [ "$(git -C "$WT" rev-parse HEAD)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "the candidate worktree moved off oracle-v1.6.0"
    [ -x "$CAN" ] || fail "promoted cli.js missing/not executable (rebuild IN THE WORKTREE ONLY: npm ci && npm run build at build/pi-oracle-v1.6.0 — NEVER in repos/pi)"
    v=$(env -u PI_PACKAGE_DIR node "$CAN" --version 2>/dev/null)
    [ "$v" = "1.6.0" ] || fail "promoted cli.js --version said '$v' (PI_PACKAGE_DIR hazard: I67 — strip it)"
    [ -x "$RET" ] || fail "the retired v1.1.0 dist cli.js is GONE (retirement is byte-stable, never deletion)"
    rv=$(env -u PI_PACKAGE_DIR node "$RET" --version 2>/dev/null)
    [ "$rv" = "1.1.0" ] || fail "the retired dist no longer boots 1.1.0 (said '$rv')"
    n=$(find "$PI/packages/coding-agent/dist" -type f | wc -l | tr -d ' ')
    [ "$n" = "1070" ] || fail "retired dist file census moved: $n != 1070"
    d=$(find "$PI/packages/coding-agent/dist" -type f -exec shasum -a 256 {} + | sort -k2 | shasum -a 256 | cut -d' ' -f1)
    [ "$d" = "c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411" ] || fail "retired dist BYTES moved (tree digest $d)"
    echo "ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1"
  expect:
    exit_code: 0
    stdout_match: ORACLE_PINS_OK
- id: wire-golden
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |
    # Carried from I114's frozen fence, AMENDED per the I114 verdict's
    # STANDING FIX (the pointer-derived-literal class, third strike:
    # I107/J1 base-root-pin, I102 BODY absolute-prefix, I114
    # oracle-package-dir): the body digester now PATH-NORMALIZES the
    # running oracle's package dir out of the <docs> triple before
    # hashing, resolving the pointer through tart's OWN
    # SystemPrompt.pi_package_dir on the rig's DEFAULT oracle — the
    # literal survives every future repin that moves the oracle install
    # path (proved by the alt-install-path simulation at freeze time).
    # The normalized literal d7bb1b19 (measured cold twice at 72f8598,
    # two different out dirs) SUPERSEDES the raw 1497b893 docket literal;
    # the <cwd> seat pointer stays the I105-F9 same-path-swap
    # adjudication (unchanged). TOOLS/params/session literals unchanged.
    # Private-tmux prefix + BOTH rail kill switches + HERDR_*/detection
    # scrubs.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t116tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t116-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t116-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t116-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t116-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t116-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t116sg.XXXXXX)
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
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # PARALLEL-ONLY (the owner law; serial retired). Membership: want =
    # 1741 — the measured af3b04a base 1739 plus EXACTLY the two declared
    # new defs (the genuinely new deliverables, named so any other
    # membership move fails this gate):
    #   test_print_truncation_warns_and_exits_one        (test/print_test.rb)
    #   test_summarization_cap_ignores_reserve_tokens    (test/agent_loop_test.rb)
    # The def-name greps run FIRST (a fast clean declared-RED at base); the
    # suite then proves the count + green. Assertion counts vary — NEVER
    # pinned. No serial leg, no -W0, no retry belt: any red is fatal
    # (itemize-and-defend). The fork override is set FIRST. Measurement
    # prefix per the I112-I115 digests (PATH mise-shim scrub + TART_* env
    # scrub minus the exempt pair). Cache: t116cache (era-swapped — the
    # t115 cache is stale for this iteration).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    grep -q 'def test_print_truncation_warns_and_exits_one' test/print_test.rb || { echo "FAIL suite-par: declared def test_print_truncation_warns_and_exits_one missing from test/print_test.rb (the #10799 pin)"; exit 1; }
    grep -q 'def test_summarization_cap_ignores_reserve_tokens' test/agent_loop_test.rb || { echo "FAIL suite-par: declared def test_summarization_cap_ignores_reserve_tokens missing from test/agent_loop_test.rb (the #9512 pin)"; exit 1; }
    want=1741
    echo "ARM=core want=$want"
    ck_dir=${T116_CACHE:-$PWD/t116cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    ck_k=$(ck_key par-c1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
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
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL suite-par: parallel runs drift (want $want = base 1739 + the 2 declared defs)"; exit 1; }
    printf '%s\n' "$pout" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL suite-par: parallel F/E/S drift"; exit 1; }
    printf '%s\n' "$pout" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL suite-par: coverage audit literal"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=core want=$want parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: core-scope
  ac: AC8
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The lane's touch-set + frozen-neighbor guard. Base arm: porcelain
    # tolerance = the ^t[0-9] scratch caches (prefix-stripped matching, the
    # I109-verdict F-C corrective). Lane arm: every porcelain path is
    # additionally INSIDE the 6-path frozen touch set (the two lib seams +
    # the optional-kwarg chat factory + the two pin files + CHANGELOG).
    # The 12-file frozen-neighbor sha table byte-held at BOTH arms (every
    # sha generated programmatically at af3b04a — never re-typed): the
    # compaction settings/prompt seam, the finish_reason normalizer, the
    # session recorder, the bin/tart print wiring (the -p seam rides
    # Print.run unchanged), the DEFAULT_DIALECT seam, the <docs> pointer
    # source, the trigger/compaction pin families, the mock server, the s7
    # scenario, version.rb. agent_loop_test.rb is IN the touch set but its
    # def count moves exactly +1 (the declared #9512 pin — 70 -> 71);
    # print_test.rb likewise 8 -> 9 (the declared #10799 pin). repos outside
    # tart stay clean (-uno) — repos/pi + the promoted oracle live in
    # oracle-pins; fast-llm is FENCED OUT of this entry (no gem changes).
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL core-scope: $1"; exit 1; }
    touch_set="lib/tart/print.rb lib/tart/agent/loop.rb lib/tart/agent/chat.rb test/print_test.rb test/agent_loop_test.rb CHANGELOG.md"
    stat_tmp=$(mktemp /tmp/t116cscope.XXXXXX)
    git status --porcelain | grep -vE '^\?\? t[0-9]' > "$stat_tmp" || true
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      p=$(printf '%s' "$line" | sed -E 's/^...//')
      hit=0
      for t in $touch_set; do [ "$p" = "$t" ] && hit=1; done
      [ "$hit" -eq 1 ] || fail "porcelain path outside the frozen touch set: $line"
    done < "$stat_tmp"
    rm -f "$stat_tmp"
    n=$(grep -c 'def test_' test/agent_loop_test.rb)
    [ "$n" = "71" ] || fail "agent_loop_test.rb def count is $n (want 71 = base 70 + the ONE declared #9512 pin — anything else fails suite-par too)"
    n=$(grep -c 'def test_' test/print_test.rb)
    [ "$n" = "9" ] || fail "print_test.rb def count is $n (want 9 = base 8 + the ONE declared #10799 pin)"
    hold() {
      want=$1; shift
      for f in "$@"; do
        got=$(shasum -a 256 "$f" | cut -d' ' -f1)
        [ "$got" = "$want" ] || fail "frozen neighbor moved: $f ($got != $want)"
      done
    }
    hold c93f77d346f2518a6a90726f9f3a64c131ad46dcb01ad0d37ad4aa6a259edfbe lib/tart/compaction.rb
    hold fcd96933ea3eb1fd35fe1c94d0d3feb6977437703875a7c6789812cddf71b1ed lib/tart/agent/message.rb
    hold bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0 lib/tart/agent/session.rb
    hold daac3560bcd00a01f23e693a36702aeba969e70ff4f0a3dc0cf1f4c45032068d bin/tart
    hold 6ee0fe5bb6c602da46ee1ec7d6d6d66b749b37877b3019ecc8990ae6cbe33884 lib/tart/models.rb
    hold ad48b19f5bef4eeb9443eff28e669a670370db8fdc31d5534ca6ef65e9018acc lib/tart/agent/system_prompt.rb
    hold e6df6adc8962bf8e28d90844ad59116fc57d2861045d1f8df98eba049c292319 test/compaction_test.rb
    hold 406a8b42ad716d1d42968a61ad5ec501e09b71a21db5f806647c6d87045ebe5a test/e2e_session_test.rb
    hold 75882d6569e00b672b0ccd4cb450b8d63a64439a87b1d506357f234cc2655bc6 test/support/mock_llm_server.rb
    hold a09b5268c4e883469a91943d18b59158875ead8971cbe7ca789ce49fab9416da test/session_sink_test.rb
    hold 492a99fc810fee82999e020f386052ccd8e5646574427d200594aade750678e9 gems/tui-split-rig/scenarios/s7_compaction.yml
    hold 6b355675beb51f3d00270b37bd39f5cdee5365383ecda01c213545aa9f96f449 lib/tart/version.rb
    for r in pi fast-llm pi-extensions RatatuiRuby; do
      [ -z "$(git -C "$S/repos/$r" status --porcelain -uno)" ] || fail "repos/$r tracked tree dirty (outside this lane's scope)"
    done
    echo "CORE_SCOPE_OK touch_set=6 neighbors=12 agent_loop_defs=71 print_defs=9 outside_repos=clean"
  expect:
    exit_code: 0
    stdout_match: CORE_SCOPE_OK
- id: print-truncate
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The #10799 print-mode truncation property (declared-RED at base — the
    # genuinely new deliverable): a finish_reason "length" reply still lands
    # its streamed text on stdout, then the EXACT v1.6.0 warning on stderr and
    # exit 1 (pi print-mode.ts:163-166 — the warn comes AFTER the text; the
    # error/aborted arms keep their existing precedence, byte-held by the
    # suite's print defs). Hermetic: the real fast-completions client against
    # the suite's MockLLMServer on 127.0.0.1, raw deltas injecting
    # finish_reason "length" (D4: the truncation rides the injected stream,
    # never ambient state); StringIO stdout/stderr (the injectable seams).
    probe=$(mktemp /tmp/t116pt.XXXXXX.rb)
    cat > "$probe" <<'RUBY'
    require "tart"
    require File.expand_path("test/support/mock_llm_server", Dir.pwd)
    require "stringio"
    server = MockLLMServer.new.start
    server.script([{type: :stream, chunks: [
      {choices: [{delta: {role: "assistant", content: "partial answer"}}]},
      {choices: [{delta: {}, finish_reason: "length"}]},
    ]}])
    client = Fast::Completions::Client.new(base_url: server.url, api_key: "test-key", timeout: 10)
    chat = Tart::Agent::Chat.new(client:, model_id: "tart-test-model", provider_key: "mock")
    chat.with_instructions("test prompt")
    stdout = StringIO.new
    stderr = StringIO.new
    code = Tart::Print.run(prompt: "hello", chat:, tools: {}, stdout:, stderr:)
    server.stop
    abort "truncation must exit 1 (pi #10799 print-mode.ts:163-166), got #{code.inspect}" unless code == 1
    abort "stdout must still carry the streamed text, got #{stdout.string.inspect}" unless stdout.string == "partial answer\n"
    abort "stderr literal wrong: #{stderr.string.inspect}" unless stderr.string == "Response was truncated: the model reached its output token limit.\n"
    puts "PRINT_TRUNCATE_OK exit=1 stdout=text_held stderr=v1.6.0_literal"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$probe" 2>&1); ec=$?
    rm -f "$probe"
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL print-truncate: probe ec=$ec (no truncation branch at this arm — pi #10799)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'PRINT_TRUNCATE_OK' || { echo "FAIL print-truncate: sentinel"; exit 1; }
    echo "PRINT_TRUNCATE_OK"
  expect:
    exit_code: 0
    stdout_match: PRINT_TRUNCATE_OK
- id: sum-cap
  ac: AC2
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The #9512 summarize output-limit property (declared-RED at base — the
    # genuinely new deliverable): the summary one-shot's output cap is
    # INDEPENDENT of reserve_tokens (pi v1.6.0 compaction.ts:603-605 —
    # createSummarizationOptions sets NO maxTokens; :647/:699 reserveTokens
    # is UNUSED for the cap, "summaries use the model's output limit
    # (#9512)"; the gem's clamp_max_tokens — pi's clampMaxTokensToContext
    # port, protocol.rb:61-71 — is the clamp that rides the wire). Two
    # compaction runs over the SAME scripted turn shape at reserve 1 and
    # reserve 100 must carry the SAME max-token value on the summarize
    # request (the request whose leading system message is the
    # SUMMARIZATION_SYSTEM_PROMPT). Measured cold at base af3b04a: [0, 1] —
    # the pre-fix floor(0.8*reserve) echo (the clean FAIL line); at the
    # delivered arm: [1, 1]. The TRIGGER arithmetic (start-time gating —
    # reserveTokens' surviving job per #9512) stays OUTSIDE this probe's
    # asserts: the probe varies ONLY the cap semantics, the scripted turns
    # are identical, and the suite's trigger pins byte-hold.
    probe=$(mktemp /tmp/t116sc.XXXXXX.rb)
    cat > "$probe" <<'RUBY'
    require "tart"
    require "tart/core/loop"
    require File.expand_path("test/support/mock_llm_server", Dir.pwd)
    class ProbeSession
      NONE = Class.new do
        def none? = true
      end.new.freeze
      def poll_event(timeout:) = sleep(timeout)
      def synthetic_pending? = false
      def drain_synthetic = 0
    end
    caps = []
    [1, 100].each do |reserve|
      server = MockLLMServer.new.start
      server.script([
        {type: :stream, content: "first answer"},
        {type: :message, content: "a summary of the first turn"},
        {type: :stream, content: "second answer"},
        {type: :message, content: "a summary of the second turn"},
      ])
      client = Fast::Completions::Client.new(base_url: server.url, api_key: "test-key", timeout: 10)
      chat = Tart::Agent::Chat.new(client:, model_id: "tart-test-model", provider_key: "mock")
      chat.with_instructions("test prompt")
      agent = Tart::Agent::Loop.new(chat:, tools: {}, on_event: ->(event) {},
        compaction: {reserve_tokens: reserve, keep_recent_tokens: 1}, context_window: 14)
      agent.push_message("second question")
      Tart::Core::Loop.new(session: ProbeSession.new).run { agent.run("first question") }
      reqs = server.captured_requests
      abort "expected 4 requests at reserve=#{reserve}, got #{reqs.size}" unless reqs.size == 4
      summary = reqs.find do |r|
        m = r["messages"].is_a?(Array) && r["messages"][0]
        m.is_a?(Hash) && m["content"].to_s.start_with?("You are a context summarization assistant.")
      end
      abort "no summarize request found at reserve=#{reserve}" unless summary
      cap = summary["max_completion_tokens"] || summary["max_tokens"]
      abort "the summarize request carries NO max-token key at reserve=#{reserve} (the model's output cap must ride the wire)" unless cap.is_a?(Integer)
      caps << cap
      server.stop
    end
    abort "reserve_tokens still shapes the summarize cap: #{caps.inspect} (pi #9512 — summaries use the model's output limit)" unless caps[0] == caps[1]
    puts "SUM_CAP_OK caps=#{caps.inspect} reserve_independent=1"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$probe" 2>&1); ec=$?
    rm -f "$probe"
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL sum-cap: probe ec=$ec"; exit 1; }
    printf '%s\n' "$out" | grep -q 'SUM_CAP_OK' || { echo "FAIL sum-cap: sentinel"; exit 1; }
    echo "SUM_CAP_OK"
  expect:
    exit_code: 0
    stdout_match: SUM_CAP_OK
- id: s7-wire
  ac: AC3
  cwd: repos/tart
  timeout: 900
  cmd: |
    # The s7 wire convergence — the drift census's ONE new wire class, owned
    # by mapped #9512, THIS entry's deliverable (declared-RED at base): the
    # rig's s7_compaction leg runs BOTH apps against the same mock; the
    # summarize request's max-token field must EQUAL the ORACLE's same-run
    # value AND the frozen literal 1 (the measured I113 census row: pi-ai
    # clamps model.maxTokens=512 to the rig mock's contextWindow:10 ->
    # MIN_MAX_TOKENS=1, simple-options.js:32; under a real context window
    # the field is the model's output cap). Measured cold at base af3b04a:
    # tart=0 (the pre-fix floor(0.8*reserve)=0 echo, the truthy-Ruby-0
    # shape — JS omits at 0, the gem emits it) vs oracle=1 — the clean FAIL
    # line. The summarize request is selected by its SUMMARIZATION_SYSTEM_PROMPT
    # leading system message (never by index). Caps prefix + BOTH rail kill
    # switches + HERDR_*/detection scrubs + private tmux (the standing law).
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t116tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t116-s7
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s7_compaction.yml --out tmp/t116-s7 >/tmp/t116-s7.log 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL s7-wire: rig ec=$ec (leg must complete clean — battery-sweep owns the screen verdict)"; exit 1; }
    caps=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
    def summarize_cap(path)
      reqs = File.readlines(path).map { |l| JSON.parse(l) }
      hits = reqs.select do |r|
        m = r["body"] && r["body"]["messages"].is_a?(Array) && r["body"]["messages"][0]
        m.is_a?(Hash) && m["content"].to_s.start_with?("You are a context summarization assistant.")
      end
      abort "expected exactly one summarize request in #{path}, got #{hits.size}" unless hits.size == 1
      body = hits[0]["body"]
      cap = body["max_completion_tokens"] || body["max_tokens"]
      abort "the summarize request in #{path} carries no max-token field" unless cap.is_a?(Integer)
      cap
    end
    tart = summarize_cap("tmp/t116-s7/run-1/tart-requests.jsonl")
    oracle = summarize_cap("tmp/t116-s7/run-1/pi-requests.jsonl")
    puts "S7CAP tart=#{tart} oracle=#{oracle}"
    abort "tart summarize cap #{tart} != oracle same-run cap #{oracle} (the #9512 convergence)" unless tart == oracle
    abort "the converged cap is #{tart}, want the frozen literal 1 (the rig mock contextWindow:10 clamp)" unless tart == 1
    puts "S7_WIRE_OK tart=#{tart} oracle=#{oracle} converged=1"')
    rm -rf tmp/t116-s7
    printf '%s\n' "$caps"
    printf '%s\n' "$caps" | grep -q 'S7_WIRE_OK' || { echo "FAIL s7-wire: convergence (see the cap line above — at base tart carries the reserve-floor echo 0)"; exit 1; }
    echo "S7_WIRE_OK"
  expect:
    exit_code: 0
    stdout_match: S7_WIRE_OK
- id: battery-sweep
  ac: AC6
  cwd: repos/tart
  timeout: 1800
  cmd: |
    # The re-purposed drift probe + the FULL settled-screen battery at the
    # DEFAULT oracle (GREEN at BOTH arms by design: it pins the settled-screen
    # parity property, and repin-state is the arm discriminator. Post-repin the
    # default IS the promoted v1.6.0 worktree; at base it is the retired v1.1.0
    # clone — either way every leg must hold). The I113 drift-probe's assertion
    # is INVERTED here: the tracked version-banner pair must be GONE from every
    # leg (I113 asserted it present on s1; BRIEF §8 — it "bumps when the oracle
    # pin moves"). s5 carries the recorded BOTH-ARMS environmental wrap pair
    # (tart's $TMPDIR spill path wraps at 120 cols — the drift report's finding,
    # a named rig-seat backlog candidate, NEVER a repin item): its candidates
    # are tolerated iff each is one of the two recorded strings and no banner
    # text rides along. s9 runs 3x cold (the I113 judge-side transient-capture
    # finding: ONE of EIGHT cold re-runs produced a hint-row pair — re-run with
    # repetition when re-baselining). Out dirs use the standing SHORT-name
    # convention (tmp/t116-<short3>): the parity-run-path anchor 'run-\d+/' is
    # cut by the 120-col pane when the out-dir name is longer (measured this
    # session — an out dir 2 chars longer moved the cut INSIDE the anchor and
    # surfaced a false candidate). Private-tmux prefix + BOTH rail kill
    # switches + HERDR_*/detection-env scrubs (the I112/I113 caps law).
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    run_leg() {
      s="$1"; short=$(printf '%s' "$s" | cut -c1-3); out="tmp/t116-$short"
      TM=$(mktemp -d /tmp/t116tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      rm -rf "$out"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "$out" >"/tmp/t116-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      verdict=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
        s = ARGV[0]; ec = Integer(ARGV[1])
        wrap = ["+ of 2100 lines]", "-"].freeze
        j = JSON.parse(File.read("tmp/t116-#{s[0,3]}/summary.json"))
        abort "rig_failure=#{j["rig_failure"].inspect}" unless j["rig_failure"].nil?
        cand = j["candidates"] || []
        if s == "s5_bash_truncation"
          extra = cand - wrap
          ok = ec <= 1 && extra.empty? && !cand.any? { |c| c.include?("\u2580\u2580\u2588") }
        else
          ok = ec == 0 && cand.empty?
        end
        puts "#{s} ec=#{ec} ok=#{ok} candidates=#{cand.inspect}"
      ' "$s" "$ec" 2>&1) || ok=0
      echo "$verdict"
      case "$verdict" in
        *"ok=true"*) ;;
        *) ok=0; tail -5 "/tmp/t116-$short.log";;
      esac
      rm -rf "$out"
    }
    for s in s1_text_turn s2_tool_turn s3_tool_turn_files s4_bash_variants s5_bash_truncation s6_long_calls s7_compaction s8_zero_usage_compaction s9_startup_help s10_editor_wrap s16_resize_wrap; do
      run_leg "$s"
    done
    run_leg s9_startup_help
    run_leg s9_startup_help
    [ "$ok" -eq 1 ] || { echo "FAIL battery-sweep: a leg red (candidates above; the standing lane-seat s9-depth and wire-path classes judge by canonical-path re-prove — never amend a frozen gate)"; exit 1; }
    echo "BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only"
  expect:
    exit_code: 0
    stdout_match: BATTERY_SWEEP_OK
```

## Builder Prompt

### core

You are the BUILDER for lane `core` of architect iteration I116
`print-summary-semantics` (the pi-1.6-repin plan's ENTRY 3 — repo tart).
You are a tart subagent executing a frozen contract; the Specification
below is verbatim-binding. This is the iteration's ONLY lane — no sibling,
no sequencing, no cross-repo dependency (the gem is fenced OUT: fast-llm
0.10.0 stands published + locked; you change NO gem file and NO lock).

YOUR LANE'S DELIVERABLE, in one paragraph: land the two v1.6.0 semantics
ports — #10799: print mode grows the truncation branch (a "length" stop
still lands the assistant text on stdout, then the EXACT v1.6.0 warning
on stderr + exit 1, pi print-mode.ts:163-166); #9512: the summarize
one-shot's reserve-min output cap DIES (min(floor(0.8*reserve), model max)
removed with its method — the summary rides the model's output cap, the
gem's existing clamp on the wire; pi compaction.ts:603-605 + :647/:699) —
so the s7 summarize request's max_completion_tokens converges to the
oracle's same-run shape (measured: base tart 0 vs oracle 1; delivered
1 == 1). Land EXACTLY the two declared pins (one per fix, named in the
contract — the suite membership gate freezes 1739 + 2 = 1741) and one
Unreleased CHANGELOG entry.

MAY-TOUCH (the frozen 6-path touch set — nothing else in the repo):
lib/tart/print.rb, lib/tart/agent/loop.rb, lib/tart/agent/chat.rb,
test/print_test.rb, test/agent_loop_test.rb, CHANGELOG.md.

MUST-NOT: the compaction TRIGGER arithmetic (threshold_exceeded?, the
overflow trigger, Compaction.prepare, Compaction::Settings,
lib/tart/compaction.rb — start-time gating is reserveTokens' SURVIVING job
per #9512; only the output-limit semantics move); lib/tart/agent/message.rb
(the finish_reason normalizer already carries "length"); bin/tart (the -p
seam rides Print.run unchanged); the GEM and the lock (Gemfile +
Gemfile.lock move in NO lane this entry; fast-llm is out of scope); the
rig, the scenarios (s7 included), identity.rb, models.rb,
agent/system_prompt.rb; the frozen architect gates (never edit one); every
EXISTING test def (the measured blast radius is ZERO pins — Pin 6
test_zai_summarization_request_carries_max_tokens_and_thinking and Pin 8
test_compat_nil_summarization_request_keeps_todays_shapes assert key
PRESENCE and hold post-fix — re-seat NOTHING); the e2e legs (the I42
instrument stays byte-held); build/pi-oracle-v1.6.0/ (the oracle worktree
is read-only grounding); NO git push, NO gem push.

MEASURED FACTS (spec-time, cold — trust these): base = af3b04a on
project/ratatui-event-fd-seam, suite 1739/0F/0E/5S wall ~37s. The s7 rig
leg at base: oracle caps [1, 1], tart caps [1, 0] (the summarize request
carries 0 — the floor(0.8*reserve=0) echo; Ruby 0 is TRUTHY so the key is
EMITTED at 0, never absent). At the delivered arm (a spec-time probe with
both fixes + both pins): s7 tart [1, 1] == oracle [1, 1]; the truncation
probe exits 1 with stdout "partial answer
" and stderr exactly
"Response was truncated: the model reached its output token limit.
";
the cap probe reads [1, 1] at reserve 1 and 100 (base [0, 1]); the full
suite 1741/0F/0E/5S wall 36.7s. The v1.6.0 sources: pi
print-mode.ts:150-168 (error :154-156, text :158-161, length warn :163-166
— the warn comes AFTER the text); compaction.ts createSummarizationOptions
:595-607 sets NO maxTokens (:603-605), :647/:699 reserveTokens UNUSED for
the cap. The gem's clamp_max_tokens (protocol.rb:61-71, the pi
clampMaxTokensToContext port) is the wire clamp — NO gem change is needed
or allowed. Known gate classes: wire-golden at a NON-canonical lane seat
reads RED solely on the I105-F9 <cwd> seat pointer (one occurrence;
seat-swap re-proves d7bb1b19…) — the recorded adjudication class, record
it, never chase it; s9 is seat-sensitive at some seats (the I115 finding).

HAZARDS: the string-literal hazard (the stderr warning is an EXACT
literal with a trailing newline — verify hit-counts after every scripted
patch); the 0-vs-nil hazard (passing an explicit 0 or nil cap down
summary_chat would silently re-break s7 — the summarize path must set NO
per-call cap at all); D4 (the truncation pin injects finish_reason
"length" through the mock's raw chunks — never ambient state);
parallel-only suite (never serial, never -W0); assertion counts are never
pinned by gates — do not pin them yourself; write your scratch + probe
outputs under build/I116-print-summary-semantics-core/, never into the
repo; the rig legs need the caps prefix (both kill switches + HERDR_*
scrub + private TMUX_TMPDIR) and SHORT out dirs (tmp/t116-<short>).

The frozen Specification follows, verbatim:

- **Objective.** Land the ENTRY-3 semantics ports of the ratified REPIN (BRIEF §8 — the
  exact-parity program): **#10799** — print-mode truncation: a `"length"` stop still lands
  the assistant text on stdout, then the EXACT v1.6.0 warning on stderr and exit 1 (pi
  `print-mode.ts:163-166`, the warn AFTER the text; the error/aborted precedence arms
  byte-held); **#9512** — summarize output-limit semantics: the reserve-min floor DIES, the
  summary one-shot rides the model's output cap with NO per-call cap set (pi
  `compaction.ts:603-605` createSummarizationOptions sets no maxTokens; `:647`/`:699`
  reserveTokens is unused for the cap), and **the s7 `max_completion_tokens` wire field
  converges to the oracle's same-run shape** (measured: base tart `0` vs oracle `1`;
  delivered `1 == 1`). Both pinned deterministically (no wall-clock). The mapped-surface
  tally nets 4 → 2 standalone (Grounds §5). The compaction TRIGGER arithmetic is NOT this
  entry's (start-time gating is reserveTokens' surviving job); the gem is FENCED OUT
  (fast-llm 0.10.0 stands, no gem changes); print's other exits byte-held; LaTeX GATED,
  never a build item.

- **Base state (Grounds §0/§1).** tart `af3b04a` on `project/ratatui-event-fd-seam` (I115
  integrated; suite 1739/0F/0E/5S; PR jetpks/tart#31 open). fast-llm main `b21632d`, gem
  0.10.0 published + locked (byte-matched checksum — no lock movement this entry). The
  standing oracle is the promoted v1.6.0 worktree; the wire-golden gate carries the
  PATH-NORMALIZED digester + `d7bb1b19…` unchanged (the I115 standing law).

#### Lane `core` contract (repo tart, base af3b04a)

1. **#10799 — the truncation branch.** `lib/tart/print.rb`: after the assistant text lands
   on stdout, a final assistant message whose `finish_reason` is `"length"` (the gem's
   `map_stop_reason` → `:length` → the Message's normalized string) writes the EXACT
   v1.6.0 warning to stderr — `Response was truncated: the model reached its output token
   limit.` with a trailing newline — and returns `EXIT_ERROR`; any other stop returns
   `EXIT_OK`. The error/aborted arm keeps its precedence ABOVE this branch (pi
   :154-156 before :158-166); the last message decides exactly as today (an assistant
   message only; anything else prints nothing and exits as today). Re-point the file's
   tail + module-header citations from the v1.1.0 lines to the v1.6.0 lines
   (print-mode.ts:150-168, the warn :163-166, pi #10799).
2. **#9512 — the summarize cap.** `lib/tart/agent/loop.rb` `summarize`: the
   `max_output_tokens: summarization_max_tokens` argument DIES and the
   `summarization_max_tokens` method is REMOVED (no dead code); the summary one-shot sets
   NO per-call cap — the wire cap is the gem's clamp of the wire model's own `max_tokens`
   (`clamp_max_tokens`, the pi clampMaxTokensToContext port — the s7 convergence measured
   Green with zero gem changes). The :693-696 comment re-points at the v1.6.0 sources
   (compaction.ts:603-605 no maxTokens; :647/:699 reserveTokens unused for the cap —
   "summaries use the model's output limit (#9512)"). `lib/tart/agent/chat.rb`
   `summary_chat` drops its required `max_output_tokens:` (the kwarg becomes optional/nil
   — the exact signature shape is the builder's; the PROPERTY is: no per-call cap on the
   summarize path, `with_max_output_tokens` itself stays for other callers).
3. **The two declared pins (EXACTLY these two new defs — the membership gate freezes
   1739 + 2 = 1741).** In `test/print_test.rb`:
   `test_print_truncation_warns_and_exits_one` — the MockLLMServer injects a stream whose
   final delta carries `finish_reason: "length"` (raw `chunks:` — D4: injected, never
   ambient); asserts `EXIT_ERROR`, stdout `"partial answer\n"` (the text lands BEFORE the
   warning), and the exact stderr literal. In `test/agent_loop_test.rb`:
   `test_summarization_cap_ignores_reserve_tokens` — two compaction runs over the SAME
   scripted turns at `reserve_tokens: 1` and `reserve_tokens: 100` (context_window 14,
   the Pin-6/Pin-8 turn shape); asserts the two summarize requests carry the SAME
   max-token value (reserve-independent), selected by the SUMMARIZATION_SYSTEM_PROMPT
   leading system message, never by index; the assert message cites pi #9512.
4. **CHANGELOG.** One Unreleased entry in `CHANGELOG.md` documenting both visible
   semantics (print truncation warn + exit 1; the summarize cap now the model's output
   cap — pi v1.6.0 #10799/#9512), citing the v1.6.0 sources.
5. **Verification (the lane's own report).** The full battery at the delivered arm:
   the suite (1741/0F/0E/5S — the declared growth), the wire-golden gates (the
   PATH-NORMALIZED `d7bb1b19…` at the canonical seat; at the lane seat the known
   I105-F9 `<cwd>` pointer red is the recorded adjudication class — one occurrence,
   seat-swap-proven), the s7 wire leg (tart cap == oracle cap == 1), and the full
   11-scenario battery sweep (zero screen movement; s9 ×3 cold; the s5 recorded wrap pair
   tolerated). Record every leg's exact summary line + exit codes.

#### Output format

The lane writes `build/I116-print-summary-semantics-core/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements (grounds/spec/AC lines
quoted verbatim + the objection), then RAW EVIDENCE ONLY: the truncation pin's transcript
(stdout/stderr/exit), the cap probe's `[1, 100]` cap values at the delivered arm, the s7
leg's cap line (`S7CAP tart=… oracle=…`), the suite/battery legs' exact summary lines, and
every command's exit code.

#### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT — the socket
  is load-bearing for signed commits.
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (~37 s at this seat;
  the 150 s gate budget holds). Cache dir `t116cache/` (era-swapped — the t115 cache is
  stale for this iteration).
- The rig-bearing caps prefix (every battery/wire leg): the fork override preamble FIRST;
  then the HERDR_*/detection scrubs + `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after each leg; SHORT out dirs only
  (`tmp/t116-<short>` — the pane-cut path-length hazard).
- The s7 wire leg: `gems/tui-split-rig/bin/tui-split-rig run
  gems/tui-split-rig/scenarios/s7_compaction.yml --out tmp/t116-s7`, then read
  `run-1/{tart,pi}-requests.jsonl`; the summarize request is the one whose
  `body.messages[0].content` starts with `You are a context summarization assistant.` —
  its `max_completion_tokens` must equal the pi-side one (both `1` at the delivered arm).
- The v1.6.0 sources read at `build/pi-oracle-v1.6.0/packages/coding-agent/src/` —
  `modes/print-mode.ts`, `core/compaction/compaction.ts` (NEVER edit the worktree).

#### Boundaries

- **May-touch — lane `core`** (6 paths, the frozen ```lanes fence is the contract):
  `lib/tart/print.rb`, `lib/tart/agent/loop.rb`, `lib/tart/agent/chat.rb`,
  `test/print_test.rb`, `test/agent_loop_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** the compaction TRIGGER arithmetic (`threshold_exceeded?`, the
  overflow trigger, `Compaction.prepare`, `Compaction::Settings`, `lib/tart/compaction.rb`)
  — reserveTokens' surviving job per #9512; `agent/message.rb` (the finish_reason
  normalizer already carries `"length"`); `bin/tart` (the `-p` seam rides `Print.run`
  unchanged); the GEM and its lock (fast-llm 0.10.0 stands — `Gemfile`/`Gemfile.lock`
  move in NO lane this entry); the rig, the scenarios (s7 included), `identity.rb`,
  `models.rb`, `agent/system_prompt.rb` (the `<docs>` pointer source); the wire-golden/
  parity/battery GATES (frozen); every existing test def (the re-seat class is EMPTY this
  entry — the measured blast radius is zero pins, Grounds §2); e2e legs (the I42
  instrument stays byte-held — the truncation pin lives in `print_test.rb`).
- **Out-of-scope:** ENTRY 4's surfaces (#10785 resume tool-restore, #9276 grep context);
  the 4 already-ported rows; the s5-wrap pair; session format; validation shapes;
  pi-extensions; the deviations ledger; the backlog residue (CJK / sniffing / D-0.1);
  LaTeX (GATED, never a build item). No `git push` anywhere; no `gem push` (the owner's);
  no publish dependency.

### Lane plan

ONE lane, ONE iteration, ONE repo (the plan's own ENTRY-3 letter; the gem is fenced out —
no cross-repo dependency, no sequencing). The lane's gates run at the frozen checkout; the
declared-RED gates are `print-truncate`, `sum-cap`, `s7-wire`, `suite-par`, `core-scope`
(all five trace to the two new pins — every one verified with a clean discriminating FAIL
line at base this session); `oracle-pins`, `wire-golden`, `battery-sweep` are GREEN at base
(cold-verified this session, the rehearsal stamp is the record).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/print.rb
    - lib/tart/agent/loop.rb
    - lib/tart/agent/chat.rb
    - test/print_test.rb
    - test/agent_loop_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Lane `core` at `high` (the standing builder routing: zai/glm-5.3-flash ·
  high; set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).

## Builder Report

### core

# I116 `print-summary-semantics` — lane `core` builder report

Repo tart, worktree `build/I116-print-summary-semantics-core/wt`, branch
`lane/I116-print-summary-semantics-core`, base `af3b04a` (porcelain clean at dispatch).
No git write commands were run at any point (the judge's empty `git log af3b04a..` check
stands authoritative). Report written incrementally; raw evidence only below the PHASE 0
section.

## PHASE 0 — plan and disagreement check

Plan (frozen contract, 6-path touch set, two pins exactly):

1. `lib/tart/print.rb` — add the truncation branch after `final_response(agent, stdout)`:
   final assistant message with `finish_reason == "length"` → the EXACT v1.6.0 literal on
   stderr (`Response was truncated: the model reached its output token limit.` + trailing
   newline) and `EXIT_ERROR`; all other stops keep `EXIT_OK`; the error/aborted arm keeps
   its precedence above the branch; re-point the file's v1.1.0 citations to v1.6.0
   (print-mode.ts:150-168; error :154-156, text :158-161, warn :163-166).
2. `lib/tart/agent/loop.rb` — `summarize` drops the `max_output_tokens:` argument;
   `summarization_max_tokens` REMOVED (no dead code); the :689-696 comment re-points at
   compaction.ts:603-605 (no maxTokens) + :647/:699 (reserveTokens unused for the cap).
3. `lib/tart/agent/chat.rb` — `summary_chat`'s `max_output_tokens:` becomes optional
   (nil = no per-call cap); `with_max_output_tokens` itself stays (the chat's public seam).
4. `test/print_test.rb` — add EXACTLY `test_print_truncation_warns_and_exits_one`
   (raw `chunks:` delta injection, D4).
5. `test/agent_loop_test.rb` — add EXACTLY `test_summarization_cap_ignores_reserve_tokens`
   (reserve 1 vs 100, context_window 14, Pin-6/Pin-8 turn shape, SUMMARIZATION_SYSTEM_PROMPT
   selection, #9512 in the assert message).
6. `CHANGELOG.md` — one Unreleased entry for both semantics.

Verification order: base-arm probes (print-truncate / sum-cap RED evidence in THIS worktree)
→ the two lib edits + the chat kwarg → the two pins + CHANGELOG → gate battery
(print-truncate, sum-cap, core-scope, s7-wire, suite-par, then wire-golden/oracle-pins/
battery-sweep guards) → report.

Spec-vs-reality checks performed before any edit (all CONFIRMED, no disagreement):

| Spec claim | Checked against | Result |
| --- | --- | --- |
| print-mode.ts:150-168; error :154-156, text :158-161, warn :163-166 (warn AFTER text) | `build/pi-oracle-v1.6.0/packages/coding-agent/src/modes/print-mode.ts` (read-only) | EXACT — warn arm is :163-166 inside the else after the text loop :158-162 |
| compaction.ts createSummarizationOptions :595-607 sets NO maxTokens; :647/:699 reserveTokens UNUSED for the cap ("summaries use the model's output limit (#9512)" — the `_reserveTokens` param) | `build/pi-oracle-v1.6.0/packages/coding-agent/src/core/compaction/compaction.ts` | EXACT — options = { signal, apiKey, headers, env, sessionId } only; `_reserveTokens` unused |
| gem `clamp_max_tokens` is the wire clamp (protocol.rb:61-71), `requested = max_tokens \|\| model.max_tokens`, min 1 | installed fast-completions-0.10.0 `lib/fast/completions/protocol.rb:61-71` | EXACT — nil per-call cap falls to the wire model's own `max_tokens`, so NO gem change is needed |
| base def counts 70 / 8 | `grep -c "def test_"` in this worktree at af3b04a | 70 / 8 (agent_loop_test.rb / print_test.rb) |
| base suite 1739/0F/0E/5S | rehearsal stamp `build/rehearse/I116-print-summary-semantics-20261122T220621.453236.md` (frozen record) | recorded 3G/5R, 1739 base |
| `summarization_max_tokens` has NO other caller | grep across lib/test/bin | only loop.rb:706/:713 |
| `summary_chat` has no other caller | grep across lib/test/bin | only loop.rb:705 |
| FINISH_REASONS carries "length" (must-not-touch holds) | `lib/tart/agent/message.rb` normalize_finish_reason (Symbol → string via FINISH_REASONS) | confirmed; gem `map_stop_reason` → `:length` arrives normalized as the String `"length"` |
| SUMMARIZATION_SYSTEM_PROMPT leading text | `lib/tart/compaction.rb:42-43` | starts `You are a context summarization assistant.` |

**PHASE 0 disagreements: NONE.** Every checkable spec claim (oracle line numbers verbatim,
measured base caps, def counts, caller census, gem clamp shape) matched reality in this
worktree at `af3b04a`. No silent scope additions; nothing outside the 6-path fence.

One note recorded for the judge (not a disagreement): the prompt's 0-vs-nil hazard says
"passing an explicit 0 or nil cap down summary_chat would silently re-break s7 — the
summarize path must set NO per-call cap at all". Measured reality: `Chat#step` ALWAYS
passes `max_tokens: @max_output_tokens` (chat.rb:214) and the field's default IS nil
(chat.rb:54), and the gem's `requested = max_tokens || model.max_tokens` (protocol.rb:62)
falls to the wire model's own cap on nil — so `summary_chat` with the kwarg ABSENT is
byte-equivalent to any nil shape. The delivered implementation removes the cap entirely at
the call site (loop.rb passes no cap at all), which satisfies the hazard's operative
requirement; the s7-wire + sum-cap gates prove the shape empirically (below).

## RAW EVIDENCE

Method note: the gate evidence below was produced by extracting each frozen gate body
verbatim out of the arch fence (`architecture/I116-print-summary-semantics.md`) and running
it unmodified with cwd = this lane worktree (the gates are cwd-relative; the runner lives at
`/tmp/t116b/run-gate.sh`, outside the repo; for `suite-par` it sets `T116_CACHE=$PWD/t116cache`).
Every command's exit code is recorded inline. The `IO::Buffer is experimental` warning line in
the probe outputs is the standing advisory-noise class (I108–I115 precedent), not a failure.

### 0. Base-arm probes (this worktree at af3b04a, pre-edit)

Worktree state before any edit: `git rev-parse HEAD` →
`af3b04a6a89e3051c9a78809f6b325e6932cb995`; `git status --porcelain` (non-scratch) → empty.

Base `print-truncate` — exit 1 (the declared RED, the frozen discriminating line verbatim):

```
truncation must exit 1 (pi #10799 print-mode.ts:163-166), got 0
FAIL print-truncate: probe ec=1 (no truncation branch at this arm — pi #10799)
```

Base `sum-cap` — exit 1 (the declared RED, the frozen discriminating line verbatim):

```
reserve_tokens still shapes the summarize cap: [0, 1] (pi #9512 — summaries use the model's output limit)
FAIL sum-cap: probe ec=1
```

Base `core-scope` — exit 1 (the declared RED, the frozen discriminating line verbatim):

```
FAIL core-scope: agent_loop_test.rb def count is 70 (want 71 = base 70 + the ONE declared #9512 pin — anything else fails suite-par too)
```

Base `s7-wire` — exit 1 (the declared RED, the frozen discriminating lines verbatim):

```
S7CAP tart=0 oracle=1
FAIL s7-wire: convergence (see the cap line above — at base tart carries the reserve-floor echo 0)
tart summarize cap 0 != oracle same-run cap 1 (the #9512 convergence)
```

(`suite-par` base RED is implied by `core-scope`'s def-count line and was not separately
re-run at base — the frozen rehearsal stamp
`build/rehearse/I116-print-summary-semantics-20261122T220621.453236.md` carries it:
"declared def test_print_truncation_warns_and_exits_one missing from test/print_test.rb".)

### 1. Delivered arm — the five declared-RED gates, all GREEN

`print-truncate` — exit 0:

```
PRINT_TRUNCATE_OK exit=1 stdout=text_held stderr=v1.6.0_literal
PRINT_TRUNCATE_OK
```

`sum-cap` — exit 0 (the cap probe's `[1, 1]` at reserve 1 and 100; base was `[0, 1]`):

```
SUM_CAP_OK caps=[1, 1] reserve_independent=1
SUM_CAP_OK
```

`core-scope` — exit 0:

```
CORE_SCOPE_OK touch_set=6 neighbors=12 agent_loop_defs=71 print_defs=9 outside_repos=clean
```

`s7-wire` — exit 0 (the cap line `S7CAP tart=1 oracle=1`):

```
S7CAP tart=1 oracle=1
S7_WIRE_OK tart=1 oracle=1 converged=1
S7_WIRE_OK
```

`suite-par` — exit 0 (parallel-only, t116cache, the exact declared growth):

```
ARM=core want=1741
CACHE_MISS key=af3b04a6a89e3051c9a78809f6b325e6932cb995.f8f659e8532a630e.par-c1
COVERAGE_OK runs=1741 enum=1741
PARALLEL_OK runs=1741 assertions=12686 failures=0 errors=0 skips=5 workers=8 wall=36.2s
PARALLEL_LEG runner_wall=36s (budget 150s)
SUITE_PAR_OK arm=core want=1741 parallel_wall=36s
```

### 2. The two pin files, run individually

`bundle exec ruby -Ilib -Itest test/print_test.rb` — exit 0:

```
9 runs, 39 assertions, 0 failures, 0 errors, 0 skips
```

`bundle exec ruby -Ilib -Itest test/agent_loop_test.rb` — exit 0:

```
71 runs, 366 assertions, 0 failures, 0 errors, 0 skips
```

(No existing def moved: the suites' pre-existing defs all pass untouched — the zero-reseat
blast radius holds.)

### 3. The guard gates (oracle-pins / wire-golden / battery-sweep)

`oracle-pins` — exit 0:

```
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
```

`wire-golden` at THIS lane seat — exit 1, the KNOWN I105-F9 adjudication class (the
non-canonical-seat `<cwd>` seat pointer; one occurrence; TOOLS literal byte-held):

```
BODY=5e3740147cdb9342cc073bd8e1154c84d698286e00b743abef86eeda22920188
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
```

Seat-swap re-prove (the recorded I114/I115 adjudication shape): same s1 rig leg, same
digester, ONLY the lane seat path swapped for the canonical seat path —
`…/build/I116-print-summary-semantics-core/wt` → `…/repos/tart`:

```
LANE_SEAT  body=5e3740147cdb9342cc073bd8e1154c84d698286e00b743abef86eeda22920188
SEAT_SWAP  body=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
SWAP_MATCH=d7bb1b19_EXACT
```

The BODY delta is a pure path substitution — i.e. the lane-seat red is SOLELY the `<cwd>`
seat pointer; the message bytes themselves are byte-held (the standing AC4 adjudication;
the judge re-proves GREEN at the canonical seat, measured at base).

`battery-sweep` at this lane seat — exit 1 on ONE leg, s16, the seat-path-length class;
the other 12 legs clean:

```
s1_text_turn ec=0 ok=true candidates=[]
s2_tool_turn ec=0 ok=true candidates=[]
s3_tool_turn_files ec=0 ok=true candidates=[]
s4_bash_variants ec=0 ok=true candidates=[]
s5_bash_truncation ec=1 ok=true candidates=["+ of 2100 lines]", "-"]   <- the recorded BOTH-ARMS wrap pair, tolerated
s6_long_calls ec=0 ok=true candidates=[]
s7_compaction ec=0 ok=true candidates=[]
s8_zero_usage_compaction ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
s10_editor_wrap ec=0 ok=true candidates=[]
s16_resize_wrap ec=1 ok=false candidates=["-/Users/eric/architect/spaces/20261009-pi-port/build/I116-print-summary-semant...", "+/Users/eric/architect/spaces/20261009-pi-port/build/I116-print-summary-semantics"]
s9_startup_help ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
FAIL battery-sweep: a leg red (candidates above; the standing lane-seat s9-depth and wire-path classes judge by canonical-path re-prove — never amend a frozen gate)
```

The s16 lane-seat candidates are the 100+-char lane seat path itself wrapping at the
120-col pane (the I113 out-dir/path-length class — the lane seat
`build/I116-print-summary-semantics-core/wt` is far longer than the canonical
`repos/tart`). Canonical-path re-prove (the gate's own prescribed adjudication), run at
the standing checkout `repos/tart` @ `af3b04a6a89e3051c9a78809f6b325e6932cb995`:

```
rig ec=0
rig_failure=nil candidates=[]
```

s16 is clean at the canonical seat; neither moved surface renders on any settled screen
(the truncation warn is print-mode-only — the s-legs never run print mode; the summarize
cap is wire-only — proven by s7's `candidates=[]` in the same sweep). The lane-seat s16
red is recorded, never chased.

### 4. Hygiene / blast radius

- `git status --porcelain` at the delivered arm (after every leg):
  exactly the 6 touch paths modified + the excluded `?? t116cache/` scratch:

```
 M CHANGELOG.md
 M lib/tart/agent/chat.rb
 M lib/tart/agent/loop.rb
 M lib/tart/print.rb
 M test/agent_loop_test.rb
 M test/print_test.rb
?? t116cache/
```

- `git diff --stat`:

```
 CHANGELOG.md            |  2 ++
 lib/tart/agent/chat.rb  | 14 +++++++++-----
 lib/tart/agent/loop.rb  | 31 +++++++++++++------------------
 lib/tart/print.rb       | 37 +++++++++++++++++++++++++++++--------
 test/agent_loop_test.rb | 37 +++++++++++++++++++++++++++++++++++++
 test/print_test.rb      | 18 ++++++++++++++++++
 6 files changed, 108 insertions(+), 31 deletions(-)
```

- `summarization_max_tokens` residue grep across lib/test/CHANGELOG: ZERO code hits (the
  method is fully removed; the only `floor(0.8` hit is the CHANGELOG prose DESCRIBING the
  dead mechanism). `summary_chat`'s only caller is the loop's `summarize`, which now passes
  no cap at all; `with_max_output_tokens` itself stays (no production caller post-fix —
  the chat's public seam, kept per the contract).
- NO git write command was ever run (no commit/add/branch/reset/checkout; the judge's
  empty `git log af3b04a..` check holds).
- No gem/lock file touched; no repo outside tart touched (core-scope's outside-repos leg
  GREEN); the oracle worktree was only ever READ.

### 5. The truncation pin's transcript (raw)

Probe over the suite's MockLLMServer, raw `chunks:` deltas ending `finish_reason:
"length"` (D4 — injected, never ambient):

```
exit=1
stdout="partial answer\n"
stderr="Response was truncated: the model reached its output token limit.\n"
```

exit code of the probe run: 0.

### 6. Command exit codes (consolidated)

| Leg | exit |
| --- | --- |
| base print-truncate | 1 (declared RED) |
| base sum-cap | 1 (declared RED) |
| base core-scope | 1 (declared RED) |
| base s7-wire | 1 (declared RED) |
| delivered print-truncate | 0 |
| delivered sum-cap | 0 |
| delivered core-scope (run twice: before and after suite-par populated the cache) | 0 / 0 |
| delivered s7-wire | 0 |
| delivered suite-par | 0 |
| ruby -Ilib -Itest test/print_test.rb | 0 |
| ruby -Ilib -Itest test/agent_loop_test.rb | 0 |
| oracle-pins | 0 |
| wire-golden (lane seat) | 1 (recorded I105-F9 `<cwd>` class; seat-swap re-proves `d7bb1b19…` EXACT) |
| battery-sweep (lane seat) | 1 (solely s16, the seat-path-length class; canonical re-prove ec=0, candidates=[]) |
| truncation transcript probe | 0 |

## STATUS

STATUS: COMPLETE — all five declared-RED gates GREEN at the delivered arm with the exact
frozen sentinels (PRINT_TRUNCATE_OK / SUM_CAP_OK caps=[1, 1] / S7CAP tart=1 oracle=1 /
SUITE_PAR_OK want=1741 0F/0E/5S wall 36.2s / CORE_SCOPE_OK 71+9 defs); base REDs reproduced
with the verbatim frozen discriminating lines; the two guard reds at this lane seat are
exactly the pre-recorded adjudication classes (wire-golden I105-F9 `<cwd>` — seat-swap
re-proves `d7bb1b19…` EXACT; battery-sweep s16 seat-path-length — canonical re-prove
clean), re-proven per the gates' own prescribed shapes; blast radius exactly the 6-path
fence; no commits, no pushes, no gem movement.

<tool_call>bash<arg_key>command</arg_key><arg_value>cd /Users/eric/architect/spaces/20261009-pi-port/build/I116-print-summary-semantics-core/wt && git status --porcelain | grep -vE '^\?\? t[0-9]' ; echo "porcelain-non-scratch-end"; git rev-parse HEAD

## Verdict

- **Disagreement rulings** — the builder's PHASE 0 raised **NONE** (every checkable spec claim
  re-measured in-worktree and CONFIRMED). The one recorded NOTE (not filed as a
  disagreement): the prompt's 0-vs-nil hazard overstated — `Chat#step` always passes
  `max_tokens: @max_output_tokens` whose default IS nil, and the gem's
  `requested = max_tokens || model.max_tokens` (protocol.rb:62) makes kwarg-absent
  byte-equivalent to any nil shape. **ACCEPT** — the operative property (NO per-call cap on
  the summarize path) is satisfied the stronger way: the call site passes no cap at all
  (loop.rb passes only `instructions:`), and the wire shape is proven empirically by my own
  cold gate runs (`SUM_CAP_OK caps=[1, 1]`, `S7CAP tart=1 oracle=1 converged=1`).

- **Frozen OQs.**
  - **OQ-1 ACCEPT** — membership growth ratified: my fresh-cache suite run reads
    `PARALLEL_OK runs=1741 assertions=12686 failures=0 errors=0 skips=5 wall=34.1s` +
    `COVERAGE_OK runs=1741 enum=1741` (CACHE_MISS, judge-fresh), def counts 71/9, exactly
    the two named defs (core-scope's count asserts + the suite green).
  - **OQ-2 ACCEPT** — s7 convergence shape ratified: same-run oracle equality is the
    primary assert, the literal 1 frozen (my run: `S7_WIRE_OK tart=1 oracle=1
    converged=1`); the re-measure-never-weaken clause stands.
  - **OQ-3 ACCEPT** — blast radius ratified: zero pins re-seated (suite 1741/0F/0E at
    judge-fresh cache; Pin 6/Pin 8 key-presence asserts green inside it); only the
    loop.rb comment re-points; `compaction.rb` byte-held by core-scope's frozen
    neighbor table (my run `CORE_SCOPE_OK … neighbors=12`).
  - **OQ-4 ACCEPT** — the §5 net arithmetic (7 at I113 → 4 after I115 → 2 after this
    entry → 0 after ENTRY 4) ratified over the plan letter's "7 → 5" (same two closures
    under the older count).

- **Acceptance Criteria integrity** — `architect verify print-summary-semantics`: (a)
  frozen sections untouched PASS, (b) no builder commits PASS, (c) scratch report
  exists PASS, (d) in-bounds FAIL = the known tolerated class, re-proven by me at the
  lane worktree: the 7th porcelain entry is the UNTRACKED `t116cache/` scratch dir (the
  standing "t-caches exempt" convention, `^\?\? t[0-9]` prefix-stripped in the
  core-scope gate since I109); the six TRACKED paths match the frozen touch set exactly
  (`M CHANGELOG.md`, `M lib/tart/agent/chat.rb`, `M lib/tart/agent/loop.rb`,
  `M lib/tart/print.rb`, `M test/agent_loop_test.rb`, `M test/print_test.rb`).
  `git diff a1cda992… HEAD -- architecture/I116-…` is append-only (Builder Report
  section; zero hunks touch Grounds/Specification/AC). `git -C wt log af3b04a..` is
  EMPTY (lanes commit nothing). Scope ruled: (d)'s FAIL is the scratch-cache exemption
  class, NOT a fence breach.

- **Mechanical cold-run record (judge's own runs, never builder faith):**
  `architect gate print-summary-semantics core` at the lane worktree: oracle-pins
  PASS (`ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable
  promoted=faac58588@1.6.0 local_only=1`); suite-par PASS on the builder's cache and
  **re-proven judge-fresh** (`T116_CACHE` swap → CACHE_MISS → 1741/0F/0E/5S wall
  34.1s); core-scope PASS (71/9 defs, 12 neighbors byte-held, outside repos clean);
  print-truncate PASS (exit 1, stdout text held, stderr the exact v1.6.0 literal);
  sum-cap PASS (`caps=[1, 1]`); s7-wire PASS (`S7CAP tart=1 oracle=1 converged=1` —
  the I113 census's one new wire class closed on the tart side); wire-golden lane-seat
  FAIL = the recorded I105-F9 `<cwd>` class (my own seat-swap re-prove: lane body
  `5e374014…`, ONE occurrence of the lane seat path, path-only swap →
  `d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b` EXACT; TOOLS
  `af3bf2d7…` held; params `d4cc39c6…` EXACT and session goldens `SESSION_GOLDEN_OK`
  re-proven by me at the delivered arm — the gate body exits at BODY before those
  legs, so I ran them directly); battery-sweep lane-seat FAIL solely s16 (the
  seat-path-length class — the 100+-char lane path wraps the 120-col pane), canonical
  re-prove by me at `repos/tart @ af3b04a`: `rig ec=0 rig_failure=nil candidates=[]`;
  all other 12 legs green in my own run, s7 `candidates=[]` inside it.

- **Oracle literal verification (against the dist sources, not the arch prose):**
  v1.6.0 `print-mode.ts:150-168` read directly — error/aborted :154-156 (stderr + 1),
  text :158-161, `if (assistantMsg.stopReason === "length") { console.error("Response
  was truncated: the model reached its output token limit."); exitCode = 1; }` :163-166
  AFTER the text loop — the delivered `print.rb` matches exactly (warn-after-text;
  `error_exit` precedence above `truncated_exit`). `compaction.ts`
  `createSummarizationOptions` sets NO maxTokens (options = signal/apiKey/headers/env/
  sessionId + reasoning branch only) and `_reserveTokens` carries the "Unused … summaries
  use the model's output limit (#9512)" comment at :647/:699 — the delivered
  `loop.rb`/`chat.rb` match: `summarization_max_tokens` removed with ZERO code residue
  (judge grep across lib/test/bin: no hits), `summary_chat`'s kwarg optional, the call
  site passes no cap, `with_max_output_tokens` survives, the TRIGGER arithmetic
  untouched (`threshold_exceeded?`/`Compaction.prepare`/`Settings` outside the diff;
  `compaction.rb` sha-held).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | print-truncate GREEN (judge run): exit 1, stdout `"partial answer\n"` before the warn, stderr the exact v1.6.0 literal — verified against print-mode.ts:163-166; error/aborted precedence byte-held in the diff and pinned by the existing print defs (9/9 green) | §8 | PASS |
| AC2 | sum-cap GREEN (judge run): `caps=[1, 1]` reserve-independent; `summarization_max_tokens` gone, zero residue; `summary_chat` kwarg optional; trigger arithmetic byte-held (compaction.rb neighbor sha + suite trigger pins) | §8 | PASS |
| AC3 | s7-wire GREEN (judge run): `S7CAP tart=1 oracle=1 converged=1` — same-run oracle equality + frozen literal 1; census wire class closed | §8 | PASS |
| AC4 | wire-golden: lane-seat red SOLELY the I105-F9 `<cwd>` pointer (judge seat-swap: 1 occurrence, `d7bb1b19…` EXACT); TOOLS/params/session EXACT at the delivered arm (judge-run) | §8 | PASS |
| AC5 | suite-par GREEN judge-fresh: 1741/0F/0E/5S wall 34.1s, `COVERAGE_OK runs=1741 enum=1741`; exactly the two named defs (71/9 counts) | §8 | PASS |
| AC6 | battery-sweep: 12/13 legs green in the judge's own lane-seat run incl. s7 `candidates=[]` and s9 ×3; s16 lane-seat red = the seat-path-length class, canonical re-prove by the judge `ec=0 candidates=[]`; s5 the recorded wrap pair only | §8 | PASS |
| AC7 | oracle-pins GREEN (judge run): retired dist byte-stable, promoted v1.6.0 local-only, I67 main freeze held | §8 | PASS |
| AC8 | core-scope GREEN (judge run): 6-path fence exact (6 tracked porcelain paths, `t116cache/` the exempt scratch), 71/9 def counts, 12 neighbors byte-held, outside repos clean, no gem/lock movement | §8 | PASS |

- **Iteration** — **CONTINUE**. The decisive reason: the diff against the Specification's
  intent is faithful at byte granularity — both semantics ports match the v1.6.0 oracle
  sources I read directly (the warn-after-text order, the exact stderr literal, the
  no-cap summarize shape), the two declared pins land exactly (membership 1739→1741
  judge-fresh), the s7 wire class converges (`1 == 1`) with zero gem changes, and every
  red in the battery is a pre-recorded seat class independently re-proven clean at the
  canonical shape by this judge.
