# I114: oracle-repin

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## Grounds — I114 oracle-repin (pi-1.6-repin plan ENTRY 1)

## §0 Entry, base, standing context (all measured cold this session)

- Plan ENTRY 1 of `notes/plan-20261123T030434Z-pi-1.6-repin.md` (ordinal 114). The plan's
  standing context is BINDING: the I113 drift report is the grounds of record (never
  re-litigated); the NOT-work list is closed (§1); LaTeX is GATED by owner ruling —
  recorded, never built.
- Owner rulings recorded in the plan (2026-11-23): (1) Phase B = **REPIN** — the I113
  spike's judge-verified `RECOMMENDATION: REPIN` (drift-report.md, verdict `fcf5596`)
  is RATIFIED; (2) **LaTeX rendering is GATED, not ported** — a recorded sanctioned
  deviation (the I13 streaming-markdown-cut precedent: recorded in the verdict,
  reopened on owner pain), never a work item; (3) everything else in the program
  proceeds (ENTRY 2 fast-llm+tart, ENTRY 3 print/summarize, ENTRY 4 grep/resume —
  NONE of it rides here).
- repos/tart base: `3f3ab9d0` on `project/ratatui-event-fd-seam` (the I112 integrated
  tip; the I113 spike added nothing by design). Suite re-measured cold this session:
  `PARALLEL_OK runs=1736 assertions=12660 failures=0 errors=0 skips=5 workers=8
  wall=88.8s` + `COVERAGE_OK runs=1736 enum=1736` (this seat is slower than the I112
  seat's 40 s — the suite gate's 150 s budget held). Tracked porcelain clean (the
  standing untracked `t10Xcache/` gate caches are the only status entries).
- repos/pi NEVER moved: HEAD `oracle-v1.1.0` @ `abe508e1b…`, branch `oracle-v1.6.0` =
  tag `faac58588…` LOCAL-ONLY, local `main` `f1b2e77f5`, tracked tree clean, the I67
  v1.1.0 dist INTACT. The candidate worktree `build/pi-oracle-v1.6.0/` sits on
  `faac58588`, boots `1.6.0` (`env -u PI_PACKAGE_DIR node <cli.js> --version` — the
  I67 PI_PACKAGE_DIR hazard law).
- fast-llm @ `ff11267` (branch `project/pi-port`), clean — **ENTRY 2's surface, frozen
  here**: the 13-row FROZEN_DIGESTS table (sha `8f6a5cbe…`) + the wire capture
  fixtures (15 files, tree digest `a97ed89c…`) move ONLY in ENTRY 2.
- PRs jetpks/RatatuiRuby#1 + jetpks/tart#31 OPEN, owner-reviewing (merge order #1 then
  #31; if #31 lands mid-program the next entry cuts a fresh standing branch off landed
  main — the PR-#28 precedent). NO PUSH beyond owner-delegated steps — nothing is
  pushed by this iteration.
- Freshest handoff: `notes/spec-digest-20261123T020548Z-pi-1.6-repin-feasibility.md`
  (I113). Its conventions carry forward BINDING: the measurement prefix, the
  rig-bearing caps law (HERDR_* scrub + detection-env V-scrub + BOTH rail kill
  switches `TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`), parallel-only (serial
  retired), the declared-RED law, the absolute-path law for no-remap gates, the
  carried-gate discipline, the **worktree-oracle law** (§2).

## §1 The grounds of record (the drift report — cited, never re-litigated)

- `build/I113-pi-1.6-repin-feasibility-core/drift-report.md` (9 sections, all
  judge-re-measured) + `drift-data.json` + `report.md` + the I113 arch verdict.
- **The screen census:** the ONLY unknown-candidate drift at v1.6.0 is the tracked
  version-banner pair (`- ▀▀█  v1.6.0` / `+ ▀▀█  v1.1.0`) on **8/10** scenarios;
  **s4 + s9 are fully clean** at the candidate; **s5's wrap pair is environmental on
  BOTH arms** (tart's `$TMPDIR` spill path wraps at 120 cols vs pi's `/tmp` — a named
  rig-seat backlog candidate, NEVER a repin item); the style pass is clean 20/20;
  every other candidate is a sanctioned standing class (parity-run-path,
  footer-provider-prefix, compaction-token-estimate, staged-path-wrap-fragment,
  truncation-spill-path). Banner mechanism: the MOTD version row renders
  `Identity::ORACLE_VERSION` (lib/tart/identity.rb:31, `"1.1.0"`; BRIEF §8: the
  constant "bumps when the oracle pin moves") — under the repin the pair dies BY
  DESIGN.
- **The wire census:** the `tools` array is byte-identical across oracles; the system
  prompt (v1.5.0 tightened) + user-agent are cosmetic (never render on a settled
  screen); s7's `max_completion_tokens` is owned by mapped #9512 (ENTRY 3's row, NOT
  this one). fast-llm: 7/13 frozen digests byte-stable, all 6 movers mechanism-owned
  by #10741 (±#10995) — ENTRY 2's surface. **Tart's OWN wire/session goldens pin
  TART's bytes and need nothing** (re-proved byte-exact cold this session).
- **NOT work (the closed list — the report proves these free; never re-add):** the 4
  ALREADY-PORTED rows (#10868, #11058, #12066, #12062); the s5-wrap environmental
  pair; tart's own wire/session goldens; session format (zero inventory divergence);
  validation shapes (v1.6.0's pi-schema tails CONVERGE toward tart's I43/I96
  vocabulary — NO tart pin moves under a repin); pi-extensions (zero consequence);
  the whole deviations ledger (I70/I62/I96, the OSC-8 overlay, the I112 seven — all
  UNCHANGED at v1.6.0).
- **GATED (owner ruling, recorded, never built here):** LaTeX rendering
  (`packages/tui/src/latex.ts` exists at v1.6.0 — the oracle renders it, tart does
  not; a recorded sanctioned deviation reopened on owner pain).
- **Named backlog residue (owner-priced, measured-zero today, NOT in this plan):**
  the `marked-cjk-friendly` bare-URL CJK punctuation stop (markdown.ts:15); image
  client-side dimension sniffing for jpeg/gif/webp (terminal-image.ts:727-738); the
  I112 D-0.1 ≈30-row height-cap gap (survives both decisions).

## §2 The repin seams (measured this session)

- **The identity constant:** `Identity::ORACLE_VERSION` (lib/tart/identity.rb:31) —
  the ONE tracked literal. Every consumer READS the constant (motd.rb:194 renders
  `v#{Identity::ORACLE_VERSION}`; test/render/motd_test.rb:30/61/87/98/109,
  test/chat_test.rb:1841/1998/2281, test/identity_test.rb:33/41 all interpolate it) —
  no hard version literal exists anywhere in lib/ or test/ outside the constant
  itself. Moving the constant moves the banner; no consumer edits.
- **The rig's oracle seam** (I67 R1, gems/tui-split-rig/lib/tui_split_rig/runner.rb):
  `resolve_pi_bin` order is FROZEN — `--pi-bin` flag → `TUI_SPLIT_RIG_PI_BIN` env →
  the clone default (`pi_root_for`: sibling `pi` of the tart repo root;
  git-common-dir fallback to the canonical checkout for worktree seats; explicit
  `tart_root` gets NO git fallback — the pure testability contract).
  `stage_tart_home`'s `bin/pi` symlink (:393-400) and the pi pane exec (:570-574)
  flow through the resolved `@pi_bin`. **The default arm is the only mechanism that
  moves:** post-repin it resolves the PROMOTED WORKTREE
  `<space>/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js` (the
  worktree-oracle law: a candidate oracle rides a git worktree under `build/`, NEVER
  a checkout in the pinned clone). The retired pinned clone stays flag/env-reachable
  and is NEVER a default again. The unresolvable error must name the expected
  worktree path; `oracle_available?` semantics preserved (CI-honesty guard).
- **The v1.1.0-era literals that move with the pin (ALL in the rig):**
  `oracle_bin_test.rb` — the version assert `"1.1.0"` (:70), the real-repo default's
  `%r{repos/pi/…cli\.js\z}` pattern (:58-62), the stage-home symlink realpath
  pattern (:96-99), the resolution-order fixture's sibling-pi layout (:29-50);
  `runner.rb` — the seam comments + error text (:13-38, :856-858). The rig tests ARE
  in the main suite (Rakefile:66 sweeps `gems/tui-split-rig/test/**/*_test.rb`) —
  re-seating is strictly 1:1 (def count 6 held) so suite membership never moves
  except by the NEW pin file.
- **The I113 drift-probe gate** (frozen in I113's CLOSED arch file) asserted the
  banner pair PRESENT (s1 ec=1). Its retirement is coherent: this iteration's
  `battery-sweep` INVERTS the assertion (the pair GONE, s1 ec=0); I113's fence is
  read-only history, never re-run, never amended.
- **Retirement is byte-stable, never deletion:** repos/pi's `oracle-v1.1.0` branch +
  its I67-built dist retire in place. Measured this session:
  `packages/coding-agent/dist` = **1070 files**, tree digest
  `c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411`, boots `1.1.0`.

## §3 Spec-time measurements (all cold this session at `3f3ab9d`)

- **s16_resize_wrap vs the candidate** (`--pi-bin`, the ONE carried-battery scenario
  the I113 census did not measure): ec=1, candidates = the banner pair ONLY, style
  clean — s16 joins the battery clean under the repin.
- **The full battery at base** (default = the v1.1.0 oracle): s1–s10 + s16 all ec=0
  EXCEPT s5 (exactly the recorded wrap pair `["+ of 2100 lines]", "-"]`); 13 legs
  (11 scenarios + s9 ×3) wall 74 s; s9 clean ×3.
- **Wire goldens byte-exact** (the carried I113 gate, era-swapped by script, re-run
  cold): BODY `25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced`,
  TOOLS `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15`, params
  `d4cc39c6…`, SESSION_GOLDEN_OK.
- **Suite:** 1736/0F/0E/5S (§0). **def-grep `repin` at base: 0.**
  **oracle_bin_test.rb def count: 6.**
- **NEW FINDING — the out-dir path-length hazard:** an out dir 2 chars longer than
  the standing short-name convention (`tmp/t114-s16cand` vs `tmp/t113-s16`) moved the
  120-col pane cut INSIDE the parity-run-path anchor `run-\d+/` and surfaced a FALSE
  unknown-candidate on s16 (an absolute-path row cut at `…run`). The battery gate
  uses the standing SHORT-name convention (`tmp/t114-<short3>`); re-measured clean.
  Recorded for every future rig-bearing gate.
- **The I113 judge-side s9 transient** (ONE of EIGHT cold re-runs produced a hint-row
  pair — a likely capture race, never on the control arm): the battery runs s9 3×
  cold (the verdict's re-baseline law). If the transient fires at judge time it is
  the recorded class — re-run/adjudicate per the I113 finding, never amend the gate.

## §4 Standing process laws (binding, all verified in this fence)

- Builders are TART SUBAGENTS (the I108 dispatch correction; `architect dispatch`
  retired from this harness). HERDR_* gate scrub on every rig-bearing gate body +
  the detection-env V-scrub + BOTH rail kill switches (manual rig runs scrub too).
  D4 (ambient detection never shapes a test — the capability-rail env vars are
  SEAT_SCRUB_EXEMPT by design; every pin injects through the reset!/inject seam).
  D3 (no cross-worker global-scratch asserts). Parallel-only; no wall-clock asserts.
  Lanes fence INSIDE `## Specification`. Gates pre-verified cold — all EIGHT this
  session: **6 GREEN / 2 declared-RED with clean discriminating lines** (repin-state:
  "Identity::ORACLE_VERSION is not the promoted 1.6.0"; rulings-record: "no
  report.md at build/I114-oracle-repin-core/"). Declared-RED only for genuinely new
  deliverables (the repin state itself; the builder report). Gate-hygiene corrected
  forms: prefix-stripped porcelain matching, diff-prefix-aware exclusions,
  multi-line-tolerant greps — and **the gate runner is /bin/sh: NO bashisms** (a
  process-substitution scope gate broke `sh -n` this session and was cured BEFORE
  freeze). `ratatui_ruby` pins the fork branch `event-fd-seam` @ `4ad78c5` (resolves
  locally; never fight the resolution shape). NOTHING PUSHED.

## §5 Open questions for the judge (frozen)

- **OQ-1:** ratify the promoted-worktree resolution shape (the default arm resolves
  `build/pi-oracle-v1.6.0` off the canonical-checkout derivation — the same
  git-common-dir mechanism the sibling-clone default used, so lane-worktree seats
  resolve the same worktree; the retired clone becomes flag/env-only; explicit
  `tart_root` keeps the no-git-fallback contract with the worktree derived relative
  to the injected root).
- **OQ-2:** ratify the s5 tolerance (the battery accepts s5's recorded both-arms
  environmental wrap pair — the NOT-work list's named rig-seat backlog candidate —
  while every other leg must be candidate-free and no banner text may ride s5).
- **OQ-3:** ratify the coherent retirement of the I113 drift-probe assertion
  (inverted into this fence's battery-sweep; I113's frozen fence stays closed
  history).
- **OQ-4:** ratify the retirement-integrity pins (the v1.1.0 dist tree census 1070 +
  digest `c486fb88…` + boots-1.1.0, all measured at spec time; retirement ≠ deletion
  enforced by the oracle-pins gate).

## Specification

# Specification — I114 oracle-repin (pi-1.6-repin plan ENTRY 1)

## Objective

Execute the ratified REPIN ruling's mechanics (plan ENTRY 1; BRIEF §8): the parity
oracle moves v1.1.0 → v1.6.0 and the settled-screen battery goes green at the new
pin. Concretely: (1) `Identity::ORACLE_VERSION` bumps `"1.1.0"` → `"1.6.0"` (the
tracked constant — the version-banner pair dies BY DESIGN, BRIEF §8: it "bumps when
the oracle pin moves"); (2) the rig's DEFAULT oracle resolution is PROMOTED to the
candidate worktree `build/pi-oracle-v1.6.0/` (the worktree-oracle law) with the
retired repos/pi clone preserved byte-stable and demoted to flag/env-only;
(3) the v1.1.0-era rig-test literals are re-seated 1:1; (4) the hard-literal pins
land; (5) the two owner rulings are recorded as named facts (LaTeX = GATED, never
built; the backlog residue = measured-zero rows). **NO feature work rides here**
(not even the CJK stop; the gem table, print/summarize/grep/resume surfaces are
ENTRY 2/3/4's). Zero behavior change beyond the tracked version constant and the
rig's default-oracle pointer: wire/session goldens byte-held, the fast-llm frozen
digest table untouched, the frozen-neighbor consumers of the constant byte-identical.

## The repin (the whole production change — 5 paths)

1. **`lib/tart/identity.rb`** — `ORACLE_VERSION = "1.6.0"` (the comment's source
   cite updates to the v1.6.0 coding-agent package.json; verify the version lives
   at package.json:3 there before writing the cite).
2. **`gems/tui-split-rig/lib/tui_split_rig/runner.rb`** — the DEFAULT arm of
   `resolve_pi_bin` resolves the promoted standing worktree
   `<space>/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js`.
   Interface FROZEN: `--pi-bin` flag → `TUI_SPLIT_RIG_PI_BIN` env → the default;
   the retired pinned clone is NEVER a default again (flag/env reachable only);
   explicit `tart_root` keeps the pure-testability contract (NO git fallback; the
   worktree path derived deterministically relative to the injected root, so the
   resolution-order test can stage a fake worktree layout in a tmpdir); the
   canonical default derives the space root off the CANONICAL tart checkout —
   reuse the existing git-common-dir mechanism (the lane-worktree seat MUST
   resolve the same worktree; measure it from a lane-shaped seat before declaring
   done); unresolvable → loud `Error` naming the expected worktree cli path;
   `oracle_available?` semantics preserved (the CI-honesty guard still skips when
   the oracle is absent). The sibling-pi default mechanism RETIRES with the pin
   (`pi_root_for`'s default-root role ends; `stage_tart_home`'s `bin/pi` symlink
   and the pi pane exec need NO change — they ride the resolved `@pi_bin`). The
   seam's comments + error text move to the promoted-worktree letter (the I67
   history stays cited as history).
3. **`gems/tui-split-rig/test/oracle_bin_test.rb`** — re-seat STRICTLY 1:1 (def
   count held at 6; NO def name carries the `repin` token — the suite gate's
   membership family lives only in the new pin file): the resolution-order test's
   fixture becomes the worktree layout (a fake
   `<tmp>/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js` beside
   the injected `<tmp>/tart`); the real-repo default test asserts the
   `build/pi-oracle-v1.6.0/…cli.js` pattern (and, in the same test or the
   version test, that it is NOT the repos/pi path); the version assert becomes
   `"1.6.0"`; the stage-home symlink realpath test asserts the worktree pattern.
   The missing-oracle error test keeps its shape (the message still names
   `packages/coding-agent/dist/bundle/cli.js`).
4. **NEW `test/oracle_repin_test.rb`** — the hard-literal pins; EVERY def name
   carries the token `repin` (the family the suite gate counts; ≥ 2 defs):
   (a) `Identity::ORACLE_VERSION == "1.6.0"` as a LITERAL — never interpolated, a
   silent constant drift must fail a pin; (b) the pi-mode MOTD logo row renders
   `" ▀▀█  v1.6.0"` as a hard literal through the same render seam
   `test/render/motd_test.rb` uses (mirror its harness; do not modify that file);
   (c) the tart-mode default face never carries the oracle version (the identity
   seam's other arm — the existing identity_test:33 property, pinned here as a
   hard literal against the NEW constant). D4 law: pins inject through seams,
   deterministic, no ambient detection, no wall-clock.
5. **`CHANGELOG.md`** — an "Unreleased" entry: the parity-oracle repin
   v1.1.0 → v1.6.0 (the rig's default oracle + the tracked version constant), the
   retirement note (the v1.1.0 clone stays byte-stable, flag/env-reachable), the
   LaTeX GATED ruling recorded; no gem/fork/upstream claims.

## The retired oracle (byte-stable, never deleted)

repos/pi NEVER moves: HEAD stays `oracle-v1.1.0` @ `abe508e1b`, the branch and the
I67-built dist never change (retirement ≠ deletion — the oracle-pins gate holds the
dist tree at 1070 files / digest `c486fb88…` / boots 1.1.0), local `main` stays
`f1b2e77f5`, and NOTHING is ever pushed. NEVER build inside repos/pi (a rebuild
would overwrite the retired dist). The worktree `build/pi-oracle-v1.6.0/` IS the
standing oracle going forward; if its dist is missing/broken, rebuild IN THE
WORKTREE ONLY (`npm ci` then `npm run build`; the I113 fallback ladder:
`build:offline` + the packages/ai data step; `build:native:darwin` only if the
bundle demands it — it did not at I113). Direct oracle execs always strip
`PI_PACKAGE_DIR` (the I67 hazard).

## Output format

- **`build/I114-oracle-repin-core/report.md`** — raw evidence only: every command +
  exit code; the battery table per leg (11 scenarios + s9 ×3: ec, candidates,
  style, rig_failure); the default resolution before/after (the exact
  `resolve_pi_bin` output at the lane tree); the pin defs list; the CHANGELOG
  diff; the frozen-gate outputs verbatim. It RECORDS the two owner rulings as
  named rows: **LaTeX GATED** (sanctioned deviation, reopened on owner pain,
  never built here) and the **backlog residue** (the `marked-cjk-friendly` CJK
  stop, markdown.ts:15; image client-side dimension sniffing,
  terminal-image.ts:727-738; the I112 D-0.1 height-cap gap) as measured-zero
  not-in-plan rows. Ends `STATUS: COMPLETE` (or `STATUS: BLOCKED — <reason>`) +
  a PHASE 0 section listing any disagreement with this spec (or "PHASE 0: none").
- Suite + gate outputs land in the report verbatim (the gates above are the
  verification; the report is the evidence record).

## Tool guidance (exact, all verified cold at spec time)

- Run the architect CLI as `unset BUNDLE_GEMFILE` from the space root.
- **Rig-bearing legs** (the battery): at the canonical `repos/tart` cwd (the
  I105-F9 law), fork override preamble FIRST
  (`FORK=<space>/repos/RatatuiRuby; bundle config set --local local.ratatui_ruby
  "$FORK"` when the fork is on `event-fd-seam`), then per leg: private
  `TMUX_TMPDIR=$(mktemp -d)`, `H=$(env | grep '^HERDR_' | cut -d= -f1 | sed
  's/^/-u /' | tr '\n' ' ')`, `V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|
  KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|
  WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' |
  tr '\n' ' ')`, `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run
  gems/tui-split-rig/scenarios/<s>.yml --out tmp/t114-<short3>`; kill the tmux
  server after each leg; SHORT out-dir names only (Grounds §3's path-length
  finding); `rm -rf` each out dir when its summary.json is recorded.
- **The suite** (parallel-only; NEVER `-W0`, never serial): `P=$(printf '%s'
  "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` and
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE
  '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')`, then
  `env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor
  bundle exec rake test:par`. Base cold: 1736/0F/0E/5S wall ~89 s at this seat.
- **The resolution probe:** `env -u BUNDLE_GEMFILE ruby -I gems/tui-split-rig/lib
  -e 'require "tui_split_rig"; print TuiSplitRig.resolve_pi_bin(env: {})'` (works
  from the canonical cwd; verify it also resolves the worktree from a
  lane-shaped seat — the git-common-dir derivation).
- **Wire goldens:** the carried frozen `wire-golden` gate body (this fence) runs
  verbatim; never re-derive its literals.
- The gate runner is **/bin/sh** — no bashisms in anything you add.

## Boundaries

- **May touch (the frozen 5-path touch set — the ```lanes fence is the source of
  truth):** `lib/tart/identity.rb`,
  `gems/tui-split-rig/lib/tui_split_rig/runner.rb`,
  `gems/tui-split-rig/test/oracle_bin_test.rb`, `test/oracle_repin_test.rb` (NEW),
  `CHANGELOG.md`.
- **Must NOT touch:** everything else in repos/tart — ESPECIALLY the constant's
  consumers, byte-held by the scope gate: `lib/tart/render/motd.rb`,
  `test/render/motd_test.rb`, `test/chat_test.rb`, `test/identity_test.rb`
  (they interpolate the constant; the constant moves, the consumers never),
  `lib/tart/version.rb`, `gems/tui-split-rig/registry.yml`, and the 11 battery
  scenario files; the wire/session golden literals (tart's bytes — byte-held);
  the frozen deviations ledger (I70/I62/I96, the OSC-8 overlay, the I112 seven —
  zero behavior change). repos/pi: EVERYTHING (the retirement — no checkout, no
  build, no push, no branch moves). repos/fast-llm: EVERYTHING (ENTRY 2's
  surface — the gem, the FROZEN_DIGESTS table, the fixtures). pi-extensions and
  the RatatuiRuby fork: everything. NOTHING PUSHED anywhere (no `git push`, no
  `gh` writes — the owner lands PRs #1/#31).
- **Out of scope:** LaTeX rendering (GATED — owner ruling, never built, recorded
  only); the backlog residue (the CJK stop, image sniffing, D-0.1); ENTRY 2's
  surfaces (the gem wire fixes #10741/#10995/#11843, the 6 digest re-pins, the
  version bump + lock re-pin); ENTRY 3's (#10799 print truncation, #9512
  summarize semantics + the s7 wire field); ENTRY 4's (#9276 grep context,
  #10785 resume tools); any gem change; live kitty/ghostty decode (owner-side,
  the I111/I112 gate-economy precedent); the BRIEF §8 decision-log entry
  (post-landing, owner-side).

## Lane plan

ONE lane `core`, repo tart. Touch set = the frozen 5 paths. No lane overlap is
possible (single lane). The lane worktree carries the changes; rig legs run at
the canonical path per the I105-F9 law — the standing lane-seat classes (the
s9 depth artifact, the wire same-path swap) judge by canonical-path re-prove,
never by amending a frozen gate.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/identity.rb
    - gems/tui-split-rig/lib/tui_split_rig/runner.rb
    - gems/tui-split-rig/test/oracle_bin_test.rb
    - test/oracle_repin_test.rb
    - CHANGELOG.md
  effort: high
```

## Effort

`core` — HIGH. The change set is small but the stakes are the standing oracle seam
itself: the retirement discipline (repos/pi byte-stable), the lane-worktree
resolution derivation (the git-common-dir mechanism must resolve the worktree
from every seat), the 1:1 re-seating law the suite's membership arithmetic
depends on, and a 13-leg battery + suite + wire verification program. Dispatched
as a TART SUBAGENT per the I108 correction (spawn pin per architect.yaml).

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
`architect rehearse oracle-repin` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze oracle-repin` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse oracle-repin` — before the freeze, while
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
subsection per lane. A copy is written to build/I114-oracle-repin-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section oracle-repin prompt --append --lane <lane> --from build/I114-oracle-repin-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I114-oracle-repin-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence oracle-repin --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section oracle-repin verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify oracle-repin`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
