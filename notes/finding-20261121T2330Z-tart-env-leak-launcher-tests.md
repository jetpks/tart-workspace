# Finding + ERRATUM — the "load-sensitive" launcher flake is an ambient-env leak

**TL;DR.** The deterministic `LauncherSmokeTest#test_build_surface_threads_the_listing_endpoint`
failure reproduced all day (I102 post-integrate gate, I103 post-integrate
gate: suite + load-probe arms) is NOT load sensitivity and NOT io-event#240.
It is an **ambient `TART_*` env leak into test-booted TUIs**: run from
inside a live tart session (the driver seat exports `TART_PROVIDER=zai`,
`TART_MODEL`, `TART_REASONING_LEVEL`, `TART_SESSION_FILE`, `TART_SESSION_ID`),
the staged mktmpdir models.json loses to I41's env loadout — the listing
fetch targets the ambient provider, the MockLLMServer never receives a
connection, the belt expires at 60 s. Delegate children pass because I73
scrubs their env — which is exactly why judges/builders ran these gates
green while the driver's own runs failed.

**Evidence chain (all 2026-11-21, repos/tart @ I103 tip):**
1. Thread dump mid-belt: test awaiting the request gate; MockLLMServer
   accept thread idle (ZERO connections ever); no TUI worker threads;
   reactor selector parked in kevent. The fetch never fired.
2. Reproduced identically at the lane worktree (judge-green tree) — content
   ruled out. Gemfile.lock identical. Gems unchanged (io-event installed
   Nov 19).
3. `env -u HERDR_ENV -u HERDR_SOCKET_PATH -u HERDR_PANE_ID` → still red
   (herdr ruled out).
4. io-event PR #242 (owner's fix) built locally into a scratch gem home;
   patched `.so` verified loaded via `$LOADED_FEATURES`; repro script
   flips `SWALLOW_DETERMINISTIC` → `DELIVERED` (fix validated, second
   workload — separate issue, see the process note) — but the tart test
   STILL fails under the patch. #240 ruled out for this failure.
5. `env -u TART_MODEL -u TART_PROVIDER -u TART_REASONING_LEVEL -u TART_SESSION_FILE
   -u TART_SESSION_ID` → **GREEN (5 assertions)**. `TART_PROVIDER=mock`
   alone re-breaks it (differently) — the namespace is the trigger.

**Erratum (what this corrects).**
- `notes/driver-20261121T0635Z-*` (I102 hold): "load-sensitive — base-red
  under concurrent load" → the deterministic mechanism was the driver-env
  leak; load may widen wall windows but was never proven. The HOLD itself
  was still correct (the re-gate needed a scrubbed runner or the fix).
- Plan rev6 standing context / ENTRY 2-3 seeding: "permanently contended
  machine" remains true as a condition, but the LauncherSmokeTest retry
  class is env-class, not load-class. ENTRY 2's deliverable is unaffected
  (all its proofs were run by scrubbed children or are env-independent).
- I103 post-integrate gate transcript (20261121T144919): suite + load-probe
  FAILs adjudicated env-class (this finding); census + wire FAILs already
  adjudicated by the judge. The integration is sound.

**Fix direction (ENTRY 3 carries it — owner's law class).** test_helper's
TUI boot scrubs/pins the `TART_*` namespace the way it already pins HOME
(mktmpdir): tests measure the thing under test, not the ambient session.
Gates run green from ANY seat afterward — driver included — which is also
an ENTRY 3 goal (the driver must be a first-class gate runner).

**io-event #240 — separate, still real here:** the owner's repro prints
SWALLOW_DETERMINISTIC on this machine's system stack; their PR build
prints DELIVERED. Confirmed as the probable mechanism for the harness
wake-delivery latency (process note 20261121T2210Z), NOT for this test
failure. No posts (owner's rule).
