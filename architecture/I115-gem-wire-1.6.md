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
`architect rehearse gem-wire-1.6` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze gem-wire-1.6` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse gem-wire-1.6` — before the freeze, while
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
subsection per lane. A copy is written to build/I115-gem-wire-1.6-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section gem-wire-1.6 prompt --append --lane <lane> --from build/I115-gem-wire-1.6-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I115-gem-wire-1.6-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence gem-wire-1.6 --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section gem-wire-1.6 verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify gem-wire-1.6`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
