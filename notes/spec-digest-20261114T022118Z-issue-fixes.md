# Spec digest — I94 issue-fixes (2026-11-14T02:21Z)

Facts for the next spec / the judge / the driver. No narrative.

## The frozen iteration

- Iteration: `issue-fixes` (ordinal 94), arch file
  `architecture/I94-issue-fixes.md`, freeze SHA
  **`b08ed78e43ad84b95fdc0e0eabf1ce941442559e`** (the last
  contract-touching commit; freeze-record commit `b391c6f` "I94:
  record freeze sha", working tree clean after).
- Plan: `notes/plan-20261114T012359Z-tart-issue-fixes.md`, ENTRY 1 of
  1 — the ONLY entry. TWO lanes, repo **tart**, DISJOINT touch sets:
  - `edit-integrity`: `lib/tart/tools/edit.rb`,
    `lib/tart/tools/support/edit_diff.rb`,
    `lib/tart/tools/safe_execute.rb`, NEW `test/edit_integrity_test.rb`,
    NEW `test/fixtures/edit_i15_repro_{orig.md,edits.json}`,
    `build/I94-issue-fixes-edit-integrity/{scratch/**,report.md}`.
  - `wake-wiring`: `bin/tart`, `lib/tart/subagents.rb` (ONE require
    line), `lib/tart/subagents/supervisor.rb`, NEW
    `lib/tart/subagents/wake_bridge.rb`, NEW
    `test/subagents_wake_wiring_test.rb`,
    `build/I94-issue-fixes-wake-wiring/{scratch/**,report.md}`.
- Base (OWNER RE-RULED mid-spec 2026-11-14 — PR #16 landed
  `project/pi-port` → main while the spec was being written; the
  plan's `a8fd712` parenthetical was main-at-plan-time):
  **`cd13c83ad43ac7805e763b6835ddef4e2350f298`** = `origin/main`.
  Driver: `architect provision issue-fixes --base origin/main` (the
  default `project/<slug>` path would refuse/be wrong — pi-port is
  merged and stale-local; never cut lanes from it). Integration:
  `architect integrate --into project/issue-fixes`; both lane records'
  `integration_branch` read `project/issue-fixes` (I86/I92
  normalization precedent — driver verifies). NO pushes; owner lands,
  files the PR (`fixes #14` / `fixes #15`), queues 0.2.1.
- space.yaml: verdict pending; rehearsal stamp
  `2026-11-13T19:16:22-07:00` (local), gates_digest
  `c363e9f16032ebce9e5c340a1cc4137c5faea06555a4ba6a2a895b7173982f24`.
- The a8fd712→cd13c83 diff is EXACTLY the I90 belt
  (`lib/tart/render/chat.rb` +155,
  `test/interrupt_delivery_belt_test.rb` +354) — every file in either
  lane's touch set is byte-identical across the re-base; both defects
  re-verified LIVE at cd13c83 this session.

## The rehearsal vector (the fresh stamp)

Rehearsal `build/rehearse/I94-issue-fixes-20261113T191622.253371.md`:
**8 GREEN / 0 RED** — exactly the frozen preamble (the checkout sits
AT the base post-PR-#16; every deliverable gate GREENs on its
absent-disjoint arm; `suite` GREEN at 1535 runs). The
declared-RED-at-base evidence is NOT in the vector by design — it was
hand-run at cd13c83 this session: verbatim repro prints
`BUG: reported failure, but the file was already written`;
injected-crash harness prints `result={error: "injected metadata
crash"}` / `mutated=true` / `INVARIANT_BROKEN`; leg-2 driver prints
`REPRO_ERROR_RESULT` beside `all_edits_applied=true`;
`Tart::TUI.respond_to?(:push_event)` → false;
`grep -c "TUI.push_event" bin/tart` → 1; wake gate seam grep FAILs
`bin/tart does not wire the seam`. Static-analyzer notes (grep
pipelines/mktemp) are the known informational limits (I91–I93
precedent).

## Spec-time measurements (this session, 2026-11-14, at cd13c83)

- Suite cold at the gate command: **1535 runs / 0F / 0E / 5S**, wall
  **~214 s**, ec=0 (twice: rehearsal + standalone at
  `tmp/t94-spec/base-wt2`, kept registered for the judge).
  Assertions drift **10400–10401** across runs (standing
  dynamic-counter band, I84/I87) — gates pin runs + F/E/S ONLY.
- Patched literals frozen by construction: lane **1541** (1535 + the
  lane's exactly-6 named pins), integrated **1547**.
- Focused standalone at base: golden_parity 10/89 (~0.4 s),
  edit_details 7/25 (~0.4 s), edit_fold 13/29 (~0.4 s),
  subagents_intercom 28/269 (~10 s), subagent_box 30/128 (~33 s).
- on_event rail region sha256 (`sed -n '/# I48: the subagents
  completion wake arrives as a synthetic Proc/,/^        end$/p'
  bin/tart | shasum -a 256`):
  **`69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`**.
- Fixture shas (stays-intact pins): orig
  `2bb6f07a8c4837721799f1910b8fcbc06471a69728238f39097f9c3cec256b9a`;
  edits `c3691f4bffa2516e77641f45b7da568243517a97e7d34bb547f6bdefa35f9b26`.
  Source (read-only): `/Users/eric/architect/spaces/20261110-knowledge-builder/tmp/bugreports/{ARCHITECT.orig.md,replay-edits.json}`.
- `git apply` (no -p flag) accepts the frozen `--- name`/`+++ name`
  plain-envelope patch and round-trips byte-exact (probed in mktemp).
- Gate runner: DEFAULT_GATE_TIMEOUT 900 s; gates run per-lane at the
  lane worktree (judge remap `cwd: repos/tart` → lane worktree).

## The frozen decisions (one-line reasons)

- **D1 one diff recipe** — unified-patch hunks derive from the proven
  `line_diff_parts` (sdiff) engine; the `Diff::LCS.diff`+`Hunk`
  recipe and `require "diff/lcs/hunk"` are deleted; the GEM stays
  (sdiff). Plan's preferred direction; kills the crash class.
- **D2 metadata BEFORE binwrite, guarded** — CancelledError
  re-raises; other StandardErrors warn
  `edit: display metadata generation failed: #{e.class}: #{e.message}`
  and proceed; the success string is structurally independent of
  metadata (the plan's "reorder alone is not a fix" honored).
- **D3 degradation = NO details** (the pre-I57 header-only render is
  the supported shape) — no invented placeholder patch.
- **D4 safe_execute ArgumentError carve-out** — pi's five golden
  error cases + every deliberate tool-contract raise are
  ArgumentError (byte-exact, golden-pinned); other classes get
  `"#{e.class}: #{e.message} (at #{e.backtrace.first})"` (site
  omitted when nil). Checked: no test pins exact `[:error]` from a
  non-ArgumentError rescue path; assert_includes pins survive the
  prefix+suffix.
- **D5 seam = `Subagents.wake_bridge(session)`** in NEW
  `lib/tart/subagents/wake_bridge.rb` (shape frozen verbatim); one
  require line in subagents.rb; bin/tart :458 one-line swap; the
  :576-583 rail BYTE-FROZEN (sha-pinned) — plan's letter.
- **D6 surface rescue warns
  `subagents: supervisor wake failed: #{e.message}`** — kick_wake
  parity (manager.rb byte-frozen as the reference).
- **D7 content-conditional gate arms** — gates run per-lane-tree and
  lanes are disjoint; each lane gate GREENs its absent-disjoint arm
  at the sibling's tree. AC1–AC4 judged at edit-integrity, AC5–AC6 at
  wake-wiring, AC7 at both.
- **D8 fixtures copied into `test/fixtures/`** (sha-pinned) — gates
  never reach into the other space.
- **D9 6 pins per lane, named and frozen** — suite literals by
  construction.
- **Re-base to cd13c83 (owner ruling this session)** — PR #16 landed
  mid-spec; no carried flake classes remain (I87/I88 were already in
  a8fd712; the I90 belt is in cd13c83) — a TOCTOU-signature or
  chat-interrupt red is REAL.

## Verification commands actually used (exact, tested this session)

- House bar (cwd `repos/tart` or a detached worktree):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`.
- Standalone files: `TERM=xterm-256color COLORTERM=truecolor bundle
  exec ruby -Itest test/<file>.rb`.
- Repro:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib /Users/eric/architect/spaces/20261110-knowledge-builder/tmp/bugreports/edit-mutate-then-fail-repro.rb`.
- Sections: `architect section issue-fixes grounds|specification|
  acceptance-criteria --from tmp/t94-spec/<file> -m "…"`; prompts
  `architect section issue-fixes prompt [--append] --lane <lane>
  --from build/I94-issue-fixes/prompt-<lane>.md -m "…"`. NOTE:
  prompt replace = omit `--append` (replaces the WHOLE section —
  re-append the other lanes after); the CLI prepends `### <lane>`
  itself — scratch files must NOT carry their own `###` heading
  (this session produced a duplicated heading once; fixed).
- Rehearse/freeze: `architect rehearse issue-fixes --color never`
  (~5 min; runs the full suite), `architect freeze issue-fixes
  --color never` (exit 0 on the fresh stamp; no --skip-rehearse).

## House conventions the next spec must honor

- Carried verbatim (I88–I93 digests): /bin/sh no `set -e`; NEVER
  nohup; builders never commit/stage; itemize-and-defend; gates end
  in sentinel echo + stdout_match; mktemp-only gate scratch (`/tmp/
  t94*` this era); scope-gate untracked-scratch exemption `^t[0-9]`
  (the I82/I90 carry-in).
- New this spec: content-conditional gate arms for disjoint
  multi-lane iterations (deliverable-present legs vs
  absent-disjoint legs, sentinel carries `arm=`); the rehearsal-tree
  can sit AT the base (8G/0R) when the checkout tracks origin/main —
  declared-RED evidence then lives in hand-run base transcripts
  recorded in the preamble, not in the vector.
- The space checkout `repos/tart` may move mid-spec (the owner
  landed PR #16 under this session) — re-read `git rev-parse HEAD
  origin/main` before freezing literals; a base change is a
  supervisor decision (this session: ruled re-base).

## Lane + Builder Prompt provenance

- `edit-integrity`: scratch prompt assembled at
  **`build/I94-issue-fixes/prompt-edit-integrity.md`**; recorded into
  the arch file Builder Prompt section (final in freeze-record
  commit `b391c6f`); verified byte-verbatim in the arch file this
  session. The driver copies it to
  `build/I94-issue-fixes-edit-integrity/prompt.md` for dispatch.
- `wake-wiring`: same pattern at
  **`build/I94-issue-fixes/prompt-wake-wiring.md`** →
  `build/I94-issue-fixes-wake-wiring/prompt.md`.
- Section scratch sources: `tmp/t94-spec/{grounds,specification,
  acceptance}.md` (the arch file is authoritative).
- Base worktree kept for the judge: `tmp/t94-spec/base-wt2`
  (detached @ cd13c83, registered in repos/tart).

## Known unknowns / open items for the judge

1. The ArgumentError carve-out boundary (AC4) — class-based;
   internal-invariant ArgumentErrors stay bare. Ratify or rule
   narrower (Grounds OQ 1).
2. Gate arm semantics (AC preamble) — absent-arm GREEN at the
   sibling lane is a disjointness PASS, not a deliverable PASS
   (Grounds OQ 2).
3. Degradation shape = no details (D3) — a placeholder patch instead
   would be a ruling, not a lane change (Grounds OQ 4).
4. git-apply round-trip pins shell out to `git` (declared; present
   on dev + CI) (Grounds OQ 5).
5. The suite literal at a lane tree (1541) numerically equals the
   pi-port/base coincidence band only by construction — the gate
   computes want=1535+6·(pin files present), so an under-delivered
   pin set REDs; no false-GREEN path.
6. The wake-wiring W3/W4 pins are the intricate deliverable (real
   Core::Loop + real ferry + idle Agent::Loop vs MockLLMServer) —
   the intercom test's round-trip shape (subagents_intercom_test.rb
   :462-543) and the box test's staging idiom are the in-tree
   references; helpers must be self-contained in the new file (the
   I90 precedent — the reference files' helpers are class-private).
