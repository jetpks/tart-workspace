# Correction — `project/pi-1.6-merge` is NOT un-landed; its content has been on `main` all along

**Owner-caught (2026-12-08):** after the driver pushed `project/pi-1.6-merge` and opened PR #46
at the owner's request, the PR's diff view showed no changes. The owner asked; the driver
verified; the driver's earlier claim was WRONG.

## What is true (measured at `main` = `ba6db1f`)

- `git diff main project/pi-1.6-merge` is **EMPTY** (identical trees) after the driver's merge of
  `main` into the branch (`15bcf32`). A merge can only produce an identical tree if the branch
  carried NO content `main` lacked.
- The lineage's work reached `main` through **PR #33** (`7b9a83c`, which merged this branch at
  `c8d2d70` = the I118 integrated tip) and then the **per-feature PRs #35 compaction-cadence,
  #36 env-dollar-templates, #41 e2e-scratch-collision, #42 land-stack-chain, #43
  intercom-temp-race, #44 model-catalog-refresh** — whose histories carry the SAME lane
  integrate commits under NEW SHAs (`e7db319 lane transport: integrate`, `017371f` / `f77dc7e` /
  `2a8a21a` / `de1f910 lane core: integrate`, `ca6188e test: scrub FIREWORKS_API_KEY…`) beside
  the branch's own `38bb175` / `d5c9fe9` / `c03fb49` / `66b9338` / `b0a30f3` / `a07ecd5` /
  `2c1b60c`. Spot-check: I122's `lib/tart/mcp/http.rb` is on `main` via `e7db319` + `017371f`.
- `git cherry main project/pi-1.6-merge` reports the 7 non-merge commits as `+` ONLY because
  patch-ids are context-sensitive — the re-based copies were computed against different parents.
  Patch-id inequality is NOT evidence of un-landed content; the tree diff is the evidence.

## What the driver got wrong, and where it is written

The claim "the un-landed `project/pi-1.6-merge` lineage (I110–I123, 13 commits, NO PUSH) is the
owner's landing call" was inferred from `git log main..project/pi-1.6-merge` (commit-SHA
reachability: 13 commits not reachable from `main`) and a merge-base divergence count (17/13) —
never from a tree comparison. It appears in:
- `notes/plan-20261208T0548Z-subagent-notify-delivery.md` — standing context, post-landing
  follow-up 3, and the "integration branch" paragraph;
- `notes/spec-digest-20261208T075600Z-subagent-notify-delivery.md` §5/§7 (inherited from the plan);
- `notes/report-20261208T0949Z-subagent-notify-delivery.md` — post-landing follow-up 1;
- `notes/driver-20261208T1020Z-push-and-prs.md` (this one still describes #46 as landing the lineage);
- the first spec brief and the judge brief ("that lineage is un-landed and has diverged").
Those records stand as written (history); THIS note supersedes the claim everywhere.

## Consequences

- **PR #46 is CLOSED** (nothing to land; the branch's merge commit `15bcf32` is harmless).
- **Basing I124 on `main` @ `ba6db1f` was still correct** — for the right reason: `main` already
  carried everything; there was never a lineage to wait for. The "landing order" question is moot.
- **PR #45 (`project/subagent-notify-delivery` → `main`) is the only open landing.**
- Lesson for the next grounding: "un-landed?" is a TREE question (`git diff main <branch>`),
  never a reachability question (`git log main..<branch>`), whenever a project branch has been
  partially merged by per-feature PRs.
