# Spec digest — I114 oracle-repin FROZEN (2026-11-23T03:15Z)

Facts for the judge / the driver / the next spec. No narrative. (pi-1.6-repin
plan `notes/plan-20261123T030434Z-pi-1.6-repin.md` ENTRY 1, ordinal 114; the
previous digest is `notes/spec-digest-20261123T020548Z-pi-1.6-repin-feasibility.md`
(I113), whose conventions are ALL carried forward binding.)

## The frozen iteration

- Iteration `oracle-repin` (ordinal 114), arch file
  `architecture/I114-oracle-repin.md`. Freeze SHA (space.yaml):
  **`09df5b97cd6249b0c023facf2c572a3c03c6b89a`** (= the prompt-record commit
  `09df5b9`, the I112/I113 convention; the sha-recording commit is `ff1e0b8`).
  ONE lane `core`, repo tart, frozen 5-path touch set: `lib/tart/identity.rb`,
  `gems/tui-split-rig/lib/tui_split_rig/runner.rb`,
  `gems/tui-split-rig/test/oracle_bin_test.rb`, `test/oracle_repin_test.rb`
  (NEW pin file), `CHANGELOG.md`.
- Operative rehearsal stamp (produced from the frozen bytes):
  **`build/rehearse/I114-oracle-repin-20261122T201249.743510.md`**
  = **6 GREEN / 2 RED** — RED exactly on the two declared-new gates:
  `repin-state` ("Identity::ORACLE_VERSION is not the promoted 1.6.0") and
  `rulings-record` ("no report.md at build/I114-oracle-repin-core/") — both
  clean discriminating lines, cold-verified BEFORE the rehearsal. GREEN:
  `oracle-pins`, `battery-sweep`, `wire-golden`, `suite-par`, `fast-llm-frozen`,
  `scope`. The stamp's analyzer lines ("no path operand", "could not locate a
  recognizable grep invocation", "unsupported flag(s): v", "path operand
  contains an unresolved shell variable") are the standing advisory-noise class
  (the I108–I113 precedent).
- Sections recorded via `architect section` (ZERO direct arch-file edits);
  the recorded ```gates fence round-trips byte-identical against ALL EIGHT
  cold-verified gate sources (`/tmp/t114/gates-src/*.cmd`, verified
  programmatically); the recorded ```lanes fence parses with the 5 touch
  paths; the recorded `### core` prompt subsection is 281/281 lines
  byte-identical to its scratch (`/tmp/t114/prompt-core.md`, sha
  `e3006507d68faf81dee4ffd96d7051eeeb83ad78f585a0949933887173896b5d`,
  cmp-verified at `build/I114-oracle-repin-core/prompt.md`).

## The contract (one paragraph)

Execute the RATIFIED REPIN (the plan's owner ruling on I113's
`RECOMMENDATION: REPIN`): `Identity::ORACLE_VERSION` "1.1.0" → "1.6.0"
(identity.rb:31 — the tracked constant; the banner pair dies BY DESIGN) and the
rig's DEFAULT oracle resolution PROMOTED to the worktree
`build/pi-oracle-v1.6.0/` (the worktree-oracle law), with the retired repos/pi
clone preserved BYTE-STABLE (1070 files / tree digest `c486fb88…` / boots
1.1.0; flag/env-reachable only, never a default again). The v1.1.0-era rig-test
literals re-seated STRICTLY 1:1 (def count 6); the NEW pin file carries the
hard-literal `"1.6.0"` pins (every def name token `repin`). Zero other behavior
change: wire/session goldens byte-held, the fast-llm FROZEN_DIGESTS table +
fixtures byte-held (ENTRY 2's surface), the constant's consumers byte-identical.
LaTeX = GATED (owner ruling; recorded, NEVER built; reopen on owner pain); the
backlog residue (CJK stop / image sniffing / I112 D-0.1) recorded as
measured-zero rows. NO feature work rides here.

## MATERIAL facts recorded (the judge must know)

- **The measured basis (I113's drift report, never re-litigated):** the ONLY
  screen candidate at v1.6.0 is the tracked banner pair on 8/10 scenarios; s4+s9
  fully clean; s5's wrap pair BOTH-ARMS environmental (the recorded strings
  `["+ of 2100 lines]", "-"]`, reproduced verbatim by the battery gate at base
  this session); style clean 20/20; tools array byte-identical across oracles;
  session format zero-divergent; NO tart validation pin moves.
- **s16_resize_wrap vs the candidate measured THIS session (the census never
  covered it):** ec=1, candidates = the banner pair ONLY → s16 joins the
  battery clean under the repin. The battery gate covers 11 scenarios
  (s1–s10 + s16) + s9 ×3 cold (the I113 judge-side 1-of-8 transient-capture
  finding; if it fires at judge time it is the recorded class — re-run per the
  I113 finding, never amend the gate).
- **NEW FINDING — the out-dir path-length hazard:** an out dir 2 chars longer
  than the standing short-name convention (`tmp/t114-s16cand` vs `tmp/t113-s16`)
  moved the 120-col pane cut INSIDE the `parity-run-path` anchor `run-\d+/` and
  surfaced a FALSE unknown-candidate on s16 (an absolute-path row cut at
  `…run`). Cured by the standing SHORT-name convention
  (`tmp/t114-<short3>`); every future rig-bearing gate must keep it.
- **NEW FINDING — the gate runner is /bin/sh:** a process-substitution
  (`done < <(...)`) scope gate broke `sh -n` BEFORE freeze and was cured with
  a temp-file redirect. No bashisms in any gate or gate-adjacent script.
- **The retired-dist retirement pins (measured at spec time):**
  `repos/pi/packages/coding-agent/dist` = 1070 files, tree digest
  `c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411`,
  boots `1.1.0`; worktree HEAD = `faac58588` (on `oracle-v1.6.0`, local-only);
  fast-llm @ `ff11267` clean, `wire_parity_spec.rb` sha
  `8f6a5cbe1bb59a6128b190d95ac923a922f08fb97f52caf18679e623bba82074`, the
  `spec/fixtures/wire` tree (15 files) digest
  `a97ed89c0aece086c93dde822d5d7cab2dd38072b25364a5db14efa35bb901b0`.
- **Suite at base (re-measured cold this session):** `PARALLEL_OK runs=1736
  assertions=12660 failures=0 errors=0 skips=5 workers=8 wall=88.8s` +
  `COVERAGE_OK runs=1736 enum=1736`. THIS seat is ~2× slower than the I112
  seat's 40 s — the 150 s wall budget held; future suite gates should keep the
  generous budget. The suite-par gate's cache (`t114cache/`, keyed on HEAD +
  porcelain minus `^t[0-9]` scratch) is warm for the base arm.
- **def-grep `repin` at base: 0. oracle_bin_test.rb def count: 6.** The suite
  gate's membership arithmetic: `want = 1736 + (repin-token defs in
  test/oracle_repin_test.rb)`; re-seating is 1:1 so it never moves membership.
- The rig tests ARE in the main suite (Rakefile:66 sweeps
  `gems/tui-split-rig/test/**/*_test.rb`). Every ORACLE_VERSION consumer
  interpolates the constant (motd.rb:194; motd_test/chat_test/identity_test) —
  no hard version literal exists in lib/ or test/ outside identity.rb:31 and
  the rig's oracle_bin_test.

## Verification commands actually used (exact, tested this session)

- Run the architect CLI as `unset BUNDLE_GEMFILE;
  export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` FROM THE SPACE ROOT.
- The rig-bearing caps prefix (every battery/wire leg): fork override preamble
  FIRST; then `H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')`,
  `V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')`,
  private `TMUX_TMPDIR=$(mktemp -d)`, `env $H $V -u BUNDLE_GEMFILE
  TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color
  COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig
  run gems/tui-split-rig/scenarios/<s>.yml --out tmp/t114-<short3>`; kill the
  tmux server after; SHORT out-dir names only (the path-length finding).
- The suite prefix: `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v
  '/mise/shims$' | paste -sd: -)` + `U=$(env | grep '^TART_' | cut -d= -f1 |
  grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`
  then `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake test:par`. NEVER `-W0`, never serial.
- The resolution probe: `env -u BUNDLE_GEMFILE ruby -I gems/tui-split-rig/lib
  -e 'require "tui_split_rig"; print TuiSplitRig.resolve_pi_bin(env: {})'`
  (works from the canonical cwd; at base → repos/pi's cli.js; delivered → the
  worktree's).
- Carried gates: `wire-golden` extracted from I113's frozen fence BY SCRIPT
  (`ruby` fence-split + `t113`→`t114` gsub, 7 hits, ZERO t113 residue,
  `sh -n` clean) and re-run cold — BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`,
  params `d4cc39c6…`, SESSION_GOLDEN_OK all exact.
- CLI sequence (exact): `architect new oracle-repin` (`a236992`) → `architect
  section oracle-repin grounds --from /tmp/t114/grounds.md` (`bd4964f`) → `…
  specification --from /tmp/t114/SPEC-body.md` (`5ea093f`) → `…
  acceptance-criteria --from /tmp/t114/AC-body.md` (`4baf09b`; the fence
  assembled by `/tmp/t114/assemble-fence.rb` with the round-trip proof) →
  prompt assembled BY SCRIPT (`/tmp/t114/build-prompt.rb`: fresh header + the
  frozen Specification extracted verbatim, headings downshifted one level +
  footer) to `/tmp/t114/prompt-core.md`, copied cmp-verified to
  `build/I114-oracle-repin-core/prompt.md`, recorded via `prompt --append
  --lane core --from` (commit `09df5b9` = the freeze SHA) → `architect
  rehearse oracle-repin --color never` (6G/2R) → `architect freeze
  oracle-repin` (sha-recording commit `ff1e0b8`).

## Repo seams this iteration touches or discovered

- Touching (the lane, repo tart): `lib/tart/identity.rb` (the constant),
  `gems/tui-split-rig/lib/tui_split_rig/runner.rb` (the `resolve_pi_bin`
  DEFAULT arm → the promoted worktree; the flag/env order, the
  `oracle_available?` CI guard, `stage_tart_home`'s symlink, and the pane exec
  all ride unchanged), `gems/tui-split-rig/test/oracle_bin_test.rb` (1:1
  re-seating: the fixture becomes a fake worktree layout under the injected
  root; version assert → "1.6.0"; the two repos/pi path patterns → the
  worktree pattern), `test/oracle_repin_test.rb` (NEW pins),
  `CHANGELOG.md` (Unreleased entry).
- Frozen neighbors held by the scope gate (17-file sha table, all
  spec-time-generated): motd.rb, motd_test.rb, chat_test.rb, identity_test.rb,
  version.rb, registry.yml, the 11 battery scenario ymls.
- Discovered — the `parity-run-path` anchor fragility: registry.yml's
  `run-\d+/` pattern is truncation-tolerant ONLY when the 120-col cut lands
  after the anchor; out-dir NAME LENGTH is load-bearing (the finding above).
- Discovered — the retired-dist census shape: the v1.1.0 oracle dist is
  1070 files (the cli.js is a 160-byte launcher shim; the tree digest is the
  real integrity pin, not the shim's sha).
- Untouched: repos/pi (everything), repos/fast-llm (everything), pi-extensions,
  the RatatuiRuby fork; NOTHING pushed.

## House conventions the next spec must honor (deltas; the I105–I113 lists carry)

- **The promoted-worktree resolution shape (OQ-1, frozen):** the rig's default
  oracle = `<space>/build/pi-oracle-v1.6.0/…cli.js`, derived off the CANONICAL
  tart checkout via the existing git-common-dir mechanism (lane-worktree seats
  resolve the same worktree); the retired clone is flag/env-only; explicit
  `tart_root` keeps the no-git-fallback contract with the worktree derived
  relative to the injected root. FUTURE REPINS follow the same shape (a new
  worktree dir + the constant bump; the worktree dir name carries the version
  and moves with the pin).
- **Retirement ≠ deletion:** the v1.1.0 oracle branch + dist retire in place,
  byte-stable, enforced by gates (census + tree digest + boots-1.1.0).
- **/bin/sh gate authorship:** NO bashisms (no process substitution); the
  porcelain walker uses a temp-file redirect.
- **Rig out dirs:** SHORT names (`tmp/<era>-<short3>`) — the pane-cut
  path-length hazard is real and produces false candidates.
- **The s9 repetition law:** any battery/re-baseline gate runs s9 ≥3× cold
  (the I113 transient); a single transient hint-row pair is the recorded
  judge-adjudication class, never an auto-kill.
- The carried-gate discipline, the measurement prefix, the rig-bearing caps
  law, the declared-RED law, the absolute-path law, the string-literal
  authoring hazard (verify hit-counts after every scripted patch),
  `require_relative` cwd law — all unchanged, I113's digest carries them.

## Decisions taken (one-line reasons)

- D-default-arm-only: the repin moves ONLY `resolve_pi_bin`'s default arm (the
  flag/env order, the CI guard, and every @pi_bin consumer stay byte-stable —
  the smallest coherent seam change).
- D-canonical-derivation: the worktree resolves off the canonical checkout via
  the existing git-common-dir mechanism (lane seats already prove that path
  class; a fresh mechanism would be untested at freeze).
- D-suite-cache: the suite-par gate caches the base-arm run keyed on HEAD +
  porcelain (the I112 mechanism; this seat runs the suite at 89 s — rehearsal
  economy).
- D-membership-family: ALL new defs carry the `repin` token and live ONLY in
  the new pin file (oracle_bin_test renames stay 1:1, def count pinned at 6) —
  keeps `want=1736+new` mechanical.
- D-s5-tolerance: the battery gate accepts s5's recorded both-arms wrap pair
  (the NOT-work list's named rig-seat candidate) while every other leg is
  candidate-free and no banner text may ride s5.
- D-drift-probe-inverted: the I113 drift-probe's banner-pair-PRESENT assert is
  retired by INVERSION (battery-sweep asserts the pair GONE); I113's frozen
  fence stays closed history.
- D-rulings-tripwire: the rulings-record gate greps the builder report for the
  LaTeX-GATED + backlog-residue rows (a presence tripwire; the proof is the
  judge reading the report) — declared-RED at base.
- D-17-neighbor-table: the constant's consumers frozen by sha (they interpolate
  the constant; the repin's whole point is that they never move).

## Known unknowns / open questions for the judge

1. OQ-1 (frozen): ratify the promoted-worktree resolution shape (Grounds §5).
2. OQ-2 (frozen): ratify the s5 wrap-pair tolerance.
3. OQ-3 (frozen): ratify the drift-probe inversion/retirement.
4. OQ-4 (frozen): ratify the retirement-integrity pins.
5. Watch: the lane-worktree resolution derivation is DESIGN-verified (the same
   git-common-dir mechanism the sibling-clone default used) but NOT yet
   measured from a real lane seat — the builder must measure it from a
   lane-shaped seat before declaring done (the Specification says so).
6. Watch: the suite at the DELIVERED lane tree runs fresh (no cache); if the
   +N repin pins shift worker wall-times into a D3 overlap, that is the
   standing I111-class adjudication, not a defect.
7. Watch: PR jetpks/tart#31 may land mid-program — ENTRY 2 then specs on a
   fresh standing branch cut off landed main (the PR-#28 precedent), NOT on
   `3f3ab9d`.

## Lane + Builder Prompt provenance

- `core`: prompt scratch assembled BY SCRIPT at **`/tmp/t114/prompt-core.md`**
  (281 lines: header/hazards composed fresh — the repin letter, the 5-path
  may-touch list, the must-not list incl. the retirement discipline, the
  promoted-oracle facts, the measured spec-time facts, the standing hazard
  classes incl. the /bin-sh + short-out-dir findings, the report/STATUS/PHASE 0
  conventions — + the frozen Specification section extracted from the arch
  file verbatim by `/tmp/t114/build-prompt.rb` with headings downshifted one
  level + the report-path footer), copied byte-identical (sha
  `e3006507d68faf81dee4ffd96d7051eeeb83ad78f585a0949933887173896b5d`,
  cmp-verified) to the dispatch path
  **`build/I114-oracle-repin-core/prompt.md`**, recorded via
  `architect section oracle-repin prompt --append --lane core --from
  build/I114-oracle-repin-core/prompt.md` (commit `09df5b9` = the freeze SHA).
  The recorded `### core` subsection re-extracted and byte-compared against
  the scratch: IDENTICAL (281/281 lines).
- Section scratch sources: `/tmp/t114/grounds.md`,
  `/tmp/t114/SPEC-body.md` (Specification + the ```lanes fence),
  `/tmp/t114/AC-prose.md` + the 8 gate bodies under `/tmp/t114/gates-src/*.cmd`
  (all cold-verified at `3f3ab9d` this session: oracle-pins, battery-sweep,
  wire-golden, suite-par, fast-llm-frozen, scope GREEN; repin-state +
  rulings-record clean-FAIL declared-RED; wire-golden extracted from I113's
  fence + era-swapped by script) → assembled into `/tmp/t114/AC-body.md` by
  `/tmp/t114/assemble-fence.rb` (the fence round-trip proof).
- Post-landing: the driver provisions (`architect provision oracle-repin`) +
  dispatches lane `core` as a TART SUBAGENT (the I108 dispatch correction;
  effort HIGH; spawn pin per architect.yaml) — the builder executes the repin
  + the verification program and writes
  `build/I114-oracle-repin-core/report.md`; ENTRY 2 (`gem-wire-1.6`) specs on
  this landing's tip. Phase B's BRIEF §8 decision-log entry is the owner's,
  post-landing.
