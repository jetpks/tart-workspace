# pi-port I96 tool-arg-crash: plan complete — #19 cured, CONTINUE, integrated (2026-11-14T23:32Z)

The pi-port space exists to port the used parts of the pi coding harness to async-Ruby — the tart repo — with the LLM wire owned end-to-end by the space's own fast-completions gem, so the owner gets a single-user daily driver they can read and fix line by line. This iteration closed the TART LOOP PARITY plan's final defect: `notes/plan-20261114T222218Z-tool-arg-crash.md` was a one-entry plan, and that one entry — iteration I96 `tool-arg-crash` — is now judged, integrated, and CLOSED. The plan is done. This narration carries the verdict-landed facts as well: there is no separate verdict file for I96.

## What the defect was

GitHub issue jetpks/tart#19: a tool call that omits a required argument (the issue's repro is `web_search` invoked with `{}`) raised `ArgumentError: missing keyword:` at the `execute(**normalized)` binding inside `SafeExecute#call` — before either the in-body `safe_execute` rescue or `validate_input` could run — and the escaped exception killed the entire agent session (rc 1, empty reply, no diagnosis in `-p` mode). The cruel part was the contrast: calling the same tool with a *present but invalid* argument (`query: 42`) correctly returned the structured I43 validation `{error:}` to the model. Same tool, one shape fatal, the other self-correctable — an ordering defect at the dispatch boundary, not a missing feature, and a direct violation of SafeExecute's own documented contract (every execution failure comes back to the model as `{error:}`, never as a loop crash).

## What landed

The spec (frozen SHA `3a6bad0`, digest `notes/spec-digest-20261114T224904Z-tool-arg-crash.md`) chose the fix shape on measured evidence: rescue `ArgumentError` at the `SafeExecute#call` boundary rather than pre-dispatch schema validation — pre-dispatch validation was rejected because it would have disturbed the present-invalid path's frozen bytes. The builder's diff (`build/I96-tool-arg-crash-core/report.md`) is one additive production hunk: the existing `call` body stays byte-identical, and a rescue appended after the dispatch consults the I43 seam first (dry's canonical `- key: is missing` wrapper, pinned-rule precedence intact), adds a `KeyError` belt for contract-less tools, and speaks one newly minted belt string in the same wrapper vocabulary for what validation cannot say. It never re-raises; there is no new raise path. The spec's grounds work also widened the issue's affected surface: the issue listed six tools, but live probing showed all EIGHT contract tools crash on missing keywords (grep and find were missing from the table), and the sibling unknown-keyword case (`bogus:` extra key) killed sessions too — both classes are now covered.

The observable the issue reported is pinned at loop level: a scripted session whose model sends `bash {}` now completes, and the next request carries the validation `{error:}` — `is missing` wrapper, I43 vocabulary — so the model self-corrects next turn. The valid-call and present-but-invalid paths are byte-unchanged, proven by equality pinning.

## The verdict

The judge returned CONTINUE, verdict `5c35fe7`: 6/6 acceptance criteria PASS, zero Phase-0 disagreements (all four itemized records ACCEPT), and all four grounds open questions RATIFIED. Cold gates ran 5/5 GREEN twice — at the lane tree and again at the integration tree — with the suite landing at exactly 1580 runs / 0 failures / 0 errors / 5 skips: base 1573 plus precisely the 7 new pins. Two residuals were adjudicated rather than waved through: the Gemfile.lock movement was confirmed as the sanctioned I85/I86 bundler self-checksum heal class and judge-restored to base bytes before integration; and the frozen scope gate's glob cannot match the `-core` lane-branch suffix — outcome-neutral, recorded as a future battery-authoring fix, not reopened. Work was integrated to `project/tool-arg-crash` at `16463d1c` and the ARCHITECT.md index is CLOSED at `5785838`.

## On course?

Squarely on course, and tidy: one entry, one lane, one additive hunk, floor measured not assumed, and every frozen discipline (byte-exact signatures, I43 vocabulary reuse, no-widening) held under a cold double gate run. This closes the loop-parity arc's last known session-killer class from the owner's live-run defect reports.

## What's next — owner-paced, outside the loop

Push `project/tool-arg-crash`, open the PR against tart `main` with `fixes #19`, merge, and cut a tart patch release (tag). Then refresh the installed gem with `architect install` (9.9.1 → 9.9.2), run the KB live fire (resume I04 in space 20261110-knowledge-builder, now unblocked), and pick up the open looplog cache-read slot follow-up. Full detail: `notes/report-20261114T233253Z-tool-arg-crash.md`, `architecture/I96-tool-arg-crash.md`, and the two "worth reading" files named there.
