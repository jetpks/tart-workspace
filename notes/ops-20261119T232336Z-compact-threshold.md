# 2026-11-19 — driver compaction threshold + playbook re-send (owner ruling, inline)

## The ruling

Owner (architect-discuss seat, this date): the driver's compact-as-we-go cadence
(landed 2026-10-30, pi-extensions `26429ad`) compacted after **every child
launch** — ~5x per iteration (spec + builders + judge + narrator) on a 1M-window
driver, heavy amnesia churn. Tone it back: compact only over **max(150k tokens,
15% of the context window)** (identical numbers on the 1M driver). Inline work,
not a loop entry.

## What landed

**pi-extensions** (branch `project/compact-threshold`, 5 files, tests 87/87):

1. **Threshold guard is mechanical, in the tool** — `architect_compact`
   self-guards via `ctx.getContextUsage()` while driving: under
   `compactionThreshold(contextWindow) = max(150k, 15%·window)` the call is a
   normal no-op result (`structuredContent.skipped`), never an error. Call
   cadence stays prompt-side ("after every child launch, while a child is in
   flight") — flight state is only model-knowable; frequency is now mechanical.
   Unmeasurable usage (`tokens: null` / undefined) skips — skipping never stalls
   a loop. Only a pi build with no `getContextUsage` at all keeps the old
   always-compact behavior. Non-driving calls stay unconditional (explicit
   intent).
2. **Playbook re-send after every compaction** — the coupled defect: pi's own
   threshold/overflow compactions carry no `customInstructions` (verified in pi
   core: `session_before_compact` results can only cancel or supply a whole
   `CompactionResult`; no injection field), so raising the deliberate threshold
   made a playbook-less auto-compaction the likely first-fire. Fix without pi
   changes: on `session_compact` (fires for EVERY compaction) the extension
   re-sends the playbook verbatim via `pi.sendMessage` (quiet custom message,
   `triggerTurn: false`). Keep-essentials now survive deliberate AND auto
   compactions uniformly. Verified `display: false` custom messages still reach
   the LLM projection (pi `session-manager.ts` → `createCustomMessage` → model
   context).

**space-architect** (branch `project/compact-cadence-wording`, docs-only):
`skill/architect-action/SKILL.md` launch-step wording synced to the
threshold-guarded contract; CHANGELOG `[Unreleased]`. Rides the next gem tag —
no urgency; the installed skill's old wording remains true (cadence unchanged),
the tool self-guards regardless.

## Expected effect

~5 compactions/iteration → roughly one every 2–4 iterations on the 1M driver
(depending on tend chatter). Fewer re-ground-from-disk episodes, fewer amnesia
defects; pi's own overflow recovery remains the hard backstop and now carries
the playbook too.

## Rollout order

1. Merge pi-extensions PR → `architect install-extensions` pulls from GitHub
   main (ExtensionInstaller PACKAGE_SOURCE), live on the next loop launch.
2. space-architect PR merges whenever; wording goes live at the next gem tag +
   `architect install`.

## Rejected alternatives (recorded)

- Prompt-side "only compact if over 150k" — models can't self-assess token
  counts; the threshold had to be mechanical in the tool.
- Flat 150k on all windows — on a small-window pin it means "never
  deliberately", pushing everything to the (previously playbook-less)
  auto-compaction path. `max()` was ruled instead.
- `session_before_compact` customInstructions injection — not implementable
  against today's pi API (result type has no such field). A pi-core
  `SessionBeforeCompactResult.customInstructions` field is the someday-cleaner
  path; not needed while the re-send hook exists.
- Config key in architect.yaml — routing-only file; threshold is a named
  constant. Tunability is scope creep until wanted.

## Release + rollout tail (same day)

Both PRs merged by owner (pi-extensions #7 → 7f9c347, space-architect #128 →
21a9d1f). **space-architect 9.9.3 released**: main `2d0d24f` (skill wording +
ruby 4.0.10 bump: gemspec minimum >= 4.0.10, mise.toml/.ruby-version/Rakefile
+ e2e `mise exec` pins all 4.0.10; local suite 714 runs 0 failures; CI
ruby-tests/security-audit/mutation all green) → tag `v9.9.3` → release
workflow published, smoke-tested, GitHub release created.

Machine rollout (per ops-20261115T0352Z-mise-gem-extensions prevention rules):
global mise now pins `ruby = "4.0.10"` (exact — was floating "4.0", the exact
failure mode the note warns about) and `gem:space-architect = "9.9.3"`;
fresh shim install is warning-free. `architect install --force` updated the
action skill (threshold wording) and reconciled the extension from GitHub
main — installed copy verified at 7f9c347 with `compactionThreshold` +
`session_compact` re-send present. Role playbooks unchanged (no playbook
changes in this release). Note: shells activated before the mise flip still
see the 9.9.2 bin dir in PATH until restarted — the shim resolves 9.9.3.

## tart ruby 4.0.10 (same day, owner: "push it to main")

tart main `3e3b8a2` (post PR #26 merge `e5c8453`): `.ruby-version` 4.0.9 →
4.0.10; CI matrix dev leg pinned `4.0.10` exact (was floating `"4.0"`), the
`3.4` floor leg keeps floating; `required_ruby_version >= 3.4` unchanged
(tart is the repo the owner's "keep the minimum on the 3.4 branch" ruling
actually describes — its CI tests the floor). Local parallel suite on
4.0.10: 1621 runs, 0 failures, 0 errors. CI on main: tests (3.4) ✓,
tests (4.0.10) ✓. No tag — tart is not released from tags.
