# Spec digest — I105 resize-reweave UNPARKED (2026-11-22T13:51Z)

Facts for the judge / the driver / the next spec. No narrative. (KB-port
plan ENTRY 4, unparked at base `c50b32d` per the plan's execution order and
the I95 cold law; the previous digest is
`notes/spec-digest-20261122T035955Z-fiber-concurrency-migration.md`.)

## The frozen iteration (unpark history — every SHA)

- Iteration `resize-reweave` (ordinal 105), arch file
  `architecture/I105-resize-reweave.md`. Parked freeze was `82dc1d2`
(2026-11-21, base `438d70f`, never provisioned, no lanes).
- Unpark sequence this session (all CLI-owned; ZERO direct arch-file edits):
  1. Cold re-rehearsal of the PARKED freeze at `c50b32d` → stamp
     `build/rehearse/I105-resize-reweave-20261122T064213.051009.md` =
     **2 GREEN / 4 RED** (suite-par + scope flipped GREEN→RED; resize-units
     + s19-rig RED as declared) → the base moved gate bodies → amendment
     path triggered (the driver's unpark letter).
  2. AC amendment `e5c2abe` (66+/85−; `architect section …
     acceptance-criteria --force`) + re-freeze `bc27ff4`, certified by stamp
     `…20261122T064634.656285.md` = 4 GREEN / 2 RED.
  3. Prompt addendum `3321e5c` (55+/0−, `prompt --append --lane core`).
  4. Specification amendment `cb124fd` (18+/0−): the Lane plan fence
     inserted as the Specification tail — REQUIRED, provision read no lanes
     without it (see Conventions #1).
  5. Re-freeze `9bd7083`; recorded freeze_sha in space.yaml =
     **`cb124fd9d6781dee19af0df9d26323c7084711da`**; operative rehearsal
     stamp **`build/rehearse/I105-resize-reweave-20261122T065008.596660.md`**
     (4 GREEN / 2 RED — the declared vector: REDs are exactly resize-units
     + s19-rig, both declared-new deliverables). NOTE: commit 9bd7083's
     message mis-predicts the stamp filename (`070533` — written before the
     stamp existed); the stamp file above is the truth.
- **Base:** repos/tart @ **`c50b32d`** = `main` = `project/test-infra-trilogy`
  (fast-forwarded; PR #28 landed). Integration goes `--into
  project/test-infra-trilogy` — NOT the parked Grounds §0's
  `project/schema-seam-parity` (superseded as trunk; recorded in the prompt
  addendum). NO PUSH (owner lands).
- **Lane provisioned:** `build/I105-resize-reweave-core/wt` @ branch
  `lane/I105-resize-reweave-core` @ `c50b32d`, porcelain clean. space.yaml
  lane entry: base_sha `c50b32d…`, touch_set = the 10 paths. Observation for
  the driver: the lane record says `harness: pi` — the plan's letter says
  builders ride canonical `architect dispatch` from the tart harness; the
  harness field is dispatch-owned, left as recorded.

## What the unpark amendment changed (the whole frozen-region delta vs 82dc1d2)

- `suite-par` gate: PARALLEL-ONLY (owner law 2026-11-22 — serial retired
  everywhere; CI runs only `bundle exec rake test:par`, ci.yml:40; the
  Rakefile still HAS the serial `rake test` task, byte-stable per I84, but
  no spec freezes it anymore). Membership base literal **1654→1655** (I107
  landing's +1; the self-derivation `want = 1655 + new − (4 − sup)`; AC6
  prose 1655→**1662** delivered). The McpTest chunk-race retry belt
  RETIRED — the class is root-cured in base (test/mcp_test.rb:146-156 now
  `chunks_gate.await { chunks.join.include?("\n") }`; I107 D7 rode PR #28).
  Budget parallel ≤150 s kept (measured 35.5 s and 93.8 s cold at this base
  — machine CONTENDED; assertion counts vary, never pinned: 11944 observed).
  Cache idiom (T105_CACHE / t105cache) kept, absent arm only.
- `scope` gate: exactly 2 frozen-neighbor shas re-pinned (I107's closed set
  moved them; 11 of 13 rows held byte-exact): `user_bash.rb`
  `3feb223d81bb4cca8169a6a5f8d22744d6d8ea70da26681cf601598246528a38`,
  `tui.rb`
  `413fb1157b17e260984a96f81da71742ab4fa7d009f9052145ce1290f78cd3e5`.
  `editor.rb` sha `f30c3bd1…` UNCHANGED (the I56 seam holds across I107).
- `## Lane plan` + the ```lanes fence appended to the Specification
  (byte-verbatim from the parked file-end copy, which stays at file-end as
  an inert historical record — parse_lanes reads ONLY the Specification
  body).
- Everything else byte-identical to the parked freeze (git-diff proven:
  AC-orig vs AC-amended hunks = AC6 prose, fence header note, suite-par
  body, 2 sha rows, judgment notes; Specification = pure 18-line append).

## New-base facts verified this session (each measured, not assumed)

- `Tart::Wake` = ONE `Data.define(:queue, :token)` in `lib/tart/wake.rb`.
- Thread census in lib/: exactly ONE `Thread.new` (`lib/tart/core/poller.rb:44`,
  the judge-ratified poller exemption); `Mutex.new` ONLY in
  `lib/tart/tools/support/file_mutation_queue.rb` (:23 REGISTRY_MUTEX, :31
  per-key). No CV, no bare Queue in lib/.
- **The I105 seam is INTACT; only vocabulary moved (I107/Q1):**
  `@scrollback` is a plain same-reactor Array (`pop`→`shift`, transcript.rb
  flush :371 / requeue :863-875); chat.rb's surface Mutex+CV are DEAD
  (chat.rb:194-200 `@ready = Async::Queue.new`; the wake rail is
  `@ready.push` + `Fiber.scheduler&.push(Tart::Wake.new(@ready, :wake))`
  chat.rb:910-911). The frozen spec's §d "drain under the mutex" maps to
  the fiber-synchronous drain — recorded in the prompt addendum, PHASE 0 if
  it mis-shapes.
- Current anchors (spec cites drifted single digits):
  `handle_resize` chat.rb:610-621 (latch → art re-pick under
  `@header_enqueued` → `rebuild_live_expandables` → `request_draw if
  rebuilt` — byte-shape = the frozen letter), `render_frame` :556-569
  (flush → build_widget → latch clear), `viewport_width` :1021,
  `screen_height` :1632, `enqueue_motd_header` :953, `enqueue_motd_sections`
  :974, `enqueue_region` :687, `error_line` :1583-1584; transcript.rb:
  `enqueue_region` :129, `enqueue_scrollback` :137, `enqueue_message` :152,
  `enqueue_tool_block` :222, `enqueue_pending_tool_block` :252,
  `enqueue_compaction_panel` :307, `enqueue_custom_block` :323,
  `flush_scrollback` :371, `enqueue_status` :398,
  `set_tool_output_expanded` :412, `rebuild_live_expandables` :437,
  `flush_status` :554, `enqueue_user_echo` :585, `push_expandable(builder,
  resize_live: false)` :879, `MarkedRegion = Struct.new(:rows, :builder,
  :resize_live)` :36. `motd.rb` UNTOUCHED by I106/I107 (`sections` :266,
  the `File.file?` filter :268 — the §c hoist target unchanged).
- Suite at base (measurement prefix, INLINED per leg): parallel
  `rake test:par` = `PARALLEL_OK runs=1655 assertions=11944 failures=0
  errors=0 skips=5 workers=8 wall=35.5s|93.8s` + `COVERAGE_OK runs=1655
  enum=1655`; serial observed ONCE for the as-frozen record only: 1655/0F/
  0E/5S wall 197.9s (retired from every gate per owner law).
- Wire/session at base: BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944
  c076ed2cb6eab80c1ced` / NBODY 1 / TOOLS `af3bf2d76ab263b613bb896f6a3873f86
  34cbdf439fdf448e02aad72d2849a15` / params `d4cc39c6…7b30` /
  SESSION_GOLDEN_OK — ALL byte-exact (the concurrency rework moved no wire
  bytes; wire-golden GREEN cold).
- Rig at base: s16/s9/s2/s7/s10 all ec=0 (parity-sweep GREEN cold);
  s19 absent (declared-RED); the parked scratch worktree `/tmp/t105-wt`
  @ 438d70f (the knob prototype) still exists — the lane re-derives the
  patch at the real tree per the frozen letter.

## Verification commands actually used (exact, tested this session)

- Gate extraction (the I102–I104 ruby shape; system python3 has no yaml):
  `ruby /tmp/t105u/extract.rb <arch-or-scratch> /tmp/t105u/gates` (targets
  the LAST ```gates fence; YAML-parse; writes `<id>.sh` + meta), then
  `sh -n` each, then run each at repos/tart.
- The measurement prefix (every suite-bearing leg, inlined): `P=$(printf
  '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`,
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`.
- Unpark CLI sequence (exact): `architect rehearse resize-reweave --color
  never` (works on the frozen file; stamps under build/rehearse/) →
  `architect section resize-reweave acceptance-criteria --from <body>
  --force -m "…"` → `architect section resize-reweave specification --from
  <body> --force -m "…"` → `architect section resize-reweave prompt
  --append --lane core --from <file> -m "…"` → `architect rehearse` →
  `architect freeze resize-reweave --force` → `architect provision
  resize-reweave`. Run the CLI as `unset BUNDLE_GEMFILE; export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` (and FROM THE SPACE ROOT
  — a /tmp cwd fails with "No current space found").
- Section re-record scratch discipline: extract the section with awk
  (`/^## <Section>$/{f=1} /^## <next>$/{f=0} f`), strip the leading `##`
  heading line (the CLI adds its own), edit, diff vs original (the surgical
  proof), record with `--force`, then `awk`-re-extract from the arch file
  and `diff` against the scratch (byte-identity proof).

## Repo seams this iteration touches or discovered

- Touching (the lane's 10 paths): lib/tart/render/{transcript,chat,motd}.rb,
  test/render/{transcript,motd}_test.rb, test/chat_test.rb,
  gems/tui-split-rig/lib/tui_split_rig/{runner,scenario}.rb,
  gems/tui-split-rig/scenarios/s19_transcript_resize.yml (NEW),
  gems/tui-split-rig/test/scenario_test.rb. Frozen-neighbor sha table = the
  scope gate (13 files; 11 held from the parked freeze, 2 re-pinned).
- Discovered — **`parse_lanes` reads ONLY `section_body(text, "##
  Specification")`** (architect_project.rb:2350; KNOWN_HEADINGS = Grounds/
  Specification/Acceptance Criteria/Builder Prompt/Builder Report/Verdict
  — a `## Lane plan` heading inside the Specification does NOT terminate
  it). A lanes fence anywhere else (e.g. after `## Verdict`, the parked
  I105 scaffold shape) is INERT: provision reads `entry["lanes"]`, which
  only the freeze populates from the Specification-body fence → "No
  declared lanes to provision". This bit exactly as the I107 digest warned.
- Discovered — provision's default base: sync-or-refuse fast-forward of the
  recorded integration branch from the repo default branch, then the cut;
  `--base` overrides. It cut lane/I105-resize-reweave-core at `c50b32d`
  with no flags (trilogy already fast-forwarded).
- Carried: the enqueue family's bytes are UNCHANGED by I107 (transcript.rb
  diff = Queue→Array + pop→shift + comments only); chat.rb's 704-line delta
  is the Mutex/CV death + @ready rail — no enqueue-family reshapes.

## House conventions the next spec must honor

- Carried (I88–I107): /bin/sh no `set -e`; NEVER nohup; builders never
  commit; itemize-and-defend; sentinel echo + stdout_match; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t106*` next era);
  64-char shas COPIED PROGRAMMATICALLY (the 2 re-pins were extracted from a
  cold `shasum` run, never retyped); lane scope globs SUFFIX-TOLERANT;
  assertion counts never pinned; long gates declare `timeout:`; NEVER
  `-W0`; multi-file legs need `-rrake/rake_test_loader`; TMUX_TMPDIR
  private-server prefix + kill-server teardown + SHORT rig --out names.
- NEW this session: (1) **The ```lanes fence MUST live inside the
  `## Specification` section** (under a `## Lane plan` heading is the
  house shape) BEFORE the first freeze — the parked-scaffold file-end fence
  is inert and provision refuses; the post-freeze repair is the append-only
  `--force` amendment (done here as cb124fd). (2) `architect section
  --force` is the CLI-owned frozen-section amendment path PRE-DISPATCH
  (no direct file edits were needed; `freeze --force` then re-freezes) —
  the I98/I107 file-level precedent remains the fallback if a section
  command ever refuses. (3) Never predict a rehearsal stamp filename in a
  commit message (9bd7083's `070533` vs the real `065008` — cosmetic, the
  digest is authoritative). (4) `architect rehearse` on a FROZEN iteration
  runs the committed arch file — the working tree and the frozen region are
  the same thing pre-dispatch. (5) SERIAL IS RETIRED from every gate and
  every builder instruction (owner law 2026-11-22); the frozen §h prose in
  older arch files naming serial forms is superseded by prompt addenda.
- Driver conventions: gate bodies at `/tmp/t105u/gates*.sh`; spec scratch
  `/tmp/t105u/{AC-orig,AC-amended,AC-body,SPEC-orig,SPEC-body,prompt-addendum}.md`;
  prompt scratch `build/I105-resize-reweave/prompt-core.md` (359 lines) =
  the recorded `### core` section verbatim (one append-artifact divider line
  stripped); dispatch copy
  `build/I105-resize-reweave-core/prompt.md` (byte-identical); effort HIGH.

## Decisions taken (one-line reasons)

- D1 suite-par amended to parallel-only @1655 (owner law + base movement;
  the serial arm and its equivalence literal are dead letters).
- D2 the McpTest belt retired (root-cured in base by I107 D7/PR #28; dead
  retry machinery is never frozen).
- D3 scope re-pins exactly user_bash.rb + tui.rb (I107's closed set; the
  other 11 shas held — nothing else moved, nothing weakened).
- D4 the Specification/§d "under the mutex" letter NOT amended (frozen
  letter; the vocabulary mapping is carried by the prompt addendum — the
  drain is fiber-synchronous at this base; a forced seam is PHASE 0).
- D5 the Lane plan inserted in-Specification (provision mechanically
  requires it; byte-verbatim move of the parked declaration).
- D6 integration target recorded as project/test-infra-trilogy (the parked
  Grounds §0 names schema-seam-parity — superseded as trunk post-PR-#28).
- D7 the parked file-end lanes fence left in place as inert history
  (removing it means rewriting the Verdict section pre-judgment — refused;
  documented inert).

## Known unknowns / open questions for the judge

1. OQ-1 (parked): ratify the S1–S3 I56 supersessions — unchanged.
2. OQ-2 (parked): the McpTest belt + owner-routing — MOOT at this base:
   the judge instead ratifies the belt's RETIREMENT (root cure in base,
   I107 D7/PR #28).
3. OQ-3 (parked): the :1574 (now :1583) error_line disposition rule —
   unchanged.
4. OQ-4 (parked): the purity law as the standing rebuild discipline —
   unchanged.
5. NEW OQ-5: ratify the unpark amendment itself (D1–D3, D5–D6 above; the
   I95 cold-law record = stamp 20261122T064213; the amended battery's
   certification = stamp 20261122T065008; frozen-region delta git-proven
   surgical vs 82dc1d2).
6. Watch: parallel wall budget ≤150 s vs measured 35.5–93.8 s on a
   contended machine — a judge-time exceed is load-class, itemize-and-defend.
7. Watch: the lane record's `harness: pi` field vs the plan's tart-driven
   dispatch letter — driver-owned, flagged only.
8. Watch: `/tmp/t105-wt` (the parked knob-prototype worktree @ 438d70f)
   still registered in repos/tart's worktree list — teardown is the
   driver's with the lane teardown; it is NOT the lane worktree.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled at
  **`build/I105-resize-reweave/prompt-core.md`** — the recorded Builder
  Prompt `### core` subsection extracted programmatically (awk) from the
  arch file at commit `3321e5c` (= the parked prompt `e5fa722` VERBATIM +
  the 55-line unpark addendum from scratch `/tmp/t105u/prompt-addendum.md`,
  recorded via `architect section … prompt --append --lane core`); the
  extraction minus the ONE artifact line the append mechanism inserts (a
  duplicate `### core` subsection divider — dispatch reads the canonical
  file, never the arch subsection, so it is presentation-only) = 359 lines,
  copied byte-identical to `build/I105-resize-reweave-core/prompt.md` for
  stdin/canonical dispatch. The addendum carries: base `c50b32d` + integration
  `--into project/test-infra-trilogy`; the no-Mutex/fiber vocabulary
  mapping for Specification §d step 2 + the current line anchors; serial
  retired (parallel-only; 1655→1662 membership); the McpTest hazard
  superseded (root-cured in base); the re-verified wire literals; the 2
  re-pinned neighbor shas; everything-else-stands-verbatim.
- Section scratch sources: `/tmp/t105u/AC-body.md` (the amended AC, =
  AC-recorded byte-identical), `/tmp/t105u/SPEC-body.md` (the Specification
  + Lane plan). The arch file at freeze `cb124fd9` is authoritative.
- Post-landing follow-ups (outside the loop): the driver dispatches lane
  `core`; on verdict+integration the next spec is ENTRY 11
  (`ratatui-event-fd-seam`) per the plan's execution order; the BRIEF §4.1
  mutex-letter supersession entry remains owner-side from I107.
