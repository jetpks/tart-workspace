# Narrative — the test-infrastructure trilogy (I102 hold resolved; I103, I104 landed)

## I102 `kb-upstream-port` — HOLD RESOLVED BY EVIDENCE (2026-11-21)

The parked post-integrate re-gate closes without a transcript run: the
frozen battery is era-pinned (suite literal 1621/1650, adaptive on
grep_deadline presence; the tree is now legitimately at 1654 runs after
I103's conversions preserved membership and I104 added 4 pins), so a re-run
at the successor tip would FAIL on runs-drift by construction — theater,
not proof. The hold's actual question — was the I102 integration broken by
the 2026-11-21 morning red? — is answered by evidence:

1. The morning red's deterministic mechanism was the ambient `TART_*` env
   leak from the driver seat (`notes/finding-20261121T2330Z-*`), not the
   integration, not load, not io-event.
2. Every subsequent cold suite run at tips CONTAINING I102's content is
   green: I103 judge (1650/0F/0E/5S, scrubbed seat), I104 judge + builder
   (1654/0F/0E/5S serial AND parallel, laden AND scrubbed seats — the
   laden-green is the kill-proof of the leak class).

I102 stands: judged CONTINUE, integrated `72e7209` (PR pending owner, one
of two now-stackable PRs), all four of its post-integrate FAILs
adjudicated (wire pin INVALID-as-written + corrected literal `25b2d9e9…`;
env class per the finding). Narration closed here.

## I103 `test-determinism` — landed

Judged CONTINUE (`2c26523`), AC1–6 PASS, OQ1–4 RATIFIED (OQ2 supersedes
the hand-summed 18-line C2 map with the mechanical 19-line literal).
Integrated `29a0e01`. The owner law (tests measure the thing) now ships:
170 wait_until walls + 83 sleeps + 44 deadline walls classified and
converted; six additive state-signal seams; D9's class dead; the
load-probe class green under 4 spinners. Two instrument defects were
caught and adjudicated the honest way (no gate amendments): the C2 map
arithmetic, and the wire BODY worktree-path normalization (J1, I104's
judge). Owner-routed residue: the s1 rig parity leg's MOTD
`[Extensions]` env-sensitivity (see I104's TMUX_TMPDIR law for the fix
shape).

## I104 `gate-velocity` — landed

Judged CONTINUE (`4ec16fc`), AC1–6 PASS, OQ1–5 RATIFIED. Integrated
`438d70f`; post-integrate satisfied by law (c)'s tree-identity proof
(first application, recorded in the Verdict). The measured wins: serial
253–255 s → parallel 44–47 s (5.5×) with exact runs/skips equivalence;
absent-arm cache replays a 300 s leg in 0.13 s; the require-time seat
scrub makes every gate seat-independent (laden = green); D9 retry arms
retired on cold proof; the `TMUX_TMPDIR` private-server prefix
de-seat-dependencizes the wire rig. Standing now: parallel-first for
suite measurement, serial stays canonical where golden-pinned.

## The through-line

Three iterations, one arc: the loop's own friction (failed gates, lost
wakes, hour-long verification legs) was treated as product work — root
caused (env leak, io-event#240 correlation, tmux global env), fixed in
the tree (determinism, scrub, parallel+cache), and frozen as law
(condition re-gates, seat-independence, budgeted arms). Gate wall per
iteration drops from ~23–29 min to ~8–10 min projected (one serial leg +
~46 s ×2 + cached absent arms). The queue resumes feature work at ENTRY 4
(`resize-reweave`).
