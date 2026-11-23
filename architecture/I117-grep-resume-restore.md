# I117: grep-resume-restore

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## §0 Entry, base, rulings (all measured cold this session)

ENTRY 4 — the FINAL entry — of the ratified REPIN program
(`notes/plan-20261123T030434Z-pi-1.6-repin.md`, ordinal 117, iteration
`grep-resume-restore`): the LAST two STANDALONE re-triage rows — **#9276** grep
context from ripgrep's own events and **#10785** resume tool-restore (the plan's
largest single item) — close the eleven-item mapped-surface ledger (7 → 0
standalone) and, on this entry's verdict, CLOSE the pi-1.6-repin plan. ONE lane
`core`, repo tart. This spec is a RESUME: the prior session died on a provider
credit limit after writing the scaffold only (commit `695be1a`); no sections, no
rehearsal existed. The dead session's uncommitted probe scratch (the #9276 grep
event rewrite in `build/t117probe`) was found, reviewed line-by-line, ADOPTED
with fixes (the decode arm, this session's #10785 machinery, the pins), and
carried to the delivered-arm verification below — the scratch was sound, and the
facts below were all re-measured this session.

**Base state (measured):** tart standing branch `project/ratatui-event-fd-seam` @
**`438fa57`** (I116 integrated; suite **1741 / 0F / 0E / 5S** wall 35.6 s at this
seat, measured cold this session). fast-llm main @ `b21632d`, gem **0.10.0**
published + tart-locked (FENCED OUT — no gem changes, no lock movement). PRs
jetpks/RatatuiRuby#1 (fork) + jetpks/tart#31 open, owner-reviewing. The standing
parity oracle is **v1.6.0** (`build/pi-oracle-v1.6.0/`, branch `oracle-v1.6.0` =
tag `faac58588`, local-only); the wire-golden BODY literal is the standing
PATH-NORMALIZED **`d7bb1b19…`** with the `<ORACLE_PKG>` digester + the
canonical-seat law. BRIEF §8 is the exact-parity program this entry serves.

## §1 The measured basis (never re-litigated — the drift report is the grounds of record)

`build/I113-pi-1.6-repin-feasibility-core/drift-report.md` — the #9276 and #10785
re-triage rows, re-verified at the v1.6.0 worktree this session (the
v1.1.0→v1.6.0 `grep.ts` diff was read in full — the authoritative scope):

- **#9276 (fixed in pi 1.5.1).** v1.6.0 `core/tools/grep.ts:168` — "rg emits the
  surrounding lines as `context` events, so no matched file is ever read here
  (#9276)"; `:172-186` pushLine (terminator-strip sanitize, per-line truncation,
  match `path:N: t` / context `path-N- t`, and the byte-cap store gate `:231` —
  "keep counting but stop storing"); `:185-190` the proven-limit window
  (`limitHit`, `trailingContextEnd`, the trailing-context window kept, and ONLY
  another match proves the cut — the notice waits for that proof);
  `decodeRgText` `:70-76` (rg's JSON text fields carry UTF-8 as `text`, non-UTF-8
  base64 in `bytes` — the no-reads law needs the bytes arm or a binary match
  renders empty). tart-today `tools/grep.rb:312-336`: `format_block`/`file_lines`
  READ matched files (`File.read`) for context lines — the PRE-FIX shape, the
  OOM-on-large-files exposure carried from the report. NOT in the fix's scope
  (named non-rows, census-priced zero; recorded as deviations): `--no-config`,
  the glob leading-`./` strip + the new glob description, #11807's
  cwd-inside-searchPath spawn, the `Math.floor` clamps.
- **#10785 (fixed in pi 1.3.0).** v1.6.0 `core/agent-session.ts:284-293`
  (`usesDefaultTools` / `defaultToolModifiers` — a resumed session replaces the
  default tools with the loadout its transcript records, modifiers applied) +
  `:562` (`if (this._usesDefaultTools) this._restoreToolsFromTranscript(...)` —
  the restore fires at session construction) + `:1907-1948`
  (`_restoreToolsFromTranscript`: replay the branch's system messages'
  `toolsAdded`/`toolsRemoved` deltas in order, apply the `--tools` modifiers,
  "No recorded loadout: keep the current tools", "Unknown and hidden tool names
  are ignored", `_setActiveTools` → `_rebuildSystemPrompt`) + `:1600-1640`
  (`setActiveToolsByName`/`_setActiveTools`). The recording law: pi-ai
  `agent/src/agent-loop.ts` `declareToolChanges` — before each request the
  difference between the committed transcript's declared tools and the
  executable set becomes `toolsAdded`/`toolsRemoved` on a system message;
  pi-ai `utils/transcript.ts:58-66` `getCurrentTools` is the replay law
  (toolsRemoved deletes first, toolsAdded sets, insertion-ordered). The flag
  shapes: `sdk.ts:280-291` + `settings-manager.ts:88-118` (tart already carries
  `isToolModifier`/`apply_tool_modifiers` from the defaultTools port;
  `getToolListError`'s literals are pi's: "tool names cannot be mixed with
  +name or -name entries", "+name and -name entries take exact tool names,
  not patterns: X"). The changelog letter: "Resume now restores the session's
  active tools, with `--tools +name`/`-name` entries applied to them, unless
  `--tools` with tool names … selects tools explicitly". tart-today: `--tools`
  is print-mode-only (`bin/tart:213-215` "print mode only: the exact tool
  allowlist" + the abort at `:245-246`); NO interactive restore exists; the
  session format records NO system entries.

## §2 The fresh cold measurements (this session, every leg recorded)

- **The standing guards at base `438fa57` (canonical seat, cold):**
  `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0
  local_only=1`; `WIRE_GOLDEN_OK body+tools+params+session=exact` — the FULL
  gate, all four legs (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`,
  `SESSION_GOLDEN_OK`); `BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent
  s5=recorded-wrap-pair-only` (13/13 legs ok).
- **The delivered-arm probe** (`build/t117probe` @ scratch branch `probe/t117`,
  commit `cd7379b` = `438fa57` + this entry's full delivery): the full suite
  **1754 / 0F / 0E / 5S** wall 39.5–41.8 s (the declared growth, §5/OQ-1);
  `grep-context` GREEN (events, zero matched-file reads under a raising
  `File.read` stub, the standing fixture's block bytes byte-identical, the
  merged-overlap shape, the pi proof law, the hostile 24MiB probe bounded);
  `resume-restore` GREEN — **four LIVE interactive boots** of the real
  `bin/tart` in tmux over the suite's MockLLMServer, one staged HOME + sandbox:
  wire tools `[read,bash]` (explicit `--tools read,bash`) → `[read,bash,find]`
  (`--resume +find`) → `[read,find]` (`--resume -bash`) → `[read,find]` (bare
  `--resume`), every session file's replayed loadout converged to the same;
  `loadout-record` GREEN (the entry shape, the replay law, the fork delta
  convergence, the non-conversation persist gate, the wire skip); `core-scope`
  GREEN at the probe tree; wire-golden at the probe seat: TOOLS `af3bf2d7…`
  exact, params `d4cc39c6…` exact, `SESSION_GOLDEN_OK` exact, BODY red SOLELY on
  the I105-F9 `<cwd>` seat pointer (one occurrence; swapping
  `build/t117probe` → `repos/tart` yields **`d7bb1b19…` EXACT** — the recorded
  I114/I115/I116 adjudication class, re-proven at this entry's delivered shape);
  the battery at the probe seat: 12/13 legs ok + s16 the recorded
  seat-path-length red (the probe seat's out dir is 5 chars longer than the
  canonical — the I115 measured geometry), **re-proven CLEAN at a
  canonical-length seat** (a second worktree at `build/wt17`, same 10-char
  prefix depth as `repos/tart`: s16 `ec=0 candidates=[]`) — zero screen
  movement, zero arm attribution.
- **Two real defects found + fixed by the delivered-arm pre-verification (the
  I115 discipline working):** (a) `session_tools_for`'s rebuild arm returned an
  Array where the Loop expects a name=>tool Hash (`NoMethodError .values` at the
  first live boot) — fixed with an each_with_object Hash in effective order;
  (b) `resolve_session_tool_names`'s `recorded || default_tools` — an EMPTY
  recorded loadout (`[]`) is TRUTHY in Ruby, so a fresh boot's default loadout
  zeroed (the wire carried NO tools key; the prompt rendered `(none)`) — caught
  by a live default-boot probe, fixed with the emptiness guard, pinned (the
  `recorded: []` arm; the 0-vs-nil cap cousin, I116's digest).
- **A pre-existing base defect discovered + cured (the I105 silently-dead-tests
  class, SECOND instance, judge-visible):** `test/session_test.rb`'s `private`
  barrier sat ABOVE the I47 custom_message pins — minitest runs only PUBLIC
  test methods, so `test_append_custom_message_writes_the_pi_entry_shape_on_the_leaf_chain`,
  `test_a_custom_message_never_opens_the_session_file`, and
  `test_custom_message_replays_as_a_user_role_context_message` had been
  **silently dead since I47** (35 defs on disk, 32 running). They were also
  UNRUNNABLE as authored (OpenStruct left Ruby 4.0's default gems) and one
  assertion was latently mis-shaped (never executed). Cured in-lane: the
  barrier moved below every test_ def, the three pins rewritten onto a
  `FakeMsg` Struct (the session-golden probe's shape), the one assertion
  re-seated to the correct shape — all three now run and pass.
- **Blast radius (measured, full suite at the probe):** ONE existing pin
  re-seats — `test_null_and_missing_content_tolerated_on_load`
  (`test/session_test.rb:107`): its system-message arm now projects to NOTHING
  (pi's resolveTranscript law — system entries are prompt state, never seeded
  onto the wire), the user/assistant tolerance arms byte-held. Every other
  pin family is byte-held green: `grep_deadline_test` 8/8 (the I102/I106
  process shape untouched), the print/e2e legs (print mode is fenced — its
  `--tools` argv children unchanged, `tools_test` 24→28 all green),
  `agent_loop_test`/`print_test` (the I116 pins, frozen neighbors).

## §3 NOT work (the plan's closed list — do not re-add) + GATED + the fence

- **NOT work:** the 4 already-ported rows (#10868, #11058, #12066, #12062); the
  s5-wrap environmental pair; tart's wire/session goldens (byte-held — they pin
  tart's bytes); session format inventory (the system entry is ADDITIVE, read
  side unchanged); validation shapes; pi-extensions; the deviations ledger
  (I70/I62/I96, the OSC-8 overlay, the I112 seven). **GATED (owner ruling,
  recorded, never built):** LaTeX rendering. **Backlog residue (owner-priced,
  measured-zero):** the CJK bare-URL stop, image dimension sniffing, the I112
  D-0.1 height-cap gap.
- **FENCED OUT of this entry:** the GEM (fast-llm 0.10.0 — no gem changes, no
  lock movement); **print mode END TO END** — `lib/tart/print.rb`, the
  `-p` seam, and the print boot's `--tools` letter (parse_tools_flag's
  exact-allowlist semantics byte-held for its existing callers); print boots
  record NO loadout and print `--resume` does NOT restore (pi's print mode
  restores — recorded as the declared boundary, a sanctioned deviation
  reopened on owner pain); grep's `DESCRIPTION`/`PARAMETERS_SCHEMA` (the TOOLS
  digest `af3bf2d7…` byte-held); `lib/tart/tools/registry.rb` (the restore
  slices OUTSIDE it, in the launcher); `lib/tart/agent/system_prompt.rb` (the
  rebuild rides its existing `selected_tools:` seam); the compaction trigger
  arithmetic (the I116 fence stands); the rig + every scenario; the frozen
  wire/session golden literals. **Named non-ported v1.6.0 grep.ts rows** (each
  a recorded deviation, census-priced zero): `--no-config`, the glob
  leading-`./` strip + the new glob description, #11807's cwd spawn shape, the
  `Math.floor` clamps; pi's `*`-pattern allowlist matching in plain `--tools`
  lists (tart's plain names stay exact — the existing print letter); pi's
  pending-registration arm for recorded-but-unregistered tools (tart's MCP
  registers at boot; a gone server's tools drop — pi's ignored-names law).

## §4 Standing process laws (binding; the I113–I116 digests carry the full lists)

Builders are TART SUBAGENTS; the HERDR_* gate scrub + BOTH rail kill switches
(`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) on every rig-bearing gate body +
manual rig run; D4 (ambient detection never shapes a test — the probes stage
their own env via `env -i`; the truncation/restore paths ride injected streams
and staged fixtures); D3; parallel-only (the suite, never serial, never `-W0`);
no wall-clock asserts (the 150 s suite budget + the probes' bounded
settle/request waits are harness budgets, never asserts); lanes fence INSIDE
`## Specification`; gates pre-verified cold at BOTH arms this session
(declared-RED only for the genuinely new deliverables, each with a clean
discriminating FAIL line quoted in the rehearsal declaration); every gate
carries an explicit `cwd:`; SHORT rig out dirs (`tmp/t117-<short>`); /bin/sh
gate authorship (heredoc terminators at the cmd body's base column — the
CLI de-indents the fence like the yaml it is); assertion counts never pinned;
membership is pinned with DECLARED growth (want = 1741 base + exactly the 10
named defs + the 3 named resurrected defs); the sha tables are generated
MECHANICALLY at the base commit (the I108 F-2 hand-typed-sha hazard struck
THIS session during gate authoring — one dropped hex digit, caught by the
probe-arm run and regenerated from `git show 438fa57:<path>`); nothing pushed
anywhere (the owner lands PRs #1/#31); the version-pin shape stands (gem 0.10.0
locked — no bump this entry).

## §5 The mapped-surface tally — the ledger CLOSES (honest arithmetic, PHASE 0-visible)

7 STANDALONE-UNDER-STAY at I113 → I115 closed 3 (the gem lane: #10741, #10995,
#11843) → I116 closed 2 (#10799, #9512) → **THIS entry closes the last 2
(#10785, #9276) → 0 standalone**. The eleven-item ledger RETIRES: 4
ALREADY-PORTED (free) + 7 closed by work = 11 of 11. On this entry's verdict
the pi-1.6-repin plan CLOSES (its own ENTRY-4 letter: the final entry — the
judge's CONTINUE is the closure condition; a KILL reopens it).

## §6 Open questions for the judge (frozen with the spec)

1. **OQ-1:** ratify the DECLARED membership growth — want **1754** = base 1741
   + exactly the 10 named new defs (4 in `test/tools_test.rb`, 4 in
   `test/session_test.rb`, 2 in `test/settings_test.rb`) + the 3 named
   RESURRECTED defs (the I47 custom_message pins). Any other membership move
   fails the gate.
2. **OQ-2:** ratify the resurrection (Grounds §2): the moved `private` barrier,
   the OpenStruct→Struct rewrite, and the one re-seated assertion — the I105
   silently-dead-tests class, second instance, cured in-lane with the defect
   recorded.
3. **OQ-3:** ratify the session-format addition as pi's recorded shape (the
   system-message `toolsAdded`/`toolsRemoved` tool-delta entry, non-conversation
   -bearing, fork-copied verbatim) + the context projection's system skip (pi's
   resolveTranscript law — the record is the restore's bookkeeping, never
   conversation; zero new wire surface).
4. **OQ-4:** ratify the print-mode fence (Grounds §3): print mode byte-held end
   to end — no recording, no restore (pi's print restores; the sanctioned
   deviation), the flag's existing callers unchanged; the one IMPROVEMENT
   inside the fence: a mixed plain/modifier `--tools` list now aborts cleanly
   with pi's literal where it previously crashed with a backtrace (print mode
   never accepted such lists — no existing caller moves).
5. **OQ-5:** ratify the plan-CLOSURE arithmetic (§5) — the eleven-item ledger
   RETIRED and the pi-1.6-repin plan CLOSED on this entry's verdict.

## Specification

- **Objective.** Land the ENTRY-4 ports of the ratified REPIN (BRIEF §8 — the
  exact-parity program) and CLOSE the mapped-surface ledger: **#9276** — grep
  context from rg's own `context` events: `--context N` rides the rg invocation
  when context > 0, match AND context events are consumed, NO matched file is
  ever read for context (`format_block`/`file_lines` DELETED — the
  OOM-on-large-files exposure dead, pinned with a raising `File.read` stub and
  a hostile 24MiB probe), rows past the 50KB byte cap counted but never stored,
  and the match-limit notice waits for proof of one more match (the
  trailing-context window shown, the proof match suppressed) — pi v1.6.0
  `grep.ts:168` + `:172-190` + `:231` + `decodeRgText :70-76`, output bytes
  byte-identical for the standing fixtures. **#10785** — resume tool-restore:
  interactive sessions record their effective tool loadout as pi's
  system-message tool-delta entry (`toolsAdded`/`toolsRemoved` declarations,
  the DELTA vs the replayed state, non-conversation-bearing); a resumed session
  RESTORES exactly the loadout its file replays to, with `--tools +name/-name`
  composed on top (both directions), an explicit plain-name `--tools` list
  selecting exactly (restore skipped), and no recorded loadout keeping the
  current tools — pi `agent-session.ts:284-293/:562/:1907-1948`,
  `transcript.ts:58-66`, `agent-loop.ts` declareToolChanges; the restored
  loadout drives BOTH the wire declarations and the `<tools>` prompt section
  (pi `_setActiveTools` rebuilds the system prompt). The restored names'
  order is the wire order; names the current boot cannot build are ignored
  (pi's ignored-names law). Both pinned deterministically (no wall-clock).
  The mapped-surface tally closes 2 → 0 standalone — the eleven-item ledger
  RETIRED; the plan closes on the verdict (Grounds §5). The gem is FENCED OUT
  (0.10.0 stands); print mode is FENCED end to end (Grounds §3); LaTeX GATED,
  never a build item.

- **Base state (Grounds §0/§1).** tart `438fa57` on `project/ratatui-event-fd-seam`
  (I116 integrated; suite 1741/0F/0E/5S measured cold this session; PR
  jetpks/tart#31 open). fast-llm main `b21632d`, gem 0.10.0 published + locked
  (no lock movement this entry). The standing oracle is the promoted v1.6.0
  worktree; the wire-golden gate carries the PATH-NORMALIZED digester +
  `d7bb1b19…` unchanged (the I115 standing law). The delivered arm was
  PRE-VERIFIED at a probe worktree this session (Grounds §2) — every frozen
  literal below is MEASURED, not derived.

### Lane `core` contract (repo tart, base 438fa57)

1. **#9276 — the grep event rewrite.** `lib/tart/tools/grep.rb`: `run_rg` gains
   `--context <n>` (only when context > 0) and consumes `match` AND `context`
   events in pi's shape — `push_line` (format_path, terminator-strip sanitize
   `sub(/\r?\n?\z/, "")` — a lone CR inside a line is content, `truncate_line`,
   match `path:N: text` / context `path-N- text`, the store gate
   `output_bytes - 1 <= Truncate::DEFAULT_MAX_BYTES` with every row COUNTED:
   `output_bytes += line.bytesize + 1`, `output_line_count += 1`), the
   proven-limit window (`match_count`, `limit_hit` at the last allowed match,
   `trailing_context_end = line_number + context_value`, the in-window context
   kept, a match inside the window shown AS context, `match_limit_reached` only
   on proof by one more match, TERM the group on proof, `killed_for_limit` →
   exit tolerated), and `decode_rg_text` (rg's `text`, else base64 `bytes`
   force-UTF-8-scrubbed, else `""` — the no-reads law's arm for non-UTF-8
   matches). `format_block` + `file_lines` are DELETED (no matched-file reads —
   the "(unable to read file)" arm dies with them); `format_output` returns
   "No matches found" on `match_count.zero?`, applies `truncate_head` with the
   COUNTED totals overriding (`total_lines`/`total_bytes` — byte-held for
   existing pins: with the store gate the override reproduces today's
   content-based values exactly), and the three notices keep their standing
   literals. `DESCRIPTION`/`PARAMETERS_SCHEMA` untouched (the TOOLS digest
   byte-held). Re-point the file's citations at the v1.6.0 sources (grep.ts
   :168/:172-190/:231, pi #9276). The deadline/escalation machinery
   (`TOOL_TIMEOUT_S`, the pgroup, the teaching refusal) is untouched —
   `grep_deadline_test` byte-held green.
2. **#10785 — the session record.** `lib/tart/agent/session.rb`:
   `Session.tool_loadout_entry(added:, removed:, id:, parent_id:, timestamp:)`
   — a `message_entry` whose body is `{role: "system", content: ""}` +
   `toolsAdded`/`toolsRemoved` (full tool DECLARATIONS `{name:, description:,
   parameters:}`; pi's empty-list-omitted shape); `Session.recorded_tool_decls`
   / `recorded_tools` — the replay law (per system message, toolsRemoved
   deletes then toolsAdded sets, insertion-ordered, entry order; tolerance:
   non-Hash/foreign-shaped deltas skipped); `entry_to_context_message` SKIPS
   role "system" (prompt state, never seeded onto the wire — no new wire
   surface; the loadout record is the restore's bookkeeping, never
   conversation); `Recorder#append_tool_loadout(added:, removed:)` —
   leaf-chained, NON-conversation-bearing (rides the first
   conversation-bearing flush; the persist gate shared with the custom-message
   arm).
3. **#10785 — the selection law.** `lib/tart/settings.rb` (beside the existing
   modifier law — pi's settings-manager home): `parse_tool_selection(value)` —
   nil/empty → nil; a list of ONLY `+name`/`-name` → `{modifiers: [...]}`
   (pi's exact-name law: a modifier containing `*` raises "+name and -name
   entries take exact tool names, not patterns: <entry>"); otherwise
   `{explicit: [...]}`; plain+modifier mixing raises "tool names cannot be
   mixed with +name or -name entries" (pi's `getToolListError` literals);
   `resolve_session_tool_names(cli_tools:, default_tools:, recorded: nil)` —
   the base is `recorded` unless nil OR EMPTY (an empty Array is TRUTHY in
   Ruby — the guard tests emptiness, never truthiness; the measured zeroing
   defect, Grounds §2); explicit → the list exactly; modifiers →
   `apply_tool_modifiers(base, modifiers)`; absent → base.
4. **#10785 — the launcher wiring.** `bin/tart`: `--tools` becomes legal in
   BOTH modes (the print-only abort list drops it; the help text updated; the
   usage row describes the three shapes); the flag validates at boot with a
   clean abort (pi's literal + "(see --help).") — print mode's
   `parse_tools_flag` letter byte-held for existing callers. In
   `interactive()`: parse the CLI shape + the boot default names ONCE; in
   `start_session` (startup/new/resume all route here): compute
   `recorded_decls` from the resume target (empty for fresh sessions),
   `effective_tool_names` via the resolution law, `session_tools` via
   `session_tools_for` (the FAST path returns the boot-built loadout when
   `effective == boot_tools.keys` — byte-identical default sessions; else the
   built-in UNION of default+effective instantiates through the existing
   `build_tools`/Registry merge and the slice is an effective-ORDER Hash —
   unknown names dropped, pi's ignored-names law; the result is ALWAYS a
   name=>tool Hash), `session_prompt` (reused when the effective names equal
   the defaults — byte-identical; else rebuilt via the existing
   `system_prompt(selected_tools:)` seam), and the DELTA record (added =
   effective − replayed as declarations from the built instances, removed =
   replayed − effective from the recorded declarations; appended ONCE per
   session start; nothing recorded when the replay already matches).
   `build_tools`/`system_prompt` gain the `selected:`/`selected_tools:`
   overrides (nil = today's resolution).
5. **The ten declared pins (EXACTLY these new defs — the membership gate
   freezes 1741 + 10 + 3 = 1754).** In `test/tools_test.rb`:
   `test_grep_context_from_rg_events_never_reads_matched_files` (a raising
   `File.read` stub + the standing fixture's exact block bytes),
   `test_grep_overlapping_match_context_emitted_once` (the merged event block,
   byte-exact), `test_grep_limit_notice_waits_for_proof_of_one_more_match`
   (exactly-limit → no notice; the proof shape byte-exact),
   `test_grep_hostile_large_file_context_search_is_bounded` (3×8MiB lines,
   stub-verified, exact 3-line block, the standing truncation notice, no
   limit/cap notices). In `test/session_test.rb`:
   `test_append_tool_loadout_writes_the_pi_system_entry_shape` (the entry
   bytes, the persist gate, the replay readback),
   `test_tool_loadout_delta_replays_to_the_effective_loadout` (fork + delta
   convergence),
   `test_context_projection_skips_system_tool_entries` (the wire skip),
   `test_restore_slices_the_loadout_in_recorded_order_ignoring_unknown_names`
   (the Registry slice law). In `test/settings_test.rb`:
   `test_parse_tool_selection_validates_pi_shapes` (pi's literals, byte-exact),
   `test_resolve_session_tool_names_restores_and_composes_modifiers` (both
   directions, explicit, no-record, and the `recorded: []` emptiness arm).
6. **The resurrection (the ONE structural cure + the ONE re-seat).** In
   `test/session_test.rb`: move the `private` barrier below every `test_` def
   (only the helpers stay private — the three I47 custom_message pins run
   again), rewrite their OpenStruct message objects onto a `FakeMsg` Struct
   (the session-golden probe's shape — OpenStruct left Ruby 4.0's default
   gems; the pins were authored on it), and re-seat
   `test_custom_message_replays_as_a_user_role_context_message`'s latent
   assertion to the correct shape. Re-seat
   `test_null_and_missing_content_tolerated_on_load`'s system arm (roles
   `[:user, :assistant]`, the tolerance asserts byte-held on the remaining
   arms — pi's resolveTranscript law; Grounds §2).
7. **CHANGELOG.** One Unreleased entry documenting both visible semantics
   (grep context from rg's events, no matched-file reads, the proof law;
   resume restores the recorded tool loadout, `--tools ±name` composes on top,
   the explicit list selects exactly; print mode unchanged), citing the v1.6.0
   sources.
8. **Verification (the lane's own report).** The full battery at the delivered
   arm: the suite (1754/0F/0E/5S — the declared growth), `grep-context` +
   `resume-restore` + `loadout-record` GREEN, the wire-golden gates (the
   PATH-NORMALIZED `d7bb1b19…` at the canonical seat; at the lane seat the
   known I105-F9 `<cwd>` pointer red is the recorded adjudication class — one
   occurrence, seat-swap-proven), and the full 11-scenario battery sweep
   (zero screen movement; s9 ×3 cold; the s5 recorded wrap pair tolerated;
   a lane-seat s16 red is the recorded seat-path-length class — re-prove at
   canonical length, never adjudicate it as an arm failure without the seat
   check). Record every leg's exact summary line + exit codes.

### Output format

The lane writes `build/I117-grep-resume-restore-core/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements
(grounds/spec/AC lines quoted verbatim + the objection), then RAW EVIDENCE
ONLY: the grep probes' transcripts (the stub-verified block bytes, the hostile
probe's line count), the restore probe's four-boot wire-tools sequence +
recorded-loadout readback, the loadout-record probe's sentinel, the
suite/battery legs' exact summary lines, and every command's exit code.

### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT —
  the socket is load-bearing for every signed commit (the I115 lesson; a
  commit without it HANGS).
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`
  + `U=$(env | grep '^TART_' | cut -d= -f1 |
  grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par` (~40 s at this seat; the 150 s gate budget
  holds). Cache dir `t117cache/` (era-swapped — the t116 cache is stale for
  this iteration).
- The rig-bearing caps prefix (every battery/wire/restore leg): the fork
  override preamble FIRST; then the HERDR_*/detection scrubs + `env $H $V -u
  BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after
  each leg; SHORT out dirs only (`tmp/t117-<short>` — the pane-cut path-length
  hazard; a lane-seat s16 red is the recorded seat-path class).
- The restore probe boots the REAL `bin/tart` in tmux with a staged
  `env -i` pane env (HOME, PATH, TERM, COLORTERM, TART_IDENTITY=pi +
  PI_MODEL/PI_PROVIDER/PI_API_KEY/PI_API_BASE/PI_CONTEXT_WINDOW/PI_SUBAGENTS,
  TART_MCP_CONFIG to an absent path) against the suite's MockLLMServer
  (`-Itest`); the settle is the rig's quiet window (3 identical non-blank
  captures), the typed line is VERIFIED in the pane before Enter (the I83
  input-arming race), the request wait polls `request_count` (the
  NON-draining peek — `captured_requests` DRAINS the queue), and the teardown
  is the pid-tree KILL discipline.
- The v1.6.0 sources read at
  `build/pi-oracle-v1.6.0/packages/coding-agent/src/` — `core/tools/grep.ts`,
  `core/agent-session.ts`, and `packages/ai/src/utils/transcript.ts`,
  `packages/agent/src/agent-loop.ts`, `packages/coding-agent/src/core/sdk.ts`,
  `core/settings-manager.ts` (NEVER edit the worktree).

### Boundaries

- **May-touch — lane `core`** (8 paths, the frozen ```lanes fence is the
  contract): `lib/tart/tools/grep.rb`, `lib/tart/agent/session.rb`,
  `lib/tart/settings.rb`, `bin/tart`, `test/tools_test.rb`,
  `test/session_test.rb`, `test/settings_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** `lib/tart/print.rb` (print mode fenced end to end); the
  GEM and its lock (fast-llm 0.10.0 stands — `Gemfile`/`Gemfile.lock` move in
  NO lane this entry); `lib/tart/tools/registry.rb` (the restore slices in
  the launcher; Registry.build's contract unchanged); grep's
  `DESCRIPTION`/`PARAMETERS_SCHEMA` (the TOOLS digest `af3bf2d7…` byte-held);
  `lib/tart/agent/system_prompt.rb` (the rebuild rides its existing seam);
  `lib/tart/tools/support/truncate.rb` (the store gate reads its constants
  only); the compaction trigger arithmetic (`threshold_exceeded?`, the
  overflow trigger, `Compaction.prepare`, `Compaction::Settings`,
  `lib/tart/compaction.rb`); the rig, every scenario, the frozen gates'
  literals (BODY `d7bb1b19…`/TOOLS `af3bf2d7…`/params `d4cc39c6…`/the session
  goldens); `test/grep_deadline_test.rb`, `test/agent_loop_test.rb`,
  `test/print_test.rb`, `test/e2e_session_test.rb`, `test/compaction_test.rb`,
  `test/support/mock_llm_server.rb`, `lib/tart/version.rb` (the frozen-neighbor
  table, sha-held); every OTHER existing test def (the re-seat class is
  EXACTLY the two named pins); the wire/session golden literals.
- **Out-of-scope:** the gem-side anything; the named non-ported v1.6.0
  grep.ts rows (`--no-config`, the glob ./ strip + description, #11807's cwd
  spawn, the floor clamps — Grounds §3's deviation ledger); pi's `*`-pattern
  allowlist matching; pi's pending-registration arm; the 4 already-ported
  rows; the s5-wrap pair; validation shapes; pi-extensions; the deviations
  ledger; the backlog residue (CJK / sniffing / D-0.1); LaTeX (GATED, never a
  build item). No `git push` anywhere; no `gem push` (the owner's).

## Lane plan

ONE lane, ONE iteration, ONE repo (the plan's own ENTRY-4 letter; the gem and
print mode are fenced out — no cross-repo dependency, no sequencing). The
lane's gates run at the frozen checkout; the declared-RED gates are
`grep-context`, `resume-restore`, `loadout-record`, `suite-par`, `core-scope`
(all five trace to the ten new pins + the resurrection — every one verified
with a clean discriminating FAIL line at base this session);
`oracle-pins`, `wire-golden`, `battery-sweep` are GREEN at base (cold-verified
this session, the rehearsal stamp is the record).

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/tools/grep.rb
    - lib/tart/agent/session.rb
    - lib/tart/settings.rb
    - bin/tart
    - test/tools_test.rb
    - test/session_test.rb
    - test/settings_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Lane `core` at `high` (the standing builder routing: zai/glm-5.3-flash ·
  high; set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).

## Acceptance Criteria

**AC1.** Grep context lands EXACTLY pi v1.6.0 #9276 (`grep.ts:168` + `:172-190`
+ `:231`): context lines come from rg's own `context` events (`--context N`
rides the invocation when context > 0), and ZERO matched files are read for
context — `format_block`/`file_lines` are deleted and the pre-fix
`File.read` OOM-on-large-files exposure is DEAD, pinned by a raising
`File.read` stub over the standing fixture's exact block bytes AND a
hostile-large-file probe (3×8MiB lines: correct 3-line block, bounded output,
no limit/cap notices). The event consumption is pi's: overlapping adjacent
matches emit each line exactly once (the merged block), rows past the 50KB
byte cap are counted but never stored, and the match-limit notice waits for
proof of one more match (exactly-limit matches carry NO notice; the last
allowed match's trailing-context window is shown and the proof match
suppressed). The standing fixtures' output bytes are byte-identical and
grep's `DESCRIPTION`/`PARAMETERS_SCHEMA` are untouched (the TOOLS digest
byte-held); the deadline machinery is untouched. (Gate: `grep-context`.)

**AC2.** Resume tool-restore lands EXACTLY pi v1.6.0 #10785
(`agent-session.ts:284-293/:562/:1907-1948`), proven LIVE: the REAL `bin/tart`
booted interactively in tmux over the suite's MockLLMServer — an
interrupted-with-active-tools session resumed interactively restores exactly
those tools (the resumed request's WIRE tool list equals the recorded
loadout), `--tools +name` and `-name` each compose on top of the restored
loadout (both directions measured: `[read,bash]` → `+find` → `[read,bash,find]`
→ `-bash` → `[read,find]`), a plain-name `--tools` list selects exactly
(restored skipped), and a session that records no loadout keeps the current
tools. Every resumed session's own file replays to exactly its effective
loadout (the delta law converges). At base the interactive `--tools` boot
aborts print-mode-only — the probe's clean FAIL line. (Gate: `resume-restore`.)

**AC3.** The session bookkeeping is pi's recorded shape (`transcript.ts:58-66`
+ `agent-loop.ts` declareToolChanges): the loadout record is a
system-message entry carrying `toolsAdded`/`toolsRemoved` tool declarations
(pi's empty-list-omitted shape, content `""`), non-conversation-bearing (a
loadout record never opens a session file alone; it rides the first
conversation-bearing flush, leaf-chained), fork-copied verbatim with the
parent's entries; the replay law reads names back (toolsRemoved deletes,
toolsAdded sets, entry order); the fork DELTA converges (parent record +
delta replays to exactly the effective loadout); and the context projection
SKIPS system entries — the record never seeds the wire (no new wire surface;
the resume seed crosses the gem seam unchanged for system-free sessions).
(Gate: `loadout-record`.)

**AC4.** tart's wire/session goldens are byte-held at the delivered arm under
the standing PATH-NORMALIZED digester: BODY `d7bb1b19…` (the I115 standing
law — the `<ORACLE_PKG>` normalization), TOOLS `af3bf2d7…`, params
`d4cc39c6…`, and the session goldens unchanged. At a NON-canonical lane seat
the gate's known red is solely the I105-F9 `<cwd>` seat pointer (one
occurrence; seat-swap re-proves the literal — measured at the delivered
probe this session) — the recorded I114/I115/I116 adjudication class,
judge-side; at the canonical seat the gate is GREEN (measured at base this
session, all four legs). (Gate: `wire-golden`.)

**AC5.** The suite is green with DECLARED growth: `PARALLEL_OK runs=1754
failures=0 errors=0 skips=5` — base 1741 plus EXACTLY the 10 named new defs
(4 `test/tools_test.rb`, 4 `test/session_test.rb`, 2 `test/settings_test.rb`)
plus the 3 named RESURRECTED defs (the I47 custom_message pins — the `private`
barrier cure, Grounds §2); any other membership move fails. Parallel-only (no
serial leg, no `-W0`, no retry belt — any red is fatal, itemize-and-defend);
assertion counts never pinned; wall within the 150 s gate budget. Measured at
the delivered probe: 1754/0F/0E/5S, wall 39.5–41.8 s. (Gate: `suite-par`.)

**AC6.** Zero screen movement: the full settled-screen battery (s1–s10 + s16,
s9 ×3 cold, the s5 recorded both-arms wrap pair tolerated, the version-banner
pair absent) is clean at the delivered arm against the standing v1.6.0 oracle
— the census's proof that these changes never render on a settled screen
re-proved end-to-end. Measured at base: 13/13 legs ok; at the delivered probe:
12/13 at the lane seat with s16 the recorded seat-path-length red,
re-proven CLEAN at a canonical-length seat (`ec=0 candidates=[]`) — the seat,
never the arm. (Gate: `battery-sweep`.)

**AC7.** The standing oracle discipline is byte-held: the retired repos/pi
clone (`oracle-v1.1.0` @ `abe508e1b`, dist 1070 files / tree digest
`c486fb88…` / boots 1.1.0) and the promoted worktree (branch `oracle-v1.6.0` =
tag `faac58588`, local-only, boots 1.6.0) never move; retirement ≠ deletion;
repos/pi local main stays at the I67 freeze. (Gate: `oracle-pins`.)

**AC8.** The lane's blast radius is exactly the 8-path fence
(`lib/tart/tools/grep.rb`, `lib/tart/agent/session.rb`, `lib/tart/settings.rb`,
`bin/tart`, `test/tools_test.rb`, `test/session_test.rb`,
`test/settings_test.rb`, `CHANGELOG.md`): every porcelain path inside it, the
def counts move exactly as declared (tools 24 → 28, session 35 → 39, settings
47 → 49), the 15-file frozen-neighbor table (the I116 deliverables, the
finish_reason normalizer, the registry, the `<tools>` prompt source, the
compaction seam, the truncation utilities, the deadline family, the I116 pin
families, the e2e print instrument, the mock server, version.rb — every sha
generated mechanically at `438fa57`) is byte-held at BOTH arms, the re-seat
class is EXACTLY the two named pins, print mode is fenced (print.rb +
the e2e instrument frozen), repos outside tart stay clean, and the gem + its
lock move in NO lane this entry. (Gate: `core-scope`.)

Rehearsal declaration (pre-freeze, all eight gates cold-verified at the base
`438fa57` this session, canonical seat): GREEN at base — `oracle-pins`,
`wire-golden` (the FULL gate: BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params
`d4cc39c6…`, `SESSION_GOLDEN_OK`), `battery-sweep` (13/13 legs ok). Declared-RED
at base (all five trace to the ten new pins + the resurrection, each with a
clean discriminating FAIL line, verified this session) — `grep-context` ("context
block bytes moved: \"cherry.rb:2: (unable to read file)\"" — the stubbed
matched-file read answers with the pre-fix arm), `resume-restore` ("boot b1:
settle timed out; pane tail: " — the interactive `--tools` boot dies on the
print-mode-only abort), `loadout-record` ("undefined method
'append_tool_loadout'" — the probe's own tail quotes it), `suite-par` ("declared
def test_grep_context_from_rg_events_never_reads_matched_files missing from
test/tools_test.rb (the #9276 pin)"), `core-scope` ("tools_test.rb def count is
24 (want 28 = base 24 + the 4 declared #9276 pins)"). The delivered-arm probe
(`build/t117probe` @ scratch branch `probe/t117`) proved the GREEN side before
the freeze: suite 1754/0F/0E/5S wall 39.5–41.8 s; `grep-context` +
`resume-restore` (four live boots) + `loadout-record` + `core-scope` +
`suite-par` GREEN; wire-golden TOOLS/params/session legs exact with the BODY
seat-swap-proven `d7bb1b19…` (Grounds §2); the battery 12/13 at the probe seat
with s16 the recorded seat-path-length red, re-proven clean at a
canonical-length seat. The stamp's analyzer lines are the standing
advisory-noise class (I108–I116 precedent).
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
    TM=$(mktemp -d /tmp/t117tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t117-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t117-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t117-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t117-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t117-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t117sg.XXXXXX)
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
- id: grep-context
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The #9276 property (declared-RED at base — the genuinely new
    # deliverable): context lines come from rg's own `context` events, ZERO
    # matched-file reads (File.read stubbed to raise across the probe — at
    # the delivered arm nothing reads a matched file; at base the stubbed
    # read degrades to the pre-fix "(unable to read file)" arm, the clean
    # FAIL line), the standing fixture's block bytes byte-identical, the
    # merged overlap shape, the pi proof law for the match-limit notice,
    # and the hostile-large-file probe (24MiB, bounded output, no notices).
    # Hermetic (mktmpdir fixtures, the real rg on PATH, no rig, no tmux).
    probe=$(mktemp /tmp/t117gc.XXXXXX)
    cat > "$probe" <<'RUBY'
        # grep-context probe (I117 #9276): the matched-file-read exposure is DEAD —
        # context lines come from rg's own `context` events (pi v1.6.0 grep.ts:168,
        # `--context` rides the invocation), rows past the 50KB byte cap are
        # counted but never stored (pi grep.ts:231), and the match-limit notice
        # waits for proof of one more match (pi grep.ts:185-190). File.read is
        # stubbed to raise across the probe — at the delivered arm NOTHING reads a
        # matched file, so every block byte below comes from the event stream.
        # On pass prints GREP_CONTEXT_OK; otherwise aborts with the FAIL line.

        require "fileutils"
        require "tmpdir"
        require "tart"
        require "minitest/mock"

        fail_probe = ->(msg) { abort "FAIL grep-context: #{msg}" }
        read_stub = ->(*) { raise "matched file read (pi #9276 grep.ts:168 — context must come from rg's events)" }

        Dir.mktmpdir("t117gc-") do |dir|
          FileUtils.mkdir_p(File.join(dir, "sub"))
          File.write(File.join(dir, "sub", "cherry.rb"), "x = 1\ny = 2\n")

          # 1. The standing fixture's context block, byte-identical, from EVENTS.
          File.stub(:read, read_stub) do
            result = Tart::Tools::Grep.new(cwd: dir).execute(pattern: "y = 2", path: "sub", context: 1)
            fail_probe.call("context block bytes moved: #{result.inspect}") unless
              result == "cherry.rb-1- x = 1\ncherry.rb:2: y = 2"
          end

          # 2. Overlapping adjacent matches: rg's MERGED event block emits each
          #    line exactly once (the pre-fix per-match format_block repeated the
          #    overlap).
          File.write(File.join(dir, "sub", "cherry.rb"), "a = 1\nb = 2\nc = 3\nd = 4\n")
          File.stub(:read, read_stub) do
            result = Tart::Tools::Grep.new(cwd: dir).execute(pattern: "= [23]", path: "sub", context: 1)
            fail_probe.call("overlapping context not merged: #{result.inspect}") unless
              result == "cherry.rb-1- a = 1\ncherry.rb:2: b = 2\ncherry.rb:3: c = 3\ncherry.rb-4- d = 4"
          end

          # 3. The proof law: exactly-limit matches carry NO notice; a further
          #    match proves the cut (notice fires, the proof match is suppressed,
          #    the last allowed match's trailing-context window is shown).
          File.write(File.join(dir, "single.txt"), "hit\n")
          quiet = File.stub(:read, read_stub) do
            Tart::Tools::Grep.new(cwd: dir).execute(pattern: "hit", path: "single.txt", limit: 1)
          end
          fail_probe.call("exactly-limit search carries a notice: #{quiet.inspect}") unless
            quiet == "single.txt:1: hit"

          File.write(File.join(dir, "trail.txt"), "hit\nsecond\nx\nhit\n")
          loud = File.stub(:read, read_stub) do
            Tart::Tools::Grep.new(cwd: dir).execute(pattern: "hit", path: "trail.txt", context: 1, limit: 1)
          end
          fail_probe.call("the proof shape moved: #{loud.inspect}") unless
            loud == "trail.txt:1: hit\ntrail.txt-2- second\n\n[1 matches limit reached. Use limit=2 for more, or refine pattern]"

          # 4. The hostile-large-file probe (the OOM exposure): a 24MiB matched
          #    file searched WITH context completes with bounded output — no
          #    matched-file read, no byte-cap notice on a bounded search.
          big = File.join(dir, "hostile.txt")
          File.open(big, "w") do |file|
            file.puts "pad #{'a' * (8 * 1024 * 1024)}"
            file.puts "needle #{'b' * (8 * 1024 * 1024)}"
            file.puts "pad #{'c' * (8 * 1024 * 1024)}"
          end
          result = File.stub(:read, read_stub) do
            Tart::Tools::Grep.new(cwd: dir).execute(pattern: "needle", path: "hostile.txt", context: 1)
          end
          lines = result.split("\n")
          fail_probe.call("hostile search: expected 3 tool lines, got #{lines.grep(%r{\Ahostile\.txt}).size}") unless
            lines.count { |line| line.start_with?("hostile.txt") } == 3
          fail_probe.call("hostile block bytes moved: #{lines[0, 3].inspect}") unless
            lines[0].start_with?("hostile.txt-1- pad aaaa") && lines[0].end_with?("... [truncated]") &&
            lines[1].start_with?("hostile.txt:2: needle bbbb") &&
            lines[2].start_with?("hostile.txt-3- pad cccc") && lines[2].end_with?("... [truncated]")
          fail_probe.call("hostile search carries a match-limit notice: #{result.inspect}") if
            result.include?("matches limit reached")
          fail_probe.call("hostile search carries a byte-cap notice: #{result.inspect}") if
            result.include?("50KB limit reached")

          # 5. The 0-context arm is byte-held (rg emits match events only).
          File.write(File.join(dir, "banana.md"), "hello world\n")
          result = Tart::Tools::Grep.new(cwd: dir).execute(pattern: "hello")
          fail_probe.call("the 0-context arm moved: #{result.inspect}") unless result == "banana.md:1: hello world"
        end
        puts "GREP_CONTEXT_OK events=1 matched_file_reads=0 hostile=bounded proof=pi_limit_semantics"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$probe" 2>&1); ec=$?
    rm -f "$probe"
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL grep-context: probe ec=$ec (at base the matched-file-read arm answers the stub with \"(unable to read file)\" — pi #9276 grep.ts:168)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'GREP_CONTEXT_OK' || { echo "FAIL: sentinel"; exit 1; }
    echo "GREP_CONTEXT_OK"
  expect:
    exit_code: 0
    stdout_match: GREP_CONTEXT_OK
- id: resume-restore
  ac: AC2
  cwd: repos/tart
  timeout: 600
  cmd: |
    # The #10785 LIVE property (declared-RED at base — the genuinely new
    # deliverable): the REAL bin/tart booted interactively in tmux against
    # the suite's MockLLMServer, four boots over one staged HOME + sandbox
    # (the subagents-motd-probe boot pattern, the e2e_session_test env
    # staging, the rig's quiet-window settle + pid-tree teardown):
    #   boot 1: --tools read,bash            (the explicit allowlist)
    #   boot 2: --resume <b1> --tools +find  (restore + the plus direction)
    #   boot 3: --resume <b2> --tools -bash  (restore + the minus direction)
    #   boot 4: --resume <b3>                (plain restore, no flags)
    # Asserts each request's WIRE tools (the restored loadout is what the
    # model sees) AND each session file's replayed loadout. At base boot 1
    # dies on the "print mode only" abort — the settle times out, the clean
    # FAIL line. Caps prefix: private tmux + BOTH rail kill switches +
    # HERDR_*/detection scrubs (the pane's own env is closed via env -i).
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t117tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    probe=$(mktemp /tmp/t117rr.XXXXXX)
    cat > "$probe" <<'RUBY'
        # resume-restore probe (I117 #10785 live leg): boots the REAL bin/tart
        # interactively in tmux against the suite's MockLLMServer — four boots over
        # one staged HOME + sandbox (the subagents-motd-probe boot pattern, the
        # e2e_session_test env staging, the rig's quiet-window settle + pid-tree
        # teardown):
        #   boot 1: --tools read,bash            (the explicit interactive allowlist)
        #   boot 2: --resume <b1> --tools +find  (restore + the plus direction)
        #   boot 3: --resume <b2> --tools -bash  (restore + the minus direction)
        #   boot 4: --resume <b3>                (plain restore, no flags)
        # Asserts the WIRE tools of each request (the restored loadout is what the
        # model sees) AND each session file's replayed loadout (the bookkeeping the
        # next resume consults). On pass prints RESTORE_PROBE_OK; otherwise aborts
        # with the FAIL line. Stdlib + the suite's mock server only.

        require "fileutils"
        require "open3"
        require "shellwords"
        require "tmpdir"
        require "json"
        require "rbconfig"
        require File.expand_path("test/support/mock_llm_server", Dir.pwd)
        require "tart"

        REPO = File.expand_path(Dir.pwd)
        def fail_probe(msg)
          abort "FAIL resume-restore: #{msg}"
        end
        token = format("r%04x%04x", rand(65_536), rand(65_536))
        QUIET_POLLS = 3
        POLL_INTERVAL = 0.25
        HARD_CAP = 25

        def pane_capture(session)
          Open3.capture2("tmux", "capture-pane", "-p", "-t", session, err: IO::NULL)[0].to_s
        end

        # The rig's quiet-window settle (:710): QUIET_POLLS identical captures; the
        # boot settle requires non-blank content (a blank pre-first-render screen
        # never settles — the I83 lesson).
        def settle(session, label)
          started = Process.clock_gettime(Process::CLOCK_MONOTONIC)
          last = nil
          same = 0
          loop do
            current = pane_capture(session)
            same = current == last && !current.strip.empty? ? same + 1 : 0
            last = current
            elapsed = Process.clock_gettime(Process::CLOCK_MONOTONIC) - started
            return if same >= QUIET_POLLS
            fail_probe("boot #{label}: settle timed out; pane tail: #{current.lines.last(6).join}") if
              elapsed >= HARD_CAP

            sleep POLL_INTERVAL
          end
        end

        def pane_pid_tree(session)
          out = Open3.capture2("tmux", "list-panes", "-t", session, "-F", '#{pane_pid}', err: IO::NULL)[0].to_s
          roots = out.lines.map(&:strip).reject(&:empty?).map(&:to_i)
          roots.each_with_object(roots.dup) do |pid, acc|
            children = Open3.capture2("pgrep", "-P", pid.to_s, err: IO::NULL)[0].to_s.lines.map(&:strip)
            acc.concat(children.map(&:to_i))
          end.uniq
        end

        def teardown(session)
          pids = pane_pid_tree(session)
          pids.each { |pid| Process.kill("KILL", pid) rescue nil }
          system("tmux", "kill-session", "-t", session, out: IO::NULL, err: IO::NULL)
        end

        Dir.mktmpdir("t117rr-#{token}") do |stage|
          home = File.join(stage, "home")
          sandbox = File.join(stage, "sandbox")
          FileUtils.mkdir_p([home, sandbox])
          absent_mcp = File.join(stage, "absent-mcp.json")

          server = MockLLMServer.new.start
          requests = []
          server.script([
            {type: :stream, content: "first reply text"},
            {type: :stream, content: "second reply text"},
            {type: :stream, content: "third reply text"},
            {type: :stream, content: "fourth reply text"},
          ])

          boot = lambda do |argv, marker|
            session = "t117rr-#{token}-#{marker}"
            env = {
              "PATH" => ENV.fetch("PATH"),
              "HOME" => home,
              "TERM" => "xterm-256color",
              "COLORTERM" => "truecolor",
              "BUNDLE_PATH" => ENV.fetch("BUNDLE_PATH", nil),
              "TART_IDENTITY" => "pi",
              "PI_MODEL" => "mock-1",
              "PI_PROVIDER" => "openai",
              "PI_API_KEY" => "probe-key",
              "PI_API_BASE" => server.url,
              "PI_CONTEXT_WINDOW" => "32768",
              "PI_SUBAGENTS" => "0",
              "TART_MCP_CONFIG" => absent_mcp,
            }.compact
            flags = env.map { |key, value| "#{key}=#{Shellwords.escape(value)}" }.join(" ")
            cmd = "cd #{Shellwords.escape(REPO)} && exec env -i #{flags} " \
                  "#{Shellwords.escape(File.join(REPO, 'bin', 'tart'))} " \
                  "#{argv.map { |arg| Shellwords.escape(arg) }.join(' ')}"
            system("tmux", "kill-session", "-t", session, out: IO::NULL, err: IO::NULL)
            system("tmux", "new-session", "-d", "-x", "120", "-y", "40", "-c", sandbox, "-s", session, cmd,
              out: IO::NULL) or fail_probe("tmux new-session failed (#{marker})")
            session
          end

          turn = lambda do |session, marker, text, want_requests|
            settle(session, marker)
            # The I83 lesson: a pre-input-reader send is DISCARDED by the pty —
            # type, verify the text lands in the editor (bounded, resend on miss),
            # and only then press Enter.
            landed = false
            20.times do
              system("tmux", "send-keys", "-t", session, "-l", text)
              sleep 0.5
              landed = pane_capture(session).include?(text)
              break if landed
            end
            fail_probe("boot #{marker}: the typed line never reached the editor") unless landed
            system("tmux", "send-keys", "-t", session, "Enter") or fail_probe("send-keys failed (#{marker})")
            # request_count is the NON-draining peek (captured_requests DRAINS the
            # queue); wait on the count, then drain once into the cumulative list.
            150.times do
              break if server.request_count >= want_requests
              sleep 0.2
            end
            teardown(session)
            n = server.request_count
            requests.concat(server.captured_requests)
            fail_probe("boot #{marker}: expected #{want_requests} wire requests, saw #{n}") unless n >= want_requests
          end

          # MockLLMServer#captured_requests yields the parsed POST BODIES directly
          # (the rig's {"body": …} wrapper is its own jsonl record shape).
          wire_tools = lambda do |index|
            tools = requests[index]["tools"] || []
            tools.map { |tool| tool.dig("function", "name") || tool["name"] }
          end

          session_files = lambda do
            Dir.glob(File.join(home, ".tart", "sessions", "**", "*.jsonl")).sort_by { |path| File.mtime(path) }
          end

          recorded = lambda do |path|
            entries = File.readlines(path).filter_map { |line| JSON.parse(line) rescue nil }
            Tart::Agent::Session.recorded_tools(entries)
          end

          # --- boot 1: the explicit interactive allowlist -------------------------
          s1 = boot.call(["--tools", "read,bash", sandbox], "b1")
          turn.call(s1, "b1", "first message", 1)
          files = session_files.call
          fail_probe("boot 1 recorded #{files.size} session files, want 1") unless files.size == 1
          b1_file = files.first
          fail_probe("boot 1 wire tools #{wire_tools.call(0).inspect}, want [\"read\", \"bash\"]") unless
            wire_tools.call(0) == %w[read bash]
          fail_probe("boot 1 recorded loadout #{recorded.call(b1_file).inspect}") unless
            recorded.call(b1_file) == %w[read bash]

          # --- boot 2: restore + `+name` -----------------------------------------
          s2 = boot.call(["--resume", b1_file, "--tools", "+find", sandbox], "b2")
          turn.call(s2, "b2", "second message", 2)
          fail_probe("boot 2 wire tools #{wire_tools.call(1).inspect}, want [\"read\", \"bash\", \"find\"]") unless
            wire_tools.call(1) == %w[read bash find]
          b2_file = session_files.call.last
          fail_probe("boot 2 recorded loadout #{recorded.call(b2_file).inspect}") unless
            recorded.call(b2_file) == %w[read bash find]

          # --- boot 3: restore + `-name` -----------------------------------------
          s3 = boot.call(["--resume", b2_file, "--tools", "-bash", sandbox], "b3")
          turn.call(s3, "b3", "third message", 3)
          fail_probe("boot 3 wire tools #{wire_tools.call(2).inspect}, want [\"read\", \"find\"]") unless
            wire_tools.call(2) == %w[read find]
          b3_file = session_files.call.last
          fail_probe("boot 3 recorded loadout #{recorded.call(b3_file).inspect}") unless
            recorded.call(b3_file) == %w[read find]

          # --- boot 4: plain restore, no flags ------------------------------------
          s4 = boot.call(["--resume", b3_file, sandbox], "b4")
          turn.call(s4, "b4", "fourth message", 4)
          fail_probe("boot 4 wire tools #{wire_tools.call(3).inspect}, want [\"read\", \"find\"]") unless
            wire_tools.call(3) == %w[read find]
          b4_file = session_files.call.last
          fail_probe("boot 4 recorded loadout #{recorded.call(b4_file).inspect}") unless
            recorded.call(b4_file) == %w[read find]

          server.stop
          fail_probe("drained #{requests.size} wire requests, want 4") unless requests.size == 4
          puts "RESTORE_PROBE_OK boots=4 wire=[read,bash]->[read,bash,find]->[read,find]->[read,find] recorded=converged"
        end
    RUBY
    out=$(env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" bundle exec ruby -Ilib -Itest "$probe" 2>&1); ec=$?
    rm -f "$probe"
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    printf '%s\n' "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL resume-restore: probe ec=$ec (at base the interactive --tools boot aborts print-mode-only — the settle times out; see the tail above)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'RESTORE_PROBE_OK' || { echo "FAIL resume-restore: sentinel"; exit 1; }
    echo "RESTORE_PROBE_OK"
  expect:
    exit_code: 0
    stdout_match: RESTORE_PROBE_OK
- id: loadout-record
  ac: AC3
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The #10785 bookkeeping law (declared-RED at base — the genuinely
    # new deliverable): the loadout record is pi's system-message tool-delta
    # entry; the replay law (toolsRemoved deletes, toolsAdded sets, entry
    # order), the fork DELTA convergence, the non-conversation persist gate,
    # and the context projection's system skip (the record never seeds the
    # wire). Hermetic (mktmpdir roots, no mock server needed).
    probe=$(mktemp /tmp/t117gc.XXXXXX)
    cat > "$probe" <<'RUBY'
        # loadout-record probe (I117 #10785, the session bookkeeping law): the
        # loadout record is pi's system-message tool-delta entry —
        # {Session.tool_loadout_entry} shapes, the {Session.recorded_tools} replay
        # law (toolsRemoved deletes, toolsAdded sets, entry order), the fork DELTA
        # convergence (parent record + delta replays to exactly the effective
        # loadout), the non-conversation persist gate (a loadout record never
        # opens a session file alone), and the context projection's system skip
        # (the record never seeds the wire). On pass prints LOADOUT_RECORD_OK;
        # otherwise aborts with the FAIL line.

        require "tmpdir"
        require "fileutils"
        require "json"
        require "tart"

        fail_probe = ->(msg) { abort "FAIL loadout-record: #{msg}" }

        Dir.mktmpdir("t117lr-") do |dir|
          root = File.join(dir, "root")
          decl = ->(name) { {name:, description: "The #{name} tool", parameters: {type: "object"}} }

          # 1. The entry shape + the persist gate: non-conversation-bearing, the
          #    entry rides the FIRST conversation-bearing flush, right after the
          #    header, chained on the leaf.
          recorder = Tart::Agent::Session::Recorder.new(cwd: dir, root:)
          loadout_id = recorder.append_tool_loadout(added: [decl.call("read"), decl.call("bash")], removed: [])
          recorder.persisted? && fail_probe.call("a loadout record opened the session file alone")
          user_id = recorder.append_message(Tart::Agent::Message.user("hi"))
          recorder.persisted? || fail_probe.call("the first user message must flush the held entry")
          entries = File.readlines(recorder.path).map { |line| JSON.parse(line) }
          entries.map { |entry| entry["type"] } == %w[session message message] ||
            fail_probe.call("entry order moved: #{entries.map { |e| e["type"] }.inspect}")
          loadout = entries[1]["message"]
          loadout["role"] == "system" && loadout["content"] == "" && loadout.key?("toolsAdded") &&
            !loadout.key?("toolsRemoved") || fail_probe.call("the system entry shape moved: #{loadout.inspect}")
          loadout["toolsAdded"].map { |tool| tool["name"] } == %w[read bash] ||
            fail_probe.call("toolsAdded declaration names moved")
          Tart::Agent::Session.recorded_tools(Tart::Agent::Session.load_entries(recorder.path)) == %w[read bash] ||
            fail_probe.call("the replay law read the names back wrong")

          # 2. The fork DELTA convergence: the fork copies the parent's entries
          #    verbatim, so its own record carries the DIFFERENCE to the effective
          #    loadout — replaying the fork yields exactly the effective loadout.
          forked = Tart::Agent::Session::Recorder.new(cwd: dir, root:, parent_session: recorder.path)
          forked.append_tool_loadout(added: [decl.call("find")], removed: [decl.call("bash")])
          forked.append_message(Tart::Agent::Message.user("again"))
          Tart::Agent::Session.recorded_tools(Tart::Agent::Session.load_entries(forked.path)) == %w[read find] ||
            fail_probe.call("parent record + delta did not converge to the effective loadout")

          # 3. The context projection skips system entries (no new wire surface):
          #    the loadout record is bookkeeping, never conversation.
          messages = Tart::Agent::Session.context_messages(recorder.path)
          messages.map { |message| message[:role] } == [:user] ||
            fail_probe.call("the system entry seeded the wire: #{messages.inspect}")
          messages.map { |message| message[:content] } == ["hi"] ||
            fail_probe.call("the context projection moved: #{messages.inspect}")
        end
        puts "LOADOUT_RECORD_OK entry=pi_system_shape replay=converged persist=non_conversation wire_skip=1"
    RUBY
    out=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib -Itest "$probe" 2>&1); ec=$?
    rm -f "$probe"
    printf '%s\n' "$out" | tail -2
    [ "$ec" -eq 0 ] || { echo "FAIL loadout-record: probe ec=$ec (at base Recorder has no append_tool_loadout — the #10785 pin)"; exit 1; }
    printf '%s\n' "$out" | grep -q 'LOADOUT_RECORD_OK' || { echo "FAIL: sentinel"; exit 1; }
    echo "LOADOUT_RECORD_OK"
  expect:
    exit_code: 0
    stdout_match: LOADOUT_RECORD_OK
- id: suite-par
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # PARALLEL-ONLY (the owner law; serial retired). Membership: want =
    # 1754 — the measured 438fa57 base 1739... see the arithmetic below:
    #   base 1741 (the I116 delivered suite)
    #   + EXACTLY the 10 declared new defs (the genuinely new deliverables,
    #     named so any other membership move fails this gate):
    #     test_grep_context_from_rg_events_never_reads_matched_files      (test/tools_test.rb, #9276)
    #     test_grep_overlapping_match_context_emitted_once                (test/tools_test.rb, #9276)
    #     test_grep_limit_notice_waits_for_proof_of_one_more_match         (test/tools_test.rb, #9276)
    #     test_grep_hostile_large_file_context_search_is_bounded          (test/tools_test.rb, #9276)
    #     test_append_tool_loadout_writes_the_pi_system_entry_shape       (test/session_test.rb, #10785)
    #     test_tool_loadout_delta_replays_to_the_effective_loadout        (test/session_test.rb, #10785)
    #     test_context_projection_skips_system_tool_entries                (test/session_test.rb, #10785)
    #     test_restore_slices_the_loadout_in_recorded_order_ignoring_unknown_names (test/session_test.rb, #10785)
    #     test_parse_tool_selection_validates_pi_shapes                   (test/settings_test.rb, #10785)
    #     test_resolve_session_tool_names_restores_and_composes_modifiers (test/settings_test.rb, #10785)
    #   + 3 RESURRECTED defs (test/session_test.rb — the I47 custom_message
    #     pins `test_append_custom_message_writes_the_pi_entry_shape_on_the_leaf_chain`,
    #     `test_a_custom_message_never_opens_the_session_file`,
    #     `test_custom_message_replays_as_a_user_role_context_message` sat
    #     below a stray `private` since I47: minitest runs only PUBLIC test
    #     methods, so they never ran; the barrier now sits below every test_
    #     def and the three run again — the I105 silently-dead-tests class,
    #     second instance, judge-visible).
    # The def-name greps run FIRST (a fast clean declared-RED at base); the
    # suite then proves the count + green. Assertion counts vary — NEVER
    # pinned. No serial leg, no -W0, no retry belt: any red is fatal
    # (itemize-and-defend). The fork override is set FIRST. Measurement
    # prefix per the I112-I116 digests (PATH mise-shim scrub + TART_* env
    # scrub minus the exempt pair). Cache: t117cache (era-swapped).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
    bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    grep -q 'def test_grep_context_from_rg_events_never_reads_matched_files' test/tools_test.rb || { echo "FAIL suite-par: declared def test_grep_context_from_rg_events_never_reads_matched_files missing from test/tools_test.rb (the #9276 pin)"; exit 1; }
    grep -q 'def test_append_tool_loadout_writes_the_pi_system_entry_shape' test/session_test.rb || { echo "FAIL suite-par: declared def test_append_tool_loadout_writes_the_pi_system_entry_shape missing from test/session_test.rb (the #10785 pin)"; exit 1; }
    grep -q 'def test_parse_tool_selection_validates_pi_shapes' test/settings_test.rb || { echo "FAIL suite-par: declared def test_parse_tool_selection_validates_pi_shapes missing from test/settings_test.rb (the #10785 pin)"; exit 1; }
    want=1754
    echo "ARM=core want=$want"
    ck_dir=${T117_CACHE:-$PWD/t117cache}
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
    printf '%s\n' "$pout" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL suite-par: parallel runs drift (want $want = base 1741 + the 10 declared defs + the 3 resurrected custom_message pins)"; exit 1; }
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
    # convention (tmp/t117-<short3>): the parity-run-path anchor 'run-\d+/' is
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
      s="$1"; short=$(printf '%s' "$s" | cut -c1-3); out="tmp/t117-$short"
      TM=$(mktemp -d /tmp/t117tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      rm -rf "$out"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "$out" >"/tmp/t117-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      verdict=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
        s = ARGV[0]; ec = Integer(ARGV[1])
        wrap = ["+ of 2100 lines]", "-"].freeze
        j = JSON.parse(File.read("tmp/t117-#{s[0,3]}/summary.json"))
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
        *) ok=0; tail -5 "/tmp/t117-$short.log";;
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
- id: core-scope
  ac: AC8
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The lane's touch-set + frozen-neighbor guard. Base arm: porcelain
    # tolerance = the ^t[0-9] scratch caches (prefix-stripped matching, the
    # I109-verdict F-C corrective). Lane arm: every porcelain path is
    # additionally INSIDE the 8-path frozen touch set (the two lib seams +
    # the settings selection helpers + the launcher wiring + the three pin
    # files + CHANGELOG). The 15-file frozen-neighbor sha table byte-held at
    # BOTH arms (every sha generated programmatically at 438fa57 — never
    # re-typed): the I116 deliverables (print truncation, summarize cap, the
    # chat factory), the finish_reason normalizer, the tool registry (the
    # loadout builder — the restore slices OUTSIDE it), the <tools> prompt
    # source, the compaction settings/prompt seam, the truncation utilities
    # (the #9276 store gate reads their constants only), the deadline family
    # (grep's process shape is byte-held — the I106/I102 machinery), the
    # I116 pin families, the e2e print instrument (print mode fenced), the
    # mock server, version.rb. The three pin files are IN the touch set and
    # their def counts move exactly as declared (tools 24 -> 28, session
    # 35 -> 39, settings 47 -> 49); the session file additionally carries
    # the moved `private` barrier + the OpenStruct -> Struct rewrite of the
    # three resurrected pins. repos outside tart stay clean (-uno).
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL core-scope: $1"; exit 1; }
    touch_set="lib/tart/tools/grep.rb lib/tart/agent/session.rb lib/tart/settings.rb bin/tart test/tools_test.rb test/session_test.rb test/settings_test.rb CHANGELOG.md"
    stat_tmp=$(mktemp /tmp/t117cscope.XXXXXX)
    git status --porcelain | grep -vE '^\?\? t[0-9]' > "$stat_tmp" || true
    while IFS= read -r line; do
    [ -z "$line" ] && continue
    p=$(printf '%s' "$line" | sed -E 's/^...//')
    hit=0
    for t in $touch_set; do [ "$p" = "$t" ] && hit=1; done
    [ "$hit" -eq 1 ] || fail "porcelain path outside the frozen touch set: $line"
    done < "$stat_tmp"
    rm -f "$stat_tmp"
    n=$(grep -c 'def test_' test/tools_test.rb)
    [ "$n" = "28" ] || fail "tools_test.rb def count is $n (want 28 = base 24 + the 4 declared #9276 pins)"
    n=$(grep -c 'def test_' test/session_test.rb)
    [ "$n" = "39" ] || fail "session_test.rb def count is $n (want 39 = base 35 + the 4 declared #10785 pins)"
    n=$(grep -c 'def test_' test/settings_test.rb)
    [ "$n" = "49" ] || fail "settings_test.rb def count is $n (want 49 = base 47 + the 2 declared #10785 pins)"
    hold() {
    want=$1; shift
    for f in "$@"; do
      got=$(shasum -a 256 "$f" | cut -d' ' -f1)
      [ "$got" = "$want" ] || fail "frozen neighbor moved: $f ($got != $want)"
    done
    }
    hold df203d5302bc770fe35a5b6ac86f307e7e08c106cb35e1c60494c0caa4feae6a lib/tart/print.rb
    hold 0349a14663e58ca7e9495fca580218ead7f9052607e6d8c201840d3e3f44e35e lib/tart/agent/loop.rb
    hold 5700362320f45c3ea441a7f49b65b84e2789f4804ce1eea74551351635e6e1a6 lib/tart/agent/chat.rb
    hold fcd96933ea3eb1fd35fe1c94d0d3feb6977437703875a7c6789812cddf71b1ed lib/tart/agent/message.rb
    hold 68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8 lib/tart/tools/registry.rb
    hold ad48b19f5bef4eeb9443eff28e669a670370db8fdc31d5534ca6ef65e9018acc lib/tart/agent/system_prompt.rb
    hold c93f77d346f2518a6a90726f9f3a64c131ad46dcb01ad0d37ad4aa6a259edfbe lib/tart/compaction.rb
    hold bf2405210c6eb5d5b080914ac89a487030d63e883c08a87bc8230f4b77debbac lib/tart/tools/support/truncate.rb
    hold 54e2ffc7b5060c54ba6144085e4130f304c258e63532d5c8807cdfa1983df075 test/grep_deadline_test.rb
    hold be1044da9029384ca138aaa51e482ca5eaeb7c1b9b015234170510c3fd897aff test/agent_loop_test.rb
    hold c7bd04e3cdf00f55fbbeb8ae59050b2888f523a80e0028e1f53913154795089d test/print_test.rb
    hold 406a8b42ad716d1d42968a61ad5ec501e09b71a21db5f806647c6d87045ebe5a test/e2e_session_test.rb
    hold e6df6adc8962bf8e28d90844ad59116fc57d2861045d1f8df98eba049c292319 test/compaction_test.rb
    hold 75882d6569e00b672b0ccd4cb450b8d63a64439a87b1d506357f234cc2655bc6 test/support/mock_llm_server.rb
    hold 6b355675beb51f3d00270b37bd39f5cdee5365383ecda01c213545aa9f96f449 lib/tart/version.rb
    for r in pi fast-llm pi-extensions RatatuiRuby; do
    [ -z "$(git -C "$S/repos/$r" status --porcelain -uno)" ] || fail "repos/$r tracked tree dirty (outside this lane's scope)"
    done
    echo "CORE_SCOPE_OK touch_set=8 neighbors=15 tools_defs=28 session_defs=39 settings_defs=49 outside_repos=clean"
  expect:
    exit_code: 0
    stdout_match: CORE_SCOPE_OK
```

## Builder Prompt

### core

You are the BUILDER for lane `core` of architect iteration I117
`grep-resume-restore` (the pi-1.6-repin plan's ENTRY 4, the FINAL entry — repo
tart). You are a tart subagent executing a frozen contract; the Specification
below is the law. Work in the provisioned lane worktree
(`build/I117-grep-resume-restore-core/wt`, branch
`lane/I117-grep-resume-restore-core`, base `438fa57`) — never in the canonical
checkout.

## What you are building (one paragraph)

The LAST two parity ports of the ratified REPIN, closing the eleven-item
mapped-surface ledger: **#9276** — grep context from ripgrep's own
`context` events (the `File.read` matched-file exposure DEAD: `--context N`
rides the rg invocation, match AND context events consumed, rows past the
50KB byte cap counted but never stored, the match-limit notice waits for
proof of one more match, the trailing-context window shown) and **#10785** —
resume tool-restore (interactive sessions record their effective tool
loadout as pi's system-message tool-delta entry; a resumed session restores
exactly the loadout its file replays to, `--tools +name/-name` composing on
top in both directions, a plain-name list selecting exactly, no recorded
loadout keeping the current tools; the restored loadout drives BOTH the wire
declarations and the `<tools>` prompt section). Ten declared pins, ONE
structural resurrection cure, ONE re-seated pin — the exact contract is the
Specification below.

## May-touch (the frozen 8-path fence)

`lib/tart/tools/grep.rb`, `lib/tart/agent/session.rb`, `lib/tart/settings.rb`,
`bin/tart`, `test/tools_test.rb`, `test/session_test.rb`,
`test/settings_test.rb`, `CHANGELOG.md` — NOTHING else; every other path is
must-not-touch per the Specification's Boundaries (print.rb, the gem + lock,
registry.rb, system_prompt.rb, truncate.rb, the compaction trigger family,
the rig + scenarios, the frozen-neighbor test files, grep's
DESCRIPTION/PARAMETERS_SCHEMA).

## Measured spec-time facts (the delivered arm was PRE-VERIFIED — your
build must reproduce these)

- The full suite at the delivered arm: **1754 runs / 0F / 0E / 5S**, wall
  39.5–41.8 s (base 1741 + the 10 declared defs + the 3 resurrected).
- The restore probe (four LIVE interactive boots of the real `bin/tart` in
  tmux over the suite's MockLLMServer): wire tools `[read,bash]` →
  `[read,bash,find]` (`--resume … --tools +find`) → `[read,find]`
  (`--resume … --tools -bash`) → `[read,find]` (bare `--resume`); every
  session file's replayed loadout converged.
- The standing wire/session goldens are byte-held at the delivered arm
  (BODY `d7bb1b19…` under the `<ORACLE_PKG>` normalization + the canonical
  seat; TOOLS `af3bf2d7…`; params `d4cc39c6…`; SESSION_GOLDEN_OK).
- The battery at the delivered arm: zero screen movement (a lane-seat s16
  red is the recorded seat-path-length class — re-prove at canonical
  length, never chase it).

## Hazards (each one BIT during this spec's own pre-verification — honor
them)

- **Empty-Array truthiness**: an EMPTY recorded loadout (`[]`) is TRUTHY in
  Ruby — `recorded || default` zeroed the default loadout at fresh boots
  (no `tools` key on the wire, `(none)` in the prompt). The resolution law
  tests EMPTINESS, never truthiness; the `recorded: []` pin is the proof.
- **Hash vs Array**: the Loop's `tools:` kwarg is a name=>tool HASH — the
  restore slice must build the Hash in effective order (an Array crashed
  the boot at `.values`).
- **The I83 input-arming race**: driving the TUI in tmux, a send-keys
  before the input reader arms is DISCARDED — verify the typed line landed
  in the pane before pressing Enter.
- **MockLLMServer#captured_requests DRAINS the queue** — poll
  `request_count` (the non-draining peek), drain once per assertion.
- **OpenStruct is GONE from Ruby 4.0's default gems** — the resurrected
  pins ride a `FakeMsg` Struct (`Struct.new(:role, :attrs)` with
  `def to_h = attrs`), the session-golden probe's shape.
- **The `private` barrier defect** (the I105 class, second instance):
  minitest runs only PUBLIC test methods — every `test_` def must sit above
  the barrier; only helpers are private.
- **Heredoc terminators in gate bodies sit at the cmd body's base column**
  (the CLI de-indents the fence); **mktemp templates end in X's**; sh is
  /bin/sh (no bashisms); SHORT rig out dirs; heredoc terminators column-0
  in any script you author.
- **Never hand-type a sha** — generate neighbor tables mechanically
  (`git show 438fa57:<path> | shasum -a 256`); the I108 F-2 hazard struck
  this spec's own authoring once already.

## Standing process laws (binding)

You are a TART SUBAGENT. The suite is PARALLEL-ONLY (never serial, never
`-W0`, no retry belt — any red is fatal, itemize-and-defend). NO wall-clock
asserts (bounded settle/wait budgets in probes are harness budgets, never
asserts). D4: ambient detection never shapes a test — everything injects
through the staged `env -i` pane env, the MockLLMServer scripts, the
`File.stub` seam. D3: no cross-worker global-scratch asserts. Every
rig-bearing run carries the HERDR_*/detection scrubs + BOTH rail kill
switches (`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) + a private
`TMUX_TMPDIR`; kill the tmux server after every leg. Assertion counts are
never pinned. NOTHING is pushed anywhere (the owner lands PRs #1/#31); no
`gem push`; the gem and its lock never move. Write your report to
`build/I117-grep-resume-restore-core/report.md` (STATUS line, PHASE 0
disagreements with the frozen lines quoted verbatim, RAW EVIDENCE ONLY).
When a frozen line is wrong, say so in PHASE 0 — never silently deviate.

# The frozen Specification (verbatim, headings downshifted one)


- **Objective.** Land the ENTRY-4 ports of the ratified REPIN (BRIEF §8 — the
  exact-parity program) and CLOSE the mapped-surface ledger: **#9276** — grep
  context from rg's own `context` events: `--context N` rides the rg invocation
  when context > 0, match AND context events are consumed, NO matched file is
  ever read for context (`format_block`/`file_lines` DELETED — the
  OOM-on-large-files exposure dead, pinned with a raising `File.read` stub and
  a hostile 24MiB probe), rows past the 50KB byte cap counted but never stored,
  and the match-limit notice waits for proof of one more match (the
  trailing-context window shown, the proof match suppressed) — pi v1.6.0
  `grep.ts:168` + `:172-190` + `:231` + `decodeRgText :70-76`, output bytes
  byte-identical for the standing fixtures. **#10785** — resume tool-restore:
  interactive sessions record their effective tool loadout as pi's
  system-message tool-delta entry (`toolsAdded`/`toolsRemoved` declarations,
  the DELTA vs the replayed state, non-conversation-bearing); a resumed session
  RESTORES exactly the loadout its file replays to, with `--tools +name/-name`
  composed on top (both directions), an explicit plain-name `--tools` list
  selecting exactly (restore skipped), and no recorded loadout keeping the
  current tools — pi `agent-session.ts:284-293/:562/:1907-1948`,
  `transcript.ts:58-66`, `agent-loop.ts` declareToolChanges; the restored
  loadout drives BOTH the wire declarations and the `<tools>` prompt section
  (pi `_setActiveTools` rebuilds the system prompt). The restored names'
  order is the wire order; names the current boot cannot build are ignored
  (pi's ignored-names law). Both pinned deterministically (no wall-clock).
  The mapped-surface tally closes 2 → 0 standalone — the eleven-item ledger
  RETIRED; the plan closes on the verdict (Grounds §5). The gem is FENCED OUT
  (0.10.0 stands); print mode is FENCED end to end (Grounds §3); LaTeX GATED,
  never a build item.

- **Base state (Grounds §0/§1).** tart `438fa57` on `project/ratatui-event-fd-seam`
  (I116 integrated; suite 1741/0F/0E/5S measured cold this session; PR
  jetpks/tart#31 open). fast-llm main `b21632d`, gem 0.10.0 published + locked
  (no lock movement this entry). The standing oracle is the promoted v1.6.0
  worktree; the wire-golden gate carries the PATH-NORMALIZED digester +
  `d7bb1b19…` unchanged (the I115 standing law). The delivered arm was
  PRE-VERIFIED at a probe worktree this session (Grounds §2) — every frozen
  literal below is MEASURED, not derived.

## Lane `core` contract (repo tart, base 438fa57)

1. **#9276 — the grep event rewrite.** `lib/tart/tools/grep.rb`: `run_rg` gains
   `--context <n>` (only when context > 0) and consumes `match` AND `context`
   events in pi's shape — `push_line` (format_path, terminator-strip sanitize
   `sub(/\r?\n?\z/, "")` — a lone CR inside a line is content, `truncate_line`,
   match `path:N: text` / context `path-N- text`, the store gate
   `output_bytes - 1 <= Truncate::DEFAULT_MAX_BYTES` with every row COUNTED:
   `output_bytes += line.bytesize + 1`, `output_line_count += 1`), the
   proven-limit window (`match_count`, `limit_hit` at the last allowed match,
   `trailing_context_end = line_number + context_value`, the in-window context
   kept, a match inside the window shown AS context, `match_limit_reached` only
   on proof by one more match, TERM the group on proof, `killed_for_limit` →
   exit tolerated), and `decode_rg_text` (rg's `text`, else base64 `bytes`
   force-UTF-8-scrubbed, else `""` — the no-reads law's arm for non-UTF-8
   matches). `format_block` + `file_lines` are DELETED (no matched-file reads —
   the "(unable to read file)" arm dies with them); `format_output` returns
   "No matches found" on `match_count.zero?`, applies `truncate_head` with the
   COUNTED totals overriding (`total_lines`/`total_bytes` — byte-held for
   existing pins: with the store gate the override reproduces today's
   content-based values exactly), and the three notices keep their standing
   literals. `DESCRIPTION`/`PARAMETERS_SCHEMA` untouched (the TOOLS digest
   byte-held). Re-point the file's citations at the v1.6.0 sources (grep.ts
   :168/:172-190/:231, pi #9276). The deadline/escalation machinery
   (`TOOL_TIMEOUT_S`, the pgroup, the teaching refusal) is untouched —
   `grep_deadline_test` byte-held green.
2. **#10785 — the session record.** `lib/tart/agent/session.rb`:
   `Session.tool_loadout_entry(added:, removed:, id:, parent_id:, timestamp:)`
   — a `message_entry` whose body is `{role: "system", content: ""}` +
   `toolsAdded`/`toolsRemoved` (full tool DECLARATIONS `{name:, description:,
   parameters:}`; pi's empty-list-omitted shape); `Session.recorded_tool_decls`
   / `recorded_tools` — the replay law (per system message, toolsRemoved
   deletes then toolsAdded sets, insertion-ordered, entry order; tolerance:
   non-Hash/foreign-shaped deltas skipped); `entry_to_context_message` SKIPS
   role "system" (prompt state, never seeded onto the wire — no new wire
   surface; the loadout record is the restore's bookkeeping, never
   conversation); `Recorder#append_tool_loadout(added:, removed:)` —
   leaf-chained, NON-conversation-bearing (rides the first
   conversation-bearing flush; the persist gate shared with the custom-message
   arm).
3. **#10785 — the selection law.** `lib/tart/settings.rb` (beside the existing
   modifier law — pi's settings-manager home): `parse_tool_selection(value)` —
   nil/empty → nil; a list of ONLY `+name`/`-name` → `{modifiers: [...]}`
   (pi's exact-name law: a modifier containing `*` raises "+name and -name
   entries take exact tool names, not patterns: <entry>"); otherwise
   `{explicit: [...]}`; plain+modifier mixing raises "tool names cannot be
   mixed with +name or -name entries" (pi's `getToolListError` literals);
   `resolve_session_tool_names(cli_tools:, default_tools:, recorded: nil)` —
   the base is `recorded` unless nil OR EMPTY (an empty Array is TRUTHY in
   Ruby — the guard tests emptiness, never truthiness; the measured zeroing
   defect, Grounds §2); explicit → the list exactly; modifiers →
   `apply_tool_modifiers(base, modifiers)`; absent → base.
4. **#10785 — the launcher wiring.** `bin/tart`: `--tools` becomes legal in
   BOTH modes (the print-only abort list drops it; the help text updated; the
   usage row describes the three shapes); the flag validates at boot with a
   clean abort (pi's literal + "(see --help).") — print mode's
   `parse_tools_flag` letter byte-held for existing callers. In
   `interactive()`: parse the CLI shape + the boot default names ONCE; in
   `start_session` (startup/new/resume all route here): compute
   `recorded_decls` from the resume target (empty for fresh sessions),
   `effective_tool_names` via the resolution law, `session_tools` via
   `session_tools_for` (the FAST path returns the boot-built loadout when
   `effective == boot_tools.keys` — byte-identical default sessions; else the
   built-in UNION of default+effective instantiates through the existing
   `build_tools`/Registry merge and the slice is an effective-ORDER Hash —
   unknown names dropped, pi's ignored-names law; the result is ALWAYS a
   name=>tool Hash), `session_prompt` (reused when the effective names equal
   the defaults — byte-identical; else rebuilt via the existing
   `system_prompt(selected_tools:)` seam), and the DELTA record (added =
   effective − replayed as declarations from the built instances, removed =
   replayed − effective from the recorded declarations; appended ONCE per
   session start; nothing recorded when the replay already matches).
   `build_tools`/`system_prompt` gain the `selected:`/`selected_tools:`
   overrides (nil = today's resolution).
5. **The ten declared pins (EXACTLY these new defs — the membership gate
   freezes 1741 + 10 + 3 = 1754).** In `test/tools_test.rb`:
   `test_grep_context_from_rg_events_never_reads_matched_files` (a raising
   `File.read` stub + the standing fixture's exact block bytes),
   `test_grep_overlapping_match_context_emitted_once` (the merged event block,
   byte-exact), `test_grep_limit_notice_waits_for_proof_of_one_more_match`
   (exactly-limit → no notice; the proof shape byte-exact),
   `test_grep_hostile_large_file_context_search_is_bounded` (3×8MiB lines,
   stub-verified, exact 3-line block, the standing truncation notice, no
   limit/cap notices). In `test/session_test.rb`:
   `test_append_tool_loadout_writes_the_pi_system_entry_shape` (the entry
   bytes, the persist gate, the replay readback),
   `test_tool_loadout_delta_replays_to_the_effective_loadout` (fork + delta
   convergence),
   `test_context_projection_skips_system_tool_entries` (the wire skip),
   `test_restore_slices_the_loadout_in_recorded_order_ignoring_unknown_names`
   (the Registry slice law). In `test/settings_test.rb`:
   `test_parse_tool_selection_validates_pi_shapes` (pi's literals, byte-exact),
   `test_resolve_session_tool_names_restores_and_composes_modifiers` (both
   directions, explicit, no-record, and the `recorded: []` emptiness arm).
6. **The resurrection (the ONE structural cure + the ONE re-seat).** In
   `test/session_test.rb`: move the `private` barrier below every `test_` def
   (only the helpers stay private — the three I47 custom_message pins run
   again), rewrite their OpenStruct message objects onto a `FakeMsg` Struct
   (the session-golden probe's shape — OpenStruct left Ruby 4.0's default
   gems; the pins were authored on it), and re-seat
   `test_custom_message_replays_as_a_user_role_context_message`'s latent
   assertion to the correct shape. Re-seat
   `test_null_and_missing_content_tolerated_on_load`'s system arm (roles
   `[:user, :assistant]`, the tolerance asserts byte-held on the remaining
   arms — pi's resolveTranscript law; Grounds §2).
7. **CHANGELOG.** One Unreleased entry documenting both visible semantics
   (grep context from rg's events, no matched-file reads, the proof law;
   resume restores the recorded tool loadout, `--tools ±name` composes on top,
   the explicit list selects exactly; print mode unchanged), citing the v1.6.0
   sources.
8. **Verification (the lane's own report).** The full battery at the delivered
   arm: the suite (1754/0F/0E/5S — the declared growth), `grep-context` +
   `resume-restore` + `loadout-record` GREEN, the wire-golden gates (the
   PATH-NORMALIZED `d7bb1b19…` at the canonical seat; at the lane seat the
   known I105-F9 `<cwd>` pointer red is the recorded adjudication class — one
   occurrence, seat-swap-proven), and the full 11-scenario battery sweep
   (zero screen movement; s9 ×3 cold; the s5 recorded wrap pair tolerated;
   a lane-seat s16 red is the recorded seat-path-length class — re-prove at
   canonical length, never adjudicate it as an arm failure without the seat
   check). Record every leg's exact summary line + exit codes.

## Output format

The lane writes `build/I117-grep-resume-restore-core/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements
(grounds/spec/AC lines quoted verbatim + the objection), then RAW EVIDENCE
ONLY: the grep probes' transcripts (the stub-verified block bytes, the hostile
probe's line count), the restore probe's four-boot wire-tools sequence +
recorded-loadout readback, the loadout-record probe's sentinel, the
suite/battery legs' exact summary lines, and every command's exit code.

## Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT —
  the socket is load-bearing for every signed commit (the I115 lesson; a
  commit without it HANGS).
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`
  + `U=$(env | grep '^TART_' | cut -d= -f1 |
  grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par` (~40 s at this seat; the 150 s gate budget
  holds). Cache dir `t117cache/` (era-swapped — the t116 cache is stale for
  this iteration).
- The rig-bearing caps prefix (every battery/wire/restore leg): the fork
  override preamble FIRST; then the HERDR_*/detection scrubs + `env $H $V -u
  BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after
  each leg; SHORT out dirs only (`tmp/t117-<short>` — the pane-cut path-length
  hazard; a lane-seat s16 red is the recorded seat-path class).
- The restore probe boots the REAL `bin/tart` in tmux with a staged
  `env -i` pane env (HOME, PATH, TERM, COLORTERM, TART_IDENTITY=pi +
  PI_MODEL/PI_PROVIDER/PI_API_KEY/PI_API_BASE/PI_CONTEXT_WINDOW/PI_SUBAGENTS,
  TART_MCP_CONFIG to an absent path) against the suite's MockLLMServer
  (`-Itest`); the settle is the rig's quiet window (3 identical non-blank
  captures), the typed line is VERIFIED in the pane before Enter (the I83
  input-arming race), the request wait polls `request_count` (the
  NON-draining peek — `captured_requests` DRAINS the queue), and the teardown
  is the pid-tree KILL discipline.
- The v1.6.0 sources read at
  `build/pi-oracle-v1.6.0/packages/coding-agent/src/` — `core/tools/grep.ts`,
  `core/agent-session.ts`, and `packages/ai/src/utils/transcript.ts`,
  `packages/agent/src/agent-loop.ts`, `packages/coding-agent/src/core/sdk.ts`,
  `core/settings-manager.ts` (NEVER edit the worktree).

## Boundaries

- **May-touch — lane `core`** (8 paths, the frozen ```lanes fence is the
  contract): `lib/tart/tools/grep.rb`, `lib/tart/agent/session.rb`,
  `lib/tart/settings.rb`, `bin/tart`, `test/tools_test.rb`,
  `test/session_test.rb`, `test/settings_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** `lib/tart/print.rb` (print mode fenced end to end); the
  GEM and its lock (fast-llm 0.10.0 stands — `Gemfile`/`Gemfile.lock` move in
  NO lane this entry); `lib/tart/tools/registry.rb` (the restore slices in
  the launcher; Registry.build's contract unchanged); grep's
  `DESCRIPTION`/`PARAMETERS_SCHEMA` (the TOOLS digest `af3bf2d7…` byte-held);
  `lib/tart/agent/system_prompt.rb` (the rebuild rides its existing seam);
  `lib/tart/tools/support/truncate.rb` (the store gate reads its constants
  only); the compaction trigger arithmetic (`threshold_exceeded?`, the
  overflow trigger, `Compaction.prepare`, `Compaction::Settings`,
  `lib/tart/compaction.rb`); the rig, every scenario, the frozen gates'
  literals (BODY `d7bb1b19…`/TOOLS `af3bf2d7…`/params `d4cc39c6…`/the session
  goldens); `test/grep_deadline_test.rb`, `test/agent_loop_test.rb`,
  `test/print_test.rb`, `test/e2e_session_test.rb`, `test/compaction_test.rb`,
  `test/support/mock_llm_server.rb`, `lib/tart/version.rb` (the frozen-neighbor
  table, sha-held); every OTHER existing test def (the re-seat class is
  EXACTLY the two named pins); the wire/session golden literals.
- **Out-of-scope:** the gem-side anything; the named non-ported v1.6.0
  grep.ts rows (`--no-config`, the glob ./ strip + description, #11807's cwd
  spawn, the floor clamps — Grounds §3's deviation ledger); pi's `*`-pattern
  allowlist matching; pi's pending-registration arm; the 4 already-ported
  rows; the s5-wrap pair; validation shapes; pi-extensions; the deviations
  ledger; the backlog residue (CJK / sniffing / D-0.1); LaTeX (GATED, never a
  build item). No `git push` anywhere; no `gem push` (the owner's).

## Builder Report

### core

# I117 `grep-resume-restore` — lane `core` builder report

Branch `lane/I117-grep-resume-restore-core`, base `438fa57`. Frozen prompt:
`build/I117-grep-resume-restore-core/prompt.md` (333 lines, sha
`01788bd2a21990fc83937bd397cab14fabe1a6b95e02058bab2d72c88e158069`). Digest:
`notes/spec-digest-20261123T062630Z-grep-resume-restore.md`.

## PHASE 0 — spec-vs-reality check + the ONE adjudicated deviation

### Checks that came back SOUND (before any code)

- Base def counts on disk at `438fa57` (measured, `grep -c 'def test_'`):
  `test/tools_test.rb` 24, `test/session_test.rb` 35 (32 running — three I47
  pins sit below the stray `private` at the file's tail, confirmed by reading
  base `test/session_test.rb:629`), `test/settings_test.rb` 47. The gate wants
  28/39/49 and membership 1741 + 10 + 3 = 1754 — arithmetic holds.
- Every pi v1.6.0 citation verified against the oracle worktree
  (`build/pi-oracle-v1.6.0`): `grep.ts:70-76` decodeRgText (text else base64
  `bytes` force-UTF-8-scrubbed), `:168` `--context` rides the invocation, the
  `:172-190` pushLine/proof law (byte cap counts-not-stores, `outputBytes - 1
  <= DEFAULT_MAX_BYTES`, `limitHit`/`trailingContextEnd`, the proof match
  shown as context, finish on one-more-match), `:231/:276-302` the totals
  override + notices; `agent-session.ts:284-293/:562/:1907-1948`
  (`_restoreToolsFromTranscript` — "No recorded loadout: keep the current
  tools", `getCurrentTools` replay, modifiers on top); `transcript.ts:10-30/
  :58-66`; `settings-manager.ts:88-118` (`isToolModifier`/`getToolListError`
  literals/`applyToolModifiers`). The probe arm's port of each matches.
- The eight gate bodies present and byte-round-trip-verified by the spec at
  `/tmp/t117/gates117/*.cmd` (rehearsal: 3 GREEN / 5 declared-RED, each RED
  line quoted in the arch file).
- Base `test/session_test.rb` matches the re-seat context byte-for-byte: the
  `private` barrier sits above the three OpenStruct I47 pins; the latent
  assertion in
  `test_custom_message_replays_as_a_user_role_context_message` is mis-shaped
  as written (`[%i[user user], ["hi", "RECALL"]]` — a nested role-pair against
  `messages.map { [m[:role], m[:content]] }`); the re-seat to
  `[[:user, "hi"], [:user, "RECALL"]]` is the correct shape.
- `test_null_and_missing_content_tolerated_on_load`'s fixture (roles system/
  user/assistant with null content) re-seats exactly as the spec's re-seat
  class names it; the tolerance asserts ride the user/assistant arms.

### THE ADJUDICATED DEVIATION (supervisor ruling (B), PHASE 0 item 1)

**The frozen launcher-wiring letter contradicts the frozen invariant
"byte-identical default sessions".** The letter fixes
`default_tool_names = Settings.selected_tools(settings)` feeding the fast-path
condition `effective == boot_tools.keys`. Measured at the letter-exact arm
(the pre-verified probe branch `probe/t117` `cd7379b`, clean `HOME=/tmp/t117/
cleanhome`, worktree `build/t117probe`):

- `Settings.selected_tools(settings)` = `["read","bash","edit","write"]`
  (settings.rb:285-291, DEFAULT_TOOLS).
- The boot-built loadout's keys are `["read","bash","edit","write","subagent"]`
  — subagent merges LAST through `hooks.registered_tools`
  (`bin/tart:485` build_tools call + `lib/tart/tools/registry.rb:92` merge),
  because the I70 subagents gate defaults ON.
- So `effective == boot_tools.keys` is FALSE on EVERY default boot → the
  rebuild arm slices `effective`'s names only → **SUBAGENT_DROPPED=true** —
  the default interactive boot loses the subagent tool vs base `438fa57`, and
  the fresh-boot loadout record omits it.

Gate-blindness: every frozen rig boot stages `<PREFIX>SUBAGENTS=0`
(`gems/tui-split-rig/lib/tui_split_rig/runner.rb:627-631`, the I70 note "no
parity path rides the app default") and the restore probe stages
`PI_SUBAGENTS=0` — NO frozen gate can discriminate the two readings. The
discriminating instrument is the probe script `/tmp/t117/sa-probe.rb`
(reproduces the launcher's exact computation, lib-only):

```
cd build/t117probe && HOME=/tmp/t117/cleanhome env -u BUNDLE_GEMFILE \
  bundle exec ruby /tmp/t117/sa-probe.rb
# letter-exact arm: fast_path_hit=false … SUBAGENT_DROPPED=true
```

Ruling (supervisor, this session): the INVARIANT governs — build the
boot-default-names cure: `default_tool_names = tools.keys` (the BOOT-BUILT
loadout, read immediately after `build_tools` in `interactive()`), the
one-line change; everything else rides the reviewed probe arm byte-for-byte.
Under the cure the default fresh boot fast-paths (byte-identical including
subagent; the invariant is TRUE), and the fresh-boot loadout record pins the
default loadout INCLUDING subagent where applicable. Explicit/modifier/restore
paths compose identically under both readings (explicit overrides the base;
recorded deltas compose on the restored loadout; the restore probe's four
boots stage subagents off, so their outcomes are byte-identical either way).
Gate-equivalence is carried in the evidence below; any moved frozen gate
output would have been a new PHASE 0 item — none moved.

---

## RAW EVIDENCE (appended incrementally as legs run)

### Gate legs — hermetic + suite (run from the lane worktree, gates cwd-relative)

| leg | command | result | exit |
|---|---|---|---|
| grep-context | `/bin/sh /tmp/t117/run-gate2.sh /tmp/t117/gates117/grep-context.cmd <lane-wt>` | `GREP_CONTEXT_OK events=1 matched_file_reads=0 hostile=bounded proof=pi_limit_semantics` | 0 |
| loadout-record | same runner, `loadout-record.cmd` | `LOADOUT_RECORD_OK entry=pi_system_shape replay=converged persist=non_conversation wire_skip=1` | 0 |
| core-scope | same runner, `core-scope.cmd` | `CORE_SCOPE_OK touch_set=8 neighbors=15 tools_defs=28 session_defs=39 settings_defs=49 outside_repos=clean` | 0 |
| suite-par | same runner, `suite-par.cmd` | `ARM=core want=1754` / `CACHE_MISS key=438fa575ff07cc1ac60d3fa3e30b550a97a580aa.520c4224ab147be7.par-c1` / `COVERAGE_OK runs=1754 enum=1754` / `PARALLEL_OK runs=1754 assertions=12766 failures=0 errors=0 skips=5 workers=8 wall=38.7s` / `PARALLEL_LEG runner_wall=38s (budget 150s)` / `SUITE_PAR_OK arm=core want=1754 parallel_wall=38s` | 0 |
| resume-restore | same runner, `resume-restore.cmd` (tmux, ~1 leg) | `RESTORE_PROBE_OK boots=4 wire=[read,bash]->[read,bash,find]->[read,find]->[read,find] recorded=converged` | 0 |

The suite hit the declared membership **1754 = 1741 + 10 declared defs + 3 resurrected** on the FIRST run, 0F/0E/5S, wall 38.7 s (spec pre-measurement: 39.5–41.8 s).

### wire-golden — the BODY leg adjudicated as the recorded I105-F9 `<cwd>` seat class

At the lane seat the gate fails ONLY on the BODY literal (`FAIL wire-golden:
normalized message-body bytes moved`; TOOLS/params/session all hold). Proof
chain that the move is exactly and only the seat path:

1. Lane seat (first run): `BODY=7da2478c45eb3ae8ee85961cbd0cfb0a30cfbf00d47ebafee14ff9c94cfb9227`,
   `TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15` (byte-held), NBODY=1.
2. Seat-swap to `build/wt17` (a detached git worktree of this repo at 438fa57
   with the lane's 8 files copied over; created with `git worktree add
   --detach` — no branch ref, no commit): lane arm
   `BODY=39281619cee1f6a36c70d24a4377299e8952feb8cacabbb69fa77fe8a7f059e8`.
3. **Arm-swap control at the SAME wt17 seat**: the 8 lane files overwritten
   with base bytes (`git show 438fa57:<path>`; `git status --porcelain` = 0
   entries) → base arm BODY = `39281619…` — **IDENTICAL to the lane arm**. The
   lane arm (and the (B) cure) moves NOTHING on the wire body; the seat does.
4. Prefix-substitution proof: the wt17 body, normalized as the gate digests it
   and with the seat prefix `…/build/wt17` substituted by the canonical
   `…/repos/tart`, hashes
   `SUBSTITUTED_BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b`
   — **the frozen literal EXACTLY**. The only seat-dependent bytes in the body
   are the `<cwd>` row's seat prefix (`/Users/…/build/wt17/tmp/t117-wire/
   run-1/sandbox/tart` — the `<SBX>` gsub strips the sandbox tail, the seat
   prefix remains; the `<ORACLE_PKG>` gsub already normalizes the docs rows).
5. The remaining wire-golden legs, run explicitly at the lane worktree (the
   BODY check aborts before them in-gate):
   - params digest: `PARAMS=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30` (held);
   - session-golden probe: `SESSION_GOLDEN_OK` (exit 0).

Verdict: wire-golden = the recorded adjudication class exactly — one
occurrence, seat-swap-proven, arm-swap-proven, substitution-proven; the judge
re-proving at the canonical seat re-runs the frozen literal directly.

### The PHASE-0 ruling (B) observable — the default-boot subagent survival

Probe `/tmp/t117/default-boot-probe.rb` (one LIVE tmux boot of the real
`bin/tart` with the APP DEFAULT env — NO `<PREFIX>_SUBAGENTS` staging —
against the suite's MockLLMServer; the restore probe's settle/typed-line/
request_count/teardown discipline):

```text
DEFAULT_BOOT_OK wire=read,bash,edit,write,subagent recorded=read,bash,edit,write,subagent
PROBE_EXIT=0
```

At the delivered arm the default boot declares AND records the merged
subagent tool — the byte-identity invariant's observable. The rejected
letter-exact arm's transcript (probe branch `probe/t117` `cd7379b` at clean
HOME, script `/tmp/t117/sa-probe.rb`):

```text
selected_tools=["read", "bash", "edit", "write"]
boot_tools.keys=["read", "bash", "edit", "write", "subagent"]
effective=["read", "bash", "edit", "write"]
fast_path_hit=false
builtins=["read", "bash", "edit", "write"]
full.keys=["read", "bash", "edit", "write", "subagent"]
session_tools.keys=["read", "bash", "edit", "write"]
SUBAGENT_DROPPED=true
```

(The first sa-probe invocation without the clean HOME also exposed the
ambient-settings hazard: the operator's ~/.tart/settings.json rows
composed in — all subsequent probes stage an isolated HOME.)

### Gate legs — remaining

| leg | seat | result | exit |
|---|---|---|---|
| oracle-pins | space root | `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1` | 0 |
| battery-sweep (all 11 scenario legs + s9 ×3 cold) | lane worktree | s1–s10 + s9×3 all `ec=0 ok=true candidates=[]`; s5 `ec=1 ok=true candidates=["+ of 2100 lines]", "-"]` (the recorded BOTH-ARMS wrap pair, tolerated); **s16 `ec=1 ok=false`** — candidates are literally the lane seat's own path pane-cut at 120 cols: `"-/Users/eric/…/build/I117-grep-resume-restore-…", "+/Users/eric/…/build/I117-grep-resume-restore-cor"` | 1 (the s16 seat class) |
| s16 re-prove at canonical length | `build/wt17` (detached worktree, the LANE arm copied in — `git status --porcelain` = 8) | `s16_resize_wrap ec=0 ok=true candidates=[]` (twice: first on the base-bytes control copy, then on the lane arm — both clean) | 0 |

The lane-seat s16 candidate strings ARE the seat path (`…/I117-grep-resume-restore-…`
cut at the pane edge) — the recorded seat-path-length class, never an arm
failure; the canonical-length re-prove is clean. Battery verdict: **zero
screen movement on the arm** — 12/13 at the lane seat + s16 clean at
canonical length, matching the spec's delivered-arm adjudication exactly.

### Direct def-run proof (the 10 declared + 3 resurrected pins RUN and pass)

- `ruby -Ilib -Itest test/session_test.rb -n "/custom_message|tool_loadout|
  context_projection_skips|restore_slices/"` → `7 runs, 23 assertions,
  0 failures, 0 errors, 0 skips` — the three RESURRECTED I47 custom_message
  pins plus the four new #10785 pins, all running (they were 0-of-3 at base).
- `… test/tools_test.rb -n "/grep_context|overlapping_match|limit_notice|
  hostile_large/"` → `6 runs, 21 assertions, 0 failures, 0 errors, 0 skips`.
- `… test/settings_test.rb -n "/parse_tool_selection|
  resolve_session_tool_names/"` → `2 runs, 16 assertions, 0 failures,
  0 errors, 0 skips`.

### Final-state checks

- `git log --oneline 438fa57..` → empty (0 lines) — NO commits anywhere.
- Final porcelain: the 8 frozen touch paths modified + `?? t117cache/` (the
  gate-created era cache, inside the gate's own `^\?\? t[0-9]` tolerance).
- `test/session_test.rb`: 39 `def test_` on disk, ALL above the `private`
  barrier (line 759; only helpers below) — the three resurrected I47 pins at
  :646/:661/:674 + the four new #10785 pins at :689/:717/:735/:749.
- `lib/tart/agent/session.rb`: `persist_non_conversation` serves BOTH
  `append_tool_loadout` (:537) and `append_custom_message` (:558); no
  `persist_custom_message` remains.
- core-scope re-run at the FINAL tree state: `CORE_SCOPE_OK touch_set=8
  neighbors=15 tools_defs=28 session_defs=39 settings_defs=49
  outside_repos=clean` (exit 0).
- `build/wt17` torn down after the proofs (`git worktree remove --force`;
  `git worktree list` shows 0 wt17 entries).
- Gate-runner note (the digest's vacuous-heredoc hazard): every gate body was
  run through `/tmp/t117/run-gate2.sh` (de-indents the col-4 cmd body, runs
  /bin/sh from the given tree) and every GREEN verdict above is the gate's
  final SENTINEL line, not just the exit code.

### Delivered-arm summary

- Five declared-RED gates: **grep-context GREEN, loadout-record GREEN,
  resume-restore GREEN (four LIVE boots, first run, exact pre-measured wire
  sequence), suite-par GREEN (1754/0F/0E/5S, wall 38.7 s), core-scope GREEN**.
- Standing guards: **oracle-pins GREEN; wire-golden TOOLS/params/session
  EXACT with the BODY leg the recorded I105-F9 `<cwd>` seat class
  (arm-swap-proven byte-identical to base at the same seat;
  prefix-substitution-proven `d7bb1b19…` EXACT)**; battery **zero screen
  movement** (s16 the recorded lane-seat class, re-proven clean at canonical
  length on the lane arm).
- The ONE adjudicated deviation (supervisor ruling B) is in bin/tart's
  `default_tool_names = tools.keys` — documented above with both arms'
  transcripts.

STATUS: COMPLETE_WITH_CONCERNS — the shipped arm is the supervisor-ruled (B)
cure for the default-boot subagent drop (the frozen launcher-wiring letter
contradicted the frozen byte-identity invariant; both transcripts recorded
above for the judge). Every frozen gate holds; wire-golden's BODY red at any
non-canonical seat is the recorded seat class (proven, not assumed); the
battery's s16 red at the lane seat is the recorded seat-path-length class
(canonical-length re-prove clean). Concerns: (1) the (B) deviation is the
lane's one letter-level change — the closing verdict must carry it as its
headline adjudication per the supervisor's binding conditions; (2) the
subagents-on interactive boot path is exercised by NO frozen gate (the
rig stages SUBAGENTS=0 on every parity boot) — the default-boot probe
(/tmp/t117/default-boot-probe.rb) is the only discriminating instrument and
the judge should re-run it first-hand; (3) build/wt17 scratch worktree was
torn down after the proofs (metadata pruned via worktree remove).

## Verdict

- **Disagreement rulings** — ONE PHASE 0 disagreement raised (the adjudicated deviation), ruled ACCEPT; every sound-check ratification recorded.

  **D-1 THE (B) BOOT-DEFAULT-NAMES CURE — ACCEPT.** The frozen launcher-wiring letter's fast-path mechanism (`default_tool_names = Settings.selected_tools(settings)` feeding `effective == boot_tools.keys`) contradicts the Specification's OWN frozen invariant "byte-identical default sessions": the I70 subagents gate defaults ON, merging the `subagent` tool into the boot loadout through `hooks.registered_tools` but NOT into `Settings.selected_tools` (DEFAULT_TOOLS = read,bash,edit,write), so the letter-exact condition is FALSE on EVERY default boot and the rebuild arm slices the subagent tool out of the default session. Judge re-ran the probe FIRST-HAND at BOTH arms, LIVE (real `bin/tart` in tmux over the suite's MockLLMServer, app-default env, NO `PI_SUBAGENTS` staging, staged HOME, the I83 typed-line discipline): the letter-exact arm (a scratch detached worktree at `438fa57` + the lane's 8 files + the ONE line reversed) reads `WIRE_TOOLS=[read,bash,edit,write]`, `RECORDED_TOOLS=[read,bash,edit,write]`, `SUBAGENT_DROPPED=true`; the shipped (B) arm reads `WIRE_TOOLS=[read,bash,edit,write,subagent]`, `RECORDED_TOOLS=[read,bash,edit,write,subagent]`, `SUBAGENT_DROPPED=false` — the byte-identity invariant's observable. **The INVARIANT GOVERNS the letter** — the I109-F1/I111 lineage's standing law (a frozen letter's mechanism read so as to contradict a frozen invariant is a letter-authoring defect; the invariant names the letter's own intent and governs, the deviation recorded, never silently applied): the letter's fast path exists ONLY to serve "byte-identical default sessions," and only the (B) reading delivers it. **Gate-equivalence verified** (BRIEF §8's exact-parity bar): every frozen gate stages subagents=off (the rig's `<PREFIX>SUBAGENTS=0` on every parity boot; the restore probe's `PI_SUBAGENTS=0`), so the two readings collapse on every frozen gate output — judge-run cold: all five declared-RED gates GREEN with byte-exact sentinels, wire TOOLS `af3bf2d7…`/params `d4cc39c6…`/SESSION_GOLDEN_OK exact, and the (B) one-liner is the arm's ONLY delta vs the pre-verified probe branch `cd7379b` (judge diffed all 8 files: seven byte-identical, `bin/tart` differs by exactly the one line + its citation comment). The builder's deviation discipline is the model: escalated in PHASE 0 with both arms' transcripts, supervisor-ruled, never silent.

  **Sound-check ratifications** (PHASE 0 items that came back clean, judge spot-verified): base def counts 24/35(32 running)/47 and the 1754 arithmetic hold; the pi v1.6.0 citations verified (judge re-read `getToolListError`'s literals in the oracle — the port's two error strings are byte-exact); the latent mis-shaped I47 assertion (`[%i[user user], ["hi", "RECALL"]]` against a pair map) correctly re-seated to `[[:user, "hi"], [:user, "RECALL"]]`; `parse_tools_flag` byte-held (judge diffed the function: IDENTICAL); the ambient-settings hazard (operator `~/.tart/settings.json` composing into probes) cured by staged-HOME discipline — carried forward.

- **Frozen OQ rulings.** **OQ-1 RATIFIED** — membership 1754 = 1741 + exactly the 10 named defs + the 3 named resurrected defs; judge re-ran all 15 defs directly (7/23, 6/21, 2/16 assertions, all 0F/0E/0S) and the suite cold (`PARALLEL_OK runs=1754 failures=0 errors=0 skips=5 wall=38.7s`, `COVERAGE_OK 1754/1754`); no other membership move (def counts 28/39/49 pinned by core-scope, cold PASS). **OQ-2 RATIFIED** — the resurrection is REAL: judge proved the three I47 custom_message pins dead at base (`test/session_test.rb` @ `438fa57`, `-n /custom_message/` → **0 runs, 0 assertions**) and alive at the delivered arm (3 of the 7 def-run greens); the `private` barrier moved below every `test_` def (39 defs, all public; helpers only below), the OpenStruct→FakeMsg Struct rewrite correct (OpenStruct left Ruby 4.0's default gems — the pins were doubly dead), the one re-seat correct — the I105 silently-dead-tests class, second instance, cured in-lane with the defect recorded in Grounds §2. **OQ-3 RATIFIED** — the session-format addition is pi's recorded shape: the system-message `toolsAdded`/`toolsRemoved` tool-delta entry (pi's empty-list-omitted shape, content `""`, full declarations), non-conversation-bearing (the loadout record never opens a session file alone — `persist_non_conversation` shared with the custom-message arm), fork-copied verbatim, the replay law (toolsRemoved deletes then toolsAdded sets, entry order), the fork DELTA convergence, and the context projection's system skip (the record never seeds the wire — zero new wire surface; judge-run loadout-record gate GREEN + the `test_null_and_missing_content_tolerated_on_load` re-seat is exactly the two named pins). **OQ-4 RATIFIED** — print mode fenced end to end: `print.rb` sha-held (core-scope neighbor table), `parse_tools_flag` byte-identical, the print-only abort list correctly drops only `--tools`, the print `--resume` no-restore boundary recorded as the sanctioned deviation (pi's print mode restores), and the one in-fence improvement (mixed plain/modifier `--tools` now aborts cleanly with pi's literal where it previously crashed with a backtrace — print mode never accepted such lists; no existing caller moves). **OQ-5 RATIFIED** — the plan-closure arithmetic (§5) is honest: 11/11 (see the closure record below).

- **Acceptance Criteria integrity** — frozen sections untouched since freeze `4313ed6` (the freeze→HEAD diff is Builder-Report-append only; `architect verify grep-resume-restore`: (a) PASS, (b) PASS — `git log 438fa57..` empty at the lane worktree, (c) PASS; (d) FAIL = the tolerated untracked `t117cache/` era-cache class — judge verified the porcelain: exactly the 8 TRACKED paths modified, all inside the frozen touch set, `t117cache/` the only untracked entry).

  | AC# | Raw result | Brief § | Verdict |
  |-----|------------|---------|---------|
  | AC1 | `GREP_CONTEXT_OK events=1 matched_file_reads=0 hostile=bounded proof=pi_limit_semantics` (judge-cold at the lane worktree) | §8 | **PASS** |
  | AC2 | `RESTORE_PROBE_OK boots=4 wire=[read,bash]->[read,bash,find]->[read,find]->[read,find] recorded=converged` (judge-cold, four LIVE boots) | §8 | **PASS** |
  | AC3 | `LOADOUT_RECORD_OK entry=pi_system_shape replay=converged persist=non_conversation wire_skip=1` (judge-cold) | §8 | **PASS** |
  | AC4 | Lane-seat BODY red = the recorded I105-F9 `<cwd>` seat class; judge staged the LANE arm at the canonical seat: `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`, SESSION_GOLDEN_OK) | §8 | **PASS** |
  | AC5 | `SUITE_PAR_OK arm=core want=1754 parallel_wall=38s` — 1754/0F/0E/5S, membership exact, wall ≪ 150 s | §8 | **PASS** |
  | AC6 | Lane-seat s16 red = the recorded seat-path-length class; judge re-proved the FULL frozen battery at a canonical-length seat: `BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only` (13/13, s16 `ec=0 candidates=[]`) | §8 | **PASS** |
  | AC7 | `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1` (judge-cold) | §8 | **PASS** |
  | AC8 | `CORE_SCOPE_OK touch_set=8 neighbors=15 tools_defs=28 session_defs=39 settings_defs=49 outside_repos=clean` (judge-cold; gem + lock unmoved) | §8 | **PASS** |

  Judge spot-verification beyond the gates: the full 8-file diff read against the Specification's intent — grep's event consumption is pi's `:172-190` shape (terminator-strip sanitize, per-line truncation, the store gate `output_bytes - 1 <= DEFAULT_MAX_BYTES` with every row COUNTED, `format_block`/`file_lines` DELETED with the `(unable to read file)` arm, `decode_rg_text`'s base64 bytes arm, the counted-totals override reproducing today's content-based values, the three notice literals, `--context` only when > 0, DESCRIPTION/PARAMETERS_SCHEMA untouched → TOOLS digest byte-held); session's entry/replay/skip/persist law; settings' selection law with pi's exact `getToolListError` literals and the EMPTINESS guard (`recorded: []` pinned — the measured zeroing defect); the launcher's DELTA record (added = effective − replayed, removed = replayed − effective, appended once, nothing when the replay matches) and the effective-ORDER Hash slice with unknown names dropped (pi's ignored-names law). The standing fixtures' grep block bytes byte-identical under the raising `File.read` stub; the hostile 24MiB probe bounded with no limit/cap notices.

- **Iteration** — **CONTINUE** (and with it the pi-1.6-repin plan CLOSES). The single decisive reason: the diff vs the Specification is faithful at every frozen AC — both #9276 and #10785 landed exactly pi v1.6.0's semantics with byte-held goldens, zero screen movement, and the ONE letter-level deviation (B) is the invariant-governs cure, judge-proven LIVE at both arms with gate-equivalence verified.

- **THE PLAN-CLOSING RECORD (the eleven-item mapped-surface ledger RETIRES; the pi-1.6-repin plan `notes/plan-20261123T030434Z-pi-1.6-repin.md` is CLOSED on this verdict).** Final tally, 11 of 11: **4 ALREADY-PORTED (free)** — #10868, #11058, #12066, #12062; **7 closed by work** — #10741 + #10995 + #11843 (I115, the gem lane), #10799 + #9512 (I116), and #10785 + #9276 (THIS entry) — **0 standalone remain**. The REPIN program (BRIEF §8) is complete end to end: the parity oracle stands at v1.6.0 (`faac58588`, local-only worktree, retirement byte-stable at `abe508e1b`), the wire goldens hold at the PATH-NORMALIZED literals, and the suite carries 1741→1754 with every port pinned. **Standing owner-gated deviation: LaTeX rendering** (I114's owner ruling — sanctioned, never a build item, reopened only on owner pain). **Named backlog residue carried forward (owner-priced, measured-zero):** the CJK bare-URL stop (markdown), image dimension sniffing (terminal-images), the I112 D-0.1 height-cap gap (the `calculate_rows` reservation carries no height cap — worst-case cosmetic), and the **wire-golden normalized-literal law now STANDING** (the `<ORACLE_PKG>` PATH-NORMALIZED digester + `d7bb1b19…` at the canonical seat; the non-canonical-seat `<cwd>` red and the lane-seat s16 red are the recorded adjudication classes — re-prove at the canonical seat/length, never amend a frozen gate). Post-integration owner checkpoint unchanged: push `project/ratatui-event-fd-seam`, land PRs jetpks/RatatuiRuby#1 + jetpks/tart#31; the gem sequence stands repo-main == published == tart-locked at 0.10.0. The next spec belongs to a NEW owner plan; there is no next entry.
