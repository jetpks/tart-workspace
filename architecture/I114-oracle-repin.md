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

**AC1. Retirement + promotion integrity.** repos/pi never moves: HEAD on
`oracle-v1.1.0` @ `abe508e1b…`, the `oracle-v1.1.0` branch identical, local `main`
`f1b2e77f5`, tracked tree clean; the promoted branch `oracle-v1.6.0` == tag
`faac58588…` and exists on NO remote; the worktree sits on that branch and its
built cli.js boots `1.6.0`. The retired v1.1.0 dist is BYTE-STABLE (retirement ≠
deletion): file census 1070, tree digest `c486fb88…` (spec-time measured), and it
still boots `1.1.0`. Nothing is pushed anywhere.

**AC2. The repin lands.** `Identity::ORACLE_VERSION` == `"1.6.0"` (the tracked
constant, identity.rb:31 — BRIEF §8's bump law); the rig's DEFAULT oracle
resolution is the promoted worktree's cli.js and reports `1.6.0`; the retired
repos/pi clone is NOT the default (flag/env reachable only); the hard-literal pin
file exists with its `repin`-token defs carrying a literal `"1.6.0"` — never an
interpolation, so a silent constant drift fails a pin.

**AC3. The battery at the new pin.** The full settled-screen battery — s1–s10 +
s16 — at the DEFAULT oracle: zero rig failures, zero style unknowns, zero unknown
candidates on every leg EXCEPT s5's recorded both-arms environmental wrap pair
(each candidate one of the two recorded strings; no banner text rides along); the
version-banner pair is present on NO leg (the I113 drift-probe's assertion
inverted — the pair dies with the constant bump); s9 proven with repetition
(3 cold runs, the I113 judge-side transient finding's re-baseline law).

**AC4. No other behavior change.** Tart's own wire/session goldens byte-exact —
BODY `25b2d9e9…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`, SESSION_GOLDEN_OK (the
carried I113 gate, era-swapped; the lane-seat BODY judges by the same-path swap
per the standing law). The suite green parallel-only: 0F/0E, exactly the 5
standing skips, membership self-derived as 1736 + the `repin`-token defs (never
pinned to a mere count), wall within the frozen budget, no serial leg anywhere.

**AC5. ENTRY 2's surface frozen here.** repos/fast-llm clean at `ff11267`; the
13-row FROZEN_DIGESTS table byte-held (`8f6a5cbe…`); the wire capture fixtures
byte-held (`a97ed89c…`). The fast-llm table moves ONLY in ENTRY 2.

**AC6. Scope discipline + the rulings recorded.** Tracked changes confined to the
frozen 5-path touch set; the 17-file frozen-neighbor table byte-held (the
constant's consumers never move: motd.rb, motd_test.rb, chat_test.rb,
identity_test.rb, version.rb, registry.yml, the 11 battery scenarios);
oracle_bin_test.rb re-seated strictly 1:1 (def count 6 — the membership
arithmetic's dependency); repos/pi, fast-llm, pi-extensions, and the fork
untouched by the lane; nothing pushed. The builder report records the two owner
rulings as named rows: **LaTeX GATED** (sanctioned deviation, reopened on owner
pain, never built here) and the **backlog residue** (the CJK stop, the image
dimension sniffing, the I112 D-0.1 height-cap gap) as measured-zero not-in-plan
rows. The rulings-record gate is a presence TRIPWIRE — the proof is the judge
reading the report and the verdict.

Rehearsal declaration (pre-freeze, all verified cold at `3f3ab9d` this session):
**6 GREEN / 2 declared-RED.** GREEN: oracle-pins, battery-sweep, wire-golden,
suite-par, fast-llm-frozen, scope. Declared-RED (genuinely new deliverables, clean
discriminating lines): repin-state ("Identity::ORACLE_VERSION is not the promoted
1.6.0") and rulings-record ("no report.md at build/I114-oracle-repin-core/").

```gates
- id: oracle-pins
  ac: AC1
  timeout: 120
  cmd: |
    # The retirement + promotion guard (GREEN at base, judge re-proves): the
    # retired v1.1.0 pin NEVER moved and its I67-built dist is BYTE-STABLE
    # (retirement != deletion — the worktree-oracle law), the promoted
    # oracle-v1.6.0 branch == tag v1.6.0 and is LOCAL-ONLY (never pushed),
    # the worktree sits ON that branch and its built cli.js boots 1.6.0, and
    # repos/pi local main stays at the I67 freeze. All paths absolute (the
    # FORK-precedent law — this gate runs from any seat incl. the
    # lane-worktree remap).
    S=/Users/eric/architect/spaces/20261009-pi-port
    PI=$S/repos/pi
    WT=$S/build/pi-oracle-v1.6.0
    CAN=$WT/packages/coding-agent/dist/bundle/cli.js
    RET=$PI/packages/coding-agent/dist/bundle/cli.js
    fail() { echo "FAIL oracle-pins: $1"; exit 1; }
    [ "$(git -C "$PI" branch --show-current)" = "oracle-v1.1.0" ] || fail "repos/pi HEAD moved off the retired pin branch"
    [ "$(git -C "$PI" rev-parse HEAD)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "retired pinned HEAD moved"
    [ "$(git -C "$PI" rev-parse oracle-v1.1.0)" = "abe508e1b89912adde45528136c3221eb69acdd7" ] || fail "oracle-v1.1.0 branch moved"
    [ -z "$(git -C "$PI" status --porcelain -uno)" ] || fail "repos/pi tracked tree dirty"
    [ "$(git -C "$PI" rev-parse main)" = "f1b2e77f5b13b2a199b1052cb79c235451afe7d7" ] || fail "repos/pi local main moved (I67 froze f1b2e77f)"
    [ "$(git -C "$PI" rev-parse oracle-v1.6.0)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "promoted branch != tag v1.6.0"
    git -C "$PI" branch -r | grep -q 'oracle-v1.6.0' && fail "promoted branch exists on a remote (pushed!)"
    [ "$(git -C "$WT" rev-parse HEAD)" = "faac585884ae2c013a6b1400f3e9e77f10b34bac" ] || fail "the candidate worktree moved off oracle-v1.6.0"
    [ -x "$CAN" ] || fail "promoted cli.js missing/not executable (rebuild IN THE WORKTREE ONLY: npm ci && npm run build at build/pi-oracle-v1.6.0 — NEVER in repos/pi)"
    v=$(env -u PI_PACKAGE_DIR node "$CAN" --version 2>/dev/null)
    [ "$v" = "1.6.0" ] || fail "promoted cli.js --version said '$v' (PI_PACKAGE_DIR hazard: I67 — strip it)"
    [ -x "$RET" ] || fail "the retired v1.1.0 dist cli.js is GONE (retirement is byte-stable, never deletion)"
    rv=$(env -u PI_PACKAGE_DIR node "$RET" --version 2>/dev/null)
    [ "$rv" = "1.1.0" ] || fail "the retired dist no longer boots 1.1.0 (said '$rv')"
    n=$(find "$PI/packages/coding-agent/dist" -type f | wc -l | tr -d ' ')
    [ "$n" = "1070" ] || fail "retired dist file census moved: $n != 1070"
    d=$(find "$PI/packages/coding-agent/dist" -type f -exec shasum -a 256 {} + | sort -k2 | shasum -a 256 | cut -d' ' -f1)
    [ "$d" = "c486fb88b4993f0562d571786d04c7b24a2a518c9201052ac3229a14cb560411" ] || fail "retired dist BYTES moved (tree digest $d)"
    echo "ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1"
  expect:
    exit_code: 0
    stdout_match: ORACLE_PINS_OK
- id: repin-state
  ac: AC2
  timeout: 120
  cmd: |
    # The REPIN-state gate (the iteration's declared-RED-at-base
    # discriminator: RED at base because the repin IS the new deliverable;
    # GREEN only when the tracked constant moved AND the rig's default
    # oracle resolution is the promoted v1.6.0 worktree). Identity::
    # ORACLE_VERSION is the tracked constant (BRIEF §8: it "bumps when the
    # oracle pin moves"); the rig's default resolution must be the promoted
    # worktree (the worktree-oracle law: the candidate rides a git worktree
    # under build/, NEVER a checkout in the pinned clone), never the retired
    # repos/pi clone (reachable only via --pi-bin / TUI_SPLIT_RIG_PI_BIN);
    # the hard-literal pin file exists with its repin-token defs (the family
    # the suite gate counts).
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL repin-state: $1"; exit 1; }
    grep -q 'ORACLE_VERSION = "1.6.0"' lib/tart/identity.rb || fail "Identity::ORACLE_VERSION is not the promoted 1.6.0 (identity.rb:31 — still the retired pin)"
    bin=$(env -u BUNDLE_GEMFILE ruby -I gems/tui-split-rig/lib -e 'require "tui_split_rig"; print TuiSplitRig.resolve_pi_bin(env: {})' 2>&1) || fail "resolve_pi_bin raised: $bin"
    case "$bin" in
      */build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js) ;;
      *) fail "the rig's default oracle is not the promoted worktree: $bin";;
    esac
    case "$bin" in
      *repos/pi*) fail "the retired pinned clone is still the default: $bin (post-repin it is reachable only via --pi-bin / TUI_SPLIT_RIG_PI_BIN)";;
    esac
    v=$(env -u PI_PACKAGE_DIR node "$bin" --version 2>/dev/null)
    [ "$v" = "1.6.0" ] || fail "the promoted default oracle reports '$v' (PI_PACKAGE_DIR hazard: I67 — strip it)"
    [ -f test/oracle_repin_test.rb ] || fail "no test/oracle_repin_test.rb pin file (the hard-literal pins are a declared deliverable)"
    grep -qE 'def test_[a-z_]*repin' test/oracle_repin_test.rb || fail "no repin-token pin defs in the pin file (the suite gate's membership arithmetic counts this family)"
    grep -q '"1.6.0"' test/oracle_repin_test.rb || fail "the pin file carries no hard 1.6.0 literal (interpolating the constant would let it drift silently)"
    echo "REPIN_STATE_OK oracle_version=1.6.0 default=$bin"
  expect:
    exit_code: 0
    stdout_match: REPIN_STATE_OK
- id: battery-sweep
  ac: AC3
  timeout: 1800
  cmd: |
    # The re-purposed drift probe + the FULL settled-screen battery at the
    # DEFAULT oracle (GREEN at BOTH arms by design: it pins the settled-screen
    # parity property, and repin-state is the arm discriminator. Post-repin the
    # default IS the promoted v1.6.0 worktree; at base it is the retired v1.1.0
    # clone — either way every leg must hold). The I113 drift-probe's assertion
    # is INVERTED here: the tracked version-banner pair must be GONE from every
    # leg (I113 asserted it present on s1; BRIEF §8 — it "bumps when the oracle
    # pin moves"). s5 carries the recorded BOTH-ARMS environmental wrap pair
    # (tart's $TMPDIR spill path wraps at 120 cols — the drift report's finding,
    # a named rig-seat backlog candidate, NEVER a repin item): its candidates
    # are tolerated iff each is one of the two recorded strings and no banner
    # text rides along. s9 runs 3x cold (the I113 judge-side transient-capture
    # finding: ONE of EIGHT cold re-runs produced a hint-row pair — re-run with
    # repetition when re-baselining). Out dirs use the standing SHORT-name
    # convention (tmp/t114-<short3>): the parity-run-path anchor 'run-\d+/' is
    # cut by the 120-col pane when the out-dir name is longer (measured this
    # session — an out dir 2 chars longer moved the cut INSIDE the anchor and
    # surfaced a false candidate). Private-tmux prefix + BOTH rail kill
    # switches + HERDR_*/detection-env scrubs (the I112/I113 caps law).
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    ok=1
    run_leg() {
      s="$1"; short=$(printf '%s' "$s" | cut -c1-3); out="tmp/t114-$short"
      TM=$(mktemp -d /tmp/t114tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      rm -rf "$out"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "$out" >"/tmp/t114-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      verdict=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
        s = ARGV[0]; ec = Integer(ARGV[1])
        wrap = ["+ of 2100 lines]", "-"].freeze
        j = JSON.parse(File.read("tmp/t114-#{s[0,3]}/summary.json"))
        abort "rig_failure=#{j["rig_failure"].inspect}" unless j["rig_failure"].nil?
        cand = j["candidates"] || []
        if s == "s5_bash_truncation"
          extra = cand - wrap
          ok = ec <= 1 && extra.empty? && !cand.any? { |c| c.include?("\u2580\u2580\u2588") }
        else
          ok = ec == 0 && cand.empty?
        end
        puts "#{s} ec=#{ec} ok=#{ok} candidates=#{cand.inspect}"
      ' "$s" "$ec" 2>&1) || ok=0
      echo "$verdict"
      case "$verdict" in
        *"ok=true"*) ;;
        *) ok=0; tail -5 "/tmp/t114-$short.log";;
      esac
      rm -rf "$out"
    }
    for s in s1_text_turn s2_tool_turn s3_tool_turn_files s4_bash_variants s5_bash_truncation s6_long_calls s7_compaction s8_zero_usage_compaction s9_startup_help s10_editor_wrap s16_resize_wrap; do
      run_leg "$s"
    done
    run_leg s9_startup_help
    run_leg s9_startup_help
    [ "$ok" -eq 1 ] || { echo "FAIL battery-sweep: a leg red (candidates above; the standing lane-seat s9-depth and wire-path classes judge by canonical-path re-prove — never amend a frozen gate)"; exit 1; }
    echo "BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only"
  expect:
    exit_code: 0
    stdout_match: BATTERY_SWEEP_OK
- id: wire-golden
  ac: AC4
  timeout: 600
  cmd: |
    # Carried from I111's frozen fence (all four literals re-verified
    # byte-exact cold at 7ce2928 this session — the BODY literal is the
    # canonical-cwd repos/tart measurement per the I105 F9 adjudication;
    # the lane-seat BODY judges by the same-path swap; era-swapped + the
    # TART_IMAGE_PROTOCOL rail var amended in by script). Private-tmux prefix.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t114tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
        V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t114-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t114-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -rjson -rdigest -e '
    lines = File.readlines("tmp/t114-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t114-wire/run-1/sandbox", "<SBX>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t114-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=1497b89357e8465ae958432c9ff3cdee1bed0100ca7398bd2389d9f55b9de8dd$' || { echo "FAIL wire-golden: message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t114sg.XXXXXX)
    cat > "$S/sg.rb" <<'RUBY'
        require "tart"
        require "tmpdir"
        require "json"
        require "digest"
        FakeMsg = Struct.new(:role, :attrs) do def to_h = attrs end
        VOLATILE = %w[id parentId timestamp parentSession cwd firstKeptEntryId].freeze
        normalize = lambda do |obj|
          case obj
          when Hash then obj.each_with_object({}) { |(k, v), h| h[k] = VOLATILE.include?(k) && !v.nil? ? "<#{k}>" : normalize.call(v) }
          when Array then obj.map { |v| normalize.call(v) }
          else obj
          end
        end
        digest_lines = lambda { |path| Digest::SHA256.hexdigest(File.readlines(path).map { |l| JSON.generate(normalize.call(JSON.parse(l))) }.join("\n")) }
        out = {}
        Dir.mktmpdir do |dir|
          root = File.join(dir, "agent")
          plain = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
          plain.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
          plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
          plain.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
          plain.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
          rec = Tart::Agent::Session::Recorder.new(cwd: dir, root: root)
          rec.append_message(FakeMsg.new(:user, {role: "user", content: "list the files"}))
          rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: nil, tool_calls: [{id: "call_1", name: "ls", arguments: {path: "."}}]}))
          rec.append_message(FakeMsg.new(:tool, {role: "tool", tool_call_id: "call_1", content: "fixture.txt"}))
          rec.append_message(FakeMsg.new(:assistant, {role: "assistant", content: "the listing is above"}))
          rec.append_bash_execution(Tart::Agent::Session.bash_execution_message(command: "echo hi", output: "hi", exit_code: 0, cancelled: false, truncated: false, full_output_path: nil))
          rec.append_compaction(summary: "Earlier turns summarized.", first_kept_entry_id: nil, tokens_before: 15, details: "auto")
          forked = Tart::Agent::Session::Recorder.new(cwd: dir, root: root, parent_session: rec.path)
          forked.append_message(FakeMsg.new(:user, {role: "user", content: "after the fork"}))
          out[:plain] = digest_lines.call(plain.path)
          out[:plain_context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(plain.path)))
          out[:plain_roles] = Tart::Agent::Session.context_messages(plain.path).map { |m| m[:role] }.inspect
          out[:primary] = digest_lines.call(rec.path)
          out[:forked] = digest_lines.call(forked.path)
          out[:context] = Digest::SHA256.hexdigest(JSON.generate(Tart::Agent::Session.context_messages(rec.path)))
          out[:fork_roles] = Tart::Agent::Session.context_messages(forked.path).map { |m| m[:role] }.inspect
        end
        want = {plain: "928183de7736e9ad59237d6eb4bf7eb0215f8933ac1e1c2c4d8cb0e61ca38728", plain_context: "d3c1574f049f9688309656a21d42100e32b0203025f77f8afbed70819cb228ee", plain_roles: "[:user, :assistant, :tool, :assistant]", primary: "cb29e42e1ba9ecc29e28ce3d833e68fbd8f17ddfa2700b02b1b6bd98b24baa29", forked: "3a5f6d606f5952fd2e0e25bf085d442c386d18bb0d60a4bdd7c43b04b203ae8d", context: "f75f99b4516b3e69f41d847bb5266d7cac897e3fd320190f588d83e26497a029", fork_roles: "[:user, :user]"}
        bad = want.keys.select { |k| out[k] != want[k] }
        abort "session bytes moved: #{bad.inspect}" unless bad.empty?
        puts "SESSION_GOLDEN_OK"
    RUBY
    sgout=$(env -u BUNDLE_GEMFILE bundle exec ruby -Ilib "$S/sg.rb" 2>&1); sgec=$?
    rm -rf "$S"
    printf '%s\n' "$sgout" | tail -2
    [ "$sgec" -eq 0 ] || { echo "FAIL wire-golden: session-golden probe ec=$sgec"; exit 1; }
    printf '%s\n' "$sgout" | grep -q 'SESSION_GOLDEN_OK' || { echo "FAIL wire-golden: session sentinel"; exit 1; }
    echo "WIRE_GOLDEN_OK body+tools+params+session=exact"
  expect:
    exit_code: 0
    stdout_match: WIRE_GOLDEN_OK
- id: suite-par
  ac: AC4
  timeout: 1200
  cmd: |
    # PARALLEL-ONLY (the owner law; serial retired). Membership
    # self-derivation: want = 1736 + new. 1736 = the 3f3ab9d base membership
    # (fresh session fact, re-measured cold under this gate at freeze time);
    # new = the declared repin-token pin defs in test/oracle_repin_test.rb
    # (existence-guarded; 0 at base, verified cold) -> want=1736 at base,
    # 1736+new delivered. oracle_bin_test.rb edits are strictly 1:1 (the
    # scope gate holds its def count at 6) so re-seating never moves
    # membership. Assertion counts vary — NEVER pinned. No serial leg, no
    # -W0, no retry belt: any red is fatal (itemize-and-defend). The fork
    # override is set FIRST; the Gemfile.lock override-heal is tolerated BY
    # NAME at the scope gate, never committed. Measurement prefix per the
    # I112/I113 digests (PATH mise-shim scrub + TART_* env scrub minus the
    # exempt pair).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    new=0
    if [ -f test/oracle_repin_test.rb ]; then
      n=$(grep -cE 'def test_[a-z_]*repin' test/oracle_repin_test.rb 2>/dev/null || true)
      [ -n "$n" ] || n=0
      new=$((new + n))
    fi
    want=$((1736 + new))
    arm=absent
    [ "$new" -gt 0 ] && arm=delivered
    echo "ARM=$arm new=$new want=$want"
    ck_dir=${T114_CACHE:-$PWD/t114cache}
    mkdir -p "$ck_dir"
    ck_key() { printf '%s.%s.%s' "$(git rev-parse HEAD)" "$(git status --porcelain | grep -vE '^\?\? t[0-9]' | shasum -a 256 | cut -c1-16)" "$1"; }
    if [ "$arm" = absent ]; then
      ck_k=$(ck_key par-a1); ck_t="$ck_dir/$ck_k.log"; ck_e="$ck_dir/$ck_k.ec"
      if [ -s "$ck_t" ] && [ -f "$ck_e" ]; then
        echo "CACHE_HIT key=$ck_k"
        pout=$(cat "$ck_t"); pec=$(cat "$ck_e")
      else
        echo "CACHE_MISS key=$ck_k"
        env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > "$ck_t" 2>&1
        pec=$?
        echo "$pec" > "$ck_e"
        pout=$(cat "$ck_t")
      fi
    else
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t114-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t114-sp-par.log)
    fi
    printf '%s\n' "$pout" | grep -E '^PARALLEL|^COVERAGE'
    [ "$pec" -eq 0 ] || { echo "FAIL suite-par: parallel leg ec=$pec"; printf '%s\n' "$pout" | tail -5; exit 1; }
    printf '%s\n' "$pout" | grep -q "^PARALLEL_OK runs=$want " || { echo "FAIL suite-par: parallel runs drift (want $want)"; exit 1; }
    printf '%s\n' "$pout" | grep -q 'failures=0 errors=0 skips=5 ' || { echo "FAIL suite-par: parallel F/E/S drift"; exit 1; }
    printf '%s\n' "$pout" | grep -q "^COVERAGE_OK runs=$want enum=$want$" || { echo "FAIL suite-par: coverage audit literal"; exit 1; }
    pw=$(printf '%s\n' "$pout" | sed -n 's/^PARALLEL_OK .*wall=\([0-9]*\)\.[0-9]*s$/\1/p')
    [ -n "$pw" ] || { echo "FAIL suite-par: no PARALLEL wall literal"; exit 1; }
    echo "PARALLEL_LEG runner_wall=${pw}s (budget 150s)"
    [ "$pw" -le 150 ] || { echo "FAIL suite-par: parallel wall ${pw}s exceeds 150s"; exit 1; }
    echo "SUITE_PAR_OK arm=$arm want=$want parallel_wall=${pw}s"
  expect:
    exit_code: 0
    stdout_match: SUITE_PAR_OK
- id: fast-llm-frozen
  ac: AC5
  timeout: 120
  cmd: |
    # ENTRY 2's surface, frozen HERE (the plan: the fast-llm 13-digest table
    # moves ONLY in ENTRY 2 — this iteration leaves the gem, its
    # FROZEN_DIGESTS table, and the wire capture fixtures byte-held; the
    # drift report's wire census is the measured basis). GREEN at both
    # arms. All paths absolute (any-seat law).
    S=/Users/eric/architect/spaces/20261009-pi-port
    FL=$S/repos/fast-llm
    fail() { echo "FAIL fast-llm-frozen: $1"; exit 1; }
    [ "$(git -C "$FL" rev-parse HEAD)" = "ff11267cc6da7459808d76372df58bdb96eb8fdf" ] || fail "fast-llm HEAD moved (ENTRY 2's base)"
    [ -z "$(git -C "$FL" status --porcelain -uno)" ] || fail "repos/fast-llm tracked tree dirty: $(printf '%s' "$(git -C "$FL" status --porcelain -uno)" | head -3)"
    sha=$(shasum -a 256 "$FL/gems/completions/spec/fast/completions/wire_parity_spec.rb" | cut -d' ' -f1)
    [ "$sha" = "8f6a5cbe1bb59a6128b190d95ac923a922f08fb97f52caf18679e623bba82074" ] || fail "the FROZEN_DIGESTS table moved ($sha)"
    d=$(find "$FL/gems/completions/spec/fixtures/wire" -type f -exec shasum -a 256 {} + | sort -k2 | shasum -a 256 | cut -d' ' -f1)
    [ "$d" = "a97ed89c0aece086c93dde822d5d7cab2dd38072b25364a5db14efa35bb901b0" ] || fail "the wire capture fixtures moved ($d)"
    echo "FAST_LLM_FROZEN_OK head=ff11267 frozen_digests=byte-held fixtures=byte-held"
  expect:
    exit_code: 0
    stdout_match: FAST_LLM_FROZEN_OK
- id: scope
  ac: AC6
  timeout: 120
  cmd: |
    # The touch-set + frozen-neighbor guard. Base (*) arm: porcelain
    # tolerance = ONLY the standing Gemfile.lock override-heal class + the
    # ^t[0-9] scratch caches (prefix-stripped matching — the I109-verdict
    # F-C corrective: the git status prefix is stripped BEFORE the
    # tolerance/exclusion match). Lane arm: every porcelain path is
    # additionally INSIDE the 5-path frozen touch set. The 17-file
    # frozen-neighbor sha table byte-held at BOTH arms (every sha generated
    # programmatically at 3f3ab9d — never re-typed): the MOTD renderer + its
    # three interpolating test files (the constant moves, the consumers
    # never), version.rb, the rig registry, and the 11 battery scenarios.
    # oracle_bin_test.rb is IN the touch set but its def count is held at 6
    # (the 1:1 re-seating law the suite gate's membership arithmetic
    # depends on). repos outside tart stay clean (-uno) — repos/pi's full
    # retirement guard lives in oracle-pins, fast-llm's in fast-llm-frozen.
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL scope: $1"; exit 1; }
    touch_set="lib/tart/identity.rb gems/tui-split-rig/lib/tui_split_rig/runner.rb gems/tui-split-rig/test/oracle_bin_test.rb test/oracle_repin_test.rb CHANGELOG.md"
    stat_tmp=$(mktemp /tmp/t114scope.XXXXXX)
    git status --porcelain | grep -vE '^\?\? t[0-9]' > "$stat_tmp" || true
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      p=$(printf '%s' "$line" | sed -E 's/^...//')
      [ "$p" = "Gemfile.lock" ] && continue
      hit=0
      for t in $touch_set; do [ "$p" = "$t" ] && hit=1; done
      [ "$hit" -eq 1 ] || fail "porcelain path outside the frozen touch set: $line"
    done < "$stat_tmp"
    rm -f "$stat_tmp"
    n=$(grep -c 'def test_' gems/tui-split-rig/test/oracle_bin_test.rb)
    [ "$n" = "6" ] || fail "oracle_bin_test.rb def count moved ($n != 6 — re-seating is strictly 1:1; the suite gate's want=1736+new arithmetic depends on it)"
    hold() {
      want=$1; shift
      for f in "$@"; do
        got=$(shasum -a 256 "$f" | cut -d' ' -f1)
        [ "$got" = "$want" ] || fail "frozen neighbor moved: $f ($got != $want)"
      done
    }
    hold 1fbf284bf87c372eedd1df005d3140102a1eadb2b94ffd82b69df6b3f10addc5 lib/tart/render/motd.rb
    hold a4c07b40794f18dab0ffce09b32a703bbc2227703fb7cda34a28ba362e5d8b36 test/render/motd_test.rb
    hold 4ebb2b1d5d67f13fe2aacf708f94906354443a8cbee68f15732fe26728dee732 test/chat_test.rb
    hold 86aeb0b9144678db2a23af26ccbb918d136abc185a6ceaea123dd2898b4bd496 test/identity_test.rb
    hold 6b355675beb51f3d00270b37bd39f5cdee5365383ecda01c213545aa9f96f449 lib/tart/version.rb
    hold c28516b5a6d6097656f8db9eaf89b566b4a9c87d09bbf0a1eb91cc3730b1acea gems/tui-split-rig/registry.yml
    hold 4d082d92ebb7da09f988e2f981679c0acdd18dea0c0ad5d7e8d9a73400423992 gems/tui-split-rig/scenarios/s1_text_turn.yml
    hold 53195070315883cbfc8912ade9d39bbce6c1744f45796197f757b7054ddea51c gems/tui-split-rig/scenarios/s2_tool_turn.yml
    hold 879f8ec7f5cb99e47f072f7fce48116fa081476f56766083153ccd08f414b21e gems/tui-split-rig/scenarios/s3_tool_turn_files.yml
    hold a87382424b79b1a6342a039c749d99e671a30806abc460cad20b684807087245 gems/tui-split-rig/scenarios/s4_bash_variants.yml
    hold a3adc8b02eed302b9c599bfff0592420c36b5695e664547184bb727ffd1ce236 gems/tui-split-rig/scenarios/s5_bash_truncation.yml
    hold eaad233c8e1ac69ae5e58081ce419852da86679efa2aefd5d23aa57cc83867d8 gems/tui-split-rig/scenarios/s6_long_calls.yml
    hold 492a99fc810fee82999e020f386052ccd8e5646574427d200594aade750678e9 gems/tui-split-rig/scenarios/s7_compaction.yml
    hold 6b75aceea2dff16d7b65d9fa4d296cb34332ef8bfd431184cea133dc82f099a1 gems/tui-split-rig/scenarios/s8_zero_usage_compaction.yml
    hold 6689f21ad03a26e727038c08897d44e7278f3e2c45e4de7d60d1b24609fe8fc3 gems/tui-split-rig/scenarios/s9_startup_help.yml
    hold 979d074a7db05d2ca3ddf5da31c359fd97af0295ecc74f72fe72a6ac18045e35 gems/tui-split-rig/scenarios/s10_editor_wrap.yml
    hold 93fec84f39988bc89f90daac3567ea422f9e5148d0f9ea780675bc6d45b8d77c gems/tui-split-rig/scenarios/s16_resize_wrap.yml
    for r in pi fast-llm pi-extensions RatatuiRuby; do
      [ -z "$(git -C "$S/repos/$r" status --porcelain -uno)" ] || fail "repos/$r tracked tree dirty (outside this lane's scope)"
    done
    echo "SCOPE_OK touch_set=5 neighbors=17 oracle_bin_defs=6 outside_repos=clean"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: rulings-record
  ac: AC6
  timeout: 120
  cmd: |
    # The two OWNER RULINGS as recorded facts (the plan's standing context,
    # ratified 2026-11-23): LaTeX rendering is GATED — a sanctioned deviation
    # reopened on owner pain, NEVER a work item here — and the named backlog
    # residue (the marked-cjk-friendly bare-URL CJK stop, the image
    # client-side dimension sniffing, the I112 D-0.1 height-cap gap) is
    # measured-zero and NOT in this plan. This gate is a PRESENCE TRIPWIRE
    # on the builder report (the proof is the judge reading the report + the
    # verdict); declared-RED at base (the report is the builder's
    # deliverable).
    S=/Users/eric/architect/spaces/20261009-pi-port
    R="$S/build/I114-oracle-repin-core/report.md"
    fail() { echo "FAIL rulings-record: $1"; exit 1; }
    [ -f "$R" ] || fail "no report.md at build/I114-oracle-repin-core/ (the builder's raw-evidence report)"
    grep -qi 'latex' "$R" || fail "the GATED LaTeX ruling is not recorded in the report"
    grep -qi 'gated' "$R" || fail "the GATED token (the ruling's shape: gated, never built here) is absent"
    grep -qi 'owner pain' "$R" || fail "the reopen condition (owner pain) is absent"
    grep -qi 'cjk' "$R" || fail "the marked-cjk-friendly backlog row is absent"
    grep -q '727-738\|sniff' "$R" || fail "the image dimension-sniffing backlog row is absent"
    grep -qi 'd-0\.1\|height-cap' "$R" || fail "the I112 D-0.1 height-cap backlog row is absent"
    grep -q 'STATUS: COMPLETE' "$R" || fail "no STATUS: COMPLETE line"
    echo "RULINGS_RECORD_OK latex=gated backlog=3rows status=complete"
  expect:
    exit_code: 0
    stdout_match: RULINGS_RECORD_OK
```

## Builder Prompt

### core

# Lane `core` — I114 oracle-repin (pi-1.6-repin plan ENTRY 1 — execute the ratified REPIN)

You are the builder for lane `core`, iteration `oracle-repin` (I114), repo `tart`.
THE AUTHORITATIVE FROZEN CONTRACT is `architecture/I114-oracle-repin.md` in the space
repo: its Grounds, Specification, and Acceptance Criteria (6 prose ACs + the 8-gate
frozen ```gates block with its rehearsal declarations: 6 GREEN / 2 declared-RED).
READ THE WHOLE FILE before doing anything. Where this header and the arch file
differ, THE ARCH FILE WINS.

**THE REPIN LETTER (binding):** the owner RATIFIED the I113 spike's REPIN
recommendation — this iteration moves the parity oracle v1.1.0 → v1.6.0 and NOTHING
else. The drift report (`build/I113-pi-1.6-repin-feasibility-core/drift-report.md`)
is the grounds of record — never re-litigate it. The NOT-work list is CLOSED: the 4
ALREADY-PORTED rows, the s5 environmental wrap pair, tart's own wire/session
goldens (they pin TART's bytes), session format, validation shapes, pi-extensions,
the whole deviations ledger — NONE of it is work here. **LaTeX rendering is GATED
by owner ruling: recorded as a sanctioned deviation (reopen on owner pain), NEVER
built.** The backlog residue (CJK stop, image sniffing, the I112 D-0.1 height-cap
gap) is measured-zero, NOT in this plan. NO feature work rides here — the gem table
is ENTRY 2's, print/summarize/grep/resume are ENTRY 3/4's.

**May touch (the lane's whole frozen write surface — 5 paths):**
- `lib/tart/identity.rb` (the ORACLE_VERSION constant bump)
- `gems/tui-split-rig/lib/tui_split_rig/runner.rb` (the default-oracle promotion)
- `gems/tui-split-rig/test/oracle_bin_test.rb` (strictly 1:1 re-seating, def count 6)
- `test/oracle_repin_test.rb` (NEW — the hard-literal pins, every def name carries
  the token `repin`)
- `CHANGELOG.md` (the Unreleased entry)
- gitignored scratch only: `repos/tart/tmp/t114-*`, `/tmp/t114*`

**Must not touch:** everything else in repos/tart — ESPECIALLY the constant's
consumers, byte-held by the frozen scope gate (`lib/tart/render/motd.rb`,
`test/render/motd_test.rb`, `test/chat_test.rb`, `test/identity_test.rb` — they
interpolate the constant; the constant moves, the consumers never),
`lib/tart/version.rb`, `gems/tui-split-rig/registry.yml`, the scenario files, the
wire/session golden literals, the frozen deviations ledger. **repos/pi: EVERYTHING**
— the retirement is byte-stable (HEAD `oracle-v1.1.0` @ `abe508e1b`, branch
`oracle-v1.6.0` = `faac58588` local-only, local `main` `f1b2e77f5`, the I67 v1.1.0
dist 1070 files byte-held); NEVER build inside repos/pi; NEVER push, no `gh` writes.
**repos/fast-llm: EVERYTHING** (ENTRY 2's surface — the FROZEN_DIGESTS table +
fixtures are read-only). pi-extensions + the RatatuiRuby fork: untouched.

**The promoted oracle (already built; the I113 candidate):** the git worktree
`build/pi-oracle-v1.6.0/` on branch `oracle-v1.6.0` = tag v1.6.0, built
`packages/coding-agent/dist/bundle/cli.js` reporting `1.6.0` — verify with
`env -u PI_PACKAGE_DIR node <cli.js> --version` (the I67 PI_PACKAGE_DIR hazard:
strip it on EVERY direct oracle exec). If the dist is broken, rebuild IN THE
WORKTREE ONLY (`npm ci` then `npm run build`). The rig's default resolution is
PROMOTED to this worktree; the retired repos/pi clone becomes flag/env-only
(`--pi-bin` / `TUI_SPLIT_RIG_PI_BIN`).

**Measured spec-time facts you must reproduce (Grounds §3):** the battery at base
(s1–s10 + s16 all ec=0 EXCEPT s5's recorded both-arms wrap pair
`["+ of 2100 lines]", "-"]`; 13 legs wall ~74 s); wire goldens byte-exact
(BODY `25b2d9e9…` / TOOLS `af3bf2d7…` / params `d4cc39c6…` / SESSION_GOLDEN_OK);
suite `PARALLEL_OK runs=1736 … failures=0 errors=0 skips=5` + `COVERAGE_OK
1736/1736`; s16 vs the candidate = banner pair ONLY; **out dirs use the SHORT
name convention (`tmp/t114-<short3>`) — a 2-char-longer name moved the 120-col
pane cut inside the parity-run-path anchor `run-\d+/` and surfaced a FALSE
candidate this session**; the s9 repetition law (3 cold runs — the I113 judge-side
transient finding). The lane-worktree resolution derivation (git-common-dir →
canonical checkout → space root → the worktree) must resolve from a LANE-shaped
seat too — measure it before declaring done.

**Hazards (the standing classes):** HERDR_* scrub + the detection-env V-scrub +
BOTH rail kill switches (`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) on every
rig-bearing leg; private `TMUX_TMPDIR` per leg, kill the server after; `-u
BUNDLE_GEMFILE` always; the fork override preamble
(`bundle config set --local local.ratatui_ruby <space>/repos/RatatuiRuby`) before
rig + suite legs; the gate runner is **/bin/sh — no bashisms** in anything you
author; rig legs run at the canonical `repos/tart` cwd (the I105-F9 law) — the
lane-seat s9-depth and wire same-path classes are judge-cured standing classes,
NEVER amend a frozen gate; after every scripted patch VERIFY hit-counts and
re-parse (the string-literal authoring hazard); re-seating is strictly 1:1 (def
count 6 in oracle_bin_test.rb — the suite gate's `want=1736+new` arithmetic
depends on it); parallel-only suite (never `-W0`, never serial).

**Report + status:** write your raw evidence (commands, exit codes, the battery
table, the resolution before/after, the pin defs, the CHANGELOG diff) verbatim to
`build/I114-oracle-repin-core/report.md`; RECORD the two owner rulings as named
rows (LaTeX GATED — reopen on owner pain, never built; the backlog residue:
CJK stop / image sniffing / D-0.1 height-cap — measured-zero); end with a STATUS
line (`STATUS: COMPLETE` / `STATUS: BLOCKED — <reason>`) and a PHASE 0 section
listing any disagreement with this spec (or "PHASE 0: none"). You NEVER commit;
the judge's post-flight `git -C <worktree> log <base>..` is the proof.

---

The frozen Specification for this lane follows, verbatim (headings downshifted one
level):

## Specification — I114 oracle-repin (pi-1.6-repin plan ENTRY 1)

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

---

(Report path: `build/I114-oracle-repin-core/report.md` — the deliverable record the
frozen `rulings-record` gate tripwires; the deliverable PROPER is the repin itself,
gated by the frozen battery.)

## Builder Report

### core

# I114 oracle-repin — lane `core` builder report (raw evidence)

Repo tart, base `3f3ab9d0` on `project/ratatui-event-fd-seam`, lane worktree
`build/I114-oracle-repin-core/wt` (branch `lane/I114-oracle-repin-core`). All runs
below executed from the lane worktree cwd unless stated. No git writes anywhere
(no commit/add/branch/reset/checkout); the judge's post-flight
`git -C <wt> log 3f3ab9d..` is the landing proof.

## PHASE 0 — plan + spec-vs-reality check

Plan:
1. Reproduce the spec-time base facts at this seat (the frozen gate bodies, run
   verbatim pre-change): oracle-pins, fast-llm-frozen, battery-sweep (base arm:
   default oracle = the retired repos/pi clone), wire-golden, suite-par (want
   1736). Declared-RED pair (repin-state, rulings-record) not run pre-change —
   their RED lines are the rehearsal record.
2. Land the 5-path repin: identity.rb constant bump; runner.rb default-arm
   promotion (git-common-dir → canonical checkout → space root →
   `build/pi-oracle-v1.6.0`); oracle_bin_test.rb 1:1 re-seat; NEW
   test/oracle_repin_test.rb hard-literal pins; CHANGELOG Unreleased entry.
3. Re-run the full 8-gate frozen fence at the delivered arm + the resolution
   before/after probes at both seats + the lane-shaped-seat derivation
   measurement.
4. Record the two owner rulings as named rows (below); STATUS line last.

Spec-vs-reality checks performed (all verified before any edit):
- Gate sources: the 8 frozen `cmd` bodies round-tripped byte-identical from
  `architecture/I114-oracle-repin.md`'s ```gates fence against the spec
  session's `/tmp/t114/gates-src/*.cmd` (programmatic compare; the only delta
  was the file-final newline — 8/8 ROUNDTRIP_OK after accounting for it).
- Candidate worktree: `build/pi-oracle-v1.6.0` on branch `oracle-v1.6.0` @
  `faac585884ae2c013a6b1400f3e9e77f10b34bac`; built cli.js boots `1.6.0` with
  `PI_PACKAGE_DIR` stripped; `packages/coding-agent/package.json:3` = `"version": "1.6.0"` (the
  cite the identity comment must carry).
- Retired clone: repos/pi on `oracle-v1.1.0`, tracked tree clean, dist = 1070
  files (census re-measured), boots `1.1.0`.
- Pre-change resolution probe (`TuiSplitRig.resolve_pi_bin(env: {})`):
  canonical seat → `/Users/eric/architect/spaces/20261009-pi-port/repos/pi/packages/coding-agent/dist/bundle/cli.js`;
  lane worktree seat → same path (the git-common-dir fallback works from the
  lane seat today).
- `pi_root_for` has ZERO callers outside runner.rb (grep over gems/ lib/ test/
  bin/ bench/) — retiring it breaks nothing.
- `oracle_available?` consumers: only the rig tests' skip guards
  (oracle_bin_test.rb:18, scenario_test.rb:11) — semantics preserved by
  construction.

PHASE 0 disagreements with the spec: NONE blocking. One recorded judgment call:
- `gems/tui-split-rig/test/oracle_bin_test.rb` def
  `test_oracle_bin_pinned_clone_reports_version_1_1_0` carries the stale
  version literal IN ITS NAME. The spec says "the version assert becomes
  `"1.6.0"`" and pins only (a) def count 6 and (b) no def name carrying the
  `repin` token. Asserting 1.6.0 under a name saying `1_1_0` would be a lying
  name; I rename it `test_oracle_bin_pinned_clone_reports_version_1_6_0` —
  strictly 1:1 (6 defs → 6 defs, no repin token added), so the suite gate's
  membership arithmetic is untouched. Flagged here so the judge sees it was a
  deliberate, gate-compatible choice, not drift.

## The two owner rulings (recorded as named facts)

- **LaTeX rendering — GATED (owner ruling, 2026-11-23).** Sanctioned deviation:
  pi v1.6.0 renders LaTeX (`packages/tui/src/latex.ts` exists at the promoted
  tag); tart does not. The ruling RECORDS it as gated — NEVER built in this
  plan or later entries of the pi-1.6-repin program — with the reopen condition
  **owner pain** (the I13 streaming-markdown-cut precedent: recorded in the
  verdict, reopened only when the owner feels the absence). Nothing in this
  iteration touches, ports, or stubs LaTeX.
- **Backlog residue — measured-zero, NOT in this plan.** Three named rows,
  priced by the owner, each measured zero-divergence-cost today, each NOT work
  here (no feature rides on the repin): (1) the `marked-cjk-friendly` bare-URL
  CJK punctuation stop (pi markdown.ts:15); (2) image client-side dimension
  sniffing for jpeg/gif/webp (pi terminal-image.ts:727-738); (3) the I112 D-0.1
  ≈30-row height-cap gap (survived both I112 decisions).

## Pre-change base-arm verification (the spec-time facts, re-measured here)

Gate sources used verbatim from the spec session's `/tmp/t114/gates-src/*.cmd`
(8/8 ROUNDTRIP_OK against the frozen fence, verified above).

### Canonical seat (`repos/tart` cwd, base `3f3ab9d0` — untouched tree)

```
=== GATE oracle-pins (base arm) ===
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
ec=0
=== GATE fast-llm-frozen (base arm) ===
FAST_LLM_FROZEN_OK head=ff11267 frozen_digests=byte-held fixtures=byte-held
ec=0
=== GATE scope (base arm) ===
SCOPE_OK touch_set=5 neighbors=17 oracle_bin_defs=6 outside_repos=clean
ec=0
=== GATE repin-state (base arm) ===
FAIL repin-state: Identity::ORACLE_VERSION is not the promoted 1.6.0 (identity.rb:31 — still the retired pin)
ec=1
```
(repin-state RED with its clean discriminating line — the declared rehearsal state)

Base battery, canonical seat (the Grounds §3 fact, reproduced):
```
s1_text_turn ec=0 ok=true candidates=[]
s2_tool_turn ec=0 ok=true candidates=[]
s3_tool_turn_files ec=0 ok=true candidates=[]
s4_bash_variants ec=0 ok=true candidates=[]
s5_bash_truncation ec=1 ok=true candidates=["+ of 2100 lines]", "-"]
s6_long_calls ec=0 ok=true candidates=[]
s7_compaction ec=0 ok=true candidates=[]
s8_zero_usage_compaction ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
s10_editor_wrap ec=0 ok=true candidates=[]
s16_resize_wrap ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only
ec=0
```
(post-gate canonical porcelain: only the standing untracked `t10Xcache/` scratch)

Base wire goldens, canonical seat:
```
BODY=25b2d9e90c9bbb6f0b359897629a953f66313fc79944c076ed2cb6eab80c1ced
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
SESSION_GOLDEN_OK
WIRE_GOLDEN_OK body+tools+params+session=exact
ec=0
```

Base suite, canonical seat (the gate's designed base-arm cache keyed on
HEAD+porcelain — the spec session's fresh cold run, reproduced verbatim):
```
ARM=absent new=0 want=1736
CACHE_HIT key=3f3ab9d0c1aa139b9f4b5f8f99df31eaade773a2.e3b0c44298fc1c14.par-a1
COVERAGE_OK runs=1736 enum=1736
PARALLEL_OK runs=1736 assertions=12660 failures=0 errors=0 skips=5 workers=8 wall=88.8s
PARALLEL_LEG runner_wall=88s (budget 150s)
SUITE_PAR_OK arm=absent want=1736 parallel_wall=88s
ec=0
```

### Lane worktree seat (`build/I114-oracle-repin-core/wt` cwd, base `3f3ab9d0`)

Lane-seat base battery (run FIRST, from the lane seat): s1–s8, s10 clean;
s5 = exactly the recorded both-arms wrap pair `"["+ of 2100 lines]", "-"]`;
**s9 fired the hint-row pair `["- ctrl+g for external editor", "+"]` on 3/3
runs and s16 surfaced the absolute-path candidates
(`-…/wt…` / `+…/wt/tm…`)** — both are the arch file's named standing lane-seat
classes ("the s9 depth artifact, the wire same-path swap … judge by
canonical-path re-prove, never amend a frozen gate"). The lane seat's
`build/I114-oracle-repin-core/wt/tmp/…` out-dir prefix is far longer than the
canonical `repos/tart/tmp/…` one, moving the 120-col pane cut (the same
path-length mechanism as the digest's out-dir-name finding). Adjudicated per
the standing law by the canonical-seat re-prove above: clean. Raw lane-seat
leg table:
```
s1_text_turn ec=0 ok=true candidates=[]
s2_tool_turn ec=0 ok=true candidates=[]
s3_tool_turn_files ec=0 ok=true candidates=[]
s4_bash_variants ec=0 ok=true candidates=[]
s5_bash_truncation ec=1 ok=true candidates=["+ of 2100 lines]", "-"]
s6_long_calls ec=0 ok=true candidates=[]
s7_compaction ec=0 ok=true candidates=[]
s8_zero_usage_compaction ec=0 ok=true candidates=[]
s9_startup_help ec=1 ok=false candidates=["- ctrl+g for external editor", "+"]   (3/3 runs, identical pair)
s10_editor_wrap ec=0 ok=true candidates=[]
s16_resize_wrap ec=1 ok=false candidates=["-/Users/…/wt…", "+/Users/…/wt/tm…"]  (lane-seat path-length class)
s9_startup_help ec=1 ok=false   s9_startup_help ec=1 ok=false
FAIL battery-sweep: a leg red …
ec=1
```

Pre-change resolution probes (the BEFORE arm of the before/after record):
```
canonical seat: env -u BUNDLE_GEMFILE ruby -I gems/tui-split-rig/lib \
  -e 'require "tui_split_rig"; print TuiSplitRig.resolve_pi_bin(env: {})'
→ /Users/eric/architect/spaces/20261009-pi-port/repos/pi/packages/coding-agent/dist/bundle/cli.js
lane worktree seat: same command →
→ /Users/eric/architect/spaces/20261009-pi-port/repos/pi/packages/coding-agent/dist/bundle/cli.js
```
(both seats resolve the retired clone today — the git-common-dir fallback
already carries the lane seat to the canonical derivation, as designed)

PHASE 0 note EXTENDED (the re-seat def names): besides the version def (renamed
`…version_1_6_0`), the other four moved-literal def names are re-seated to
accurate names (`…_worktree_default`, `…_missing_worktree_…`,
`…_promoted_worktree_cli`, `…_symlinks_pi_into_the_promoted_worktree`); the
remaining def keeps its name. Def count 6 → 6, no `repin` token anywhere in
the file — the suite gate's membership arithmetic is untouched. The missing-
error test keeps its shape (message still names
`packages/coding-agent/dist/bundle/cli.js`).


## The repin landed (the 5-path change set)

Post-edit porcelain at the lane worktree (exactly the frozen touch set):
```
 M CHANGELOG.md
 M gems/tui-split-rig/lib/tui_split_rig/runner.rb
 M gems/tui-split-rig/test/oracle_bin_test.rb
 M lib/tart/identity.rb
?? test/oracle_repin_test.rb
```
Hit-count verification after the scripted patches (the string-literal hazard law):
```
ruby -c runner.rb / identity.rb / oracle_bin_test.rb / oracle_repin_test.rb → Syntax OK ×4
pi_root_for hits in runner.rb: 0 (retired with the pin)
def count oracle_bin_test.rb: 6 (1:1 re-seat held)
'repin' hits in oracle_bin_test.rb: 0 (the membership family lives only in the pin file)
repin-token pin defs: grep -cE 'def test_[a-z_]*repin' test/oracle_repin_test.rb → 3
'"1.6.0"' lines in test/oracle_repin_test.rb → 2 (assert literal + MOTD-row literal)
```

Standalone seam runs (oracle_available? true — no skips):
```
ruby -Ilib -Igems/tui-split-rig/lib gems/tui-split-rig/test/oracle_bin_test.rb
→ 6 runs, 17 assertions, 0 failures, 0 errors, 0 skips
ruby -Ilib test/oracle_repin_test.rb
→ 3 runs, 7 assertions, 0 failures, 0 errors, 0 skips
```

Resolution AFTER probes (the AFTER arm of the before/after record):
```
canonical seat (canonical rig = still the base tree pre-landing):
→ /Users/eric/architect/spaces/20261009-pi-port/repos/pi/packages/coding-agent/dist/bundle/cli.js
lane worktree seat (the delivered rig):
→ /Users/eric/architect/spaces/20261009-pi-port/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js
TuiSplitRig.oracle_worktree_for(nil) at the lane seat →
→ /Users/eric/architect/spaces/20261009-pi-port/build/pi-oracle-v1.6.0
```
The lane-worktree derivation measured (the git-common-dir → canonical checkout
→ space root → the worktree chain): resolves the SAME promoted worktree from
the lane-shaped seat, as the Specification requires. The canonical seat flips
post-landing, when the delivered tree IS the canonical tree (the repin-state
gate below runs the delivered rig from the lane seat and proves the promoted
default).

## Delivered-arm verification (the 8-gate fence at the new pin)

```
=== GATE repin-state (delivered arm) ===
REPIN_STATE_OK oracle_version=1.6.0 default=/Users/eric/architect/spaces/20261009-pi-port/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js
ec=0
=== GATE scope (delivered arm) ===
SCOPE_OK touch_set=5 neighbors=17 oracle_bin_defs=6 outside_repos=clean
ec=0
=== GATE oracle-pins (delivered arm) ===
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
ec=0
=== GATE fast-llm-frozen (delivered arm) ===
FAST_LLM_FROZEN_OK head=ff11267 frozen_digests=byte-held fixtures=byte-held
ec=0
```

### Delivered battery

Lane-seat verbatim gate (`sh /tmp/t114/gates-src/battery-sweep.cmd`, cwd = the
lane worktree): s1–s4, s6–s10 clean; s5 = exactly the recorded wrap pair; the
banner pair ABSENT on every leg (the repin's inverted assertion holds);
**s9 fired `["- ctrl+g for external editor", "+"]` on 3/3 runs and s16
surfaced the same absolute-path candidates as the BASE lane-seat arm** —
byte-identically the two recorded standing lane-seat classes, present at BOTH
arms at this seat (so they are seat classes, not change classes). Gate ec=1 at
the lane seat (the standing adjudication: judge by canonical-path re-prove).

Judge-seat re-prove (the delivered rig invoked from the canonical
`repos/tart` cwd — the exact post-landing seat shape: delivered code,
short-path out dirs, relative scenario paths):
```
s1_text_turn ec=0 ok=true candidates=[]
s2_tool_turn ec=0 ok=true candidates=[]
s3_tool_turn_files ec=0 ok=true candidates=[]
s4_bash_variants ec=0 ok=true candidates=[]
s5_bash_truncation ec=1 ok=true candidates=["+ of 2100 lines]", "-"]
s6_long_calls ec=0 ok=true candidates=[]
s7_compaction ec=0 ok=true candidates=[]
s8_zero_usage_compaction ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
s10_editor_wrap ec=0 ok=true candidates=[]
s16_resize_wrap ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
s9_startup_help ec=0 ok=true candidates=[]
```
(13/13 legs clean per the gate's own verdict logic — the AC3 state at the new
pin; banner text on NO leg; s5 = recorded wrap pair only; s9 ×3 cold clean)

### Delivered wire goldens — and a measured spec conflict (escalated)

TOOLS + params + session byte-exact; the BODY literal moves BY the repin:
```
lane seat (verbatim gate): BODY=4000bc164ce0faec2d3e12d324502a6021e3a43813588b8ae29f8e5169bf32b2  TOOLS exact → ec=1
judge-seat shape (delivered rig @ canonical cwd): BODY=1497b89357e8465ae958432c9ff3cdee1bed0100ca7398bd2389d9f55b9de8dd  TOOLS exact → BODY grep fails
```
Byte-level raw diff (base control vs delivered, both at the canonical cwd,
both `NBODY=1`): exactly ONE differing JSON path —
`["body","messages",0,"content"]` (the system prompt), divergence at char 1538:
```
base  : - Main documentation: /Users/eric/architect/spaces/20261009-pi-port/repos/pi/packages/coding-agent/README.md
deliv : - Main documentation: /Users/eric/architect/spaces/20261009-pi-port/build/pi-oracle-v1.6.0/packages/coding-agent/README.md
```
Mechanism (read, not edited): `lib/tart/agent/system_prompt.rb:184
pi_package_dir` realpaths the RUNNING oracle's `pi` (the rig's staged `bin/pi`
symlink → the resolved oracle cli) and walks up to the package dir;
`pi_docs_paths` (:174) then builds the `<docs>` triple from that dir. The
docs paths therefore FOLLOW the default-oracle pointer this repin moves BY
DESIGN. The frozen BODY literal `25b2d9e9…` embeds the retired repos/pi
paths, so the carried wire-golden gate cannot go green post-repin at ANY seat
without re-deriving its BODY literal. Everything else in the request is
byte-held: TOOLS `af3bf2d7…` exact, params digest
`d4cc39c6…` exact, `NBODY=1`, session probe `SESSION_GOLDEN_OK` (ec=0).
Digest determinism: the judge-seat digest reproduced identically across two
independent runs with different out-dir names (`tmp/t114-wire` vs
`tmp/t114-wire-deliv` — the sandbox gsub normalizes the out-dir shape; the
post-repin digest is stable).

ESCALATED to the supervisor (blocking for AC4/the wire-golden gate at judge
time): measured evidence above; the repin itself is per-spec (the Objective's
own carve-out — "zero behavior change beyond the tracked version constant AND
the rig's default-oracle pointer") — the conflict is between that carve-out
and AC4/frozen-gate's pointer-derived BODY literal, which the spec-time
rehearsal could not see (it ran GREEN at base, where the default was still
repos/pi).

### Delivered suite (parallel-only, fresh — no cache at the delivered arm)

```
ARM=delivered new=3 want=1739
COVERAGE_OK runs=1739 enum=1739
PARALLEL_OK runs=1739 assertions=12675 failures=0 errors=0 skips=5 workers=8 wall=36.7s
PARALLEL_LEG runner_wall=36s (budget 150s)
SUITE_PAR_OK arm=delivered want=1739 parallel_wall=36s
ec=0
```
(membership self-derived: 1736 base + 3 repin-token pin defs; 0F/0E, exactly
the 5 standing skips; no serial leg, no -W0. Base ran 88.8 s vs delivered
36.7 s — worker wall-time seat variance, both inside the 150 s budget, the
digest's recorded seat class)

## ESCALATED DOCKET — the wire-golden BODY literal (supervisor ruling: B)

The supervisor ruled the gate STANDS AS-FROZEN; the judge owns the
adjudication and the repair. The driver does NOT amend post-results; this
builder amended nothing. The docket entry, per the ruling's requirements:

1. **Mechanism (file:line):** the request body's system prompt carries the
   `<docs>` triple built from the RUNNING ORACLE INSTALL —
   `lib/tart/agent/system_prompt.rb:184 pi_docs_paths` calls `:184/:190
   pi_package_dir`, which realpaths the running `pi` (the rig's staged
   `bin/pi` symlink → the resolved oracle cli) and walks up to the dir whose
   package.json names pi's package. The docs paths therefore FOLLOW the
   default-oracle pointer — exactly what this repin moves BY DESIGN
   (repos/pi clone → the promoted `build/pi-oracle-v1.6.0` worktree).
2. **Line-level BODY delta:** a raw JSON walk of the request (base control
   vs delivered, BOTH at the canonical `repos/tart` cwd, `NBODY=1`) found
   exactly ONE differing path — `["body","messages",0,"content"]` — whose
   only changed lines are the three docs paths:
   ```
   base  : - Main documentation: …/20261009-pi-port/repos/pi/packages/coding-agent/README.md
   deliv : - Main documentation: …/20261009-pi-port/build/pi-oracle-v1.6.0/packages/coding-agent/README.md
   ```
   (plus the corresponding `docs` and `examples` lines of the same triple).
   Nothing else in the request moved: TOOLS `af3bf2d7…` byte-exact, params
   `d4cc39c6…` byte-exact, `NBODY=1`, `SESSION_GOLDEN_OK` (ec=0).
3. **The measured new literal + determinism + measurement shape:** the
   delivered BODY at the judge seat — delivered rig invoked from the
   canonical `repos/tart` cwd, `--out tmp/t114-wire`, digest computed with
   the gate's own method (`Digest::SHA256` over
   `JSON.generate(JSON.parse(line)).gsub("tmp/t114-wire/run-1/sandbox",
   "<SBX>")`, line 1 of `run-1/tart-requests.jsonl`) — is
   **`1497b89357e8465ae958432c9ff3cdee1bed0100ca7398bd2389d9f55b9de8dd`**,
   reproduced identically across TWO independent runs with different
   out-dir names (`tmp/t114-wire` vs `tmp/t114-wire-deliv`; the sandbox gsub
   normalizes the out-dir shape). This is the PREDICTION the judge must
   reproduce at its own seat — never a value to copy.
4. **The Objective carve-out sanctions the move:** the frozen Specification's
   own Objective — "Zero behavior change beyond the tracked version constant
   **and the rig's default-oracle pointer**" — sanctions exactly this byte
   move; the conflict is between that carve-out and AC4 / the frozen gate's
   pointer-derived BODY literal. The spec-time rehearsal ran GREEN at base
   (default still repos/pi) and could not see it. Defect-class name per the
   ruling: the **pointer-derived-literal class** (I107/J1 base-root-pin era;
   I102 BODY absolute-prefix era; now the oracle-package-dir era).
5. **STANDING-FIX row (for the verdict):** the structural cure for this
   defect class is to hash a PATH-NORMALIZED body — normalize the oracle
   package dir out of the system prompt before digesting, the same law the
   I107 verdict ordered for `Dir.pwd` and which was never landed for this
   pointer source — so the BODY literal stops moving with the pin.

Gate outcome at the delivered arm (raw): the verbatim frozen wire-golden body
FAILS its `BODY=25b2d9e9…$` grep at every seat (lane: BODY=`4000bc16…`; judge
seat: BODY=`1497b8…`) while its TOOLS/params/session greps all hold — the
as-frozen RED is the declared adjudication class, never an amendment.

## Pin defs (the membership family)

`test/oracle_repin_test.rb` — every def carries the `repin` token (3 defs,
`want = 1736 + 3 = 1739` measured GREEN above):
```
def test_oracle_version_repin_is_the_hard_literal
def test_pi_mode_motd_logo_row_repin_renders_the_hard_literal
def test_tart_mode_default_face_repin_never_carries_the_oracle_version
```
Literal audit: `"1.6.0"` appears as a bare assert literal (never interpolated
on the expected side) in (a); the MOTD row pin (b) asserts the full hard
literal `" ▀▀█  v1.6.0"` through the same render seam motd_test.rb uses
(mirrored harness, that file untouched); (c) is the identity_test:33 property
re-pinned against the NEW constant (`refute_includes joined, "v1.6.0"`).
D4: all three inject through seams, deterministic, no ambient detection, no
wall-clock.

## The full change-set diff (raw)

```diff
diff --git i/gems/tui-split-rig/lib/tui_split_rig/runner.rb w/gems/tui-split-rig/lib/tui_split_rig/runner.rb
index 758b12d..104c5e9 100644
--- i/gems/tui-split-rig/lib/tui_split_rig/runner.rb
+++ w/gems/tui-split-rig/lib/tui_split_rig/runner.rb
@@ -10,32 +10,41 @@ require "shellwords"
 require_relative "../../../../test/support/mock_llm_server"
 
 module TuiSplitRig
-  # The oracle resolution seam (I67 R1): the pinned repos/pi clone @ v1.1.0
-  # is the rig's ONLY oracle — the system pi on PATH is never consulted.
-  # Resolution order, frozen: the --pi-bin flag (kept verbatim) → the
-  # TUI_SPLIT_RIG_PI_BIN env escape hatch → the pinned clone default
-  # <pi-root>/packages/coding-agent/dist/bundle/cli.js (the clone's built
-  # entry — package.json "bin": {"pi": "dist/bundle/cli.js"}).
-  # pi_root is the sibling `pi` of the tart repo root; the default-root
-  # case alone falls back to the CANONICAL checkout (git rev-parse
-  # --git-common-dir, dirname'd — the worktree case) when the direct
-  # sibling is missing. An explicit tart_root gets NO git fallback (the
-  # pure testability contract). Unresolvable → Error naming the expected
-  # clone path. Direct oracle execs must strip PI_PACKAGE_DIR — pi's
-  # getPackageDir prefers the env over the __dirname walk
-  # (coding-agent config.ts:393-405); the rig's pane env scrub
-  # (env_flags) already covers the in-pane class.
+  # The oracle resolution seam (I67 R1; repinned to the promoted worktree
+  # by I114): the promoted standing worktree build/pi-oracle-v1.6.0 (tag
+  # v1.6.0) is the rig's ONLY default oracle — the system pi on PATH is
+  # never consulted, and the retired repos/pi v1.1.0 clone is reachable
+  # only via --pi-bin / TUI_SPLIT_RIG_PI_BIN (retirement is byte-stable,
+  # never deletion). Resolution order, frozen: the --pi-bin flag (kept
+  # verbatim) → the TUI_SPLIT_RIG_PI_BIN env escape hatch → the promoted
+  # worktree default
+  # <worktree>/packages/coding-agent/dist/bundle/cli.js (the worktree's
+  # built entry — package.json "bin": {"pi": "dist/bundle/cli.js"}).
+  # oracle_worktree_for derives the worktree off the CANONICAL tart
+  # checkout (git rev-parse --git-common-dir, dirname'd — the worktree
+  # case), so every lane-worktree seat resolves the SAME promoted
+  # worktree; an explicit tart_root gets NO git fallback (the pure
+  # testability contract) — its worktree is derived deterministically
+  # relative to the injected root (<tart_root>/../build/pi-oracle-v1.6.0,
+  # so a tmpdir fixture can stage the layout). Unresolvable → Error
+  # naming the expected worktree cli path. Direct oracle execs must strip
+  # PI_PACKAGE_DIR — pi's getPackageDir prefers the env over the
+  # __dirname walk (coding-agent config.ts:393-405); the rig's pane env
+  # scrub (env_flags) already covers the in-pane class. (I67 history: the
+  # original default was the sibling repos/pi clone @ v1.1.0 — retired by
+  # the I114 repin.)
   def self.resolve_pi_bin(flag: nil, env: ENV, tart_root: nil)
     return flag unless flag.nil? || flag.to_s.empty?
 
     from_env = env["TUI_SPLIT_RIG_PI_BIN"]
     return from_env unless from_env.nil? || from_env.to_s.empty?
 
-    cli = File.join(pi_root_for(tart_root), "packages", "coding-agent", "dist", "bundle", "cli.js")
+    cli = File.join(oracle_worktree_for(tart_root), "packages", "coding-agent", "dist", "bundle", "cli.js")
     return File.expand_path(cli) if File.executable?(cli)
 
-    raise Error, "pinned pi clone not found: expected #{cli} " \
-                 "(repos/pi on tag v1.1.0 with a built dist/bundle/cli.js)"
+    raise Error, "promoted pi oracle worktree not found: expected #{cli} " \
+                 "(build/pi-oracle-v1.6.0 on tag v1.6.0 with a built dist/bundle/cli.js; " \
+                 "the retired repos/pi v1.1.0 clone is reachable only via --pi-bin / TUI_SPLIT_RIG_PI_BIN)"
   end
 
   # CI-honesty guard (2026-11-22): the pinned pi oracle clone is a LOCAL
@@ -49,24 +58,28 @@ module TuiSplitRig
     false
   end
 
-  # The pi clone root: the sibling `pi` of the tart repo root. Explicit
-  # tart_root → sibling, no fallback. Default root → the rig's own repo
-  # root, and when the direct sibling clone is missing there, the
-  # canonical checkout via git rev-parse --git-common-dir (a worktree's
+  # The promoted oracle worktree root: build/pi-oracle-v1.6.0 beside the
+  # space root (the worktree-oracle law — a candidate oracle rides a git
+  # worktree under build/, never a checkout in the pinned clone).
+  # Explicit tart_root → derived relative to the injected root, no git
+  # fallback (the pure testability contract). Default root → the rig's
+  # own repo root, and when the worktree is missing there, the CANONICAL
+  # checkout via git rev-parse --git-common-dir (a worktree's
   # git-common-dir points at the canonical .git — dirname is the
-  # canonical checkout; git failure degrades to the direct sibling, whose
-  # missing cli.js raises with the named path).
-  def self.pi_root_for(tart_root)
+  # canonical checkout; the space root sits two levels above it:
+  # <space>/repos/tart → <space>). Git failure degrades to the direct
+  # derivation, whose missing cli.js raises with the named path.
+  def self.oracle_worktree_for(tart_root)
     repo = tart_root ? File.expand_path(tart_root) : File.expand_path("../../../..", __dir__)
-    sibling = File.expand_path("../pi", repo)
-    return sibling if tart_root
-    return sibling if File.executable?(File.join(sibling, "packages", "coding-agent", "dist", "bundle", "cli.js"))
+    worktree = File.expand_path("../build/pi-oracle-v1.6.0", repo)
+    return worktree if tart_root
+    return worktree if File.directory?(worktree)
 
     git_dir = Open3.capture2("git", "-C", repo, "rev-parse", "--git-common-dir")[0].to_s.strip
-    return sibling if git_dir.empty?
+    return worktree if git_dir.empty?
 
     canonical = File.expand_path("..", File.expand_path(git_dir, repo))
-    File.expand_path("../pi", canonical)
+    File.expand_path("../../build/pi-oracle-v1.6.0", canonical)
   end
 
   # Drives one scenario: for each run, boots ONE mock LLM server, stages
@@ -853,8 +866,10 @@ module TuiSplitRig
     end
 
     def default_pi_bin
-      # I67 R1: the pinned repos/pi clone @ v1.1.0 — `command -v pi` is
-      # GONE (the system pi on PATH, 1.2.0+, is never the oracle again).
+      # I114 repin: the promoted build/pi-oracle-v1.6.0 worktree @ v1.6.0
+      # — `command -v pi` is GONE (the system pi on PATH, 1.2.0+, is
+      # never the oracle), and the retired repos/pi v1.1.0 clone is
+      # reachable only via --pi-bin / TUI_SPLIT_RIG_PI_BIN.
       TuiSplitRig.resolve_pi_bin(env: ENV)
     end
 
```
```diff
diff --git i/gems/tui-split-rig/test/oracle_bin_test.rb w/gems/tui-split-rig/test/oracle_bin_test.rb
index 88f02e5..d7ece6c 100644
--- i/gems/tui-split-rig/test/oracle_bin_test.rb
+++ w/gems/tui-split-rig/test/oracle_bin_test.rb
@@ -7,25 +7,31 @@ require "shellwords"
 require "tmpdir"
 
 module TuiSplitRig
-  # The I67 oracle resolution seam (R1) and the tart-pane docs pin (R2):
-  # the pinned repos/pi clone @ v1.1.0 is the rig's ONLY oracle — the
-  # system pi on PATH is never consulted, and both panes resolve the SAME
-  # pinned install (the staged bin/pi symlink tart's pi_package_dir walk
-  # realpaths through).
+  # The I67 oracle resolution seam (R1) and the tart-pane docs pin (R2),
+  # moved to the promoted worktree by I114: the promoted standing
+  # worktree build/pi-oracle-v1.6.0 @ v1.6.0 is the rig's ONLY default
+  # oracle — the system pi on PATH is never consulted, the retired
+  # repos/pi v1.1.0 clone is flag/env-reachable only, and both panes
+  # resolve the SAME install (the staged bin/pi symlink tart's
+  # pi_package_dir walk realpaths through).
   class OracleBinTest < Tart::Test
-    # The pinned pi oracle is local-only; skip whole-file on CI runners.
+    # The promoted pi oracle is local-only; skip whole-file on CI runners.
     def setup
-      skip "pinned pi oracle clone absent (local grounding artifact)" unless TuiSplitRig.oracle_available?
+      skip "promoted pi oracle worktree absent (local grounding artifact)" unless TuiSplitRig.oracle_available?
     end
 
     REPO_ROOT = File.expand_path("#{__dir__}/../../..")
     SCENARIO = File.join(REPO_ROOT, "gems/tui-split-rig/scenarios/s1_text_turn.yml")
 
-    def test_oracle_bin_resolution_order_flag_then_env_then_clone_default
+    def test_oracle_bin_resolution_order_flag_then_env_then_worktree_default
       Dir.mktmpdir do |t|
         tart_root = File.join(t, "tart")
         FileUtils.mkdir(tart_root)
-        cli = File.join(t, "pi", "packages", "coding-agent", "dist", "bundle", "cli.js")
+        # The worktree layout beside the injected tart root:
+        # <tmp>/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js
+        # (the deterministic relative derivation — no git fallback for
+        # explicit roots, so a tmpdir fixture stages the same layout).
+        cli = File.join(t, "build", "pi-oracle-v1.6.0", "packages", "coding-agent", "dist", "bundle", "cli.js")
         FileUtils.mkdir_p(File.dirname(cli))
         File.write(cli, "#!/bin/sh\n")
         FileUtils.chmod("+x", cli)
@@ -35,18 +41,18 @@ module TuiSplitRig
           TuiSplitRig.resolve_pi_bin(flag: "/explicit/pi",
                                      env: {"TUI_SPLIT_RIG_PI_BIN" => "/env/pi"},
                                      tart_root: tart_root)
-        # env beats the clone default (the TUI_SPLIT_RIG_PI_BIN hatch).
+        # env beats the worktree default (the TUI_SPLIT_RIG_PI_BIN hatch).
         assert_equal "/env/pi",
           TuiSplitRig.resolve_pi_bin(env: {"TUI_SPLIT_RIG_PI_BIN" => "/env/pi"},
                                      tart_root: tart_root)
-        # clone default: the sibling pi of the injected tart root
+        # worktree default: derived relative to the injected tart root
         # (absolute, no PATH consult, no git fallback for explicit roots).
         assert_equal File.expand_path(cli),
           TuiSplitRig.resolve_pi_bin(env: {}, tart_root: tart_root)
       end
     end
 
-    def test_oracle_bin_missing_clone_raises_error_naming_the_expected_path
+    def test_oracle_bin_missing_worktree_raises_error_naming_the_expected_path
       Dir.mktmpdir do |t|
         tart_root = File.join(t, "checkout")
         FileUtils.mkdir(tart_root)
@@ -55,19 +61,20 @@ module TuiSplitRig
       end
     end
 
-    def test_oracle_bin_real_repo_default_resolves_the_pinned_clone_cli
+    def test_oracle_bin_real_repo_default_resolves_the_promoted_worktree_cli
       bin = TuiSplitRig.resolve_pi_bin(env: {})
       assert File.absolute_path?(bin)
       assert File.executable?(bin), "resolved default not executable: #{bin}"
-      assert_match(%r{repos/pi/packages/coding-agent/dist/bundle/cli\.js\z}, bin)
+      assert_match(%r{build/pi-oracle-v1\.6\.0/packages/coding-agent/dist/bundle/cli\.js\z}, bin)
+      refute_match(%r{repos/pi/}, bin, "the retired pinned clone is never the default again")
     end
 
-    def test_oracle_bin_pinned_clone_reports_version_1_1_0
+    def test_oracle_bin_promoted_worktree_reports_version_1_6_0
       bin = TuiSplitRig.resolve_pi_bin(env: {})
       # PI_PACKAGE_DIR is stripped: pi's getPackageDir prefers the env
       # over the __dirname walk (coding-agent config.ts:393-405).
       out = %x(env -u PI_PACKAGE_DIR node #{Shellwords.escape(bin)} --version)
-      assert_equal "1.1.0", out.strip
+      assert_equal "1.6.0", out.strip
     end
 
     def test_oracle_bin_default_never_resolves_the_path_pi
@@ -75,14 +82,14 @@ module TuiSplitRig
       refute_equal path_pi, TuiSplitRig.resolve_pi_bin(env: {}) unless path_pi.empty?
     end
 
-    def test_oracle_bin_stage_tart_home_symlinks_pi_into_the_pinned_clone
+    def test_oracle_bin_stage_tart_home_symlinks_pi_into_the_promoted_worktree
       runner = Runner.new(scenario: Scenario.load(SCENARIO))
       Dir.mktmpdir do |home|
         link = File.join(home, "bin", "pi")
         runner.stage_tart_home(home, 1234)
         assert File.symlink?(link), "staged bin/pi missing: #{link}"
-        assert_match(%r{repos/pi/packages/coding-agent/dist/bundle/cli\.js\z}, File.realpath(link))
+        assert_match(%r{build/pi-oracle-v1\.6\.0/packages/coding-agent/dist/bundle/cli\.js\z}, File.realpath(link))
       end
     end
   end
-end
\ No newline at end of file
+end
```
```ruby
# NEW test/oracle_repin_test.rb (verbatim)
# frozen_string_literal: true

require_relative "test_helper"

module Tart
  # The I114 repin's hard-literal pins: the parity oracle moved
  # v1.1.0 → v1.6.0 (the tracked Identity::ORACLE_VERSION constant +
  # the rig's default-oracle promotion). Every def name carries the
  # `repin` token — the suite gate's membership family (want = the base
  # membership + these defs). D4 law: every pin injects through the
  # seams, deterministic, no ambient detection, no wall-clock.
  class OracleRepinTest < Test
    # (a) The tracked constant IS the literal "1.6.0" — expected side a
    # literal, never an interpolation: a silent constant drift must fail
    # this pin.
    def test_oracle_version_repin_is_the_hard_literal
      assert_equal "1.6.0", Identity::ORACLE_VERSION
    end

    # (b) The pi-mode MOTD logo row renders " ▀▀█  v1.6.0" as a hard
    # literal through the same render seam test/render/motd_test.rb uses
    # (mirrored harness; that file is byte-held by the scope gate — the
    # banner moves BY DESIGN with the constant, never by an edit there).
    def test_pi_mode_motd_logo_row_repin_renders_the_hard_literal
      rows = Render::Motd.pi_header_lines(expanded: false, width: 120)
                         .map { |row| row.spans.map(&:content).join }
      assert_equal " ▀▀█  v1.6.0", rows[0], "the pi-mode logo row carries the promoted version"
    end

    # (c) The tart-mode default face never carries the oracle version —
    # the identity seam's other arm (the identity_test:33 property),
    # pinned here as a hard literal against the NEW constant.
    def test_tart_mode_default_face_repin_never_carries_the_oracle_version
      id = Identity.resolve(settings: {}, env: {})
      assert_equal "tart", id, "the default identity (the flip)"
      rows = Render::Motd.tart_header_lines(60, id, expanded: false)
      joined = rows.map { |line| line.spans.map(&:content).join }.join("\n")
      assert_includes joined, "tart v#{Tart::VERSION}", "the default face's tart wordmark"
      refute_includes joined, "v1.6.0", "the oracle version never leaks into the default face"
    end
  end
end
```


## Post-flight (AC1/AC5/AC6 raw)

```
lane worktree:  HEAD 3f3ab9d0 (unchanged), branch lane/I114-oracle-repin-core
git log 3f3ab9d.. → 0 commits (the builder never commits; no git write of any kind)
lane porcelain: exactly the 5 frozen touch paths (M×4 + ?? test/oracle_repin_test.rb)
canonical repos/tart: HEAD 3f3ab9d0, porcelain = only the standing untracked t10Xcache/ scratch
repos/pi: HEAD abe508e1b8 on oracle-v1.1.0, tracked tree clean (-uno: 0 entries), dist 1070 files, boots 1.1.0
repos/pi remotes: no oracle-v1.6.0 on any remote (grep count 0)
promoted worktree: HEAD faac58588 on oracle-v1.6.0, cli.js boots 1.6.0
repos/fast-llm: HEAD ff11267, clean, FROZEN_DIGESTS + fixtures byte-held (fast-llm-frozen GREEN both arms)
nothing pushed anywhere (no git push, no gh writes — none executed)
```

## Gate scorecard (the 8-gate frozen fence)

| gate | base arm | delivered arm |
|---|---|---|
| oracle-pins | GREEN | GREEN |
| repin-state | RED (clean declared line: "Identity::ORACLE_VERSION is not the promoted 1.6.0") | GREEN |
| battery-sweep | GREEN @ canonical; RED @ lane seat (recorded s9-depth + s16 path-length classes, both arms — the standing adjudication) | RED @ lane seat (same seat classes, banner absent everywhere); 13/13 legs clean at the judge-seat re-prove (raw table above) |
| wire-golden | GREEN @ canonical (BODY 25b2d9e9…) | RED-as-frozen BY DESIGN — the escalated docket above (ruling B: the judge owns the cure); TOOLS/params/NBODY/SESSION all byte-held |
| suite-par | GREEN (want 1736, cache hit reproducing the spec-session cold run) | GREEN (want 1739, fresh 0F/0E/5S) |
| fast-llm-frozen | GREEN | GREEN |
| scope | GREEN | GREEN |
| rulings-record | declared-RED (no report at base) | see below |

## rulings-record gate (the two owner rulings' presence tripwire)

```
RULINGS_RECORD_OK latex=gated backlog=3rows status=complete
ec=0
```
(the gate's ruling-row greps — latex / gated / owner pain / cjk / 727-738 /
d-0.1 — all passed; it failed once at `no STATUS: COMPLETE line` while this
report's final section was still being written, then went green when the
STATUS line landed)

## PHASE 0 — final recap

No blocking disagreement with the spec was found at PHASE 0 (all spec-vs-reality
checks verified cold before any edit — see the PHASE 0 section at the top of
this report). Two judgment calls were recorded there (the re-seated def-name
renames, strictly within the 1:1 law). One spec conflict was discovered by
measurement POST-change (the pointer-derived wire-golden BODY literal) and
escalated with measured evidence; the supervisor ruled (B) — the gate stands
as-frozen, the judge owns the adjudication and the one-literal re-pin (docket
above). The rulings record: **LaTeX GATED** (sanctioned deviation, reopened on
owner pain, never built here) and the **backlog residue** (the
`marked-cjk-friendly` CJK stop markdown.ts:15; image client-side dimension
sniffing terminal-image.ts:727-738; the I112 D-0.1 height-cap gap) as
measured-zero not-in-plan rows — both recorded above as named facts.

STATUS: COMPLETE

## Verdict

# I114 oracle-repin — architect verdict (judge session, all measurements the judge's own)

## Disagreement rulings (every PHASE 0 disagreement the builders raised)

1. **The oracle_bin_test.rb def-name renames (5 renames, incl. `…reports_version_1_1_0` →
   `…_promoted_worktree_reports_version_1_6_0`) — ACCEPT.** The spec's 1:1 law pins exactly
   two invariants (def count 6; NO def name carrying the `repin` token) — both held, verified
   in the delivered diff and by the scope gate (`oracle_bin_defs=6`, zero `repin` hits). A def
   asserting `"1.6.0"` under a name saying `1_1_0` would be a lying name; the rename is the
   honest reading of the same 1:1 law (Specification §"The repin" item 3 vs
   gems/tui-split-rig/test/oracle_bin_test.rb). Suite membership arithmetic untouched:
   `want=1736+3` measured green.
2. **The wire-golden BODY literal conflict (escalated POST-change with measured evidence;
   supervisor ruling B: the gate stands as-frozen, the judge owns the adjudication) — ACCEPT
   the builder's handling** (it amended nothing; escalated with the byte-level diff and the
   defect-class name). Adjudicated below as the docket item.
3. No other PHASE 0 disagreement was raised ("NONE blocking" + the two recorded judgment
   calls above).

## The driver-ruled docket item — the wire-golden BODY literal (adjudicated per the I100 valve-probe precedent)

**RULING: the frozen BODY literal `25b2d9e9…` is INVALID-as-written — pointer-derived, third
era of the defect class** (I107/J1 base-root-pin era → I102 BODY absolute-prefix era → now
the **oracle-package-dir era**). The literal pins a digest whose body embeds the RUNNING
oracle's package dir: `lib/tart/agent/system_prompt.rb:184 pi_package_dir` realpaths the
staged `bin/pi` symlink (→ the rig-resolved `@pi_bin`) and walks up to the package dir;
`:173 pi_docs_paths` builds the `<docs>` triple from that dir. The deliverable moves that
pointer BY DESIGN (the Objective's own carve-out — "zero behavior change beyond the tracked
version constant AND the rig's default-oracle pointer"), so the literal is unsatisfiable at
the delivered tree. The spec-time rehearsal ran GREEN at base (the default was still
repos/pi) and could not see it.

Judge's execution of the ruling, every step first-hand:

- **(1) As-frozen FAIL reproduced at both seats.** Lane worktree (via `architect gate
  oracle-repin core`): wire-golden ec=1, `BODY=4000bc16…`, TOOLS exact, NBODY=1 — "message-body
  bytes moved". Canonical-seat delivered shape (the frozen gate body extracted from the arch
  file, adapted only in the rig-bin path to the lane worktree's rig): ec=1,
  `BODY=1497b893…`, TOOLS exact.
- **(2) The one-literal re-pin applied to a value the judge re-measured at its own seat.**
  `1497b89357e8465ae958432c9ff3cdee1bed0100ca7398bd2389d9f55b9de8dd` — measured with the
  gate's own digest method, delivered rig + delivered tart at the canonical `repos/tart` cwd
  (the exact post-landing seat shape; the rig boots tart from its own repo root, runner.rb
  `default_tart_dir`), **twice, with different out-dir names (tmp/j114-wire2,
  tmp/j114-wire3): identical both runs** — determinism proven, and the builder's prediction
  reproduced exactly (never copied). A base control captured at the same seat reproduced
  the frozen `25b2d9e9…`, validating the method.
- **(3) Freeze re-pin recorded:** commit `656750f` (one literal in the wire-golden gate's
  BODY grep; full docket justification in the commit message; ssh-signed). Note for
  posterity: `architect verify` check (a) "frozen sections untouched" now reads FAIL — that
  is the permanent mechanical trace of this sanctioned judge re-pin, NOT builder drift:
  check (b) no-builder-commits PASSes (`git -C <wt> log 3f3ab9d..` empty), and the re-pin
  diff is exactly one literal, judge-authored.
- **(4) No-weakening proof (line-level, judge-measured).** Base control vs delivered, both
  at the canonical cwd, NBODY=1 both: exactly ONE differing JSON path
  (`["body","messages",0,"content"]`), whose only changed lines are the three `<docs>`
  paths (`…/repos/pi/packages/coding-agent/…` → `…/build/pi-oracle-v1.6.0/packages/coding-agent/…`);
  the `<cwd>` row differs only by the capture out-dir name (normalized `<SBX>` at digest
  time); msg[1] byte-equal. TOOLS `af3bf2d7…` exact in all three captures; params digest
  `d4cc39c6…` exact at the delivered lib; `SESSION_GOLDEN_OK` at the delivered lib. The
  re-pinned gate then ran **GREEN end-to-end at the delivered arm**:
  `WIRE_GOLDEN_OK body+tools+params+session=exact` (BODY `1497b893…`, judge-re-measured).
- **(5) STANDING-FIX row (MUST LAND — third strike).** The carried wire-golden gate must
  hash a **PATH-NORMALIZED body**: normalize the oracle package dir out of the system
  prompt before digesting (token-replace the pi package-dir prefix exactly as the `<SBX>`
  gsub already token-replaces the sandbox) — the same law the I107 verdict ordered for
  `Dir.pwd`, never landed for this pointer source. Eras struck: I102 (BODY absolute-prefix),
  I107 (base-root-pin), I114 (oracle-package-dir). The next spec that carries this gate
  normalizes BEFORE digesting so the BODY literal stops moving with the oracle pin.

## The two owner rulings the entry RECORDS — ratified (report verified by direct read)

- **LaTeX GATED — RATIFIED as recorded.** The report records it exactly as the frozen AC's
  letter: a sanctioned deviation (pi v1.6.0 renders LaTeX, tart does not), NEVER built here
  or in later entries of this program, reopened on **owner pain** (the I13
  streaming-markdown-cut precedent). The report carries the GATED token and the reopen
  condition verbatim; nothing in the delivered diff touches, ports, or stubs LaTeX.
- **Backlog residue — RATIFIED, all three rows named.** The `marked-cjk-friendly` bare-URL
  CJK punctuation stop (pi markdown.ts:15); image client-side dimension sniffing for
  jpeg/gif/webp (pi terminal-image.ts:727-738); the I112 D-0.1 ≈30-row height-cap gap — each
  recorded as a measured-zero, owner-priced, NOT-in-plan row. No feature rode the repin.

## Open questions ratified (frozen §5, all measured by the judge)

- **OQ-1 ACCEPT** — the promoted-worktree resolution shape: the delivered default arm
  resolves `build/pi-oracle-v1.6.0/…cli.js` from the lane worktree, from the canonical cwd,
  and from the judge's space-root seat (the git-common-dir → canonical-checkout → space-root
  derivation, `oracle_worktree_for`); the retired clone is flag/env-only
  (`refute_match(%r{repos/pi/})` re-seated); explicit `tart_root` keeps the no-git-fallback
  contract (the tmpdir fixture stages the worktree layout); unresolvable raises the loud
  Error naming the expected worktree cli path; `oracle_available?` semantics preserved.
- **OQ-2 ACCEPT** — s5's recorded both-arms environmental wrap pair tolerated at every arm
  and seat (exactly `["+ of 2100 lines]", "-"`, no banner text riding; measured at base,
  lane, and judge seats).
- **OQ-3 ACCEPT** — the I113 drift-probe assertion's inversion is coherent: the version-banner
  pair is ABSENT on all 13 delivered legs (`BATTERY_SWEEP_OK … banner_pair=absent`); I113's
  fence stays closed history, never re-run, never amended.
- **OQ-4 ACCEPT** — the retirement-integrity pins hold (repos/pi HEAD `abe508e1b` on
  `oracle-v1.1.0`, tracked clean, local main `f1b2e77f5`, dist census 1070 / tree digest
  `c486fb88…` / boots 1.1.0; promoted branch == tag `faac58588`, on NO remote; nothing
  pushed anywhere).

## Acceptance Criteria integrity

Frozen sections unchanged since freeze `09df5b9` EXCEPT the sanctioned one-literal judge
re-pin adjudicated above (commit `656750f`, one literal in the wire-golden gate; the
builder committed nothing — verify check (b) PASS, `git -C <wt> log 3f3ab9d..` empty).
Post-flight run cold by the judge: `architect gate oracle-repin` (base arm, canonical) —
oracle-pins/battery/wire/suite(cache)/fast-llm/scope/rulings all GREEN, repin-state RED
with exactly the declared discriminating line; `architect gate oracle-repin core`
(delivered arm, lane worktree) — repin-state/suite(1739 fresh)/scope/oracle-pins/fast-llm/
rulings all GREEN; battery RED exactly on the two recorded standing lane-seat classes;
wire-golden RED exactly on the docket BODY literal. The two REDs adjudicated: battery by
the canonical-path re-prove (the I105-F9 standing law — the judge ran the delivered rig at
the canonical cwd: 13/13 legs clean), wire by the docket re-pin (GREEN post-re-pin).

| AC# | Raw result (judge-measured) | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | oracle-pins GREEN both arms; repos/pi HEAD `abe508e1b`@`oracle-v1.1.0`, tracked clean, main `f1b2e77f5`; dist 1070 files / `c486fb88…` / boots 1.1.0; worktree @`faac58588` boots 1.6.0; promoted branch local-only; nothing pushed | §8 | PASS |
| AC2 | repin-state GREEN at the delivered arm: `ORACLE_VERSION = "1.6.0"` (identity.rb:31, cite verified at worktree package.json:3); default resolution = the promoted worktree, reports 1.6.0; retired clone never the default; pin file present, 3 `repin`-token defs, hard `"1.6.0"` literals (never interpolated) | §8 | PASS |
| AC3 | Battery 13/13 legs clean at the delivered pin, canonical-seat shape (judge-run: `BATTERY_SWEEP_OK legs=11 s9_runs=3 banner_pair=absent s5=recorded-wrap-pair-only`); lane-seat REDs are the two recorded standing seat classes (s9 hint pair 3/3, s16 lane-path cut) — byte-identical at BOTH arms, so seat classes, not change classes; judged by canonical-path re-prove per the I105-F9 law | §8 | PASS |
| AC4 | The as-frozen BODY literal ruled INVALID-as-written (docket above) and re-pinned by the judge to the seat-re-measured `1497b893…`; post-re-pin `WIRE_GOLDEN_OK body+tools+params+session=exact` at the delivered arm with the line-level no-weakening proof (only the `<docs>` triple moved); suite-par GREEN `want=1739` fresh (`PARALLEL_OK runs=1739 failures=0 errors=0 skips=5 wall=36.7s`, parallel-only, no `-W0`) — 1736 base + exactly the 3 declared `repin`-token pins | §8 | PASS (with the docket repair recorded) |
| AC5 | fast-llm-frozen GREEN both arms: HEAD `ff11267` clean; FROZEN_DIGESTS `8f6a5cbe…` byte-held; wire fixtures `a97ed89c…` byte-held — ENTRY 2's surface untouched | §8 | PASS |
| AC6 | scope GREEN at the delivered arm: porcelain exactly the frozen 5-path touch set; 17-file frozen-neighbor sha table byte-held (the constant's consumers never moved); oracle_bin defs=6, no `repin` token; outside repos clean; rulings-record GREEN and the report's ruling rows verified by direct read; nothing pushed | §8 | PASS |

## Iteration

**CONTINUE.** The diff is the faithful 5-path repin — the tracked constant, the
promoted-worktree default arm, the strictly-1:1 re-seat, the hard-literal pin file, the
CHANGELOG entry — and every frozen AC verified green at the delivered arm under the judge's
own cold measurements, with the single sanctioned docket repair (the wire-golden BODY
re-pin) landed, line-level no-weakening-proven, and recorded (commit `656750f`), and the
STANDING-FIX row (PATH-NORMALIZED body digest) recorded here for the next spec.
