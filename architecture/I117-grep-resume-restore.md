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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section grep-resume-restore specification --from <file>`. -->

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
# writes each into space.yaml (name, repo, touch_set); `architect provision grep-resume-restore`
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
