# Spec digest — I108 resize-sweep-scheduling FROZEN (2026-11-22T18:12Z)

Facts for the judge / the driver / the next spec. No narrative. (Plan
`notes/plan-20261122T175051Z-resize-sweep-scheduling.md` ENTRY 1 — the
owner-directed fast-follow to I105 that jumps the standing queue's ENTRY 11;
the previous digest is
`notes/spec-digest-20261122T135141Z-resize-reweave.md`, whose conventions are
ALL carried forward binding.)

## The frozen iteration

- Iteration `resize-sweep-scheduling` (ordinal 108), arch file
  `architecture/I108-resize-sweep-scheduling.md`. Freeze SHA (space.yaml):
  **`4c17f102ac38359bcff423c9e8599d91124c40cd`** (= the prompt-record commit;
  the freeze recorded it via `22dad04`). ONE lane `core`, repo tart.
- Operative rehearsal stamp (the declared vector, produced from the frozen
  bytes): **`build/rehearse/I108-resize-sweep-scheduling-20261122T111110.687432.md`**
  = **5 GREEN / 4 RED** — RED exactly on the four declared-new gates
  (`sweep-units`, `burst-collapse`, `window-first`, `staged-identity`);
  GREEN on `suite-par`, `s19-rig`, `wire-golden`, `parity-sweep`, `scope`.
  The "not analyzed — …: unsupported flag(s): v" lines in the stamp are the
  runner's STATIC grep-usage analyzer choking on piped greps — advisory
  noise, NOT gate results (every gate's own stdout/stderr in the stamp is
  clean and exact).
- Base: repos/tart @ **`0d93c61`** (`project/test-infra-trilogy` trunk =
  PR #28 + the I105 integration `a6a21d44` + the CI assert-wrap commit).
  Porcelain at spec time: `t104cache/` + `t105cache/` only (both ^t[0-9]
  exempt). Integration goes `--into project/test-infra-trilogy`. NO PUSH.
  Whether I108 folds into PR #29 or follows it is the OWNER's landing call.
- Sections recorded via `architect section` (ZERO direct arch-file edits);
  every recorded section byte-verified against its scratch (blank-framing
  only — the CLI's own framing). Prompt recorded pre-freeze via
  `prompt --append --lane core`.

## The deliverable's shape (one paragraph, the frozen contract)

`handle_resize` becomes O(1)-in-scrollback (latch → art re-pick → drain →
MARK pending → request draw; the `rebuild_scrollback` call at chat.rb:624
dies); the sweep runs at the FRAME boundary (`render_frame`, post-flush,
pre-`build_widget`): the FIRST slice covers the contiguous stale range
intersecting the viewport window (inside the latch — the I56 law survives),
continuation slices ascend from the front budget-bounded (an Integer
registration-count budget on an injectable `sweep_slice_budget` seam — NEVER
wall-clock), at most one slice per frame, each frame leaving work pending
requests its own successor draw (self-pumping, event-driven). Registrations
gain `stale:` (new ones register CLEAN); `sweep_slice`/`mark_sweep_pending`/
`sweep_pending?` are the new Transcript seam (Chat delegates the predicate);
`rebuild_scrollback` REMAINS the synchronous one-shot comparator (the I105
pins 1-4/6 drive it unedited). 10 new pins + 1 superseded (pin 5) + the S4
in-place mechanics re-derivation of chat pin 7 (name kept, count-neutral).
Membership 1664 → 1673 (gate self-derives `want = 1664 + new − (1 − sup)`).

## Frozen-letter supersessions recorded (Grounds §3 — the judge confirms)

- S1: I105's "one sweep per winch, never per frame; builders run only at
  push, drain-materialize, toggle, and winch" → "at most one bounded sweep
  slice per frame; builders run at push, drain-materialize, toggle, winch,
  and sweep continuation; every registration eventually re-wraps".
- S2: I105 Spec §d's handle_resize letter (drain + sweep in the handler) →
  the deferred form above.
- S3: pin 5 `test_rebuilds_once_per_winch_never_per_frame`
  (transcript_test.rb:617, LIVE at base — verified 3 runs/12 assertions)
  RETIRED (name pins S1's old letter); superseded by chat pin 8.
- S4: chat pin 7 `test_sigwinch_reweaves_the_whole_transcript_content` keeps
  name + end-state property; mechanics re-derived to drive completion (a
  single post-winch draw no longer presents the whole transcript — that IS
  the deliverable).
- SURVIVES: the I56 latch law (first slice runs inside the latch), the I105
  purity law (OQ-4 — no slice re-discovers), registry arithmetic,
  every-family builders, the motd hoist, art regime, viewport offset
  semantics.

## Verification commands actually used (exact, tested this session)

- Gate extraction (fixed ruby shape — the fence is a TOP-LEVEL YAML list,
  not under a `gates:` key): `ruby /tmp/t108u/extract.rb <arch-or-scratch>
  /tmp/t108u/gates` (scans the LAST ```gates fence, `YAML.safe_load`,
  `doc = doc["gates"] if doc.is_a?(Hash)`, writes `<id>.sh`), then `sh -n`
  each, then run each at repos/tart.
- The measurement prefix (every suite-bearing leg): `P=$(printf '%s' "$PATH"
  | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and `U=$(env |
  grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`, then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`. NEVER `-W0`.
- The name-filtered multi-file idiom (the F9 cure — VERIFIED at base: 0
  runs, exit 0, no loader abort): `bundle exec ruby -Ilib -Itest -e
  'ARGV.replace(["-n", "/sweep_slice|staged_sweep|winch_marks_all|mid_sweep|
  winch_burst|window_at_new_dims|completion_observable/"]);
  require_relative "test/render/transcript_test"; require_relative
  "test/chat_test"'`.
- Chat-harness standalone probes (headless): `Tart::TUI.run(headless: true,
  viewport: :fullscreen, width: 120, screen_height: 40)` + a nil-kernel
  double (`def kernel.animate(duration:) = nil; def kernel.request_draw =
  nil`) + `Tart::Render::Chat.new(session:, kernel:, footer_data: {cwd:},
  branch_reader: ->(_){nil}, motd: false, settings_root: tmpdir)`; agent
  events need a message Struct WITH a nil `tokens` member (footer's
  accumulate_usage: `tokens = message.respond_to?(:tokens) ?
  message.tokens : message`); frames = `session.draw(chat.renderer.call)`;
  resize = `chat.on_event(RatatuiRuby::Event::Resize.new(width:, height:))`;
  the transcript state via `chat.instance_variable_get(:@transcript_state)`;
  Chat-kwarg introspection for base-compat: `Chat.instance_method(:initialize)
  .parameters.any? { |_, n| n == :sweep_slice_budget }`.
- Rig legs: private-tmux prefix (`TMUX_TMPDIR=$(mktemp -d /tmp/t108tm.XXXXXX)`
  + `tmux -S "$TM/default" kill-server` after) + SHORT `--out` names.
- CLI sequence (exact): `architect new resize-sweep-scheduling` → 4 ×
  `architect section … --from <scratch> -m "…"` (grounds, specification,
  acceptance-criteria, then `prompt --append --lane core --from
  build/I108-resize-sweep-scheduling-core/prompt.md`) → `architect rehearse
  resize-sweep-scheduling --color never` → `architect freeze
  resize-sweep-scheduling`. Run as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT.

## Repo seams this iteration touches or discovered

- Touching (the lane's 4 paths): `lib/tart/render/{chat,transcript}.rb`,
  `test/render/transcript_test.rb`, `test/chat_test.rb`.
- Frozen-neighbor table = the scope gate's 15 rows: the I105 13 (all held at
  base — editor `f30c3bd1…`, user_bash `3feb223d…`, tui `413fb115…`) PLUS
  `lib/tart/core/loop.rb` `a52d4812…` + `lib/tart/core/poller.rb`
  `c869f8b7…` (NEW this iteration — the frame machinery the sweep sits ON;
  a change there is drift = PHASE 0).
- Discovered — the stray `end` (I105 F1) MOVED: now transcript_test.rb:763
  (the doubled `end` before the I47 comment); the 5 dead defs at
  :767/:791/:802/:830/:857; pin 5 :617 is LIVE (before the stray end). The
  driver-owned ledger (repair + resurrect-vs-delete + re-baseline) is
  unchanged and this lane may NOT act on it (the suite-par `sup`/base-literal
  arithmetic depends on it).
- Discovered — the headless Chat harness's post-latch chrome staleness:
  after the I56 latch clears, `session.viewport_area` stays at the boot
  width (no real autoresize) — editor borders + footer re-render at the
  STALE width on later frames. The window-first gate's completion check
  scopes to TRANSCRIPT rows only (`buffer[0, size-6]`); chrome rows are the
  first-frame (latched) assertion's business. Do not "fix" this — it is the
  harness artifact of I56's one-frame latch design.
- Carried — the wire BODY literal `25b2d9e9…c1ced` is the canonical-cwd
  (repos/tart) measurement (I105 F9 ruling); the gate body runs there.
- Carried — `parse_lanes` reads only the Specification body: the lanes fence
  lives under `## Lane plan` INSIDE the Specification (verified present at
  arch line ~240 pre-freeze).

## House conventions the next spec must honor (deltas only; the I105 digest list carries)

- **64-char shas: the cold re-run IS the copy path.** TWO hand-typed literals
  in this session's gate drafts (a markdown.rb sha, the session-golden
  `context:` digest) were caught by the cold gate re-run and cured by
  PROGRAMMATIC patching (whole-line replacement from the verified source — a
  `re.sub(r'context: "…"', …)` over-match bug fixed by replacing the WHOLE
  want line verbatim). Never retype; never regex-patch near-miss keys.
- The declared-RED smoke-execution law is now AUTHORED-IN: sweep-units uses
  the executable `-e` form from the start (the PR-#29 follow-up carried
  HERE, discharged); a guarded probe (respond_to?/method_defined? check +
  clean FAIL line) is the accepted declared-RED shape for API-absent gates.
- New-gate probes must be satisfiable-as-written at the DELIVERED tree:
  the window-first probe's whole-buffer over-80 check was scoped to
  transcript rows after the cold base run showed 3 legitimately-over chrome
  rows (the headless artifact above) — unsatisfiable-as-written is the
  I45/F9 defect class; the cold run at base is the instrument that catches
  it BEFORE freeze.
- Suite-par cache idiom rides the absent arm only (T108_CACHE / t108cache);
  the rehearsal read a CACHE_HIT from the pre-verified cold run — expected,
  per-tree keyed.
- `architect freeze` records the CURRENT HEAD as freeze_sha (no freeze
  commit of its own) — record prompt BEFORE freeze if the prompt commit
  should be the frozen tip (this session: prompt commit 4c17f10 = the
  freeze SHA; the sha-recording commit follows).
- Rehearsal stamps' "not analyzed" grep-analyzer lines are advisory noise;
  the Summary vector is the operative record.

## Decisions taken (one-line reasons)

- D1 sweep seat = `render_frame` post-flush pre-`build_widget` (flush already
  lives there; build_widget composes from the just-sliced buffer).
- D2 the first slice runs INSIDE the I56 latch (Grounds §3 c — the latched
  dims drive the first composed frame).
- D3 self-pumping continuation draws (quiescent screens must finish the
  sweep without the spinner; no timers allowed).
- D4 `rebuild_scrollback` kept as the synchronous one-shot comparator (the
  I105 pins 1-4/6 stay green UNEDITED; the byte-identity property needs a
  one-shot oracle).
- D5 budget = Integer registration-count, injectable, default
  declared-with-measurement never frozen (the SEAM is the contract; the
  number is a tuning knob).
- D6 pin 5 retired (S3) rather than edited (its NAME pins the superseded
  law; renaming = retiring + a new name — count-net −1+1 declared in AC6).
- D7 loop.rb + poller.rb added to the frozen-neighbor table (the schedule
  sits ON the frame loop; drift there must surface, not ride).
- D8 no new rig scenario (deterministic unit/probe coverage; s19 + the
  5-scenario sweep are the net — the I105 §6 gate-economy cut).
- D9 the stray-end/dead-def ledger stays driver-owned (membership arithmetic
  dependency; declared out-of-lane in the prompt hazards).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify S1–S4 (the schedule law, the deferred handler, pin
   5's retirement, pin 7's mechanics re-derivation).
2. OQ-2: ratify the frame-boundary seat + the self-pumping continuation.
3. OQ-3: ratify the window-first local-consistency posture (prefix untouched
   until continuation; mid-sweep totals coherent by construction).
4. OQ-4: ratify the budget seam (counter, injectable, never wall-clock;
   default declared not frozen).
5. OQ-5: ratify the two NEW frozen neighbors (loop.rb, poller.rb).
6. Watch: the delivered default budget's measured rationale (report §g) —
   the judge checks the measurement, not the number.
7. Watch: PR #29's fold-vs-follow is the owner's; the loop does not push.
8. Watch: suite-par want at the lane seat = 1673 EXACTLY (any other number
   is drift — F1-class arithmetic, itemize-and-defend).

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled at **`/tmp/t108u/prompt-core.md`** (318
  lines; header/hazards/touch-set composed fresh + the frozen Specification
  scratch `/tmp/t108u/SPEC-body.md` embedded verbatim with headings
  downshifted one level + the report-path footer; assembled by script,
  never by hand), copied byte-identical (sha `f28c01b6c1b5ed8812d8cfe11135
  4673af2c5030068bdd408c522b4390ca4e3`, verified by shasum at both seats) to
  the dispatch path **`build/I108-resize-sweep-scheduling-core/prompt.md`**,
  recorded via `architect section … prompt --append --lane core --from`
  (commit `4c17f10`). The recorded `### core` subsection re-extracted from
  the arch file and diffed against the scratch: IDENTICAL (blank-framing
  only).
- Section scratch sources: `/tmp/t108u/grounds.md`,
  `/tmp/t108u/SPEC-body.md` (Specification + Lane plan + the ```lanes
  fence), `/tmp/t108u/AC-body.md` (prose ACs + the 9-gate ```gates fence).
  Gate scratch under `/tmp/t108u/gates-ac/*.sh` (the cold-verified bodies —
  byte-source of the recorded fence). The arch file at freeze `4c17f102` is
  authoritative.
- Post-landing: the driver provisions (`architect provision
  resize-sweep-scheduling`) + dispatches lane `core` (effort HIGH; routing
  `zai/glm-5.3-flash` builder per architect.yaml standing); next spec per
  the amended queue order: ENTRY 11 (ratatui-event-fd-seam).
