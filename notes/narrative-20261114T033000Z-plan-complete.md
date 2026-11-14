# pi-port / I94 issue-fixes — plan complete (CONTINUE 7/7) — 2026-11-14 03:30 UTC

## Where this sits

The pi-port space (20261009-pi-port) is the long-running program that has been rebuilding and hardening pi as **tart** (the `jetpks/tart` repo) through a rolling series of single-entry architect-loop plans. Over the past weeks the loop has worked through live-run defect programs: each round, the owner uses tart as their daily driver, files issues against main, and the loop root-causes, specs, builds, judges, and integrates the fixes. This plan — `notes/plan-20261114T012359Z-tart-issue-fixes.md` — is exactly that shape: one entry, iteration **I94 `issue-fixes`**, two disjoint lanes aimed at the two live issues the owner filed against tart main (issues #14 and #15). With this narration, the plan is complete; there is no separate verdict-landed narration.

## What the iteration was for

Both defects are trust defects in the owner's daily driver. **Issue #15** was the nastier of the two: the edit tool wrote the file first (`File.binwrite`), then generated display metadata, and the diff-lcs `Hunk` recipe — the only path that produced the unified patch — crashed on certain multi-edit shapes, so the tool reported *failure* while the file already carried the edits. The model's only picture of the filesystem is the tool result, which made this a data-integrity lie, not a cosmetic bug. The seat had verified three stacked causes: the write-before-metadata ordering, the diff-lcs 1.6.2 `Hunk#unified_diff` nil crash, and bare `{error: e.message}` text with no class or site.

**Issue #14** was simpler and arguably worse: the wake ferry in `bin/tart` was wired to `TUI.push_event`, a class-level method that **does not exist** (only `Session#push_event`, an instance method). Since I48, every subagent completion notify and every supervisor ask had been silently swallowed by a rescue — detached async runs blocked on decisions that never arrived, because the wake contract was load-bearing but its wiring had never once executed under test (all existing tests injected a fake push).

## What happened

The plan ran through I94 as specced and the judge returned **CONTINUE with 7/7 acceptance criteria passing**. Cold gates were clean across the board: 8/8 per lane tree and 8/8 at the integrated tree, with the suite at 1541 runs per lane and 1547 integrated, all failures-zero / errors-zero / 5 skips, under the standing TERM-prefixed gate command. Forensics were fully clean: `architect verify` 8/8, zero-diff frozen architecture file, no builder commits, exact frozen touch sets, and PHASE 0 all ACCEPT (the only headline wrinkle was W3's "reaper's notify" phrasing being unsatisfiable as written; the builder's real owned-async settle path was ruled strictly more real, and all Grounds questions were ratified/accepted).

The shipped fixes match the plan's intent precisely. For #15: metadata now generates before the write with a degrade-to-nil guard and a frozen warn (so a metadata crash can never flip a completed mutation into an error result), and the diff-lcs `Hunk` recipe was deleted outright — one `line_diff_parts` recipe now serves both display and patch, which was the seat's preferred "one diff engine instead of two" direction. For #14: a new `wake_bridge.rb` seam (`Subagents.wake_bridge(session)`) now wires the real closure at `bin/tart`, regression tests drive the real bridge-to-reactor path headless with zero keypresses, and the supervisor `surface` rescue warns with `kick_wake` parity. Twelve new test pins landed across two test files.

Everything integrated to branch **`project/issue-fixes`**, HEAD `645a3db` (lane commits `e2395ad` and `3c1e780`, merges `1d51e79` and `645a3db`), with teardown verified — worktrees removed, lane branches deleted, prompts/reports/scratch preserved under `build/I94-issue-fixes*/`.

## Mid-loop turbulence, handled

Two things moved under the loop's feet, both absorbed cleanly. First, **PR #16 squash-merged mid-spec**, moving `origin/main` from `a8fd712` to `cd13c83`; the owner ruled a re-base, the spec re-pinned its suite literals (1535 base → 1541 lanes → 1547 integrated), both defects were re-verified live at the new base (their files were byte-identical across the two bases), and the two flake classes at the old base were dropped as already cured by I88/I90. Second, **routing changed mid-loop**: the slow `kimi-coding/k3` was dropped everywhere — spec/judge/architect now run `zai/glm-5.3` high, builder/narrator unchanged on `zai/glm-5.3-flash`. The judge for this iteration ran on the new model.

## On course?

Yes, and finished. The verdict landed where the plan aimed: both filed issues have cure commits sitting on `project/issue-fixes` awaiting the owner's push and PR, the invariants the plan demanded (metadata independence, real-wake-path testing) are pinned by tests, and nothing out of scope was touched — the I48 landing rail, drain semantics, Poller, and web tools are all intact.

## What's next

Owner-side queue, in their hands: push `project/issue-fixes`, open the PR with `fixes #14` / `fixes #15`, then cut the 0.2.1 patch release off main. The I89 io-event upstream dossier sits filed-at-owner's-pace under the standing patience ruling (never chase socketry threads). Cosmetic residue awaiting an owner call: `t90*/` scratch dirs in `repos/tart` and one detached spec-time worktree (`tmp/t94-spec/base-wt2`). Judge-recorded residual risks are minor and documented in the completion report — patch bytes intentionally differ from the old recipe exactly where the old recipe round-tripped wrongly, trailing-newline machinery remains unbuilt (spec-excluded, same behavior as before), and internal-invariant ArgumentErrors stay bare per the ratified class line.
