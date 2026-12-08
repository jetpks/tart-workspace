# Landing — I124 `subagent-notify-delivery` is on `main` (PR #45, merge `3f4a046`, 2026-12-08T17:16:46Z)

- `origin/main` = `3f4a046` "Merge pull request #45 from jetpks/project/subagent-notify-delivery"
  (a true merge — `c2f45fe` is an ancestor). `repos/tart` fast-forwarded to it and switched
  back to `main`. The remote branch `project/subagent-notify-delivery` still exists (not
  auto-deleted; the owner's call). PR #46 (pi-1.6-merge) CLOSED as empty — see
  `notes/correction-20261208T1030Z-pi-1.6-merge-is-landed.md`. PR #31 (I109 fd-seam) is the
  owner's held work — left alone by direction.
- **Live-ness:** `~/bin/tart` → `repos/tart/bin/tart` — tart runs from this checkout, so every
  tart process started after the fast-forward runs the I124 code (A: run-end next-turn drain;
  B: owned records never reaped; the event-queue watcher). Any session booted BEFORE the
  fast-forward (including the driver session that ran this loop) still runs the old code in
  memory and remains exposed to A and B until restarted — both defects are parent-side.
- **The oracle is now armed:** after a day of real use on the new code, re-run
  `notes/evidence-20261208T0540Z-subagent-notify-audit/classify.py` against the fresh spaces'
  session dirs — population B must be 0 and A's `after_human` / `with_other_notify` /
  `NEVER_LANDED-while-rescuable` classes must be 0. The BEFORE specimen in this space: run
  `01a254aa-bd26-78ab-9f5c-79102b298e03` (population B, 2026-12-08T08:17:42Z).
- **Now on `main` too, by design:** the one itemized parity deviation
  `next-turn-trigger-turn-false` (the architect-driver playbook re-send self-turning after a
  mid-drive compaction — one extra model turn per compaction). Backlog; a small iteration.
- ARCHITECT.md's I124 lines still read "NO PUSH — the owner lands" (written at the verdict,
  true then). Flip to LANDED-on-main at the owner's word (architecture/ edits are theirs to
  approve).
