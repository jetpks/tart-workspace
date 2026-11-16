# pi-port · I100+I101 supervisor-ask & succession · PLAN COMPLETE · 2026-11-16T03:00Z

The tart port space (20261009-pi-port) has closed the supervisor-ask-and-
succession plan — two entries, one lane each, driven sequentially, both judged
CONTINUE at 6/6 acceptance criteria and integrated into the parity branch.
This narration absorbs the plan's final verdict-landed and is the owner's
catch-up record; the full driver report with every commit id lives at
`notes/report-20261116T030054Z.md`, and the plan itself is
`notes/plan-20261115T221939Z-supervisor-ask-and-succession.md`.

## Where this plan sits in the arc

The tart project is a line-by-line port of the pi agent harness onto the
fast-completions gem, held to an exact-parity done bar against the installed
pi-subagents oracle (re-verified at 0.88.1 — the version discipline the I99
program established). The two iterations in this plan came straight out of the
owner's live-run findings from 2026-11-15: one intercom defect and one
deliberately deferred parity feature, queued as the day's up-next pair.

## ENTRY 1 — I100 supervisor-ask-delivery: the foreground ask hang cured

The defect: when a foreground (sync) child issued a `contact_supervisor` ask
mid-run, nothing surfaced it — the parent loop was itself blocked in the
subagent tool call awaiting that child, the wake path no-ops during a run
(I48), and the ask therefore sat silent until the child hit the full
10-minute ask deadline. The cure ports pi's blocked-parent valve: the ask now
receives an immediate deterministic auto-reply (the adapted "Supervisor
unavailable" message, ~220 ms measured against a 2000 ms bound), the child's
error law surfaces that blocker verbatim so it reports and completes, and the
subagent box renders the asking child with `needs_attention` plus the asking
tool visible — the mark clears at terminal flip or dir-vanish. Mid-call
injection into blocking tool calls stays punted per the owner's standing
ruling (pi's own concession). Five production files changed plus a new 10-pin
test file; async ask paths and the standing intercom families stayed
byte-frozen; the suite floor grew 1601 → 1611.

Two mid-run events are worth the owner's attention, both handled without
weakening anything. First, the frozen valve-probe gate itself had a reply-path
defect — one directory too shallow — invisible at base but falsely fatal to
the delivered arm; the judge reproduced it first-hand and applied a one-token
architect-side repair with the freeze re-pinned (the I41/I99 precedent), while
the builder's independent correction diff-verified identical. Second, the
builder initially worked in the wrong tree (its PHASE 0 ask timed out —
ironically the very defect under cure — and it fell back to a wrong-premise
default); the driver steered the diff byte-identically into the lane worktree
and the judge's relocation audit found zero residue. Verdict CONTINUE 6/6;
lane `e8a6251` merged as `1497eef`, post-integration gates cold.

## ENTRY 2 — I101 session-succession: pi's succession chain ported

The feature: a session replaced in the same process (`/new` or resume) now
re-owns its predecessors' async runs, so the operator does not strand their own
running children as foreign orphans — the successor's surfaces list, steer,
stop, and read results for those runs. A fresh startup still inherits nothing
(the I99 crash-recovery default stands), and the operator can opt out via
`/leave-work`. The chain mechanics — the `Symbol.for` registry,
MAX_INHERITED_SESSIONS=8 / MAX_RECORDED_SESSIONS=64 bounds, the
back-and-forth de-dup and prune laws — came over from pi 0.88.1 verbatim, as
in-process registry only (no on-disk persistence, out of scope by plan).
Three production files plus a new 10-pin test file; the suite floor grew
1611 → 1621, and the two battery reds the judge saw were adjudicated as the
standing lock-heal class plus transient contention — reproduced and dismissed,
no fence defect, nothing weakened. Verdict CONTINUE 6/6 with all open
questions ratified; lane `74b3d88` merged as `973143da`, zero tree events from
the builder this time (the I100 steer evidently held).

## Course assessment

On course. Both entries landed as scoped, with the plan's exclusions (mid-call
injection, runs-root relocation, pre-I99 orphan leak) respected, the oracle
re-verified independently by spec, builder, and judge, and the floor growth
exactly the declared pins (1601 → 1621, 0 failures, the standing 5 skips).
The process held under stress: both the frozen-gate defect and the wrong-tree
builder excursion were caught, steered, and audited clean without any
weakened gate or a rewrite of the frozen record.

## What's next

`project/schema-seam-parity` sits at `973143da` (I100 + I101 merged),
unpushed — pushing and the PR call remain owner-routed per standing practice;
`origin/main` is still the PR #24 base. The queue's next item is defect 3
(queued `4b6c6a9` in `new_problems.md`): the subagent box labels sync runs
`async subagent · background`; the fix direction is label-by-fact, with
I100's attention marks riding the same box.
