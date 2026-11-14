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
Cure the two live defects the owner filed against jetpks/tart main
(then `a8fd712`, tart 0.2.0). **BASE RE-RULED this session (owner,
2026-11-14):** PR #16 landed `project/pi-port` onto main mid-spec —
`origin/main` is now `cd13c83ad43ac7805e763b6835ddef4e2350f298`, and
the owner ruled the lanes re-base to it. Both defects are LIVE at
cd13c83 (re-verified this session — every file in play is
byte-identical a8fd712↔cd13c83; their only diff is the I90 belt,
chat.rb +155 and its test, neither in play):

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
re-verified THIS session against a detached worktree at the exact
base (`tmp/t94-spec/base-wt2` @
`cd13c83ad43ac7805e763b6835ddef4e2350f298`).

## The settled context this entry carries (owner rulings, plan standing context)

1. **Base ruling (owner 2026-11-14, re-ruled same day after PR #16
   landed mid-spec):** lanes cut with
   `architect provision issue-fixes --base origin/main`
   (`cd13c83ad43ac7805e763b6835ddef4e2350f298`). `project/pi-port` is
   MERGED (PR #16) and stale-local — never cut lanes from it, never
   provisioned, merged, or pushed in this plan. Integration target:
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

## Issue #15 — the three stacked defects (verified this session at cd13c83)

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

## Issue #14 — the one root cause (verified this session at cd13c83)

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

All at a detached worktree `tmp/t94-spec/base-wt2` @
`cd13c83ad43ac7805e763b6835ddef4e2350f298` (= `origin/main`), ruby
4.0.9, diff-lcs 1.6.2:

- Suite cold at the gate command: **1535 runs, 10401 assertions, 0
  failures, 0 errors, 5 skips**, wall **~214 s**, ec=0 (once in the
  spec-time rehearsal at `repos/tart` — the checkout sits at cd13c83
  — and once standalone in the detached worktree).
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
- The a8fd712→cd13c83 diff is EXACTLY the I90 belt
  (`lib/tart/render/chat.rb` +155, `test/interrupt_delivery_belt_test.rb`
  +354 — the +6 runs): every file in either lane's touch set is
  byte-identical, and the I87/I88 test-side flake cures were ALREADY
  in a8fd712 (the kb branch was cut from a pi-port descendant) — NO
  carried flake classes at this base; a TOCTOU-signature or
  chat-interrupt red is REAL (I87/I88 verdicts).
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
   `repos/tart` sitting at the base itself (cd13c83, post-PR-#16) —
   expected vector 8 GREEN / 0 RED, every deliverable gate GREEN on
   its absent-disjoint arm. The deliverable legs' RED-at-base
   evidence was hand-run at cd13c83 this session (the verbatim repro
   BUG line, the injected-crash INVARIANT_BROKEN, the
   `TUI.push_event` grep = 1, `respond_to?` = false).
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

Cure the two defects filed against jetpks/tart main @ `cd13c83`
(owner re-base ruling 2026-11-14, after PR #16 landed mid-spec; plan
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
  (`cd13c83ad43ac7805e763b6835ddef4e2350f298`). `project/pi-port` is
  MERGED (PR #16) and stale-local — never cut lanes from it, never
  provisioned, merged, or pushed here.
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

Suite growth: exactly +6 runs (1535 → **1541** at the lane tree), 0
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

Suite growth: exactly +6 runs (1535 → **1541** at the lane tree), 0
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

## Verification commands (exact; all tested this session at cd13c83)

- House bar (cwd `repos/tart` → the lane worktree at judge time):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` → base
  **1535 runs / 10401 assertions / 0F / 0E / 5S**, wall ~214 s.
  Patched literal per lane: **1541 runs** (+6 declared pins);
  integrated: **1547**.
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

# I94 acceptance criteria — issue-fixes

Property-level, each AC independently judgeable. The frozen ```gates
block below (8 bespoke gates, era prefix t94, mktemp-only scratch — no
repo-local gate residue) is the runnable floor. Calibration: the base
literals (suite **1535 runs / 10401 assertions / 0F / 0E / 5S**, wall
~214 s; base SHA; rail-region sha; fixture shas) are
exactness-frozen from THIS session's measurements at a detached
worktree @ `cd13c83`; the patched suite literals are frozen by
construction (1535 + exactly 6 declared pins per lane; 1547
integrated).

## AC preamble — declared states at base `cd13c83ad43ac7805e763b6835ddef4e2350f298`

- Base: `repos/tart` @ `cd13c83` = `origin/main` (post PR #16;
  owner re-base ruling 2026-11-14). Suite measured this session:
  **1535 runs / 0F / 0E / 5S, wall ~214 s**, ec=0, at the exact gate
  command `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`
  (twice: the spec-time rehearsal at the checkout + a standalone
  detached-worktree run). Assertions drift 10400–10401 across runs
  (the standing dynamic-counter band, I84/I87 precedent) — the gates
  pin runs + F/E/S only, never the assertion count.
- **Gate arm semantics (2 disjoint lanes, gates run per-lane-tree):**
  every lane-specific gate is content-conditional. On a tree where its
  lane's deliverable is PRESENT (the pin file / the seam file exists)
  it runs the deliverable legs; where ABSENT it runs the disjointness
  arm — the sibling lane's files must be byte-untouched vs
  `cd13c83` — and echoes the same sentinel with `arm=…-absent-disjoint`.
  An absent-arm GREEN is a DISJOINTNESS pass, never a deliverable
  pass: **AC1–AC4 are judged at the `edit-integrity` lane tree,
  AC5–AC6 at the `wake-wiring` lane tree, AC7 at both** (and at the
  integrated branch, where both deliverable arms run).
- **Declared-RED evidence lives at base, not in the vector:** the
  deliverable legs were hand-run this session at `cd13c83` and fail
  on the real defects — the verbatim i15 repro prints
  `BUG: reported failure, but the file was already written`; the
  injected-crash harness prints
  `result={error: "injected metadata crash"}` / `mutated=true` /
  `INVARIANT_BROKEN`; the leg-2 repro driver prints
  `REPRO_ERROR_RESULT` beside `all_edits_applied=true`;
  `Tart::TUI.respond_to?(:push_event)` → `false`;
  `grep -c "TUI.push_event" bin/tart` → 1; the wake gate's seam grep
  FAILs `bin/tart does not wire the seam`. The gate bodies transcribe
  those exact commands.
- **Rehearsal-tree declaration:** the space checkout `repos/tart`
  sits at the base itself (cd13c83, post-PR-#16), with one untracked
  `t90*` gate-scratch dir (tolerated by `scope`'s standing `^t[0-9]`
  scratch exemption — the I82/I90 carry-in). Expected rehearsal
  vector: **8 GREEN / 0 RED** — every deliverable gate GREENs on its
  absent-disjoint arm; the declared-RED evidence above is the
  falsifiability record.
- **NO carried flake classes at this base:** the I87/I88 test-side
  cures were already in a8fd712 (the kb branch was cut from a
  pi-port descendant) and the I90 belt is in cd13c83 — a
  TOCTOU-signature or chat-interrupt red is REAL (I87/I88 verdicts),
  never note-and-pass. NEVER run any gate or the suite under nohup
  (the I75/I88 SIGHUP taint class).
- Gates run with the repo cwd remapped to the lane worktree at judge
  time; `/bin/sh`, no `set -e`; every gate ends in a sentinel echo +
  stdout_match; scratch only under `/tmp/t94*` mktemp dirs.

## AC1 — an applied edit can never report failure (lane `edit-integrity`, issue #15)

The fixture repro (the i15 4-edit shape, shipped as
`test/fixtures/edit_i15_repro_{orig.md,edits.json}` at the frozen
shas) returns exactly
`Successfully replaced 4 block(s) in ARCHITECT.md.`, writes all four
edits, and carries a non-empty unified patch beginning
`--- ARCHITECT.md\n+++ ARCHITECT.md\n@@ ` that `git apply`s to the
original reproducing the written bytes byte-exact. Metadata
generation runs BEFORE the write and inside the guard; the reported
result is structurally independent of it. Carried by: pins E1–E3,
gate `edit-integrity-live`, `edit-pins`, `suite`.

## AC2 — the metadata-independence invariant, proven by injection (lane `edit-integrity`)

With `generate_unified_patch` stubbed to raise (the one sanctioned
injection): the edit still writes the file and returns the success
string; the call carries NO details (the pre-I57 header-only render
shape); stderr carries exactly
`edit: display metadata generation failed: <Class>: <message>`. A
`Fast::Completions::CancelledError` from the same stub PROPAGATES
(the file unwritten). Carried by: pins E3–E5, gate
`edit-integrity-live` leg 1.

## AC3 — one diff recipe; patches that always apply (lane `edit-integrity`)

`generate_unified_patch` derives hunks from the `line_diff_parts`
engine; the `Diff::LCS.diff`+`Hunk` recipe and
`require "diff/lcs/hunk"` are gone (the `diff/lcs` require stays —
sdiff); Gemfile* untouched. The frozen envelope (`--- path`/`+++
path`, `@@ -o,oc +n,nc @@`, context 4, headers only, empty string for
no changes) holds, and git-apply round-trips are byte-exact for the
repro shape, an adjacent-merge shape, a far-apart shape, and a
single-line insertion. `generate_diff_string` output and every pi
edit golden are byte-unchanged. Carried by: pins E1–E2, gates
`edit-pins`, `edit-regression`, `stays-intact`.

## AC4 — safe_execute tells the truth with context (lane `edit-integrity`)

Non-ArgumentError failures yield
`{error: "#{e.class}: #{e.message} (at #{e.backtrace.first})"}`
(the ` (at …)` suffix omitted on a nil backtrace); `ArgumentError`
yields byte-exact `{error: e.message}` (pi's contract raises — the
five golden error cases hold byte-exact); `CancelledError` still
propagates. Carried by: pin E6, gate `edit-regression`.

## AC5 — the wake FIRES through the real wiring (lane `wake-wiring`, issue #14)

A completion notify AND a supervisor ask each open a parent agent
turn with ZERO keypress, driven through the real objects: the
`Subagents.wake_bridge(session)` ferry (bin/tart's :458 wiring, the
`TUI.push_event` reference gone tree-wide), the session's synthetic
queue, a real `Core::Loop`, the BYTE-FROZEN on_event rail (region
sha256 `69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`),
and `Agent::Loop#wake`'s unchanged contract. The Poller,
`lib/tart/core/**`, `lib/tart/subagents/manager.rb`, `hooks.rb`,
`agent/loop.rb` are byte-untouched. Carried by: pins W1–W4, gates
`wake-wiring-live`, `wake-regression`, `stays-intact`.

## AC6 — wake failures are loud; print mode unchanged (lane `wake-wiring`)

`SupervisorChannel#surface`'s rescue warns exactly
`subagents: supervisor wake failed: #{e.message}` (kick_wake parity)
and never loses the ask (queued before the wake attempt). With
`kernel: nil` (print mode): no wake attempt, nothing on either
stream, the ask/notify rides `pending_next_turn` only. Carried by:
pins W5–W6, gate `wake-wiring-live`.

## AC7 — the whole suite holds, lanes disjoint, scope tight (both lanes)

Cold at the gate command at each lane tree: **1541 runs / 0F / 0E /
5S** (1535 + exactly the lane's 6 declared pins; no deletions, no
renames); integrated: **1547**. Every porcelain path sits inside the
lane's frozen touch set; the shared frozen paths (Gemfile,
Gemfile.lock, .ruby-version, `lib/tart/core`, `lib/tart/agent/loop.rb`,
`lib/tart/hooks.rb`, `lib/tart/subagents/manager.rb`) carry zero diff;
each lane's tree carries zero diff in the sibling's files; the
fixtures match their frozen shas. Carried by: gates `suite`, `scope`,
`stays-intact`.

```gates
---
# I94 gate battery — bespoke, 8 gates, era prefix t94 (mktemp-only
# scratch; no repo-local gate residue). Base literals frozen from this
# session's measurements at a detached worktree @ cd13c83; patched
# suite literals frozen by construction (1535 + 6 per lane's declared
# pin file present; 1547 when both are). /bin/sh: no set -e — every
# leg chains its own exit; every gate ends in a sentinel echo +
# stdout_match. Judge-time remap: cwd repos/tart → the lane worktree.
# Arm semantics per the preamble: content-conditional deliverable legs
# vs absent-disjoint legs; the sentinel carries the arm. Declared at
# the rehearsal tree (the checkout sits AT the base): 8 GREEN / 0
# RED — the deliverable-leg RED-at-base evidence is in the preamble.
# NEVER nohup.
- id: suite
  ac: AC7
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at the base:
    # 1535, neither pin file present). The lane suite: ec=0 and
    # exactly 1535 + 6 per declared pin file present (1541 per lane,
    # 1547 integrated), 0F/0E/5S. NO declared flake classes — a red
    # is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1535
    [ -f test/edit_integrity_test.rb ] && want=$((want + 6))
    [ -f lib/tart/subagents/wake_bridge.rb ] && want=$((want + 6))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want = 1535 base + 6 per declared pin file)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift (no declared flake classes — a red is real)"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: scope
  ac: AC7
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (porcelain carries only the tolerated t90*
    # gate scratch). Lane work is UNCOMMITTED at the lane tree — every
    # porcelain path must sit inside the branch's frozen touch set;
    # foreign/integration trees use the union. The ^t[0-9] exemption
    # is the standing gate-scratch idiom (I82/I90 carry-in).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*edit-integrity)
        allow='^(lib/tart/tools/edit\.rb|lib/tart/tools/support/edit_diff\.rb|lib/tart/tools/safe_execute\.rb|test/edit_integrity_test\.rb|test/fixtures/edit_i15_repro_orig\.md|test/fixtures/edit_i15_repro_edits\.json)$' ;;
      lane/*wake-wiring)
        allow='^(bin/tart|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|lib/tart/subagents/wake_bridge\.rb|test/subagents_wake_wiring_test\.rb)$' ;;
      *)
        allow='^(bin/tart|lib/tart/tools/edit\.rb|lib/tart/tools/support/edit_diff\.rb|lib/tart/tools/safe_execute\.rb|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|lib/tart/subagents/wake_bridge\.rb|test/edit_integrity_test\.rb|test/subagents_wake_wiring_test\.rb|test/fixtures/edit_i15_repro_orig\.md|test/fixtures/edit_i15_repro_edits\.json)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC7
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the checkout sits at the base; both
    # deliverables absent → the conditional legs skip). The
    # regression freeze: shared paths zero-diff; per-deliverable
    # contract pins; reciprocal disjointness when only one
    # deliverable is present.
    base=cd13c83ad43ac7805e763b6835ddef4e2350f298
    git diff --quiet "$base" -- Gemfile Gemfile.lock .ruby-version lib/tart/core lib/tart/agent/loop.rb lib/tart/hooks.rb lib/tart/subagents/manager.rb || { echo "FAIL stays-intact: shared frozen path drift:"; git diff --stat "$base" -- Gemfile Gemfile.lock .ruby-version lib/tart/core lib/tart/agent/loop.rb lib/tart/hooks.rb lib/tart/subagents/manager.rb; exit 1; }
    edit=no; wake=no
    [ -f test/edit_integrity_test.rb ] && edit=yes
    [ -f lib/tart/subagents/wake_bridge.rb ] && wake=yes
    if [ "$edit" = yes ]; then
      echo "2bb6f07a8c4837721799f1910b8fcbc06471a69728238f39097f9c3cec256b9a  test/fixtures/edit_i15_repro_orig.md" | shasum -a 256 -c - >/dev/null || { echo "FAIL stays-intact: repro orig fixture sha drift"; exit 1; }
      echo "c3691f4bffa2516e77641f45b7da568243517a97e7d34bb547f6bdefa35f9b26  test/fixtures/edit_i15_repro_edits.json" | shasum -a 256 -c - >/dev/null || { echo "FAIL stays-intact: repro edits fixture sha drift"; exit 1; }
      grep -q 'diff/lcs/hunk' lib/tart/tools/support/edit_diff.rb && { echo "FAIL stays-intact: the diff-lcs Hunk recipe require survives"; exit 1; }
      extra=$(git diff --name-only "$base" -- lib/tart/tools | grep -vE '^(lib/tart/tools/edit\.rb|lib/tart/tools/support/edit_diff\.rb|lib/tart/tools/safe_execute\.rb)$' || true)
      [ -z "$extra" ] || { echo "FAIL stays-intact: tools/ diff beyond the 3 named files:"; echo "$extra"; exit 1; }
      git diff --quiet "$base" -- test/fixtures/edit_golden.json test/golden_parity_test.rb test/edit_details_test.rb test/edit_fold_test.rb || { echo "FAIL stays-intact: golden machinery drifted"; exit 1; }
    fi
    if [ "$wake" = yes ]; then
      sha=$(sed -n '/# I48: the subagents completion wake arrives as a synthetic Proc/,/^        end$/p' bin/tart | shasum -a 256 | cut -d' ' -f1)
      [ "$sha" = "69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4" ] || { echo "FAIL stays-intact: the on_event rail region drifted (sha $sha)"; exit 1; }
      extra=$(git diff --name-only "$base" -- bin/tart lib/tart/subagents.rb lib/tart/subagents | grep -vE '^(bin/tart|lib/tart/subagents\.rb|lib/tart/subagents/supervisor\.rb|lib/tart/subagents/wake_bridge\.rb)$' || true)
      [ -z "$extra" ] || { echo "FAIL stays-intact: wake-side diff beyond the 4 named files:"; echo "$extra"; exit 1; }
    fi
    if [ "$edit" = yes ] && [ "$wake" = no ]; then
      git diff --quiet "$base" -- bin/tart lib/tart/subagents.rb lib/tart/subagents test/subagents_wake_wiring_test.rb || { echo "FAIL stays-intact: edit lane touched wake files"; exit 1; }
    fi
    if [ "$wake" = yes ] && [ "$edit" = no ]; then
      git diff --quiet "$base" -- lib/tart/tools test/edit_integrity_test.rb test/fixtures test/golden_parity_test.rb test/edit_details_test.rb test/edit_fold_test.rb || { echo "FAIL stays-intact: wake lane touched edit files"; exit 1; }
    fi
    echo "STAYS_INTACT_OK edit=$edit wake=$wake"
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
- id: edit-integrity-live
  ac: AC1, AC2
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (lib/tart/tools byte-identical —
    # measured). Deliverable legs hand-run at base this session: leg 1
    # prints INVARIANT_BROKEN on the real defect; leg 2 prints the
    # issue's BUG line shape via the verbatim repro.
    base=cd13c83ad43ac7805e763b6835ddef4e2350f298
    if [ ! -f test/edit_integrity_test.rb ]; then
      git diff --quiet "$base" -- lib/tart/tools test/fixtures || { echo "FAIL edit-integrity-live: edit files drifted on a non-edit tree"; exit 1; }
      echo "EDIT_INTEGRITY_LIVE_OK arm=edit-absent-disjoint"
      exit 0
    fi
    # Leg 1 — the AC2 invariant, live: an injected metadata crash can
    # never flip a completed mutation (spec-time harness, transcribed).
    D=$(mktemp -d /tmp/t94edit.XXXXXX)
    cat > "$D/driver.rb" <<'RUBY'
    require "tart"
    require "tart/tools/edit"
    require "tmpdir"
    module Tart::Tools::EditDiff
      def self.generate_unified_patch(*) = raise RuntimeError, "injected metadata crash"
    end
    Dir.mktmpdir do |dir|
      File.write(File.join(dir, "f.txt"), "alpha\nbravo\ncharlie\n")
      tool = Tart::Tools::Edit.new(cwd: dir)
      result = tool.execute(path: "f.txt", edits: [{ oldText: "bravo", newText: "BRAVO" }])
      mutated = File.read(File.join(dir, "f.txt")).include?("BRAVO")
      puts "result=#{result.inspect}"
      puts "mutated=#{mutated}"
      puts "details=#{tool.details.inspect}"
      puts(result.is_a?(String) && mutated && tool.details.nil? ? "INVARIANT_HOLDS" : "INVARIANT_BROKEN")
    end
    RUBY
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$D/driver.rb" 2>&1); ec=$?
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL edit-integrity-live: leg-1 driver ec=$ec"; exit 1; }
    echo "$out" | grep -q "INVARIANT_HOLDS" || { echo "FAIL edit-integrity-live: a metadata crash flipped the result (or details leaked)"; exit 1; }
    echo "$out" | grep -q "edit: display metadata generation failed: RuntimeError: injected metadata crash" || { echo "FAIL edit-integrity-live: the warn line is missing or mis-shaped"; exit 1; }
    # Leg 2 — the i15 fixture repro + the git-apply round trip.
    R=$(mktemp -d /tmp/t94repro.XXXXXX)
    cat > "$R/repro.rb" <<'RUBY'
    require "tart"
    require "tart/tools/edit"
    require "json"
    orig = File.read("test/fixtures/edit_i15_repro_orig.md")
    edits = JSON.parse(File.read("test/fixtures/edit_i15_repro_edits.json"))["edits"]
    dir = ARGV[0]
    path = File.join(dir, "ARCHITECT.md")
    File.write(path, orig)
    tool = Tart::Tools::Edit.new(cwd: dir)
    result = tool.execute(path: "ARCHITECT.md", edits: edits.map { |e| { oldText: e["oldText"], newText: e["newText"] } })
    File.write(File.join(dir, "patch.diff"), tool.details[:patch]) if tool.details && tool.details[:patch]
    puts "result=#{result.inspect}"
    puts "all_edits_applied=#{edits.all? { |e| File.read(path).include?(e["newText"]) }}"
    puts(result.is_a?(String) ? "REPRO_SUCCESS" : "REPRO_ERROR_RESULT")
    RUBY
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib "$R/repro.rb" "$R" 2>&1); ec=$?
    echo "$out"
    [ "$ec" -eq 0 ] || { echo "FAIL edit-integrity-live: leg-2 driver ec=$ec"; exit 1; }
    echo "$out" | grep -q "REPRO_SUCCESS" || { echo "FAIL edit-integrity-live: the i15 shape still errors"; exit 1; }
    echo "$out" | grep -q 'result="Successfully replaced 4 block(s) in ARCHITECT.md."' || { echo "FAIL edit-integrity-live: success string drift"; exit 1; }
    echo "$out" | grep -q "all_edits_applied=true" || { echo "FAIL edit-integrity-live: not all 4 edits landed"; exit 1; }
    [ -s "$R/patch.diff" ] || { echo "FAIL edit-integrity-live: the unified patch vanished"; exit 1; }
    head -1 "$R/patch.diff" | grep -q '^--- ARCHITECT.md$' || { echo "FAIL edit-integrity-live: patch envelope drift"; exit 1; }
    A=$(mktemp -d /tmp/t94apply.XXXXXX)
    cp test/fixtures/edit_i15_repro_orig.md "$A/ARCHITECT.md"
    cp "$R/patch.diff" "$A/patch.diff"
    ( cd "$A" && git apply --check patch.diff ) || { echo "FAIL edit-integrity-live: git apply --check rejects the patch"; exit 1; }
    ( cd "$A" && git apply patch.diff ) || { echo "FAIL edit-integrity-live: git apply failed"; exit 1; }
    cmp -s "$A/ARCHITECT.md" "$R/ARCHITECT.md" || { echo "FAIL edit-integrity-live: the patch round-trip is not byte-exact"; exit 1; }
    echo "EDIT_INTEGRITY_LIVE_OK arm=edit-deliverable"
  expect:
    exit_code: 0
    stdout_match: EDIT_INTEGRITY_LIVE_OK
- id: edit-pins
  ac: AC1, AC2, AC3, AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal. The lane's six declared pins,
    # standalone at the exact TERM-prefixed command.
    base=cd13c83ad43ac7805e763b6835ddef4e2350f298
    if [ ! -f test/edit_integrity_test.rb ]; then
      git diff --quiet "$base" -- lib/tart/tools test/fixtures || { echo "FAIL edit-pins: edit files drifted on a non-edit tree"; exit 1; }
      echo "EDIT_PINS_OK arm=edit-absent-disjoint"
      exit 0
    fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/edit_integrity_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL edit-pins: ec=$ec"; exit 1; }
    echo "$out" | grep -q "6 runs, " || { echo "FAIL edit-pins: pin count drift (want exactly the 6 declared pins)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors" || { echo "FAIL edit-pins: F/E nonzero"; exit 1; }
    echo "EDIT_PINS_OK arm=edit-deliverable"
  expect:
    exit_code: 0
    stdout_match: EDIT_PINS_OK
- id: edit-regression
  ac: AC3, AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal. pi's contract holds byte-exact:
    # the golden battery (10/89 at base), the details side channel
    # (7/25), the folded-path recovery — standalone, TERM-prefixed.
    # (Measured at base this session; edit_fold_test.rb rides the same
    # loader.)
    if [ ! -f test/edit_integrity_test.rb ]; then
      echo "EDIT_REGRESSION_OK arm=edit-absent-disjoint"
      exit 0
    fi
    for f in test/golden_parity_test.rb test/edit_details_test.rb test/edit_fold_test.rb; do
      out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "$f" 2>&1); ec=$?
      echo "$out" | tail -1
      [ "$ec" -eq 0 ] || { echo "FAIL edit-regression: $f ec=$ec"; exit 1; }
      echo "$out" | grep -q "0 failures, 0 errors" || { echo "FAIL edit-regression: $f F/E nonzero — pi contract drift"; exit 1; }
    done
    echo "EDIT_REGRESSION_OK arm=edit-deliverable"
  expect:
    exit_code: 0
    stdout_match: EDIT_REGRESSION_OK
- id: wake-wiring-live
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (bin/tart + subagents byte-
    # identical — measured; base carries the defect: grep finds
    # 'TUI.push_event' once, respond_to? false — preamble). The
    # deliverable legs: the real wiring greps, the frozen rail sha,
    # the frozen warn string, and the six wiring pins standalone.
    base=cd13c83ad43ac7805e763b6835ddef4e2350f298
    if [ ! -f lib/tart/subagents/wake_bridge.rb ]; then
      git diff --quiet "$base" -- bin/tart lib/tart/subagents.rb lib/tart/subagents || { echo "FAIL wake-wiring-live: wake files drifted on a non-wake tree"; exit 1; }
      echo "WAKE_WIRING_LIVE_OK arm=wake-absent-disjoint"
      exit 0
    fi
    grep -q "Subagents\.wake_bridge(session)" bin/tart || { echo "FAIL wake-wiring-live: bin/tart does not wire the seam"; exit 1; }
    grep -rq "TUI\.push_event" bin/tart lib && { echo "FAIL wake-wiring-live: the missing class-method reference survives:"; grep -rn "TUI\.push_event" bin/tart lib; exit 1; }
    sha=$(sed -n '/# I48: the subagents completion wake arrives as a synthetic Proc/,/^        end$/p' bin/tart | shasum -a 256 | cut -d' ' -f1)
    [ "$sha" = "69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4" ] || { echo "FAIL wake-wiring-live: the on_event rail region drifted (sha $sha)"; exit 1; }
    grep -q 'warn "subagents: supervisor wake failed: #{e.message}"' lib/tart/subagents/supervisor.rb || { echo "FAIL wake-wiring-live: the frozen surface warn string is absent"; exit 1; }
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_wake_wiring_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL wake-wiring-live: wiring pins ec=$ec"; exit 1; }
    echo "$out" | grep -q "6 runs, " || { echo "FAIL wake-wiring-live: pin count drift (want exactly the 6 declared pins)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors" || { echo "FAIL wake-wiring-live: F/E nonzero"; exit 1; }
    echo "WAKE_WIRING_LIVE_OK arm=wake-deliverable"
  expect:
    exit_code: 0
    stdout_match: WAKE_WIRING_LIVE_OK
- id: wake-regression
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal. The subagent surfaces the wake
    # rides on hold byte-behavior: the intercom battery (28/269 at
    # base, ~10 s measured) and the box battery (30/128, ~33 s),
    # standalone, TERM-prefixed. NO declared flake classes — a red
    # is real.
    if [ ! -f lib/tart/subagents/wake_bridge.rb ]; then
      echo "WAKE_REGRESSION_OK arm=wake-absent-disjoint"
      exit 0
    fi
    for f in test/subagents_intercom_test.rb test/subagent_box_test.rb; do
      out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest "$f" 2>&1); ec=$?
      echo "$out" | tail -1
      [ "$ec" -eq 0 ] || { echo "FAIL wake-regression: $f ec=$ec"; exit 1; }
      echo "$out" | grep -q "0 failures, 0 errors" || { echo "FAIL wake-regression: $f F/E nonzero"; exit 1; }
    done
    echo "WAKE_REGRESSION_OK arm=wake-deliverable"
  expect:
    exit_code: 0
    stdout_match: WAKE_REGRESSION_OK
```

## Builder Prompt

### edit-integrity

# I94 issue-fixes — lane `edit-integrity` builder prompt

You are the builder for lane **edit-integrity** of iteration
**I94 issue-fixes** (space `20261009-pi-port`). Your contract is the
FROZEN file `architecture/I94-issue-fixes.md` — Grounds, Specification
(E-Laws E1–E6, pins E1–E6), Acceptance Criteria (AC1–AC4, AC7 + the
8-gate frozen battery). Read it first; it is self-contained. Anything
not in the contract is not the task.

## The task in one paragraph

The edit tool (repo `repos/tart`, base `cd13c83` = origin/main)
currently writes the file and THEN generates display metadata —
so a crash in the diff-lcs Hunk recipe (issue #15:
`undefined method '[]=' for nil`) becomes the tool's result while the
file carries the edits. You make the reported result structurally
independent of metadata generation (guard + warn + degrade to no
details), replace the crashing `Diff::LCS.diff`+`Hunk` patch recipe
with hunks derived from the proven `line_diff_parts` engine (ONE diff
recipe; patches that `git apply` cleanly), and give `safe_execute`'s
internal-error results the exception class + first backtrace line
while pi's `ArgumentError` contract messages stay byte-exact.

## What you deliver

1. `lib/tart/tools/edit.rb` — the E1/E2 guard: metadata generation
   (diff string + unified patch) moves BEFORE `File.binwrite`, inside
   a rescue that RE-RAISES `Fast::Completions::CancelledError`, warns
   exactly `edit: display metadata generation failed: #{e.class}: #{e.message}`
   on any other StandardError, and leaves `@details` nil on
   degradation. The success string and the write path are untouched.
2. `lib/tart/tools/support/edit_diff.rb` — E3:
   `generate_unified_patch` derives its hunks from `line_diff_parts`;
   the `Diff::LCS.diff`/`Diff::LCS::Hunk` recipe and
   `require "diff/lcs/hunk"` are DELETED (`require "diff/lcs"` stays —
   `line_diff_parts` and the fuzzy matcher ride `Diff::LCS.sdiff`).
   The envelope is byte-preserved: `--- #{path}\n+++ #{path}\n` +
   `@@ -o,oc +n,nc @@` hunks, context 4, headers only, `""` for no
   changes; hunks merge when context windows overlap or touch.
   E4: `generate_diff_string` output byte-unchanged (pi goldens hold).
3. `lib/tart/tools/safe_execute.rb` — E5's frozen rescue shape
   (ArgumentError byte-exact; everything else gets
   `"#{e.class}: #{e.message} (at #{site})"`, site omitted when nil;
   the CancelledError re-raise above is byte-untouched).
4. `test/fixtures/edit_i15_repro_orig.md` +
   `test/fixtures/edit_i15_repro_edits.json` — byte-exact copies from
   `/Users/eric/architect/spaces/20261110-knowledge-builder/tmp/bugreports/ARCHITECT.orig.md`
   and `…/replay-edits.json` (READ-ONLY source; the stays-intact gate
   sha-pins both copies).
5. NEW `test/edit_integrity_test.rb` — EXACTLY the 6 named pins
   (Specification E-Pins), hermetic, self-contained helpers. Suite
   grows 1535 → **1541 runs**, 0F/0E/5S. No 7th pin; nothing deleted
   or renamed anywhere.
6. Your scratch + report: `build/I94-issue-fixes-edit-integrity/scratch/**`
   and `build/I94-issue-fixes-edit-integrity/report.md` (sections per
   the Specification's Builder Report block).

## Boundaries (the scope/stays-intact gates enforce them)

- NEVER touch: `bin/tart`, `lib/tart/subagents.rb`,
  `lib/tart/subagents/**`, `lib/tart/core/**`, `lib/tart/agent/loop.rb`,
  `lib/tart/hooks.rb`, `lib/tart/render/**`, `Gemfile`, `Gemfile.lock`,
  `.ruby-version`, `test/golden_parity_test.rb`,
  `test/edit_details_test.rb`, `test/edit_fold_test.rb`,
  `test/fixtures/edit_golden.json`, the OTHER lane's files
  (`test/subagents_wake_wiring_test.rb` must not appear), anything
  under `project/pi-port`.
- The diff-lcs GEM stays (sdiff); no new deps; no version bump.
- No mock/stub of classes under test EXCEPT the two sanctioned
  metadata-crash/cancellation injections (pins E3–E5) — the defect
  class demands them.
- **Never commit, stage, or push anything.** Your work stays
  uncommitted at the lane tree (the no-commit protocol; the
  integrator owns commits). The git-write guard denying you is
  expected behavior.

## Verification (run all of it; the judge re-runs it cold)

- `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` →
  **1541 runs, 0 failures, 0 errors, 5 skips** (NEVER bare rake —
  the TERM prefix is the standing law).
- `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/edit_integrity_test.rb`
  → 6 runs, 0F/0E.
- Regression: `… ruby -Itest test/golden_parity_test.rb` (10 runs),
  `… test/edit_details_test.rb`, `… test/edit_fold_test.rb` — all
  0F/0E, byte-exact pi contract.
- The `edit-integrity-live` gate's legs from the frozen battery —
  run them; the injected-crash driver must print `INVARIANT_HOLDS`
  and the fixture repro must print `REPRO_SUCCESS` with a
  `git apply`-clean patch.
- NO declared flake classes at this base (I87/I88/I90 are all in
  it) — a red is real. NEVER nohup any run.

## Report

The Builder Report sections are frozen in the Specification — PHASE 0
declarations FIRST (disagree before you build, not after; "none" is a
valid answer), the diff itemized per hunk with its law cited, the
shipped guard order + hunk grouper algorithm in your shipped words,
per-pin property + why-deterministic, and your own run of every gate
in the battery with a measured one-liner each.

### wake-wiring

# I94 issue-fixes — lane `wake-wiring` builder prompt

You are the builder for lane **wake-wiring** of iteration
**I94 issue-fixes** (space `20261009-pi-port`). Your contract is the
FROZEN file `architecture/I94-issue-fixes.md` — Grounds, Specification
(W-Laws W1–W4, pins W1–W6), Acceptance Criteria (AC5–AC7 + the 8-gate
frozen battery). Read it first; it is self-contained. Anything not in
the contract is not the task.

## The task in one paragraph

Since I48, every interactive subagent wake (completion notify,
supervisor ask) has died in a rescue: `bin/tart` :458 ferries wake
blocks through `TUI.push_event(block)` — a class method that DOES NOT
EXIST (`Tart::TUI.respond_to?(:push_event)` → false; only
`Session#push_event`). Detached async children time out on asks that
never surface (issue #14). The landing rail downstream of the push is
CORRECT and byte-frozen. You extract the ferry into the tested seam
`Subagents.wake_bridge(session)` over the in-scope `session`, wire
bin/tart to it, give `SupervisorChannel#surface`'s bare rescue the
Manager's warn parity, and prove with wiring-level pins that a
completion AND an ask each open a parent agent turn with ZERO
keypress through the real objects.

## What you deliver

1. NEW `lib/tart/subagents/wake_bridge.rb` — W1's frozen shape,
   byte-exact (`Subagents.wake_bridge(session)` →
   `KernelBridge.new(->(block) { session.push_event(block) })`).
2. `bin/tart` — :458 becomes `kernel: Subagents.wake_bridge(session),`.
   NOTHING else: the `kernel.on_event` rail (:576-583) is byte-frozen
   (the gate sha-pins the region) and `TUI.push_event` must appear
   nowhere in `bin/tart` or `lib/` afterward.
3. `lib/tart/subagents.rb` — EXACTLY ONE added line:
   `require_relative "subagents/wake_bridge"`.
4. `lib/tart/subagents/supervisor.rb` — W3: `surface`'s rescue body
   gains exactly `warn "subagents: supervisor wake failed: #{e.message}"`
   (kick_wake parity). The ask stays queued before the wake attempt;
   the `return unless @kernel` arm is byte-untouched. NOTHING else in
   the file moves.
5. NEW `test/subagents_wake_wiring_test.rb` — EXACTLY the 6 named
   pins (Specification W-Pins), hermetic, self-contained helpers in
   the subagents_intercom/subagent_box idiom (ScriptedSession +
   MockLLMServer + TestChat; the reaper staging idiom; ZERO native
   events pushed in W3/W4). Suite grows 1535 → **1541 runs**,
   0F/0E/5S. No 7th pin; nothing deleted or renamed anywhere.
6. Your scratch + report: `build/I94-issue-fixes-wake-wiring/scratch/**`
   and `build/I94-issue-fixes-wake-wiring/report.md` (sections per
   the Specification's Builder Report block).

## Boundaries (the scope/stays-intact gates enforce them)

- NEVER touch: `lib/tart/subagents/manager.rb` (kick_wake is the
  parity REFERENCE, byte-frozen), `lib/tart/core/**` (the Poller is
  disproven-correct), `lib/tart/agent/loop.rb` (Loop#wake's contract
  stands), `lib/tart/hooks.rb` (the I47 drain), `lib/tart/tools/**`,
  `test/golden_parity_test.rb`, `test/edit_*`, `test/fixtures/**`,
  `Gemfile`, `Gemfile.lock`, `.ruby-version`, the OTHER lane's files
  (`test/edit_integrity_test.rb` must not appear), anything under
  `project/pi-port`.
- Print mode is by design (kernel nil → no wake attempt, notify rides
  the final drain) — pin W6 proves it, do not "fix" it.
- The only sanctioned double is W5's raising-kernel injection (the
  rescue IS the unit under test). The ferry, the kernel, the rail,
  and the parent loop in W1/W3/W4 are the REAL objects.
- **Never commit, stage, or push anything.** Your work stays
  uncommitted at the lane tree (the no-commit protocol; the
  integrator owns commits). The git-write guard denying you is
  expected behavior.

## Verification (run all of it; the judge re-runs it cold)

- `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` →
  **1541 runs, 0 failures, 0 errors, 5 skips** (NEVER bare rake —
  the TERM prefix is the standing law).
- `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/subagents_wake_wiring_test.rb`
  → 6 runs, 0F/0E.
- Regression: `… ruby -Itest test/subagents_intercom_test.rb` (28
  runs, ~10 s), `… ruby -Itest test/subagent_box_test.rb` (30 runs,
  ~33 s) — all 0F/0E.
- The `wake-wiring-live` gate's legs from the frozen battery — run
  them: the seam grep, the `TUI.push_event` absence sweep, the rail
  sha, the frozen warn string, the 6 pins.
- NO declared flake classes at this base (I87/I88/I90 are all in
  it) — a red is real. NEVER nohup any run.

## Report

The Builder Report sections are frozen in the Specification — PHASE 0
declarations FIRST (disagree before you build, not after; "none" is a
valid answer), the diff itemized per hunk with its law cited, the
zero-keypress wiring trace end-to-end in your shipped words, per-pin
property + why-deterministic, and your own run of every gate in the
battery with a measured one-liner each.

## Builder Report

### edit-integrity

# I94 issue-fixes — Builder Report, lane `edit-integrity`

Repo `tart`, lane worktree `build/I94-issue-fixes-edit-integrity/wt` @ `cd13c83ad43ac7805e763b6835ddef4e2350f298` = origin/main, branch `lane/I94-issue-fixes-edit-integrity`. Ruby 4.0.9, diff-lcs 1.6.2 (the Gemfile.lock pin, always under `bundle exec`). Work UNCOMMITTED (the no-commit protocol — integrator owns commits).

## PHASE 0 declarations (before any build; none is a disagreement with the fix design)

1. **No blocking disagreements with the frozen contract.** Every spec claim was verified against the tree before building: binwrite-before-metadata at edit.rb:229–232; the `Diff::LCS.diff`+`Diff::LCS::Hunk` recipe in `build_hunks` and `require "diff/lcs/hunk"` at edit_diff.rb:4; `{error: e.message}` at safe_execute.rb:69; `line_diff_parts` riding `Diff::LCS.sdiff`; the golden-parity boundary (all five pi error cases raised as ArgumentError inside the safe_execute block); the fixture SHAs matching the frozen pins byte-exact; the declared-RED evidence reproducing at base (verbatim outputs in scratch/research/evidence.md).
2. **Obs-1 (grounds amplification, not contradiction):** the Grounds say the Hunk recipe crashes "for certain 4-disjoint-edit shapes". Measured at base: **every multi-change patch shape is broken** — any shape needing `Hunk#unshift` merging (change gap ≤ 2×context, e.g. l2+l10 in a 12-line file, gap 7) crashes with `undefined method '[]=' for nil` at diff-lcs-1.6.2 hunk.rb:197, and any gap > 2×context emits a **corrupt patch** (hunks concatenated without a newline: ` line6@@ -8,5 +8,5 @@`). Single-change shapes worked. The E3 cure therefore restores multi-hunk patches generally, not just the i15 shape.
3. **Obs-2 (measured, anticipated by E3's "round-trips are the contract"):** the old recipe's adjacent-merge output **mispairs changed lines** (`-line3\n+LINE2` for an edit of line2) — `git apply --check` passes but the round-trip yields bytes DIFFERENT from the written file. Consequently the new `line_diff_parts`-derived hunks necessarily differ from the old bytes in body-line pairing exactly where the old bytes were wrong; the envelope FORM (`--- path` / `+++ path` / `@@ -o,oc +n,nc @@`, context 4, headers only, `""` for no changes) is preserved. Verified byte-equal for single-hunk shapes except one deliberate addition: every hunk now ends with `\n` (see Obs-4).
4. **Obs-3 (environment):** bare `ruby -Ilib` loads a SYSTEM diff-lcs 2.0.0 (same crash signature at hunk.rb:192). All verification runs under `bundle exec` per the standing TERM-prefixed gate command — already the law; no deviation taken.
5. **Obs-4 (git-apply anchoring, discovered while making the round-trips pass; declared, no spec change):** git 2.56.0 rejects a patch file whose final line lacks a trailing newline ("corrupt patch") AND anchors a last hunk with NO trailing context to the end of the file ("patch does not apply"; GNU patch(1) accepts the same bytes — bisect in scratch/research/evidence.md). The shipped hunks therefore each end with `\n`, which is also what real git diffs emit for trailing-newline content.

## THE DIFF ITEMIZED (3 modified lib files + 1 new test file + 2 new fixtures; full patch snapshot: scratch/research/lane-diff.patch, sha256 d50ad24a…)

### `lib/tart/tools/safe_execute.rb` — one hunk, law E5

- Old: `rescue StandardError => e` → `{error: e.message}`.
- New: `site = e.backtrace&.first`; `message = e.is_a?(ArgumentError) ? e.message : "#{e.class}: #{e.message}#{" (at #{site})" if site}"`; `{error: message}` — the spec's E5 frozen shape byte-verbatim. The `CancelledError` re-raise above is untouched. Why: pi's five golden error cases are deliberate ArgumentError contract raises and must stay byte-exact; every other StandardError is an internal defect and now carries class + first backtrace line.

### `lib/tart/tools/edit.rb` — one hunk, laws E1/E2

- Old (inside `FileMutationQueue.with`, after `check_cancelled`): `File.binwrite` FIRST, then `generate_diff_string` + `generate_unified_patch` + `@details = {…}` + success string.
- New: `final_content` unchanged; then a `begin` block computing `diff_result` + `patch` + `metadata = {diff:, patch:, first_changed_line:}` BEFORE the write, guarded: `rescue Fast::Completions::CancelledError → raise`; `rescue StandardError => e → warn "edit: display metadata generation failed: #{e.class}: #{e.message}"` (metadata stays nil). Then the UNTOUCHED write path (`File.binwrite(absolute_path, final_content)` + `check_cancelled`), then `@details = metadata` and the byte-unchanged success string. Why: the reported result becomes structurally independent of metadata generation — a metadata crash can never flip a completed mutation (E1) and degrades to NO details, the pre-I57 header-only render (E2).

### `lib/tart/tools/support/edit_diff.rb` — two hunks, laws E3/E4

- Hunk 1 (require line): deleted `require "diff/lcs/hunk"`; `require "diff/lcs"` STAYS (E3 — `line_diff_parts` rides `Diff::LCS.sdiff`).
- Hunk 2 (the recipe): deleted `build_hunks`'s entire `Diff::LCS.diff` + `Diff::LCS::Hunk` body (the ldiff recipe with `file_length_difference` bookkeeping and `Hunk#unshift` merging). New body in the same method name/signature (`build_hunks(old_content, new_content, context_lines)` → String), plus four private-module helpers:
  - `patch_change_runs` — ONE walk of `line_diff_parts(old, new)` with per-file 1-based line cursors; each maximal change region (one removed run + its added run, the `merge_change_runs` jsdiff pairing) becomes a run `{old_start:, new_start:, pre:, removed:, added:, post:}` where `pre`/`post` are the full common runs around it; a common part closes the open run and stays available as the next run's `pre`.
  - `run_old_end` — a run's last old line (`old_start - 1` for pure insertions); the grouper's merge-gap measure.
  - `hunk_string` — one group's bytes: head = first run's `pre`.last(context), tail = last run's `post`.first(context), full gap as context between merged runs; ` `/`-`/`+` prefixes; header `@@ -old_first,old_count +new_first,new_count @@` with `old_first = first[:old_start] - head.length` (−1 when the range is empty — the unified-diff `-0,0`/`+0,0` convention); hunk ends with `\n`.
  - `part_lines` — the `generate_diff_string` idiom (`split("\n", -1)`, pop the trailing `""`).
- `generate_unified_patch`'s envelope line `"--- #{path}\n+++ #{path}\n#{hunks}"` and the `""`-for-no-changes path are untouched. `generate_diff_string` is untouched (E4 — pi goldens hold byte-exact).

### `test/edit_integrity_test.rb` (NEW) — exactly the 6 declared E-Pins, no 7th, in the declared order; hermetic (mktmpdir setup/teardown, no network, no live LLM); the only injections are the two sanctioned metadata-crash/cancellation stubs via module-reopen with an `ensure`-restore (load-bearing: rake runs the suite in one process) and the declared `git apply` shells.

### `test/fixtures/edit_i15_repro_orig.md` + `test/fixtures/edit_i15_repro_edits.json` (NEW) — byte-exact copies of the read-only kb-space bugreports; shasum verified `2bb6f07a8c4837721799f1910b8fcbc06471a69728238f39097f9c3cec256b9a` and `c3691f4bffa2516e77641f45b7da568243517a97e7d34bb547f6bdefa35f9b26` (the stays-intact gate re-verifies).

Nothing deleted, nothing renamed; porcelain = exactly the lane's 6 touch-set paths (scope gate GREEN).

## SEMANTICS AS SHIPPED

**The guard order (E1/E2).** `execute` resets `@details = nil` (per-call reset, untouched); validates input; resolves the path; enters `FileMutationQueue.with`; cancellation checks and access checks unchanged; computes `final_content` unchanged. THEN: metadata first — `generate_diff_string` then `generate_unified_patch` inside one `begin`; `CancelledError` re-raises (cancellation always propagates, and it now propagates BEFORE the write, so the file is never written on a cancelled call); any other `StandardError` warns the frozen line to stderr and leaves `metadata = nil`. THEN: `File.binwrite` (the write path byte-untouched), the post-write `check_cancelled` (untouched position), `@details = metadata` (nil on degradation — the call carries no `details` and `Edit#call`'s `if tool_call && @details` arm never fires), and the pi-pinned success string returned regardless of the metadata outcome. A write failure still surfaces as an honest `{error:}` on an unmutated file via safe_execute.

**The hunk grouper (E3).** One diff recipe: `line_diff_parts` (the jsdiff-style sdiff path that survives the #15 shape) is walked exactly once, carrying 1-based cursors in both files. Each maximal change region becomes a run holding its removed lines, its added lines, its cursor positions, and the full common runs before (`pre`) and after (`post`) it. Runs are grouped greedily left-to-right: a run joins the current group when the unchanged old-line gap between it and the group's last run (`run[:old_start] - run_old_end(prev) - 1`) is ≤ 2×context_lines — i.e. the two runs' context windows overlap or touch; otherwise it opens a new group. Each group emits one hunk: head context = up to `context_lines` common lines before the first run; between merged runs the ENTIRE gap shows as context (the merge condition caps it at 2×context); tail context = up to `context_lines` common lines after the last run. Header numbers: first old/new line = the run's cursor minus head length; when a range is empty (pure insertion / full deletion) the field is the line BEFORE the change (`-0,0` at BOF, `+0,0` for deleting everything) per the unified-diff convention git itself emits. Every hunk ends with `\n` and hunks concatenate (git apply rejects a final line without a newline on git 2.56.0, and anchors a context-less last hunk to EOF — both measured; with the tail context included, mid-file hunks search normally and EOF hunks anchor correctly).

## THE PINS (test/edit_integrity_test.rb — 6 runs, 29 assertions, 0F/0E/0S; stable across seeds 42282/1/42/999)

1. `test_the_i15_repro_reports_success_applies_all_four_edits_and_the_patch_round_trips` — Property: the recorded 4-edit i15 shape returns EXACTLY `"Successfully replaced 4 block(s) in ARCHITECT.md."`, lands all four edits (file bytes equal the orig with the four first-occurrence replacements applied in order), carries a non-empty `details[:patch]` beginning `--- ARCHITECT.md\n+++ ARCHITECT.md\n@@ `, and that patch `git apply`es onto the orig in a mktemp dir reproducing the written bytes byte-exact. Deterministic because: the fixture files are sha-pinned static bytes; every oldText is unique (the tool enforces it), so the first-occurrence replacement oracle equals the tool's exact-match path; git apply is byte-deterministic.
2. `test_unified_patch_round_trips_adjacent_disjoint_and_single_line_insert_shapes` — Property: two edits inside one context window merge to ONE hunk, two edits 9 unchanged lines apart stay TWO hunks (gap ≤ 2×context merges, gap > stays split), a single-line insertion emits one hunk; each patch round-trips via `git apply` byte-exact. Deterministic: synthetic 12-line ASCII content, `EditDiff.generate_unified_patch` called directly (pure function of its two string arguments), hunk count = `@@ `-header occurrences.
3. `test_a_metadata_crash_never_flips_a_completed_mutation` — Property: with `generate_unified_patch` stubbed to raise (the ONE sanctioned injection), the edit STILL returns the success string, the file IS written, and the call carries NO details (`tool.details` nil — no placeholder patch). Deterministic: the stub raise is the only failure source; file bytes asserted exactly.
4. `test_a_metadata_crash_warns_with_class_and_message` — Property: same injection (RuntimeError so the class token is exact) warns exactly `edit: display metadata generation failed: RuntimeError: injected metadata crash` on stderr — asserted via `assert_output(nil, /edit: display metadata generation failed: RuntimeError: injected/)`. Deterministic: the warn is the only stderr write in the flow.
5. `test_cancellation_propagates_through_the_metadata_guard` — Property: the stub raising `Fast::Completions::CancelledError` propagates out of `execute` (`assert_raises`) and the file is NOT written (the guard re-raises before `File.binwrite` — the E1 ordering made this structural). Deterministic: outside a reactor `Cancellation.check` is a no-op, so the stub is the only CancelledError source; the unwritten file is asserted byte-exact.
6. `test_safe_execute_error_shapes` — Property: one tool double (a fresh class including `Tools::SafeExecute`; no class under test is mocked) exercising the rescue both ways — a `NoMethodError("boom")` yields `{error:}` matching `\ANoMethodError: boom \(at .+\)\z` and an `ArgumentError("pi contract message")` yields byte-exact `{error: "pi contract message"}`. Deterministic: the raise site is inside the test, so the backtrace-first token exists and matches the loose `.+`; the ArgumentError branch is a pure passthrough.

## GATE EVIDENCE (the lane's own runs of the frozen 8-gate battery, cwd = lane worktree, 2026-11-14; gate bodies verbatim from architecture/I94-issue-fixes.md, transcripts in scratch/research/gate-evidence.txt)

| gate | arm | measured result |
|------|-----|-----------------|
| suite | deliverable (edit pin file present) | SUITE_OK ec=0 — `1541 runs, 0 failures, 0 errors, 5 skips` (1535 + exactly 6); measured twice: 10437 assertions (first run) and 10442 (transcript run) — the standing dynamic band |
| scope | lane/I94-issue-fixes-edit-integrity | SCOPE_OK — porcelain = exactly the 6 lane touch-set paths |
| stays-intact | edit=yes wake=no | STAYS_INTACT_OK — fixture shas match, `diff/lcs/hunk` gone, tools/ diff = the 3 named files, golden machinery zero-diff, wake files zero-diff |
| edit-integrity-live | edit-deliverable | EDIT_INTEGRITY_LIVE_OK — leg 1 prints `INVARIANT_HOLDS` + the exact warn line; leg 2 prints `REPRO_SUCCESS` / `result="Successfully replaced 4 block(s) in ARCHITECT.md."` / `all_edits_applied=true`, patch `git apply --check`-clean, round-trip byte-exact |
| edit-pins | edit-deliverable | EDIT_PINS_OK — `6 runs, 29 assertions, 0 failures, 0 errors, 0 skips` |
| edit-regression | edit-deliverable | EDIT_REGRESSION_OK — golden_parity 10/89, edit_details 7/25, edit_fold 13/29, all 0F/0E |
| wake-wiring-live | wake-absent-disjoint | WAKE_WIRING_LIVE_OK arm=wake-absent-disjoint — bin/tart + subagents zero-diff |
| wake-regression | wake-absent-disjoint | WAKE_REGRESSION_OK arm=wake-absent-disjoint |

Vector: **8 GREEN / 0 RED**. Full-suite assertion count sits in the standing dynamic band (base 10400–10401 + the lane's own assertions; measured 10437 and 10442 across two runs). Cold re-run by the judge expected identical: no clocks, no network, no sleeps in the new pins.

## ARTIFACT INDEX (build/I94-issue-fixes-edit-integrity/scratch/**)

- `research/evidence.md` — raw RED-at-base + patched outputs: repro, injection, old-recipe crash/corruption/mispairing probes, the 13-shape round-trip matrix, git-apply anchoring bisect, patch byte shapes, i15 patch hunk headers + preimage check.
- `research/lane-diff.patch` — the lane's complete `git diff` snapshot (sha256 d50ad24a35a8af8935a750a3dcad4720866864bd950e56ad25374409bf8c41b4, 236 lines).
- `research/gate-evidence.txt` — the 8 gate runs verbatim.
- `drivers/base-repro.rb` — the verbatim i15 repro (RED at base, GREEN patched).
- `drivers/base-inject.rb` — the injected-metadata-crash harness (INVARIANT_BROKEN at base, INVARIANT_HOLDS patched).
- `drivers/shape2.rb` / `shape3.rb` / `shape4.rb` / `new-shapes.rb` — the old recipe's crash/corrupt/mispair shape probes.
- `drivers/roundtrip.rb` — the 13-shape grouper round-trip matrix (all CLEAN/BYTE-EXACT).
- `drivers/diag.rb` / `bisect.rb` — git 2.56.0 apply anchoring + trailing-newline bisection.
- `drivers/preimage-check.rb` — i15 patch preimage vs orig byte-equality proof.
- `drivers/tool-rt.rb` / `patch-diff.rb` — tool-level patch dump + byte-shape captures.
- `gates/*.sh` — the 8 gate bodies transcribed verbatim from the frozen battery.

## Residual risks / notes for the judge

- The shipped patch bytes are byte-different from the old recipe in exactly two measured-and-necessary ways: correct line pairing where the old recipe mispaired (the old bytes round-tripped WRONG), and a trailing `\n` per hunk (git 2.56.0 rejects a final line without one; the frozen gate legs write `details[:patch]` verbatim and must pass `git apply --check`). No test, golden, or session fixture pins patch bytes (grepped: only presence assertions in edit_details_test/chat_test).
- `\ No newline at end of file` machinery is NOT built (per the spec's explicit exclusion); a patch for content whose last line lacks a newline would not round-trip — the same limitation the old recipe had. All frozen pins and gate legs use trailing-newline content.
- The gate-scratch dirs (/tmp/t94edit.*, /tmp/t94repro.*, /tmp/t94apply.*) are mktemp-only under /tmp, per the battery's own design; no repo-local residue was created (scope gate confirms).
- Builder scratch outside the deliverables: /tmp/t94-builder-base/** (drivers, materialized base tree for RED evidence, gate transcripts) — ephemeral, plus the copies under scratch/**.

STATUS: COMPLETE

### wake-wiring

# I94 issue-fixes — lane `wake-wiring` — Builder Report

## STATUS: COMPLETE_WITH_CONCERNS

Concerns (non-blocking, declared in PHASE 0 below):
1. W-pin 3's staging phrase ("a staged terminal async run (the box-test
   staging idiom …)… The reaper's notify fires") conflicts with the code's
   notify facts: the reaper legs never notify. Shipped through the real
   owned-async settle path instead (details in PHASE 0 item 1). Every other
   pin property, all four W-laws, the touch set, and the battery are met
   verbatim.
2. W5 reaches the private `surface` synchronously (`channel.send(:surface,
   request)`) for a deterministic warn capture — a declared harness choice
   (PHASE 0 item 2); the real scan→surface thread path is proven separately
   by W4.

## PHASE 0 declarations (made BEFORE building; checked, not silent)

Checked before building: `bin/tart` :423/:458/:576-583 (session block param
in scope at :458; rail region present), `lib/tart/subagents.rb`
(KernelBridge already lives there — the seam composes it, not a duplicate),
`lib/tart/subagents/supervisor.rb` :360-368 (surface, `private` at :268),
`lib/tart/subagents/manager.rb` :1085-1097 (kick_wake + the parity string,
byte-frozen reference), `lib/tart/tui.rb` :290 (`Session#push_event` →
`RatatuiRuby::SyntheticEvents.push`, thread-safe), `lib/tart/core/loop.rb`
(event-only `run`, `async` reactor-context-only, `drain_synthetic` each
frame), `lib/tart/core/poller.rb` :62 (pushes `:wake` when synthetics
pending), `lib/tart/agent/loop.rb` :245 (`wake` drains `pending_next_turn`
as the opening turn, no-ops in-run), test idioms (`ScriptedSession` in
test/test_helper.rb, `MockLLMServer`/`TestChat` in test/support/
mock_llm_server.rb, the intercom round-trip parent-loop form, the box
staging + Thread.new-grep idioms), base suite literal 1535/0F/0E/5S.

1. **W-pin 3's "reaper's notify" does not exist in the code (declared,
   resolved).** The reaper legs (`reap_run`/`adopt_terminal_disk`/
   `reap_from_result`/`reap_dead_repair`, driven by `box_sweep`/`sweep_home`)
   converge adopted runs DISK-ONLY and never notify — the frozen Law says
   "the adopter never speaks for a run it did not spawn"
   (manager.rb:729-731), and `notify_completion` fires only inside
   `settle_run` under `record[:owned] && record[:async]` (manager.rb:717).
   A purely box-test-staged (adopted) run therefore cannot produce the
   pin's declared property — "the mock server captures a NEW request
   carrying the `subagent-notify` content" — without violating the
   no-mocks bar (e.g. `send(:notify_completion)` on a synthetic record).
   RESOLUTION SHIPPED: the notify is driven through the REAL owned-async
   settle path (the intercom round-trip real-child idiom: a real
   `bin/tart -p` child against the MockLLMServer; the Manager's watcher
   settles it → notify_completion → kick_wake). That run's disk lifecycle
   IS literally "status.json running + a live pid + result.json" (the
   spawn writes status.json running with the live child pid; the settle
   writes result.json before the terminal flip — the exact sequence the
   phrase describes). Every object in the pin stays REAL (Manager,
   watcher, ferry, kernel, rail, parent loop); no sanctioned-double
   boundary is crossed.
2. **W5 drives `surface` synchronously via `channel.send(:surface,
   request)` (declared).** On the real poll thread the warn fires
   microseconds after the queue registration — an assert_output window
   closed on `channel.pending.any?` is a timing bet, exactly the I88 class
   this repo cured. The pin's unit is the rescue body itself; the
   synchronous call is deterministic. The house already reaches privates
   in wiring pins (`chat.send(:subagent_box_rows)`,
   `manager.instance_variable_set(:@kernel, bridge)` — subagent_box_test).
   The REAL scan→surface thread path is exercised by W4.
3. **The rail's else arm in the W3/W4 harness records instead of calling a
   surface (declared).** bin/tart's frozen rail routes non-wake events to
   `surface.on_event`; no surface exists headless. The harness transcribes
   the frozen Proc + :synthetic arm byte-shape and appends else-arm
   arrivals to an asserted-empty array — which doubles as the
   zero-native-events proof at the rail itself. The rail REGION in bin/tart
   is untouched (sha proof below).
4. **W1's frozen block in the contract is indented 2 spaces (markdown list
   item); the shipped file is the de-indented content.** Mechanical check:
   the spec's fenced block with the common 2-space prefix stripped ==
   `lib/tart/subagents/wake_bridge.rb` byte-for-byte (518 bytes, true).
5. No other disagreements. The touch set, the ONE require line, the warn
   parity string, the 6 pin names, the 1535→1541 growth, W6's by-design
   print mode, and every boundary were verified against the actual source
   and honored exactly.

## THE DIFF ITEMIZED (old bytes → new bytes per hunk, law cited)

Four repo paths changed, one added file, one added test. `git diff --stat`:
`bin/tart | 2 +-; lib/tart/subagents.rb | 1 +; lib/tart/subagents/supervisor.rb
| 4 ++--; 3 files changed, 4 insertions(+), 3 deletions(-)` plus two
untracked files. Work stays UNCOMMITTED (git status shows 3 modified + 2
untracked; branch `lane/I94-issue-fixes-wake-wiring`).

### Hunk 1 — bin/tart :458 (W2 — the boot wiring swap)

```diff
           subagents_manager = Subagents.register(hooks:,
-            kernel: Subagents::KernelBridge.new(->(block) { TUI.push_event(block) }),
+            kernel: Subagents.wake_bridge(session),
             agent: -> { surface.agent }, cwd: workdir, env: ENV, identity:)
```

ONE line. The `session` block param (bin/tart :423, `TUI.run … do |session|`)
is in scope. NOTHING else in bin/tart moved: the `kernel.on_event` rail
(:576-583) is byte-identical — region sha256
`69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4` measured
post-change (matches the frozen pin). `TUI.push_event` appears NOWHERE in
bin/tart or lib/ after the swap (`grep -rn "TUI\.push_event" bin/tart lib`
→ 0 hits).

### Hunk 2 — lib/tart/subagents.rb (W2 — EXACTLY ONE added line)

```diff
 require_relative "subagents/supervisor"
+require_relative "subagents/wake_bridge"
 require_relative "subagents/workflows"
```

ONE line, inserted in the sorted require block between supervisor and
workflows. No other byte in the file moved.

### Hunk 3 — lib/tart/subagents/supervisor.rb :364-368 (W3 — warn parity)

```diff
         @kernel.async { loop_for_wake&.wake }
-      rescue StandardError
-        nil
+      rescue StandardError => e
+        warn "subagents: supervisor wake failed: #{e.message}"
       end
```

The rescue body gains exactly the frozen warn string (parity with
Manager#kick_wake's `"subagents: completion wake failed: #{e.message}"`,
manager.rb :1093 — manager.rb itself byte-untouched, proven by the
stays-intact gate). `send_next_turn` still queues the ask BEFORE the wake
attempt; `return unless @kernel` is byte-untouched; NOTHING else in the
file moves.

### Hunk 4 — NEW lib/tart/subagents/wake_bridge.rb (W1 — the seam, frozen shape)

Byte-exact per the contract's W1 block (de-indented; mechanical
byte-comparison true). Full content:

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

`KernelBridge` itself is pre-existing (lib/tart/subagents.rb) — the seam
composes it; no duplication, no other change.

### Hunk 5 — NEW test/subagents_wake_wiring_test.rb (W-pins 1–6)

EXACTLY the 6 named pins, hermetic, self-contained helpers (ScriptedSession
+ MockLLMServer + TestChat; the intercom fake_run/stage_request/
wait_terminal idioms; the box Thread.new-grep idiom; ZERO native events
pushed in W3/W4). 339 lines. No 7th pin; nothing deleted or renamed
anywhere (0 → the full suite confirms: 1535 base + 6 = 1541).

## SEMANTICS AS SHIPPED — the zero-keypress wiring trace, end to end

Completion notify (W3):

1. `Subagents::Manager.new(…, kernel: Subagents.wake_bridge(session),
   agent: -> { parent })` — the REAL ferry (a `KernelBridge` whose
   `#async(&block)` calls `session.push_event(block)`; the ScriptedSession
   double's `push_event` is the same seam `TUI::Session#push_event` is at
   bin/tart time) — `spawn_run(agent: "worker", …, async: true)` boots a
   REAL `bin/tart -p` child (status.json running + live pid).
2. The child completes; the Manager's watcher thread (`watch_loop`) observes
   the exit and calls `settle_run` → `notify_completion` (owned && async):
   `hooks.send_next_turn(custom_type: "subagent-notify", …)` QUEUES the
   notify, then `kick_wake` → `@kernel.async { loop_for_wake&.wake }`.
3. The bridge pushes that block onto the session's synthetic queue
   (`KernelBridge#async` → `session.push_event(block)` — the fix's exact
   hop; at base this line raised NoMethodError on the never-existed
   `TUI.push_event` class method and died in kick_wake's rescue).
4. The REAL `Core::Loop` (event-only mode on a background thread) drains
   the synthetic channel each frame (`frame_loop` →
   `session.drain_synthetic { |event| process(event, :synthetic) }`).
5. `process(event, :synthetic)` dispatches to the rail — the frozen
   contract transcribed byte-shape from bin/tart :576-583:
   `if event.is_a?(Proc) && source == :synthetic then kernel.async(&event)`.
6. On the reactor, the block runs `parent.wake` — the REAL
   `Agent::Loop#wake`: `pending_next_turn` (the notify) drains as the
   turn's opening messages (`drain_next_turn_messages` — user-role wire
   text), and the run POSTs to the mock server.
7. The mock captures that NEW request: a user-role message carrying
   "Background task completed: **worker**" + the child's output preview.
   ZERO keypress: `session.events` (the NATIVE queue) stays empty and the
   rail's else arm never fired — both asserted.

Supervisor ask (W4): a staged request file (`<run>/control/
supervisor-requests/<id>.json`) → the REAL SupervisorChannel's 0.25s scan →
`surface(request)`: `hooks.send_next_turn(REQUEST_CUSTOM_TYPE, …)` queues
the ask, then `@kernel.async { loop_for_wake&.wake }` → steps 3–7 with the
ask content ("Subagent needs a supervisor decision." + the
`reply_to` hint + the live-guidance tail) reaching the wire as user-role
text; the ask stays registered in `channel.pending` for the reply path.
Zero native events, else arm empty.

## THE PINS (name, property, why deterministic)

File: `test/subagents_wake_wiring_test.rb` — 6 runs, 144 assertions, 0F/0E
(green 3 consecutive runs; measured ~2.0 s).

| # | Pin | Property | Why deterministic |
|---|-----|----------|-------------------|
| W1 | `test_the_wake_ferry_lands_blocks_in_the_session_synthetic_queue` | `Subagents.wake_bridge(session)` returns the real `KernelBridge`; one `bridge.async { }` kick lands EXACTLY the kicked Proc (identity, `assert_same`) in the session's synthetic queue | No threads, no timing: the queue is a mutexed Queue, the drain is synchronous; `assert_same` proves verbatim carriage, no injected push |
| W2 | `test_bin_tart_wires_the_session_ferry_not_the_missing_class_method` | bin/tart matches `/Subagents\.wake_bridge\(session\)/` and, tree-wide (bin/tart + every lib/**/*.rb), no file contains `TUI.push_event` | Pure file reads (the box test's Thread.new-grep idiom) — no runtime behavior involved |
| W3 | `test_a_completion_notify_opens_a_parent_turn_with_zero_keypress` | Real owned async child → watcher settle → notify queued → kick_wake → REAL ferry → session synthetic queue → real `Core::Loop` drain → frozen rail arm → reactor `parent.wake` → NEW mock-server request whose user-role message carries `Background task completed: **worker**` + the child's output preview; native queue empty; rail else-arm empty | Causally ordered: the child's request strictly precedes the notify (the notify derives from the child's settle), so the blind script shift is safe; every await is a bounded deadline poll (5–40 s) on observable facts (terminal state, captured request); wake must be causally AFTER the drain, so the drained-queue assertion cannot race |
| W4 | `test_a_supervisor_ask_opens_a_parent_turn_with_zero_keypress` | The same rail, driven by a STAGED supervisor request file through the real channel scan → surface; the wake turn carries the ask as user-role wire text (heading + `reply_to` hint + live-guidance tail, the intercom round-trip shape); the ask stays registered; zero native events | The channel poll (0.25 s) surfaces the staged file within bounded polls; the single scripted response serves the single causal request; all waits deadline-bounded on observables |
| W5 | `test_surface_warns_on_wake_failure_and_keeps_the_ask` | The rescue warns exactly `subagents: supervisor wake failed: boom` (assert_output(nil, /…/) on stderr) and the ask — queued BEFORE the wake attempt — is on `pending_next_turn` afterwards (custom_type, display true, content) | Synchronous `channel.send(:surface, request)` with the sanctioned raising-kernel double: no threads, no timing; the warn and the queue state are both observed after the call returns |
| W6 | `test_print_mode_nil_kernel_never_wakes_and_never_warns` | channel + manager with `kernel: nil` (print mode): surface/kick paths raise nothing, NOTHING on either stream (capture_io exact-empty), and the ask AND notify both ride `pending_next_turn` only | The notify is queued atomically with the terminal flip (the settle-mutex invariant), so after `wait_terminal` the queue provably holds it; the channel's ask surfaces within bounded polls; nothing in the nil-kernel arms can write to $stdout/$stderr by construction |

## GATE EVIDENCE — the lane's own run of every gate in the battery

All 8 gates run verbatim at the lane worktree (`wt`, branch
`lane/I94-issue-fixes-wake-wiring`), `/bin/sh`, no `set -e`, foreground,
NEVER nohup. Raw transcripts in scratch/gate-*.txt.

| Gate | Arm | Measured one-liner |
|------|-----|--------------------|
| suite | deliverable (both conditions: edit pin absent, wake seam present → want 1535+6=1541) | `1541 runs, 10542 assertions, 0 failures, 0 errors, 5 skips` → SUITE_OK (a second standalone run measured 10547 assertions — inside the declared dynamic-counter band; the gate pins runs+F/E/S only) |
| scope | lane branch | `SCOPE_OK branch=lane/I94-issue-fixes-wake-wiring` — every porcelain path inside the wake allowlist |
| stays-intact | wake present, edit absent | `STAYS_INTACT_OK edit=no wake=yes` — shared frozen paths zero-diff vs `cd13c83`; rail region sha `69fc1a57…` exact; wake-side diff confined to the 4 named files; wake-touched-edit-files check clean |
| edit-integrity-live | absent-disjoint | `EDIT_INTEGRITY_LIVE_OK arm=edit-absent-disjoint` — lib/tart/tools + test/fixtures byte-identical to base |
| edit-pins | absent-disjoint | `EDIT_PINS_OK arm=edit-absent-disjoint` |
| edit-regression | absent-disjoint | `EDIT_REGRESSION_OK arm=edit-absent-disjoint` |
| wake-wiring-live | deliverable | seam grep OK; `TUI.push_event` sweep 0 hits; rail sha `69fc1a57…` exact; frozen warn string present; pins `6 runs, 144 assertions, 0 failures, 0 errors, 0 skips` → `WAKE_WIRING_LIVE_OK arm=wake-deliverable` |
| wake-regression | deliverable | `test/subagents_intercom_test.rb` → `28 runs, 269 assertions, 0 failures, 0 errors, 0 skips`; `test/subagent_box_test.rb` → `30 runs, 128 assertions, 0 failures, 0 errors, 0 skips` → `WAKE_REGRESSION_OK arm=wake-deliverable` |

RED-at-base evidence (hand-run at this tree BEFORE the source hunks,
uncommitted-tree state = base bytes for bin/tart + lib):
`bundle exec ruby -Itest test/subagents_wake_wiring_test.rb` →
`6 runs, 14 assertions, 2 failures, 3 errors, 0 skips` — W1/W3/W4 error
(`NoMethodError: undefined method 'wake_bridge' for module Tart::Subagents`),
W2 fails (no seam match; the minitest dump shows bin/tart still carrying
`TUI.push_event`), W5 fails (stderr empty — the bare rescue), W6 passes
(the nil arms were never broken — by design). Transcript:
scratch/base-red-wiring-pins.txt. Defect-class evidence at base (contract
preamble): `Tart::TUI.respond_to?(:push_event)` → false — re-measured in
scratch/wiring-evidence.txt beside `Tart::Subagents.respond_to?(:wake_bridge)`
→ true post-fix.

## ARTIFACT INDEX (scratch, one line each)

- `scratch/base-red-wiring-pins.txt` — the 6 pins run at the UNPATCHED tree: 6 runs, 2F/3E/0S with the per-pin failure bodies (W2's dump shows base bin/tart carrying `TUI.push_event`).
- `scratch/gate-suite.txt` — gate `suite` transcript: 1541 runs, 0F/0E/5S, SUITE_OK.
- `scratch/gate-scope.txt` — gate `scope` transcript: SCOPE_OK branch=lane/I94-issue-fixes-wake-wiring.
- `scratch/gate-stays-intact.txt` — gate `stays-intact` transcript: STAYS_INTACT_OK edit=no wake=yes.
- `scratch/gate-wake-wiring-live.txt` — gate `wake-wiring-live` transcript (all 5 deliverable legs): WAKE_WIRING_LIVE_OK arm=wake-deliverable.
- `scratch/gate-wake-regression.txt` — gate `wake-regression` transcript (intercom 28/269, box 30/128): WAKE_REGRESSION_OK arm=wake-deliverable.
- `scratch/gate-edit-integrity-live.txt` — absent-disjoint arm transcript: EDIT_INTEGRITY_LIVE_OK arm=edit-absent-disjoint.
- `scratch/gate-edit-pins.txt` — absent-disjoint arm transcript: EDIT_PINS_OK arm=edit-absent-disjoint.
- `scratch/gate-edit-regression.txt` — absent-disjoint arm transcript: EDIT_REGRESSION_OK arm=edit-absent-disjoint.
- `scratch/pins-and-regressions.txt` — 3 consecutive green pin runs (6/144 each) + the two regression batteries.
- `scratch/wiring-evidence.txt` — respond_to? defect evidence (false → the new seam true), the 0-hit `TUI.push_event` sweep, the rail region sha, the final git status snapshot.
- `scratch/run-gates.sh` — the battery runner (verbatim gate bodies, /bin/sh, no set -e, foreground).
- `scratch/gate-suite.sh` — the suite gate leg verbatim.

## Changed repo paths (the lane touch set — exactly these)

- `bin/tart` (modified, 1 line)
- `lib/tart/subagents.rb` (modified, 1 added line)
- `lib/tart/subagents/supervisor.rb` (modified, 2 lines in one hunk)
- `lib/tart/subagents/wake_bridge.rb` (NEW)
- `test/subagents_wake_wiring_test.rb` (NEW)

Nothing committed, staged, or pushed — the work sits uncommitted at the
lane tree per the no-commit protocol.

## Verdict

- **Disagreement rulings** — every PHASE 0 declaration, ruled:

  *Lane edit-integrity* (STATUS COMPLETE; "no blocking disagreements" + 4 observations):
  - **Obs-1 ACCEPT** — "every multi-change shape is broken, not just i15" amplifies the Grounds' diagnosis without contradicting it; the corrupt-patch probe (` line6@@ -8,5 +8,5 @@`) is in scratch evidence. E3's cure scope covers it; no contract change.
  - **Obs-2 ACCEPT** — the old recipe's adjacent-merge mispaired lines, so new hunk bodies necessarily differ exactly where old bytes round-tripped WRONG; E3 explicitly reserves grouper internals to the builder ("the AC's git-apply round-trips are the contract"), and the envelope FORM is preserved. No golden or session fixture pins patch bytes (verified: goldens pin `generate_diff_string` + error strings only).
  - **Obs-3 ACCEPT** — environment note (system diff-lcs 2.0.0 under bare ruby); all runs under `bundle exec` per the frozen TERM command; no deviation taken.
  - **Obs-4 ACCEPT** — trailing `\n` per hunk is a measured git-2.56.0 apply requirement inside the builder-owned emitter; the frozen round-trip legs pass byte-exact. Consistent with the spec's exclusion of `\ No newline` machinery (frozen on trailing-newline content only).

  *Lane wake-wiring* (STATUS COMPLETE_WITH_CONCERNS; 5 declarations):
  - **Decl-1 ACCEPT** — the frozen pin's "the reaper's notify fires" is unsatisfiable as written: the reaper legs converge adopted runs DISK-ONLY (manager.rb:729-731 "the adopter never speaks"), `notify_completion` fires only in `settle_run` under owned+async (manager.rb:717). The shipped REAL owned-async settle path (real `bin/tart -p` child → watcher settle → notify → kick_wake) meets the pin's declared property — a NEW request carrying `subagent-notify` content, ZERO native events — with strictly MORE reality than box-staging would give, crossing no sanctioned-double boundary. The staging phrase's facts (status.json running + live pid + result.json) are literally present.
  - **Decl-2 ACCEPT** — W5's synchronous `channel.send(:surface, request)`: the spec itself declares the rescue the unit under test; a poll-thread race would be the cured I88 flake class; house precedent exists (`chat.send(:subagent_box_rows)`); the real scan→surface thread path is proven by W4.
  - **Decl-3 ACCEPT** — the harness rail transcribes the frozen Proc+:synthetic arm byte-shape and records the else arm (doubles as the zero-native-events proof); the REAL rail region in bin/tart is byte-frozen and sha-pinned (`69fc1a57…`, verified cold by the gate). Matches the intercom/box harness idiom.
  - **Decl-4 ACCEPT** — W1's 2-space markdown indent vs shipped file: mechanical byte-comparison re-run by this judge, TRUE.
  - **Decl-5 ACCEPT** — no other disagreements found; verified against the diff.

  *Grounds open questions (pre-declared, ruled):*
  - **Q1 RATIFY** — the `ArgumentError` carve-out stays CLASS-based: all five pi golden error cases and every deliberate tool-contract raise are ArgumentError (byte-exact preserved, gate-proven); internal invariant ArgumentErrors staying bare is the accepted cost of a bright line, documented here.
  - **Q2 RATIFY** — gate arm semantics as declared: an absent-arm GREEN is a disjointness PASS only; AC1–AC4 judged at the edit-integrity tree, AC5–AC6 at wake-wiring, AC7 at both. Judged exactly so below.
  - **Q3 ACKNOWLEDGE** — rehearsal tree at base, 8G/0R expected, declared-RED hand-run; this judge inspected the raw RED evidence (wake: 6 runs 2F/3E at unpatched tree incl. the bare-rescue empty stderr; edit: INVARIANT_BROKEN + corrupt-patch shapes) — the falsifiability record is genuine.
  - **Q4 ACCEPT** — metadata crash carries NO details; the pre-I57 header-only render is the supported shape (render/edit_block.rb:89 tolerates nil). No placeholder invented.
  - **Q5 ACCEPT** — git-apply shell-outs declared; git present on dev + CI; the suite already shells to rg/fd/git elsewhere.

- **Acceptance Criteria integrity** — `architect verify issue-fixes`: 8/8 PASS both lanes (frozen sections untouched, no builder commits, scratch reports present, in-bounds); `git diff b08ed78 HEAD -- <iteration file>` EMPTY. All 16 gate legs re-run COLD by this judge (8 per lane worktree): 16/16 PASS, suite 1541 runs / 0F / 0E / 5S at each lane tree.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | edit-integrity-live deliverable arm cold: `REPRO_SUCCESS`, exact success string, all 4 edits, `git apply --check`-clean + byte-exact round-trip; pin 1 green; guard-before-write verified in the diff | §7 tools functional | PASS |
| AC2 | gate leg 1 cold: `INVARIANT_HOLDS`, `details=nil`, exact warn line; CancelledError propagates unwritten (pin 5) | §7 | PASS |
| AC3 | `require "diff/lcs/hunk"` gone, `build_hunks` rides `line_diff_parts`; envelope preserved; 4 round-trip shapes byte-exact; `generate_diff_string`/goldens byte-untouched (edit-regression 10/89, 7/25, 13/29 all 0F/0E) | §7 | PASS |
| AC4 | safe_execute matches E5 frozen shape byte-verbatim; pin 6 green both arms; CancelledError re-raise untouched | §7 | PASS |
| AC5 | seam wired, `TUI.push_event` 0 hits tree-wide, rail sha `69fc1a57…` exact, Poller/core/manager/hooks/loop byte-untouched (stays-intact); W3/W4 real-object pins green cold (6 runs/144 assertions); intercom 28/269 + box 30/128 green | §7 | PASS |
| AC6 | W5 green: exact warn string + ask survives; W6 green: nil-kernel silent, both riders on `pending_next_turn` only | §7 | PASS |
| AC7 | 1541/0F/0E/5S cold at EACH lane tree; scope clean both (porcelain = exactly the lane touch sets); stays-intact both arms; fixture shas exact | §7 | PASS |

- **Iteration** — **CONTINUE**. Both cures are real, minimal, and contract-faithful: the edit tool's reported result is now structurally independent of metadata generation (guard-before-write, warn, degrade-to-nil details), the crashing Hunk recipe is gone in favor of one proven engine with git-apply-clean round-trips, the wake ferry is a tested seam over the in-scope session with the rail byte-frozen — diff vs the frozen E/W-Laws faithful, 16/16 gate legs green cold, zero protocol violations (no commits, no staging, disjoint touch sets). Integrate both lanes → `project/issue-fixes`; owner lands/files the PR (`fixes #14`/`fixes #15`) and queues 0.2.1.
