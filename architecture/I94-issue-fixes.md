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

# I94 specification — issue-fixes (repo: tart; lanes: edit-integrity, wake-wiring)

## Objective

Cure the two defects filed against jetpks/tart main @ `a8fd712` (plan
`notes/plan-20261114T012359Z-tart-issue-fixes.md`, ENTRY 1 of 1):

- **Lane `edit-integrity`** — issue #15: an applied edit can NEVER be
  reported as a failure. The edit tool's reported result becomes
  structurally independent of display-metadata generation, the
  diff-lcs Hunk crash class is removed by deriving unified patches
  from the proven `line_diff_parts` engine (ONE diff recipe instead
  of two), and `safe_execute`'s internal-error results carry the
  exception class + site (BRIEF §7 — the tool result is the model's
  only picture of the filesystem).
- **Lane `wake-wiring`** — issue #14: the interactive wake FIRES. A
  subagent completion and a supervisor ask each open a parent agent
  turn with zero keypress, through the real ferry — the bin/tart
  closure's missing `TUI.push_event` class-method call becomes a
  tested seam over the in-scope `session` (I48 §2.6) — and
  `surface`'s bare rescue gains the Manager's warn parity.

Two lanes, DISJOINT touch sets; neither touches the other's files.

## Base and driver notes (owner rulings — exact)

- Base: `architect provision issue-fixes --base origin/main`
  (`a8fd7123101bbc5f7f60a03f57b78352deac47a6`). `project/pi-port` is
  DELIBERATELY DIVERGED — never provisioned, merged, or pushed here.
- Integration: `architect integrate --into project/issue-fixes`;
  both lanes' records' `integration_branch` read
  `project/issue-fixes` (the I86/I92 normalization precedent — the
  driver verifies). NO pushes; the owner lands and files the PR
  (`fixes #14` / `fixes #15`).
- The gate command, EXACTLY, everywhere (suite + every standalone
  test-file run):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec …`
- House conventions (verbatim from the I88–I93 digests): /bin/sh no
  `set -e` in gates (every leg chains its own exit); NEVER nohup a
  gate or suite run (the I75/I88 SIGHUP taint); builders never
  commit/stage (the git-write guard denying lane-worktree sessions is
  expected); itemize-and-defend every hunk; gates end in a sentinel
  echo + stdout_match; mktemp-only gate scratch; no mock/stub of
  classes under test except where the defect class demands injection
  (named below); small modifications to a working system.

## Lane `edit-integrity` (repo: tart) — the #15 cure

### E-Laws

- **E1 — result independence (structural, not reorder-only).** In
  `lib/tart/tools/edit.rb` `execute`, display-metadata generation
  (`generate_diff_string` + `generate_unified_patch`) moves BEFORE
  `File.binwrite` and runs inside a guard: on
  `Fast::Completions::CancelledError` RE-RAISE (cancellation always
  propagates — the safe_execute discipline); on any other
  `StandardError`, WARN
  `edit: display metadata generation failed: #{e.class}: #{e.message}`
  (stderr, the exact frozen format) and continue with degraded
  metadata. The write then runs; the success string
  (`"Successfully replaced #{edits.length} block(s) in #{path}."`,
  pi-golden-pinned) is returned regardless of the metadata outcome.
  A write failure stays an honest `{error:}` on an unmutated file.
- **E2 — degraded shape = NO details.** When the guard fires,
  `@details` stays nil: the call carries no `details` (the pre-I57
  header-only success render is the supported shape —
  lib/tart/render/edit_block.rb:89 tolerates a nil/empty diff).
  No placeholder patch, no nil-valued details hash.
- **E3 — one diff recipe.** `EditDiff.generate_unified_patch` derives
  its hunks from the `line_diff_parts` engine (the jsdiff-style
  sdiff path that survives the #15 shape) — the `Diff::LCS.diff` +
  `Diff::LCS::Hunk` recipe (`build_hunks`'s current body) and
  `require "diff/lcs/hunk"` are DELETED. The `diff/lcs` require STAYS
  (`line_diff_parts` and the fuzzy matcher ride `Diff::LCS.sdiff`);
  Gemfile/Gemfile.lock untouched. The envelope is byte-preserved:
  `--- #{path}\n+++ #{path}\n#{hunks}`, context 4, headers only,
  empty string when there are no changes. Hunk emission: `@@
  -old_start,old_count +new_start,new_count @@`, ` `/`-`/`+` line
  prefixes, hunks merged when their context windows overlap or touch
  (gap ≤ 2×context between change runs). The builder owns the hunk
  grouper's internals; the AC's git-apply round-trips are the
  contract.
- **E4 — `generate_diff_string` output byte-unchanged** (pi golden
  pins `test_edit_goldens_written_bytes_and_message` hold
  byte-exact), and every pi error golden holds byte-exact (E5's
  carve-out).
- **E5 — safe_execute annotation.** `lib/tart/tools/safe_execute.rb`
  :69 becomes (frozen shape):

  ```ruby
  rescue StandardError => e
    site = e.backtrace&.first
    message = e.is_a?(ArgumentError) ? e.message : "#{e.class}: #{e.message}#{" (at #{site})" if site}"
    {error: message}
  end
  ```

  `ArgumentError` is pi's deliberate contract-raise idiom (all five
  golden error cases; every tool's model-facing raise) — byte-exact,
  no prefix. Every other StandardError is an internal defect and
  gains class + first backtrace line. `CancelledError` re-raise
  byte-untouched above the rescue.
- **E6 — the fixtures.** TWO new files, byte-exact copies from the
  read-only kb-space bugreports dir (source paths in Grounds; sha256
  pinned in AC7's stays-intact gate):
  `test/fixtures/edit_i15_repro_orig.md` (sha
  `2bb6f07a8c4837721799f1910b8fcbc06471a69728238f39097f9c3cec256b9a`)
  and `test/fixtures/edit_i15_repro_edits.json` (sha
  `c3691f4bffa2516e77641f45b7da568243517a97e7d34bb547f6bdefa35f9b26`).

### E-Pins (NEW `test/edit_integrity_test.rb` — exactly 6, hermetic, self-contained helpers)

1. `test_the_i15_repro_reports_success_applies_all_four_edits_and_the_patch_round_trips`
   — fixture orig + edits; `execute` returns exactly
   `Successfully replaced 4 block(s) in ARCHITECT.md.`; the written
   bytes equal orig-with-the-4-replacements; `details[:patch]` is a
   non-empty String beginning `--- ARCHITECT.md\n+++ ARCHITECT.md\n@@ `;
   the patch applied to the orig via `git apply` in a mktemp dir
   reproduces the written bytes byte-exact.
2. `test_unified_patch_round_trips_adjacent_disjoint_and_single_line_insert_shapes`
   — three more git-apply round-trips (all trailing-newline content):
   two edits inside one context window (merge to one hunk), two edits
   far apart (two hunks), a single-line insertion. Each asserts the
   hunk count and the byte-exact round-trip.
3. `test_a_metadata_crash_never_flips_a_completed_mutation` — the ONE
   sanctioned injection (the defect class demands it): stub
   `EditDiff.generate_unified_patch` to raise; the edit returns the
   success string, the file is written, the call carries NO details.
4. `test_a_metadata_crash_warns_with_class_and_message` — same
   injection; `assert_output(nil, /edit: display metadata generation failed: RuntimeError: injected/)`
   (the pin raises a RuntimeError so the class token is exact).
5. `test_cancellation_propagates_through_the_metadata_guard` — the
   stub raises `Fast::Completions::CancelledError`;
   `assert_raises(Fast::Completions::CancelledError)`; the file is
   NOT written (the guard re-raises before the write).
6. `test_safe_execute_error_shapes` — one tool double exercising the
   rescue both ways: a `NoMethodError` raise yields `{error:}`
   matching `\ANoMethodError: boom \(at .+\)`; an `ArgumentError`
   raise yields byte-exact `{error: "pi contract message"}`.

Suite growth: exactly +6 runs (1529 → **1535** at the lane tree), 0
deleted/renamed tests, skips stay 5.

## Lane `wake-wiring` (repo: tart) — the #14 cure

### W-Laws

- **W1 — the seam (NEW file `lib/tart/subagents/wake_bridge.rb`), frozen:**

  ```ruby
  # frozen_string_literal: true

  module Tart
    module Subagents
      # The interactive wake ferry (I48 §2.6): Manager/Supervisor kicks
      # cross onto the reactor through the TUI session's synthetic-event
      # channel — the block rides as a synthetic Proc and the boot's
      # kernel.on_event rail asyncs it. Session#push_event is
      # thread-safe; the rail no-ops the kick when a run is in flight.
      def self.wake_bridge(session)
        KernelBridge.new(->(block) { session.push_event(block) })
      end
    end
  end
  ```

- **W2 — the boot wiring swap.** `bin/tart` :458 becomes
  `kernel: Subagents.wake_bridge(session),` (the `session` block
  param IS in scope). `lib/tart/subagents.rb` gains EXACTLY ONE line,
  `require_relative "subagents/wake_bridge"`. NO OTHER bin/tart or
  subagents.rb change: the `kernel.on_event` rail (bin/tart :576-583)
  is BYTE-FROZEN (sha256 of the frozen region
  `69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`,
  pinned in AC7), and `TUI.push_event` appears NOWHERE in the tree
  after the swap.
- **W3 — the `surface` warn parity.** `lib/tart/subagents/supervisor.rb`
  `SupervisorChannel#surface` (:360-368): the ONLY change is the
  rescue body — `rescue StandardError => e` then
  `warn "subagents: supervisor wake failed: #{e.message}"` (frozen
  string; parity with Manager#kick_wake's
  `"subagents: completion wake failed: #{e.message}"`, manager.rb
  :1093 — manager.rb itself is byte-frozen). The ask is registered
  and queued BEFORE the wake attempt (the existing order — a wake
  failure never loses the ask); the `return unless @kernel` print/no
  -kernel arm is byte-untouched.
- **W4 — everything else byte-frozen:** `Agent::Loop#wake`, the I47
  `send_next_turn`/`pending_next_turn` drain, the Poller,
  `lib/tart/subagents/manager.rb`, `lib/tart/core/**`, print-mode
  registration (kernel nil → no wake attempt, notify rides the final
  drain — by design).

### W-Pins (NEW `test/subagents_wake_wiring_test.rb` — exactly 6, hermetic, self-contained helpers in the intercom/box test idiom)

1. `test_the_wake_ferry_lands_blocks_in_the_session_synthetic_queue`
   — `Subagents.wake_bridge(Test::ScriptedSession.new)`; `bridge.async { }`;
   the session's synthetic queue holds exactly the block (a Proc) —
   the REAL ferry, no injected push.
2. `test_bin_tart_wires_the_session_ferry_not_the_missing_class_method`
   — source pin (the subagent_box Thread.new-grep idiom): bin/tart
   matches `/Subagents\.wake_bridge\(session\)/` and does NOT include
   `TUI.push_event`.
3. `test_a_completion_notify_opens_a_parent_turn_with_zero_keypress`
   — the WIRING-level regression: a REAL `Core::Loop` on a
   ScriptedSession with the on_event rail wired to its frozen
   contract (Proc + :synthetic → `kernel.async`), the REAL
   `Subagents.wake_bridge(session)` as the Manager's kernel, a staged
   terminal async run (the box-test staging idiom: status.json
   running + a live pid + result.json), a real parent `Agent::Loop`
   (TestChat against a scripted MockLLMServer) sitting IDLE. The
   reaper's notify fires → the ferry pushes → the running kernel
   drains the synthetic → the rail asyncs → `Loop#wake` opens a turn:
   the mock server captures a NEW request carrying the
   `subagent-notify` content with ZERO native events pushed. (RED at
   base: the kick dies in the rescue; no second request ever
   arrives.)
4. `test_a_supervisor_ask_opens_a_parent_turn_with_zero_keypress` —
   the same rail driven by a staged supervisor request file through
   the SupervisorChannel's scan → `surface`: the wake turn carries
   the ask as user-role wire text (the intercom test's round-trip
   assertions shape), zero keypress.
5. `test_surface_warns_on_wake_failure_and_keeps_the_ask` — a kernel
   double whose `async` raises `RuntimeError, "boom"` (sanctioned
   injection — the rescue IS the unit under test):
   `assert_output(nil, /subagents: supervisor wake failed: boom/)`
   and the ask still drained from `pending_next_turn`.
6. `test_print_mode_nil_kernel_never_wakes_and_never_warns` — channel
   + manager with `kernel: nil`: surface/kick paths raise nothing,
   print nothing to either stream, and the ask/notify rides
   `pending_next_turn` only.

Suite growth: exactly +6 runs (1529 → **1535** at the lane tree), 0
deleted/renamed, skips stay 5.

## Lane plan (the frozen source of truth)

Effort at dispatch: **high** both lanes — E3 is real algorithmic
work behind a frozen contract; W3/W4's pins are intricate headless
reactor harnesses.

```lanes
- name: edit-integrity
  repo: tart
  touch:
    - lib/tart/tools/edit.rb
    - lib/tart/tools/support/edit_diff.rb
    - lib/tart/tools/safe_execute.rb
    - test/edit_integrity_test.rb
    - test/fixtures/edit_i15_repro_orig.md
    - test/fixtures/edit_i15_repro_edits.json
    - build/I94-issue-fixes-edit-integrity/scratch/**
    - build/I94-issue-fixes-edit-integrity/report.md
- name: wake-wiring
  repo: tart
  touch:
    - bin/tart
    - lib/tart/subagents.rb
    - lib/tart/subagents/supervisor.rb
    - lib/tart/subagents/wake_bridge.rb
    - test/subagents_wake_wiring_test.rb
    - build/I94-issue-fixes-wake-wiring/scratch/**
    - build/I94-issue-fixes-wake-wiring/report.md
```

## Verification commands (exact; all tested this session at a8fd712)

- House bar (cwd `repos/tart` → the lane worktree at judge time):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` → base
  **1529 runs / 10347 assertions / 0F / 0E / 5S**, wall ~217 s.
  Patched literal per lane: **1535 runs** (+6 declared pins);
  integrated: **1541**.
- Focused standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/edit_integrity_test.rb`
  (6 runs at the lane tree);
  `… test/subagents_wake_wiring_test.rb` (6 runs);
  regression files `test/golden_parity_test.rb` (10/89),
  `test/edit_details_test.rb` (7/25), `test/edit_fold_test.rb`,
  `test/subagents_intercom_test.rb` (28/269),
  `test/subagent_box_test.rb` (30/128).
- The i15 live repro (post-fix, from the lane tree, fixtures-driven —
  the `edit-integrity-live` gate transcribes this): success result,
  all 4 edits applied, patch `git apply --check`-clean.

## Builder Report (both lanes; sections frozen)

`STATUS:` line; PHASE 0 declarations (every spec disagreement,
itemized BEFORE building — none is a valid answer); THE DIFF
ITEMIZED (old bytes → new bytes per hunk, each hunk's law cited);
SEMANTICS AS SHIPPED (edit lane: the guard order + the hunk grouper's
algorithm in the shipped words; wake lane: the zero-keypress wiring
trace end-to-end); THE PINS (per pin: name, property, why
deterministic); GATE EVIDENCE (the lane's own runs of every gate in
the battery with a measured one-liner each — an absent gate entry is
REJECT-class); ARTIFACT INDEX (every scratch file, one line each).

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
