# Plan — tool-arg-crash (tart #19: a tool call omitting a required argument kills the session instead of returning `{error:}`)

Operator plan 2026-11-14. Repo tart only (`repos/tart`, base `origin/main` @ `a381e9e` = post-#18 0.2.1); ONE ENTRY, ONE lane. GitHub issue: jetpks/tart#19 — read it first (`gh issue view 19` from the repo).

Standing context the spec needs:

- This builds on the I43 schema-validation seam (`Schemas::Tools`, the `{error: "Validation failed for tool …"}` vocabulary) and SafeExecute's documented contract — every execution failure returns to the model as `{error:}`, never a loop crash. Cite BRIEF §4 (schema-gated safety) and §7 item 2.
- Handoff facts live in `notes/spec-digest-20261114T060500Z-loop-parity.md` (gate command, gate laws: NO `case` inside `$( )` in any gate — bash 3.2 as /bin/sh; 64-char shas are diff-checked, never re-typed) and `notes/spec-digest-20261114T022118Z-issue-fixes.md` (I94 house style: pinned literals, frozen error strings, settled-wire digest discipline).
- Installed gem is 9.9.1 vs released 9.9.2; this plan exercises NO 9.9.2-only CLI behavior — `architect install` refresh is owner-paced, not blocking.
- Post-landing follow-ups (outside the loop, not lost): tart patch release (tag), the open looplog cache-read slot follow-up, KB live fire (resume I04 in space 20261110-knowledge-builder from tart — now unblocked post-9.9.2).

## ENTRY 1 — iteration `tool-arg-crash` (repo: tart, 1 lane)

**Objective.** Close jetpks/tart#19. Today a tool call that omits a required keyword (e.g. `web_search` with `{}`) raises `ArgumentError: missing keyword:` at the `execute(**normalized)` binding in `SafeExecute#call` — BEFORE the in-body `safe_execute` rescue or `validate_input` can run — and the escaped exception kills the whole agent session (rc 1, empty reply, in `-p` mode no diagnosis). A present-but-invalid argument (`query: 42`) correctly returns the structured validation `{error:}`; the absent-key case must behave identically. This is provider hardening: no input-shape defect in a provider response may take down a running session.

**Grounds to read.**

- `gh issue view 19` (the full report: symptom, mechanism, affected surface — bash/edit/read/write/web_fetch/web_search — deterministic no-network repro, code pointers, two sanctioned fix shapes).
- `lib/tart/tools/safe_execute.rb` (79 lines — `call` at :36-48, the in-body rescue at :58-68, `validate_input` at :60-62).
- `lib/tart/tools/web_search.rb` (`execute(query:, …)` at :83; `PARAMETERS_SCHEMA` required at :48-58) and the other affected tools' `execute` signatures (`bash`, `edit`, `read`, `write`, `web_fetch`).
- `lib/tart/schemas/tools.rb` (the I43 seam — required-key declarations and the validation vocabulary).
- The two spec digests named above.

**Acceptance direction (spec refines into frozen AC).**

- A tool call missing any schema-required argument returns the structured `{error:}` validation result to the model — same vocabulary shape the present-but-invalid case already produces — and the session continues; the model can self-correct next turn.
- The repro in the issue (`tool.call` with no args → `{error:}`, not a raise) is pinned as a unit test, plus coverage across the affected tool set at the spec's chosen granularity.
- The valid-call path is byte-unchanged in behavior (existing suite green; error-string vocabulary for body errors untouched).
- Fix shape is the spec's call (rescue `ArgumentError` at the `call` boundary vs pre-dispatch `Schemas::Tools.validate`) — freeze ONE, with the reasoning recorded.

**Constraints.**

- Verification gate: `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` from the lane worktree; runs floor strictly greater than the measured base at `a381e9e` (I95 merged — expect ≈1573 runs / 5 skips; measure, don't assume), 0 failures / 0 errors.
- Do-not-change: the I47 Hooks seam, the I48 wake contract + KernelBridge landing rail (bin/tart :458 region), drain semantics, settled wire/session/screen digests, the I94 fixes (wake_bridge, edit metadata guard, surface warn), the I95 driver-mode module and its default-off gate, `architect dispatch` path. The in-body `safe_execute` rescue semantics for body errors stay as-is. No new dependencies. No `case` inside `$( )` in any gate; shas diff-checked.
- Frozen error-string discipline: any NEW error strings for the missing-arg case reuse the I43 validation vocabulary shape; existing frozen strings byte-untouched.
