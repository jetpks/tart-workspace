# pi-port · I99 subagent-session-ownership · PLAN COMPLETE · 2026-11-15T21:55Z

The tart port space (20261009-pi-port) has closed the subagent-session-ownership
plan — a single-iteration plan, one entry (I99), one lane, verdict CONTINUE,
integrated. The completion report lives at
`notes/report-20261115T214600Z.md`; this narration absorbs its final
verdict-landed and is the owner's catch-up record.

## What this iteration was for

The defect came out of the owner's live runs: tart's subagent runs root
(`~/.tart/subagents`) is global per user, and nothing stamped on disk said whose
run a directory belonged to. A freshly launched tart session therefore adopted
another session's running subagents — it listed and rendered the foreign status
box, accepted steer and stop requests against it, and worse, actually killed the
foreign child process and wrote its result.json and status.json. That is both a
pi-parity gap and a safety defect (cross-session kill), and it was measured red
at base with a hermetic probe before any code moved. The spec digest
(`notes/spec-digest-20261115T203325Z-subagent-session-ownership.md`) and the
architecture file (`architecture/I99-subagent-session-ownership.md`) carry the
root-cause detail; the plan itself is
`notes/plan-20261115T200131Z-subagent-session-ownership.md` (space commit
`53786ed`).

## What landed

The cure follows the oracle (pi-subagents, the ownership law itself predating
the 0.79.1 freeze; re-verified against the installed 0.88.1 — the extension
moved versions mid-day and the judge re-read the cites cold): a `sessionId`
stamp written into status.json at spawn, plus admission control at the runs
registry's entry points — the fleet sweep, disk-based run lookup, and the
supervisor channel's request scan, where the run dir is derived from the request
path rather than the payload's run id. Render, box, chat, and tool files stayed
byte-identical because the registry becomes owned-only by construction.

Verification held throughout: the rehearsal ran the defect shape inside the gate
at 7 GREEN / 0 RED / 0 BROKEN; the builder's suite came in at exactly 1601 runs
(twice, 0 failures, the +8 declared pins) with the absent arm leaking and the
delivered arm cured; the judge ran the full battery cold three times plus the
isolation arms and `architect verify` 4/4, with all open questions ACCEPTed.

Integration landed lane `core` as `bebb220` on `project/schema-seam-parity`
(parent = the I98 base `8952654`), worktree torn down and the landed tree clean.
The branch is now ahead of origin by two integrated iterations (I98 + I99,
unpushed — pushing stays owner-routed). The space record closed CONTINUE in the
index at `67b3a80`, with space.yaml's verdict recorded as `continue`.

## The judge's findings — all ACCEPT, nothing re-opened

The verdict carried three concerns, all accepted and resolved architect-side:

- A frozen-fence defect (a one-word vocabulary mismatch between the delivered
  isolation gate's grep and its embedded probe) was repaired and the freeze
  re-pinned at `7576904` — the I41 precedent — with a new gate-idiom law added:
  grep literals must match the vocabulary of the probe they embed.
- The standing Gemfile.lock heal residue (I85/I86) was accepted as known;
  the worktree was left at zero lock movement.
- The isolation probe's absolute require path was accepted with raw outputs
  kept, and a second gate-idiom law recorded: probes pin their tree, never an
  absolute path into the space checkout.

## Where this sits in the arc

This closes the schema-seam-parity program's second integrated entry on its
branch, in the standing exact-parity discipline (BRIEF §8, native subagents per
§6). The work is on course: the defect the plan named is mechanically cured and
proven both red-then-green, with the judge's rulings all in the accepted column.

## What's next — owner-routed follow-ups

Four items are declared, not defended, in the completion report:

1. One-time cleanup of pre-I99 directories under `~/.tart/subagents` — they are
   now invisible to every session (tolerated; the disk leak is the plan's named
   follow-up).
2. Session succession (pi's `session-succession.js`) was NOT ported — a resumed
   parent's earlier async runs are foreign by design.
3. I98 + I99 sit unpushed on `project/schema-seam-parity`.
4. The next defect is already queued and ruled: the foreground
   `contact_supervisor` ask that hangs invisibly mid-turn, with a three-leg fix
   scope (busy-run delivery, foreground attention marks, blocked-parent
   auto-reply valve), captured in `new_problems.md` @ `c68bda6` plus the owner
   ruling @ `45e5ddf`.
