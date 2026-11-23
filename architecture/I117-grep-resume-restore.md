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
`architect rehearse grep-resume-restore` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze grep-resume-restore` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse grep-resume-restore` — before the freeze, while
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
subsection per lane. A copy is written to build/I117-grep-resume-restore-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section grep-resume-restore prompt --append --lane <lane> --from build/I117-grep-resume-restore-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I117-grep-resume-restore-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence grep-resume-restore --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section grep-resume-restore verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify grep-resume-restore`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
