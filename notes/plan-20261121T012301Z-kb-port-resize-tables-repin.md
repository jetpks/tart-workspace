# Plan — kb-port-resize-tables-repin (KB tool fixes upstream, full resize re-wrap, GFM tables, then the pi-1.6.0 pin decision)

Operator plan 2026-11-21 (owner rulings in `/architect-discuss`, same session;
markdown-scope revisal later the same session; test-philosophy and
gate-economy rulings also 2026-11-21; **concurrency law 2026-11-21
(PR-#28 review — ENTRYs 5–6 are its rework)**). Ten
**Execution order (owner ruling 2026-11-21 concurrency-first; amended
2026-11-22 with ENTRY 11): ENTRY 5 → ENTRY 6 → [PR #28 re-review] →
ENTRY 4 (I105 parked-frozen, unbuilt — on unpark it re-rehearses at the
then-current base per the I95 cold law) → ENTRY 11 → ENTRY 7 → ENTRY 8 →
ENTRY 9 → ENTRY 10.**

**LANDED 2026-11-22: PR #28 merged to main (`c50b32d`) after owner
review — the Wake Data consolidation, the CI linux trilogy (ESRCH
pidfd TOCTOU, procps pgrep self-match, MCP handshake budget), the
parallel-only CI (14-24min serial → 1m25s legs), the 3.4.13 security
pin, and the ratatui thread-affinity platform guards. The concurrency
rework era is closed; I105 unparks at base `c50b32d`.** ENTRYs worked in order within that ruling;
ENTRY 10 is deliberately LAST (owner ruling: the
near-term queue ships first — including the two test-infrastructure entries
and the two concurrency-law rework entries that pay for every iteration
after them; the 1.6.0 work is a likely rabbit hole and starts only after
they land). Repos in scope: **tart** (ENTRYs 1–9),
**pi + fast-llm + pi-extensions** (ENTRY 10 — measurement/reference until
its Phase B decision).

**First tart-driven loop.** The driver runs from the tart harness: spec/judge are
fresh subagent spawns on the `~/.tart/agents/architect-{spec,judge}.md` playbooks
(frontmatter pins zai/glm-5.3 · high, matching architect.yaml). **Owner
ruling 2026-11-22 (the I108 dispatch correction): builders are tart
subagents TOO — `architect dispatch` is RETIRED from the tart harness.**
Its detached pi spawn is invisible to `architect looplog` from this seat
and off the subagent tend/notify path (the I105 drive already ran the
builder as a subagent — the "canonical dispatch" letter was dead in
practice). The spawn pins the model explicitly (zai/glm-5.3-flash · high,
per architect.yaml — the builder playbook frontmatter's non-flash pin is
stale; the spawn pin overrides). Discipline the CLI dispatch used to
enforce is carried by the playbook + the task letter (never-commit,
incremental report) and audited post-flight (the empty `git -C <worktree>
log <base>..` check). Superseded letter, kept for the record: builders
ride the canonical `architect dispatch` path unchanged (guard injection,
run.jsonl streaming, looplog/cost accounting all intact). If any tart-side driving mechanic
misbehaves, the escalation path is the normal one — park it, don't improvise
around it.

## Standing context (every spec reads this)

- **Verification gates (tart).** Canonical suite: `bundle exec rake test` at
  `repos/tart` (the parallel `TART_TEST_JOBS` path is additive, I84; the frozen
  gate literal stays `rake test`). Cold-suite expectations at base: ~1611 runs /
~11545 assertions / 0F / 0E / **exactly 5 skips** (the known 5S — a 6th skip is a
  finding). Parity battery: the pty rig scenarios s1–s10 + probes,
  `WIRE_BODIES_OK` + `SESSION_GOLDEN_OK` pins — exact commands in the latest
  `notes/spec-digest-*.md` (I101's digest is the freshest handoff; carry its
  conventions forward).
- **Owner law — parallel-only suite (2026-11-22).** Serial suite runs
  are RETIRED everywhere — local batteries, judges, CI. The parallel
  runner (`rake test:par`) is the single suite shape; the I103/I104-era
  serial-canonical arm is dead. (CI switched in `232eae0`.)
- **Owner law — fork discipline (2026-11-22).** The RatatuiRuby fork is
  `jetpks/RatatuiRuby` (default branch `stable`). NEVER push issues or pull
  requests to the UPSTREAM repo — that is the owner's sole prerogative.
  Branches and PRs go ONLY to the jetpks fork. (Same shape as the
  io-event#240 no-posts rule: upstream engagement is owner-only.)
- **Owner law — concurrency model (2026-11-21, PR-#28 review).**
  Async/Fibers are the project's concurrency model, essentially
  exclusively. Mutexes are defensible ONLY with a named, specific
  reentrancy concern. ConditionVariables and Threads are NOT viable
  strategies in product code (`lib/`). Tools must be idiomatic Ruby
  (stdlib/eco idioms — Open3/popen, async-native process waits — not
  hand-rolled process-management machinery). minitest's own parallel
  executor is framework machinery, exempt. **This law retroactively
  rules much of I102's grep port and I103's seam/belt primitives not
  viable as shipped** — ENTRYs 5–6 rework them; the standing PR branch
  (`project/test-infra-trilogy`, PR #28) absorbs the corrections and the
  owner re-reviews.
- **Owner law — tests measure the thing (2026-11-21).** Wall-clock
  synchronization budgets in tests are a defect class, not a technique (the
  measured surface: 170 `wait_until` walls / 21 files + 173 bare sleeps;
  ENTRY 2 eliminates them). Gate economy is a first-class concern (ENTRY 3):
  every frozen gate earns its wall time. **Erratum 2026-11-21 (finding
  `notes/finding-20261121T2330Z-*`):** the day's deterministic LauncherSmokeTest
  failures were an ambient `TART_*` env leak from the driver seat (I41 loadout
  env beats the staged mock in test-booted TUIs; scrubbed delegate children
  pass), not machine load — load may widen wall windows but was never the
  deterministic mechanism.
- **Base state.** `repos/tart` sits on the owner's standing PR branch —
  now `project/test-infra-trilogy` @ `438d70f` (renamed from the stale
  `project/schema-seam-parity` 2026-11-21 when the owner ordered the PR;
  **PR #28 open, owner reviewing**). Per-iteration integrate squashes the
  lane onto the checked-out branch and resets it to the integrated base
  (the I98–I104 convention; PRs #24/#26/#28 precedent). After landing, the
  owner may re-rename. **No push, no `gh` beyond owner-ordered PR steps** —
  the owner lands PRs. **Owner delegation 2026-11-22 (I108 session): after
  I108 lands, the DRIVER merges the then-open PR #29 itself** (matching
  PR #28's merge method), **then continues the queue without waiting** —
  ENTRY 11 → ENTRY 7 → ENTRY 8 → ENTRY 9 → ENTRY 10, per the amended
  order. Post-merge integration-branch convention for subsequent entries:
  follow the PR-#28 precedent (fresh standing branch off landed main).
- **The KB fork (ENTRY 1's source).** Reference checkout:
  `/Users/eric/architect/spaces/20261110-knowledge-builder/repos/tart` @
  `1ddf091` on branch `project/knowledge-builder`. Shared fork point with our
  main: `229a986`. The port is **content-level against the KB diff
  `229a986..1ddf091`** — never merge or cherry-pick (KB history interleaves the
  graph tool everywhere).
- **The parity oracle.** `repos/pi` checked out on branch `oracle-v1.1.0` = tag
  v1.1.0 (the standing 2026-10-17 ruling: the rig oracle is the pinned clone;
  the system pi is never downgraded). ENTRYs 1–9 target this pin. ENTRY 10
  measures the distance to v1.6.0 (a `git fetch origin` is required first — the
  clone's origin/main predates v1.6.0).
- **Process carry-ins (binding).** Lane prompts carry the lane name + explicit
  touch/must-not lists and embed ONLY that lane's spec section (I26). Gate
  bodies are pre-verified cold before `architect rehearse`; RED is the healthy
  pre-freeze verdict (I95/I96 law). The known lane-worktree layout artifacts
  (s9 exit-1 at depth, wire-bodies path binding) are judged by the
  canonical-path re-prove — never amend the frozen gate (I36/I46/I51 precedent).
  Parallel-sibling scope gates cut from the pre-iteration integrated tip
  (I28/I29). Builders never commit; the judge's post-flight
  `git -C <worktree> log <repo-base>..` is the authoritative proof.
- **Post-landing follow-ups (deliberately outside the loop).** (1) The owner
  lands each PR. (2) After ENTRY 1 lands, the KB space's tart fork rebases onto
  the new main (owner-side; keeps graph work building on the shared fixes).
  (3) After ENTRY 10 Phase B, the BRIEF §8 decision log gets the pin ruling.
  (4) **I102 post-integrate re-gate — RESOLVED 2026-11-21 by evidence**
  (`notes/narrative-20261121T2350Z-*`: the battery is era-pinned and not
  re-runnable at successor tips without drift-by-construction; the
  integration-soundness question is answered by the env-leak finding +
  green successor-tip runs; narration closed there).
- **Markdown scope ledger (owner revisal 2026-11-21, rounds 2+3).** The I68
  frozen exclusion list ("tables, setext headings, autolinks `<…>`, images,
  OSC-8 hyperlinks, latex") is fully consumed: tables + task checkboxes +
  setext headings + autolinks → ENTRY 7; OSC-8 hyperlinks (incl. the I18
  tool-path cut) → ENTRY 8; terminal images (kitty family incl. ghostty +
  iterm2, per pi's own detection matrix) → ENTRY 9; **latex CUT to backlog**
  (priced again only if the ENTRY 10 triage makes it free). Link titles
  ACCEPT-AND-IGNORE → ENTRY 7 (owner ruling round 4: parse the titled form,
  render the link, never print the title). Terminal-image scroll lifetime:
  erase/redraw ruled IN (ENTRY 9).
  Standing deviations REAFFIRMED by owner: CommonMark delimiter-run predicates
  KEPT (the I72 fast form — already the shipped law, no action); codespans
  line-bound KEPT; streaming-markdown-live-region SKIPPED (owner: the
  presentation layer makes it low-value); BRIEF §5 width padding stays
  PARKED (owner: still hates it).

## ENTRY 1 — iteration `kb-upstream-port` (repo: tart, 1 lane `core`)

**Objective.** Bring the general tool-calling robustness work from the
knowledge-builder space's tart fork upstream: fewer failed tool calls, no
crashed/wedged calls, better refusal pedagogy. Owner ruling: the null-optional
compaction PORTS (explicit `param: null` ≡ omitted key — intentional behavior
change on the I43 validation seam; fewer failed tool calls is the better
experience). The graph tool and everything it dragged in stays in KB.

**Grounds to read.** The KB diff `229a986..1ddf091` at the reference checkout
(path above) — bring-list: `lib/tart/tools/read.rb` (zero-byte read = empty
content, not a beyond-EOF refusal), `lib/tart/tools/support/mime.rb`
(nil-tolerant sniff; `File.binread` nil on 0 bytes), `lib/tart/tools/grep.rb`
(rg deadline watchdog: pgroup spawn, time-based TERM→KILL escalation, bounded
reaps, `TOOL_TIMEOUT_S` env, `ToolTimeout` teaching refusal),
`lib/tart/tools/safe_execute.rb` (`ToolTimeout` class + verbatim `{error:}` arm;
CLI-flag hint on unknown-keyword validation errors; `optional_properties` +
null-optional compaction), `lib/tart/tools/edit.rb` (legacy single-edit
oldText/newText shape under BOTH key spellings + canonical-shape DESCRIPTION);
tests `mime_guard_test.rb`, `grep_deadline_test.rb`,
`safe_execute_binding_test.rb`, `null_compaction_test.rb`, `edit_fold_test.rb`
(adapt to this tree). **Leave-list (frozen):** `graph.rb` + `graph_tool_test.rb`;
the registry/`TOOLS_UNIVERSE` "graph" entries; sqlite3 deps (Gemfile, gemspec,
lock); ALL web_fetch corpus-URN/index work; the subagents-profiles graph test
bit; KB's CHANGELOG bullet.

**Acceptance direction (spec refines into frozen AC).** Content-level port
onto this main; full suite green with the five test files adapted; a gate
proving zero `graph`/`sqlite3`/`kb:src` leakage into the tree (lib + tests +
Gemfile/gemspec/lock); null-optional compaction lands with an AC that
enumerates any existing validation golden pinning explicit-nil refusal and
updates it with the ruling recorded; the grep watchdog's constants preserved
as-shipped (120 s default, `TOOL_TIMEOUT_S` override); fresh upstream
CHANGELOG "Unreleased" entry describing the port (no graph mention).

**Constraints.** I43/I94/I97 frozen surfaces otherwise byte-intact; no new
runtime deps; no KB git-history imports; the KB checkout is read-only
reference. Wire/session goldens: the wire-adjacent tools (read/mime/grep/edit)
are response-body-side — `WIRE_BODIES_OK`/`SESSION_GOLDEN_OK` must stay green
unchanged.

## ENTRY 2 — iteration `test-determinism` (repo: tart, 1 lane `core`)

**Objective.** Owner law 2026-11-21: tests measure the thing under test;
synchronization by wall-clock budget is a defect class. Eliminate the
timing-wall family from the suite. Measured surface today: **170
`wait_until` calls across 21 files** (a hardcoded 5 s monotonic deadline +
5 ms poll, `test/test_helper.rb:11-19`) plus **173 bare `sleep`s**. Two live
flakes prove the cost:
`LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint`
(load-sensitive — base-red reproduced 2026-11-21 under concurrent machine
load: the 5 s budget expires before the condition under test runs its
course) and the D9-adjudicated `session_succession_test` teardown leak
(process-global `Subagents.current_manager` never nil'd — 2/5 cold shuffles
red, seed-deterministic; the owner-routed one-liner lands HERE as a real
fix, not a gate retry law). **Gate shape (binding, mirrors D9):** this
entry's own suite gates run on a contended machine — they carry a
one-known-retry law for the load class (retry on fresh shuffles ONLY when
every failure is exactly
`LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint` /
`work condition never satisfied`; anything else fatal immediately); the
entry's deliverable removes the class, after which the law is dead letter.

**Grounds to read.** `test/test_helper.rb` (the wait_until wall);
`rg -n 'wait_until|sleep' test/` census (the spec re-runs it — classify every
site); the 21 caller files (heavy: TUI/session/subagent suites); the two
flakes' mechanisms (driver note `notes/driver-20261121T0635Z-*`, the I102
verdict's D9 record); how the objects under test expose state today
(`lib/tart/tui.rb` session surface, subagents manager, MockLLMServer) —
the deterministic-seam shapes come from these.

**Acceptance direction (spec refines into frozen AC).** Every wait_until /
sleep site classified and dispositioned: (a) synchronization walls hiding an
observable event → replaced by a deterministic seam (event hook, latch,
condition variable, or injected clock — additive observability only, each
lib change enumerated and reversible); (b) genuine timing letters (debounce,
animation, watchdog windows the test MEANS to time) → declared with
rationale and made load-tolerant or explicitly flake-guarded; (c) the two
live flakes get root-cause fixes — a wider budget is NOT a fix under the
law. Full suite green 0F/0E with skip count unchanged; a load probe
(suite leg run concurrent with a synthetic load leg) green N/N cold; all
goldens/wire/session pins byte-held.

**Constraints.** Production code changes are additive observability seams
only — no behavior change, each listed in the spec; frozen I43/I94/I97
surfaces byte-intact; no new deps; after this entry the D9 retry law's
underlying class should no longer occur (the law stays on the books for
history).

## ENTRY 3 — iteration `gate-velocity` (repo: tart, 1 lane `core`)

**Objective.** Owner ruling 2026-11-21: long gate runs are killing momentum —
rethink the testing/gate strategy by measurement, not preference. Measured
today (I102): one iteration ≈ 5–6 full serial suite legs (rehearsal
absent+delivered, judge absent+delivered, post-integrate) × ~260–290 s ≈
**22–29 min of serialized suite wall**, on top of pins/defects/wire/session
arms — before any human latency. **Gate shape (binding, mirrors D9):** same
one-known-retry law for the LauncherSmokeTest load class applies to this
entry's suite-measurement gates (measurements run on a contended machine;
retry only when every failure is exactly that class).

**Grounds to read.** I84 (`architecture/I84-parallel-test-runner.md` — the
measured base, the 8-way probe with exact per-worker shard counts, the
minitest worker mechanics, the interference audit) and its landed runner
(`Rakefile` `tart:parallel`, `test/support/parallel_runner.rb`,
TART_TEST_JOBS); the I102 gate transcripts under `build/gate/` (arm-by-arm
wall times, both invocations); the runner's per-gate timeout defaults
(space-architect gem, `gate_evaluator.rb`); D9's retry economics.

**Acceptance direction (spec refines into frozen AC).** Levers, each
measured cold before freezing: (a) **promote I84's parallel runner** to a
first-class gate path — re-audit interference at the current base (1650
runs; new files since I84) and require serial/parallel result equivalence
(runs/F/E/S identical) at base and delivered arm; ENTRY 2 is its
precondition (parallel workers reorder and load exactly what timing walls
cannot survive); the serial `rake test` literal stays canonical wherever a
golden pins it; (b) **absent-arm caching**: the absent arm re-runs a
by-construction-frozen base tree — within a session, if base sha and
tree are unchanged, reuse the transcript (the spec freezes the
invalidation law); (c) **single-lane post-integrate re-gate goes
conditional**: a tree-identity proof (squash of the judged diff onto the
same base) replaces the re-run unless multi-lane or the tree differs;
(d) per-arm wall budgets measured and declared. (e) **the driver-env leak
fix** (finding `notes/finding-20261121T2330Z-*`): test_helper's TUI boot
scrubs/pins the `TART_*` namespace the way HOME is already pinned — the
launcher listing test is green from ANY seat (driver included), making
the driver a first-class gate runner; the LauncherSmokeTest retry class
is then dead letter. Success: per-iteration
gate wall **≥ 2× reduction with zero coverage loss** (same tests, same
adjudication laws, D9 unchanged).

**Constraints.** The pty rig battery (s1–s10 + `WIRE_BODIES_OK` +
`SESSION_GOLDEN_OK`) untouched; every changed gate literal pre-verified cold
(I95/I96); goldens byte-held or explicitly re-pinned with the ruling
recorded; no new deps.

## ENTRY 4 — iteration `resize-reweave` (repo: tart, 1 lane `core`)

**Objective.** Close the owner's live-run complaint: after a window resize,
transcript content stays at boot width and overflows off the right edge (the
composer already reflows). pi re-renders from raw content at the current width
every frame — full re-wrap on SIGWINCH is pi parity (BRIEF §8), not a tart
invention. This completes the sweep I56 deliberately deferred (Grounds §6:
"tool blocks / the compaction panel / the resource sections stay boot-width —
an inconsistent half-state").

**Grounds to read.** `lib/tart/render/transcript.rb` — `MarkedRegion`
(builder + `resize_live`), `rebuild_live_expandables`, the pre-wrapping enqueue
family (`enqueue_message`/`enqueue_scrollback`/`push_expandable`) that discards
raw content; `lib/tart/render/chat.rb` — `handle_resize`, the `@resize_dims`
compose latch, `viewport_width`; pi `packages/tui/src` render-from-source
architecture for the parity framing. The I56 iteration file
(`architecture/I56-resize-layout.md`) for what the half-state froze.

**Acceptance direction (spec refines into frozen AC).** Every scrollback item
becomes width-rebuildable (extend the builder discipline to all push sites —
messages + reasoning, user echoes + skill panels, tool blocks, bash blocks,
compaction panel, resource sections); SIGWINCH triggers ONE full sweep at the
latched dims; shrink → all rows re-wrapped to the new width, nothing clipped;
grow → re-wrap; ctrl+o toggle arithmetic correct after resize (start/size
under delta); viewport offset clamped on shrink; rebuild once per winch, never
per frame. Fixed-width behavior byte-identical: goldens + s1–s10 +
WIRE/SESSION pins cold and unchanged (resize never fires at constant width —
this is the no-regression proof).

**Constraints.** No per-frame re-render architecture change (materialized rows
stay; rebuild on winch only); the already-correct editor/composer seam (I56)
untouched; scope gates cut from the pre-iteration integrated tip; the s9
lane-worktree layout artifact judged by canonical-path re-prove.

## ENTRY 5 — iteration `grep-idiomatic-async` (repo: tart, 1 lane `core`)

**Objective.** Owner ruling 2026-11-21 (PR-#28 review): the grep tool is
not idiomatic Ruby, and Threads are absolutely not viable in a tool.
Reimplement `lib/tart/tools/grep.rb` as idiomatic, async/fiber-native
Ruby: no Threads, no hand-rolled watchdog/reap machinery — stdlib/eco
idioms (Open3 or spawn + the reactor's process wait; the deadline as a
fiber timer; TERM→KILL escalation via timers, not watcher threads).
Behavior contract preserved: the `TOOL_TIMEOUT_S` env (120/2/5
as-shipped), the verbatim `ToolTimeout` teaching refusal bytes, the
exit-status pedagogy, and every frozen grep test's observable outcome
(tests may be re-authored idiomatically but their assertions' intent is
frozen).

**Grounds to read.** The socketry/async gem family, cloned locally at
`~/architect/src/github.com/socketry/` (owner-provided 2026-11-21 — the
real source for async-native process idioms, fiber timers, and the
reactor's process-wait mechanics; cite file:line from these clones);
`lib/tart/tools/grep.rb` (the current watchdog —
what to replace); `lib/tart/tools/safe_execute.rb` (the `ToolTimeout`
arm — stays byte-identical); how tool calls execute today (fiber
context? the reactor's process-wait surface — ground it precisely);
async-ecosystem process idioms (`Async::Process`, `IO.pipe` + popen,
`Process.spawn` opts incl. `pgroup` — a spawn option is not a thread);
`test/grep_deadline_test.rb` (the frozen outcomes); the concurrency law
(standing context).

**Acceptance direction (spec refines into frozen AC).** grep.rb contains
zero `Thread`, zero `Mutex`, zero `ConditionVariable`, zero hand-rolled
reap loops (machine-checked census literals); the implementation reads
as idiomatic Ruby to the owner (the spec freezes a short style letter —
Open3/async-native shapes, no ceremony); the deadline/refusal behavior
is byte-preserved (existing pins green, possibly re-authored); the
wedge scenario (blocked rg killed at the deadline, teaching refusal
returned) proven cold; no OTHER tool regresses (full suite + defect
gates).

**Constraints.** Only `grep.rb` + its test file (+ CHANGELOG note) in
the touch set; `safe_execute.rb`'s ToolTimeout arm untouched; no new
deps unless the async idiom requires one the tree already carries
(async is already a dependency — verify, don't add); wire/session
goldens untouched (response-body-side).

## ENTRY 6 — iteration `fiber-concurrency-migration` (repo: tart, 1 lane `core`)

**Objective.** The concurrency law's sweep: migrate the tree's
remaining Thread/Mutex/ConditionVariable usage to async/fiber
primitives. Prime targets from PR #28's review: I103's six state-signal
seams and the test belt vocabulary (`await`/`Gate` in test_helper,
`RequestGate` in MockLLMServer) — synchronize via fiber-native
primitives (the async ecosystem's condition/notification/queue shapes)
or pure event state, not cross-thread Mutex/CondVar. A full census of
`lib/` + `test/support/` classifies every remaining site: fiber-native
migrate / named-reentrancy mutex exemption (each exemption names the
concern, owner-ratified) / test-framework machinery (exempt).

**Grounds to read.** The socketry/async gem family clones at
`~/architect/src/github.com/socketry/` (owner-provided — the real source
for fiber-native synchronization primitives and thread↔fiber bridging);
the concurrency law (standing context);
`rg -n 'Thread|Mutex|ConditionVariable|Queue' lib/ test/` census (the
spec re-runs it — classify every site); I103's arch file (the six seams'
design and what they synchronize); `test/test_helper.rb` +
`test/support/mock_llm_server.rb` (the belt + gate primitives); the
async ecosystem's synchronization primitives (Condition/Notification/
Semaphore/Queue over fibers — and how thread↔fiber boundaries are
bridged where minitest threads drive fiber code); I75 (signal hygiene —
SignalGuard's trap-context law) for the trap-boundary exemption shape.

**Acceptance direction (spec refines into frozen AC).** The census table
frozen in the Specification with per-site dispositions; `lib/` contains
zero Thread/ConditionVariable and zero Mutex without a frozen named
exemption; the test belt reworked to fiber-native primitives (or a
frozen justification for thread-context coordination in test support —
minitest threads drive the code under test, so the bridge shape is a
NAMED design decision the spec freezes); determinism properties from
I103 all hold (load-probe green, no wall-clock regressions — the owner
test law is NOT relaxed); suite green parallel+serial, laden+scrubbed;
goldens/wire/session pins byte-held or explicitly re-pinned.

**Constraints.** No behavior changes beyond synchronization mechanics
(the seams' observable events are the same); frozen I43/I94/I97
surfaces byte-intact; no new deps beyond what async already provides;
scope cut from the pre-iteration integrated tip.

## ENTRY 7 — iteration `gfm-tables` (repo: tart, 1 lane `core`)

**Objective.** Markdown tables currently render as raw pipe-lines; reading
them is a poor experience (owner). pi renders GFM tables at our pinned oracle —
port its letter, plus GFM task-list checkboxes, setext headings,
autolinks, and titled-link acceptance (owner rulings, same session).
Parity-consistent with BRIEF §8's 1.1.0 pin.

**Grounds to read.** pi v1.1.0 `packages/tui/src/components/markdown.ts` —
`case "table"` (:560) and `renderTable` (:834+, width-aware cell wrapping,
alignment) and the task-list marker (`item.task` → `"[x] "`/`"[ ] "` at
:782-783) — in the `oracle-v1.1.0` checkout (repos/pi, current HEAD); the
marked lexer's setext-heading production and autolink/`url` tokenizer (pi's
MarkdownTokenizer overrides — the spec grounds exact line cites); tart's
`lib/tart/render/markdown.rb` (the I06/I68 converter — headings/paragraphs/
emphasis/code/lists/links; no table case, no checkbox handling, ATX-only
headings, no autolinks), `Transcript.markdown_lines` for the wrap interplay,
the converter's test family.

**Acceptance direction (spec refines into frozen AC).** The v1.1.0 table
letter ports into `Render::Markdown` — GFM header/delimiter/alignment
recognition, width-aware cell wrapping, pi's styling vocabulary mapped through
the existing `Theme`/`FG` discipline; GFM task-list markers render per pi
:782-783 (the marker replaces the literal `[ ]`/`[x]` text); setext headings
(`Title` underlined by `===`/`---`) resolve to their ATX-equivalent heading
levels; autolinks (`<https://…>`, `<foo@bar.com>`) render as links per the
marked letter; titled links parse with the title ignored in rendering
(marked's letter — `[a](url "title")` renders as the styled link, never
raw syntax); flows through `markdown_lines` to messages, reasoning, and
panels with no per-site work; converter tests citing markdown.ts line
numbers; all other converter output byte-unchanged (goldens). A new rig table scenario is a spec-time decision, not a presumption
— if added, it baselines exit-1-as-designed per the I18/I20 pattern.

**Constraints.** The 1.1.0 letter ONLY — origin/main's evolved table code
(delimiter-row regex, CJK tokenizer) belongs to the ENTRY 10 re-diff, not here;
no new deps; wire/session goldens untouched (display-side only); the
capability seam is NOT this entry's work (ENTRY 8 owns it — autolinks here are
syntax-level, OSC-8 emission there).

## ENTRY 8 — iteration `osc8-hyperlinks` (repo: tart, 1 lane `core`)

**Objective.** Clickable links (owner ruling 2026-11-21): markdown links and
tool file paths render as OSC-8 hyperlinks when the terminal supports them,
with today's printed-URL fallback byte-intact otherwise. This un-cuts two
recorded decisions — the I06 markdown exclusion ("OSC-8 hyperlinks are out of
scope — the linkUrl fallback is always taken") and the I18 tool-path cut
("the port's TUI carries none", file_blocks.rb:189 / edit_block.rb:116).

**Grounds to read.** pi v1.1.0 `packages/tui/src/components/markdown.ts`
link case (:704-719 — OSC-8 branch + the fallback's mailto-strip comparison);
`packages/tui/src/terminal-image.ts` (getCapabilities, cached
capabilities + environment detection + the tmux OSC-8 forwarding probe);
pi render-utils.ts linkPath (the tool-path file:// links). RatatuiRuby
`lib/ratatui_ruby/draw.rb` (`Draw::CellCmd` — the gem's own
`test_custom_widget_can_render_osc8_hyperlinks` proves OSC-8 renderable via a
custom cell command; plain Span styling does NOT carry hrefs). tart's
`lib/tart/tui.rb` span→Line/Span conversion, `Render::Markdown::Span`, the
file/edit/write tool-block headers that carry the I18 cut.

**Acceptance direction (spec refines into frozen AC).** A capability seam at
boot (pi's detection letter: environment-derived + tmux forwarding probe,
cached) gates the whole feature; `href` rides the span vocabulary (converter
stays gem-neutral — the OSC-8 EMISSION lives in the TUI seam, never in
markdown.rb); capable terminals render markdown links and tool file paths as
OSC-8 (via the CellCmd mechanism or equivalent), with pi's link-text rules
(no inline URL when capable); non-capable rendering byte-identical to today
(goldens unchanged — the fallback path IS today's path); tmux-not-forwarding
degrades to the fallback exactly as pi's probe dictates.

**Constraints.** No new deps; the converter file stays free of the gem's
name; capability-off is the default-safe posture for every frozen golden and
rig scenario; no per-frame escape churn (static emission at row build). The
capability seam lands HERE with its hyperlink arm (pi's detection module is
`terminal-image.ts` — the SAME module owns image-protocol detection); ENTRY 9
extends this seam with the image arms rather than building a second one.

## ENTRY 9 — iteration `terminal-images` (repo: tart, 1 lane `core`)

**Objective.** Inline terminal images in tart's transcript (owner ruling
2026-11-21: kitty/iterm2/ghostty — and pi's own matrix maps ghostty, wezterm,
and warp onto the kitty protocol, terminal-image.ts:95-113, so the kitty
family + iterm2 IS the full ask). Ports pi v1.1.0's `terminal-image.ts`
subsystem onto ENTRY 8's capability seam: image transmission (kitty APC +
iterm2 OSC 1337), placement in tool-result rendering (the read/write image
previews pi shows the user), and the markdown `isImageLine` passthrough
(markdown.ts:328/:344 — lines already carrying an image escape sequence ride
through, never re-wrapped). NOT URL fetching: pi does not render
`![alt](url)` markdown images by fetching; markdown image syntax stays
outside this entry's letter unless the spec's grounds prove otherwise.

**Grounds to read.** pi v1.1.0 `packages/tui/src/terminal-image.ts` (763
lines — detection matrix, ImageProtocol kitty|iterm2|null, transmission,
Kitty image ID/cursor-movement flags, placement/erase); the coding-agent call
sites that render images to the user (the spec grounds them — read/write tool
result rendering); `markdown.ts:328/:344` isImageLine; ENTRY 8's landed
capability seam; RatatuiRuby `Draw::CellCmd` (escape emission — the OSC-8
mechanism's sibling); tart's read-tool image handling
(`lib/tart/tools/read.rb` + `support/mime.rb` — the sniff this entry reuses).

**Acceptance direction (spec refines into frozen AC).** Capability-gated
end-to-end: on a kitty-family or iterm2 terminal, a read of a supported
image renders inline in the tool block; on a null-protocol terminal the
rendering degrades to today's bytes exactly (goldens unchanged); the
markdown converter passes image-escape lines through verbatim; image
lifetime under scrolling is OWNER-RULED: **erase/redraw** (owner
2026-11-21 — images do not live in the scrollback buffer; the spec grounds
pi's exact erase/redraw mechanics and freezes them in the AC; alternative
lifetimes are out); no new deps; transmission is allocation-bounded (no
base64 of unbounded payloads on the render path).

**Constraints.** Detection extends ENTRY 8's seam (no second matrix);
gem-neutrality discipline holds (escape emission in the TUI layer); the
system's daily-driver terminals are the test surface (kitty + ghostty
owner-side; iterm2 via CI/probe where feasible); wire/session goldens and
ENTRY 1's mime sniff untouched.

## ENTRY 10 — iteration `pi-1.6-repin-feasibility` (repos: pi + tart + fast-llm + pi-extensions; 1 lane `core`; SPIKE — investigate-only)

**Objective.** Decide the parity-pin question by measurement, not preference.
Owner ruling: the mapped-surface fix list below is wanted regardless of the
decision; repin to 1.6.0 iff the measured drift is close ("there will never be
an easier time than now"); ALL 1.6.0 work is last. Deliverable of THIS entry is
the drift report + recommendation — no production code.

**Grounds to read.** pi release notes v1.2.0→v1.6.0 (`gh release view`, or the
GitHub releases pages); `git log v1.1.0..v1.6.0` in repos/pi after `git fetch
origin`; the parity surface inventory: the pty rig (s1–s10 + style pass),
session goldens, the fast-completions gem's 11 frozen wire-body/tools digests
(fast-llm repo, gems/completions — I51 discipline), `Identity::ORACLE_VERSION`;
repos/pi-extensions fork-vs-upstream diff (cheap; the owner's fork carries
architect-loop). The mapped-surface candidates the owner wants (essentially
all): #10799 print-mode truncation exit-1 + warning; #10995 model-switch drops
prior-model thinking; #10785 resume keeps active tools; #10868 tool-arg
`\u`-escape; #9512 summaries use model output limit; #11058 `/compact
<instructions>` on split turns; #9276 grep context lines from ripgrep; #11843
`tools: []` omitted when all disabled (WIRE BYTES); #12066 find relative path
patterns; #12062 bash >100KB single-line footer; #10741 system role for
OpenAI-compatible providers (WIRE BYTES).

**Acceptance direction (spec refines into frozen AC).** (1) A candidate
`oracle-v1.6.0` checkout exists (fetch + checkout; the v1.1.0 oracle branch is
NEVER moved — the candidate rides its own branch). (2) The full parity battery
runs against BOTH oracles — s1–s10 + style pass, session goldens, wire-body/
tools digests, plus the known pi-schema validation-message breaking change
(v1.5.0) against the I43 error-string pins. (3) Deliverable: a drift report
class-by-class (TUI settled-screen bytes / wire bytes / session format /
validation shapes), every divergence named with its mechanism or flagged
unknown; an explicit "close or not" recommendation with the defining threshold
argument; the mapped-surface list re-triaged per the drift findings (which
items are free under a repin, which are standalone deviations under
stay-pinned). (4) NO production changes — spike discipline; scratch under
`build/`.

**Constraints.** The v1.1.0 oracle branch and `Identity::ORACLE_VERSION`
untouched; nothing pushed; the system pi never downgraded. **Phase B is the
owner's:** the repin-or-stay ruling (and the follow-on program — re-baseline
vs ruled deviations) is a plan extension approved after this entry lands, not
improvised by the loop; the BRIEF §8 decision log records the outcome at that
point.

## ENTRY 11 — iteration `ratatui-event-fd-seam` (repos: RatatuiRuby-fork + tart; 1 lane `core`)

**Objective.** Kill the last Thread in `lib/`: the I107-frozen poller
exemption exists because the binding's GVL-free crossterm poll passes no
unblock function (`ratatui_ruby-1.5.0/ext/ratatui_ruby/src/events.rs:390-393`
— `rb_thread_call_without_gvl(..., None, null)`), and crossterm's
`event::poll` cannot be interrupted externally. The fork makes the clean
fix possible: expose the event-source fds (tty fd + a waker pipe) so
tart's own reactor selector (io-event) does the waiting, crossterm's read
runs GVL-free only when ready — the input path becomes fiber-native end
to end, the poller Thread is deleted, and the I107 census exemption is
retired (SPAWN literal 1 → 0).

**Grounds to read.** Both local clones (registered in space.yaml by the
owner 2026-11-22): `repos/RatatuiRuby` — the jetpks FORK, the ONLY push
target (FORK RULES apply — standing context; its base is upstream stable
v1.5.2 @ `10dd180`) — and `repos/RatatuiRuby-upstream` — the setdef
UPSTREAM reference, READ-ONLY, never pushed/PR'd; the binding's
`ext/ratatui_ruby/src/events.rs` at the fork base (the GVL-free poll,
PollData, `poll_crossterm_without_gvl` — the no-ubf call is
:391-395 at v1.5.2; note tart currently CONSUMES gem 1.5.0 — the pin
jump is part of this entry's dependency move); crossterm's event source internals (what
fd it polls; the fork's Cargo pins); tart's poller consumer (the
`unbridgeable poller` site from I107's census — the one SPAWN); how the
tart reactor registers io waits today (io-event selector surface; the
I106/I107 Sync gateway idioms); the I107 census literals (what this entry
replaces).

**Acceptance direction (spec refines into frozen AC).** The fork branch
(pushed ONLY to jetpks/RatatuiRuby per the fork rules) exposes an
fd-based event seam with the read still GVL-free; tart's Gemfile pins the
fork (same gem, git source — an owner-ratified carve-out from the
no-new-deps law, recorded in the entry); the poller Thread is deleted and
its consumer awaits tty/waker readiness on the reactor selector; the
census end-state SPAWN literal moves 1 → 0 with the exemption row
removed; input latency and SIGWINCH delivery at least as fast as the
poller shape (measured, declared budgets); the full I103/I107
determinism + velocity properties hold (suite green parallel+serial,
laden+scrubbed, load-probe green, seat-independent); goldens/wire/
session pins byte-held or explicitly re-pinned.

**Constraints.** Fork work lands on a branch of jetpks/RatatuiRuby only
— never an upstream issue/PR, never an upstream push; upstream
engagement is the owner's alone. tart-side touch set: the poller
consumer + Gemfile/Gemfile.lock + census literals + CHANGELOG; the I107
frozen surfaces otherwise byte-intact; no new runtime deps beyond the
source pin of the same gem.
