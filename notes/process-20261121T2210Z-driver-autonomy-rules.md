# Process note — driver autonomy rules + wake-delivery root cause

**Context.** Two stage-transition stalls diagnosed 2026-11-21 (owner asked
why the loop wasn't proceeding stage-to-stage):

## 1. The I102 overnight park — driver judgment defect (fixed by rule)

The ordered ENTRY queue was treated as a blocking pipeline: one item's
unbounded external dependency (quiet machine for a re-gate) parked the whole
queue. Errors: (a) assumed an open iteration blocks the next provision —
never tested, later proven false; (b) ended the turn with an implicit ask
instead of ruling. The park-don't-improvise law applies to correctness-risk
rulings, not scheduling questions.

**Standing driver rule (binding for this space's driver sessions):**
- Parked items park themselves, never the queue.
- Provision-blocking is tested, not assumed.
- Unbounded waits get an explicit proceed-and-park ruling or a formal
  escalation note — never an implicit hold.

## 2. The I103 builder→judge gap — probably upstream, not the loop

Measured: builder ended 13:52:27, judge spawned +7m27s — the completion wake
arrived bundled with the next human message rather than opening an
autonomous turn (other completions DID open autonomous turns). **Probable
root cause (owner, 2026-11-21): socketry/io-event#240** — the owner has a
fix PR up upstream, not yet picked up. tart's harness runs `io-event 1.22.3`
(`Gemfile.lock`, via async; the subagents supervisor's process-wait
plumbing). DO NOT post on the PR or the issue (owner's).

**Mitigation adopted now (driver-side belt, gem-independent):** on EVERY
turn opening for ANY reason, sweep `subagent status` for completed-but-
unprocessed children and process them first. Catches queued/dropped wakes.

**Owner-routed (not done unilaterally):** optionally pin the owner's
patched io-event locally (harness install / Gemfile override) until the fix
ships upstream — owner's call, their PR.

**Residual limitation (honest):** with no timer primitive, a fully-idle
session plus a dropped wake still stalls until any event opens a turn; the
belt narrows the window, only the upstream fix (or local pin) closes it.

## Mechanism (read from io-event#240 + PR #242, 2026-11-21 — READ ONLY, no posts)

Issue #240 "missing un-park on cross-thread `Task#stop`": thread A stops a
task in thread B → vm rejects cross-thread `Fiber#raise` (FiberError) →
async rescues and pushes `Cancel::Later` via
`IO_Event_Selector_ready_push` → **if B's selector is parked in its syscall
at that moment, nothing wakes it** → the queued entry sits unconsumed
indefinitely; any LATER unrelated event unparks the selector and the stop
finally lands. Owner measured ~1/30 calls, kqueue AND epoll, io-event
1.22.1/1.22.3, async 2.46.0, Ruby 4.0.x — found IN tart itself.

Fix (PR #242, `jetpks:ej/unpark-cross-thread-task-stop`, OPEN; #241 its
closed predecessor): after `queue_push` in `IO_Event_Selector_ready_push`,
`if (backend->blocked) rb_funcall(self, wakeup)` — plus the same in the
pure-Ruby select.rb selector's `push`. Surgical, no semantic change when
unblocked.

Symptom mapping (our 2026-11-21 measurement): idle driver session = parked
selector; child completion = cross-thread stop; the dropped wake = the
un-consumed `Cancel::Later`; the owner's message = the unrelated event
that unparked the loop and delivered the completion bundled. The ~1/30
rate explains why most completions woke autonomous turns (unparked window)
while the I103 builder's queued. The sweep-on-wake belt covers the window;
only this fix (or a local pin of the PR branch — owner-routed) closes it.
