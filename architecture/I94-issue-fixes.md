# I94: issue-fixes

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I94 grounds — issue-fixes (repo: tart, lanes: edit-integrity, wake-wiring)

## Why (owner directive, cited not restated)

Operator plan `notes/plan-20261114T012359Z-tart-issue-fixes.md` — ONE
ENTRY, this iteration, TWO lanes (`edit-integrity`, `wake-wiring`).
Cure the two live defects the owner filed against jetpks/tart main @
`a8fd712` (tart 0.2.0):

- **Issue #15** (`gh issue view 15 --repo jetpks/tart`): the edit tool
  mutates the file, then fails in unified-patch generation — the model
  is told the edit failed while the file carries the edits. A
  data-integrity lie in the owner's daily driver (BRIEF §7 — tools
  functional; the tool's reported result is the model's only picture
  of the filesystem).
- **Issue #14** (`gh issue view 14 --repo jetpks/tart`): subagent
  completion notifications and supervisor asks NEVER wake an idle
  interactive parent — they ride the next human message's drain, so
  detached async runs block on decisions that never come. The wake is
  the subagent program's load-bearing promise (I48 §2.6: "when
  interactive, **wake**… the queued notification rides the in-flight
  run's next drain" — the drain is the fallback, not the design).

Both root causes were verified in the architect seat 2026-11-13 and
re-verified THIS session against a detached worktree at the exact base
(`tmp/t94-spec/base-wt` @ `a8fd7123101bbc5f7f60a03f57b78352deac47a6`).

## The settled context this entry carries (owner rulings, plan standing context)

1. **Base ruling (owner 2026-11-14):** lanes cut with
   `architect provision issue-fixes --base origin/main`
   (`a8fd7123101bbc5f7f60a03f57b78352deac47a6`). `project/pi-port` is
   DELIBERATELY DIVERGED (unlanded I89/I90) — never provisioned,
   merged, or pushed in this plan. Integration target:
   `architect integrate --into project/issue-fixes` (a fresh branch
   off main; that branch is the PR source). No pushes — the owner
   pushes, lands, files the PR (bodies reference `fixes #14` /
   `fixes #15`), and queues the 0.2.1 patch release.
2. **Routing:** standing `architect.yaml` (builder zai/glm-5.3-flash
   high, spec/judge kimi-coding/k3 high). No plan-level override.
3. **The verification gate (exact):**
   `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` — NEVER
   bare rake: without the TERM prefix, rendering theme tests fail
   false (standing since the I73-era CI work; CI runs the same loader
   under the same TERM env on a 3.4/4.0 ruby matrix).
4. **Repro assets** (read-only, do not modify):
   `/Users/eric/architect/spaces/20261110-knowledge-builder/tmp/bugreports/`
   — `edit-mutate-then-fail-repro.rb` (self-contained), plus the raw
   `ARCHITECT.orig.md` (59 lines) + `replay-edits.json` (the 4 edits).
   This session REPRODUCED the bug at the base worktree (3-line
   output: `tool result: {error: "undefined method '[]=' for nil"}` /
   `file: MUTATED …` / `BUG: reported failure, but the file was
   already written`).

## Issue #15 — the three stacked defects (verified this session at a8fd712)

1. **Ordering/severity** — `lib/tart/tools/edit.rb` `execute`:
   `File.binwrite` (:229) runs BEFORE
   `EditDiff.generate_diff_string` (:231) /
   `EditDiff.generate_unified_patch` (:232). A metadata crash after
   the write becomes the tool's result via `safe_execute`.
2. **The diff-lcs Hunk crash** — `lib/tart/tools/support/edit_diff.rb`
   `build_hunks` (:333-356): the `Diff::LCS.diff` + `Diff::LCS::Hunk`
   recipe (incl. `Hunk#unshift` merging) drives diff-lcs 1.6.2's
   `Hunk#unified_diff` into `undefined method '[]=' for nil`
   (diff/lcs/hunk.rb:193-197) for certain 4-disjoint-edit shapes.
   VERIFIED: `generate_diff_string`'s own engine (`line_diff_parts`,
   the jsdiff-style sdiff path, edit_diff.rb:362) SUCCEEDS on the
   exact same shape — only the Hunk recipe crashes. `line_diff_parts`
   itself rides `Diff::LCS.sdiff` (:385) — the GEM stays (the fuzzy
   matcher and the parts engine use it); only the `Diff::LCS.diff` +
   `Hunk` recipe and `require "diff/lcs/hunk"` (:4) are the crash
   surface.
3. **Bare error text** — `lib/tart/tools/safe_execute.rb` :69:
   `{error: e.message}` — no class, no site.

The golden-parity boundary (measured, load-bearing for the fix shape):
`test/golden_parity_test.rb` `test_edit_error_goldens` byte-pins pi's
error strings (`not_found`, `duplicate`, `no_change`,
`empty_old_text`, `overlap`) — ALL raised as `ArgumentError` inside
the safe_execute block (edit_diff.rb:178-220, "raises ArgumentError
with pi's…"). `test_edit_goldens_written_bytes_and_message` byte-pins
the success message, the written bytes, and the
`generate_diff_string` display diff. Consequence: `ArgumentError`
messages are pi's frozen contract; the annotation must target the
internal-defect classes. Checked: NO test pins an exact
`result[:error]` string that flows through the rescue from a
non-ArgumentError raise (the two `assert_equal … [:error]` pins —
web_fetch/web_search — are the tools' own constructed `{error:}`
hashes, not the rescue; assert_includes pins survive a
prefix+suffix).

## Issue #14 — the one root cause (verified this session at a8fd712)

`bin/tart` :458 wires the wake ferry as
`Subagents::KernelBridge.new(->(block) { TUI.push_event(block) })` —
**`Tart::TUI.push_event` does not exist**. Verified:
`Tart::TUI.respond_to?(:push_event)` → `false`; only
`Tart::TUI::Session#push_event` (an instance method,
lib/tart/tui.rb:290 — thread-safe, "pushes a synthetic event from any
thread"). EVERY wake kick since I48 (`afca590`) — every completion
notify, every supervisor ask — raises NoMethodError inside a rescue:
the Manager's `kick_wake` rescues + `warn`s (the issue's "fragment of
an exception" flash); the SupervisorChannel's `surface` rescues to
bare `nil`. The `session` block param (bin/tart :423,
`TUI.run … do |session|`) IS in scope at :458.

The landing rail downstream of the push is CORRECT and frozen out of
scope: synthetic Proc → `kernel.on_event` (bin/tart :576-583) →
`kernel.async` → `Agent::Loop#wake` (lib/tart/agent/loop.rb:245 —
no-ops in-run, drains `pending_next_turn` as the opening turn); the
Poller already pushes `:wake` when synthetics are pending
(lib/tart/core/poller.rb:62) — idle starvation is disproven, do not
"fix" it. Print mode registers with `kernel: nil` (bin/tart :310) —
no wake attempt, the notify rides the final drain (I48 §2.6/§5; by
design).

The test hole this fell through: the bridge has only ever been tested
with an INJECTED fake push (e.g. test/subagent_box_test.rb:275-290
`KernelBridge.new(->(block) { (@pushed ||= []) << block })`;
test/subagents_intercom_test.rb's `@kernel` capture double) — the
real bin/tart closure has never executed under test.

## Spec-time measurements (this session, 2026-11-14)

All at a detached worktree `tmp/t94-spec/base-wt` @
`a8fd7123101bbc5f7f60a03f57b78352deac47a6` (= `origin/main`), ruby
4.0.9, diff-lcs 1.6.2:

- Suite cold at the gate command: **1529 runs, 10347 assertions, 0
  failures, 0 errors, 5 skips**, wall **217.4 s**, ec=0
  (`tmp/t94-spec/base-suite.log`).
- The i15 repro run (verbatim script from the kb space): the BUG
  output above.
- An inline injected-metadata-crash driver (monkeypatched
  `generate_unified_patch` to raise, one trivial edit; transcript in
  this session): base prints `result={error: "injected metadata
  crash"}`, `mutated=true`, `INVARIANT_BROKEN` — the exact
  defect-class harness the AC2 pin and the `edit-integrity-live` gate
  leg transcribe.
- `Tart::TUI.respond_to?(:push_event)` → `false`.
- The frozen on_event rail region (`sed -n '/# I48: the subagents
  completion wake arrives as a synthetic Proc/,/^        end$/p'
  bin/tart | shasum -a 256`):
  **`69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`**.
- Fixture SHAs (byte-pin for the copies the edit lane ships):
  `ARCHITECT.orig.md` sha256
  **`2bb6f07a8c4837721799f1910b8fcbc06471a69728238f39097f9c3cec256b9a`**;
  `replay-edits.json` sha256
  **`c3691f4bffa2516e77641f45b7da568243517a97e7d34bb547f6bdefa35f9b26`**
  (4 edits; the .md ends with a newline).
- Focused standalone file runs at base (the regression-gate legs):
  `test/golden_parity_test.rb` 10 runs/89 assertions 0F/0E (~0.4 s);
  `test/edit_details_test.rb` 7/25 (~0.4 s);
  `test/subagents_intercom_test.rb` 28/269 (~10 s);
  `test/subagent_box_test.rb` 30/128 (~33 s).
- The files in play are byte-identical between `origin/main` and the
  local `project/pi-port` tip (`git diff origin/main..HEAD --stat`
  over both lanes' touch sets: EMPTY) — all base reads above apply
  equally to either tree; the SUITE differs (pi-port 1507 vs main
  1529 — diverged branches, see the rehearsal note in the AC
  preamble).
- Gate runner facts: default per-gate timeout 900 s (space-architect
  9.9.1 `DEFAULT_GATE_TIMEOUT`); gates run per-lane at the lane
  worktree (judge remap: `cwd: repos/tart` → the lane worktree).

## Deliberately excluded (plan rulings + spec decisions — do not build)

- Reordering binwrite/patch generation ALONE (plan: "trades
  false-failure+mutated for false-failure+unmutated — still a lie").
  The reported result must be INDEPENDENT of metadata generation.
- Changing `Agent::Loop#wake`'s contract, the I47 drain semantics,
  the KernelBridge landing rail (bin/tart :576-583), the Poller, the
  Manager's `kick_wake`, web tools (PR #13 work), anything under
  `project/pi-port`.
- Removing the diff-lcs GEM (the fuzzy matcher + `line_diff_parts`
  ride `Diff::LCS.sdiff`) or touching Gemfile/Gemfile.lock.
- Changing `generate_diff_string`'s output (pi-golden-pinned) or the
  unified-patch envelope (`--- <path>\n+++ <path>\n<hunks>`, context
  4, headers only).
- Multi-hunk `\ No newline at end of file` marker machinery beyond
  what the frozen pin shapes require (git-apply round-trips are
  frozen on trailing-newline content only).
- Any retry/poll machinery, any wake for print mode, any tool-contract
  text change (issue #14's fallback item 3 is moot once the wake
  fires).

## Open questions for the judge

1. The `ArgumentError` carve-out is class-based (Grounds §issue-15
   boundary): pi's five golden error cases and every deliberate
   tool-contract raise are ArgumentError; internal invariant
   ArgumentErrors (e.g. edit_diff's "Cannot preserve unchanged
   lines…") stay bare under it. Ratify the class line, or rule a
   narrower one.
2. Gate arm semantics (AC preamble): each content-conditional gate
   GREENs on its absent arm at the SIBLING lane's tree — a
   disjointness PASS, not a deliverable PASS. AC1–AC4 are judged at
   the `edit-integrity` lane, AC5–AC6 at `wake-wiring`, AC7 at both.
3. The spec-time rehearsal runs against the space checkout
   `repos/tart` on the deliberately-diverged `project/pi-port`
   (suite 1507 ≠ base 1529; two untracked `t90*` scratch dirs). The
   `suite` gate is declared RED there on the runs literal; the lane
   trees start at `a8fd712` where 1529/10347/0F/0E/5S was measured
   this session in a detached worktree.
4. On a metadata crash the edit call carries NO details (the pre-I57
   header-only success render is the supported shape) — no degraded
   placeholder patch is invented. If the judge wants a placeholder
   instead, that is a ruling, not a lane change.
5. The git-apply round-trip pins shell out to `git` (present on the
   dev machine and the CI runners; the suite already shells to
   rg/fd/git elsewhere). Declared.

## Specification

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section issue-fixes specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision issue-fixes`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
```

## Acceptance Criteria

<!-- PROOF. Write the prose conditions of correctness (AC1, AC2, …) that the
architect judges against. Calibrate precision to the property (SKILL.md §4): a
property criterion is bounded from the defect's side only — freeze a floor, not
an equality; exactness is for criteria whose number is itself the deliverable.
A presence-grep gate on prose is a tripwire, never the proof — its criterion
should say which. Runnable checks live in the fenced ```gates block below
(parsed at freeze time — absent or empty is allowed; malformed fails freeze).
Pre-freeze check — snapshot: no count/name-set/byte-identity frozen at merely
today's value; control: every baseline actually run this session; mechanism: no
*how* where the *what* is the requirement; interface: every CLI surface the
Specification names (verb, flag spelling, subcommand) executed once before it
freezes; dry-run:
`architect rehearse issue-fixes` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze issue-fixes` needs a fresh rehearsal stamp — editing gates
stales it; `--skip-rehearse REASON` records the skip. The stamp records that you
looked, never that gates passed. Freeze commits this file and records its SHA as
freeze_sha. Read-only afterward — any change to Grounds/Specification/Acceptance
Criteria = automatic iteration FAIL. -->

> Gate-pass is necessary, not sufficient: the architect also reads the diff against the
> cited **BRIEF §sections** intent and the §1 cardinal invariant before the verdict.

**AC1.** ...

```gates
# Each gate backs one prose AC above. Remove the comment markers to activate.
# `cmd` paths resolve against the REPO TREE; `cwd` is relative to the SPACE
# ROOT. The judge-time remap is asymmetric: a `cwd` under repos/<repo> is
# remapped into the lane worktree, one outside it passes through unchanged.
# End a multi-step `cmd` with `echo SENTINEL` + `stdout_match`: /bin/sh (the
# gate runner's shell) has no `set -e`, so an early branch can exit 0 — the
# sentinel proves the command reached its end.
# Draft, then run `architect rehearse issue-fixes` — before the freeze, while
# a bad gate still costs nothing.
# - id: suite-green        # unique slug within the iteration (required)
#   ac: AC1                # which prose AC this gate backs (required)
#   cwd: repos/my-repo     # run dir, space-root-relative (optional)
#   cmd: |-                # block style by default — a plain scalar breaks on `: `
#     bundle exec rake test && echo SUITE_OK
#   expect:                # at least one of: exit_code, stdout_match, threshold
#     exit_code: 0
#     stdout_match: SUITE_OK
```

## Builder Prompt

<!-- The exact lane-prompt(s) dispatched, recorded as provenance. One ###
subsection per lane. A copy is written to build/I94-issue-fixes-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section issue-fixes prompt --append --lane <lane> --from build/I94-issue-fixes-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I94-issue-fixes-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence issue-fixes --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section issue-fixes verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify issue-fixes`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
