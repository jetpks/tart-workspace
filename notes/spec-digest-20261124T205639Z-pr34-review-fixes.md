# Spec digest — I123 pr34-review-fixes (2026-11-24T20:56Z)

Facts for the judge / the driver / the next spec. No narrative.
(Plan `notes/plan-20261124T155230Z-pr34-review-fixes.md` ENTRY 1 of 1, ordinal
123. The previous digest is
`notes/spec-digest-20261124T090656Z-mcp-streamable-http.md` (I122), whose
conventions are ALL carried forward binding, beneath
`notes/spec-digest-20261124T082727Z-loop-default-on.md` (I121).)

## The infrastructure events (recorded for the record)

- Spec runs `01a20e43`/`01a20e5a` died on provider-infrastructure failure
  **402 (OpenRouter credits exhausted)** after the ACs commit `3020a8e`,
  before prompt-recording/rehearsal/freeze (exception commit `ac90418`; the
  frozen-through-ACs state was preserved un-touched). This session is the
  THIRD launch; routing is re-pinned to the direct `zai` provider — any
  OpenRouter references in inherited scratch (`tmp/i123/`) are stale.
- **Signed-commit hazard, hit and resolved this session:** the spec session
  had NO `SSH_AUTH_SOCK` (the key is passphrase-protected), so the FIRST
  `architect section … prompt` call made its file edit and then HUNG on the
  signed commit (120 s timeout, commit lost). The standing agent socket is
  `/Users/eric/.ssh/agent/agent.sock` — export
  `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` and the CLI's own commits
  complete (the cadence recording committed itself as `15665ea`). The
  transport transaction was completed by hand (`1dba231`, message carries the
  provenance + the reason). Later sessions: export the socket BEFORE any
  `architect section`/`freeze` call.

## The frozen iteration (state at handoff)

- Iteration `pr34-review-fixes` (ordinal 123), arch file
  `architecture/I123-pr34-review-fixes.md`. Section commits: `42cb464`
  grounds → `baff3c0` specification → `3020a8e` acceptance criteria →
  `1a1edaa` grounds correction (§4's reference-arm record: the probe delta is
  **8 of the 9** frozen touch paths, `test/mcp_test.rb` untouched —
  legitimate per the plan's "only if" clause) → `0bb927a` specification
  amendment. **Freeze SHA: none yet — the driver owns freeze at dispatch**
  (the I122 flow: `architect freeze` records the sha; the rehearsal stamp
  below is already in space.yaml's working tree, UNCOMMITTED by design — it
  rides with the freeze commit, the `fe484f8` precedent).
- Frozen region verified BYTE-IDENTICAL to `0bb927a` at handoff (full-file
  `git diff 0bb927a..HEAD -- architecture/I123-pr34-review-fixes.md` = 0
  lines BEFORE the prompt recordings; the Builder Prompt appends
  (`### transport` via `1dba231`, `### cadence` via `15665ea`) touch only the
  post-freeze region). `architect verify pr34-review-fixes` pre-dispatch is
  vacuous ("No lanes recorded") — it is the post-flight check.
- TWO lanes, repo tart, touch sets DISJOINT (frozen): `transport` 4 paths
  (`lib/tart/mcp/http.rb`, `test/mcp_http_test.rb`, `test/mcp_test.rb` only-if,
  `test/support/mcp_http_echo_server.rb` only-for-the-two-toggles) +
  `cadence` 5 paths (`lib/tart/tools/architect_compact.rb`,
  `lib/tart/architect_loop.rb`, `lib/tart/tools/architect_loop.rb`,
  `lib/tart/agent/loop.rb` ONLY-the-accessor, `test/architect_loop_test.rb`).
  Base `project/pi-1.6-merge` @ `2c1b60c` (= local = origin, the PR #34
  head); integrate lands on the branch tip; **NO PUSH** (the driver pushes
  post-verdict, owner-sanctioned).
- Lane prompts WRITTEN + RECORDED: assembled at scratch
  `tmp/i123/prompt-transport.md` (sha256 `ebecdb05…`, 744 lines) → copied
  byte-for-byte to `build/I123-pr34-review-fixes-transport/prompt.md` →
  recorded `1dba231`; `tmp/i123/prompt-cadence.md` (sha256 `02b157df…`, 762
  lines) → `build/I123-pr34-review-fixes-cadence/prompt.md` → recorded
  `15665ea` ("I123: dispatched" — the CLI's canonical prompt-recording
  message). The spec/AC/gate regions inside both prompts were spliced
  PROGRAMMATICALLY from the frozen arch file (sed line-ranges; every region
  diff-verified BYTE-EXACT: L1-L4, L1-L6, AC1+AC2, AC3+AC4, AC5+judging, the
  lane's two gates, the five shared gates); the operating-rules template is
  byte-identical to `tmp/i123/phase-rules.md` lines 1-59 (= I122's prompt
  :32-90). Both prompts carry: the lane's ACs + gates verbatim, the exact
  touch set, the verification commands, the probe arm as REFERENCE ONLY
  (consultable, never checkout-and-copy; defend every line), and the standing
  laws (no push, no test weakening, byte-carried strings, lanes must not
  touch each other's files). `build/` is gitignored — the prompt copies are
  dispatch-local; the provenance record is the arch-file transcription.

## The rehearsal stamp (fresh, at handoff)

- **`build/rehearse/I123-pr34-review-fixes-20261124T134048.788441.md` = 4
  GREEN / 5 RED** at the base (`repos/tart @ 2c1b60c` clean, the rehearsal
  seat) — the frozen expectation reproduced EXACTLY. GREEN on the four
  standing guards: `suite-par` (**fresh CACHE_MISS**, `SUITE_PAR_OK
  arm=pr34-review-fixes runs=1845` 0F/0E/5S wall 81 s, count-agnostic),
  `wire-golden` (BODY `d7bb1b19…` + TOOLS `af3bf2d7…` + params `d4cc39c6…` +
  session EXACT at the canonical seat), `seam-bench` (`SEAM_BENCH_SENTINEL`),
  `oracle-pins`. RED on the five new gates, EACH on its declared
  discriminator (verified in the transcript, not just exit codes):
  `transport-async-wire` "Net::HTTP still referenced under lib/tart/mcp/
  (the owner review item 2)"; `transport-decomp` "the structure comment does
  not name the async-http stack (truthfulness)" (the `class SseParser` grep
  PASSES at base — the RED lands on the declared leg; base max code-length is
  29); `cadence-guard` "the threshold unit legs: runs=0 want >= 2";
  `cadence-live-skip` "the re-seated live leg is missing (the declared pin
  move)"; `scope-docs` "the usage accessor marker is missing". Zero
  BROKEN/EMPTY. The stamp's analyzer lines are the standing advisory-noise
  class (the I108–I122 lineage). space.yaml carries
  `rehearsal.gates_digest b763d12f… @ 2026-11-24T13:40:48-07:00`.

## The gates (9, frozen; names for the judge)

`transport-async-wire` (AC1), `transport-decomp` (AC2), `cadence-guard`
(AC3), `cadence-live-skip` (AC4), `scope-docs`, `suite-par`, `wire-golden`,
`seam-bench`, `oracle-pins` (AC5). The four standing gates are carried from
the I122 frozen fence with era swaps only (`t122*`→`t123*` scratch, the
`arm=` label); the wire-golden lineage header ("t117 -> t119 out-dirs") is
byte-identical to the judged-green I122 fence — the established carry
convention, NOT drift (each iteration era-swaps the body paths and records
the swap in the AC preamble).

## Verification commands actually used this session (exact, tested)

- Rehearsal: `architect rehearse pr34-review-fixes` (transcript path above).
- Per-file cold counts at base (`cd repos/tart`):
  `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb`
  → **29 runs, 498 assertions, 0F/0E/0S** (the +9 cadence pins land here;
  expect ≈38 at the cadence lane seat). `test/mcp_http_test.rb` = 13 runs
  (+2 transport pins → 15), `test/mcp_test.rb` = 25 runs (frozen floors).
- Full suite (the suite-par body, the standing prefix):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)`;
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`;
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par`
  → base 1845 (0F/0E/5S, wall 81 s; cache `t123cache/` disposable).
- Probe-arm reads (reference only):
  `git -C tmp/i123/wt diff --name-only 2c1b60c probe/I123-pr34-review-fixes`
  → exactly 8 paths, all inside the frozen 9; worktree porcelain clean apart
  from `?? t123cache/` (excluded by the scope gate's `t[0-9]*cache/*` case).

## The delivered arm (pre-verified; LOCAL, never pushed)

- Probe branch **`probe/I123-pr34-review-fixes` @ `e8f3ac3`**, worktree
  `tmp/i123/wt`. All NINE gates GREEN at the CANONICAL seat with the probe
  staged, incl. `SUITE_PAR_OK arm=pr34-review-fixes runs=1856` (0F/0E/5S =
  base 1845 + 11 pins: 2 transport + 9 cadence); re-verified cold at the
  relaunch (§4 of the arch file). This session re-verified the 8-path delta
  + the byte-fidelity of every frozen grep literal against the oracle
  checkout `repos/pi-extensions` @ `6576da6` (constants :456-458,
  `compactionThreshold` :463, `shouldCompact` :470, the three skip texts
  :753-781 with `toLocaleString("en-US")` + `percent ?? "?"`, the tool
  description :727-737, the architect_loop sentence :684-687, the playbook
  paragraph :561, the `session_compact` hook :635-644 with
  `customType: "architect-driver-playbook"`, `display: false`,
  `triggerTurn: false`). Tear down `tmp/i123/wt` + the probe branch
  POST-INTEGRATION.

## Conventions carried (binding for the next spec)

- ALL I122 digest conventions stand: the suite count is a FINDING never a
  target; PARALLEL-ONLY suite; `t123cache/` disposable; the wire-golden
  lane-seat BODY red is the recorded I105-F9 `<cwd>` class (re-prove at the
  canonical seat, never amend); the live child-spawning leg re-runs cold
  before adjudicating; judge against the CONTRACT, never byte-against the
  probe.
- Lane-prompt assembly convention (this session, for the next multi-lane
  spec): assemble at `tmp/i<NN>/prompt-<lane>.md`, splice the frozen
  spec/AC/gate regions PROGRAMMATICALLY (sed line-ranges + diff-verify —
  never by hand), copy byte-for-byte to `build/I<NN>-<iter>-<lane>/prompt.md`,
  record via `architect section <iter> prompt --append --lane <lane> --from
  build/…`, and put the scratch path + sha in the commit message (the
  `3ab459c` I110 shape). Each prompt embeds the lane's own gates + the five
  shared gates VERBATIM (stronger than the I122 shape, which only
  referenced them) and names which gates are lane-runnable vs
  integration-judged (scope-docs cross-lane markers; wire-golden canonical
  seat).
- Export `SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` before any
  CLI step that commits (see the hazard above).

## Decisions taken this session (one line each)

- Audit verdict: the committed file is SOUND — no amendment; frozen sections
  left byte-identical (the §4 8-of-9 correction was already in `0bb927a`).
- The wire-golden header's "t117 -> t119" lineage comment: NOT drift — the
  byte-identical I122-frozen carry convention (left alone).
- Grounds §1's cite "lib/tart/tools/architect_loop.rb:32" is off by one (the
  old sentence starts at :31; :32 carries its tail) — line-cite drift,
  content-correct, the I39 ACCEPT precedent; recorded here, NOT amended.
- The rehearsal stamp in space.yaml left UNCOMMITTED at handoff — it rides
  with the driver's freeze commit (the `fe484f8` I122 precedent), keeping
  the prompt-recording commits arch-file-only (the `3ab459c` I110 shape).

## Open questions — ANSWERED by the spec session (for the judge to ratify)

- **OQ-1 (ruling B, the full 6576da6 port):** ANSWER = ratified as frozen.
  Grounds re-verified this session: both carried wordings reference the
  re-send verbatim (the ENTRY's letter forces the machinery); the seams are
  measured-real (hooks.rb:54-56 channel normalization, supervisor.rb:610-615
  the send_next_turn precedent, agent/loop.rb:699 the pre-existing
  `:compaction` emission); the re-send is ~8 lines inside `register`, in the
  cadence touch set; `agent/loop.rb` needs nothing but the accessor.
- **OQ-2 (the ≤ 20 code-line cap):** ANSWER = ratified. Base max 29 (`send`),
  the reference arm 18, repo norm p90 = 22 raw / median 7; 20 code-lines
  bounds the owner's "very long methods" from the defect's side while
  staying inside the repo's p90.
- **OQ-3 (the two declared pin moves):** ANSWER = ratified. The live leg's
  toy context (~15 tokens) can NEVER cross a ≥ 150k floor — the old leg
  would be unreachable dead weight under the guard; the re-seated leg
  discriminates the guard LIVE (RED at base by name). The description pin
  moves because the tool description itself moves (the oracle's wording);
  :477/:479 hold through the reword (verified against the oracle's new
  paragraph).
- **OQ-4 (timeout-semantics mechanics):** ANSWER = ratified as frozen
  mechanics, not behavior. Pi bounds the fetch by the client deadline (the
  sendController signal); Net::HTTP's per-read bound was the port's
  approximation. Whole-attempt `with_timeout` for POST/DELETE + per-chunk
  inactivity bounds for reads; the two new fixture toggles prove both arms;
  no pin asserts a transport-internal timeout class (the pi-carried message
  bytes are the contract).
- **OQ-5 (`agent/loop.rb` delta = exactly `context_usage`):** ANSWER =
  ratified. The accessor is the only missing piece (the guard needs the
  window + the real estimate; both already exist private/internally); the
  `:compaction` emission at :699 predates the iteration and is consumed
  (via `Hooks#on`), never modified.

## Known unknowns (for the judge / the driver)

- Freeze + provision + dispatch remain DRIVER-owned (never the spec): export
  the agent socket first; `architect freeze pr34-review-fixes` will find the
  fresh rehearsal stamp in space.yaml's working tree.
- The cadence-live-skip gate spawns REAL `bin/tart -p` children — a
  transient cold failure re-runs cold before adjudicating (standing
  practice, restated in the lane prompt).
- The two new transport fixture toggles are BOTH-ARMS regression pins — a
  RED at the delivered arm means the conversion regressed a bound, not that
  the pin is wrong.
- Post-verdict, the driver pushes the branch to update PR #34
  (owner-sanctioned); CI re-runs `rake test:par` automatically.
- Out-of-scope follow-ups that stand: the two remaining `Net::HTTP` sites
  (`session_sink.rb`, `exa_client.rb`), the `mcp-boot-reactor` deferral.
