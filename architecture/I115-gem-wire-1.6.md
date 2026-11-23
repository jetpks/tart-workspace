# I115: gem-wire-1.6

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

## §0 Entry, base, rulings (all measured cold this session)

ENTRY 2 of the pi-1.6-repin plan (`notes/plan-20261123T030434Z-pi-1.6-repin.md`): close the
wire-parity half of the ratified REPIN — the gem (fast-completions) absorbs the three v1.6.0
wire fixes so tart's declared traffic matches the new oracle's wire shapes, and the 6 moved
frozen digests re-pin. TWO lanes, ONE iteration: `gem` (fast-llm, lands first) then `lock`
(tart, dispatched after the gem lane's verdict + integrate — a real sequential dependency:
the lock re-pin needs the LANDED, locally-installed 0.10.0 artifact).

- **repos/tart base: `72f8598` on `project/ratatui-event-fd-seam`** (I114 integrated; suite
  **1739/0F/0E/5S**, re-measured cold under this entry's suite gate at freeze time; wall 37 s).
  PRs jetpks/RatatuiRuby#1 + jetpks/tart#31 OPEN, owner-reviewing — NOT landed (verified by
  fetch: origin/main `ccb9e7b` is an ancestor of the standing tip).
- **repos/fast-llm base: `b4f1ea6` on main** — a FRESH-SPEC-SESSION DISCOVERY, superseding the
  plan's "fast-llm @ ff11267, VERSION 0.8.0": the owner landed **PR #11** (i06-tool-call-truth —
  the I06 serving-stack tool-honesty change: the `ToolArgumentsFailure` in-band marker on
  unparseable tool args) and **PUBLISHED gem 0.9.0** (tag `v0.9.0`; package sha
  `10402f6015ac2f68e10f945865457afc601ea01d7a4bb8a415563f1d4d4bf991` — byte-identical to
  tart's existing lock checksum). The space's checkout was stale at `ff11267` (0.8.0); it was
  fast-forwarded to landed main per the plan's own base-state law (the PR-#28 precedent:
  landed main ⇒ fresh standing base). **The version bump is therefore 0.9.0 → 0.10.0** —
  0.9.0 is taken by the owner's checksummed publish; reusing it would collide with the
  installed artifact. No interaction with this entry's surface (verified: the I06 change is
  response-side parse only — `wire_parity_spec.rb`'s sha `8f6a5cbe…` and the fixture tree
  digest `a97ed89c…` are byte-held at `b4f1ea6`; the request-construction sites untouched;
  the gem suite is 290/0 there).
- **The promoted oracle** `build/pi-oracle-v1.6.0/` (branch `oracle-v1.6.0` = tag `faac58588`,
  local-only) is the standing parity oracle (I114); repos/pi's v1.1.0 clone + dist retire
  byte-stable (HEAD `abe508e1b`, dist 1070 files, boots 1.1.0). The v1.6.0 pi-ai dist the
  re-captures import: `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/`.

**Supervisor rulings this session (all final, recorded):**
1. **Base move RATIFIED** — the gem lane bases at `b4f1ea6`; version 0.9.0 → 0.10.0.
2. **Fork 1: TWO LANES** — the plan's "1 lane gem" letter is superseded (the lane machinery
   binds one repo per lane; the tart re-pin genuinely depends on the landed artifact — a real
   dependency between product-adjacent byte changes is lane work, never a driver integrate
   step). The driver owns the sequencing: gem lands + integrates, then lock dispatches.
3. **Fork 2: keep the VERSION-PIN shape** (I52 D8 stands; do NOT restore the path pin): the
   lock lane bumps the committed pin to "0.10.0", builds + locally installs the lane-built
   artifact, `bundle update fast-completions` re-pins. Cold seats resolve only after the
   owner's `gem push` of the lane-built artifact — the `114ea3` recorded-transient class
   ("CI/cold seats need the seam tip"); the lock-lane PR body carries the note.
4. **Fork 3: the I114-verdict STANDING FIX is THIS entry's** (the supervisor's task-fact line
   "queued, NOT this entry's" was WRONG and is corrected on the record): the carried
   wire-golden gate's body digester PATH-NORMALIZES the running oracle's package dir out of
   the `<docs>` triple before hashing — the pointer-derived-literal class ends here (third
   strike: I107/J1 base-root-pin → I102 BODY absolute-prefix → I114 oracle-package-dir).

**A second measurement-driven touch-set ruling (recorded):** the plan's "tart for the lock
re-pin only" was premised on no tart pin moving. Falsified by measurement: the #10741 default
flip moves tart's DEFAULT-dialect arm (compat nil — `Models::DEFAULT_DIALECT`,
models.rb:252, rides the gem's vocabulary default), so two agent_loop_test pins that assert
the PRE-fix developer role FAIL against the fixed gem. The lock lane's touch set is therefore
`Gemfile, Gemfile.lock, test/agent_loop_test.rb, CHANGELOG.md` — the pin re-seats are the
OBSERVABLE of the #10741 fix itself. Pins that pinned the pre-fix behavior are RE-SEATED with
the fix, never deleted.

## §1 The measured basis (never re-litigated)

The drift report `build/I113-pi-1.6-repin-feasibility-core/drift-report.md` (judge-verified,
verdict `fcf5596`) + the I113/I114 spec digests. The wire census: **7/13 frozen digests
byte-identical at the candidate's pi-ai; all 6 movers mechanism-owned** (#10741 ×5,
#10741+#10995 ×1); the strict-sampling surface byte-stable across the whole 1.1.0→1.6.0
range. Re-triage rows (each with its v1.6.0 source verification, re-verified cold at the
worktree this session):

- **#10741** (1.6.0, changelog:44) — pi-ai `openai-completions.js:1259-1265`: detected
  `supportsDeveloperRole = isOpenAI` ("The developer role is OpenAI's. Other hosts' chat
  templates often reject it (#10741), and every host accepts system"); `:890`
  `instructionRole = model.reasoning && compat.supportsDeveloperRole ? "developer" :
  "system"`. The gem's pre-fix default: `dialects.rb:19`
  `supports_developer_role: [true, nil]`. The fix = flip the vocabulary default to false
  (the shipped trio's explicit declarations stay byte-held; tart's declared traffic on the
  zai arm already emits system).
- **#10995** (1.3.0, changelog:407) — pi-ai `transform-messages.js:99-105`: `if (!isSameModel)
  return []` for thinking blocks ("Thinking from another model is dropped"). The gem's
  pre-fix shape: `codec.rb:67-77` `normalize_thinking_block` — cross-model NON-EMPTY thinking
  folds to a TEXT block `[{type: :text, text: block[:thinking]}]`. The fix = DROP (return
  `[]`), never fold.
- **#11843** (1.5.1, changelog:114) — pi-ai `openai-completions.js:595-597`: the `tools: []`
  fallback gated behind `compat.requiresToolsWithToolHistory`; detected default `:1273`
  `requiresToolsWithToolHistory: false`. The gem's pre-fix shape: `protocol.rb:98-100` at `b4f1ea6` (the re-triage's :101-103 cite was the ff11267 numbering)
  `elsif tool_history?(messages); params[:tools] = []` UNCONDITIONAL. The fix = a new
  vocabulary key `requires_tools_with_tool_history` (default false) gating the branch. The
  13 frozen fixtures never exercise the branch (no digest moves on it); tart's declared
  14-tool sessions never hit it in practice (the vLLM-400 exposure was the upstream bug).

## §2 The fresh v1.6.0 re-capture (measured cold this session)

Scratch copies of the capture drivers (the I113 instrument-log leg-10 discipline — never the
in-repo originals), import swapped to the worktree pi-ai dist
(`build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`),
run hermetically against a TCP mock:

- **7 byte-held** (identical to FROZEN_DIGESTS): fireworks_plain `0b9da927…`, zai_on
  `9a23aee6…`, zai_off `88dd5af6…`, deepseek_on `ce98edae…`, tool_roundtrip `940d8f5b…`,
  zai_strict_tool `d7470202…`, zai_strict_undeclared `fead3755…` — **the regression proof:
  the 7 stable rows + both zai_strict rows re-produce byte-exact across the whole range.**
- **6 movers re-pinned EXACTLY** (the new frozen literals, measured this session):
  openai_ladder_on `a7569746d7d76f927e56a63935c34c6005bca38f48346a572d858e86db6a8c77`,
  openai_ladder_off `5def24d7711819d5a609d94b515c3c89bf05e4b1b36434dab4ff2923a9aa2533`,
  thinking_replay `7093eff382dc5af5f2cb74f1d031b8b3e5330cc85f899b1b4858c550b57bc89a`,
  reasoning_details_replay `f910f27e72efaf5dca1be07ab7703830482c093fc0e46efe8503d5263830cb6a`,
  cross_model_thinking_replay
  `7b737b8f59590d748f31286aa597ec87e1933fd59fb853069e4756994e4d891f`,
  budget_field `1e6dd9ae04ff155060a4ea65fea65e8680ff5d22d232e20c83d8f0d210d5d00f`.
- **Field-level diffs match the census exactly** (verified programmatically): 5 movers move
  on ONE field — `messages[0].role` `developer` → `system` (#10741); cross_model moves on
  two — the role + `messages[2].content` `"let me thinkHi!"` → `"Hi!"` (#10995's drop).
  Same-model thinking arms untouched (reasoning_content / reasoning_details preserved).

**The strongest spec-time de-risk this plan has carried (the blast-radius measurement):**
a FULLY-FIXED 0.10.0 gem was built in scratch (all three fixes applied), the 6 movers'
fixtures + FROZEN_DIGESTS re-pinned in a scratch repo copy, and BOTH suites run against it:

- The fixed gem reproduces **ALL 13 v1.6.0 capture bytes byte-exactly** (the re-pinned
  wire_parity suite is GREEN with the new digests + new fixture bytes) — the three fixes are
  exactly right.
- The gem's OWN suite: exactly 5 pre-fix pins fail — dialects_spec:9/:71 (the defaults pin +
  the 14-key vocabulary pin), codec_spec:76/:191 (the cross-model fold pin + the
  developer-default pin), protocol_spec:80 (the unconditional `tools: []` pin). These are
  RE-SEATED with the fix in the gem lane (plus the vocabulary docs table,
  `docs/reference/dialects.md`: 14→15 keys, the false default, the new row).
- The FULL tart suite against the fixed gem (RUBYOPT load-path override,
  `PARALLEL_FAIL runs=1739 failures=2`): exactly the two expected tests —
  agent_loop_test Pin 8 (`test_compat_nil_summarization_request_keeps_todays_shapes`,
  :483/:486) and Pin 9 (`test_switch_model_swaps_the_compat_dialect_and_restores`,
  :517/:525) — both assert the PRE-fix developer role on the DEFAULT dialect arm. Nothing
  else in tart moves (zai pins use explicit declarations; strict/digest/session pins
  unaffected; membership 1739 both arms). The rig's wire goldens are byte-held across the
  flip (the s1 mock model declares `reasoning: false` ⇒ role `system` before AND after).

## §3 The path-normalized wire-golden standing fix (measured cold this session)

The I114 docket: the wire-golden BODY literal is pointer-derived — `system_prompt.rb:184
pi_package_dir`/:173 `pi_docs_paths` embed the RUNNING oracle's package dir in the `<docs>`
triple (3 occurrences, measured), so the literal was unsatisfiable across oracle moves (the
I114 judge re-pinned it to the raw `1497b893…` canonical-seat value as the recorded docket
state). THIS entry lands the ordered fix: the gate's digester resolves the pointer through
tart's OWN `Tart::Agent::SystemPrompt.pi_package_dir` on the rig's DEFAULT oracle and gsubs
it to `<ORACLE_PKG>` before hashing.

- Raw literal re-verified cold at `72f8598` this session: `1497b893…` ✓ (the docket state).
- **The normalized standing literal: `d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b`**
  (measured cold ×2, two different out dirs — determinism).
- **Pointer-independence PROVED**: substituting a hypothetical alternate install path for
  the package dir and normalizing with the alternate pointer yields the SAME
  `d7bb1b19…` — the literal survives every future repin that moves the oracle install path.
- TOOLS `af3bf2d7…`, params `d4cc39c6…`, and the session goldens are unchanged (they never
  embed the pointer); the `<cwd>` seat pointer stays the I105-F9 same-path-swap adjudication
  (untouched by this fix — scoped to the oracle package dir only, per the I114 verdict's
  letter).

## §4 NOT work (the plan's closed list — do not re-add) + GATED

- The 4 ALREADY-PORTED rows (#10868, #11058, #12066, #12062); the s5-wrap environmental
  pair; tart's own wire/session goldens (byte-held — this entry PROVES they hold across the
  gem fixes); session format; validation shapes; pi-extensions; the whole deviations ledger.
- **s7's `max_completion_tokens` wire field is ENTRY 3's tart-side cure (#9512) — explicitly
  FENCED OUT of this entry; do not chase it in the gem** (the oracle-side echo; the census's
  `1` is the rig mock's contextWindow:10 clamping, not a gem mechanism).
- **LaTeX rendering is GATED** (owner ruling, recorded in I114's Grounds + verdict; the
  sanctioned deviation, reopened on owner pain) — NEVER a build item in this plan.
- Named backlog residue (CJK stop / image sniffing / I112 D-0.1) — measured-zero rows, not
  this plan's.

## §5 Standing process laws (binding; the I113/I114 digests carry the full lists)

Builders are TART SUBAGENTS; the HERDR_* gate scrub + dual rail kill switches
(`TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none`) on every rig-bearing gate body + manual rig
run; D4 (ambient detection never shapes a test; capability-rail env vars SEAT_SCRUB_EXEMPT);
D3; parallel-only (the suite, never serial, never `-W0`); no wall-clock asserts (the suite
gate's 150 s wall budget is a gate-runner budget, not a test assert); lanes fence INSIDE
`## Specification`; gates pre-verified cold, declared-RED only for genuinely new
deliverables; SHORT rig out-dir names (`tmp/t115-<short>`); /bin/sh gate authorship (no
bashisms; multi-line-tolerant greps; name filters that match their own pin names; the
absolute-path law for any-seat gates); assertion counts never pinned; nothing pushed
anywhere (the owner lands PRs; the rubygems publish stays the owner's — `gem push` of the
lane-built artifact).

## Specification

- **Objective.** Close the wire-parity half of the ratified REPIN (BRIEF §8 — the
  exact-parity program; the plan's ENTRY 2): the fast-completions gem absorbs the three
  v1.6.0 wire fixes (#10741 vocabulary default, #10995 cross-model thinking drop, #11843
  tools-on-history gating) so tart's declared traffic matches the new oracle's wire shapes,
  the 6 moved frozen digests re-pin EXACTLY (the 7 stable + 2 strict rows byte-held — the
  regression proof), the gem version bumps 0.9.0 → 0.10.0, tart's lock re-pins to the
  lane-built artifact IN-LANE (no publish dependency; the rubygems publish stays the
  owner's), the two tart pins that asserted the pre-fix #10741 role re-seat in place, and
  the I114-ordered STANDING FIX lands in the wire-golden gate (path-normalized body
  hashing). Zero screen movement (the census: these wire fields never render on a settled
  screen). The s7 `max_completion_tokens` field is ENTRY 3's tart-side cure (#9512),
  FENCED OUT — never chase it in the gem.

- **Base state (Grounds §0).** fast-llm `b4f1ea6` on main (the owner's PR #11 + 0.9.0
  publish landed mid-program; the fresh standing base per the PR-#28 precedent; version
  0.9.0). tart `72f8598` on `project/ratatui-event-fd-seam` (I114 integrated; suite
  1739/0F/0E/5S; PR #31 open). The promoted oracle `build/pi-oracle-v1.6.0/` is the
  standing parity oracle; the retired v1.1.0 clone + dist are byte-stable.

- **Sequencing (the driver owns it).** Lane `gem` (fast-llm) dispatches, lands, is judged,
  and integrates FIRST. Lane `lock` (tart) dispatches ONLY after the gem lane is
  integrated: its first act is building + installing the MERGED 0.10.0 artifact from the
  integrated fast-llm standing tree (`gem build` in `gems/completions` — build from that
  directory, the I51 gemspec-invocation law; `gem install <artifact>` into the seat's gem
  home), then re-pinning tart against the installed artifact. Never `gem push` — the
  owner's.

### Lane `gem` contract (repo fast-llm, base b4f1ea6)

1. **#10741 — the dialect vocabulary default flips.** `dialects.rb:19`
   `supports_developer_role: [true, nil]` → `[false, nil]` (pi-ai
   `openai-completions.js:1259-1265` `supportsDeveloperRole = isOpenAI` + `:890`
   `instructionRole`). The shipped trio's explicit declarations (`:zai`/`:deepseek`
   `supports_developer_role false`; `:fireworks` the empty declaration riding the new
   default) stay byte-held — the fix is the DEFAULT alone. The vocabulary comment cites the
   v1.6.0 sources.
2. **#10995 — cross-model non-empty thinking DROPS.** `codec.rb`
   `normalize_thinking_block`'s cross-model fall-through `[{type: :text, text:
   block[:thinking]}]` → `[]` (pi-ai `transform-messages.js:99-105`: "Thinking from
   another model is dropped" — never folds to text). The redacted arm (cross-model drop),
   the same-model signature keep, and the empty-text drop are UNCHANGED (the census: the
   same-model arms of thinking_replay / reasoning_details_replay never move).
3. **#11843 — the `tools: []` fallback gates behind the compat letter.** New vocabulary
   key `requires_tools_with_tool_history: [false, nil]` (pi-ai
   `openai-completions.js:595-597` + the detected default `:1273`); `protocol.rb:98-100`
   becomes `elsif dialect.requires_tools_with_tool_history && tool_history?(messages)`.
   No shipped dialect declares it true (pi's detected default is false everywhere).
4. **The digest re-pin.** Re-capture via SCRATCH copies of the drivers (the I113 leg-10
   discipline — the in-repo drivers are never executed for capture): swap the
   `streamSimple` import to the worktree pi-ai dist
   (`build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`),
   run hermetically, and require the manifest to show the 7 stable rows + both zai_strict
   rows byte-identical to FROZEN_DIGESTS and the 6 movers EXACTLY at the Grounds §2
   literals. Then re-pin: the 6 movers' fixture `request_body` bytes (from the capture
   outputs), the FROZEN_DIGESTS entries, and `CAPTURE.mjs`'s header digest lines + import
   line + a dated provenance note (the driver, re-imported at the v1.6.0 dist, reproduces
   all 11 current fixture bytes — provenance that actually reproduces the frozen bytes).
   `CAPTURE-STRICT.mjs` and the 9 byte-held fixtures stay byte-held (the gem-scope table).
5. **Version + docs + changelog.** `version.rb` 0.9.0 → 0.10.0; the repo-root
   `Gemfile.lock` records the PATH gem's 0.10.0 (`bundle install` after the bump); a
   `## 0.10.0` CHANGELOG section (the three fixes, the digest re-pin, the
   captures-provenance move); `docs/reference/dialects.md`'s vocabulary table: 15 keys,
   `supports_developer_role` default `false`, the `requires_tools_with_tool_history` row,
   and any prose that still claims the true default or 14 keys.
6. **Spec re-seatings + new pins.** RE-SEAT (never delete) the 5 pre-fix pins:
   `dialects_spec:9` (defaults), `:71` (the 14-key vocabulary pin → 15, with the new key
   last in canonical order), `codec_spec:76` (the cross-model fold pin → the drop),
   `:191` (the developer-default pin → system), `protocol_spec:80` (the unconditional
   `tools: []` pin → the gated shape). ADD pins for the fixed semantics: the default-flip
   (an undeclared dialect gets system for a reasoning model; an explicit `true`
   declaration still gets developer — pi's own API hosts opt in), the cross-model drop
   (positive + redacted arms), and BOTH #11843 arms (default: no `tools` key on
   tool-history-without-declared-tools; a dialect declaring
   `requires_tools_with_tool_history true`: `tools: []`). All inside the three re-seated
   spec files — no new spec file.
7. **Verification.** The gem suite green (`bundle exec rspec` from the repo root — at
   base 290/0; the count self-derives). Known flake: the telemetry median tripwire can
   flake on a loaded seat — re-run, record it, never weaken the pin. Record the capture
   manifest + the field-level diff proof (5 movers on the role field alone;
   cross_model on role + content `"let me thinkHi!"` → `"Hi!"`) in the report.

### Lane `lock` contract (repo tart, base 72f8598)

1. **Build + install the MERGED artifact.** After the gem lane is integrated:
   `cd <fast-llm standing tree>/gems/completions && gem build fast-completions.gemspec`
   (build from that directory — the I51 law), then `gem install
   fast-completions-0.10.0.gem` into the seat. Record the artifact's sha256 in the report
   (the owner's `gem push` publishes THAT EXACT FILE).
2. **The lock re-pin.** `Gemfile`: `gem "fast-completions", "0.9.0"` → `"0.10.0"`
   (the version-pin shape stands — I52 D8; never a path pin). `bundle update
   fast-completions` re-pins the lock (bundler resolves the unpublished version from the
   locally-installed gem — verified at freeze time; the lock entry carries no checksum
   until the remote has it). Fallback if `bundle update` misbehaves: `bundle lock
   --update fast-completions`. The lock-lane PR body carries the recorded-transient note
   (cold seats resolve only after the owner's publish — the 114ea3 class).
3. **The two #10741 pin re-seats (IN PLACE, nothing else rides in the file).**
   `test/agent_loop_test.rb`: Pin 8
   (`test_compat_nil_summarization_request_keeps_todays_shapes`) — the main + summary
   request role asserts `:483`/`:486` `developer` → `system`; Pin 9
   (`test_switch_model_swaps_the_compat_dialect_and_restores`) — the boot + restore
   asserts `:517`/`:525` `developer` → `system`. Update the two pins' comments to cite the
   v1.6.0 sources (`openai-completions.js:890` instructionRole + `:1259-1265`
   `supportsDeveloperRole = isOpenAI` — non-OpenAI hosts get system; the default arm is
   non-OpenAI). The zai explicit-true pin (`:404`, `zai_compat(supports_developer_role:
   true)`) KEEPS `developer` — explicit declarations still opt in. Def names byte-held;
   suite membership stays 1739.
4. **CHANGELOG.** One Unreleased entry documenting the visible default-arm role change
   (fast-completions 0.10.0: the compat-nil arm's reasoning-model instruction role
   developer → system, pi #10741) — the ab8f9e3 lock-only bump carried no behavior echo;
   this one does.
5. **Verification.** The full battery at the delivered arm: the suite (1739/0F/0E/5S
   against the installed 0.10.0), the wire-golden gates (the PATH-NORMALIZED body
   literal `d7bb1b19…` — byte-held across the gem fixes because the rig mock models are
   `reasoning: false`), and the full 11-scenario battery sweep (zero screen movement;
   s9 ×3 cold; the s5 recorded wrap pair). The digester normalization mechanics are
   frozen in the gates — the builder never edits a gate.

### Output format

Each lane writes `build/I115-gem-wire-1.6-<lane>/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements (grounds/spec/AC
lines quoted verbatim + the objection), then RAW EVIDENCE ONLY: the capture manifest
(gem), the field-diff proof (gem), the artifact sha256 + the bundle-update transcript
(lock), the suite/battery legs' exact summary lines, and every command's exit code. The
lane's scratch capture drivers + outputs live under the lane's build dir (never committed
to the repo).

### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE` from the space root;
  `export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` is load-bearing for fetches +
  signed commits (the loop does not fetch).
- The v1.6.0 re-capture (scratch twins): copy `CAPTURE.mjs`/`CAPTURE-STRICT.mjs` from
  `gems/completions/spec/fixtures/wire/` to the lane's build dir, swap the `streamSimple`
  import to
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`,
  `node CAPTURE-<twin>.mjs <outdir>` → `CAPTURE_DONE 11` / `CAPTURE_DONE 2`; compare every
  manifest digest against FROZEN_DIGESTS (7+2 identical; the 6 movers at the Grounds §2
  literals).
- The fast-llm suite: `cd repos/fast-llm && unset BUNDLE_GEMFILE && bundle exec rspec`
  (~10 s; 290 examples at base).
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (~37 s at this seat;
  the 150 s gate budget holds).
- The rig-bearing caps prefix (every battery/wire leg): the fork override preamble FIRST;
  then the HERDR_*/detection scrubs + `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after each leg; SHORT out dirs only
  (`tmp/t115-<short>` — the pane-cut path-length hazard).

### Boundaries

- **May-touch — lane `gem`** (18 paths, the frozen ```lanes fence is the contract):
  `gems/completions/lib/fast/completions/{dialects,codec,protocol,version}.rb`,
  `gems/completions/docs/reference/dialects.md`, `gems/completions/CHANGELOG.md`,
  `gems/completions/spec/fast/completions/{wire_parity,dialects,codec,protocol}_spec.rb`,
  the 6 movers' fixture JSONs, `gems/completions/spec/fixtures/wire/CAPTURE.mjs`,
  `Gemfile.lock`. **May-touch — lane `lock`** (4 paths): `Gemfile`, `Gemfile.lock`,
  `test/agent_loop_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** the 9 byte-held fixtures + `CAPTURE-STRICT.mjs` (the strict surface
  is byte-stable across the whole range); every gem lib file outside the three fix sites;
  the gemspec; the gem's public surface otherwise frozen (the vocabulary stays CLOSED —
  the new key is the only addition); every gem spec file outside the four re-seated ones;
  tart's `models.rb` (DEFAULT_DIALECT rides the vocabulary default BY CONSTRUCTION — the
  flip needs NO tart lib change) + `agent/system_prompt.rb` (the `<docs>` pointer source);
  the rig, the scenarios, `identity.rb`; the s7 `max_completion_tokens` field (#9512 is
  ENTRY 3's); LaTeX (GATED, never a build item); the wire-golden/parity/battery GATES
  (frozen — the standing-fix digester is frozen in the fence).
- **Out-of-scope:** the 4 already-ported rows; the s5-wrap pair; session format;
  validation shapes; pi-extensions; the deviations ledger; the backlog residue (CJK /
  sniffing / D-0.1); ENTRY 3's (#10799, #9512) and ENTRY 4's (#9276, #10785) surfaces.
  No `git push` anywhere; no `gem push` (the owner's); no publish dependency (the lock
  re-pin is in-lane via the locally-installed artifact).

## Lane plan

Two lanes, ONE iteration, SEQUENTIAL by real dependency (the driver owns the ordering:
`gem` first — dispatch, judge, integrate; `lock` second — its first act builds +
installs the merged artifact). Both lanes' gates run at the frozen checkouts; the
declared-RED gates are `gem-state`, `lock-repin`, `lock-pins` (the genuinely-new
deliverables); everything else is GREEN at base (cold-verified this session, the
rehearsal stamp is the record).

```lanes
- name: gem
  repo: fast-llm
  touch:
    - gems/completions/lib/fast/completions/dialects.rb
    - gems/completions/lib/fast/completions/codec.rb
    - gems/completions/lib/fast/completions/protocol.rb
    - gems/completions/lib/fast/completions/version.rb
    - gems/completions/docs/reference/dialects.md
    - gems/completions/CHANGELOG.md
    - gems/completions/spec/fast/completions/wire_parity_spec.rb
    - gems/completions/spec/fast/completions/dialects_spec.rb
    - gems/completions/spec/fast/completions/codec_spec.rb
    - gems/completions/spec/fast/completions/protocol_spec.rb
    - gems/completions/spec/fixtures/wire/openai_ladder_on.json
    - gems/completions/spec/fixtures/wire/openai_ladder_off.json
    - gems/completions/spec/fixtures/wire/thinking_replay.json
    - gems/completions/spec/fixtures/wire/reasoning_details_replay.json
    - gems/completions/spec/fixtures/wire/cross_model_thinking_replay.json
    - gems/completions/spec/fixtures/wire/budget_field.json
    - gems/completions/spec/fixtures/wire/CAPTURE.mjs
    - Gemfile.lock
  effort: high
- name: lock
  repo: tart
  touch:
    - Gemfile
    - Gemfile.lock
    - test/agent_loop_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Both lanes `high` (the standing builder routing: zai/glm-5.3-flash · high;
  set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).

## Acceptance Criteria

**AC1.** The gem absorbs the three v1.6.0 wire fixes EXACTLY: the dialect vocabulary default
flips `supports_developer_role` true → false (pi-ai `openai-completions.js:1259-1265` +
`:890`; the shipped trio's explicit declarations byte-held); cross-model non-empty thinking
DROPS, never folds to text (`transform-messages.js:99-105`); the `tools: []` fallback on
tool history gates behind the new `requires_tools_with_tool_history` vocabulary key,
default false (`openai-completions.js:595-597` + detected `:1273`). The vocabulary stays
closed (the one new key is the only addition). (Gate: `gem-state`.)

**AC2.** The 6 movers re-pin EXACTLY at the frozen literals (Grounds §2 — openai_ladder_on
`a7569746…`, openai_ladder_off `5def24d7…`, thinking_replay `7093eff3…`,
reasoning_details_replay `f910f27e…`, cross_model_thinking_replay `7b737b8f…`,
budget_field `1e6dd9ae…`), the pre-repin literals are gone, and the 7 stable rows + both
zai_strict rows are byte-held — the strict-sampling surface byte-stable across the whole
1.1.0→1.6.0 range (the regression proof). The gem's own suite is green at BOTH arms (at
base the old table against the old bytes; delivered, the re-pinned table against the
re-captured v1.6.0 bytes — the fixed gem reproduces all 13 capture bytes byte-exactly,
proved at freeze time). (Gates: `gem-state`, `gem-suite`.)

**AC3.** The gem version bumps 0.9.0 → 0.10.0 (0.9.0 is the owner's published, checksummed
artifact — reusing it would collide), the repo-root lock records the PATH gem's 0.10.0, a
`## 0.10.0` CHANGELOG section lands, and the docs vocabulary table is coherent (15 keys,
the false default, the new row). The gem's public surface is otherwise frozen: the 47-file
byte-held table (the 9 byte-held fixtures + `CAPTURE-STRICT.mjs`, every lib file outside
the three fix sites, the gemspec, every spec file outside the four re-seated ones, the
untouched docs) holds at BOTH arms. (Gates: `gem-state`, `gem-scope`.)

**AC4.** tart's wire/session goldens are byte-held at the delivered arm under the
PATH-NORMALIZED body digester — the I114-ordered STANDING FIX lands in this entry's frozen
gate: the digester resolves the running oracle's package dir through tart's own
`SystemPrompt.pi_package_dir` and normalizes it to `<ORACLE_PKG>` before hashing; the
standing literal is `d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b`
(pointer-independent — the alt-install-path simulation at freeze time proves the literal
survives every future repin that moves the oracle install path; it supersedes the raw
`1497b893…` docket literal, which remains the recorded I114 judge state). TOOLS
`af3bf2d7…`, params `d4cc39c6…`, and the session goldens are unchanged; the `<cwd>` seat
pointer stays the I105-F9 same-path-swap adjudication. (Gate: `wire-golden`.)

**AC5.** tart's lock re-pins IN-LANE to the lane-built 0.10.0 artifact with NO publish
dependency: the Gemfile pin is the version-pin shape ("0.10.0" — I52 D8 stands, never a
path pin), the lock records `fast-completions (0.10.0)` resolved from the locally-installed
lane-built gem (bundler resolves an unpublished version only from the installed gem,
verified at freeze time; no checksum entry until the remote has it), and the seat-resolved
gem IS 0.10.0. Cold seats resolve only after the owner's `gem push` of the lane-built
artifact — the `114ea3` recorded-transient class, noted in the lane PR body; the publish
stays the owner's. (Gate: `lock-repin`.)

**AC6.** The two #10741 tart-side pins are RE-SEATED IN PLACE (never deleted): Pin 8
(`test_compat_nil_summarization_request_keeps_todays_shapes`) and Pin 9
(`test_switch_model_swaps_the_compat_dialect_and_restores`) assert `system` on the DEFAULT
dialect arm (compat nil — non-OpenAI hosts per pi v1.6.0 #10741; the v1.6.0 source cite
present), exactly ONE `developer` role assert remains (the zai explicit-true pin), the
system-role count is base+4, both def names are byte-held, agent_loop_test's def count
stays 70, suite membership stays 1739 at BOTH arms (0F/0E/5S; assertion counts never
pinned), and one Unreleased CHANGELOG entry documents the visible default-arm role change.
Nothing else rides in the file. (Gates: `lock-pins`, `suite-par`, `lock-scope`.)

**AC7.** Zero screen movement: the full settled-screen battery (s1–s10 + s16, s9 ×3 cold,
the s5 recorded both-arms wrap pair tolerated, the version-banner pair absent) is clean at
the delivered arm against the standing v1.6.0 oracle — the census's proof that these wire
fields never render on a settled screen, re-proved end-to-end. (Gate: `battery-sweep`.)

**AC8.** The standing oracle discipline is byte-held: the retired repos/pi clone
(`oracle-v1.1.0` @ `abe508e1b`, dist 1070 files / tree digest `c486fb88…` / boots 1.1.0)
and the promoted worktree (branch `oracle-v1.6.0` = tag `faac58588`, local-only, boots
1.6.0) never move; retirement ≠ deletion. (Gate: `oracle-pins`.)

Rehearsal declaration (pre-freeze, all ten gates cold-verified at the bases this session —
`repos/tart @ 72f8598` + `repos/fast-llm @ b4f1ea6`): GREEN at base — `oracle-pins`,
`wire-golden` (BODY `d7bb1b19…` ×2 cold + the alt-install simulation), `suite-par`
(1739/0F/0E/5S, wall 37 s), `battery-sweep` (13/13 legs ok), `lock-scope`, `gem-suite`
(290/0), `gem-scope`. Declared-RED at base (the genuinely-new deliverables, each with a
clean discriminating FAIL line) — `lock-repin` ("Gemfile does not pin 0.10.0"),
`lock-pins` ("developer-role assert count is 5 (want 1…)"), `gem-state` ("#10741: the
vocabulary default did not flip to false").
```gates
- id: oracle-pins
  ac: AC8
  cwd: repos/tart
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
- id: wire-golden
  ac: AC4
  cwd: repos/tart
  timeout: 600
  cmd: |
    # Carried from I114's frozen fence, AMENDED per the I114 verdict's
    # STANDING FIX (the pointer-derived-literal class, third strike:
    # I107/J1 base-root-pin, I102 BODY absolute-prefix, I114
    # oracle-package-dir): the body digester now PATH-NORMALIZES the
    # running oracle's package dir out of the <docs> triple before
    # hashing, resolving the pointer through tart's OWN
    # SystemPrompt.pi_package_dir on the rig's DEFAULT oracle — the
    # literal survives every future repin that moves the oracle install
    # path (proved by the alt-install-path simulation at freeze time).
    # The normalized literal d7bb1b19 (measured cold twice at 72f8598,
    # two different out dirs) SUPERSEDES the raw 1497b893 docket literal;
    # the <cwd> seat pointer stays the I105-F9 same-path-swap
    # adjudication (unchanged). TOOLS/params/session literals unchanged.
    # Private-tmux prefix + BOTH rail kill switches + HERDR_*/detection
    # scrubs.
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    TM=$(mktemp -d /tmp/t115tm.XXXXXX)
    H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
    rm -rf tmp/t115-wire
    env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run gems/tui-split-rig/scenarios/s1_text_turn.yml --out tmp/t115-wire >/dev/null 2>&1
    ec=$?
    tmux -S "$TM/default" kill-server 2>/dev/null
    rm -rf "$TM"
    [ "$ec" -eq 0 ] || { echo "FAIL wire-golden: rig ec=$ec (unknown-candidate classes present — check the tmux server env leak)"; exit 1; }
    dig=$(env -u BUNDLE_GEMFILE ruby -Ilib -Igems/tui-split-rig/lib -rjson -rdigest -e '
    require "tart"
    require "tui_split_rig"
    pkg = Tart::Agent::SystemPrompt.pi_package_dir(pi_bin: TuiSplitRig.resolve_pi_bin(env: {}))
    abort "oracle package dir unresolved (pi_package_dir walked past package.json)" unless pkg
    lines = File.readlines("tmp/t115-wire/run-1/tart-requests.jsonl")
    b = lines.map { |l| Digest::SHA256.hexdigest(JSON.generate(JSON.parse(l)).gsub("tmp/t115-wire/run-1/sandbox", "<SBX>").gsub(pkg, "<ORACLE_PKG>")) }
    t = Digest::SHA256.hexdigest(JSON.generate(JSON.parse(lines[0])["body"]["tools"]))
    puts "BODY=#{b[0]}"
    puts "NBODY=#{b.size}"
    puts "TOOLS=#{t}"')
    rm -rf tmp/t115-wire
    echo "$dig"
    printf '%s\n' "$dig" | grep -q 'NBODY=1$' || { echo "FAIL wire-golden: request count"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'BODY=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b$' || { echo "FAIL wire-golden: normalized message-body bytes moved"; exit 1; }
    printf '%s\n' "$dig" | grep -q 'TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15$' || { echo "FAIL wire-golden: TOOLS literal moved"; exit 1; }
    decl=$(env -u BUNDLE_GEMFILE ruby -Ilib -e 'require "tart"; require "digest"; require "json"; m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,"bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,"ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,"memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,"contact_supervisor"=>Tart::Tools::ContactSupervisor,"architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}; puts Digest::SHA256.hexdigest(m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n"))')
    [ "$decl" = "d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" ] || { echo "FAIL wire-golden: parameters digest moved ($decl)"; exit 1; }
    S=$(mktemp -d /tmp/t115sg.XXXXXX)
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
  ac: AC6
  cwd: repos/tart
  timeout: 600
  cmd: |
    # PARALLEL-ONLY (the owner law; serial retired). Membership: want =
    # 1739 flat — the measured 72f8598 base membership (re-measured cold
    # under this gate at freeze time). This lane declares ZERO new defs:
    # the two agent_loop_test pins are RE-SEATED in place (def names
    # byte-held — pins that pinned the pre-fix behavior are re-seated
    # with the fix, never deleted), so any new/renamed def fails this
    # gate. At the DELIVERED arm the suite runs against the locally
    # installed lane-built 0.10.0 artifact (the lock re-pin — cold seats
    # resolve only after the owner publishes; the recorded-transient
    # class). Assertion counts vary — NEVER pinned. No serial leg, no
    # -W0, no retry belt: any red is fatal (itemize-and-defend). The
    # fork override is set FIRST; Gemfile.lock is IN this lane's touch
    # set. Measurement prefix per the I112-I114 digests (PATH mise-shim
    # scrub + TART_* env scrub minus the exempt pair).
    P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)
    U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' | sed 's/^/-u /' | tr '\n' ' ')
    FORK=/Users/eric/architect/spaces/20261009-pi-port/repos/RatatuiRuby
    if [ "$(git -C "$FORK" rev-parse --abbrev-ref HEAD)" = "event-fd-seam" ]; then
      bundle config set --local local.ratatui_ruby "$FORK" >/dev/null 2>&1
    fi
    want=1739
    arm=absent
    grep -q 'fast-completions", "0.10.0"' Gemfile 2>/dev/null && arm=delivered
    echo "ARM=$arm want=$want"
    ck_dir=${T115_CACHE:-$PWD/t115cache}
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
      env $U -u BUNDLE_GEMFILE PATH="$P" TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par > /tmp/t115-sp-par.log 2>&1
      pec=$?
      pout=$(cat /tmp/t115-sp-par.log)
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
- id: battery-sweep
  ac: AC7
  cwd: repos/tart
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
    # convention (tmp/t115-<short3>): the parity-run-path anchor 'run-\d+/' is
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
      s="$1"; short=$(printf '%s' "$s" | cut -c1-3); out="tmp/t115-$short"
      TM=$(mktemp -d /tmp/t115tm.XXXXXX)
      H=$(env | grep '^HERDR_' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      V=$(env | grep -E '^(TERM_PROGRAM|TERMINAL_EMULATOR|KITTY_WINDOW_ID|GHOSTTY_RESOURCES_DIR|WEZTERM_PANE|ITERM_SESSION_ID|WT_SESSION|WARP_SESSION_ID|WARP_TERMINAL_SESSION_UUID)=' | cut -d= -f1 | sed 's/^/-u /' | tr '\n' ' ')
      rm -rf "$out"
      env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor TMUX_TMPDIR="$TM" gems/tui-split-rig/bin/tui-split-rig run "gems/tui-split-rig/scenarios/$s.yml" --out "$out" >"/tmp/t115-$short.log" 2>&1
      ec=$?
      tmux -S "$TM/default" kill-server 2>/dev/null
      rm -rf "$TM"
      verdict=$(env -u BUNDLE_GEMFILE ruby -rjson -e '
        s = ARGV[0]; ec = Integer(ARGV[1])
        wrap = ["+ of 2100 lines]", "-"].freeze
        j = JSON.parse(File.read("tmp/t115-#{s[0,3]}/summary.json"))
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
        *) ok=0; tail -5 "/tmp/t115-$short.log";;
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
- id: lock-repin
  ac: AC5
  cwd: repos/tart
  timeout: 300
  cmd: |
    # The lock re-pin discriminator (declared-RED at base: the committed
    # pin is the owner-published 0.9.0). GREEN only when tart's Gemfile
    # pins 0.10.0, the lock records fast-completions (0.10.0), AND the
    # seat-resolved gem IS 0.10.0 — the lane-built artifact, installed
    # locally (bundler resolves an unpublished version only from the
    # installed gem, verified at freeze time; the lock entry carries no
    # checksum until the remote has it). Cold seats resolve only after
    # the owner's gem push of the lane-built artifact — the 114ea3
    # recorded-transient class, recorded in the lane PR body.
    fail() { echo "FAIL lock-repin: $1"; exit 1; }
    grep -q '^gem "fast-completions", "0.10.0"$' Gemfile || fail "Gemfile does not pin 0.10.0"
    grep -q 'fast-completions (0.10.0)' Gemfile.lock || fail "Gemfile.lock does not record 0.10.0"
    v=$(env -u BUNDLE_GEMFILE bundle exec ruby -e 'require "fast/completions/version"; print Fast::Completions::VERSION' 2>/dev/null) || fail "bundle exec could not resolve the gem"
    [ "$v" = "0.10.0" ] || fail "seat-resolved gem is $v, not the lane-built 0.10.0"
    echo "LOCK_REPIN_OK pin=0.10.0 lock=0.10.0 resolved=$v"
  expect:
    exit_code: 0
    stdout_match: LOCK_REPIN_OK
- id: lock-pins
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The #10741 tart-side echo re-seating (declared-RED at base). The
    # two agent_loop_test pins that asserted the PRE-fix developer role
    # on the DEFAULT dialect arm (compat nil — Pin 8's main+summary
    # requests, Pin 9's boot+restore requests) are RE-SEATED to system,
    # the pi v1.6.0 #10741 letter for non-OpenAI hosts
    # (openai-completions.js:890 instructionRole + :1259-1265
    # supportsDeveloperRole = isOpenAI) — and NOTHING else rides in that
    # file: exactly ONE developer-role assert remains (the zai
    # explicit-true pin), the system-role assert count is exactly
    # base+4, both def names are byte-held, and the v1.6.0 source cite
    # is present. The CHANGELOG Unreleased entry documents the visible
    # default-arm role change (presence tripwires — the proof is the
    # judge reading the diff).
    fail() { echo "FAIL lock-pins: $1"; exit 1; }
    d=$(grep -c 'assert_equal "developer"' test/agent_loop_test.rb)
    [ "$d" = "1" ] || fail "developer-role assert count is $d (want 1 — only the zai explicit-true pin keeps developer)"
    sy=$(grep -c 'assert_equal "system"' test/agent_loop_test.rb)
    [ "$sy" = "10" ] || fail "system-role assert count is $sy (want 10 = base 6 + the 4 re-seats)"
    grep -q 'def test_compat_nil_summarization_request_keeps_todays_shapes' test/agent_loop_test.rb || fail "Pin 8 def name moved"
    grep -q 'def test_switch_model_swaps_the_compat_dialect_and_restores' test/agent_loop_test.rb || fail "Pin 9 def name moved"
    grep -q 'openai-completions.js:890' test/agent_loop_test.rb || fail "no v1.6.0 #10741 source cite"
    sed -n '/^## Unreleased/,/^## [0-9]/p' CHANGELOG.md | grep -q '0\.10\.0' || fail "CHANGELOG Unreleased does not mention 0.10.0"
    echo "LOCK_PINS_OK developer=1 system=10 cite=present changelog=entry"
  expect:
    exit_code: 0
    stdout_match: LOCK_PINS_OK
- id: lock-scope
  ac: AC6
  cwd: repos/tart
  timeout: 120
  cmd: |
    # The lock lane touch-set + frozen-neighbor guard. Base arm: porcelain
    # tolerance = the ^t[0-9] scratch caches (prefix-stripped matching,
    # the I109-verdict F-C corrective) — Gemfile.lock is IN this touch
    # set, so the I114 override-heal tolerance is moot. Lane arm: every
    # porcelain path is additionally INSIDE the 4-path frozen touch set.
    # The 19-file frozen-neighbor sha table byte-held at BOTH arms
    # (every sha generated programmatically at 72f8598 — never re-typed;
    # the 17 I114 neighbors re-verified identical at 72f8598, plus
    # models.rb and agent/system_prompt.rb — the #10741 seam and the
    # <docs> pointer source, byte-held by this lane). agent_loop_test.rb
    # is IN the touch set but its def count is held at 70 (the in-place
    # re-seating law the suite gate want=1739 depends on). repos outside
    # tart stay clean (-uno) — repos/pi + the promoted oracle live in
    # oracle-pins; repos/fast-llm is the gem lane sibling's repo.
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL lock-scope: $1"; exit 1; }
    touch_set="Gemfile Gemfile.lock test/agent_loop_test.rb CHANGELOG.md"
    stat_tmp=$(mktemp /tmp/t115lscope.XXXXXX)
    git status --porcelain | grep -vE '^\?\? t[0-9]' > "$stat_tmp" || true
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      p=$(printf '%s' "$line" | sed -E 's/^...//')
      hit=0
      for t in $touch_set; do [ "$p" = "$t" ] && hit=1; done
      [ "$hit" -eq 1 ] || fail "porcelain path outside the frozen touch set: $line"
    done < "$stat_tmp"
    rm -f "$stat_tmp"
    n=$(grep -c 'def test_' test/agent_loop_test.rb)
    [ "$n" = "70" ] || fail "agent_loop_test.rb def count moved ($n != 70 — re-seating is strictly in-place; the suite gate want=1739 depends on it)"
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
    hold 6ee0fe5bb6c602da46ee1ec7d6d6d66b749b37877b3019ecc8990ae6cbe33884 lib/tart/models.rb
    hold ad48b19f5bef4eeb9443eff28e669a670370db8fdc31d5534ca6ef65e9018acc lib/tart/agent/system_prompt.rb
    for r in pi fast-llm pi-extensions RatatuiRuby; do
      [ -z "$(git -C "$S/repos/$r" status --porcelain -uno)" ] || fail "repos/$r tracked tree dirty (outside this lane's scope)"
    done
    echo "LOCK_SCOPE_OK touch_set=4 neighbors=19 agent_loop_defs=70 outside_repos=clean"
  expect:
    exit_code: 0
    stdout_match: LOCK_SCOPE_OK
- id: gem-suite
  ac: AC2
  cwd: repos/fast-llm
  timeout: 600
  cmd: |
    # The gem's own suite (the plan's AC): green at BOTH arms — at base
    # the frozen table asserts the v1.1.0-era fixture bytes against the
    # pre-fix behavior; delivered, the re-pinned table asserts the
    # v1.6.0 capture bytes against the fixed behavior. The rspec summary
    # line is the check (example count UNPINNED — the re-seated + new
    # pins move it; assertion counts never pinned). Known flake: the
    # telemetry median tripwire can flake on a loaded seat (measured
    # 1/5 at freeze time) — a single flake is the re-run adjudication
    # class, never an auto-kill (record it in the report; the judge
    # re-runs).
    out=$(env -u BUNDLE_GEMFILE bundle exec rspec 2>&1); ec=$?
    printf '%s\n' "$out" | grep -E 'examples, ' | tail -1
    [ "$ec" -eq 0 ] || { echo "FAIL gem-suite: rspec ec=$ec"; printf '%s\n' "$out" | grep -E 'Failure/Error|examples, ' | head -20; exit 1; }
    printf '%s\n' "$out" | grep -qE '[0-9]+ examples, 0 failures' || { echo "FAIL gem-suite: no clean summary line"; exit 1; }
    echo "GEM_SUITE_OK"
  expect:
    exit_code: 0
    stdout_match: GEM_SUITE_OK
- id: gem-state
  ac: AC1
  cwd: repos/fast-llm
  timeout: 120
  cmd: |
    # The three-fix + re-pin discriminator (declared-RED at base: every
    # check names the delivered state, absent at b4f1ea6). #10741: the
    # dialect vocabulary default flips supports_developer_role true ->
    # false (pi-ai openai-completions.js:1259-1265
    # supportsDeveloperRole = isOpenAI + :890 instructionRole; the
    # shipped trio's explicit declarations stay byte-held — gem-scope
    # holds them inside dialects.rb's touched file by the re-pinned
    # table's own byte-parity). #10995: cross-model non-empty thinking
    # DROPS (transform-messages.js:99-105), never folds to text — the
    # pre-fix fold literal must be GONE. #11843: the tools:[] fallback
    # on tool history is gated behind the new
    # requires_tools_with_tool_history vocabulary key (default false,
    # pi-ai openai-completions.js:595-597 + detected :1273). Version
    # 0.9.0 -> 0.10.0 (the owner published 0.9.0; reusing it would
    # collide with the checksummed installed artifact). The 6 movers'
    # FROZEN_DIGESTS literals re-pinned EXACTLY (measured cold from the
    # worktree pi-ai re-capture at freeze time); the 6 pre-repin
    # literals GONE. The repo-root lock records the PATH gem's 0.10.0.
    # CHANGELOG 0.10.0 section + the docs vocabulary table row +
    # default flip (presence tripwires; the judge reads the diff).
    FL=gems/completions
    fail() { echo "FAIL gem-state: $1"; exit 1; }
    grep -q 'supports_developer_role: \[false, nil\]' $FL/lib/fast/completions/dialects.rb || fail "#10741: the vocabulary default did not flip to false"
    grep -q 'supports_developer_role: \[true, nil\]' $FL/lib/fast/completions/dialects.rb && fail "#10741: the pre-fix true default is still present"
    grep -q 'requires_tools_with_tool_history: \[false, nil\]' $FL/lib/fast/completions/dialects.rb || fail "#11843: no requires_tools_with_tool_history vocabulary key (default false)"
    grep -qF '[{type: :text, text: block[:thinking]}]' $FL/lib/fast/completions/codec.rb && fail "#10995: the cross-model text-fold is still present"
    grep -q 'elsif dialect.requires_tools_with_tool_history && tool_history?(messages)' $FL/lib/fast/completions/protocol.rb || fail "#11843: the tools gate is not behind the compat letter"
    grep -q 'VERSION = "0.10.0"' $FL/lib/fast/completions/version.rb || fail "version.rb is not 0.10.0"
    grep -q 'a7569746d7d76f927e56a63935c34c6005bca38f48346a572d858e86db6a8c77' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for openai_ladder_on is absent"
    grep -q '5def24d7711819d5a609d94b515c3c89bf05e4b1b36434dab4ff2923a9aa2533' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for openai_ladder_off is absent"
    grep -q '7093eff382dc5af5f2cb74f1d031b8b3e5330cc85f899b1b4858c550b57bc89a' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for thinking_replay is absent"
    grep -q 'f910f27e72efaf5dca1be07ab7703830482c093fc0e46efe8503d5263830cb6a' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for reasoning_details_replay is absent"
    grep -q '7b737b8f59590d748f31286aa597ec87e1933fd59fb853069e4756994e4d891f' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for cross_model_thinking_replay is absent"
    grep -q '1e6dd9ae04ff155060a4ea65fea65e8680ff5d22d232e20c83d8f0d210d5d00f' $FL/spec/fast/completions/wire_parity_spec.rb || fail "the re-pinned digest for budget_field is absent"
    grep -q 'b05b45aeb3a4f7bdfa12d142e839882855688a246ead4d016fbe474188dfaed2' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for openai_ladder_on is still pinned"
    grep -q '60914406494e2e8403de6b932f01cd5d901c9ae4c4de75e283b25656fa6304b1' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for openai_ladder_off is still pinned"
    grep -q 'c9259d5da9ca8c63186522c24b9bdfd1fe81aa0903187b0f50634b56eb3c7e6c' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for thinking_replay is still pinned"
    grep -q 'c21da08d520e246652b33bedf76d89db581692a7775de5181dc8c63013a0ae4e' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for reasoning_details_replay is still pinned"
    grep -q '809a9b7ecc99399379031524ed5810677e31c22cac2f64eb6e728602ea5939fc' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for cross_model_thinking_replay is still pinned"
    grep -q 'fb29e70650e9708f394c319d3c8ecacb840c134d214f9ce2747151356b86d1b7' $FL/spec/fast/completions/wire_parity_spec.rb && fail "the pre-repin digest for budget_field is still pinned"
    grep -q 'fast-completions (0.10.0)' Gemfile.lock || fail "the repo-root lock does not record the PATH gem's 0.10.0"
    grep -q '^## 0.10.0' $FL/CHANGELOG.md || fail "no 0.10.0 CHANGELOG section"
    grep -q '`requires_tools_with_tool_history` | `false` | boolean |' $FL/docs/reference/dialects.md || fail "the docs vocabulary table has no requires_tools_with_tool_history row"
    grep -q '`supports_developer_role` | `false`' $FL/docs/reference/dialects.md || fail "the docs vocabulary table still shows the true default"
    echo "GEM_STATE_OK fixes=3 version=0.10.0 repin=6 stale=0"
  expect:
    exit_code: 0
    stdout_match: GEM_STATE_OK
- id: gem-scope
  ac: AC3
  cwd: repos/fast-llm
  timeout: 120
  cmd: |
    # The gem lane touch-set + frozen-neighbor guard (GREEN at BOTH arms;
    # a declared regression guard — these bytes are the deliverable's
    # "otherwise frozen" surface). Base arm: the canonical tree is clean.
    # Lane arm: every porcelain path is INSIDE the 18-path frozen touch
    # set. The 47-file sha table byte-held at BOTH arms (every sha
    # generated programmatically at b4f1ea6 — never re-typed): the 7
    # byte-stable fixtures + both strict fixtures + CAPTURE-STRICT.mjs
    # (the strict surface is byte-stable across the whole 1.1.0-1.6.0
    # range — the census + this entry's re-capture prove it), every lib
    # file outside the three fix sites, the gemspec, every spec file
    # outside the four re-seated ones, the untouched docs, the
    # repo-root Gemfile. repos outside fast-llm stay clean (-uno).
    S=/Users/eric/architect/spaces/20261009-pi-port
    fail() { echo "FAIL gem-scope: $1"; exit 1; }
    touch_set="gems/completions/lib/fast/completions/dialects.rb gems/completions/lib/fast/completions/codec.rb gems/completions/lib/fast/completions/protocol.rb gems/completions/lib/fast/completions/version.rb gems/completions/docs/reference/dialects.md gems/completions/CHANGELOG.md gems/completions/spec/fast/completions/wire_parity_spec.rb gems/completions/spec/fast/completions/dialects_spec.rb gems/completions/spec/fast/completions/codec_spec.rb gems/completions/spec/fast/completions/protocol_spec.rb gems/completions/spec/fixtures/wire/openai_ladder_on.json gems/completions/spec/fixtures/wire/openai_ladder_off.json gems/completions/spec/fixtures/wire/thinking_replay.json gems/completions/spec/fixtures/wire/reasoning_details_replay.json gems/completions/spec/fixtures/wire/cross_model_thinking_replay.json gems/completions/spec/fixtures/wire/budget_field.json gems/completions/spec/fixtures/wire/CAPTURE.mjs Gemfile.lock"
    stat_tmp=$(mktemp /tmp/t115gscope.XXXXXX)
    git status --porcelain > "$stat_tmp" || true
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      p=$(printf '%s' "$line" | sed -E 's/^...//')
      hit=0
      for t in $touch_set; do [ "$p" = "$t" ] && hit=1; done
      [ "$hit" -eq 1 ] || fail "porcelain path outside the frozen touch set: $line"
    done < "$stat_tmp"
    rm -f "$stat_tmp"
    hold() {
      want=$1; shift
      for f in "$@"; do
        got=$(shasum -a 256 "$f" | cut -d' ' -f1)
        [ "$got" = "$want" ] || fail "frozen neighbor moved: $f ($got != $want)"
      done
    }
    hold 3d73bfe285a8ea13a1a6cadc92223e7c59825186be64f2f0d9946d8f38492c54 gems/completions/spec/fixtures/wire/fireworks_plain.json
    hold 40f90830ab4701efa90b7508e42ef338516179ea8dced14786752b65e6b5796c gems/completions/spec/fixtures/wire/zai_on.json
    hold 9b6f7479b9aa795c7cc139e86c2dfe1c9237fa397ca63bd7864173735d68789e gems/completions/spec/fixtures/wire/zai_off.json
    hold 7539bc651ef24971f86b97dc807fbb89b0df7c058ae412732b38b57388d3b8ba gems/completions/spec/fixtures/wire/deepseek_on.json
    hold da91454297e4697f6001b1d3f8eda20bc1c58cd7526c801c761a574df7bb2b8f gems/completions/spec/fixtures/wire/tool_roundtrip.json
    hold ee40a1e098063cd6e71289c26f51da0fa1f701e25f2a86bb8637d7609b07727d gems/completions/spec/fixtures/wire/zai_strict_tool.json
    hold 70df5cc951d9f8935247a4f3b2635d863a56f8eb45ac4bd456ad05f432f35419 gems/completions/spec/fixtures/wire/zai_strict_undeclared.json
    hold 1e8c61448aae056adb69503056d8e4bbcbde2948bd7fa0c5e8a61e35324c7128 gems/completions/spec/fixtures/wire/CAPTURE-STRICT.mjs
    hold 0b1b0befe17c7f0e270d2e63cb7620eac882dd166b4f897ad74aee31846b8b04 gems/completions/lib/fast/completions.rb
    hold 9cd512fe692d5e48736245a86fa4c029f8ca0652b6286910393a7e47b90951a9 gems/completions/lib/fast/completions/chat.rb
    hold 6ab79abd0894a6b61ed2c55e316a0a10de59bd6800b7316bf183c18818f2c444 gems/completions/lib/fast/completions/client.rb
    hold 0928bb0150a388d4fa3adbb8479b3a8a64189711fa106c1e8ccb87087a5c8348 gems/completions/lib/fast/completions/sse.rb
    hold 7011adf3ebaa2ca1ee81fe04172678f70923948ebebb9a67d98ca8d88dd3830b gems/completions/lib/fast/completions/tool.rb
    hold e6f1b3c2ee32046d10e32952b9eb1dc972eac2a08d32e30a18d4a8b90515914b gems/completions/lib/fast/completions/types.rb
    hold de5b06141994e1851e7922167233e1ad509e93b262e8bf717c7f430287b12f02 gems/completions/lib/fast/completions/args_streamer.rb
    hold a0cc03dffa7a38bd404dfff267eac1336470360999108d51a07ab2dead6c0f42 gems/completions/lib/fast/completions/cancellation.rb
    hold dd9a3567c3814106ed9ef6cb5666e80082efd70898579226661fe2fef3b5aaa2 gems/completions/lib/fast/completions/telemetry.rb
    hold 17b03baa1cda3c7ef31380cff9da9c3e44d3873eb00355b3a14c61ee3cab2c68 gems/completions/lib/fast/completions/constrained_sampling.rb
    hold c1f593439da1b8cb06e49d7762c456d0c359e15348588669080f6b33c5e61f76 gems/completions/lib/fast/completions/errors.rb
    hold eab88e14aa8ac02115e2ce98a0bb7cc03fb8132d617cb344c25bb078cd1970c2 gems/completions/fast-completions.gemspec
    hold 62df27fac4e3559cc875946abb3d2d32570652e7625371a95365d6350ee21db4 gems/completions/spec/spec_helper.rb
    hold d5b7ed7841eedd25096dfa1369db4348b756e11c662eff666988994f20f2bc76 gems/completions/spec/support/mock_llm_server.rb
    hold 339320caae44a98c051c8554f4e9616f18a5ff3d06fc40dba6f925b6d0f2a33a gems/completions/spec/fast/completions/sse_spec.rb
    hold d03cd48c2088952c9924ad6baa0a389fd52af6a95f42f501a6075f8c3be90893 gems/completions/spec/fast/completions/cancellation_spec.rb
    hold 823b80c75b068874fe52c0c23c828de8ad074b2413a377c1efdca72baedd354a gems/completions/spec/fast/completions/client_spec.rb
    hold 68a1e58cc0e27db56feebbab10790ba63550e3c15da0970c0de2c2516c097cfb gems/completions/spec/fast/completions/args_streamer_spec.rb
    hold ff748634e86f3cf1c198d54908e565c74f76170948be059109af4fea09bcb06c gems/completions/spec/fast/completions/chat_spec.rb
    hold a7639fbd3cfd6dc1f2d336cf0560bbd099b23f7f84656deb96d5a2063bfd81db gems/completions/spec/fast/completions/constrained_sampling_spec.rb
    hold ee8c9b53974636be18212902b53dbeea693e468a8c34db23ef1c9c5e3f5fd3a0 gems/completions/spec/fast/completions/tool_spec.rb
    hold f01f44cacbe16825124fe38e0e33527dfa44226205d71a555e8df7990ecd5019 gems/completions/spec/fast/completions/malformed_wire_spec.rb
    hold cdac1f8ebfceda5a4434ce07a77c34784ac976dd9f2fe965b3d037e6059c2ae9 gems/completions/spec/fast/completions/docs_links_spec.rb
    hold 26f088d8351af55fdcbb1dae67cede003c7674c783d54ec3f41da5e7f4976c4a gems/completions/spec/fast/completions/telemetry_spec.rb
    hold 58fb256e3b2c75d516c16f5a0ca04c9ab411ca6b8f0cbbefc0f011d993bb5ba0 gems/completions/spec/fast/completions/errors_spec.rb
    hold 38b793a13d668a94f283914c6ac59453b1a4c8569a64074971dca2ca438e8a58 gems/completions/spec/fast/completions/raw_stream_spec.rb
    hold df847193471e60786b52da213f9d9a21500024119907ee11d274ca14c91f7fa2 gems/completions/spec/fast/completions/stream_cancel_spec.rb
    hold 044744d06dce87d1d0f9aed2f62326ca8e20156d8cfe68b8f90937f516664c53 gems/completions/spec/fast/completions/batch_cancel_spec.rb
    hold cf71e1bdc82af46fbae9a1c50df0e356432112625aafdab24cf607e74bb6f3b0 gems/completions/spec/fast/completions/tool_concurrency_spec.rb
    hold 18b69e769b7d80d11add897ea1316823237a42f1dfc151c80b9872317bee5a8e gems/completions/spec/fast/completions/tool_args_failure_spec.rb
    hold bda8c863addf27450afe0f9b035f10c25288cf505300be7e2dbfa7fb15372163 gems/completions/README.md
    hold 8a0266566fd4eabd7fcf313bce72443eab027b38dedab822a18ab4c86a241059 gems/completions/docs/reference/errors.md
    hold 9b4a175fcd90b1fcfde129a4b11908bd17d528a400c2ca8d86ac9470989aef7a gems/completions/docs/reference/raw-stream.md
    hold 7e2c7491e2e262acddb42b6d687357502a921d8e20167959b482383e45a3ee2e gems/completions/docs/reference/stream-events.md
    hold 93960fcd3ae362a502b53f0ca6e2d65a6c3937316c057e6914870cfdeb1e2b4a gems/completions/docs/reference/telemetry.md
    hold 382817b086fb3cf7241f5bc51f94e989f03b68aabe2da07d3860ff97218f84a7 gems/completions/docs/reference/tools.md
    hold 680dbadfa4516230cdb1cfcfd5d874172ed2c4719419ec1e47b10caa3ba0a638 gems/completions/docs/explanation/why-dialects-as-data.md
    hold 36f39ad1f4468937d4d29f58e3acb3befd5095e55b2add072b555c7a461c6bfe gems/completions/docs/how-to/declare-a-custom-dialect.md
    hold 7b9544bc9166a81c1f5efbb5e081ec30448b6cd497cdcfca4717e64d1901f2d6 Gemfile
    for r in tart pi pi-extensions RatatuiRuby; do
      [ -z "$(git -C "$S/repos/$r" status --porcelain -uno)" ] || fail "repos/$r tracked tree dirty (outside this lane's scope)"
    done
    echo "GEM_SCOPE_OK touch_set=18 neighbors=47 outside_repos=clean"
  expect:
    exit_code: 0
    stdout_match: GEM_SCOPE_OK
```

## Builder Prompt

### gem

You are the BUILDER for lane `gem` of architect iteration I115 `gem-wire-1.6`
(the pi-1.6-repin plan's ENTRY 2 — repo fast-llm). You are a tart subagent
executing a frozen contract; the Specification below is verbatim-binding.
The other lane (`lock`, repo tart) dispatches ONLY after this lane is judged +
integrated — its builder re-pins tart against YOUR merged 0.10.0 artifact, so
your tree must be exactly the contract.

YOUR LANE'S DELIVERABLE, in one paragraph: absorb the three v1.6.0 wire fixes
(#10741 the dialect vocabulary default flips supports_developer_role true ->
false; #10995 cross-model non-empty thinking DROPS, never folds to text;
#11843 the tools:[] fallback on tool history gates behind a new
requires_tools_with_tool_history vocabulary key, default false), re-pin the 6
moved FROZEN_DIGESTS rows + their fixture bytes EXACTLY at the frozen literals
(measured cold from the worktree pi-ai re-capture this session — do not
re-derive, re-CAPTURE and require the manifest to match), bump the version
0.9.0 -> 0.10.0, update the repo-root Gemfile.lock, the CHANGELOG, the dialects
docs table, CAPTURE.mjs's provenance, and RE-SEAT (never delete) the 5 pre-fix
spec pins + add the fixed-semantics pins inside the same three spec files.

MAY-TOUCH (the frozen 18-path touch set — nothing else in the repo):
gems/completions/lib/fast/completions/{dialects,codec,protocol,version}.rb,
gems/completions/docs/reference/dialects.md, gems/completions/CHANGELOG.md,
gems/completions/spec/fast/completions/{wire_parity,dialects,codec,protocol}_spec.rb,
the 6 movers' fixture JSONs under gems/completions/spec/fixtures/wire/ (openai_ladder_on,
openai_ladder_off, thinking_replay, reasoning_details_replay,
cross_model_thinking_replay, budget_field), gems/completions/spec/fixtures/wire/CAPTURE.mjs,
Gemfile.lock.

MUST-NOT: the 9 byte-held fixtures + CAPTURE-STRICT.mjs (byte-stable across the
whole range — the regression proof); every lib file outside the three fix
sites; the gemspec; the vocabulary stays CLOSED (the one new key is the only
addition); every spec file outside the four re-seated ones; any repo outside
fast-llm; NO git push, NO gem push, NO gem build/install into the shared gem
home in THIS lane (that is the lock lane's first act, against your MERGED
tree); never edit an architect gate (frozen); never chase the s7
max_completion_tokens field (#9512 is ENTRY 3's, tart-side) or LaTeX (GATED,
never a build item).

MEASURED FACTS (spec-time, cold — trust these): base = fast-llm main
b4f1ea6, VERSION 0.9.0, suite 290/0 (~10s: cd repos/fast-llm && unset
BUNDLE_GEMFILE && bundle exec rspec); wire_parity_spec.rb sha 8f6a5cbe…; the
fixture tree digest a97ed89c… (absolute-path form). The 6 movers' new v1.6.0
digests are frozen in the Grounds/AC — your re-capture MUST reproduce them
byte-exactly (the scratch-twin drivers: copy CAPTURE.mjs + CAPTURE-STRICT.mjs
to your build dir, swap the streamSimple import to
build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js,
node <twin> <outdir> -> CAPTURE_DONE 11 / CAPTURE_DONE 2; the 7 stable + both
strict rows must come back IDENTICAL — that is the regression proof). A
FULLY-FIXED scratch 0.10.0 gem already reproduced all 13 capture bytes
byte-exactly and the only suite failures it caused were the 5 pre-fix pins
named in the contract — the fixes are exactly right; your job is landing them
cleanly. Known flake: the telemetry median tripwire can flake on a loaded
seat (1/5 at spec time) — re-run once and record it, never weaken the pin.

HAZARDS: the string-literal authoring hazard (verify hit-counts after every
scripted patch — greps in the frozen gates match exact literals); hermetic
captures only (the TCP mock, no network, no API keys); assertion/example
counts are never pinned by gates — do not pin them yourself; write your
scratch + capture outputs under build/I115-gem-wire-1.6-gem/, never into the
repo; the gemspec must be built from its own directory IF ever built (the I51
law — not this lane's job).


- **Objective.** Close the wire-parity half of the ratified REPIN (BRIEF §8 — the
  exact-parity program; the plan's ENTRY 2): the fast-completions gem absorbs the three
  v1.6.0 wire fixes (#10741 vocabulary default, #10995 cross-model thinking drop, #11843
  tools-on-history gating) so tart's declared traffic matches the new oracle's wire shapes,
  the 6 moved frozen digests re-pin EXACTLY (the 7 stable + 2 strict rows byte-held — the
  regression proof), the gem version bumps 0.9.0 → 0.10.0, tart's lock re-pins to the
  lane-built artifact IN-LANE (no publish dependency; the rubygems publish stays the
  owner's), the two tart pins that asserted the pre-fix #10741 role re-seat in place, and
  the I114-ordered STANDING FIX lands in the wire-golden gate (path-normalized body
  hashing). Zero screen movement (the census: these wire fields never render on a settled
  screen). The s7 `max_completion_tokens` field is ENTRY 3's tart-side cure (#9512),
  FENCED OUT — never chase it in the gem.

- **Base state (Grounds §0).** fast-llm `b4f1ea6` on main (the owner's PR #11 + 0.9.0
  publish landed mid-program; the fresh standing base per the PR-#28 precedent; version
  0.9.0). tart `72f8598` on `project/ratatui-event-fd-seam` (I114 integrated; suite
  1739/0F/0E/5S; PR #31 open). The promoted oracle `build/pi-oracle-v1.6.0/` is the
  standing parity oracle; the retired v1.1.0 clone + dist are byte-stable.

- **Sequencing (the driver owns it).** Lane `gem` (fast-llm) dispatches, lands, is judged,
  and integrates FIRST. Lane `lock` (tart) dispatches ONLY after the gem lane is
  integrated: its first act is building + installing the MERGED 0.10.0 artifact from the
  integrated fast-llm standing tree (`gem build` in `gems/completions` — build from that
  directory, the I51 gemspec-invocation law; `gem install <artifact>` into the seat's gem
  home), then re-pinning tart against the installed artifact. Never `gem push` — the
  owner's.

#### Lane `gem` contract (repo fast-llm, base b4f1ea6)

1. **#10741 — the dialect vocabulary default flips.** `dialects.rb:19`
   `supports_developer_role: [true, nil]` → `[false, nil]` (pi-ai
   `openai-completions.js:1259-1265` `supportsDeveloperRole = isOpenAI` + `:890`
   `instructionRole`). The shipped trio's explicit declarations (`:zai`/`:deepseek`
   `supports_developer_role false`; `:fireworks` the empty declaration riding the new
   default) stay byte-held — the fix is the DEFAULT alone. The vocabulary comment cites the
   v1.6.0 sources.
2. **#10995 — cross-model non-empty thinking DROPS.** `codec.rb`
   `normalize_thinking_block`'s cross-model fall-through `[{type: :text, text:
   block[:thinking]}]` → `[]` (pi-ai `transform-messages.js:99-105`: "Thinking from
   another model is dropped" — never folds to text). The redacted arm (cross-model drop),
   the same-model signature keep, and the empty-text drop are UNCHANGED (the census: the
   same-model arms of thinking_replay / reasoning_details_replay never move).
3. **#11843 — the `tools: []` fallback gates behind the compat letter.** New vocabulary
   key `requires_tools_with_tool_history: [false, nil]` (pi-ai
   `openai-completions.js:595-597` + the detected default `:1273`); `protocol.rb:98-100`
   becomes `elsif dialect.requires_tools_with_tool_history && tool_history?(messages)`.
   No shipped dialect declares it true (pi's detected default is false everywhere).
4. **The digest re-pin.** Re-capture via SCRATCH copies of the drivers (the I113 leg-10
   discipline — the in-repo drivers are never executed for capture): swap the
   `streamSimple` import to the worktree pi-ai dist
   (`build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`),
   run hermetically, and require the manifest to show the 7 stable rows + both zai_strict
   rows byte-identical to FROZEN_DIGESTS and the 6 movers EXACTLY at the Grounds §2
   literals. Then re-pin: the 6 movers' fixture `request_body` bytes (from the capture
   outputs), the FROZEN_DIGESTS entries, and `CAPTURE.mjs`'s header digest lines + import
   line + a dated provenance note (the driver, re-imported at the v1.6.0 dist, reproduces
   all 11 current fixture bytes — provenance that actually reproduces the frozen bytes).
   `CAPTURE-STRICT.mjs` and the 9 byte-held fixtures stay byte-held (the gem-scope table).
5. **Version + docs + changelog.** `version.rb` 0.9.0 → 0.10.0; the repo-root
   `Gemfile.lock` records the PATH gem's 0.10.0 (`bundle install` after the bump); a
   `## 0.10.0` CHANGELOG section (the three fixes, the digest re-pin, the
   captures-provenance move); `docs/reference/dialects.md`'s vocabulary table: 15 keys,
   `supports_developer_role` default `false`, the `requires_tools_with_tool_history` row,
   and any prose that still claims the true default or 14 keys.
6. **Spec re-seatings + new pins.** RE-SEAT (never delete) the 5 pre-fix pins:
   `dialects_spec:9` (defaults), `:71` (the 14-key vocabulary pin → 15, with the new key
   last in canonical order), `codec_spec:76` (the cross-model fold pin → the drop),
   `:191` (the developer-default pin → system), `protocol_spec:80` (the unconditional
   `tools: []` pin → the gated shape). ADD pins for the fixed semantics: the default-flip
   (an undeclared dialect gets system for a reasoning model; an explicit `true`
   declaration still gets developer — pi's own API hosts opt in), the cross-model drop
   (positive + redacted arms), and BOTH #11843 arms (default: no `tools` key on
   tool-history-without-declared-tools; a dialect declaring
   `requires_tools_with_tool_history true`: `tools: []`). All inside the three re-seated
   spec files — no new spec file.
7. **Verification.** The gem suite green (`bundle exec rspec` from the repo root — at
   base 290/0; the count self-derives). Known flake: the telemetry median tripwire can
   flake on a loaded seat — re-run, record it, never weaken the pin. Record the capture
   manifest + the field-level diff proof (5 movers on the role field alone;
   cross_model on role + content `"let me thinkHi!"` → `"Hi!"`) in the report.

#### Lane `lock` contract (repo tart, base 72f8598)

1. **Build + install the MERGED artifact.** After the gem lane is integrated:
   `cd <fast-llm standing tree>/gems/completions && gem build fast-completions.gemspec`
   (build from that directory — the I51 law), then `gem install
   fast-completions-0.10.0.gem` into the seat. Record the artifact's sha256 in the report
   (the owner's `gem push` publishes THAT EXACT FILE).
2. **The lock re-pin.** `Gemfile`: `gem "fast-completions", "0.9.0"` → `"0.10.0"`
   (the version-pin shape stands — I52 D8; never a path pin). `bundle update
   fast-completions` re-pins the lock (bundler resolves the unpublished version from the
   locally-installed gem — verified at freeze time; the lock entry carries no checksum
   until the remote has it). Fallback if `bundle update` misbehaves: `bundle lock
   --update fast-completions`. The lock-lane PR body carries the recorded-transient note
   (cold seats resolve only after the owner's publish — the 114ea3 class).
3. **The two #10741 pin re-seats (IN PLACE, nothing else rides in the file).**
   `test/agent_loop_test.rb`: Pin 8
   (`test_compat_nil_summarization_request_keeps_todays_shapes`) — the main + summary
   request role asserts `:483`/`:486` `developer` → `system`; Pin 9
   (`test_switch_model_swaps_the_compat_dialect_and_restores`) — the boot + restore
   asserts `:517`/`:525` `developer` → `system`. Update the two pins' comments to cite the
   v1.6.0 sources (`openai-completions.js:890` instructionRole + `:1259-1265`
   `supportsDeveloperRole = isOpenAI` — non-OpenAI hosts get system; the default arm is
   non-OpenAI). The zai explicit-true pin (`:404`, `zai_compat(supports_developer_role:
   true)`) KEEPS `developer` — explicit declarations still opt in. Def names byte-held;
   suite membership stays 1739.
4. **CHANGELOG.** One Unreleased entry documenting the visible default-arm role change
   (fast-completions 0.10.0: the compat-nil arm's reasoning-model instruction role
   developer → system, pi #10741) — the ab8f9e3 lock-only bump carried no behavior echo;
   this one does.
5. **Verification.** The full battery at the delivered arm: the suite (1739/0F/0E/5S
   against the installed 0.10.0), the wire-golden gates (the PATH-NORMALIZED body
   literal `d7bb1b19…` — byte-held across the gem fixes because the rig mock models are
   `reasoning: false`), and the full 11-scenario battery sweep (zero screen movement;
   s9 ×3 cold; the s5 recorded wrap pair). The digester normalization mechanics are
   frozen in the gates — the builder never edits a gate.

#### Output format

Each lane writes `build/I115-gem-wire-1.6-<lane>/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements (grounds/spec/AC
lines quoted verbatim + the objection), then RAW EVIDENCE ONLY: the capture manifest
(gem), the field-diff proof (gem), the artifact sha256 + the bundle-update transcript
(lock), the suite/battery legs' exact summary lines, and every command's exit code. The
lane's scratch capture drivers + outputs live under the lane's build dir (never committed
to the repo).

#### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE` from the space root;
  `export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` is load-bearing for fetches +
  signed commits (the loop does not fetch).
- The v1.6.0 re-capture (scratch twins): copy `CAPTURE.mjs`/`CAPTURE-STRICT.mjs` from
  `gems/completions/spec/fixtures/wire/` to the lane's build dir, swap the `streamSimple`
  import to
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`,
  `node CAPTURE-<twin>.mjs <outdir>` → `CAPTURE_DONE 11` / `CAPTURE_DONE 2`; compare every
  manifest digest against FROZEN_DIGESTS (7+2 identical; the 6 movers at the Grounds §2
  literals).
- The fast-llm suite: `cd repos/fast-llm && unset BUNDLE_GEMFILE && bundle exec rspec`
  (~10 s; 290 examples at base).
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (~37 s at this seat;
  the 150 s gate budget holds).
- The rig-bearing caps prefix (every battery/wire leg): the fork override preamble FIRST;
  then the HERDR_*/detection scrubs + `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after each leg; SHORT out dirs only
  (`tmp/t115-<short>` — the pane-cut path-length hazard).

#### Boundaries

- **May-touch — lane `gem`** (18 paths, the frozen ```lanes fence is the contract):
  `gems/completions/lib/fast/completions/{dialects,codec,protocol,version}.rb`,
  `gems/completions/docs/reference/dialects.md`, `gems/completions/CHANGELOG.md`,
  `gems/completions/spec/fast/completions/{wire_parity,dialects,codec,protocol}_spec.rb`,
  the 6 movers' fixture JSONs, `gems/completions/spec/fixtures/wire/CAPTURE.mjs`,
  `Gemfile.lock`. **May-touch — lane `lock`** (4 paths): `Gemfile`, `Gemfile.lock`,
  `test/agent_loop_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** the 9 byte-held fixtures + `CAPTURE-STRICT.mjs` (the strict surface
  is byte-stable across the whole range); every gem lib file outside the three fix sites;
  the gemspec; the gem's public surface otherwise frozen (the vocabulary stays CLOSED —
  the new key is the only addition); every gem spec file outside the four re-seated ones;
  tart's `models.rb` (DEFAULT_DIALECT rides the vocabulary default BY CONSTRUCTION — the
  flip needs NO tart lib change) + `agent/system_prompt.rb` (the `<docs>` pointer source);
  the rig, the scenarios, `identity.rb`; the s7 `max_completion_tokens` field (#9512 is
  ENTRY 3's); LaTeX (GATED, never a build item); the wire-golden/parity/battery GATES
  (frozen — the standing-fix digester is frozen in the fence).
- **Out-of-scope:** the 4 already-ported rows; the s5-wrap pair; session format;
  validation shapes; pi-extensions; the deviations ledger; the backlog residue (CJK /
  sniffing / D-0.1); ENTRY 3's (#10799, #9512) and ENTRY 4's (#9276, #10785) surfaces.
  No `git push` anywhere; no `gem push` (the owner's); no publish dependency (the lock
  re-pin is in-lane via the locally-installed artifact).

### Lane plan

Two lanes, ONE iteration, SEQUENTIAL by real dependency (the driver owns the ordering:
`gem` first — dispatch, judge, integrate; `lock` second — its first act builds +
installs the merged artifact). Both lanes' gates run at the frozen checkouts; the
declared-RED gates are `gem-state`, `lock-repin`, `lock-pins` (the genuinely-new
deliverables); everything else is GREEN at base (cold-verified this session, the
rehearsal stamp is the record).

```lanes
- name: gem
  repo: fast-llm
  touch:
    - gems/completions/lib/fast/completions/dialects.rb
    - gems/completions/lib/fast/completions/codec.rb
    - gems/completions/lib/fast/completions/protocol.rb
    - gems/completions/lib/fast/completions/version.rb
    - gems/completions/docs/reference/dialects.md
    - gems/completions/CHANGELOG.md
    - gems/completions/spec/fast/completions/wire_parity_spec.rb
    - gems/completions/spec/fast/completions/dialects_spec.rb
    - gems/completions/spec/fast/completions/codec_spec.rb
    - gems/completions/spec/fast/completions/protocol_spec.rb
    - gems/completions/spec/fixtures/wire/openai_ladder_on.json
    - gems/completions/spec/fixtures/wire/openai_ladder_off.json
    - gems/completions/spec/fixtures/wire/thinking_replay.json
    - gems/completions/spec/fixtures/wire/reasoning_details_replay.json
    - gems/completions/spec/fixtures/wire/cross_model_thinking_replay.json
    - gems/completions/spec/fixtures/wire/budget_field.json
    - gems/completions/spec/fixtures/wire/CAPTURE.mjs
    - Gemfile.lock
  effort: high
- name: lock
  repo: tart
  touch:
    - Gemfile
    - Gemfile.lock
    - test/agent_loop_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Both lanes `high` (the standing builder routing: zai/glm-5.3-flash · high;
  set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).


## Report

Write `build/I115-gem-wire-1.6-gem/report.md` (raw evidence only —
tables, exact command lines + exit codes, the capture manifest, the
artifact sha256, the suite/battery summary lines). End the report with a
STATUS line: `STATUS: DONE` or `STATUS: BLOCKED <reason>`. If any frozen
Grounds/Specification/AC premise reads wrong to you, do NOT silently
adapt — record it under a `PHASE 0` heading quoting the exact line and
your objection, then proceed with the best-supported reading. Never edit
the architecture file, the gates, or anything outside your touch set.

### lock

You are the BUILDER for lane `lock` of architect iteration I115 `gem-wire-1.6`
(the pi-1.6-repin plan's ENTRY 2 — repo tart). You are a tart subagent
executing a frozen contract; the Specification below is verbatim-binding.
This lane dispatches ONLY after the `gem` lane (fast-llm) is judged +
integrated — every step below assumes the merged 0.10.0 tree exists at
repos/fast-llm (verify: VERSION = "0.10.0" in
gems/completions/lib/fast/completions/version.rb; the three fixes present; if
NOT, STOP with STATUS: BLOCKED naming what is missing).

YOUR LANE'S DELIVERABLE, in one paragraph: build the MERGED artifact
(gem build from gems/completions inside the fast-llm tree — build from THAT
directory, the I51 gemspec law), install it into the seat's gem home, re-pin
tart's lock to it (Gemfile "0.9.0" -> "0.10.0" — the version-pin shape stands,
never a path pin; bundle update fast-completions, fallback bundle lock
--update fast-completions), RE-SEAT (never delete) the two #10741 pins in
test/agent_loop_test.rb IN PLACE (developer -> system on the DEFAULT dialect
arm, the v1.6.0 source cites in the comments; NOTHING else rides in that
file), write one Unreleased CHANGELOG entry documenting the visible
default-arm role change, and run the full verification battery.

MAY-TOUCH (the frozen 4-path touch set — nothing else in the repo): Gemfile,
Gemfile.lock, test/agent_loop_test.rb, CHANGELOG.md.

MUST-NOT: lib/tart (models.rb DEFAULT_DIALECT rides the vocabulary default BY
CONSTRUCTION — the flip needs NO tart lib change), agent/system_prompt.rb,
identity.rb, the rig, the scenarios, any test file other than
agent_loop_test.rb; any repo outside tart; NO git push, NO gem push (the
owner's — you only build + install LOCALLY); never edit an architect gate
(frozen); never chase the s7 max_completion_tokens field (#9512 is ENTRY 3's,
tart-side) or LaTeX (GATED, never a build item).

MEASURED FACTS (spec-time, cold — trust these): base = tart 72f8598 on
project/ratatui-event-fd-seam, suite 1739/0F/0E/5S (wall ~37s under the frozen
prefix), membership stays 1739 (your re-seating is in-place; def names
byte-held; agent_loop_test def count 70). The full tart suite against the
fully-fixed scratch 0.10.0 gem failed EXACTLY the two pins you re-seat (Pin 8
:483/:486, Pin 9 :517/:525 — both assert the PRE-fix developer role on the
DEFAULT arm) and nothing else. The exact re-seat counts the frozen gate pins:
after your change agent_loop_test.rb has exactly ONE 'assert_equal
"developer"' (the zai explicit-true pin at :404 KEEPS developer — explicit
declarations opt in) and exactly TEN 'assert_equal "system"'. The wire-golden
body literal is PATH-NORMALIZED now (d7bb1b19…): the rig mock models are
reasoning:false so the golden is byte-held across the flip — if your
wire-golden gate run disagrees, your install or re-pin is wrong, never the
gate. Gem build mechanics verified at spec time: gem build in
gems/completions; gem install <artifact>; bundler resolves the unpublished
0.10.0 from the installed gem (bundle update fast-completions); the lock entry
carries no checksum until the remote has it — expected, not a defect. Record
the artifact's sha256 in your report (the owner's gem push publishes THAT
EXACT FILE); cold seats resolve only after that push (the recorded-transient
class, noted in the lane PR body).

HAZARDS: the rig-bearing caps prefix on every battery/wire leg (the frozen
gates embed it — run the gates as-is); SHORT out dirs; the string-literal
authoring hazard (verify hit-counts after every scripted patch); parallel-only
suite (never serial, never -W0); no wall-clock asserts; assertion counts never
pinned; write your scratch under build/I115-gem-wire-1.6-lock/, never into the
repo.


- **Objective.** Close the wire-parity half of the ratified REPIN (BRIEF §8 — the
  exact-parity program; the plan's ENTRY 2): the fast-completions gem absorbs the three
  v1.6.0 wire fixes (#10741 vocabulary default, #10995 cross-model thinking drop, #11843
  tools-on-history gating) so tart's declared traffic matches the new oracle's wire shapes,
  the 6 moved frozen digests re-pin EXACTLY (the 7 stable + 2 strict rows byte-held — the
  regression proof), the gem version bumps 0.9.0 → 0.10.0, tart's lock re-pins to the
  lane-built artifact IN-LANE (no publish dependency; the rubygems publish stays the
  owner's), the two tart pins that asserted the pre-fix #10741 role re-seat in place, and
  the I114-ordered STANDING FIX lands in the wire-golden gate (path-normalized body
  hashing). Zero screen movement (the census: these wire fields never render on a settled
  screen). The s7 `max_completion_tokens` field is ENTRY 3's tart-side cure (#9512),
  FENCED OUT — never chase it in the gem.

- **Base state (Grounds §0).** fast-llm `b4f1ea6` on main (the owner's PR #11 + 0.9.0
  publish landed mid-program; the fresh standing base per the PR-#28 precedent; version
  0.9.0). tart `72f8598` on `project/ratatui-event-fd-seam` (I114 integrated; suite
  1739/0F/0E/5S; PR #31 open). The promoted oracle `build/pi-oracle-v1.6.0/` is the
  standing parity oracle; the retired v1.1.0 clone + dist are byte-stable.

- **Sequencing (the driver owns it).** Lane `gem` (fast-llm) dispatches, lands, is judged,
  and integrates FIRST. Lane `lock` (tart) dispatches ONLY after the gem lane is
  integrated: its first act is building + installing the MERGED 0.10.0 artifact from the
  integrated fast-llm standing tree (`gem build` in `gems/completions` — build from that
  directory, the I51 gemspec-invocation law; `gem install <artifact>` into the seat's gem
  home), then re-pinning tart against the installed artifact. Never `gem push` — the
  owner's.

#### Lane `gem` contract (repo fast-llm, base b4f1ea6)

1. **#10741 — the dialect vocabulary default flips.** `dialects.rb:19`
   `supports_developer_role: [true, nil]` → `[false, nil]` (pi-ai
   `openai-completions.js:1259-1265` `supportsDeveloperRole = isOpenAI` + `:890`
   `instructionRole`). The shipped trio's explicit declarations (`:zai`/`:deepseek`
   `supports_developer_role false`; `:fireworks` the empty declaration riding the new
   default) stay byte-held — the fix is the DEFAULT alone. The vocabulary comment cites the
   v1.6.0 sources.
2. **#10995 — cross-model non-empty thinking DROPS.** `codec.rb`
   `normalize_thinking_block`'s cross-model fall-through `[{type: :text, text:
   block[:thinking]}]` → `[]` (pi-ai `transform-messages.js:99-105`: "Thinking from
   another model is dropped" — never folds to text). The redacted arm (cross-model drop),
   the same-model signature keep, and the empty-text drop are UNCHANGED (the census: the
   same-model arms of thinking_replay / reasoning_details_replay never move).
3. **#11843 — the `tools: []` fallback gates behind the compat letter.** New vocabulary
   key `requires_tools_with_tool_history: [false, nil]` (pi-ai
   `openai-completions.js:595-597` + the detected default `:1273`); `protocol.rb:98-100`
   becomes `elsif dialect.requires_tools_with_tool_history && tool_history?(messages)`.
   No shipped dialect declares it true (pi's detected default is false everywhere).
4. **The digest re-pin.** Re-capture via SCRATCH copies of the drivers (the I113 leg-10
   discipline — the in-repo drivers are never executed for capture): swap the
   `streamSimple` import to the worktree pi-ai dist
   (`build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`),
   run hermetically, and require the manifest to show the 7 stable rows + both zai_strict
   rows byte-identical to FROZEN_DIGESTS and the 6 movers EXACTLY at the Grounds §2
   literals. Then re-pin: the 6 movers' fixture `request_body` bytes (from the capture
   outputs), the FROZEN_DIGESTS entries, and `CAPTURE.mjs`'s header digest lines + import
   line + a dated provenance note (the driver, re-imported at the v1.6.0 dist, reproduces
   all 11 current fixture bytes — provenance that actually reproduces the frozen bytes).
   `CAPTURE-STRICT.mjs` and the 9 byte-held fixtures stay byte-held (the gem-scope table).
5. **Version + docs + changelog.** `version.rb` 0.9.0 → 0.10.0; the repo-root
   `Gemfile.lock` records the PATH gem's 0.10.0 (`bundle install` after the bump); a
   `## 0.10.0` CHANGELOG section (the three fixes, the digest re-pin, the
   captures-provenance move); `docs/reference/dialects.md`'s vocabulary table: 15 keys,
   `supports_developer_role` default `false`, the `requires_tools_with_tool_history` row,
   and any prose that still claims the true default or 14 keys.
6. **Spec re-seatings + new pins.** RE-SEAT (never delete) the 5 pre-fix pins:
   `dialects_spec:9` (defaults), `:71` (the 14-key vocabulary pin → 15, with the new key
   last in canonical order), `codec_spec:76` (the cross-model fold pin → the drop),
   `:191` (the developer-default pin → system), `protocol_spec:80` (the unconditional
   `tools: []` pin → the gated shape). ADD pins for the fixed semantics: the default-flip
   (an undeclared dialect gets system for a reasoning model; an explicit `true`
   declaration still gets developer — pi's own API hosts opt in), the cross-model drop
   (positive + redacted arms), and BOTH #11843 arms (default: no `tools` key on
   tool-history-without-declared-tools; a dialect declaring
   `requires_tools_with_tool_history true`: `tools: []`). All inside the three re-seated
   spec files — no new spec file.
7. **Verification.** The gem suite green (`bundle exec rspec` from the repo root — at
   base 290/0; the count self-derives). Known flake: the telemetry median tripwire can
   flake on a loaded seat — re-run, record it, never weaken the pin. Record the capture
   manifest + the field-level diff proof (5 movers on the role field alone;
   cross_model on role + content `"let me thinkHi!"` → `"Hi!"`) in the report.

#### Lane `lock` contract (repo tart, base 72f8598)

1. **Build + install the MERGED artifact.** After the gem lane is integrated:
   `cd <fast-llm standing tree>/gems/completions && gem build fast-completions.gemspec`
   (build from that directory — the I51 law), then `gem install
   fast-completions-0.10.0.gem` into the seat. Record the artifact's sha256 in the report
   (the owner's `gem push` publishes THAT EXACT FILE).
2. **The lock re-pin.** `Gemfile`: `gem "fast-completions", "0.9.0"` → `"0.10.0"`
   (the version-pin shape stands — I52 D8; never a path pin). `bundle update
   fast-completions` re-pins the lock (bundler resolves the unpublished version from the
   locally-installed gem — verified at freeze time; the lock entry carries no checksum
   until the remote has it). Fallback if `bundle update` misbehaves: `bundle lock
   --update fast-completions`. The lock-lane PR body carries the recorded-transient note
   (cold seats resolve only after the owner's publish — the 114ea3 class).
3. **The two #10741 pin re-seats (IN PLACE, nothing else rides in the file).**
   `test/agent_loop_test.rb`: Pin 8
   (`test_compat_nil_summarization_request_keeps_todays_shapes`) — the main + summary
   request role asserts `:483`/`:486` `developer` → `system`; Pin 9
   (`test_switch_model_swaps_the_compat_dialect_and_restores`) — the boot + restore
   asserts `:517`/`:525` `developer` → `system`. Update the two pins' comments to cite the
   v1.6.0 sources (`openai-completions.js:890` instructionRole + `:1259-1265`
   `supportsDeveloperRole = isOpenAI` — non-OpenAI hosts get system; the default arm is
   non-OpenAI). The zai explicit-true pin (`:404`, `zai_compat(supports_developer_role:
   true)`) KEEPS `developer` — explicit declarations still opt in. Def names byte-held;
   suite membership stays 1739.
4. **CHANGELOG.** One Unreleased entry documenting the visible default-arm role change
   (fast-completions 0.10.0: the compat-nil arm's reasoning-model instruction role
   developer → system, pi #10741) — the ab8f9e3 lock-only bump carried no behavior echo;
   this one does.
5. **Verification.** The full battery at the delivered arm: the suite (1739/0F/0E/5S
   against the installed 0.10.0), the wire-golden gates (the PATH-NORMALIZED body
   literal `d7bb1b19…` — byte-held across the gem fixes because the rig mock models are
   `reasoning: false`), and the full 11-scenario battery sweep (zero screen movement;
   s9 ×3 cold; the s5 recorded wrap pair). The digester normalization mechanics are
   frozen in the gates — the builder never edits a gate.

#### Output format

Each lane writes `build/I115-gem-wire-1.6-<lane>/report.md`: the STATUS line
(`STATUS: DONE` / `STATUS: BLOCKED <reason>`), PHASE 0 disagreements (grounds/spec/AC
lines quoted verbatim + the objection), then RAW EVIDENCE ONLY: the capture manifest
(gem), the field-diff proof (gem), the artifact sha256 + the bundle-update transcript
(lock), the suite/battery legs' exact summary lines, and every command's exit code. The
lane's scratch capture drivers + outputs live under the lane's build dir (never committed
to the repo).

#### Tool guidance (exact, tested this session)

- The architect CLI runs as `unset BUNDLE_GEMFILE` from the space root;
  `export SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock` is load-bearing for fetches +
  signed commits (the loop does not fetch).
- The v1.6.0 re-capture (scratch twins): copy `CAPTURE.mjs`/`CAPTURE-STRICT.mjs` from
  `gems/completions/spec/fixtures/wire/` to the lane's build dir, swap the `streamSimple`
  import to
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`,
  `node CAPTURE-<twin>.mjs <outdir>` → `CAPTURE_DONE 11` / `CAPTURE_DONE 2`; compare every
  manifest digest against FROZEN_DIGESTS (7+2 identical; the 6 movers at the Grounds §2
  literals).
- The fast-llm suite: `cd repos/fast-llm && unset BUNDLE_GEMFILE && bundle exec rspec`
  (~10 s; 290 examples at base).
- The tart suite prefix (parallel-only; never serial, never `-W0`):
  `P=$(printf '%s' "$PATH" | tr ':' '\n' | grep -v '/mise/shims$' | paste -sd: -)` +
  `U=$(env | grep '^TART_' | cut -d= -f1 | grep -vE '^(TART_TEST_JOBS|TART_E2E_SPACE)$' |
  sed 's/^/-u /' | tr '\n' ' ')` then `env $U -u BUNDLE_GEMFILE PATH="$P"
  TERM=xterm-256color COLORTERM=truecolor bundle exec rake test:par` (~37 s at this seat;
  the 150 s gate budget holds).
- The rig-bearing caps prefix (every battery/wire leg): the fork override preamble FIRST;
  then the HERDR_*/detection scrubs + `env $H $V -u BUNDLE_GEMFILE TART_HYPERLINKS=0
  TART_IMAGE_PROTOCOL=none TERM=xterm-256color COLORTERM=truecolor
  TMUX_TMPDIR="$(mktemp -d)"`; kill the tmux server after each leg; SHORT out dirs only
  (`tmp/t115-<short>` — the pane-cut path-length hazard).

#### Boundaries

- **May-touch — lane `gem`** (18 paths, the frozen ```lanes fence is the contract):
  `gems/completions/lib/fast/completions/{dialects,codec,protocol,version}.rb`,
  `gems/completions/docs/reference/dialects.md`, `gems/completions/CHANGELOG.md`,
  `gems/completions/spec/fast/completions/{wire_parity,dialects,codec,protocol}_spec.rb`,
  the 6 movers' fixture JSONs, `gems/completions/spec/fixtures/wire/CAPTURE.mjs`,
  `Gemfile.lock`. **May-touch — lane `lock`** (4 paths): `Gemfile`, `Gemfile.lock`,
  `test/agent_loop_test.rb`, `CHANGELOG.md`.
- **Must-not-touch:** the 9 byte-held fixtures + `CAPTURE-STRICT.mjs` (the strict surface
  is byte-stable across the whole range); every gem lib file outside the three fix sites;
  the gemspec; the gem's public surface otherwise frozen (the vocabulary stays CLOSED —
  the new key is the only addition); every gem spec file outside the four re-seated ones;
  tart's `models.rb` (DEFAULT_DIALECT rides the vocabulary default BY CONSTRUCTION — the
  flip needs NO tart lib change) + `agent/system_prompt.rb` (the `<docs>` pointer source);
  the rig, the scenarios, `identity.rb`; the s7 `max_completion_tokens` field (#9512 is
  ENTRY 3's); LaTeX (GATED, never a build item); the wire-golden/parity/battery GATES
  (frozen — the standing-fix digester is frozen in the fence).
- **Out-of-scope:** the 4 already-ported rows; the s5-wrap pair; session format;
  validation shapes; pi-extensions; the deviations ledger; the backlog residue (CJK /
  sniffing / D-0.1); ENTRY 3's (#10799, #9512) and ENTRY 4's (#9276, #10785) surfaces.
  No `git push` anywhere; no `gem push` (the owner's); no publish dependency (the lock
  re-pin is in-lane via the locally-installed artifact).

### Lane plan

Two lanes, ONE iteration, SEQUENTIAL by real dependency (the driver owns the ordering:
`gem` first — dispatch, judge, integrate; `lock` second — its first act builds +
installs the merged artifact). Both lanes' gates run at the frozen checkouts; the
declared-RED gates are `gem-state`, `lock-repin`, `lock-pins` (the genuinely-new
deliverables); everything else is GREEN at base (cold-verified this session, the
rehearsal stamp is the record).

```lanes
- name: gem
  repo: fast-llm
  touch:
    - gems/completions/lib/fast/completions/dialects.rb
    - gems/completions/lib/fast/completions/codec.rb
    - gems/completions/lib/fast/completions/protocol.rb
    - gems/completions/lib/fast/completions/version.rb
    - gems/completions/docs/reference/dialects.md
    - gems/completions/CHANGELOG.md
    - gems/completions/spec/fast/completions/wire_parity_spec.rb
    - gems/completions/spec/fast/completions/dialects_spec.rb
    - gems/completions/spec/fast/completions/codec_spec.rb
    - gems/completions/spec/fast/completions/protocol_spec.rb
    - gems/completions/spec/fixtures/wire/openai_ladder_on.json
    - gems/completions/spec/fixtures/wire/openai_ladder_off.json
    - gems/completions/spec/fixtures/wire/thinking_replay.json
    - gems/completions/spec/fixtures/wire/reasoning_details_replay.json
    - gems/completions/spec/fixtures/wire/cross_model_thinking_replay.json
    - gems/completions/spec/fixtures/wire/budget_field.json
    - gems/completions/spec/fixtures/wire/CAPTURE.mjs
    - Gemfile.lock
  effort: high
- name: lock
  repo: tart
  touch:
    - Gemfile
    - Gemfile.lock
    - test/agent_loop_test.rb
    - CHANGELOG.md
  effort: high
```

- **Effort.** Both lanes `high` (the standing builder routing: zai/glm-5.3-flash · high;
  set at dispatch via the lane's effort field — the escalation keywords still work
  in-prompt).


## Report

Write `build/I115-gem-wire-1.6-lock/report.md` (raw evidence only —
tables, exact command lines + exit codes, the capture manifest, the
artifact sha256, the suite/battery summary lines). End the report with a
STATUS line: `STATUS: DONE` or `STATUS: BLOCKED <reason>`. If any frozen
Grounds/Specification/AC premise reads wrong to you, do NOT silently
adapt — record it under a `PHASE 0` heading quoting the exact line and
your objection, then proceed with the best-supported reading. Never edit
the architecture file, the gates, or anything outside your touch set.

## Builder Report

### gem

# I115 gem-wire-1.6 — lane `gem` builder report (raw evidence)

Worktree: `build/I115-gem-wire-1.6-gem/wt` @ base `b4f1ea6` (branch `lane/I115-gem-wire-1.6-gem`).
Scratch: `build/I115-gem-wire-1.6-gem/capture/` (capture twins + outputs). No git writes anywhere.

## PHASE 0

Verified premises against the actual trees before any edit (objections below; otherwise the
spec reads sound):

- pi-ai v1.6.0 sources, re-verified at
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/`:
  - `api/openai-completions.js:890` `const instructionRole = model.reasoning && compat.supportsDeveloperRole ? "developer" : "system";`
    and `:1262-1263` the `#10741` comment + `supportsDeveloperRole: isOpenAI` (inside the
    detected-compat return the prompt calls `:1259-1265`). ✓
  - `api/transform-messages.js:98-105`: `if (!isSameModel) return [];` for thinking blocks —
    "Thinking from another model is dropped…" (the prompt cites :99-105; actual block is
    :98-105 — same lines to the byte level of the change). Note v1.6.0 drops cross-model
    REDACTED blocks too via the same early `return []` — the gem's existing redacted arm
    (`return same_model ? [block] : []`) already matches that, so only the non-redacted
    cross-model fall-through moves, exactly as the contract says. ✓
  - `api/openai-completions.js:596` `else if (compat.requiresToolsWithToolHistory && hasToolHistory(context.messages)) { params.tools = []; }`
    and `:1273` detected `requiresToolsWithToolHistory: false` (the prompt cites :595-597 —
    actual gate line :596; same statement). ✓
- The gem's shipped trio: `:zai`/`:deepseek` declare `supports_developer_role false`
  explicitly (`dialects.rb:157/:166`), `:fireworks` is the empty declaration — byte-held by
  the fix (default only). ✓
- No shipped dialect declares `requires_tools_with_tool_history` (the key does not exist
  yet anywhere). ✓
- Docs prose still claiming the old truth: `docs/reference/dialects.md:3` ("closed 14-key
  vocabulary") and `:17` (`supports_developer_role | true`). README.md and the
  explanation/how-to docs are byte-held neighbors and contain no default/14-key claims
  (README:96 `supports_developer_role false` is the :zai declaration — stays). ✓
- Gem suite at base: `bundle exec rspec` → `290 examples, 0 failures` (exit 0, 8.03 s). ✓
- CAPTURE.mjs provenance conflict check: the in-repo driver's import line points at the
  global pi-coding-agent install (the 1.1.0-era dist). Re-pinning it to the v1.6.0 dist is
  exactly the contract's "driver reproduces the frozen bytes" provenance — verified by
  actually running the twin (below). ✓

**Objections: NONE.** Two line-number nitpicks only (595-597 → the gate statement is at
:596; 99-105 → the drop branch is at :98-105); no material conflict, nothing escalated.

## Capture manifest (hermetic, v1.6.0 dist)

Drivers: scratch twins `capture/CAPTURE-11-v16.mjs` + `capture/CAPTURE-2-v16.mjs` — verbatim
copies of the in-repo drivers with ONLY the `streamSimple` import swapped to
`build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`.
TCP mock, no network, no API keys.

- `node CAPTURE-11-v16.mjs out11` → `CAPTURE_DONE 11` (exit 0)
- `node CAPTURE-2-v16.mjs out2` → `CAPTURE_DONE 2` (exit 0)

SHA256 of each captured `request_body` (out11 + out2):

| tag | digest | vs FROZEN_DIGESTS |
|---|---|---|
| fireworks_plain | `0b9da927d3cab0b8b41ecb634fde099729e03f817ef6ba3aba26720df2130d93` | stable, byte-exact |
| openai_ladder_on | `a7569746d7d76f927e56a63935c34c6005bca38f48346a572d858e86db6a8c77` | mover, == Grounds §2 literal |
| openai_ladder_off | `5def24d7711819d5a609d94b515c3c89bf05e4b1b36434dab4ff2923a9aa2533` | mover, == Grounds §2 literal |
| zai_on | `9a23aee6b115cce0bd6a608465f2c56332123e47a0f22c491793c0a4d0e45c13` | stable, byte-exact |
| zai_off | `88dd5af69ceb68bbc41aad9ddfbc4dcb36e0dd66fec3563054d484cc0f727f7c` | stable, byte-exact |
| deepseek_on | `ce98edaee2ecb634dcd4461e3e56cfc4f973cd37026fc390b63ac2bdfbfec5f5` | stable, byte-exact |
| tool_roundtrip | `940d8f5b262f59a3db7b27a70471ac96a40c170264edc83219bef83dce1e9038` | stable, byte-exact |
| thinking_replay | `7093eff382dc5af5f2cb74f1d031b8b3e5330cc85f899b1b4858c550b57bc89a` | mover, == Grounds §2 literal |
| reasoning_details_replay | `f910f27e72efaf5dca1be07ab7703830482c093fc0e46efe8503d5263830cb6a` | mover, == Grounds §2 literal |
| cross_model_thinking_replay | `7b737b8f59590d748f31286aa597ec87e1933fd59fb853069e4756994e4d891f` | mover, == Grounds §2 literal |
| budget_field | `1e6dd9ae04ff155060a4ea65fea65e8680ff5d22d232e20c83d8f0d210d5d00f` | mover, == Grounds §2 literal |
| zai_strict_tool | `d7470202a2f66216b3d0381bb18d3c5c29082e5c334b7fb87c2410d65ce824a8` | strict, byte-exact |
| zai_strict_undeclared | `fead3755e34689d502cbb865d6d424ccc84b4453d8724aa8fee713f9516a60c9` | strict, byte-exact |

Byte-file comparison against the current committed fixtures: the 7 stable + 2 strict rows are
**byte-identical files** (`cmp` clean ×9); the 6 movers moved, as expected.

### Field-level diff proof (6 movers, request_body JSON)

- openai_ladder_on / openai_ladder_off / thinking_replay / reasoning_details_replay /
  budget_field: exactly ONE field moves — `messages[0].role`: `"developer"` → `"system"`
  (#10741). Everything else byte-held.
- cross_model_thinking_replay: two fields — `messages[0].role` `"developer"` → `"system"`
  AND `messages[2].content`: `"let me thinkHi!"` → `"Hi!"` (#10741 + #10995; the cross-model
  thinking fold died). Everything else byte-held.

## Delivered-tree verification

### Fix sites (the three v1.6.0 wire fixes, as landed)

- `lib/fast/completions/dialects.rb` — `supports_developer_role: [false, nil]` (the
  #10741 default flip; the vocabulary comment cites pi openai-completions.js:1259-1265
  `supportsDeveloperRole = isOpenAI` + :890 `instructionRole`); the new 15th key
  `requires_tools_with_tool_history: [false, nil]` appended LAST in canonical order
  (comment cites openai-completions.js:595-597 + detected :1273). The shipped trio's
  declarations (`:zai`/`:deepseek` explicit `false`, `:fireworks` empty) byte-held.
- `lib/fast/completions/codec.rb` — the cross-model fall-through
  `[{type: :text, text: block[:thinking]}]` → `[]` (#10995); comment re-cites
  transform-messages.js:98-118. The redacted arm, the same-model signature keep, and the
  empty-text drop are untouched.
- `lib/fast/completions/protocol.rb` — `elsif dialect.requires_tools_with_tool_history &&
  tool_history?(messages)` (the gate literal the frozen gem-state gate greps).
- `lib/fast/completions/version.rb` — `VERSION = "0.10.0"`.

### Suite (primary gate)

- Base arm (pre-fix, for the record): `unset BUNDLE_GEMFILE && bundle exec rspec` →
  `290 examples, 0 failures` (exit 0, 8.03 s). ✓
- Delivered tree, intermediate probe right after the three fixes + fixture re-pin, BEFORE
  the spec re-seats: `290 examples, 5 failures` — EXACTLY the 5 contract-named pre-fix pins:
  `dialects_spec.rb:9`, `dialects_spec.rb:71`, `codec_spec.rb:76`, `codec_spec.rb:191`,
  `protocol_spec.rb:80` (matches the spec-time scratch-0.10.0 blast radius line for line).
- Delivered tree, final: `unset BUNDLE_GEMFILE && bundle exec rspec` →
  `294 examples, 0 failures` (exit 0; run twice — seeds 48147 and 27832 — both green; no
  telemetry flake observed). 294 = 290 + 4 new fixed-semantics pins (dialects_spec ×2,
  codec_spec ×1, protocol_spec ×1); no pin weakened, none deleted.

### Frozen gates, run locally at the delivered tree (read-only; cwd = worktree root)

- `gem-state`: `GEM_STATE_OK fixes=3 version=0.10.0 repin=6 stale=0` (exit 0)
- `gem-scope`: `GEM_SCOPE_OK touch_set=18 neighbors=47 outside_repos=clean` (exit 0;
  porcelain = exactly the 18 frozen touch paths; the 47-file sha table byte-held at the
  delivered arm, including the 9 byte-held fixtures + CAPTURE-STRICT.mjs)

### String-literal hazard sweep (post-patch hit counts)

- `supports_developer_role: [false, nil]` in dialects.rb: 1 hit; the `[true, nil]` form: 0.
- `requires_tools_with_tool_history` in dialects.rb: 1 declaration hit (comment + key =
  the gate greps the `[false, nil]` form: 1); protocol.rb: 2 (comment + gate line, the
  gate greps the elsif literal: present).
- The pre-fix fold literal `[{type: :text, text: block[:thinking]}]`: 0 hits in lib.
- Old (pre-repin) digests anywhere in gems/ or Gemfile.lock: 0 hits. Old mise import path
  in CAPTURE.mjs: 0 hits.
- "14-key/14 keys" stale claims in the touched docs/spec/CHANGELOG: 0 in dialects.md; the
  dialects_spec :71 describe title re-worded ("the 14th key at its landing; the 15th is
  requires_tools_with_tool_history"); CHANGELOG's RELEASED historical sections (which
  accurately describe older 14-key-era landings) untouched.

### CAPTURE.mjs provenance, as committed (re-pinned with the fix)

- Import line now points at
  `build/pi-oracle-v1.6.0/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`.
- Header digest table re-pinned to the 11 re-measured values (the 6 movers at the Grounds
  §2 literals; the 7 stable byte-held).
- Dated provenance note added (first capture 2026-10-13 at the 1.1.0-era dist;
  re-imported at the v1.6.0 dist 2026-11-23, I115).
- REPRODUCTION PROOF of the committed driver: `node <worktree>/gems/completions/spec/
  fixtures/wire/CAPTURE.mjs <scratch outdir>` from a scratch cwd → `CAPTURE_DONE 11`
  (exit 0) and all 11 output fixture files byte-equal (cmp) to the committed fixture
  bytes at the delivered tree. (The driver remains suite-never-executed provenance; run
  once, hermetically, TCP mock.)
- `CAPTURE-STRICT.mjs` byte-held (gem-scope sha check). Its strict-surface twin capture
  (`CAPTURE_DONE 2`) reproduced `zai_strict_tool` `d7470202…` + `zai_strict_undeclared`
  `fead3755…` byte-exactly — the strict surface is byte-stable across 1.1.0→1.6.0.

### Version, lock, CHANGELOG, docs

- `Gemfile.lock`: `bundle install` (exit 0) moved exactly the two fast-completions lines —
  PATH `fast-completions (0.9.0)` → `(0.10.0)` (line 4) and the CHECKSUMS entry (line 80);
  2 insertions / 2 deletions, nothing else.
- `CHANGELOG.md`: `## 0.10.0` section added (the three fixes with v1.6.0 source cites, the
  digest re-pin, the CAPTURE.mjs provenance move). Released sections untouched.
- `docs/reference/dialects.md`: "closed 14-key" → "closed 15-key" prose; the
  `supports_developer_role` table row → `false`; the new `requires_tools_with_tool_history
  | false | boolean` row appended after `supports_strict_mode` (canonical order); a new
  prose paragraph explaining both v1.6.0 letters. No byte-held doc touched.

### Not done (per contract)

- No commit (the judge's `git log b4f1ea6..` check is authoritative), no `gem build`/`gem
  install` into the shared gem home (the lock lane's first act against the MERGED tree),
  no `gem push` (the owner's). Scratch capture drivers + outputs live under
  `build/I115-gem-wire-1.6-gem/capture/` only — never in the repo.

STATUS: DONE

### lock

# I115 `gem-wire-1.6` — lane `lock` report

Frozen contract: `build/I115-gem-wire-1.6-lock/prompt.md`. Repo tart, lane base `72f8598`,
worktree `build/I115-gem-wire-1.6-lock/wt`, branch `lane/I115-gem-wire-1.6-lock`.

## Preconditions (measured cold)

- fast-llm standing tree: `repos/fast-llm` @ `project/gem-wire-1.6`, tip `d056fea`
  ("Merge lane/I115-gem-wire-1.6-gem"), `b54a8ee` ("lane gem: integrate"), clean status.
- `gems/completions/lib/fast/completions/version.rb` → `VERSION = "0.10.0"`.
- The three v1.6.0 fixes present in the merged tree:
  - `dialects.rb` — `supports_developer_role: [false, nil]` (#10741, comment cites
    pi `openai-completions.js:1259-1265` + `:890`).
  - `dialects.rb:42` `requires_tools_with_tool_history: [false, nil]` +
    `protocol.rb:100` `elsif dialect.requires_tools_with_tool_history && tool_history?(messages)`
    (#11843, `openai-completions.js:595-597` + `:1273`).
  - `codec.rb` `normalize_thinking_block` cross-model fall-through → `[]`
    (#10995, `transform-messages.js:98-105`).
- tart worktree at `72f8598`, porcelain clean.
- `Gemfile:11` `gem "fast-completions", "0.9.0"`; `Gemfile.lock:93` `fast-completions (0.9.0)`,
  `:156` `fast-completions (= 0.9.0)`, `:183` checksum `sha256=10402f60…` (== the published
  0.9.0 sha — the OQ-1 premise holds).
- `test/agent_loop_test.rb` measured pre-edit:
  - `assert_equal "developer"` ×5 — :404 (zai explicit-true, KEEPS), :483, :486 (Pin 8),
    :517, :525 (Pin 9).
  - `assert_equal "system"` ×6 → want ×10 after the four re-seats.

## PHASE 0 disagreements

Two measured findings, both remediated inside the 4-path touch set (no gate was edited, no
scope was added):

1. **The frozen-mode checksum premise is false at this seat (spec line: "the lock entry
   carries no checksum until the remote has it — expected, not a defect").** Bundler 4.0.22
   HARD-FAILS an empty CHECKSUMS entry under `BUNDLE_FROZEN=true`:
   `Your lockfile has an empty CHECKSUMS entry for "fast-completions", but can't be updated
   because frozen mode is set (Bundler::ProductionError)` (definition.rb:491). The rig's
   staged tart boot is `BUNDLE_FROZEN=true bundle exec bin/tart`
   (gems/tui-split-rig/lib/tui_split_rig/runner.rb:620-642, "BUNDLE_FROZEN => true" at
   :626) — so with the bare `fast-completions (0.10.0)` CHECKSUMS line, the rig's tart side
   NEVER BOOTS (boot_timed_out:true, 0 requests, empty capture; the wire-golden rig leg
   ec=2, all 11 battery legs would red on "not all apps completed"). `bundle install`
   (non-frozen) does NOT fill the checksum for a locally-installed gem — measured: the line
   stayed bare after "Bundle complete!". Remediation: recorded the lane-built artifact's
   sha256 (the EXACT file the owner's `gem push` publishes, so the value is the true
   future published checksum, not a fabrication) into `Gemfile.lock:183` — inside the
   touch set. After that, the frozen boot is clean and the rig boots both sides. The
   recorded-transient class still stands and is STRONGER-edged: a cold seat cannot resolve
   0.10.0 from the remote at all until the push (checksum present or not).
2. **The wire-golden BODY literal is canonical-seat-specific — a lane-worktree run of the
   frozen gate reads RED on BODY for a reason the prompt's dichotomy ("your install or
   re-pin is wrong, never the gate") does not name: the seat.** Measured: at the delivered
   arm from THIS worktree the gate prints BODY=`a0c9ad2d…` ≠ the frozen `d7bb1b19…` while
   TOOLS and NBODY hold. The body embeds the seat path exactly ONCE (the `<cwd>` pointer,
   msg[0] system content — the I105-F9 same-path-swap class); the digester normalizes
   sandbox + ORACLE_PKG but not the seat. Direct proof (the gate's exact digester + one
   string substitution `…/build/I115-gem-wire-1.6-lock/wt` → `…/repos/tart`):
   `seat_swapped=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b` — the
   frozen literal EXACTLY, with `occurrences_seat=1`. So the delivered arm reproduces the
   frozen golden byte-exactly at the canonical seat where the judge runs the gate; the
   literal is pointer-independent by construction and seat-dependent by adjudication.

Everything else measured true:

- Version pin shape: `Gemfile:11` is `"0.9.0"` (a version pin) — the bump target "0.10.0"
  is correct (fast-llm VERSION is already 0.10.0 at the merged tip).
- Re-seat line numbers :483/:486/:517/:525 match the four default-arm
  `assert_equal "developer"` asserts byte-for-byte; :404 is the zai explicit-true pin
  (`compat: zai_compat(supports_developer_role: true)`) and stays `developer`.
- Post-change counts reachable: 5−4 = 1 `assert_equal "developer"`, 6+4 = 10
  `assert_equal "system"` — exactly the frozen gate want.
- The gem lane's PHASE 0 record (its two line-number nitpicks) is closed — not re-litigated.

## Steps log

| # | step | command | exit |
|---|------|---------|------|
| 1 | precondition sweep | `git rev-parse` / `version.rb` cat / fixture greps (see Preconditions) | 0 |
| 2 | gem build (I51 law: from the gemspec dir) | `cd repos/fast-llm/gems/completions && gem build fast-completions.gemspec` | 0 |
| 3 | artifact copied to lane dir | `cp fast-completions-0.10.0.gem build/I115-gem-wire-1.6-lock/` | 0 |
| 4 | install into the seat's gem home | `gem install fast-completions-0.10.0.gem` → "Successfully installed fast-completions-0.10.0" | 0 |
| 5 | lock attempt BEFORE Gemfile edit | `unset BUNDLE_GEMFILE && bundle update fast-completions` → "Bundler attempted to update fast-completions but its version stayed the same" (correct — the pin still said 0.9.0) | 0 |
| 6 | Gemfile pin | `"0.9.0"` → `"0.10.0"` (edit, one line) | — |
| 7 | lock re-pin | `unset BUNDLE_GEMFILE && bundle update fast-completions` → "Using fast-completions 0.10.0 (was 0.9.0)" / "Bundle updated!" | 0 |
| 8 | lock diff surgical check | `git diff --stat` → Gemfile 2±, Gemfile.lock 6±; 3 lock lines only (:93 dep, :156 dep, :183 checksum line DROPPED — the recorded-transient class) | 0 |
| 9 | pin re-seats (6 edits in test/agent_loop_test.rb) | the 4 asserts + the 2 pin comments; hit-counts verified after | 0 |
| 9b | frozen-mode checksum remediation (PHASE 0 finding 1) | hand-added `sha256=da6ea4cd…319ab` to the lock CHECKSUMS line; frozen boot re-tested clean | 0 |
| 10 | CHANGELOG Unreleased entry | one Changed bullet | — |
| 11 | post-edit counts | `grep -c 'assert_equal "developer"'` = 1 (the :404 zai explicit-true pin); `grep -c 'assert_equal "system"'` = 10; `def test_` = 70 (byte-held) | 0 |

## The artifact

- File: `build/I115-gem-wire-1.6-lock/fast-completions-0.10.0.gem` (copy of the one built
  at `repos/fast-llm/gems/completions/fast-completions-0.10.0.gem`).
- sha256: `da6ea4cdead8927f49469f3e051ee22c1932f84fd6d125e7ab59368c597319ab`
  (shasum -a 256 at build time). This exact file is what the owner's `gem push` publishes.

## The lock re-pin (bundle-update transcript, distilled)

```text
$ unset BUNDLE_GEMFILE && bundle update fast-completions
Fetching gem metadata from https://rubygems.org/........
Resolving dependencies...
Using fast-completions 0.10.0 (was 0.9.0)
Bundle updated!
```

Resolves the UNPUBLISHED 0.10.0 from the locally-installed gem; the CHECKSUMS entry at
`Gemfile.lock:183` is now `fast-completions (0.10.0)` with NO sha256 — expected (the
remote lacks it until the owner's push; the recorded-transient class).

## Verification battery — exact gate lines (all gate cmds run UNMODIFIED from
`/tmp/t115/gates-src/*.cmd`, cwd = the lane worktree, delivered arm)

### suite-par — `bash /tmp/t115/gates-src/suite-par.cmd` — exit 0

```text
ARM=delivered want=1739
COVERAGE_OK runs=1739 enum=1739
PARALLEL_OK runs=1739 assertions=12675 failures=0 errors=0 skips=5 workers=8 wall=36.6s
PARALLEL_LEG runner_wall=36s (budget 150s)
SUITE_PAR_OK arm=delivered want=1739 parallel_wall=36s
```

(Warm-up manual run before the gate, same prefix: `PARALLEL_OK runs=1739 assertions=12675
failures=0 errors=0 skips=5 workers=8 wall=36.8s`, exit 0.)

### lock-repin — `bash /tmp/t115/gates-src/lock-repin.cmd` — exit 0

```text
LOCK_REPIN_OK pin=0.10.0 lock=0.10.0 resolved=0.10.0
```
(ran twice: before and after the checksum remediation — both clean.)

### lock-pins — `bash /tmp/t115/gates-src/lock-pins.cmd` — exit 0

```text
LOCK_PINS_OK developer=1 system=10 cite=present changelog=entry
```

### lock-scope — `bash /tmp/t115/gates-src/lock-scope.cmd` — exit 0

```text
LOCK_SCOPE_OK touch_set=4 neighbors=19 agent_loop_defs=70 outside_repos=clean
```

### oracle-pins — `bash /tmp/t115/gates-src/oracle-pins.cmd` — exit 0

```text
ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1
```

### wire-golden — `bash /tmp/t115/gates-src/wire-golden.cmd` — exit 1 at THIS seat
(adjudicated; judge-side GREEN proven)

Gate run at the lane worktree (first leg after boot, pre-checksum-remediation, ec=1):
`FAIL wire-golden: rig ec=2 (unknown-candidate classes present — check the tmux server env leak)`
— root cause = PHASE 0 finding 1 (frozen boot refused the empty-checksum lock; pi booted,
tart did not: `boot_timed_out:true`, 0 requests, empty capture).

After the remediation the rig boots; the gate run (ec=1):

```text
BODY=a0c9ad2d61b63caa98962fa603d7512888d57a2803814ea4adb122efd427c48e
NBODY=1
TOOLS=af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15
FAIL wire-golden: normalized message-body bytes moved
```

Per-literal evidence at the delivered arm (the gate's own probes run piecewise):

| literal | gate want | measured at delivered arm | verdict |
|---|---|---|---|
| TOOLS | `af3bf2d7…9a15` | `af3bf2d76ab263b613bb896f6a3873f8634cbdf439fdf448e02aad72d2849a15` | HOLD |
| NBODY | `1` | `1` | HOLD |
| params decl | `d4cc39c6…7b30` | `d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30` | HOLD |
| session golden | `SESSION_GOLDEN_OK` | `SESSION_GOLDEN_OK` (SG_EC:0) | HOLD |
| BODY | `d7bb1b19…49b` (canonical seat) | `a0c9ad2d…48e` here; seat-swap → `d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b` EXACT | HOLD modulo the adjudicated seat pointer |

The BODY swap proof (the gate's exact digester + ONE substitution, `occurrences_seat=1`):

```text
as_is=a0c9ad2d61b63caa98962fa603d7512888d57a2803814ea4adb122efd427c48e
seat_swapped=d7bb1b19c0476a0a1fe6c207d5e6e4f247315dcfd530031bf4e6a3b6cccdb49b
pkg=/Users/eric/architect/spaces/20261009-pi-port/build/pi-oracle-v1.6.0/packages/coding-agent
```

The seat pointer rides msg[0] (the system/instruction message, role `system` — the flip
visible and byte-held: the mock is reasoning:false, role system before AND after).

### battery-sweep — `bash /tmp/t115/gates-src/battery-sweep.cmd` — exit 1 at THIS seat
(adjudicated classes; every leg's exact line)

```text
s1_text_turn ec=0 ok=true candidates=[]
s2_tool_turn ec=0 ok=true candidates=[]
s3_tool_turn_files ec=0 ok=true candidates=[]
s4_bash_variants ec=0 ok=true candidates=[]
s5_bash_truncation ec=1 ok=true candidates=["+ of 2100 lines]", "-"]
s6_long_calls ec=0 ok=true candidates=[]
s7_compaction ec=0 ok=true candidates=[]
s8_zero_usage_compaction ec=0 ok=true candidates=[]
s9_startup_help ec=1 ok=false candidates=["- ctrl+g for external editor", "+"]
s10_editor_wrap ec=0 ok=true candidates=[]
s16_resize_wrap ec=1 ok=false candidates=["-/Users/…/wt…", "+/Users/…/wt/tm"]
s9_startup_help ec=1 ok=false (same pair) ×2 more cold runs
FAIL battery-sweep: a leg red (… the standing lane-seat s9-depth and wire-path classes
judge by canonical-path re-prove — never amend a frozen gate)
```

- 11/11 legs booted both sides (the checksum remediation made the sweep healthy);
  zero screen-movement reds attributable to the delivered arm.
- **s5**: `ok=true` — the recorded both-arms wrap pair only, as frozen.
- **s9**: the I113 judge-side transient-capture class. Re-run adjudication at THIS seat:
  6 consecutive cold s9 runs after the sweep — `candidates=[]` ec=0 every time
  (incl. one retained-diff inspection showing only registry-known classes:
  `parity-run-path=6, staged-path-wrap-fragment=4, footer-provider-prefix=2`).
- **s16**: deterministic at this seat — a seat-GEOMETRY effect of the frozen
  `parity-run-path` class, measured precisely:
  - the two candidate lines are 120-col pane fragments (len 81) of the footer cwd line;
  - the `run-\d+/` anchor's column is a pure function of the seat path length: anchor
    starts at col **92** at this seat (`…/build/I115-gem-wire-1.6-lock/wt/tmp/t115-s16/`,
    22 chars longer than canonical) vs col **71** at the canonical seat
    (`…/repos/tart/tmp/t115-s16/`); the rendered fragment (81 cols) covers cols ≤81:
    canonical keeps the anchor inside (71+6=77 ≤ 81 ✓ → the class matches → sanctioned),
    this seat cuts it out (92 > 81 ✗ → false unknown-candidate);
  - the full footer path: mine ends col 107, canonical col 86.
- **Canonical-path re-prove** (the gate's own adjudication, run at `repos/tart` standing
  checkout, read-only, gitignored tmp only): `s16_resize_wrap ec=0 candidates=[]` and
  `s9_startup_help ec=0 candidates=[]`. The reds are the seat, never the arm.

## Final tree state

```text
 CHANGELOG.md            | 10 ++++++++++
 Gemfile                 |  2 +-
 Gemfile.lock            |  6 +++---
 test/agent_loop_test.rb | 21 +++++++++++++++------
 4 files changed, 29 insertions(+), 10 deletions(-)
```
- Porcelain: exactly the 4 touch paths modified; zero commits
  (`git log --oneline 72f8598..` → 0 lines).
- `Gemfile.lock:183`: `fast-completions (0.10.0) sha256=da6ea4cdead8927f49469f3e051ee22c1932f84fd6d125e7ab59368c597319ab`
  (the lane-built artifact — the exact file the owner publishes; until the push, cold
  seats fail resolution of 0.10.0 entirely, the recorded-transient class).
- repos/fast-llm: untouched tracked tree (the built `.gem` is untracked in
  `gems/completions/`; `-uno` clean — verified by lock-scope); never committed there.
- Artifact copy for the owner's push:
  `build/I115-gem-wire-1.6-lock/fast-completions-0.10.0.gem`.

STATUS: COMPLETE_WITH_CONCERNS (concerns: [1] the spec premise "the lock entry carries no checksum … expected, not a defect" is false under the rig's BUNDLE_FROZEN=true boot path — bundler 4.0.22 raises Bundler::ProductionError on an empty CHECKSUMS entry and the rig's tart side never boots; remediated in-touch-set by recording the lane-built artifact's sha256 in Gemfile.lock:183 (the exact file the owner's gem push publishes); [2] the frozen wire-golden BODY literal is canonical-seat-specific — the gate reads RED at any lane worktree (measured BODY a0c9ad2d… vs frozen d7bb1b19…) solely through the I105-F9 <cwd> seat pointer (occurrences_seat=1); proven judge-side GREEN by the gate's own digester + one seat-path substitution reproducing d7bb1b19… EXACTLY; [3] the frozen battery-sweep reads RED at this seat on s9 (I113 transient-capture class — 6 consecutive clean cold re-runs after the sweep) and s16 (parity-run-path anchor cut out of the 120-col fragment by this seat's 22-char-longer path — anchor col 92 vs canonical col 71, measured; canonical-path re-prove at repos/tart: both legs candidates=[] ec=0); 11/11 legs boot both sides post-remediation, zero screen-movement reds attributable to the delivered arm; [4] gem push not performed (the owner's, per contract) — cold seats resolve 0.10.0 only after it)

## Verdict

### lane `gem` (I115 gem-wire-1.6, judged cold this session; lane `lock` not yet dispatched — the
iteration stays open per the two-lane sequential declaration)

- **Mechanical post-flight (by command):** `architect verify gem-wire-1.6` — gem lane (a)–(d) all
  PASS (lock's (c) report-missing is the not-yet-dispatched state, expected). `git diff e1f7c51
  HEAD -- architecture/I115-gem-wire-1.6.md` — confined to the Builder Report transcription region
  (the @@ -1661 hunk replaces the placeholder comment with the transcribed report); Grounds /
  Specification / Acceptance Criteria byte-untouched since the freeze. `git -C
  build/I115-gem-wire-1.6-gem/wt log b4f1ea6..` — EMPTY (no builder commits); porcelain = exactly
  the 18 frozen touch paths, zero untracked. The standing repos/fast-llm tree stays at `b4f1ea6`.

- **Gates run cold by the judge:** `architect gate gem-wire-1.6` at the frozen bases reproduced
  the rehearsal stamp exactly — GREEN: oracle-pins, wire-golden (BODY `d7bb1b19…` path-normalized
  standing literal, TOOLS `af3bf2d7…`, params `d4cc39c6…`, session goldens), suite-par
  (1739/0F/0E/5S, wall 37s, cache-hit at base arm), battery-sweep (13/13 legs, s5 recorded wrap
  pair only), lock-scope, gem-suite (290/0), gem-scope; RED exactly on the three declared-new
  gates with their rehearsal lines (`gem-state` "#10741: the vocabulary default did not flip to
  false", `lock-repin`, `lock-pins`). Then the gem-lane battery run INDEPENDENTLY at the delivered
  worktree: **gem-state `GEM_STATE_OK`, gem-suite `294 examples, 0 failures`, gem-scope
  `GEM_SCOPE_OK`** (18-path porcelain; the 47-file frozen-neighbor sha table byte-held at the
  delivered arm, including the 9 byte-held fixtures + CAPTURE-STRICT.mjs). No telemetry flake in
  any judge run.

- **Judge-independent re-capture (never taking builder claims):** scratch runs of the COMMITTED
  `CAPTURE.mjs` + `CAPTURE-STRICT.mjs` from the delivered tree, hermetic TCP mock at the v1.6.0
  dist, from a scratch cwd → `CAPTURE_DONE 11` / `CAPTURE_DONE 2`; ALL 13 digests byte-exact at
  the frozen literals (the 6 movers included — the spec's cold values reproduced as predictions),
  and all 11 capture outputs byte-identical (`cmp` clean ×11) to the committed fixtures. Field
  diff base→delivered, computed programmatically: the 5 movers move on `messages[0].role`
  `developer`→`system` alone; cross_model_thinking_replay on role + `messages[2].content`
  `"let me thinkHi!"`→`"Hi!"` — exactly the census, nothing else.

- **The three fixes against their v1.6.0 target shapes (read in the oracle dist):**
  **#10741** — `dialects.rb` default `[true, nil]`→`[false, nil]` with the :1259-1265/:890 cite in
  the vocabulary comment; pi-ai verified (`:890` instructionRole; `:1262-1263` `supportsDeveloperRole
  = isOpenAI`). The shipped trio byte-held (`:zai`/`:deepseek` explicit false untouched,
  `:fireworks` the empty declaration at `:182` riding the default — it moves WITH the flip, exactly
  pi's letter; dialects.rb diff is 12+/2−, all in the comment/vocabulary region).
  **#10995** — the cross-model fall-through `[{type: :text, text: block[:thinking]}]`→`[]`;
  the redacted arm, same-model signature keep, and empty-text drop untouched; the fold literal is
  GONE from lib (0 hits). **#11843** — the new key `requires_tools_with_tool_history: [false, nil]`
  appended LAST in canonical order (the vocabulary's only addition — stays closed at 15);
  `protocol.rb` `elsif dialect.requires_tools_with_tool_history && tool_history?(messages)`;
  pi-ai verified (`:596` the gate + `:1273` detected default false).

- **PHASE 0 rulings (all three, each re-verified in the dist by the judge):**
  1. **#11843 line-cite nitpick (":595-597 → the gate statement is at :596") — ACCEPT**: the
     `else if (compat.requiresToolsWithToolHistory …)` is at :596, inside the cited span; same
     statement, no material conflict.
  2. **#10995 line-cite nitpick (":99-105 → :98-105") — ACCEPT**: `if (!isSameModel) return []` is
     at :98-99; the cited mechanism and its surroundings are the same change to the byte.
  3. **The redacted-arm re-verification note (v1.6.0 drops cross-model REDACTED blocks too; the
     gem's existing redacted arm already matches, so only the non-redacted fall-through moves) —
     ACCEPT**: independently confirmed in the dist — the `if (!isSameModel) return []` at :98-99
     sits ABOVE the redacted/signed checks, so all cross-model thinking blocks drop; the gem's
     `return same_model ? [block] : []` redacted arm already conformed and was correctly left
     byte-held. The delivered fix is exactly the contract's letter.

- **Re-seatings + docs + version (diff-read):** the 5 pre-fix pins RE-SEATED in place, none
  deleted — dialects_spec:9 (defaults pin → false), :71 (14-key vocabulary pin → 15, new key last
  in canonical order, describe title reworded), codec_spec:76 (fold pin → the drop), :191
  (developer-default pin → system), protocol_spec:80 (unconditional `tools: []` pin → the gated
  shape: default arm NO tools key) — each with the v1.6.0 source cites. New pins added: the
  default-flip (undeclared dialect → system for a reasoning model; explicit `true` declaration →
  developer, pi's own API hosts), the cross-model drop (positive + redacted arms in one gate pin),
  both #11843 arms (declared-true → `tools: []`; no history → no key). 294 = 290 + 4 new pins.
  Docs table 14→15 keys with the false default and the new row; `version.rb` 0.10.0; repo-root
  Gemfile.lock moved exactly the two fast-completions lines (PATH + CHECKSUMS); a `## 0.10.0`
  CHANGELOG section with the three fixes + the re-pin + the provenance move; CAPTURE.mjs import
  re-pinned to the promoted v1.6.0 dist, header digest table re-measured, dated provenance note —
  and the committed driver's reproduction proof was re-proved by the judge's own scratch run.
  Stale pre-repin digests: 0 hits anywhere in the repo. No `gem build`/install artifacts in the
  lane tree (correctly left to the lock lane); repos outside fast-llm clean.

- **Disagreement count: NONE** (objections: NONE; the two line-cite nitpicks + one re-verification
  note, all ACCEPTED above — no grounds/spec/AC line read wrong).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | gem-state GEM_STATE_OK at wt (judge-run); three fixes verified against the v1.6.0 dist sources; trio byte-held; vocabulary closed at 15, one new key | §1 | PASS |
| AC2 | Judge re-capture: 13/13 digests byte-exact (6 movers at the frozen literals reproduced as predictions, pre-repin literals 0 hits; 7 stable + 2 zai_strict byte-held — cmp ×9 clean); field diff role ×5 / role+content ×1 exactly the census; gem suite green at BOTH arms (base 290/0 standing tree; delivered 294/0 judge-run at wt) | §2 | PASS |
| AC3 | version 0.10.0; lock records PATH gem 0.10.0 (exactly two lines); CHANGELOG `## 0.10.0` section; docs table 15 keys coherent; 47-file byte-held table green at BOTH arms (gem-scope at wt + base gate run); CAPTURE-STRICT.mjs + 9 byte-held fixtures byte-held | §3 | PASS |
| AC4 | The I114-ordered standing fix is IN the frozen wire-golden gate (path-normalized `<ORACLE_PKG>` digester through tart's own SystemPrompt.pi_package_dir); judge cold run GREEN — BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`, session goldens OK; the delivered-arm re-proof rides the lock lane (rig mock models reasoning:false ⇒ byte-held across the flip) | §4 | PASS |
| AC5 | Lock-lane deliverable (build + install the MERGED artifact, the 0.10.0 pin, seat resolution) — the gem lane correctly built/installed nothing (no artifacts in wt); not reachable by gem-lane evidence | §5 | INVALID (lock lane) |
| AC6 | Lock-lane deliverable (the two agent_loop_test re-seats at the delivered arm); base arm green (suite-par 1739/0F/0E/5S, lock-scope clean, agent_loop defs 70, developer count 5 pre-fix as the gate wants post-lock 1); not reachable by gem-lane evidence | §6 | INVALID (lock lane) |
| AC7 | Delivered-arm battery is the lock lane's verification (tart against the installed 0.10.0); the frozen battery-sweep ran 13/13 GREEN cold at the default (v1.6.0) oracle this session — the census's zero-screen-movement property holds at the gem lane's arm; not fully reachable until the lock lane lands | §7 | INVALID (lock lane) |
| AC8 | oracle-pins GREEN cold (retired `abe508e1b`@1.1.0 dist byte-stable 1070 files; promoted `faac58588`@1.6.0 local-only, boots 1.6.0; repos/pi main frozen) | §8 | PASS |

- **Iteration (gem-lane scope):** **CONTINUE** — the diff vs the Specification is faithful on every
  letter (the three fixes at their v1.6.0 target shapes, the 6 digest re-pins reproduced
  byte-exactly through the fixed tree by the judge's own hermetic capture, the 7+2 regression rows
  byte-held, the 5 pins re-seated never deleted, version/docs/CHANGELOG/lock/provenance coherent),
  with zero PHASE 0 objections surviving. This is a PER-LANE CONTINUE: the iteration stays OPEN —
  lane `lock` (tart, `--base 72f8598`) dispatches next and completes AC5/AC6/AC7 at the delivered
  arm. NOTE FOR THE DRIVER: the LOCAL integrate of the gem lane (not the PR merge) is what
  unblocks the lock lane — its first act is `gem build` from the integrated
  `gems/completions` tree; the fast-llm PR may open and sit under owner review in parallel.

### lane `lock` (I115 gem-wire-1.6, judged cold this session — this verdict COMPLETES the iteration: both lanes judged)

- **Mechanical post-flight (by command):** `architect verify gem-wire-1.6` — lock lane (a)–(d) all
  PASS (frozen sections untouched, no builder commits, scratch report present, in-bounds).
  `git diff e1f7c51 HEAD -- architecture/I115-gem-wire-1.6.md` — confined to the post-freeze Builder
  Report/Verdict transcription region (a single hunk @@ -1661; Grounds / Specification / Acceptance
  Criteria byte-untouched since the freeze). `git -C build/I115-gem-wire-1.6-lock/wt log 72f8598..` —
  EMPTY (zero builder commits); porcelain = exactly the 4 frozen touch paths, zero untracked. The
  gate-source round-trip re-verified programmatically (`/tmp/t115/gates-src/*.cmd` byte-identical to
  the frozen fence cmd bodies, all ten). `architect evidence gem-wire-1.6 --lane lock` — transcribed
  251 lines (commit `603959d8`), the builder's four concerns on the record verbatim.

- **Gates run cold by the judge (never on builder faith):** `architect gate gem-wire-1.6` at the
  frozen bases reproduced the rehearsal stamp exactly — GREEN: oracle-pins, **wire-golden at the
  CANONICAL seat (BODY `d7bb1b19…` — the path-normalized standing literal holds cold; TOOLS
  `af3bf2d7…`, params, session goldens)**, suite-par (1739/0F/0E/5S, arm=absent, wall 37s),
  **battery-sweep 13/13 at the canonical seat — s16 `ec=0 candidates=[]` and s9 ×3 clean: the judge's
  own canonical-path re-prove of the two seat-red classes**, lock-scope, gem-suite (294/0 at merged
  main `b21632d`), gem-state, gem-scope; RED exactly on the two declared-new lock gates with their
  rehearsal lines (lock-repin "Gemfile does not pin 0.10.0"; lock-pins "developer-role assert count
  is 5 (want 1…)"). Then the full battery INDEPENDENTLY at the delivered worktree
  (`architect gate gem-wire-1.6 lock` + manual caps-prefixed rig legs): **suite-par arm=delivered
  1739/0F/0E/5S wall 38s — membership 1739 at BOTH arms; lock-repin `LOCK_REPIN_OK pin=0.10.0
  lock=0.10.0 resolved=0.10.0`; lock-pins `LOCK_PINS_OK developer=1 system=10 cite=present
  changelog=entry`; lock-scope `LOCK_SCOPE_OK touch_set=4 neighbors=19 agent_loop_defs=70`;
  oracle-pins OK**; wire-golden RED on BODY alone (`a0c9ad2d…` vs `d7bb1b19…`; NBODY=1 and TOOLS
  byte-held); battery-sweep red on s9+s16 alone (the seat classes, ruled below). All judge rig runs
  carried the frozen caps prefix (HERDR_*/detection scrubs + TART_HYPERLINKS=0 TART_IMAGE_PROTOCOL=none,
  private tmux, server killed per leg); post-remediation every rig leg booted both sides (rig ec=0
  on all three judge wire legs).

- **Diff vs the Specification (judge-read):** Gemfile exactly one line — the version pin
  0.9.0→0.10.0, the I52 D8 shape, never a path pin. Gemfile.lock exactly 3 lines (:93 the GEM dep,
  :156 the DEPENDENCIES pin, :183 the CHECKSUMS entry) — the surgical re-pin. test/agent_loop_test.rb
  exactly the four default-arm asserts (pre-edit :483/:486 Pin 8 main+summary, :517/:525 Pin 9
  boot+restore) `developer`→`system` plus the two pins' comments carrying the v1.6.0 cites
  (`openai-completions.js:890` instructionRole + `:1259-1265` supportsDeveloperRole = isOpenAI — the
  default arm is non-OpenAI); the zai explicit-true pin keeps `developer`; def names byte-held; def
  count 70; nothing else rides in the file. CHANGELOG one Unreleased Changed bullet naming
  fast-completions 0.10.0 + #10741. The 19-file frozen-neighbor sha table byte-held (lock-scope
  GREEN, incl. models.rb + agent/system_prompt.rb).

- **PHASE 0 rulings (the builder's findings, each premise independently verified):**
  1. **The frozen-mode checksum premise — ACCEPT.** The spec's "the lock entry carries no checksum
     until the remote has it — expected, not a defect" is FALSE under the rig's `BUNDLE_FROZEN=true`
     tart boot: bundler 4 hard-fails an empty CHECKSUMS entry (the ProductionError class verified in
     the seat's bundler 4.0.23 `definition.rb:905`), so a bare CHECKSUMS line means the rig's tart
     side never boots and every rig-bearing leg reds on boot — measured by the builder (ec=2,
     boot_timed_out, 0 requests) and consistent with the judge's post-remediation all-boots-clean.
     The remediation — recording the lane-built artifact's sha256 at `Gemfile.lock:183` — is inside
     the touch set and is the TRUE value, not a fabrication: the judge fetched the PUBLISHED
     rubygems 0.10.0 (`gem fetch` in a scratch dir) and it is **BYTE-IDENTICAL**
     (`da6ea4cdead8927f49469f3e051ee22c1932f84fd6d125e7ab59368c597319ab`, `cmp` clean) both to the
     lane-built artifact (`build/I115-gem-wire-1.6-lock/fast-completions-0.10.0.gem`) and to the
     recorded lock checksum. The owner-delegated publish (post-dating the builder's contract) ran
     with exactly the file the builder recorded; cold seats now resolve 0.10.0 cleanly (the judge's
     lock-repin resolved it at this seat). The `114ea3` recorded-transient class stands, now
     resolved at the tip.
  2. **The wire-golden seat-path finding — ACCEPT.** Re-proved at the judge's own seat: at the wt
     the gate reads BODY=`a0c9ad2d…` with NBODY=1 and TOOLS `af3bf2d7…` byte-held; the gate's own
     digester + ONE seat-path substitution (wt → `repos/tart`, `occurrences_seat=1` measured — the
     sole `/Users/eric` fragment in the normalized body is `<seat>/<SBX>/tart`) reproduces the frozen
     literal **`d7bb1b19…` EXACTLY** (FROZEN_MATCH=true; deterministic across two independent judge
     rig runs); the canonical-seat cold gate run is GREEN. The I114 standing fix works as designed —
     the digester resolved and `<ORACLE_PKG>`-normalized the promoted v1.6.0 worktree package dir at
     BOTH seats; the residual red is solely the I105-F9 `<cwd>` seat pointer. The canonical-path law
     governs; the arm is exonerated.
  3. **The battery-sweep seat reds — s16 ACCEPT as measured; s9 ACCEPT the adjudication, MODIFY the
     characterization.** s16: the geometry claim verified mechanically by the judge — the out-dir
     path is 91 chars at the wt vs 70 at canonical (the 21-char seat delta; the report's "22" is an
     immaterial off-by-one), which puts the `run-\d+/` anchor at col 92, outside the 80-col rendered
     fragment (vs col 71 at canonical, 71+6=77 ≤ 81 inside), so the registry's parity-run-path class
     cannot match and the cut footer line reads as a false unknown-candidate — both judge-captured
     candidate bodies are pure path fragments with no anchor (measured). The judge's canonical-seat
     sweep: s16 `ec=0 candidates=[]`. s9: the builder's "I113 transient — 6 consecutive clean cold
     re-runs" does NOT reproduce at the judge's seat — isolated cold s9 runs at the wt read RED 4/4
     (plus 3/3 in-sweep) with the same hint-row pair (`"- ctrl+g for external editor"`, `"+"`), i.e.
     seat-deterministic here, not transient. The ruling is unchanged: the frozen gate's own FAIL line
     pre-prescribes canonical-path re-prove for the standing lane-seat s9-depth class, and the judge
     ran it CLEAN (s9 ×3 `ec=0 candidates=[]` at `repos/tart`, full sweep 13/13 GREEN cold). The
     seat, never the arm — the delivered diff (Gemfile/lock/pins/CHANGELOG) touches nothing that
     renders on a settled screen, and 9/11 wt legs + s5's recorded both-arms wrap pair were clean at
     the delivered arm.
  4. **The gem push — RESOLVED, not open (moot).** The owner-delegated publish already ran; the
     published artifact is byte-identical to the lane-built one (judge-verified); the CI Release
     completed green. Recorded as resolved.

- **Frozen OQs (all four, judge-ratified cold):** **OQ-1** — the published 0.9.0 sha
  `10402f6015ac2f68e10f945865457afc601ea01d7a4bb8a415563f1d4d4bf991` re-fetched from rubygems by the
  judge == the old tart lock checksum (the premise held); the `b4f1ea6` base move and the
  0.9.0→0.10.0 bump are correct, and with the owner's 0.10.0 publish repo-main == published ==
  tart-locked at 0.10.0. **OQ-2** — the two-lane sequential topology worked exactly as designed: the
  lock lane built the artifact from the INTEGRATED tree (fast-llm main `b21632d` contains the lane
  merge `d056fea`; `VERSION = "0.10.0"`). **OQ-3** — the normalized digester + the `d7bb1b19…` literal
  proven cold at the canonical seat AND seat-swap-proven at the wt; the raw `1497b893…` stays the
  recorded I114 docket state. **OQ-4** — the touch-set expansion was the measured #10741 echo; the
  re-seats are the OBSERVABLE of the fix itself (the freeze-time blast radius predicted exactly
  these two pins; the delivered suite is green with them re-seated).

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | gem-state `GEM_STATE_OK` re-run GREEN at merged main by this judge (originally judged at the gem lane) | §1 | PASS |
| AC2 | gem-suite 294/0 at merged main (gem-lane judged; judge re-run green) | §2 | PASS |
| AC3 | gem-scope `GEM_SCOPE_OK` at merged main (gem-lane judged; judge re-run green) | §3 | PASS |
| AC4 | Judge cold run GREEN at the canonical seat (BODY `d7bb1b19…`, TOOLS `af3bf2d7…`, params `d4cc39c6…`, session goldens); at the wt the gate reads RED solely through the I105-F9 `<cwd>` seat pointer — the gate's own digester + one seat-path substitution (`occurrences_seat=1`) reproduces `d7bb1b19…` EXACTLY, judge-proven twice; the `<ORACLE_PKG>` normalization resolved the v1.6.0 worktree package dir at both seats (the I114 standing fix working as designed) | §4 | PASS (canonical-path adjudication) |
| AC5 | `LOCK_REPIN_OK pin=0.10.0 lock=0.10.0 resolved=0.10.0` (judge-run at the wt); the 3-line surgical lock diff (:93/:156/:183); in-lane resolution from the locally-installed lane-built artifact (the builder's pre-publish bundle-update transcript); the publish ran owner-delegated and the published artifact is byte-identical to the recorded checksum (judge `gem fetch` verified) — the checksum remediation ACCEPTED (PHASE 0 ruling 1); cold seats resolve cleanly now | §5 | PASS (with the accepted checksum remediation) |
| AC6 | `LOCK_PINS_OK developer=1 system=10 cite=present changelog=entry`; the four re-seats exactly at :483/:486/:517/:525 (diff-read), the zai explicit-true pin keeps developer, def names byte-held, defs=70, CHANGELOG Unreleased entry; membership 1739 at BOTH arms (judge-run: base 1739 + delivered 1739); nothing else rides in the file | §6 | PASS |
| AC7 | Delivered-arm battery: 9/11 legs clean + s5 the recorded both-arms wrap pair (ok=true); s9/s16 reds are the seat classes per the frozen gate's own adjudication line — the judge's canonical-path re-prove ran the full sweep CLEAN 13/13 cold at repos/tart (s9 ×3 ec=0, s16 ec=0); zero screen-movement reds attributable to the delivered arm | §7 | PASS (canonical-path adjudication) |
| AC8 | oracle-pins GREEN at both the canonical seat and the wt (judge-run both) | §8 | PASS |

- **Iteration (BOTH lanes — this verdict completes it):** **CONTINUE.** The diff vs the Specification
  is faithful on every letter: the version-pin lock re-pin (3 surgical lock lines), the two #10741
  pins re-seated in place never deleted with the v1.6.0 cites, one CHANGELOG entry, membership 1739
  at both arms, and the wire goldens byte-held across the flip (proven at the canonical seat +
  seat-swap at the wt). Zero PHASE 0 objections survive; both builder findings ACCEPTED (one with a
  characterization correction: s9 at the lane seat is deterministic in the judge's measurement, not
  transient — the frozen gate's canonical-path re-prove governs either way). The `114ea3`
  recorded-transient class is RESOLVED at the tip: the owner's 0.10.0 publish is live and
  byte-identical to the recorded checksum. NOTE FOR THE DRIVER: the integrated lock changes ride
  PR jetpks/tart#31's branch — #31's CI now resolves 0.10.0 from rubygems (the published sha
  `da6ea4cd…` == the lock's recorded checksum, judge-verified), so #31's CI is unblocked; the
  wire-golden gate stays canonical-seat-green on the standing branch (the `<cwd>` pointer is the
  I105-F9 same-path-swap class — never amend the frozen gate).
