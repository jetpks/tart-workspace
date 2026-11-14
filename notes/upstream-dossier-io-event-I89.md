# Upstream dossier — io-event: swallowed cancellation delivery into fibers
# parked on the selector ready queue (class-(a) undelivered cancellation)

Drafted per I89 Specification Law 6 by lane `forensics` (iteration io-event-ab,
2026-10-30). NOT yet filed anywhere — landing in `notes/` is a post-landing
owner follow-up (plan standing context (a): the owner files).

## The defect (one paragraph)

A cancel/raise issued into an async task whose agent fiber is parked at a
pre-IO cooperative point RETURNS success, but the raise never materializes in
the target fiber: the fiber's ensure/rescue never executes, the task later
finalizes from the INTERRUPTER's fiber, and the parked fiber's stack leaks.
User-visible form: a real-user ESC in the pre-IO window sticks a tart run
forever (`@in_run` stuck true; the transcript "interrupted" row never lands).

## Repro

`notes/evidence-20261026-io-event-delivery/repro_a.rb`
(sha256 `561812eb06c99d9f16526d0e5e422f9055c37fbfaffd317defc6c49a0d4abb21`,
byte-identical lane copy at `build/I89-io-event-ab-forensics/scratch/repro_a.rb`).
I87-reduced-context rig: chat_with_server wiring + ESC scenario in a tight
loop, ring-buffer probe around Scheduler#raise / Selector#raise / Task#cancel
/ interrupt_work! / Task#finish!. Fires at the `:154` transcript wait under
CPU steal; preserved firing JSONs in `build/I89-io-event-ab-forensics/scratch/firings/`.

## Firing signature (ring evidence, identical on both pins)

Firing-iteration ring tail (all four protocol firings AR1/AR2 @ io-event
1.22.1, BR1/BR2 @ 1.22.3 — 9 entries each, same shape):

    {"iter":N,"kind":"interrupt_work","tasks_alive":[true,true]}
    {"iter":N,"kind":"scheduler_raise","target":"Fiber"}
    {"iter":N,"kind":"scheduler_raise","target":"Fiber"}
    {"iter":N,"kind":"finish!","task_oid":T1,"on_fiber":F_interrupter,"fiber_alive":true}
    {"iter":N,"branch":"returned","fiber_after":null,"cancelled_after":true,...,"task_oid":T1}
    {"iter":N,"kind":"finish!","task_oid":T2,"on_fiber":F_interrupter2,"fiber_alive":true}
    {"iter":N,"branch":"returned","fiber_after":null,"cancelled_after":true,...,"task_oid":T2}
    {"iter":N,"branch":"returned","fiber_after":null,"cancelled_after":true,"fiber_alive":null,...}

i.e.: interrupt_work! finds BOTH tasks alive → Scheduler#raise invoked ×2 →
both cancels RETURN (cancelled_after=true) → tasks finalize from fibers that
are NOT the agent's (`on_fiber` mismatch) → the agent fiber's ensure never
runs (`fiber_after:null`, transcript row never lands).

## Mechanism (what the layers say)

Delivery path (Grounds trace + 1.22.3 source read this session):
async 2.46.0 `Scheduler#raise` (lib/async/scheduler.rb:215) is a two-line
passthrough to `@selector.raise`; io-event's
`IO_Event_Selector_raise` (`ext/io/event/selector/selector.c:298` at both
1.22.1 and 1.22.3 — verified in the locally installed 1.22.3:
push the CURRENT fiber on the backend queue, `rb_ensure(wait_and_raise, …)`
→ `IO_Event_Fiber_raise(fiber, argc, argv)` transfers the raise into the
target). The machinery is io-event C.

Layer isolation (this lane's Law-6 probe, `scratch/layer_probe.rb`,
`scratch/layer_probe.out`, raw Fiber only, 8-way steal, 1000 iters/variant):

- V1 same-thread `Fiber#raise` into a fiber parked at `Fiber.yield` AND
  enqueued on a userland ready queue (the stale-entry state): 1000/1000
  DELIVERED — ensure ran, CancelError propagated to the raiser.
- V2 double raise (the ring's repeated raises): 1000/1000 delivered.
- V0 control: abandoned parked+enqueued fibers run their ensure 0/1000
  before GC — a suspended fiber never unwinds on its own (this is why a
  LOST raise is permanent: nobody resumes the fiber, so nothing unwinds).
- V3 cross-thread `Fiber#raise` (the rig's true topology: the ESC thread
  calls interrupt_work! → Scheduler#raise while the reactor parks fibers on
  the main thread): 1000/1000 REFUSED with `FiberError "fiber called across
  threads"` — plain CRuby cannot even attempt this raise.

Conclusion: raw CRuby fiber semantics deliver reliably (2000/2000) and the
cross-thread case is refused outright — so the swallow cannot be pinned on
CRuby. The deliveries the repro shows (raise ×2 landing as "returned"
cancels with no delivery) can only be produced by io-event's own machinery:
its queue/transfer bookkeeping around `IO_Event_Selector_raise` /
`IO_Event_Fiber_raise` (raise racing a queued/pending resume — the
stale-entry hazard io-event's own 1.22.1 release notes describe for the
infinite-loop sibling symptom) and/or the internal transfer bypassing the
cross-thread refusal. Not async (passthrough), not CRuby (probe), not tart
(reproducible with 2 fibers + a queue is impossible — that's the point).

## A/B numbers (frozen protocol, interleaved rounds, 8 × `ruby -e 'loop {}'` steal)

| pin | batch | fired at iter | wall | iterations executed |
|-----|-------|---------------|------|---------------------|
| 1.22.1 (A) | AR1 | 0 (wait :154) | 6 s | 1 |
| 1.22.1 (A) | AR2 | 14 (wait :154) | 6 s | 15 |
| 1.22.3 (B) | BR1 | 59 (wait :154) | 8 s | 60 |
| 1.22.3 (B) | BR2 | 6 (wait :154)  | 6 s | 7 |

A: 2 firings / 16 iterations (r_A = 0.125). B: 2 firings / 67 iterations.
Decision rule (Law 4): baseline re-established (A ≥ 2) AND B_firings = 2 ≥ 1
→ NOT clean. io-event 1.22.3 (= #232 "Prevent nested worker-pool waits /
`Fiber.blocking`" + Linux-only futex + signing vs 1.22.1; futex inert on
darwin) does NOT fix the swallowed delivery.

## Ask

Guard the raise-delivery path: when `IO_Event_Selector_raise` transfers a
raise into a fiber that is ALSO present on the ready queue (or otherwise
pending a resume), either guarantee delivery or invalidate the stale queue
entry — and add a regression test shaped like the repro (raise-into-queued
fiber; swallow = raise/cancel returns yet the target's ensure never runs).

## Contact artifacts

Ring JSONs + batch logs + probe: `build/I89-io-event-ab-forensics/scratch/`
(firings/AR1.json, AR2.json, BR1.json, BR2.json; logs/; layer_probe.out;
results.tsv; protocol.log).
