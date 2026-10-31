# Completion report — io-event-raise-patch (plan closed 2026-10-31T03:59Z)

Plan: `notes/plan-20261030T181034Z-io-event-raise-patch.md` — 2 ENTRYs, both landed.

## Iterations

### I91 `raise-mechanism` (ENTRY 1) — CONTINUE, 7/7 AC PASS
- Freeze `f64b2a4` · spec digest `notes/spec-digest-20261030T183811Z-raise-mechanism.md`
- Mechanism caught (refutes dossier thesis with replacement): unwoken `Cancel::Later` deferral behind a parked selector — queue EMPTY at raise time, refusal unwind without `FIBER_RAISE_RETURN`, `READY_PUSH_INTERNAL` with no wakeup, entry stranded behind kevent (3599.8 s).
- Fix-shape recommendation: guarantee-delivery via blocked-gated wakeup in `IO_Event_Selector_ready_push`, SHARED C path (epoll reproduces 2/40 → backend-local fix ruled out).
- Child runs: spec `e6478f0f` · builder `f162c49c` · judge `52ccf1f9` · narrator (verdict-landed) `56e583f2`

### I92 `raise-fix` (ENTRY 2, final) — CONTINUE, 8/8 AC PASS, integrated
- Freeze `eb48d8a` · spec digest `notes/spec-digest-20261031T0303Z-raise-fix.md`
- Deliverables: fix +30/−0 (`selector.c` `rb_funcall(backend->self, id_wakeup, 0)` in `Init_IO_Event_Selector`; symmetric `Select#push` wakeup in `select.rb`; selector.h untouched, kqueue/epoll/uring/pidfd byte-frozen) · regression test (RED on unpatched 110/3failed/5skipped, GREEN patched 113/5/118) · suite 323/21/344 (1040 assertions, exactly +3) · deterministic DELIVERED/SWALLOW_DETERMINISTIC both directions · darwin PATCH_VERIFIED P 0/300 vs C 3/105 · linux PATCH_VERIFIED P 0/300 vs C 2/58 · PR body `build/land/io-event-pr-body-20261031T032858Z.md`.
- Integration: judge merged lane `core` into `repos/io-event` → `0fc00ce` ("Merge lane/I92-raise-fix-core"); fork tree clean.
- Child runs: spec `ec3fa4e2` · builder `98fa50fe` · judge `1a518919`

## Recorded defects / rulings

- `deterministic-leg` gate relative-path bug (`S=../scratch` + `cd "$CANON"`): frozen text stands unamended; builder filed COMPLETE_WITH_CONCERNS with preserved logs (`build/I92-raise-fix-core/scratch/logs/`, incl. `deterministic-control-absolute-path.log`); judge ACCEPT on intent after independently re-running both arms. Recorded as a re-freeze candidate in the index (`fcac3cd`).

## Owner landing chain (outside the loop)

1. File the upstream issue from `build/I89-io-event-ab-forensics/scratch/upstream-dossier.md` BEFORE the PR.
2. Push the fork integration branch (`0fc00ce` on `jetpks/io-event`) and open the PR to `socketry/io-event` using `build/land/io-event-pr-body-20261031T032858Z.md` (references the issue; dual-platform A/B numbers included).
3. tart pins (io-event 1.22.1 + I90 belt `48c34de`) stay until upstream merge + release; a future program handles pin-bump and belt-retirement.

## Phase pings
`raise-mechanism judge-running` ✓ · `raise-fix spec-launched` ✗ (iteration not yet recorded — expected pre-spec; no retry) · `raise-fix builders-settled` ✓ · `raise-fix judge-running` ✓ · `raise-fix verdict-landed`/plan-complete pings dispatched at close.
