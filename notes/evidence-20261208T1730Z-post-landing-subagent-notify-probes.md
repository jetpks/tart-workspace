# Post-landing probe: subagent notify defects A and B on `main` @ 3f4a046

I124 landed as PR #45 (`3f4a046`). This is the live oracle: six cheap children
(`worker`, `zai/glm-5.3-flash:low`, one `sleep N` each then a one-line reply) run
from a session resumed on the post-merge code, staged to reproduce each trigger
condition from `notes/finding-20261208T0540Z-subagent-notify-lost.md`. Evidence is
the session record's `subagent-notify` custom_message entries plus each run dir's
`status.json`/`result.json`.

Session: `~/.tart/sessions/--Users-eric-architect-spaces-20261009-pi-port--/2026-12-08T17-20-20-957Z_01a256ab-abdd-75bb-bec7-0bb0a3c1dbbd.jsonl`
(last human message 17:20:54.828Z; every notify below landed with no human input)

## Results

| Probe | Trigger staged | Old-code expectation | Observed on new code |
|---|---|---|---|
| A1 `01a256ac-7cfa…` | child completes **during a 20 s tool call** in the parent run | wake dropped mid-run → strand until human (`after_human` / `NEVER_LANDED-while-rescuable`) | `completed` 17:21:36.379 → **notify 17:21:41.000** (4.6 s, run-end drain), no human |
| A2 `01a256ac-7d15…` + B-sibling `01a256ac-7d33…` | two children complete **while a sibling is still in flight** (19 % population-B exposure); parent keeps its run alive | (B) one may be silently reaped `failed`; (A) notify stranded | both `completed`, no stale-run text; notifies **batched 17:22:33.613** — lag 50.3 s / 28.7 s = exactly the remainder of the parent's run |
| C `01a256ad-d26b…` | owned child **SIGKILLed** mid-flight (`kill -9` 17:22:57), sibling in flight | box sweep may fabricate the "stale-run reconciliation" repair and/or silently reap; no notify | `state=failed`, `result.json {"output":"","success":false}` (settle shape, **zero** stale-run text), sibling untouched; **notify "failed (no output)" 17:23:05.722** |
| D `01a256ae-4057…` | completion after a scheduled compaction (missed the overlap — compaction took ~10 s, child 33 s) | — | notify 17:23:45.115 via ordinary idle wake |
| E `01a256ae-e35b…` | child completes **inside the compaction window** (the 28-min case) | wake dropped mid-compaction → strand until human types | compaction `4131443f` recorded 17:24:05.893; **notify 17:24:05.950 — 57 ms later**, via the post-run exit-check drain, round opened unprompted |

All six probe run dirs carry no `stale-run reconciliation` text; every owned record
reached its final state through the watcher/settle path, never the reaper.

## Verdict

- **Defect A**: notify lands at the next opening after a mid-run completion, with
  no human message, within the run (4.6 s) or at the run end (lag bounded by the
  parent's own run length). No `after_human` shape.
- **Defect B**: finished children with siblings in flight settle `completed`; the
  box sweep no longer touches owned records. The crash case notifies `failed`
  honestly instead of vanishing behind a fabricated stale-run story.
- **Compaction window** (A5's 28-min specimen): completion mid-compaction is held
  and drained at the exit check immediately after the compaction — 57 ms, not 28 min.
- No live regression found; nothing to tear down (probe run dirs under
  `~/.tart/subagents/` serve as the evidence and are left in place).

Control: `01a256ad-d28c…` (120 s sibling) still running at note time; it settled
at 17:24:45.892Z and its notify was recorded **14 ms later** (17:24:45.906Z) — the
ordinary idle-wake path, unchanged and immediate.

Note: this session holds no driver playbook, so the compaction's playbook re-send
(`next-turn-trigger-turn-false`, the known one-extra-turn deviation) was not
exercised by probe E; it needs a driver session to observe.
