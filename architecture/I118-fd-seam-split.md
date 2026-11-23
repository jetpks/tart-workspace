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

> Gate-pass is necessary, not sufficient: the judge also reads the diff against the
> plan's intent (the fork-free reconstruction + the clean park) before the verdict.

**AC1. Fork-independence, proven mechanically.** The merge-ready tree contains
ZERO fork references — no `event-fd-seam` pin, no `input_wait_fds`/`InputSeam`
consumer, no jetpuiks/RatatuiRuby source anywhere; the gemspec carries the
published `ratatui_ruby` "1.5.0" dependency; the lock resolves the published
1.5.0 (no GIT section, no 1.5.2, no `ratatui_ruby!` marker) plus
fast-completions 0.10.0 with its byte-matched published checksum; the poller
file is back; and the delivered arm boots the PUBLISHED gems with no local
override (`bundle check` clean, `RatatuiRuby::VERSION` 1.5.0, the fork API
absent at runtime). Backed by `fork-free` (declared-RED at the standing base
with the seam tokens quoted).

**AC2. The full suite is green on the new lineage, count self-derived.**
`bundle exec rake test:par` under the frozen measurement prefix: 0 failures,
0 errors, coverage audit self-agreement (runs == enum), wall inside the 150 s
budget. The runs literal is a FINDING, never a target (measured at the
delivered arm, twice: 1765/0F/0E/5S). Backed by `suite-par`.

**AC3. The parity surface holds at the new lineage.** The normalized wire
golden (BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params `d4cc39c6…` +
SESSION_GOLDEN_OK) and the s1–s10+s16 battery (13 legs, s9 ×3) green at the
v1.6.0 standing oracle. Lane-seat reds are the RECORDED classes (the I105-F9
`<cwd>` wire pointer; the s16/s9 seat-path battery classes) — the judge
re-proves at the canonical seat, never amends. Backed by `wire-golden` +
`battery-sweep`.

**AC4. The construction is the frozen re-derivation, byte for byte.** The
merge-ready tree equals the mechanical re-derivation from the three refs
(32 verbatim-from-standing blob-equal, 6 restored-from-dd178bc blob-equal,
9 derived files re-derived and byte-compared) with nothing hand-typed; the
per-file `def test_` census matches the conflict resolution's own measured
numbers; no `private` barrier sits above any test def (the I105/I117
silent-death class); the named I108 sweep pins + overlay re-emission pins are
present. Backed by `construction` (declared-RED at the standing base with the
blob-drift line quoted).

**AC5. I108 and the standing additions coexist on one tree.** Main's I108
sweep-scheduling pins AND the I111 overlay / I112 image pins run GREEN on the
same tree, each named filter proving runs > 0 (the vacuous-0 filter is asserted
against explicitly). Backed by `i108-coexist` (declared-RED at the standing
base — the I108 pins are absent there, 0 runs quoted).

**AC6. The parked delta is exactly the fd seam, enumerated.** The park is fully
specified at lane time: 13 files derived LIVE from I109's own commits (12 ==
the standing blobs verbatim, poller.rb deleted, chat_test == the merged file +
the one frozen line re-seated, the `4ad78c5` lock pin ridden), nothing else
differs in either direction; the driver's landing-time merge construction
re-runs this gate at the constructed branch and byte-diffs the probe reference
(`probe/I118-parked` — zero diff expected). Backed by `parked-delta`
(declared-RED at the standing base — the swap has no target there).

**AC7. The repin state stands.** The retired v1.1.0 pin byte-stable, the
promoted v1.6.0 worktree branch local-only, repos/pi unmoved. Backed by
`oracle-pins` (the standing environment-static guard, GREEN at both arms).

**AC8. Process laws.** The builder leaves NO commits (the worktree arrives
dirty; `architect verify` proves no-builder-commits + in-bounds against the
frozen 47-path touch set); the standing branch, the fork repo, the oracle
worktree, and every remote ref other than the two PR branches are untouched by
the lane; no past frozen gate is resurrected. Judged from `architect verify` +
the builder report + the porcelain, not a gate.

### Rehearsal declaration (pre-freeze, this session)

The eight gates were cold-verified at BOTH arms this session. At the DELIVERED
arm (the probe tree `probe/I118-fd-seam-split` @ `f24260b`, staged at the
canonical seat `repos/tart`): all eight GREEN — `FORK_FREE_OK`,
`CONSTRUCTION_OK rederived=9 verbatim=32 restored=6 def_census=8 barrier=clean
named_pins=8`, `I108_COEXIST_OK` (3+7+4+8+12+4 runs), `PARKED_DELTA_OK`,
`SUITE_PAR_OK runs=1765` (twice), `WIRE_GOLDEN_OK body+tools+params+session=exact`
(BODY `d7bb1b19…` at the canonical seat), `BATTERY_SWEEP_OK legs=11 s9_runs=3`,
`ORACLE_PINS_OK`. At the STANDING base (`repos/tart` @ `c6dd5e6`, the
rehearsal seat): the four standing guards GREEN (`oracle-pins`, `wire-golden`,
`battery-sweep`, `suite-par` — the standing tip holds all four; suite-par is
count-agnostic by construction) and the four new-deliverable gates
DECLARED-RED with clean discriminating lines, each measured this session:
`fork-free` → "FAIL fork-free: seam tokens present: lib/tart/core/loop.rb:119:
input_seam = InputSeam.new(@session, queue: @events) …"; `construction` →
"FAIL construction: restored-from-dd178bc drift: lib/tart/core/loop.rb (want
base blob e3ef6144…, got 4a3e3b5d…)"; `i108-coexist` → "FAIL i108-coexist:
chat_i108_pins" (the I108 pin filter answers 0 runs at the standing base);
`parked-delta` → "FAIL parked-delta: the merge-ready tree lost
lib/tart/core/poller.rb". RED discriminates; GREEN at the base is the standing
guard property; BROKEN is advisory only.

```gates
- id: fork-free
  ac: AC1
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The fork-independence property (declared-RED at the standing base — the
    # genuinely new deliverable: the merge-ready tree): ZERO fork references
    # anywhere in the tree (no event-fd-seam pin, no input_wait_fds/InputSeam/
    # input_seam consumer, no jetpks/RatatuiRuby source), the GEMSPEC carries the
    # published ratatui_ruby dependency back, the LOCK resolves ratatui_ruby
    # 1.5.0 from rubygems (no GIT section, no 1.5.2, no `ratatui_ruby!` marker)
    # with fast-completions 0.10.0 + its published checksum, the poller file is
    # back, and the delivered arm BOOTS the published gem (1.5.0, no
    # input_wait_fds on the module — the fork API is absent at runtime). The
    # greps run FIRST (the clean declared-RED lines at base); the bundle legs
    # run WITHOUT any local.ratatui_ruby override — the cold published
    # resolution IS the proof (at the standing base the greps fail before any
    # bundler work; never order them later).
    fail() { echo "FAIL fork-free: $1"; exit 1; }
    bad=$(grep -rn -E "input_wait_fds|InputSeam|input_seam|event-fd-seam" lib test bin gems Gemfile Gemfile.lock tart.gemspec 2>/dev/null | head -5)
    [ -n "$bad" ] && { echo "FAIL fork-free: seam tokens present:"; echo "$bad"; exit 1; }
    grep -q "jetpks/RatatuiRuby" Gemfile Gemfile.lock && fail "the fork remote is still a source"
    grep -q "^GIT" Gemfile.lock && fail "the lock carries a GIT section"
    grep -q "ratatui_ruby (1.5.2)" Gemfile.lock && fail "the lock resolves the fork build"
    grep -q "ratatui_ruby!" Gemfile.lock && fail "the lock carries the git-pin dependency marker"
    grep -q "github:" Gemfile && fail "the Gemfile carries a git pin"
    grep -q '^gem "fast-completions", "0.10.0"$' Gemfile || fail "the fast-completions 0.10.0 pin is missing from the Gemfile"
    grep -q "ratatui_ruby (1.5.0) sha256=85b164c432968d883557cd19333fb318953671052af990df71cd594cd8e59ece" Gemfile.lock || fail "the published ratatui 1.5.0 checksum is missing"
    grep -q "fast-completions (0.10.0) sha256=da6ea4cdead8927f49469f3e051ee22c1932f84fd6d125e7ab59368c597319ab" Gemfile.lock || fail "the byte-matched published fast-completions checksum is missing"
    grep -q 'spec.add_dependency "ratatui_ruby", "1.5.0"' tart.gemspec || fail "the gemspec lost the published ratatui_ruby dependency"
    [ -f lib/tart/core/poller.rb ] || fail "lib/tart/core/poller.rb is gone (main's poller shape must survive)"
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle check >/dev/null 2>&1 || fail "bundle check against published sources failed (a cold seat must resolve rubygems-only)"
    boot=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color bundle exec ruby -e '
      require "ratatui_ruby"
      require "tart"
      abort "ratatui_ruby != 1.5.0 (#{RatatuiRuby::VERSION})" unless RatatuiRuby::VERSION == "1.5.0"
      abort "the fork API is live on the published gem" if RatatuiRuby.respond_to?(:input_wait_fds)
      abort "Tart::Core::Poller missing (main poller shape)" unless defined?(Tart::Core::Poller)
      puts "BOOT_OK"')
    echo "$boot"
    echo "$boot" | grep -q "BOOT_OK" || fail "the published-deps boot probe failed"
    echo "FORK_FREE_OK published=ratatui_ruby-1.5.0+fast-completions-0.10.0 seam_tokens=0 fork_sources=0"
  expect:
    exit_code: 0
    stdout_match: FORK_FREE_OK
- id: construction
  ac: AC4
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The construction-fidelity gate (declared-RED at the standing base — the
    # genuinely new deliverable): the merge-ready tree is MECHANICALLY
    # RE-DERIVED from the three frozen refs (fork point dd178bc, main ccb9e7b,
    # standing tip c6dd5e6) and byte-diffed against the working tree. Nothing
    # hand-typed: every expected byte comes from the refs (the I108 F-2
    # sha-hazard law). Classes: VERBATIM-FROM-STANDING (blob-id equality),
    # RESTORED-FROM-DD178BC (blob-id equality), DERIVED (the 3 three-way
    # merges + the I109-delta surgeries + Gemfile/lock/CHANGELOG) re-derived
    # here and byte-diffed. Plus the def-census legs (the conflict
    # resolution's own measured numbers), the private-barrier structural law
    # (the I105/I117 silent-death class), and the named I108/overlay pins.
    S=c6dd5e6; B=dd178bc; M=ccb9e7b
    fail() { echo "FAIL construction: $1"; exit 1; }
    COPY=""
    for f in $(git diff --name-only $B $S); do
      case "$f" in
        lib/tart/core/loop.rb|lib/tart/core/poller.rb|lib/tart/tui.rb|tart.gemspec|Gemfile|Gemfile.lock|test/agent_loop_test.rb|test/chat_test.rb|test/kernel_carryin_test.rb|test/loop_test.rb|test/signal_hygiene_test.rb|test/test_helper.rb|CHANGELOG.md) ;;
        lib/tart/render/chat.rb|lib/tart/render/transcript.rb) ;;
        *) COPY="$COPY $f";;
      esac
    done
    [ -n "$COPY" ] || fail "the copy classification is empty (refs moved?)"
    for f in $COPY; do
      [ -f "$f" ] || fail "verbatim-from-standing file missing: $f"
      got=$(git hash-object "$f"); want=$(git rev-parse "$S:$f")
      [ "$got" = "$want" ] || fail "verbatim-from-standing drift: $f (want standing blob $want, got $got)"
    done
    for f in lib/tart/core/loop.rb lib/tart/core/poller.rb tart.gemspec test/kernel_carryin_test.rb test/loop_test.rb test/signal_hygiene_test.rb; do
      [ -f "$f" ] || fail "restored file missing: $f"
      got=$(git hash-object "$f"); want=$(git rev-parse "$B:$f")
      [ "$got" = "$want" ] || fail "restored-from-dd178bc drift: $f (want base blob $want, got $got)"
    done
    TD=$(mktemp -d /tmp/i118cd.XXXXXX)
    trap 'rm -rf "$TD"' EXIT
    for f in lib/tart/render/chat.rb lib/tart/render/transcript.rb; do
      mkdir -p "$TD/$(dirname "$f")"
      git show "$M:$f" > "$TD/$f.ours"; git show "$B:$f" > "$TD/$f.base"; git show "$S:$f" > "$TD/$f.theirs"
      git merge-file -L ours -L base -L theirs "$TD/$f.ours" "$TD/$f.base" "$TD/$f.theirs" || fail "the $f three-way re-derivation conflicts (the frozen hunk map moved)"
      cp "$TD/$f.ours" "$TD/$f"
    done
    git show "$S:test/chat_test.rb" > "$TD/chat.theirs"
    ruby -e 'p=ARGV[0];s=File.read(p);from="      assert_predicate kernel.input_seam, :stopped?, \"no orphan input-seam producer\"\n";to="      refute kernel.poller&.thread&.alive?, \"no orphan poller\"\n";n=0;s=s.gsub(from){n+=1;to};abort "chat revert #{n}" unless n==1;File.write(p,s)' "$TD/chat.theirs"
    mkdir -p "$TD/test"
    git show "$M:test/chat_test.rb" > "$TD/test/chat_test.rb.ours"; git show "$B:test/chat_test.rb" > "$TD/test/chat_test.rb.base"
    git merge-file -L ours -L base -L theirs "$TD/test/chat_test.rb.ours" "$TD/test/chat_test.rb.base" "$TD/chat.theirs" || fail "the chat_test three-way re-derivation conflicts"
    cp "$TD/test/chat_test.rb.ours" "$TD/test/chat_test.rb"
    for f in lib/tart/tui.rb test/test_helper.rb test/agent_loop_test.rb; do
      mkdir -p "$TD/$(dirname "$f")"; git show "$S:$f" > "$TD/$f"
    done
    cat > "$TD/surgery.rb" <<'RUBY'
    abort "usage: surgery.rb ROOT" unless ARGV[0]
    gsub1 = lambda do |path, from, to, label|
      s = File.read(path); n = 0
      s = s.gsub(from) { n += 1; to }
      abort "SURGERY_FAIL #{label}: expected 1 occurrence, got #{n}" unless n == 1
      File.write(path, s)
    end
    one = lambda { |s| s.sub(/\n\z/, "\n") }
    TUI = File.join(ARGV[0], "lib/tart/tui.rb")
    gsub1.call(TUI,
      one.call("    # +synthetic_pending?+, +input_wait_fds+, +cell_symbol+, +insert_before+,\n"),
      one.call("    # +synthetic_pending?+, +cell_symbol+, +insert_before+,\n"),
      "tui-doc-contract")
    gsub1.call(TUI,
      one.call("      # Returns an event object; +none?+ is true on timeout. The fd seam
          # (I109) means the kernel only ever calls this with timeout 0 — the
          # non-blocking ready-read, invoked when the input producer's selector
          # reported readiness. In headless (test-terminal) sessions this
          # returns immediately with a None event.
    "),
      one.call("      # Returns an event object; +none?+ is true on timeout. Releases the GVL
          # while blocked (crossterm), which is what makes the poller-thread
          # design viable. In headless (test-terminal) sessions this returns
          # immediately with a None event.
    "),
      "tui-poll-doc")
    gsub1.call(TUI,
      one.call("      # The input-wait fds for the kernel's fd-driven input producer (I109):
          # forwards to the gem's fd seam. EMPTY when no real terminal is behind
          # this session — the producer then no-ops and synthetic events remain
          # the test rail (there is NO polling timer in that shape). The gem
          # exposes its wake pipe at every seat; the tty fd only when stdin is a
          # tty (the same file description crossterm's source polls).
          # @return [Hash] <tt>{wake: Integer, tty: Integer}</tt>, or {}.
          def input_wait_fds
            fds = RatatuiRuby.input_wait_fds
            fds.key?(:tty) ? fds : {}
          end

    "),
      "", "tui-input-wait-fds-del")
    gsub1.call(TUI,
      one.call("      # Pushes a synthetic event from any thread. Thread-safe (Mutex-guarded
          # queue inside ratatui_ruby); drained by the loop kernel each frame.
          # The push also writes the gem's wake byte (the seam's self-waking
          # rail — the input producer unblocks the idle loop over the wake fd).
    "),
      one.call("      # Pushes a synthetic event from any thread. Thread-safe (Mutex-guarded
          # queue inside ratatui_ruby); drained by the loop kernel each frame.
    "),
      "tui-push-doc")
    TH = File.join(ARGV[0], "test/test_helper.rb")
    gsub1.call(TH,
      one.call("        # The pipe-backed input seam (I109): the kernel's input producer
            # parks on THESE fds exactly like a real session's — kernel tests
            # drive native + synthetic events through the REAL input path, not
            # a bypass. The :tty fd wakes on push_native (the producer answers
            # with the non-blocking poll_event(0)); the :wake fd wakes on
            # push_event (the producer drains it and pushes the :wake sentinel
            # when synthetic events are pending).
            @native_pipe_r, @native_pipe_w = IO.pipe
            @wake_pipe_r, @wake_pipe_w = IO.pipe
            [@native_pipe_w, @wake_pipe_w].each { |w| w.sync = true }
    "),
      "", "th-pipe-init-del")
    gsub1.call(TH,
      one.call("      # The input-wait fds double (the Session contract, I109): both pipes
          # present at every seat of this double.
          # @return [Hash] <tt>{tty: Integer, wake: Integer}</tt>.
          def input_wait_fds
            {tty: @native_pipe_r.fileno, wake: @wake_pipe_r.fileno}
          end

    "),
      "", "th-fds-double-del")
    gsub1.call(TH,
      one.call("        @events << event
            # The wake byte on the pipe-backed :tty fd (the producer's selector
            # reports readiness; poll_event(0) pops the event).
            @native_pipe_w.write(\"\\0\")
    "),
      one.call("        @events << event
    "), "th-push-native-del")
    gsub1.call(TH,
      one.call("        # The timeout-0 form is the fd seam's ready-read (I109) — no modeled
            # sleep; a nonzero timeout keeps the modeled blocking-poll sleep
            # (the shape the poller used to drive).
            sleep(@poll_timeout) unless timeout.zero?
    "),
      one.call("        sleep(@poll_timeout)
    "), "th-poll-event-revert")
    gsub1.call(TH,
      one.call("        @synthetic << event
            # The wake byte on the pipe-backed :wake fd — the self-waking rail
            # (the producer pushes the :wake sentinel; the idle loop's in-loop
            # drain dispatches).
            @wake_pipe_w.write(\"\\0\")
    "),
      one.call("        @synthetic << event
    "), "th-push-event-del")
    AL = File.join(ARGV[0], "test/agent_loop_test.rb")
    gsub1.call(AL,
      one.call("      assert_predicate kernel.input_seam, :stopped?, \"no orphan input-seam producer after interrupt\"
    "),
      one.call("      refute kernel.poller&.thread&.alive?, \"no orphan poller after interrupt\"
    "),
      "agent-loop-one-liner")
    puts "SURGERY_REDERIVED_OK"
    RUBY
    ruby "$TD/surgery.rb" "$TD" || fail "the I109-delta surgery re-derivation failed"
    git show "$B:Gemfile" | sed 's/gem "fast-completions", "0.9.0"/gem "fast-completions", "0.10.0"/' > "$TD/Gemfile"
    git show "$M:Gemfile.lock" > "$TD/Gemfile.lock"
    ruby -e '
      p = ARGV[0]; s = File.read(p); n1 = n2 = n3 = 0
      s = s.gsub("fast-completions (0.9.0) sha256=10402f6015ac2f68e10f945865457afc601ea01d7a4bb8a415563f1d4d4bf991") do
        n1 += 1
        "fast-completions (0.10.0) sha256=da6ea4cdead8927f49469f3e051ee22c1932f84fd6d125e7ab59368c597319ab"
      end
      s = s.gsub("fast-completions (= 0.9.0)") { n2 += 1; "fast-completions (= 0.10.0)" }
      s = s.gsub("fast-completions (0.9.0)") { n3 += 1; "fast-completions (0.10.0)" }
      abort "lock re-pin #{n1} #{n2} #{n3}" unless n1 == 1 && n2 == 1 && n3 == 1
      File.write(p, s)' "$TD/Gemfile.lock" || fail "the lock re-derivation failed"
    git show "$S:CHANGELOG.md" > "$TD/CHANGELOG.md"
    ruby -e '
      p = ARGV[0]; s = File.read(p)
      h1 = s.index("- **The last Thread in `lib/` is gone: the TUI input path is now fiber-native end to end (I109).**")
      abort "I109 bullet missing" unless h1
      tail = s[(h1 + 10)..]; nxt = tail.index("\n\n- **")
      abort "I109 bullet end missing" unless nxt
      s = s[0...h1] + tail[(nxt + 2)..]
      r = s.index("### Removed\n"); fx = s.index("### Fixed\n", r || 0)
      abort "Removed/Fixed headers missing" unless r && fx
      body = s[r...fx]
      abort "Removed carries more than the poller entry" unless body.scan(/^- \*\*/).size == 1 && body.include?("poller.rb")
      s = s[0...r] + s[fx..]
      File.write(p, s)' "$TD/CHANGELOG.md" || fail "the CHANGELOG re-derivation failed"
    drift=0
    for f in lib/tart/render/chat.rb lib/tart/render/transcript.rb test/chat_test.rb lib/tart/tui.rb test/test_helper.rb test/agent_loop_test.rb Gemfile Gemfile.lock CHANGELOG.md; do
      cmp -s "$TD/$f" "$f" || { echo "FAIL construction: derived-file drift: $f"; drift=1; }
    done
    [ "$drift" -eq 0 ] || exit 1
    for spec in "test/chat_test.rb 281" "test/render/transcript_test.rb 47" "test/agent_loop_test.rb 71" "test/session_test.rb 39" "test/settings_test.rb 49" "test/tools_test.rb 28" "test/tui_test.rb 24" "test/print_test.rb 9"; do
      set -- $spec; n=$(grep -c "def test_" "$1")
      [ "$n" = "$2" ] || fail "def census: $1 has $n defs (want $2 — the conflict resolution's own measured count)"
    done
    for f in test/chat_test.rb test/render/transcript_test.rb test/agent_loop_test.rb test/session_test.rb test/settings_test.rb test/tools_test.rb test/tui_test.rb test/print_test.rb test/kernel_carryin_test.rb test/loop_test.rb test/signal_hygiene_test.rb; do
      fd=$(grep -n "def test_" "$f" | head -1 | cut -d: -f1)
      pv=$(grep -n "^      private$\|^    private$\|^  private$" "$f" | head -1 | cut -d: -f1)
      if [ -n "$pv" ]; then
        [ -n "$fd" ] && [ "$fd" -lt "$pv" ] || fail "private barrier above test defs in $f (line $pv vs first def $fd — the I105/I117 silent-death class)"
      fi
    done
    for defname in test_winch_burst_collapses_to_one_sweep_at_the_frame_boundary test_first_post_winch_frame_presents_the_window_at_new_dims test_resize_sweep_completion_observable_and_input_liveness_holds test_sweep_slices_are_bounded_and_eventually_complete test_staged_sweep_is_byte_identical_to_one_shot test_winch_marks_all_stale_and_the_first_slice_covers_the_window test_osc8_overlay_geometry_epoch_change_reemits_all_visible test_osc8_overlay_rebuilt_row_identity_reemits_at_new_width; do
      grep -rq "def $defname" test/ || fail "the named pin def $defname is absent from the tree"
    done
    echo "CONSTRUCTION_OK rederived=9 verbatim=$(printf "%s" "$COPY" | wc -w | tr -d " ") restored=6 def_census=8 barrier=clean named_pins=8"
  expect:
    exit_code: 0
    stdout_match: CONSTRUCTION_OK
- id: i108-coexist
  ac: AC5
  cwd: repos/tart
  timeout: 600
  cmd: |
    # The coexistence proof (declared-RED at the standing base — the genuinely
    # new deliverable: main's I108 sweep scheduling AND the standing I111/I112
    # overlay additions alive on the SAME tree): the named I108 sweep pins run
    # green in the merged chat_test/transcript_test, the I105-era reweave pins
    # still run, the I111 overlay re-emission pins + the I112 image-overlay
    # pins run in their byte-copied files, and each named filter proves runs>0
    # (a 0-run filter is the vacuous-green hazard — asserted against
    # explicitly). Serial file runs, no parallel shard, the measurement prefix.
    # At the standing base the I108 pins are ABSENT (the standing branch forked
    # below I108) — the chat/transcript filters answer 0 runs, the clean FAIL.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q "^GIT" Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    fail() { echo "FAIL i108-coexist: $1"; exit 1; }
    run_filter() {
      f="$1"; pat="$2"; label="$3"
      out=$(env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest "$f" --name "/$pat/" 2>&1); ec=$?
      runs=$(printf '%s\n' "$out" | sed -n 's/^\([0-9]*\) runs.*$/\1/p' | tail -1)
      [ "$ec" -eq 0 ] || { printf '%s\n' "$out" | tail -6; fail "$label: ec=$ec"; }
      [ -n "$runs" ] && [ "$runs" -gt 0 ] || fail "$label: the name filter matched 0 runs (vacuous)"
      printf '%s: %s runs green\n' "$label" "$runs"
    }
    run_filter test/chat_test.rb "test_winch_burst_collapses_to_one_sweep|test_first_post_winch_frame|test_resize_sweep_completion" chat_i108_pins
    run_filter test/render/transcript_test.rb "test_sweep_slices_are_bounded|test_staged_sweep_is_byte_identical|test_winch_marks_all_stale|test_enqueue_mid_sweep|test_ctrl_o_mid_sweep_rebuilds|test_new_mid_sweep_clears|test_constant_width_staged" transcript_i108_sweep_pins
    run_filter test/chat_test.rb "test_sigwinch_reweaves_the_whole_transcript|test_resize_repaints_the_full_surface|test_sigwinch_latches|test_sigwinch_rebuilds" chat_i105_reweave_pins
    run_filter test/link_overlay_test.rb "test_osc8_overlay" i111_overlay_pins
    run_filter test/image_overlay_test.rb "test_" i112_image_pins
    run_filter test/tui_test.rb "test_resize_reshapes|test_termimg|test_chat_frame_submits_image_rows" tui_resize_and_image_pins
    echo "I108_COEXIST_OK i108_pins=1 sweep_pins=1 overlay_reemission=1 image_pins=1 same_tree=1"
  expect:
    exit_code: 0
    stdout_match: I108_COEXIST_OK
- id: parked-delta
  ac: AC6
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The parked-delta enumeration gate (declared-RED at the standing base):
    # the fd-seam park is FULLY SPECIFIED at lane time — every parked file's
    # byte content is pinned to a live ref (12 files == the standing tip's
    # blobs verbatim; poller.rb DELETED; chat_test.rb == the worktree's merged
    # file with the one frozen I109 line-pair re-seated) and the enumeration is
    # derived LIVE from I109's own commits (8579972 + 114ea3f — nothing
    # hand-typed, nothing leaks either direction by construction: any file
    # outside the enumeration keeps its merge-ready bytes). At the standing
    # base the chat_test swap has NO target (the seam line is present, the
    # poller line absent) — the clean declared-RED FAIL line. GREEN at the
    # delivered arm = the parked spec is satisfiable + exact; the driver's
    # landing-time construction (merge c6dd5e6 into the landed merge-ready
    # tip, conflicts resolved per this table) re-runs this gate at the
    # constructed branch + byte-diffs the probe reference probe/I118-parked.
    S=c6dd5e6
    fail() { echo "FAIL parked-delta: $1"; exit 1; }
    ENUM=$( (git show --name-only --format= 8579972; git show --name-only --format= 114ea3f) | sort -u)
    n=$(printf '%s\n' "$ENUM" | grep -c .)
    [ "$n" -eq 13 ] || { echo "FAIL parked-delta: the live I109 delta enumerates $n files (want 13 — the refs moved)"; printf '%s\n' "$ENUM"; exit 1; }
    for f in $ENUM; do
      case "$f" in test/chat_test.rb|lib/tart/core/poller.rb) continue;; esac
      git rev-parse "$S:$f" >/dev/null 2>&1 || fail "the standing tip lacks $f (the parked source is gone)"
      echo "parked $f == standing blob $(git rev-parse "$S:$f" | cut -c1-12)"
    done
    [ -f lib/tart/core/poller.rb ] || fail "the merge-ready tree lost lib/tart/core/poller.rb (the parked delta must be the ONLY thing that deletes it)"
    git show 114ea3f:Gemfile.lock | grep -q "revision: 4ad78c5e9433ee3d6d1ff42c41651b4027d58938" || fail "the 4ad78c5 pin is not the parked lock's revision"
    ruby -e '
      s = File.read(ARGV[0])
      seam = "      assert_predicate kernel.input_seam, :stopped?, \"no orphan input-seam producer\"\n"
      poller = "      refute kernel.poller&.thread&.alive?, \"no orphan poller\"\n"
      abort "FAIL parked-delta: the worktree chat_test still carries the seam line (this is not the merge-ready arm — the parked swap has no target)" if s.include?(seam)
      n = 0; s = s.gsub(poller) { n += 1; seam }
      abort "FAIL parked-delta: the parked chat_test swap expected 1 target, found #{n}" unless n == 1
      puts "parked test/chat_test.rb == the merged file with the one I109 line re-seated (swap applies exactly once)"' test/chat_test.rb || exit 1
    echo "PARKED_DELTA_OK enumeration=13-files live-derived sources=standing-tip poller=deleted 4ad78c5=pin-ridden chat_test=one-line-swap leaks=none"
  expect:
    exit_code: 0
    stdout_match: PARKED_DELTA_OK
- id: suite-par
  ac: AC2
  cwd: repos/tart
  timeout: 600
  cmd: |
    # PARALLEL-ONLY (the owner law). THE SUITE COUNT IS A FINDING, NEVER A
    # FROZEN LITERAL (this iteration's own gates govern the NEW lineage: the
    # plan's letter — main 1673 + the I110-I117 pin additions on the merged
    # tree; the measured value is recorded, not targeted). The gate proves:
    # 0 failures / 0 errors, the runner's coverage audit self-agrees
    # (runs == enum), the wall inside the 150s budget, and prints the runs
    # literal for the record. The declared I117-class pins ride in the
    # construction gate's def census; here the suite proves they RUN green.
    # Measurement prefix per the I112-I117 digests (PATH mise-shim scrub +
    # TART_* env scrub minus the exempt pair). Cache: t118cache (era-swapped).
    # Fork override: set ONLY when the lock carries a GIT section (the
    # standing base at rehearsal; NEVER at the delivered arm — published
    # resolution is the point of the split).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if grep -q '^GIT' Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    echo "ARM=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached) want=FINDING"
    ck_dir=${T118_CACHE:-$PWD/t118cache}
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
    printf '%s\n' "$pout" | grep -q '^PARALLEL_OK runs=[0-9]* assertions=[0-9]* failures=0 errors=0 ' || { echo "FAIL suite-par: the PARALLEL_OK shape moved (0F/0E required)"; exit 1; }
    cov=$(printf '%s\n' "$pout" | sed -n 's/^COVERAGE_OK runs=\([0-9]*\) enum=\([0-9]*\)$/\1 \2/p')
    [ -n "$cov" ] || { echo "FAIL suite-par: no COVERAGE_OK literal"; exit 1; }
    [ "$(echo "$cov" | cut -d' ' -f1)" = "$(echo "$cov" | cut -d' ' -f2)" ] || { echo "FAIL suite-par: coverage audit disagrees with the run count ($cov)"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=merge-ready runs=$(echo "$cov" | cut -d' ' -f1) finding=never-a-target parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: wire-golden
  ac: AC3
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
    # I118 amendment: the override is set ONLY when the lock carries a GIT
    # section (the standing base at rehearsal); at the delivered arm the
    # published lock makes bundler ignore it anyway — never setting it is
    # the fork-independence proof.
    if grep -q "^GIT" Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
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
- id: battery-sweep
  ac: AC3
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
    # convention (tmp/t118-<short3>): the parity-run-path anchor 'run-\d+/' is
    # cut by the 120-col pane when the out-dir name is longer (measured this
    # session — an out dir 2 chars longer moved the cut INSIDE the anchor and
    # surfaced a false candidate). Private-tmux prefix + BOTH rail kill
    # switches + HERDR_*/detection-env scrubs (the I112/I113 caps law).
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    # I118 amendment: the override is set ONLY when the lock carries a GIT
    # section (the standing base at rehearsal); at the delivered arm the
    # published lock makes bundler ignore it anyway — never setting it is
    # the fork-independence proof.
    if grep -q "^GIT" Gemfile.lock 2>/dev/null && [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    run_leg() {
      s="$1"; short=$(printf '%s' "$s" | cut -c1-3); out="tmp/t118-$short"
      TM=$(mktemp -d /tmp/t118tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      rm -rf "$out"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "$out" >"/tmp/t118-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      verdict=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
        s = ARGV[0]; ec = Integer(ARGV[1])
        wrap = ["+ of 2100 lines]", "-"].freeze
        j = JSON.parse(File.read("tmp/t118-#{s[0,3]}/summary.json"))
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
        *) ok=0; tail -5 "/tmp/t118-$short.log";;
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
```

## Builder Prompt

### core

# I118 fd-seam-split — lane `core` (repo tart)

You are the builder for ONE lane of iteration `fd-seam-split`: reconstruct the
standing lineage FORK-FREE so main can absorb the I110–I117 content. The
lane worktree is cut at `ccb9e7b` (main = I105 + I108); your deliverable is
the WORKING-TREE state of that worktree carrying the I110–I117 content with
the fork-dependent fd seam (I109 + its lock pin) surgically EXCLUDED, verified
green on PUBLISHED DEPS ONLY. The parked fd-seam branch is NOT your work —
it is specified per-file (§P) and constructed by the driver at landing.

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/cherry-pick/restore/…). `git show`, `git diff`, `git
  status`, `git hash-object`, `git merge-file` are allowed (reads + file
  ops). Do ALL construction as worktree FILE operations (`git show REF:path >
  path`, ruby edits). Leave the worktree DIRTY (uncommitted); never stage,
  never commit — the CLI owns commits.
- The three refs you build from are already in the object store:
  `dd178bc` (fork point), `ccb9e7b` (main = your base), `c6dd5e6` (the
  standing tip). NEVER touch the fork repo, the standing branch, or any
  remote.
- Every surgical edit is an EXACTLY-ONCE string replacement. A replacement
  count ≠ 1 means the source drifted — STOP and report a PHASE 0
  disagreement; never "fix" it silently.

## May touch (the frozen 47-path touch set — the standing stack's whole footprint)

bin/tart
  CHANGELOG.md
  Gemfile
  Gemfile.lock
  gems/tui-split-rig/lib/tui_split_rig/runner.rb
  gems/tui-split-rig/test/oracle_bin_test.rb
  lib/tart/agent/chat.rb
  lib/tart/agent/loop.rb
  lib/tart/agent/session.rb
  lib/tart/capabilities.rb
  lib/tart/core/loop.rb
  lib/tart/core/poller.rb
  lib/tart/identity.rb
  lib/tart/image_overlay.rb
  lib/tart/link_overlay.rb
  lib/tart/print.rb
  lib/tart/render/chat.rb
  lib/tart/render/edit_block.rb
  lib/tart/render/file_blocks.rb
  lib/tart/render/markdown.rb
  lib/tart/render/text.rb
  lib/tart/render/transcript.rb
  lib/tart/settings.rb
  lib/tart/terminal_images.rb
  lib/tart/tools/grep.rb
  lib/tart/tui.rb
  tart.gemspec
  test/agent_loop_test.rb
  test/capabilities_test.rb
  test/chat_test.rb
  test/image_overlay_test.rb
  test/kernel_carryin_test.rb
  test/link_overlay_test.rb
  test/loop_test.rb
  test/markdown_test.rb
  test/oracle_repin_test.rb
  test/print_test.rb
  test/render/edit_block_test.rb
  test/render/text_test.rb
  test/session_test.rb
  test/settings_test.rb
  test/signal_hygiene_test.rb
  test/subagents_e2e_test.rb
  test/terminal_images_test.rb
  test/test_helper.rb
  test/tools_test.rb
  test/tui_test.rb

## Must NOT touch

- Anything outside the 47 paths in repos/tart.
- `test/render/transcript_test.rb`'s 5 module-level-dead defs: they are
  MAIN'S OWN pre-existing state (the I105 stray-`end` class, documented in the
  file at :1069) — DO NOT resurrect, delete, or "fix" them.
- The wire/session golden literals, the retired v1.1.0 dist, repos/pi,
  repos/fast-llm, the promoted oracle worktree, ANY remote ref.
- No `bundle config set --local local.ratatui_ruby` — the whole point is
  the published resolution; the lock you build has no GIT section, so the
  override would be inert anyway and setting it is a PHASE 0.

## Measured spec-time facts (the delivered arm is PRE-VERIFIED — match it)

- The full construction was executed and verified at the probe this
  session: the three three-way merges produce ZERO conflict markers (the
  hunk ranges are disjoint); the suite at the arm is **1765 runs / 0F / 0E /
  5S, wall ≈38 s** (a FINDING, not a target — self-derive, never aim);
  the wire golden is BODY `d7bb1b19…` exact at the canonical seat; the
  battery is 13/13 there. At the LANE seat the recorded classes may red:
  the wire BODY `<cwd>` pointer (one occurrence) and the s16/s9 battery
  seat-path classes — quote them, itemize them against
  `notes/spec-digest-20261123T062630Z-grep-resume-restore.md`, do NOT chase
  or amend anything to make them green at the lane seat.
- The lock re-pin ordering hazard (struck at the probe): the bare
  `fast-completions (0.9.0)` gsub ALSO matches the CHECKSUMS line prefix —
  do the checksum line FIRST or the published `da6ea4cd…` sha is silently
  lost while `bundle check` still passes.
- The 6 RESTORE-class files need NO write at all: your base (`ccb9e7b`)
  already equals `dd178bc` for them. The construction gate proves them
  blob-equal to `dd178bc` — verify, don't write.
- The frozen gates are in the Acceptance Criteria section of the arch file
  (`architecture/I118-fd-seam-split.md`); run the four declared-RED gates
  plus suite-par from YOUR seat after the construction; all must be GREEN
  at your arm. The gate bodies use the exact measurement prefix; the
  `t118cache/` suite cache dir is disposable (delete it before reporting
  if it exists — the I116/I117 bounds-check class).
- The spec's §C is the exact procedure — follow it in order; §P/§L are
  driver-owned context (read them, do not execute them).

## Hazards (read first)

- String interpolation inside single-quoted ruby -e strings does not
  interpolate — mind quoting when you script the exactly-once edits.
- Heredoc terminators must sit at column 0 of the script you write.
- No wall-clock asserts anywhere; the suite is PARALLEL-ONLY.
- Report format: the construction log (the 5 classes with per-class file
  counts), the suite tail verbatim, the gate outputs from your own seat,
  the PHASE 0 section, a STATUS line. Raw evidence only.

## The frozen Specification (verbatim from the arch file)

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

#### §C The construction (the frozen per-file table — execute exactly)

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

#### §P The parked fd-seam delta (the frozen per-file table)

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

#### §L The driver's landing checklist (POST-VERDICT, mechanical — not builder work)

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

### Lane plan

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

### core

# I118 fd-seam-split — lane `core` (repo tart)

You are the builder for ONE lane of iteration `fd-seam-split`: reconstruct the
standing lineage FORK-FREE so main can absorb the I110–I117 content. The
lane worktree is cut at `ccb9e7b` (main = I105 + I108); your deliverable is
the WORKING-TREE state of that worktree carrying the I110–I117 content with
the fork-dependent fd seam (I109 + its lock pin) surgically EXCLUDED, verified
green on PUBLISHED DEPS ONLY. The parked fd-seam branch is NOT your work —
it is specified per-file (§P) and constructed by the driver at landing.

## The ground rules (binding)

- The builder guard denies every git WRITE verb (commit/push/merge/rebase/
  checkout/branch/cherry-pick/restore/…). `git show`, `git diff`, `git
  status`, `git hash-object`, `git merge-file` are allowed (reads + file
  ops). Do ALL construction as worktree FILE operations (`git show REF:path >
  path`, ruby edits). Leave the worktree DIRTY (uncommitted); never stage,
  never commit — the CLI owns commits.
- The three refs you build from are already in the object store:
  `dd178bc` (fork point), `ccb9e7b` (main = your base), `c6dd5e6` (the
  standing tip). NEVER touch the fork repo, the standing branch, or any
  remote.
- Every surgical edit is an EXACTLY-ONCE string replacement. A replacement
  count ≠ 1 means the source drifted — STOP and report a PHASE 0
  disagreement; never "fix" it silently.

## May touch (the frozen 47-path touch set — the standing stack's whole footprint)

bin/tart
  CHANGELOG.md
  Gemfile
  Gemfile.lock
  gems/tui-split-rig/lib/tui_split_rig/runner.rb
  gems/tui-split-rig/test/oracle_bin_test.rb
  lib/tart/agent/chat.rb
  lib/tart/agent/loop.rb
  lib/tart/agent/session.rb
  lib/tart/capabilities.rb
  lib/tart/core/loop.rb
  lib/tart/core/poller.rb
  lib/tart/identity.rb
  lib/tart/image_overlay.rb
  lib/tart/link_overlay.rb
  lib/tart/print.rb
  lib/tart/render/chat.rb
  lib/tart/render/edit_block.rb
  lib/tart/render/file_blocks.rb
  lib/tart/render/markdown.rb
  lib/tart/render/text.rb
  lib/tart/render/transcript.rb
  lib/tart/settings.rb
  lib/tart/terminal_images.rb
  lib/tart/tools/grep.rb
  lib/tart/tui.rb
  tart.gemspec
  test/agent_loop_test.rb
  test/capabilities_test.rb
  test/chat_test.rb
  test/image_overlay_test.rb
  test/kernel_carryin_test.rb
  test/link_overlay_test.rb
  test/loop_test.rb
  test/markdown_test.rb
  test/oracle_repin_test.rb
  test/print_test.rb
  test/render/edit_block_test.rb
  test/render/text_test.rb
  test/session_test.rb
  test/settings_test.rb
  test/signal_hygiene_test.rb
  test/subagents_e2e_test.rb
  test/terminal_images_test.rb
  test/test_helper.rb
  test/tools_test.rb
  test/tui_test.rb

## Must NOT touch

- Anything outside the 47 paths in repos/tart.
- `test/render/transcript_test.rb`'s 5 module-level-dead defs: they are
  MAIN'S OWN pre-existing state (the I105 stray-`end` class, documented in the
  file at :1069) — DO NOT resurrect, delete, or "fix" them.
- The wire/session golden literals, the retired v1.1.0 dist, repos/pi,
  repos/fast-llm, the promoted oracle worktree, ANY remote ref.
- No `bundle config set --local local.ratatui_ruby` — the whole point is
  the published resolution; the lock you build has no GIT section, so the
  override would be inert anyway and setting it is a PHASE 0.

## Measured spec-time facts (the delivered arm is PRE-VERIFIED — match it)

- The full construction was executed and verified at the probe this
  session: the three three-way merges produce ZERO conflict markers (the
  hunk ranges are disjoint); the suite at the arm is **1765 runs / 0F / 0E /
  5S, wall ≈38 s** (a FINDING, not a target — self-derive, never aim);
  the wire golden is BODY `d7bb1b19…` exact at the canonical seat; the
  battery is 13/13 there. At the LANE seat the recorded classes may red:
  the wire BODY `<cwd>` pointer (one occurrence) and the s16/s9 battery
  seat-path classes — quote them, itemize them against
  `notes/spec-digest-20261123T062630Z-grep-resume-restore.md`, do NOT chase
  or amend anything to make them green at the lane seat.
- The lock re-pin ordering hazard (struck at the probe): the bare
  `fast-completions (0.9.0)` gsub ALSO matches the CHECKSUMS line prefix —
  do the checksum line FIRST or the published `da6ea4cd…` sha is silently
  lost while `bundle check` still passes.
- The 6 RESTORE-class files need NO write at all: your base (`ccb9e7b`)
  already equals `dd178bc` for them. The construction gate proves them
  blob-equal to `dd178bc` — verify, don't write.
- The frozen gates are in the Acceptance Criteria section of the arch file
  (`architecture/I118-fd-seam-split.md`); run the four declared-RED gates
  plus suite-par from YOUR seat after the construction; all must be GREEN
  at your arm. The gate bodies use the exact measurement prefix; the
  `t118cache/` suite cache dir is disposable (delete it before reporting
  if it exists — the I116/I117 bounds-check class).
- The spec's §C is the exact procedure — follow it in order; §P/§L are
  driver-owned context (read them, do not execute them).

## Hazards (read first)

- String interpolation inside single-quoted ruby -e strings does not
  interpolate — mind quoting when you script the exactly-once edits.
- Heredoc terminators must sit at column 0 of the script you write.
- No wall-clock asserts anywhere; the suite is PARALLEL-ONLY.
- Report format: the construction log (the 5 classes with per-class file
  counts), the suite tail verbatim, the gate outputs from your own seat,
  the PHASE 0 section, a STATUS line. Raw evidence only.

## The frozen Specification (verbatim from the arch file)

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

#### §C The construction (the frozen per-file table — execute exactly)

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

#### §P The parked fd-seam delta (the frozen per-file table)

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

#### §L The driver's landing checklist (POST-VERDICT, mechanical — not builder work)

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

### Lane plan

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
