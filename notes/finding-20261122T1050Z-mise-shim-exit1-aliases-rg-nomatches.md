# Finding: mise shim exit-1 aliases rg's no-matches in staged-HOME children (2026-11-22)

**Surface.** E2E leg A failed deterministically in the driver seat (`grep
names seam_bench.rb` → "No matches found") while the I107 judge ran the
same suite green the same day — a seat-dependent gate, which the
project's own laws forbid.

**Mechanism (proven by instrumentation).** The e2e child stages `HOME`
(`unsetenv_others` env floor). With mise shims first on the parent's
PATH, the child resolves `rg` to the shim; the shim finds its config
untrusted in the staged-HOME context (`mise ERROR ... not trusted`),
exits **1 with empty stdout** — byte-identical to rg's own no-matches
exit code. The tool truthfully renders "No matches found" about a search
that never ran. The judge's seat lacked mise shims first on PATH (real
`/opt/homebrew/bin/rg` won) — hence green there; CI runners' mise trust
state also resolves real rg — hence green CI for this test.

**Fixes (tart `232eae0`).** Test-side: `tart_env` resolves a REAL
(non-shim) rg dir for the child PATH (the I102 judge residual "e2e
child-PATH hermeticity", closed). Lib-side untouched: exit-1-with-empty-
output is rg's contract; surfacing stderr on exit 1 would be a behavior
change against the pi parity oracle — owner's call if wanted.

**Same commit closes the CI breakage**: the ESRCH-from-pidfd_open
TOCTOU (io-event's Linux process_wait raising ESRCH where direct
waitpid raises ECHILD — invisible on macOS/KQueue) escaped ECHILD-only
rescues on all four blocking-reap seams; now ESRCH/ECHILD-tolerant
everywhere ("gone means exited"). And CI now runs `rake test:par`
(owner's parallel-only law — the serial Dir[] step took 14–24 min).

**Watch residual.** bash.rb's reaper task (`completed <<
Process.waitpid2(pid)[1]`) is a single-waiter seam with no evidence of
firing, left unchanged; if ESRCH ever surfaces there, a nil-push would
spin the pop-loop — a named watch item for the next concurrency entry.
