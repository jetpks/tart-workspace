# Spec digest — I95 loop-parity (2026-11-14T06:0xZ)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `loop-parity` (ordinal 95), arch file
  `architecture/I95-loop-parity.md`, freeze SHA
  **`bdacce466c033bde6115b1e051369b6bbe6f28b4`** (freeze-record commit
  `b1aa718`, working tree clean after — modulo the pi-side `.pi/agents/*.md`
  drift the architect-loop extension itself rewrites at session_start, the
  owner's to commit).
- Plan: `notes/plan-20261114T052738Z-tart-loop-parity.md`, ENTRY 1 of 1 —
  the ONLY entry. TWO lanes, DISJOINT REPOS:
  - `driver-mode` (repo **tart**, base `531f4f5` = origin/main = the 0.2.1
    release): NEW `lib/tart/architect_loop.rb`, NEW
    `lib/tart/tools/architect_loop.rb` + `architect_compact.rb`, NEW
    `test/architect_loop_test.rb`, MODIFIED `bin/tart` (register + gate,
    interactive boot only), `lib/tart/agent/loop.rb` + `lib/tart/compaction.rb`
    (the customInstructions carry + the pending-manual post-run seam), ONE
    comment line in `lib/tart/commands.rb` (the recorded-reduction note),
    CONDITIONAL `lib/tart/child_env.rb` + `lib/tart/tools/bash.rb` (the
    env-audit cure arm only), scratch
    `build/I95-loop-parity-driver-mode/{scratch/**,report.md}`.
  - `looplog-records` (repo **space-architect**, base `2cd5979` =
    origin/main): `lib/space_architect/looplog.rb` (two tart roots + the
    tart-record adapter), `test/looplog_test.rb`, NEW
    `test/fixtures/looplog/tart-*.jsonl` (pi fixtures BYTE-FROZEN), scratch
    `build/I95-loop-parity-looplog-records/{scratch/**,report.md}`.
- Integration: `architect integrate --into project/loop-parity` per repo
  (the `lanes` block carries it; the driver verifies both lane records read
  `project/loop-parity` — the I86/I92 normalization precedent). NO pushes;
  the owner lands both PRs, tags the gem release, runs
  `architect install`, THEN the KB live fire (the plan's post-landing list).
- space.yaml: verdict pending; rehearsal stamp
  `2026-11-13T23:02:22-07:00` (local), gates_digest
  `b5e0f5b503120f13595383bf2d5c4b51b2487786b41cac8863c6fdf20a93311a`.

## The rehearsal vector (the fresh stamp)

`build/rehearse/I95-loop-parity-20261113T230222.542877.md`: **10 GREEN / 0
RED / 0 BROKEN** — the checkouts sit AT their bases, so every lane-specific
gate GREENs its absent-disjoint arm and both suite gates pin the base
literals exactly (tart 1547; gem 708). The first rehearsal
(`…225447.md`) went 7G/1R/2BROKEN and caught TWO real gate defects, both
fixed pre-freeze: (1) a rail-sha TRANSCRIPTION TYPO (`cb53c2c3` for
`cb53d2c3` — the correct value was measured directly from bin/tart in the
same session; 64-char shas must be diff-checked, never re-typed); (2)
**bash-3.2-as-/bin/sh cannot parse a `case` statement inside a command
substitution** (`syntax error near unexpected token ';;'`) — the scope gates
are now case-free (prefix test `[ "$branch" != "${branch#lane/}" ]` +
`grep -vE '^(t[0-9]|build/)'`). Carry this law forward: NO `case` inside
`$( )` in any gate.

## Spec-time measurements (this session, 2026-11-14, at the checkouts)

- tart @ `531f4f5` (branch main): suite
  **1547 runs / 10593 assertions / 0F / 0E / 5S**, wall 3m38s, at
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`. Assertions
  drift (the standing dynamic-counter band) — gates pin runs + F/E/S only.
  Standing local residue (the owner's, plan-declared): MODIFIED tracked
  `Gemfile.lock` (2+/2−) + untracked `t90*/` — the scope gates exempt both
  OFF lane branches; lane trees cut clean from origin/main.
- space-architect @ `2cd5979` (branch main, clean): `bundle exec rake test`
  **708 runs / 3591 assertions / 0F / 0E / 0S**, wall 1m45s (identical to
  the I93 base — stable).
- bin/tart wake-rail region sha256 (the I48 synthetic-Proc ferry, sed range
  `/# I48: the subagents completion wake arrives as a synthetic Proc/,/^
  end$/p`): **`69fc1a57f176ac57b9a75d17edb4731dcb53d2c3a0a22236b8171b6772fbf0d4`**
  — IDENTICAL to the I94-frozen value (the rail survived the 0.2.1 release).
- `lib/tart/subagents/wake_bridge.rb` sha256:
  **`1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc`**.
- Both bases re-verified unmoved at freeze time (HEAD == origin/main both
  repos).

## The forensic grounding this spec performed (feeds lane B's report)

- The plan's "I94 run ABSENT from looplog --list" oddity does NOT reproduce:
  `architect looplog --list` (installed 9.9.1, from the space root AND
  repos/space-architect; also the dev checkout) lists the full I94 program
  (spec 19:23, builders 19:57/19:59, judge 20:19, narrator 20:21, all
  2026-11-13 local) + the in-flight I95 spec child + the stale Oct rows.
  Records: `~/.pi/agent/sessions/--Users-eric-architect-spaces-20261009-pi-port--/subagent-artifacts/<runid>_<agent>_transcript.jsonl`
  (41 entries). pi-subagents writes artifact transcripts under the SPAWNING
  session's dir — subagent-driven loops ARE tracked; the plan-time
  observation was most plausibly a FOLLOW-mode read (follow adopts nothing
  outside the 900 s window). Lane B EXTENDS a working law.
- tart record shapes measured over the real corpus (38 run dirs; the three
  largest child transcripts): run dir `<home>/<uuid7>/status.json` carries
  {id, agent, task, taskChars, mode, state, pid, cwd, asyncDir, sessionRoot,
  startedAt(epoch-ms), lastUpdate, timeoutMs}; the transcript is
  `<run>/sessions/<slug>/<ts>_<uuid>.jsonl` — session v3: header
  {type:"session",version:3,id,timestamp,cwd} then message entries; assistant
  entries carry String content PLUS tool_calls/thinking/thinking_signature/
  input_tokens/output_tokens/cache_write_tokens/provider/model/finish_reason;
  tool results are role:"tool"+tool_call_id+String. The KB defect run
  `01a1d885-…` (worker, "Sleep 900 seconds FIRST") grounds both defect and
  shape. The `(session)` label for agent-less session files is the gem's
  existing law (`LoopCost::SESSION_AGENT`).

## Verification commands actually used (exact, tested this session)

- House bar (tart): `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree).
- Standalone (tart): `TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Itest test/<file>.rb [--name "/live/"]`.
- Gem bar: `bundle exec rake test`; standalone
  `bundle exec ruby -Itest test/looplog_test.rb`.
- Looplog module-level smoke (no TTY / no CLI arg plumbing — robust in
  gates): `TART_SESSIONS_DIR=… TART_SUBAGENTS_HOME=… bundle exec ruby -Ilib
  -e 'require "space_architect/looplog"; require "stringio"; s=StringIO.new;
  Space::Architect::Looplog.list(space: ARGV[0], io: s, env: ENV); print
  s.string' <space-path>`.
- Sections: `architect section loop-parity grounds|specification|
  acceptance-criteria --from tmp/t95-spec/<file> -m "…"` (replace = whole
  section); prompts `architect section loop-parity prompt --append --lane
  <lane> --from build/I95-loop-parity/prompt-<lane>.md -m "…"` (the CLI
  prepends `### <lane>`; scratch files carry NO `###` heading — no duplicate
  occurred this session). The `lanes` fenced block lives INSIDE the
  Specification's "Lane plan" section — `architect provision` parses it;
  a prose-only lane plan provisions NOTHING (caught and fixed pre-freeze).
- Rehearse/freeze: `architect rehearse loop-parity --color never` (~6 min:
  both suites), `architect freeze loop-parity --color never` (exit 0 on the
  fresh stamp; no --skip-rehearse).

## House conventions the next spec must honor

- Carried (I88–I94 digests): /bin/sh no `set -e`; NEVER nohup; builders
  never commit/stage; itemize-and-defend; gates end in sentinel echo +
  stdout_match; mktemp-only gate scratch (`/tmp/t95*` this era);
  untracked-scratch exemption `^t[0-9]`; the Gemfile.lock exemption OFF lane
  branches (the owner's standing local modification; on lane trees the ONLY
  legitimate Gemfile.lock movement is the bundler self-checksum heal class,
  I85/I86 — itemize-and-defend + `--accept-bounds`, never silent).
- NEW this spec: (1) **no `case` inside `$( )` in gates** (bash-3.2-as-sh
  parse failure — use prefix tests + grep -vE); (2) 64-char shas are
  diff-checked against the measured value, never retyped by hand (the
  c2/d2 typo class); (3) content-conditional gate arms work unchanged for
  DISJOINT-REPO lanes (each gate's arm keyed on its own repo's deliverable
  presence — `git diff --quiet <base> -- <file>` is a clean arm switch);
  (4) gate-extracted command blocks reproduce via
  `python3 + /bin/sh <file>` before rehearsing (the fastest way to pre-catch
  shell-dialect defects); (5) gates never reach outside their repo tree —
  report-section requirements are AC prose judged from the evidence
  transcript (the I93 pr-body relative-path lesson applied).
- The space checkout may move mid-spec (I94 lesson) — re-read
  `git rev-parse HEAD origin/main` in BOTH repos before freezing; a base
  change is a supervisor decision.

## Decisions taken (one-line reasons)

- D1 default-OFF settings gate, key `architect_loop`, env
  `<IDENTITY>_ARCHITECT_LOOP`, INTERACTIVE boot only — an additive module
  moves no settled byte at base (the I74 precedent); default-on is the
  owner's follow-up (the I70 flip precedent); the print boot never
  registers (driver mode is the launching interactive session's concept —
  the detached-coordinator shape is retired).
- D2 role agents in `.tart/agents` ONLY, tart-consumed frontmatter fields
  (no `systemPromptMode`/`inheritProjectContext`) — owner ruling 3 ("tart
  does not pretend to be pi"); tart's contract ignores those keys anyway.
- D3 compact scheduling = pending-request + post-run drain, NO turn abort —
  pi's ctx.compact aborts the in-flight turn; tart's compaction is
  reactor-fiber/idle-only, and no-abort cannot strand a turn (judge rules
  at OQ 1); the LAW TEXT stays pi's verbatim.
- D4 the customInstructions append is pi's exact bytes
  (`"\n\nAdditional focus: " + …`, compaction.ts:719-720) — the recorded
  reduction in commands.rb:223-225 is thereby removed (one comment line
  amended, declared in the touch set).
- D5 the builder guard rides the I47 tool_call channel (pi's guardDenial,
  20 verbs, `-C`/`-c` skipping, segment split); pi's `bash -n` parse-check
  denial NOT ported (a pi-harness turn-economy guard — declared exclusion).
- D6 lane B's two tart roots: subagents home = per-run records
  (status.json identity, space-cwd filter, newest transcript);
  sessions-root slug dir = `"(session)"` rows (the gem's own LoopCost
  label — no invented markers; judge rules at OQ 3). Reader-side env
  overrides are the GEM's own (`TART_SESSIONS_DIR`, `TART_SUBAGENTS_HOME`)
  — never tart's identity-namespaced spawn-side keys.
- D7 the toy live-fire is in-suite real-children e2e (MockLLMServer, the
  intercom/e2e reference idioms), NOT env-keyed — the suite adds ZERO new
  skips (the "5 skips" literal stays frozen); the env audit's LIVE pty leg
  is scratch + report (judge reads it via evidence), the hermetic pin is
  in-suite.
- D8 suite gates pin strict-greater-than base (tart > 1547, gem > 708), not
  constructed pin counts — the plan's own floor wording; hollow-file guards
  are separate gate legs (runs ≥ 15 / ≥ 8 / ≥ 2).

## Known unknowns / open items for the judge

1. Grounds OQ 1 — the compact scheduling deviation (D3): ratify or rule
   closer to pi's abort-the-turn shape.
2. Grounds OQ 2 — BRIEF §6 built-in list: cite-only (as frozen) or a BRIEF
   word-edit logged as a project-scope decision.
3. Grounds OQ 3 — the `(session)` arm breadth on the tart sessions root
   (historical interactive sessions list too; no mode marker exists in the
   session format to filter them).
4. Grounds OQ 4 — the env-audit cure arm: adjudicate the measurement's
   honesty; the conditional touch files are legitimate ONLY under the cure.
5. The driver playbook's ported prose is audited by ELEMENT LIST (A-Law 6
   (a)–(l)), not byte-freeze — the builder's report carries the
   carried-verbatim vs new-minted table; spot-check the never-idle-first-
   spawn sentence (byte-frozen in AC3) and the routing-pins line.
6. The stale space-level `integration_branch: project/issue-fixes` residue
   in space.yaml (I94's) — the integrator rewrites it at integrate time;
   cosmetic if it lingers.

## Lane + Builder Prompt provenance

- `driver-mode`: scratch prompt assembled at
  **`build/I95-loop-parity/prompt-driver-mode.md`**; recorded into the arch
  file Builder Prompt section (commits `cce5292` → survives the later
  section replaces; final arch file verified to carry both `###` lanes).
  The driver copies it to `build/I95-loop-parity-driver-mode/prompt.md` for
  dispatch.
- `looplog-records`: same pattern at
  **`build/I95-loop-parity/prompt-looplog-records.md`** (commit `1239a44`)
  → `build/I95-loop-parity-looplog-records/prompt.md`.
- Section scratch sources: `tmp/t95-spec/{grounds,specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze arch
  bytes at `bdacce4` are the contract).
