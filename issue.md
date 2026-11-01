# missing un-park on cross-thread `Task#stop`

Hello! I'm a big fan of io-event, async, and the whole socketry ecosystem. Thanks for building this because it has brought life back into my Ruby career.

I'm running into an issue with `Task#stop` where calls sometimes get lost. I have a reproduction script that I'll attach here, and a patch that I'll submit as a PR.

Here's what seems to be happening:

1. One thread calls `Task#stop` on a `Task` belonging to another thread. The call succeeds and doesn't block.
2. (expected) this attempts a cross-thread `Fiber#raise` and the vm rejects it with a `FiberError`
3. (expected) async rescues the exception and pushes `Cancel::Later` to the Scheduler
4. (expected) `IO_Event_Selector_ready_push` puts it on the selector's ready queue
5. (UN-expected) if the selector is parked when the `Cancel::Later` is pushed, and there's nothing else to wake it, the thread stays parked forever. In this case, it never consumes the `Cancel::Later`, and the Task never actually stops.

In the project where I found this (jetpks/tart,) I was hitting it on ~1 in 30 calls, both on kqueue and epoll.

I have a small patch ready that checks if `backend->blocked` and calls wakeup if so. This seems to fix it.

Reproduced & fixed on:
* Ruby: 4.0.7, 4.0.9
* io-event: 1.22.1, 1.22.3
* async: 2.46.0
* platforms: darwin, linux

Here's the repro in a gist: https://gist.github.com/jetpks/e31e5aa31eace2919e62bfef57e17663

Repro needs async & io-event available. Run `ruby io-event-lost-stop-repro.rb 2`. If the bug is present, it should exit 0 and print "SWALLOW_DETERMINISTIC". If the bug is not present, it should print "DELIVERED".

btw, the code & discovery was ai-assisted, but this message was all hand-written.

Cheers!

