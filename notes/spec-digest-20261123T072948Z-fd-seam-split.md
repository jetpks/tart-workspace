# Spec digest — I118 fd-seam-split FROZEN (2026-11-23T07:29Z)

Facts for the judge / the driver / the next spec. No narrative. (fd-seam-split
plan `notes/plan-20261123T070000Z-fd-seam-split.md` ENTRY 1 — the ONLY entry,
ordinal 118; the previous digest is
`notes/spec-digest-20261123T062630Z-grep-resume-restore.md` (I117), whose
conventions are ALL carried forward binding.)

## The frozen iteration

- Iteration `fd-seam-split` (ordinal 118), arch file
  `architecture/I118-fd-seam-split.md`. **Freeze SHA (space.yaml):**
  **`fc91f30c496d3dbd3b4b1ce0766cf23154ecf7c0`** (the prompt-recording commit
  "I118: dispatched"; the sha-recording commit is `54fbe88`). ONE lane `core`
  (repo tart, 47-path touch set = EXACTLY the standing stack's footprint
  `git diff --name-only dd178bc c6dd5e6`; the lane is NOT yet provisioned —
  the driver provisions with `architect provision fd-seam-split --base
  ccb9e7b`; the `--base` is REQUIRED, see below).
- Operative rehearsal stamp (all eight gates cold at the standing base
  `repos/tart @ c6dd5e6`, the rehearsal seat): **`build/rehearse/
  I118-fd-seam-split-20261123T002800.143890.md`** = **4 GREEN / 4 RED** —
  GREEN exactly on the four standing guards (`suite-par` — count-agnostic by
  construction, printed runs=1754 at the base; `wire-golden` FULL — BODY
  `d7bb1b19…` exact at the canonical seat; `battery-sweep` 13/13 incl. s16
  ec=0; `oracle-pins`), RED exactly on the four declared-RED new-deliverable
  gates, each with the clean discriminating line quoted in the arch file's
  rehearsal declaration (`fork-free` "seam tokens present:
  lib/tart/core/loop.rb:119: input_seam = InputSeam.new(@session, queue:
  @events)…"; `construction` "restored-from-dd178bc drift: lib/tart/core/loop.rb
  (want base blob e3ef6144…, got 4a3e3b5d…)"; `i108-coexist`
  "chat_i108_pins" — the I108 pin filter answers 0 runs at the standing base;
  `parked-delta` "the merge-ready tree lost lib/tart/core/poller.rb"). The
  stamp's analyzer lines are the standing advisory-noise class (I108–I117).
- The session's delivered-arm pre-verification (the standing discipline —
  the I117 probe/t117 precedent): the FULL merge-ready construction was
  executed in a scratch worktree and all eight gates run GREEN at BOTH
  seats. Probe refs, kept for the judge/driver (LOCAL, never pushed):
  `probe/I118-fd-seam-split` @ `f24260b` (the merge-ready candidate tree,
  checked out at `build/wt18`) and `probe/I118-parked` @ `709d455` (the
  parked arm, parents `f24260b` + `c6dd5e6`). Tear both down + the
  `build/wt18` worktree POST-INTEGRATION.

## The contract (one paragraph)

Reconstruct the standing lineage FORK-FREE so main can absorb I110–I117, and
specify the fd-seam park (the plan's two deliverables). The lane (base
`ccb9e7b` = origin/main = I105 + I108) delivers the merge-ready tree as its
WORKING-TREE state via the frozen construction table (§C): 32 byte-copies
from `c6dd5e6`, 6 pure-I109 restores that need NO write (base == `dd178bc`
for them), 3 three-way merges (main's I108 hunks x the standing hunks —
DISJOINT, `git merge-file` resolves all three with ZERO conflict markers,
measured), 5 surgical I109-delta reverts (tui.rb 4 edits, test_helper.rb 6,
agent_loop_test 1 line, CHANGELOG −2 entries, Gemfile −fork pin), and the
lock = main's published resolution + the 3 fast-completions 0.10.0 lines
(CHECKSUMS LINE FIRST — see hazards). The parked branch (driver, at landing)
= `git merge --no-ff c6dd5e6` into the landed `project/pi-1.6-merge` tip,
13-file delta = the I109 content verbatim (12 standing blobs + poller deleted
+ chat_test one-line re-seat), nothing else in either direction. PR
mechanics: the merge-ready PR (base main) opens; PR #32 closes with the
pointer; `project/pi-1.6-repin-base` deletes (AFTER #32 closes); the parked
tip fast-forwards remote `project/ratatui-event-fd-seam` from `114ea3f` (PR
#31's head becomes the park — retitle + comment). NO PUSH beyond those two
PR branches; the owner lands PRs.

## MATERIAL facts recorded (the judge must know)

- **The suite count is a FINDING, never a target**: **1765 runs / 0F / 0E /
  5S** at the delivered arm, measured TWICE (probe worktree + canonical seat
  with the arm staged), wall 38.4–38.8 s = main's 1673 + the I110–I117 pin
  additions (22+24+28+3+0+2+13). The parked arm's suite is green too:
  **1763/0F/0E/5S** (1765 − 2 = the I109-era membership arithmetic), run
  under the fork's local-override resolution. suite-par asserts 0F/0E +
  coverage runs==enum + wall≤150s and PRINTS the count.
- **`test/render/transcript_test.rb` runs 42 of its 47 defs at the delivered
  arm** — the 5 module-level-dead defs are MAIN'S OWN PRE-EXISTING state
  (the I105 stray-`end` class, documented in the file at :1069; main's file
  also runs 42, measured). NOT a merge regression; explicitly out of scope
  (the spec forbids "fixing" them).
- **Per-file def census frozen in the construction gate** (the conflict
  resolution's own measured numbers): chat_test 281, transcript_test 47,
  agent_loop_test 71, session_test 39, settings_test 49, tools_test 28,
  tui_test 24, print_test 9.
- **The coexistence proof, measured**: I108's sweep pins (3 chat + 7
  transcript I108-only + the I105 reweave pins) AND the standing I111/I112
  pins (8 link_overlay + 12 image_overlay + 4 tui) all run GREEN on the SAME
  tree at the delivered arm.
- **The wire golden is exact at the canonical seat with the delivered arm
  staged**: BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params `d4cc39c6…` +
  SESSION_GOLDEN_OK; battery 13/13 with s16 ec=0 (no seat class at the
  canonical seat). Lane-seat reds (if any at the builder's seat) are the
  RECORDED I105-F9 `<cwd>` / s16-s9 seat classes — re-prove at the canonical
  seat, never amend.
- **The expected-conflict map, measured**: main's I108 hunks (chat.rb 7 at
  :177–:955; transcript.rb 12 at :54–:923; chat_test 2 at :2097/:2112) vs
  the standing hunks (chat.rb 1 at :2105 — the overlay submissions;
  transcript.rb 2 at :541/:871; chat_test the I109 one-liner at :1658) are
  DISJOINT — all three merges auto-resolve with zero markers. The parked
  merge conflicts ONLY in CHANGELOG/Gemfile/Gemfile.lock (both sides changed
  them) — resolve to the STANDING side; render/chat + render/transcript
  auto-resolve to the merge-ready side.
- **The fork-independence token sweep**: zero
  `input_wait_fds|InputSeam|input_seam|event-fd-seam` hits anywhere in the
  standing tree OUTSIDE I109's own 13-file set. The delivered arm boots
  PUBLISHED gems with NO override: ratatui_ruby 1.5.0 (`input_wait_fds`
  ABSENT from the module), fast-completions 0.10.0 (checksum
  `da6ea4cd…` byte-matched).
- **The real defect the delivered-arm pre-verification caught** (the I115
  PHASE-0 checksum class, struck AGAIN): the lock re-pin's bare
  `fast-completions (0.9.0)` gsub ALSO matches the CHECKSUMS line prefix —
  checksum-first ordering is load-bearing or the published `da6ea4cd…` sha
  is silently lost while `bundle check` still passes. The construction gate
  re-derives the lock and would catch it, but the frozen §C ordering is the
  cure.
- **Ref state, re-verified**: origin/main `ccb9e7b` (PR #30's merge); local
  `main` was STALE at `dd178bc` — cured this session by
  `git fetch . refs/remotes/origin/main:refs/heads/main` (FF-only; note
  `architect sync tart` only syncs the CHECKED-OUT branch and refused while
  the untracked `t*cache` dirs existed — deleting them made the tree clean
  but sync still only reported "up to date" for the checked-out standing
  branch). `project/pi-1.6-merge` (local+origin) sits at `dd178bc`, an
  ancestor of everything — moving it is a FF. `origin/project/ratatui-event-fd-seam`
  @ `114ea3f` (PR #31's head; the loop never pushed the standing branch past
  the fork pin). `origin/project/pi-1.6-repin` @ `c6dd5e6` (PR #32's head).
  `origin/project/pi-1.6-repin-base` @ `3f3ab9d` (PR #32's base; deleted at
  landing). The fork: `origin/event-fd-seam` @ `994ec9f`, `4ad78c5` still an
  ancestor (verified).

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT
  (the socket is LOAD-BEARING for every signed commit — a commit without it
  HANGS).
- CLI sequence (exact): `architect new fd-seam-split` (scaffold — the FIRST
  call timed out at 120 s but CREATED the iteration; a second call confirmed
  "already exists") → `architect section fd-seam-split grounds --from
  /tmp/i118/grounds.md` (`343715cb`) → `… specification --from
  /tmp/i118/SPEC-head.md` (`6353bf78`; re-run once to fix the ```lanes fence
  indentation — YAML needs `  touch:` at TWO spaces with items at FOUR;
  a `    touch:` fence makes `parse_lanes` raise "mapping values are not
  allowed in this context") → `… acceptance-criteria --from
  /tmp/i118/AC-prose.md` (`7180c74a`; the fence assembled from the eight
  cold-verified gate bodies `/tmp/i118/gates118/*.cmd` by
  `/tmp/i118/build-ac-fence.rb`, round-trip-proven gates=8/8) → prompt built
  BY SCRIPT (`/tmp/i118/build-prompt.rb`: fresh lane header + the frozen
  Specification extracted verbatim from the arch file, headings downshifted
  one) to `/tmp/i118/prompt-core.md`, copied cmp-verified (sha
  `203f3811bdb23877c7af94febfdf937b2da746fa8e23009ba2ea40344e85275c`) to
  `build/I118-fd-seam-split-core/prompt.md`, recorded via `architect section
  fd-seam-split prompt --from /tmp/i118/prompt-record.md` (REPLACE, not
  --append — a first `--append --lane core` plus a second `--append` had
  doubled the `### core` subsection; the replace form writes the whole
  section; commit `fc91f30`, the freeze SHA) → `architect rehearse
  fd-seam-split --color never` (4G/4R) → `architect freeze fd-seam-split`
  (sha-recording `54fbe88`).
- `architect verify fd-seam-split` PRE-PROVISION refuses with the provision
  divergence message (the lane isn't materialized; without `--base` the
  sync refuses: main and project/ratatui-event-fd-seam have genuinely
  diverged) — **`architect provision fd-seam-split --base ccb9e7b` is
  REQUIRED** (the `--base` skips the sync and cuts exactly the given ref).
- The tart suite prefix: unchanged from I117 (`P=`/`U=` scrubs + `env $U -u
  BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle
  exec rake test:par`; cache dir `t118cache/`, era-swapped). The disposable
  `t*cache` dirs at repos/tart were DELETED this session (they made
  `architect sync` see a dirty tree); the suite gate re-creates `t118cache`
  on demand — delete it before `architect merge` if the bounds check balks
  (the I116/I117 class).
- The canonical-seat re-prove recipe (used for every delivered-arm gate
  run): `git -C repos/tart checkout --detach f24260b` (the candidate tree
  staged at the canonical path) → run the gate bodies → `git -C repos/tart
  checkout project/ratatui-event-fd-seam` (byte-exact restore; the checkout
  was clean). The judge can do the same with the lane arm.
- The construction re-derivation gate (`construction`) rebuilds the expected
  tree from the refs and byte-diffs — it needs `git merge-file` (NOT a
  denied git verb for the builder: the deny list covers merge, not
  merge-file) and `git hash-object`/`git show`/`git diff` (all reads).
  `/bin/sh` hazard: a `case` inside `$( )` breaks on the `)` of case
  patterns — build shell lists with plain `for` loops, never command
  substitution around case.

## Repo seams this iteration touches or discovered

- Touching (lane `core`, repo tart): the 47-path touch set (the standing
  stack's whole footprint — `git diff --name-only dd178bc c6dd5e6`); of
  those, the 6 pure-I109 restores need NO builder write (base == dd178bc),
  so the actual worktree delta vs `ccb9e7b` is 41 paths (32 modified + 9
  new).
- Discovered — **provision's base resolution**: without `--base`, provision
  syncs `project.integration_branch` (currently
  `project/ratatui-event-fd-seam`) from the repo default branch and REFUSES
  on divergence — for THIS iteration the explicit `--base ccb9e7b` is the
  only correct cut. `project.integration_branch` becomes
  `project/pi-1.6-merge` only when the driver runs `architect merge …
  --into project/pi-1.6-merge` (the merge_lane! writer).
- Discovered — **the parked-merge rerere**: re-running the parked
  construction replays the CHANGELOG/Gemfile/lock resolutions from git's
  rerere cache ("Resolved 'Gemfile' using previous resolution") — the
  driver's construction is deterministic; still verify per the frozen §P
  table.
- Discovered — `architect sync` syncs only the CHECKED-OUT branch; a stale
  local `main` needs `git fetch . refs/remotes/origin/main:refs/heads/main`.
- Untouched: repos/pi, repos/fast-llm, repos/RatatuiRuby (the fork — this
  iteration never touches it), pi-extensions, the promoted oracle worktree,
  the standing branch, every remote ref. NOTHING was pushed this session.

## House conventions the next spec must honor (deltas; the I117 list carries)

- The suite count is a FINDING — this fence's suite-par is count-agnostic;
  do not resurrect any past iteration's want literal (past gates were
  lineage-bound BY DESIGN; the plan's own letter).
- The wire-golden normalized digester (`<ORACLE_PKG>` + BODY `d7bb1b19…`)
  + the lane-seat `<cwd>`/s16/s9 classes: re-prove at the canonical seat,
  never amend. The fork-override legs in rig gates must be GIT-SECTION
  CONDITIONAL (never set at a published-resolution arm — the override is
  the rehearsal-seat-only need).
- Gates: mechanical re-derivation from refs beats hand-typed sha tables (the
  I108 F-2 hazard); `/bin/sh`: no `case` inside `$( )`; heredoc terminators
  at the gate body's column 0; multi-line-tolerant greps; always assert
  runs>0 on name-filtered minitest legs (a 0-run filter exits cleanly — the
  vacuous-green hazard).
- The lane-worktree bounds check tolerates ONLY the disposable `t118cache/`
  scratch (delete before merge); no builder commits, ever (the guard denies
  git writes — construction is file ops: `git show > path`, `git
  merge-file`, ruby edits).
- The next spec's integrate lands on `project/pi-1.6-merge` (the new
  integration branch after the driver's merge), NOT on the standing branch.
- The gem sequence stays 0.10.0; ratatui_ruby published 1.5.0 on the
  merge-ready lineage; the parked branch keeps the `4ad78c5` fork pin until
  the owner's rework lands (re-seating is FUTURE work, explicitly not a
  spec item until the owner chars it).

## Decisions taken (one-line reasons)

- D-base-main: the lane cuts at `ccb9e7b` (origin/main), not the standing
  tip — the deliverable IS main+content; the standing-tip base would force
  driver-side branch surgery the CLI's merge checks can't express.
- D-builder-file-ops: the builder delivers a dirty worktree (the guard
  denies git writes); the construction is 100% expressible as file
  operations — `git show`, `git merge-file`, `git hash-object` are allowed.
- D-construction-classes: the 5-class table (copy/restore/merge/surgery/
  lock) — every byte traceable to a ref; the construction gate re-derives
  the whole tree and byte-diffs (no hand-typed shas anywhere).
- D-parked-merge: the park is a MERGE of the standing tip (history
  preserved, no rebase/force-push), conflicts to the standing side for
  CHANGELOG/Gemfile/lock — the parked diff is then exactly the I109 delta
  (measured 13 files, 12 standing blobs verbatim).
- D-pr31-retarget: PR #31's head branch (remote
  `project/ratatui-event-fd-seam`) fast-forwards to the parked tip (its
  ancestry includes `114ea3f`); retitle + comment. The LOCAL standing
  branch never moves.
- D-suite-finding: count-agnostic suite gate (the plan's own law);
  no-def-death proven by the per-file def census + the private-barrier
  structural check instead of a frozen runs literal.
- D-transcript-test-42: main's own 5 pre-dead defs stay dead (byte-held vs
  main; resurrecting them would pollute the merge-ready diff and the
  parked delta).
- D-cache-delete: the `t*cache` dirs are disposable era caches (deleted
  this session; regenerable) — they made `architect sync` see a dirty tree.

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the construction table + the 47-path touch set +
   the zero-marker auto-merges (the semantic proof is the coexistence +
   suite gates, not the textual cleanliness).
2. OQ-2 (frozen): ratify the suite count as FINDING (1765 twice) + the
   frozen per-file def census + the 42-of-47 transcript_test pre-existing
   dead-def state.
3. OQ-3 (frozen): ratify the parked merge construction + the PR-#31
   retarget mechanic (the FF push to remote `project/ratatui-event-fd-seam`).
4. OQ-4 (frozen): ratify the PR mechanics as driver-owned POST-VERDICT
   steps (the no-push law carves out exactly the two PR branches) +
   the close-#32-then-delete-base order.
5. OQ-5 (frozen): ratify that NO past frozen gate is resurrected.
6. Watch: if PR #31/#32 or the fork lands mid-entry, the lane re-specs on a
   fresh lineage (the PR-#28 precedent) — a new spec, never an amendment.
7. Watch: the lane-seat wire/battery reds are the recorded seat classes —
   the judge re-proves at the canonical seat by staging the lane tree
   (`git -C repos/tart checkout --detach <lane integrate sha>` and restore
   after; the checkout is clean).
8. Watch: the driver's landing checklist (arch file §L) is mechanical but
   includes the ONLY sanctioned pushes — verify the pushed refs are exactly
   `project/pi-1.6-merge` and `project/ratatui-event-fd-seam` (the parked
   tip), plus the `project/pi-1.6-repin-base` deletion, and NOTHING else.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`/tmp/i118/prompt-core.md`**
  (345 lines: the lane header composed fresh — the one-lane intro, the ground
  rules (guard law), the 47-path may-touch list, the must-not list, the
  measured spec-time facts (delivered-arm 1765, zero-marker merges, the
  seat classes), the hazards (exactly-once edits, the lock checksum-order
  hazard, quoting, no wall-clock), + the frozen Specification section
  extracted from the arch file verbatim by `/tmp/i118/build-prompt.rb` with
  headings downshifted one level), copied byte-identical (sha
  `203f3811bdb23877c7af94febfdf937b2da746fa8e23009ba2ea40344e85275c`,
  cmp-verified) to **`build/I118-fd-seam-split-core/prompt.md`**, recorded
  via `architect section fd-seam-split prompt --from
  /tmp/i118/prompt-record.md` (the `### core` + body form; commit
  `fc91f30`, the freeze SHA). The recorded `### core` subsection
  re-extracted and byte-compared against the scratch: IDENTICAL (345/345
  lines).
- Section scratch sources: `/tmp/i118/grounds.md`, `/tmp/i118/SPEC-head.md`
  (Specification + the ```lanes fence, generated from
  `/tmp/i118/touch-47.txt` = `git diff --name-only dd178bc c6dd5e6`),
  `/tmp/i118/AC-prose.md` + the eight gate bodies at
  `/tmp/i118/gates118/{fork-free,construction,i108-coexist,parked-delta,
  suite-par,wire-golden,battery-sweep,oracle-pins}.cmd` (all cold-verified
  at BOTH arms this session: the delivered arm `probe/I118-fd-seam-split`
  @ `f24260b` — staged at the canonical seat, all eight GREEN — and the
  standing base `repos/tart @ c6dd5e6` — 4 GREEN guards + 4 clean RED) →
  assembled into the ```gates fence by `/tmp/i118/build-ac-fence.rb`
  (round-trip-proven gates=8/8; wire-golden/battery-sweep carried from the
  I117 frozen fence with the GIT-conditional override amendment + the
  t117→t118 out-dir swap; oracle-pins carried verbatim).
- Post-landing: the driver provisions `--base ccb9e7b`, dispatches lane
  `core` as a TART SUBAGENT (effort HIGH) into
  `build/I118-fd-seam-split-core/wt`, judges + merges
  `--into project/pi-1.6-merge`, then executes the §L landing checklist.
  The judge may diff the lane against the probe refs
  (`probe/I118-fd-seam-split` @ `f24260b`, `probe/I118-parked` @ `709d455`,
  LOCAL, at `build/wt18`) — the pre-verified arms; tear all three down
  post-integration with the lane worktree.
