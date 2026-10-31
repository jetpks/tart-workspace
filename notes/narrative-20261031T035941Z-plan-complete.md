# io-event-raise-patch plan closed — I91+I92 both CONTINUE, upstream-ready fix integrated on the fork (2026-10-31T03:59:41Z)

The io-event-raise-patch program is closed. The two-entry plan
(`notes/plan-20261030T181034Z-io-event-raise-patch.md`) set out to finish what I89 started:
that forensics iteration had proved by elimination that tart's swallowed-cancellation defect
lives in io-event's own cross-thread raise bookkeeping — the defect class that forced the
interrupt-delivery belt (I90) into tart as a production guard. This program's job was to
catch the mechanism at line level, fix it upstream-ready, and hand the owner everything
needed to land it in `socketry/io-event`. Both entries landed CONTINUE and the completion
report is at `notes/report-20261031T035941Z-io-event-raise-patch-complete.md` (committed
`0d1da81`). This note absorbs the final verdict-landed for I92 — one narration for the close.

## What happened, in arc order

**ENTRY 1 — `raise-mechanism` (I91, judged CONTINUE, 7/7 AC).** The investigate-only spike
delivered more than confirmation: it *refuted the dossier's thesis with a replacement*.
The dossier suspected a pending ready-queue entry racing the cross-thread raise; the
instrumented trace shows the ready queue EMPTY at raise time. The real mechanism is an
**unwoken deferral**: the cross-thread raise is refused by CRuby, async rescues the
`FiberError` and defers the cancel as a `Cancel::Later` via `Scheduler#push` →
`IO_Event_Selector_ready_push` — which queues an INTERNAL entry **without waking the parked
selector**. The entry then sits behind a selector blocked in kevent (3599.8 s in the caught
firing): the cancel call returns, the target fiber's ensure never runs, permanent loss.
The fix-shape recommendation follows directly: guarantee-delivery via a blocked-gated
wakeup in `IO_Event_Selector_ready_push`, in the shared C path — and the epoll
reproduction (Linux container leg) is exactly what rules out a backend-local fix.

**ENTRY 2 — `raise-fix` (I92, judged CONTINUE, 8/8 AC, integrated).** The judge ruled the
final entry clean and the work is merged: lane `core` landed on the fork's integration
branch, merged as `0fc00ce` in `repos/io-event`, fork tree clean, loop index updated
(`fcac3cd`). The fix is minimal by design — +30/−0 across `selector.c` and `select.rb`
(the pure-ruby Select backend carried the same unwoken-push hazard, so the spec froze one
fix shape covering both; `selector.h` untouched, all native backends byte-frozen). The
regression test is RED on the unpatched tree and GREEN patched; the suite grew to
323/21/344 (1040 assertions) — exactly the delta the frozen spec predicted. Deterministic
verification flipped both directions: DELIVERED patched, SWALLOW_DETERMINISTIC unpatched.
The frozen dual-platform protocol ran with live control arms on both platforms —
darwin PATCH_VERIFIED (patched 0/300 firings vs control 3/105), linux PATCH_VERIFIED
(0/300 vs 2/58). The PR body the owner files is at
`build/land/io-event-pr-body-20261031T032858Z.md`.

One defect was recorded along the way: the `deterministic-leg` gate text had a
relative-path bug (`S=../scratch` combined with a `cd` into the canonical tree). The frozen
text stands unamended; the builder filed COMPLETE_WITH_CONCERNS with logs preserved under
`build/I92-raise-fix-core/scratch/logs/`, and the judge ruled ACCEPT on intent after
independently re-running both arms. It is recorded as a re-freeze candidate in the index.

## On course?

Exactly on course, and fast — both entries landed in roughly a day against a plan that
anticipated the full budget. The load-bearing ENTRY ordering held (the fix spec was built
from the caught mechanism, not the refuted dossier thesis — which is precisely why the
invalidate-stale-entry fix shape was rejected in favor of guarantee-delivery). The
scope-zero discipline held in ENTRY 1 and the fork stayed clean through ENTRY 2's one
PR-sized patch. Nothing in the plan's intent is left undone inside the loop.

## What's next — the owner landing chain

Everything remaining is deliberately owner-side, per the plan's post-landing ruling:
1. **File the upstream issue** from `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md` —
   before the PR, and disclosing the `Select::Waiter` firing caveat from I91's verdict.
2. **Push the fork integration branch** (`0fc00ce` on `jetpks/io-event`) and **open the PR**
   to `socketry/io-event` using the prepared body.
3. tart's pins (io-event 1.22.1 + the I90 belt) **stay until upstream merges and releases**;
   a future program will handle the pin-bump and the belt-retirement decision.

The loop itself has no further entries. With the defect caught, patched, and verified on
both selector backends, the reason tart's belt exists is now one owner-filed PR away from
retirement.
