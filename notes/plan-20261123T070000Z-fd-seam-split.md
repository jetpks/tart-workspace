# Plan — fd-seam-split (carve the fork-dependent fd seam out of the standing lineage so main can absorb everything else; park the fd seam for future work)

Operator plan 2026-11-23. Owner ruling this session: the fork (jetpks/RatatuiRuby#1)
is REWORKING and the owner is "not ready to move forward with it, nor the associated
change to tart" — but wants everything else merged. Repo in scope: **tart** only.
One ENTRY, one lane. NO PUSH beyond the PR branches (the owner lands PRs).

## Standing context (the spec reads this; binding)

**The lineage fact that forces surgery:** the standing branch
`project/ratatui-event-fd-seam` @ `c6dd5e6` is a linear stack whose BOTTOM is the
fork-dependent piece — `114ea3f` (the Gemfile.lock fork pin) + I109's lane commit
(the fd seam: the poller deletion, `Core::Loop::InputSeam`, the ratatui_ruby
gemspec→Gemfile fork pin) — and whose TOP is everything else: I110 (gfm-tables),
I111 (osc8-hyperlinks), I112 (terminal-images), I113 (zero-diff spike), I114–I117
(the pi-1.6-repin program). GitHub can only slice the TOP off a stack (that is how
PR #32 was built); merging "everything else" to main requires RECONSTRUCTING the
lineage without the bottom. Additionally the standing branch forked from `dd178bc`
— it does NOT contain I108 (resize-sweep-scheduling, merged to main via PR #30),
so the reconstruction lands onto a main whose `render/chat.rb`, `render/transcript.rb`,
`test/chat_test.rb`, `test/render/transcript_test.rb` carry I108's rewrites while the
standing branch's versions of those files were built on the I105-era shapes. Textual
conflicts in those regions are EXPECTED and are the core of the lane's work.

**The fork-independence fact (measured across I110–I117's verdicts):** no iteration
above I109 consumes any fork API — I110 markdown, I111's overlay (the osc52
direct-write idiom + `Tart::Capabilities`), I112's images, I114's oracle repin,
I115's fast-completions 0.10.0 pin (published), I116 print/summary, I117 grep/resume
are all pure-tart against the PUBLISHED ratatui_ruby 1.5.0 gem. The fork dependency
lives entirely in I109's diff. The split branch must therefore run green on
PUBLISHED DEPS ONLY — that is the acceptance property.

**Facts the spec re-verifies, never trusts:** main @ `ccb9e7b` (= I105 + I108, PRs
#29/#30); the standing tip `c6dd5e6`; the pre-repin tip `3f3ab9d` (PR #32's pinned
base); the exact per-iteration lane commits on the standing branch (`git log
dd178bc..c6dd5e6 --first-parent` — each iteration is ONE lane commit + ONE merge
commit); fast-completions 0.10.0 published with the byte-matched checksum; the
owner's reworked fork branch `event-fd-seam` @ `994ec9f` (with `4ad78c5` still an
ancestor — the locked revision stays fetchable; the parked fd-seam branch keeps its
`4ad78c5` pin and will need re-seating to the reworked API as FUTURE work, explicitly
NOT this plan's).

**Verification gates.** `bundle exec rake test:par` at `repos/tart` under the frozen
measurement prefix (env-scrub; parallel-only; HERDR_* + the dual rail kill switches
`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none` on every rig-bearing leg — the standing
law). Suite membership SELF-DERIVES at the result (expect roughly main's 1673 + the
I110–I117 pin additions; the exact count is a FINDING, never a target). The parity
battery (s1–s10 at the v1.6.0 standing oracle per I114) + `WIRE_BODIES_OK` +
`SESSION_GOLDEN_OK` (the path-normalized wire-golden law: BODY `d7bb1b19…` at the
canonical seat). Gate hygiene: every gate cold-verified pre-freeze, declared-RED only
for genuinely new deliverables.

**Process laws (all standing, binding):** builders are TART SUBAGENTS; D4 (ambient
never shapes a test — the capability rails are scrub-exempt); D3 (cross-worker
isolation); no wall-clock; lanes fence INSIDE `## Specification` under a `## Lane
plan` heading.

## ENTRY 1 — iteration `fd-seam-split` (repo: tart, 1 lane `core`)

**Objective.** Split the standing lineage so main can absorb everything except the
fork-dependent fd seam, and park the fd seam as a clean delta for future work
against the owner's reworked fork. Two deliverables:

1. **The merge-ready branch `project/pi-1.6-merge`** (name changeable by owner):
   constructed at main, carrying the I110–I117 CONTENT (linearized — the merge
   commits drop; `114ea3f` and I109's lane commit are EXCLUDED), with every conflict
   resolved FORK-FREE: `Gemfile`/`Gemfile.lock` keep the GEMSPEC's ratatui_ruby
   published-1.5.0 resolution (the fork pin and its GIT lock section do NOT ride)
   plus fast-completions 0.10.0; `render/chat.rb`/`transcript.rb`/`test/chat_test.rb`/
   `test/render/transcript_test.rb` merge I108's sweep-scheduling WITH the I110–I117
   additions (both sides' pins must survive and RUN); the loop region keeps main's
   poller shape (I109 excluded) while I116's summarize semantics and I117's
   resume/grep/settings work rides; the rig `runner.rb` takes I114's promoted-oracle
   default arm on main's pre-I109 shape.
2. **The parked fd-seam branch** (the standing branch rebased onto the landed
   merge-ready branch, or an equivalent construction the spec freezes): its diff
   vs the new main = EXACTLY the fd-seam delta (the fork pin, the InputSeam, the
   poller deletion, the I109 test re-seats) — the future-work surface against the
   reworked fork. The standing branch's commits are NOT destroyed (history
   preserved; PR #31's head becomes the parked branch or is closed per the PR
   mechanics below).

**Acceptance direction (spec refines into frozen AC).**
- **Fork-independence, proven mechanically:** the merge-ready branch contains ZERO
  fork references — no `event-fd-seam` pin, no `input_wait_fds`/`InputSeam`
  consumers, no fork checkout requirement; a COLD seat (no repos/RatatuiRuby
  present beyond the lock's published sources) resolves all deps from rubygems and
  the full suite is green (self-derived count; every resurrected/re-seated pin from
  I110–I117 RUNS — count the defs, prove none went dead in the conflict resolution).
- **The parity surface holds at the new lineage:** the s1–s10 battery + the repin-era
  battery-sweep green at the v1.6.0 oracle; wire/session goldens exact under the
  path-normalized law; the I108 sweep pins (from main) AND the I111 overlay's
  resize-re-emission pins BOTH green on the same tree — the coexistence proof.
- **The parked delta is clean:** the fd-seam branch's diff vs the merge-ready
  branch is exactly the I109 content (enumerable: the fork pin lines, the
 InputSeam, the poller deletion, the I109 test re-seats) — nothing else leaks
  either direction.
- **PR mechanics:** the merge-ready PR (base `main`) is up for the owner's review
  with an honest body (the linearization note, the conflict-resolution inventory,
  the fork-independence proof); PR #31 is either retargeted to the parked branch
  with an explanatory comment or closed with the pointer (the spec freezes which;
  default: retarget + retitle as the fd-seam park); PR #32 is closed with a comment
  pointing at the new PR (its content merges via the new branch); the
  `project/pi-1.6-repin-base` branch is deleted.

**Grounds to read.** `git log dd178bc..c6dd5e6 --first-parent` on repos/tart (the
exact lane+merge commit pairs per iteration); each iteration file's touch set
(architecture/I109..I117); main's I108 diff (`architecture/I108-resize-reoccurring.md` —
the I108 index entry and iteration file for the sweep-scheduling shapes the merge
must preserve); `notes/plan-20261123T030434Z-pi-1.6-repin.md` (the repin program's
boundaries); `notes/narrative-20261123T-plan-complete-pi-1.6-repin.md`; the fork
state (`repos/RatatuiRuby` @ `origin/event-fd-seam` `994ec9f`, `4ad78c5`
ancestor-checked); PRs #31/#32 via `gh pr view`.

**Constraints.** The standing branch is NEVER force-pushed or destroyed (it is the
fd-seam history); the parked branch construction must not touch the fork repo; NO
push beyond the two PR branches; no frozen gates from past iterations are
resurrected (this iteration's own gates govern the new lineage; past gates were
lineage-bound by design); the owner merges the PR — the loop never does; the
fast-completions 0.10.0 pin and its byte-matched checksum ride unchanged; the
merge-ready branch's suite count is a FINDING, never a frozen literal.
