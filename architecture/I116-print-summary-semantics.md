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
`architect rehearse print-summary-semantics` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze print-summary-semantics` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse print-summary-semantics` — before the freeze, while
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
subsection per lane. A copy is written to build/I116-print-summary-semantics-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section print-summary-semantics prompt --append --lane <lane> --from build/I116-print-summary-semantics-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I116-print-summary-semantics-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence print-summary-semantics --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section print-summary-semantics verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify print-summary-semantics`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
