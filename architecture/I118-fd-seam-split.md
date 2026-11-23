# I118: fd-seam-split

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

**The charter.** `notes/plan-20261123T070000Z-fd-seam-split.md` (ENTRY 1, the only
entry; repo tart; ONE lane `core`). The owner ruled: the fork
(jetpks/RatatuiRuby#1) is REWORKING and is "not ready to move forward with it,
nor the associated change to tart" — but everything else merges. This iteration
carves the fork-dependent fd seam out of the standing lineage so main can absorb
I110–I117, and parks the fd seam as a clean delta for future work against the
owner's reworked fork. NO PUSH beyond the two PR branches; the owner lands PRs.

**§1 The lineage fact (re-verified this session).** The standing branch
`project/ratatui-event-fd-seam` @ `c6dd5e6` is a linear stack whose BOTTOM is
the fork-dependent piece — `114ea3f` (the Gemfile.lock fork revision pin) +
I109's lane commit `8579972` (merged `8ec7510`; the fd seam: the poller deletion,
`Core::Loop::InputSeam`, the gemspec→Gemfile fork pin, 13 files +284/−268) — and
whose TOP is everything else: I110 gfm-tables (`98ab5d4`/`cf26f84`), I111
osc8-hyperlinks (`566754c`/`ca3b8` + the driver integrate-fix `7ce2928`), I112
terminal-images (`e9f910e`/`3f3ab9d`), I113 (zero-diff spike, no repo content),
I114 oracle-repin (`b7b4b6c`/`72f8598`), I115 lock lane (`c27327a`/`af3b04a`),
I116 print-summary (`78adcc1`/`438fa57`), I117 grep-resume (`c6dd5e6`'s lane
merge). GitHub can only slice the TOP off a stack (PR #32's shape); merging
"everything else" requires RECONSTRUCTING the lineage without the bottom. The
standing branch forked from `dd178bc` (the I105-era main) and does NOT contain
I108 (resize-sweep-scheduling, merged to main via PR #30): main @ `ccb9e7b` =
`dd178bc` + EXACTLY 4 changed files (`lib/tart/render/chat.rb`,
`lib/tart/render/transcript.rb`, `test/chat_test.rb`,
`test/render/transcript_test.rb` — verified: `git diff --name-only dd178bc
ccb9e7b`), while the standing branch's versions of those files were built on the
I105-era shapes. This is the expected-conflict map: main's I108 hunks
(chat.rb:7 hunks at :177–:955; transcript.rb:12 hunks at :54–:923; chat_test:
2 hunks at :2097/:2112) vs the standing side's hunks (chat.rb: ONE additive hunk
at :2105 — the I111/I112 overlay row submissions; transcript.rb: 2 hunks at
:541/:871 — I112's image anchor reservations; chat_test: the I109 one-line
re-seat at :1658 + the I111/I112 pins). **The hunk ranges are DISJOINT —
`git merge-file` resolves all three with ZERO conflict markers (measured this
session at the probe).**

**§2 The fork-independence fact (re-verified mechanically).** No iteration above
I109 consumes any fork API: a token sweep over the ENTIRE standing tree
(`input_wait_fds|InputSeam|input_seam|event-fd-seam` across every .rb, bin/,
Gemfile, gemspec) finds ZERO hits outside I109's own 13-file set. The fork
dependency lives entirely in `8579972` + `114ea3f`. The split branch therefore
runs green on PUBLISHED DEPS ONLY — measured: ratatui_ruby 1.5.0 (published,
`RatatuiRuby::VERSION == "1.5.0"`, `input_wait_fds` ABSENT from the module) +
fast-completions 0.10.0 (published, lock checksum `da6ea4cd…` byte-matched to the
published sha per I115) resolve cold with NO local override.

**§3 The fresh-session facts (all re-verified, never trusted).**
- origin/main @ `ccb9e7b` ("Merge pull request #30") = I105 + I108 (PRs #29/#30);
  the clone's LOCAL `main` sits stale at `dd178bc` — `architect sync tart`
  (fast-forward-only) moves it; the space never resets.
- The standing tip `c6dd5e6` (local branch; pushed as `origin/project/pi-1.6-repin`
  = PR #32's head); `origin/project/ratatui-event-fd-seam` @ `114ea3f` = PR #31's
  head (the loop never pushed the standing branch past the fork pin).
- `origin/project/pi-1.6-repin-base` @ `3f3ab9d` = PR #32's pinned base (to be
  deleted at landing).
- `project/pi-1.6-merge` EXISTS (local + pushed) @ `dd178bc` — pre-created as the
  integration target; `dd178bc` is an ancestor of `ccb9e7b`, so moving it to the
  merge-ready tip is a FAST-FORWARD on the remote (never a force-push).
- PR #31: OPEN, head `project/ratatui-event-fd-seam`, base `main`, title
  "ratatui-event-fd-seam: fiber-native input, poller thread deleted (I109)".
  PR #32: OPEN, head `project/pi-1.6-repin`, base `project/pi-1.6-repin-base`.
- The fork: `repos/RatatuiRuby` `origin/event-fd-seam` @ `994ec9f` (the owner's
  REWORKED branch), with `4ad78c5` STILL AN ANCESTOR (verified
  `git merge-base --is-ancestor 4ad78c5 994ec9f`) — the locked revision stays
  fetchable; the parked branch keeps its `4ad78c5` pin; re-seating to the
  reworked API is FUTURE work, explicitly NOT this plan's.
- fast-completions 0.10.0 published (PR #12 merged; the owner published; the
  lock's recorded checksum == the published sha, I115 judge-verified).

**§4 The delivered-arm pre-verification (this session's probe — the standing
discipline).** The full merge-ready construction was executed in a scratch
worktree (`build/wt18`, canonical path length, branch
`probe/I118-fd-seam-split` @ `f24260b`) and verified COLD at BOTH seats:
- **Construction**: 32 files byte-copied from `c6dd5e6`, 6 restored from
  `dd178bc` (`core/loop.rb`, `core/poller.rb`, `tart.gemspec`,
  `kernel_carryin_test.rb`, `loop_test.rb`, `signal_hygiene_test.rb` — pure-I109
  files, byte-equal to main at the base so they need NO builder write), 3
  three-way merges with zero conflict markers, 5 surgical I109-delta reverts
  inside files I110–I117 also touched (`tui.rb` 4 edits, `test_helper.rb` 6
  edits, `agent_loop_test.rb` 1 line, `CHANGELOG.md` −2 entries, `Gemfile` −fork
  pin), and the lock = main's published resolution + the 3 fast-completions
  0.10.0 lines. The pre-verification caught ONE real defect (the I115 PHASE-0
  checksum class AGAIN): the lock re-pin's bare version gsub also matches the
  CHECKSUMS line prefix — checksum-first ordering is load-bearing or the
  published `da6ea4cd…` sha is silently lost while `bundle check` still passes.
- **Suite (FINDING, never a target)**: **1765 runs / 0 failures / 0 errors /
  5 skips**, wall 38.4–38.8 s, measured TWICE (probe worktree + canonical seat
  with the arm staged) = main's 1673 + the I110–I117 pin additions (22+24+28+3
  +0+2+13) exactly; COVERAGE_OK runs=enum both times. Per-file def census
  (the conflict resolution's own numbers, frozen in the construction gate):
  chat_test 281, transcript_test 47, agent_loop_test 71, session_test 39,
  settings_test 49, tools_test 28, tui_test 24, print_test 9.
  `test/render/transcript_test.rb` runs 42 of its 47 defs at the delivered arm —
  the 5 module-level-dead defs are MAIN'S OWN PRE-EXISTING state (the I105 stray
  `end` class, documented in the file itself at :1069; main's file runs 42 too,
  measured) — NOT a merge regression, and NOT this iteration's work to resurrect.
- **Parity surface at the canonical seat (the arm staged at repos/tart)**:
  `WIRE_GOLDEN_OK body+tools+params+session=exact` — BODY `d7bb1b19…` EXACT,
  TOOLS `af3bf2d7…`, params `d4cc39c6…`, SESSION_GOLDEN_OK; `BATTERY_SWEEP_OK
  legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only` — 13/13 incl.
  s16 ec=0 (no seat class at the canonical seat).
- **The parked arm** (`probe/I118-parked` @ `709d455`, parents `f24260b` +
  `c6dd5e6` — the standing history preserved as a merge parent): the parked
  diff vs the merge-ready tip is EXACTLY the 13-file I109 delta (284/−268 —
  byte-matching `8579972`+`114ea3f`'s own stats; 12 files byte-equal to the
  standing blobs, poller.rb deleted, chat_test = the merged file + the one
  frozen line re-seated) and the parked SUITE IS GREEN TOO: **1763 / 0F / 0E /
  5S** wall 37.0 s under the fork's local-override resolution (1765 − 2 = the
  I109-era membership arithmetic) — the park is healthy, not a dead branch.

**§5 Standing laws carried (binding).** Builders are TART SUBAGENTS; the
builder guard denies every git write verb (the construction is therefore
expressible as worktree FILE operations only: `git show`/`git diff`/`git
status`/`git hash-object`/`git merge-file` are reads/file-ops — allowed;
`git checkout/branch/merge/commit/push` are NOT — the builder leaves the
worktree dirty, the CLI owns commits). HERDR_* + the dual rail kill switches
(`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) on every rig-bearing gate. D4
(ambient never shapes a test; capability rails are SEAT_SCRUB_EXEMPT). D3.
Parallel-only. No wall-clock. Lanes fence INSIDE `## Specification` under
`## Lane plan`. Gates pre-verified cold, declared-RED only for genuinely new
deliverables. The wire-golden normalized digester (`<ORACLE_PKG>` + BODY
`d7bb1b19…`, canonical seat) + the lane-seat `<cwd>`/s16 classes are the
recorded I105-F9/I116 adjudication classes — re-prove at the canonical
seat/length, never amend. This iteration's own gates govern the NEW lineage;
past iterations' frozen gates were lineage-bound by design and are NOT
resurrected; the suite count at the result is a FINDING, never a frozen literal.

**§6 Open questions (for the judge).**
- **OQ-1**: ratify the construction table (the 5 classes + the zero-marker
  auto-merges; the semantic proof is the coexistence + suite gates, not the
  textual cleanliness) and the 47-path touch set.
- **OQ-2**: ratify the suite count as a FINDING (1765 measured twice) + the
  frozen per-file def census + the 42-of-47 transcript_test pre-existing
  dead-def state (main's own, byte-held, out of scope).
- **OQ-3**: ratify the parked construction (merge-based, the standing tip as a
  parent — history preserved, no rebase, no force-push) + the PR-#31 retarget
  mechanic (the parked tip fast-forwards the remote
  `project/ratatui-event-fd-seam` from `114ea3f`).
- **OQ-4**: ratify the PR mechanics as driver-owned POST-VERDICT landing steps
  (the loop's own no-push law carves out exactly the two PR branches, per the
  plan's letter) + PR #32 close-then-delete-base order.
- **OQ-5**: ratify that NO past frozen gate is resurrected: the I117-era
  suite-par want literals, membership arithmetic, and scope sha tables are
  lineage-bound and dead by design; this fence's own gates govern.

## Specification

- **Objective.** Reconstruct the standing lineage FORK-FREE so main can absorb
  the I110–I117 content, and specify the fd-seam park. TWO deliverables per the
  plan (`notes/plan-20261123T070000Z-fd-seam-split.md` ENTRY 1): (1) the
  merge-ready tree — `main` (`ccb9e7b`) carrying the I110–I117 CONTENT with
  `114ea3f` + I109's lane commit EXCLUDED and every conflict resolved
  fork-free — delivered by the lane as the WORKING-TREE state of its worktree
  (the builder guard denies git writes; the CLI owns commits/branches); (2)
  the parked fd-seam DELTA — fully specified per-file at lane time (the frozen
  table in §P) and constructed at landing by the driver as the standing tip
  merged onto the landed merge-ready branch. The lane's base is `ccb9e7b`
  (origin/main; the local `main` is stale at `dd178bc` — the driver runs
  `architect sync tart` then `architect provision fd-seam-split --base ccb9e7b`).
- **Output format.** The builder's report (build/I118-fd-seam-split-core/report.md)
  quotes: the construction log (the 5 classes with per-class file counts), the
  suite output tail (`PARALLEL_OK`/`COVERAGE_OK` lines verbatim), the wire-golden
  + battery gate outputs from ITS OWN lane seat, and any lane-seat reds
  itemized against the recorded seat classes (the I105-F9 `<cwd>` wire pointer;
  the s16/s9 seat-path battery classes — re-prove at the canonical seat, never
  amend). Raw tables/numbers only; the PHASE 0 disagreement section; a STATUS
  line.
- **Tool guidance (exact, pre-verified cold at the probe).** The construction is
  the frozen procedure below; the verification commands are the frozen gates
  (AC section). Suite prefix: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -); U=$(env | grep '^TART_' | cut -d= -f1 | grep
  -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  run `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par` (parallel-only; the t118cache era dir is
  disposable — delete it before reporting if it balks the bounds check, the
  I116/I117 class). Fork override: NEVER at this arm (the lock is the published
  resolution — setting `local.ratatui_ruby` is a PHASE 0 here; the gates set it
  only under a GIT-bearing lock, which this arm's lock is not).

### §C The construction (the frozen per-file table — execute exactly)

Work from the three refs (all present in the shared object store):
`B=dd178bc` (fork point), `M=ccb9e7b` (main = the lane base), `S=c6dd5e6`
(the standing tip). `git show`/`git diff`/`git status`/`git hash-object`/
`git merge-file` are allowed reads/file-ops; NO git write verb (the guard
denies them — leave the worktree dirty, report, done).

1. **BYTE-COPY from `S`** — every path in the touch set EXCEPT the 15 classified
   below (`git diff --name-only dd178bc c6dd5e6` minus the exclusion list):
   `git show c6dd5e6:<path> > <path>`. 32 files (the I110–I117 content verbatim;
   the 9 NEW files — capabilities.rb, image_overlay.rb, link_overlay.rb,
   terminal_images.rb + their 5 test files — ride here).
2. **RESTORE/NO-OP from `dd178bc`** — 6 pure-I109 files: `lib/tart/core/loop.rb`,
   `lib/tart/core/poller.rb`, `tart.gemspec`, `test/kernel_carryin_test.rb`,
   `test/loop_test.rb`, `test/signal_hygiene_test.rb`. At the base these are
   ALREADY correct (`M` == `B` for all six) — write nothing; the construction
   gate proves them byte-equal to `dd178bc`'s blobs.
3. **THREE-WAY MERGE (3 files)** — `lib/tart/render/chat.rb`,
   `lib/tart/render/transcript.rb`, `test/chat_test.rb`: `git merge-file`
   (ours=`M`'s, base=`B`'s, theirs=`S`'s). Measured at the probe: ZERO conflict
   markers (main's I108 hunks and the standing hunks are disjoint). For
   `test/chat_test.rb` the THEIRS side is `S`'s file with the I109 one-line
   re-seat reverted FIRST (exactly-once swap:
   `assert_predicate kernel.input_seam, :stopped?, "no orphan input-seam producer"`
   → `refute kernel.poller&.thread&.alive?, "no orphan poller"`).
4. **SURGERY: `S` minus the I109 delta (3 files)** — `lib/tart/tui.rb` (4
   exactly-once edits: the doc-contract line loses `+input_wait_fds+,`; the
   poll_event doc block reverts to the GVL/poller-thread wording; the
   `input_wait_fds` method block is DELETED; the push_event doc loses the
   wake-byte sentence), `test/test_helper.rb` (6 edits: the pipe-pair setup in
   initialize DELETED; the `input_wait_fds` double DELETED; the push_native
   wake-byte DELETED; poll_event reverts to the unconditional
   `sleep(@poll_timeout)`; the push_event wake-byte DELETED), and
   `test/agent_loop_test.rb` (1 line swap:
   `assert_predicate kernel.input_seam, :stopped?, "no orphan input-seam producer after interrupt"`
   → `refute kernel.poller&.thread&.alive?, "no orphan poller after interrupt"`).
   Every edit is exactly-once — a count ≠ 1 is a stop-and-report PHASE 0.
5. **DEPENDENCY SURGERY** — `Gemfile` = `dd178bc`'s with the single line
   `gem "fast-completions", "0.9.0"` → `"0.10.0"` (the fork-pin block does NOT
   ride). `Gemfile.lock` = `M`'s (the published ratatui_ruby 1.5.0 resolution —
   NO GIT section, no `ratatui_ruby!`, no 1.5.2) with EXACTLY 3 fast-completions
   edits, **checksum-line FIRST** (the bare version gsub also matches the
   CHECKSUMS line prefix — wrong order silently keeps the 0.9.0 sha `10402f60…`
   while `bundle check` still passes; the published `da6ea4cd…` byte-matched
   checksum is load-bearing): the CHECKSUMS line, then the DEPENDENCIES line
   `fast-completions (= 0.9.0)` → `(= 0.10.0)`, then the specs line — each
   exactly once. `CHANGELOG.md` = `S`'s minus the I109 "Changed" bullet (the
   `fiber-native end to end (I109)` entry) minus the whole `### Removed` section
   (it holds exactly one entry — the poller; `M` has no Removed section).
   `tart.gemspec` needs NO write (class 2).
6. **Verify with the frozen gates** (run each cold in the worktree; the four
   declared-RED gates must be GREEN at this arm): `fork-free`, `construction`,
   `i108-coexist`, `parked-delta`, `suite-par`, `wire-golden`, `battery-sweep`
   (the bodies are in the AC fence; the lane-seat wire/battery reds, if any,
   are the recorded seat classes — quote them, do not chase them).

### §P The parked fd-seam delta (the frozen per-file table)

The parked branch = the landed merge-ready tip + EXACTLY the I109 content,
constructed at LANDING by the driver as `git merge --no-ff c6dd5e6` into the
landed `project/pi-1.6-merge` tip (the standing tip becomes a merge parent —
history preserved, no rebase, no force-push). The delta is enumerable and was
pre-verified end to end at the probe (`probe/I118-parked` @ `709d455`): 13
files (derived LIVE from `8579972` + `114ea3f`), of which 12 are the standing
tip's blobs VERBATIM (`CHANGELOG.md`, `Gemfile`, `Gemfile.lock`,
`lib/tart/core/loop.rb`, `lib/tart/tui.rb`, `tart.gemspec`,
`test/agent_loop_test.rb`, `test/kernel_carryin_test.rb`, `test/loop_test.rb`,
`test/signal_hygiene_test.rb`, `test/test_helper.rb`), `lib/tart/core/poller.rb`
is DELETED, and `test/chat_test.rb` is the merge-ready file with the one frozen
I109 line re-seated. `Gemfile.lock` keeps its `4ad78c5` pin (the locked revision
stays fetchable; re-seating to the reworked fork API is FUTURE work, explicitly
NOT this plan's). NOTHING else differs in either direction. Merge conflicts
(measured: only `CHANGELOG.md`, `Gemfile`, `Gemfile.lock` — both sides changed
them) resolve to the STANDING side (the parked branch carries I109's entries
back verbatim); `render/chat.rb`, `render/transcript.rb` auto-resolve to the
merge-ready side (the standing hunks are already contained in it).

### §L The driver's landing checklist (POST-VERDICT, mechanical — not builder work)

1. `architect merge fd-seam-split core --into project/pi-1.6-merge` (the CLI
   commits the lane worktree, merges --no-ff; `project/pi-1.6-merge` @ `dd178bc`
   is an ancestor of the lane tip — the merge is clean; delete the disposable
   `t118cache/` first if the bounds check balks, the I116/I117 class).
2. `git -C repos/tart push origin project/pi-1.6-merge` (a FAST-FORWARD on the
   remote from `dd178bc` — never a force-push).
3. Open the merge-ready PR: base `main`, head `project/pi-1.6-merge`, an honest
   body carrying the linearization note (the standing branch's per-iteration
   merge commits dropped; `114ea3f` + I109's lane commit excluded), the
   conflict-resolution inventory (the §C table), and the fork-independence
   proof (the §4 findings + the fork-free gate).
4. Close PR #32 with a comment pointing at the new PR (its content merges via
   the new branch).
5. Delete `project/pi-1.6-repin-base` (remote + local) — AFTER #32 is closed.
6. Construct the park: `git checkout -b project/fd-seam-parked
   project/pi-1.6-merge && git merge --no-ff c6dd5e6` resolving per §P; verify
   with the frozen `parked-delta` gate AT the constructed branch + byte-diff
   vs the probe reference `probe/I118-parked` (`709d455`; zero diff expected);
   the parked suite finding: 1763/0F/0E under the fork pin.
7. Push the park: `git push origin project/fd-seam-parked:project/ratatui-event-fd-seam`
   (a FAST-FORWARD on the remote from `114ea3f` — the parked tip's ancestry
   includes the standing tip; the LOCAL standing branch is never moved, never
   force-pushed, never deleted).
8. Retitle PR #31 (`gh pr edit 31 --title …` — the fd-seam park) + an
   explanatory comment (the retarget: PR #31's head branch now carries the
   parked delta; the review slice moved to the new merge-ready PR).
   NOTHING else is pushed; PRs #31/#33+ are the OWNER's to land.

**Boundaries.** May touch: exactly the 47-path touch set (the standing stack's
whole footprint — the lane plan fence). Must NOT touch: anything else in
repos/tart; the standing branch `project/ratatui-event-fd-seam` (never
force-pushed/destroyed/moved); the fork repo `repos/RatatuiRuby` (this
iteration does not touch the fork AT ALL); `repos/pi`, `repos/fast-llm`,
pi-extensions, the promoted oracle worktree `build/pi-oracle-v1.6.0`; the
retired v1.1.0 dist (byte-stable, never deleted); the wire/session golden
literals (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…` — the gates
hold them, the code never edits literals); `test/render/transcript_test.rb`'s
5 module-level-dead defs (main's own pre-existing state — out of scope, never
"fixed"); no push by the builder (impossible — the guard denies it) and none by
the driver beyond the two PR branches; no frozen gate from any past iteration
resurrected. Out of scope: the fork rework, re-seating the seam to the reworked
API, LaTeX (GATED), the named backlog residue, resurrecting dead defs.

## Lane plan

ONE lane `core` (repo tart). The lane materializes at base `ccb9e7b` and
delivers the merge-ready tree as its working-tree state (the §C construction),
verified by the eight frozen gates. The parked branch is NOT lane work (§P/§L —
the driver constructs it at landing; the lane-time proof is the frozen
`parked-delta` gate's live enumeration + the probe reference).

```lanes
- name: core
  repo: tart
    touch:
      - bin/tart
      - CHANGELOG.md
      - Gemfile
      - Gemfile.lock
      - gems/tui-split-rig/lib/tui_split_rig/runner.rb
      - gems/tui-split-rig/test/oracle_bin_test.rb
      - lib/tart/agent/chat.rb
      - lib/tart/agent/loop.rb
      - lib/tart/agent/session.rb
      - lib/tart/capabilities.rb
      - lib/tart/core/loop.rb
      - lib/tart/core/poller.rb
      - lib/tart/identity.rb
      - lib/tart/image_overlay.rb
      - lib/tart/link_overlay.rb
      - lib/tart/print.rb
      - lib/tart/render/chat.rb
      - lib/tart/render/edit_block.rb
      - lib/tart/render/file_blocks.rb
      - lib/tart/render/markdown.rb
      - lib/tart/render/text.rb
      - lib/tart/render/transcript.rb
      - lib/tart/settings.rb
      - lib/tart/terminal_images.rb
      - lib/tart/tools/grep.rb
      - lib/tart/tui.rb
      - tart.gemspec
      - test/agent_loop_test.rb
      - test/capabilities_test.rb
      - test/chat_test.rb
      - test/image_overlay_test.rb
      - test/kernel_carryin_test.rb
      - test/link_overlay_test.rb
      - test/loop_test.rb
      - test/markdown_test.rb
      - test/oracle_repin_test.rb
      - test/print_test.rb
      - test/render/edit_block_test.rb
      - test/render/text_test.rb
      - test/session_test.rb
      - test/settings_test.rb
      - test/signal_hygiene_test.rb
      - test/subagents_e2e_test.rb
      - test/terminal_images_test.rb
      - test/test_helper.rb
      - test/tools_test.rb
      - test/tui_test.rb
```

- **Effort.** Set at dispatch: `architect dispatch fd-seam-split core --effort high` — the construction is mechanical but the surgery edits are exactly-once string replacements inside files the builder must read carefully; HIGH, not more (no novel design work).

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
`architect rehearse fd-seam-split` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze fd-seam-split` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse fd-seam-split` — before the freeze, while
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
subsection per lane. A copy is written to build/I118-fd-seam-split-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section fd-seam-split prompt --append --lane <lane> --from build/I118-fd-seam-split-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I118-fd-seam-split-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence fd-seam-split --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section fd-seam-split verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify fd-seam-split`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
