# Plan — tart issue-fixes (fix filed issues #14 + #15 against jetpks/tart main)

Operator plan 2026-11-14. Repo: tart (repos/tart). One ENTRY, one iteration,
two lanes. Both defects root-caused in the architect seat 2026-11-13 (forensic
findings below are verified against the tree and reproduced where reproducible);
the issues are the owner's live-run findings filed against main @ a8fd712
(tart 0.2.0).

Standing context the spec needs:

- **Base ruling (owner 2026-11-14):** lanes cut with `--base origin/main`
  (a8fd712). `project/pi-port` is DELIBERATELY DIVERGED (unlanded I89/I90) —
  never provision, merge, or push it in this plan. Integration target:
  `architect integrate --into project/issue-fixes` (a fresh branch off main;
  that branch is the PR source).
- **Routing:** standing `architect.yaml` (builder zai/glm-5.3-flash high,
  spec/judge kimi-coding/k3 high). No plan-level override.
- **Verification gate (exact):**
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`
  (~225 s cold at the main base; CI runs the same test loader under the same
  TERM env on a 3.4/4.0 ruby matrix). Without the TERM prefix, rendering
  theme tests fail false (standing since I73-era CI work).
- **Repro assets** live in the OTHER space (read-only, do not modify):
  `/Users/eric/architect/spaces/20261110-knowledge-builder/tmp/bugreports/`
  — `edit-mutate-then-fail-repro.rb` (self-contained, deterministic;
  architect-verified 2026-11-13: prints `BUG: reported failure, but the file
  was already written`).
- **Post-landing follow-ups (outside the loop, owner-queued):** 0.2.1 patch
  release off main (PR bodies reference `fixes #14` / `fixes #15`); then the
  I89/I90 landing discussion.

## ENTRY 1 — iteration `issue-fixes` (repo: tart, 2 lanes: `edit-integrity`, `wake-wiring`)

**Objective.** Cure the two live defects filed against jetpks/tart — issue #15
(edit tool reports failure AFTER mutating the file) and issue #14 (subagent
completion/supervisor-ask wakes never fire, so detached async runs block on
decisions that never come). Both are data-integrity/trust defects in the
owner's daily driver (BRIEF §7.2 — tools functional with schema-gated safety;
the wake contract is the subagent program's load-bearing promise, I48 §2.6).

**Grounds to read.** The issues first: `gh issue view 15 --repo jetpks/tart`
and `gh issue view 14 --repo jetpks/tart` (symptoms, evidence, timestamps).
Then the seat's verified root causes:

*Issue #15 — three stacked defects:*
- `lib/tart/tools/edit.rb` `execute`: `File.binwrite` (~:229) runs BEFORE
  `generate_diff_string`/`generate_unified_patch` (~:231-233); a metadata
  crash after the write becomes the tool's result.
- `lib/tart/tools/support/edit_diff.rb` `build_hunks` (~:336-356): the
  diff-lcs `ldiff` recipe (incl. `Hunk#unshift` merging) drives diff-lcs
  1.6.2's `Hunk#unified_diff` into `undefined method '[]=' for nil`
  (diff/lcs/hunk.rb:193-197) for certain 4-disjoint-edit shapes. NOTE:
  `generate_diff_string`'s own engine (`line_diff_parts`, jsdiff-style)
  SUCCEEDS on the exact same shape — only the diff-lcs unified-patch path
  crashes.
- `lib/tart/tools/safe_execute.rb` (~:64): `{error: e.message}` leaks bare
  exception text — no class, no site.

*Issue #14 — one root cause, simpler and worse than filed:*
- `bin/tart` ~:458: the wake ferry closure is
  `Subagents::KernelBridge.new(->(block) { TUI.push_event(block) })` —
  **`Tart::TUI.push_event` does not exist** (only `Session#push_event`, an
  instance method; `Tart::TUI.respond_to?(:push_event)` → false). EVERY wake
  kick — every completion notify, every supervisor ask, since I48 (afca590)
  — raises NoMethodError inside a rescue. The `session` local IS in scope in
  that closure. This also explains the issue's secondary symptom: the
  `kick_wake` rescue's `warn` flashes on the TUI.
- The landing rail downstream of the push is CORRECT and must not change:
  synthetic Proc → `kernel.on_event` (bin/tart ~:576-583) → `kernel.async` →
  `Agent::Loop#wake` drains pending_next_turn as an opening turn; and the
  Poller already pushes `:wake` when synthetics are pending
  (`lib/tart/core/poller.rb`) — idle starvation is disproven, do not
  "fix" it.
- `lib/tart/subagents/supervisor.rb` `surface` (~:360-368): the rescue
  swallows to `nil` — must warn like the manager's `kick_wake`
  (`lib/tart/subagents/manager.rb` ~:1085).
- The test hole this fell through: `test/subagent_box_test.rb` ~:277 tests
  the bridge with an INJECTED fake push — the real closure has never
  executed under test.

**Acceptance direction (spec refines into frozen AC).**

*Lane `edit-integrity`:*
- The repro script's 4-edit call returns the SUCCESS result and the file
  carries all 4 edits — an error result for an applied mutation is
  impossible.
- The invariant, proven by test: display-metadata generation (diff string,
  unified patch) can NEVER flip a completed mutation into an error result
  (inject a metadata crash; the operation still reports success with
  degraded metadata).
- A unified patch (or a spec-frozen graceful-degradation shape) is still
  produced for the repro shape — patch output doesn't silently vanish.
- `safe_execute` error results carry exception class + site context.
- Full suite green cold at the gate command.

*Lane `wake-wiring`:*
- A wiring-level regression test drives the REAL bridge-to-reactor path
  headless (no injected fake push): a subagent completion AND a supervisor
  ask each open a parent agent turn with ZERO keypress. Extracting the boot
  closure into a testable seam is in bounds if that is what it takes;
  bin/tart readability preserved.
- `surface`'s rescue warns on wake failure (parity with `kick_wake`).
- Print-mode behavior unchanged (kernel nil → no wake attempt; notify rides
  the final drain — by design).
- Full suite green cold at the gate command.

**Constraints.**
- Files in play — `edit-integrity`: `lib/tart/tools/edit.rb`,
  `lib/tart/tools/support/edit_diff.rb`, `lib/tart/tools/safe_execute.rb`,
  tests. `wake-wiring`: `bin/tart`, `lib/tart/subagents/supervisor.rb`,
  tests (+ a seam extraction file if ruled by spec). Lanes are disjoint;
  neither touches the other's files.
- Do NOT change: the §I47 drain semantics, `Agent::Loop#wake`'s contract,
  the KernelBridge landing rail (bin/tart ~:576-583), the Poller, web tools
  (PR #13 work), anything under `project/pi-port`.
- Reordering binwrite/patch generation alone is NOT a fix for #15 (it trades
  false-failure+mutated for false-failure+unmutated — still a lie when the
  diff-lcs crash hits). The operation's reported result must be independent
  of metadata generation; deriving the unified patch from the proven
  `line_diff_parts` engine (one diff engine instead of two) is the seat's
  preferred direction if it proves cheap — spec judges.
- House style: terse public-interface tests; no mock/stub of classes under
  test except where the defect class demands injection (the metadata-crash
  test); small modifications to a working system — no gratuitous rewrites.
