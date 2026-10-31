# io-event-raise-patch / I91 raise-mechanism verdict landed — CONTINUE, mechanism caught line-level (2026-10-31T02:31:36Z)

The io-event-raise-patch program is a two-entry plan (notes/plan-20261030T181034Z-io-event-raise-patch.md)
aimed at the swallowed-cancellation defect that I89 proved lives in io-event's own raise-transfer
bookkeeping — the defect class that forced tart's interrupt-delivery belt (I90). ENTRY 1
(`raise-mechanism`, architecture/I91-raise-mechanism.md) was the investigate-only spike: catch the
mechanism at line level, build a self-contained repro, and hand ENTRY 2 (`raise-fix`) a fix-shape
recommendation. The judge has now ruled, and the spike lands everything ENTRY 2 needs.

## The verdict

Judge run (kimi-coding/k3:high) returned **CONTINUE — 7/7 acceptance criteria PASS, 8/8 gates GREEN
cold**. The mechanical post-flight was clean: verify 4/4 PASS, the frozen sections of the arch file
untouched, and zero builder commits — the scope-zero discipline held end to end, no tracked diff in
repos/io-event, tart untouched.

Crucially, the judge did not just audit the builder's claims — it independently re-ran the evidence.
All 9 preserved firing JSONs were re-classified ring-MATCH with the frozen classifier; the
deterministic repro re-ran 3/3 SWALLOW_DETERMINISTIC; the 3110-line instrumented trace was inspected
directly; and the Linux leg was re-run verbatim in the Apple container, reproducing again
(EPOLL_REPRODUCES at 2/40 vs the builder's 2/58, same image digest). All seven PHASE-0 declarations
and design decisions were ruled ACCEPT, including the ForeignThreadSchedulerShim that worked around
Ruby 4.0's scheduler-close semantics and one hygiene note inherited from I89: the I89 firing legs had
silently run the pure-ruby Select fallback — I91's native-backend boot assertion was enforced on
every run, so this lane stands independent, but the caveat must be disclosed in the upstream issue.

## The headline: refuted-with-replacement

The dossier's thesis — a pending ready-queue entry racing the cross-thread raise — is **refuted, with
a replacement**. The instrumented trace shows the ready queue EMPTY at raise time. The actual
mechanism: the cross-thread raise is refused by CRuby (as I89's V3 probe established), async rescues
the FiberError and defers the cancel as a `Cancel::Later` via `Scheduler#push` →
`IO_Event_Selector_ready_push` — which queues an INTERNAL entry **without waking the parked
selector**. If no reactor cycle follows, the entry sits behind a selector blocked in kevent for the
full timer duration (3599.8 s in the caught firing): the cancel call returns, the target's ensure
never runs, the fiber is permanently stranded. The fix-shape recommendation follows directly:
**guarantee-delivery via a blocked-gated wakeup in `IO_Event_Selector_ready_push`**, in the shared C
path — and the Linux epoll reproduction is precisely what forbids a backend-local fix. The sketch
(build/I91-raise-mechanism/scratch/FIX-SHAPE-SKETCH.md, labeled ILLUSTRATIVE) shows the shape: the
`blocked` flag and per-backend `wakeup` machinery already exist in io-event; ready_push just needs to
use them.

Integration is complete: verdict commit b1b727d, evidence transcription 797c04a, index update
14f11fe. ENTRY 2 is unblocked and its spec is being spawned now — it carries forward the deterministic
repro as the regression-test seed, the frozen A/B protocol for dual-platform verification, and the
fix-shape recommendation.

## What's next

ENTRY 2 (`raise-fix`, I92) implements the minimal shared-path patch with a RED-on-main regression
test, verifies both darwin/kqueue and the Linux container leg under the frozen protocol (with an
unpatched control arm to prove the rig still fires), and drafts the PR body the owner will file to
socketry/io-event. The owner-side follow-ups (upstream issue from the I89 dossier — now with the
I89 fallback-backend caveat to disclose, fork push, and the eventual tart pin-bump + belt-retirement
decision) remain deliberately outside the loop.
