# Spec digest — I98 orphan-result-persistence (2026-11-15T06:24Z)

Facts for the judge / the driver / the next spec. No narrative.

## The frozen iteration

- Iteration: `orphan-result-persistence` (ordinal 98), arch file
  `architecture/I98-orphan-result-persistence.md`, freeze SHA
  **`57894b12d3d2abcc3aa42b50237f47e53c9eb0a4`** (the prompt commit —
  the last contract-touching; freeze-record commit `69f3b5a` "I98:
  record freeze sha"). Plan:
  `notes/plan-20261115T042354Z-schema-seam-parity.md` @ `1c87d31`,
  ENTRY 2 of 2 — the LAST entry. ONE lane `core`, repo **tart**;
  **fast-llm is READ-ONLY** (the no-change verdict is a scratch
  deliverable, not a diff). Siblings jetpks/tart#21's
  attribution-correction comment (2026-11-15).
- **Base derived at spec time (the ENTRY 2 constraint):** origin/main
  STILL `52566e6` (I97 unmerged); the I97 integrated tip
  **`1e472e9ee61d9f2b5c5c7ef39e84bae299e87752`** on
  `project/schema-seam-parity` is the base — ENTRY 1's derivation
  outputs and SafeExecute pinned bytes exist ONLY there. The checkout
  repos/tart sits ON that branch at exactly `1e472e9` (lib/+test/
  zero-diff vs the sha; tolerated owner residue = the standing
  Gemfile.lock heal + `t90*` scratch). If the owner lands I97 before
  dispatch, main carries the same tree — provision the SHA, not the
  ref.
- Touch set (frozen in the gates): `lib/tart/agent/chat.rb` (the ONLY
  production file), NEW `test/tool_result_persistence_test.rb`
  (exactly 4 pins), `build/I98-orphan-result-persistence-core/
  {scratch/**, report.md}` (incl. `scratch/fast-llm-verdict.md`).
- Driver: `architect provision orphan-result-persistence --base
  1e472e9`; integrate `architect integrate --into
  project/orphan-result-persistence` (lane record's
  `integration_branch` must read `project/orphan-result-persistence`).
  NO pushes; owner lands + files the PR (the #21-comment sibling).
  The stale space-level `integration_branch: project/schema-seam-parity`
  in space.yaml is I97's known-cosmetic residue — the integrator
  rewrites it (same class, I96/I97 digests).
- space.yaml: verdict pending; rehearsal stamp `2026-11-14T23:19:51
  -07:00` (local) = 2026-11-15T06:19:51Z, gates_digest
  `616f11ca067fbc5d72e63b34d610476ced24898121a8eb6991ee45fd1e1fb5f1`.

## The rehearsal vector (the fresh stamp)

`build/rehearse/I98-orphan-result-persistence-20261114T231951.
767133.md`: **9 GREEN / 0 RED / 0 BROKEN** (suite 1589, pins
absent-arm, i96pins 7/75, seam 9/72, digest invariant, repro
absent-arm — the defect shape measured INSIDE the gate, verdict
absent-arm, scope branch=project/schema-seam-parity, stays-intact).
Static-analyzer notes ("no path operand", "unsupported flag(s): v",
"path operand contains an unresolved shell variable") are the known
informational limits (I91–I97 precedent). All 9 gate bodies were
pre-verified cold BEFORE `architect rehearse` (the I95/I96 law):
extracted from the LAST ```gates fence of the acceptance scratch via
the hand-rolled python parser (no pyyaml), `sh -n` each, then run at
repos/tart @ base — all 9 GREEN pre-rehearsal.

## Spec-time measurements (this session, at repos/tart @ 1e472e9)

- Suite cold at the gate command: **1589 runs / 11276-11281
  assertions / 0F / 0E / 5S**, wall ~234 s (assertions float — the
  standing dynamic-counter band; gates pin runs + F/E/S only). Lane
  literal by construction: **1593** (+ exactly the 4 declared pins).
- Standalone at base: safe_execute_binding_test **7/75/0F/0E/0S**,
  schema_seam_test **9/72/0F/0E/0S**.
- **THE DEFECT, probe-measured at base** (probes preserved at
  `/tmp/t98-probe.rb`, `/tmp/t98-probe2.rb` — outside the repo;
  copy into lane scratch): (1) a custom tool whose `call` raises
  `RuntimeError` → 0 persisted tool messages, 0 `:tool_execution_end`
  events, `last_error` set, run ends `[:user, :assistant]`, async
  logs "Task may have ended with unhandled exception", and the NEXT
  request's wire tool message is exactly `{"role"=>"tool",
  "content"=>"No result provided", "tool_call_id"=>"call_1"}` — the
  codec synthetic papers over the orphan; (2) a not-found call →
  record `{"error":"Tool not found: missing_tool"}` persisted and on
  the wire, but `:tool_execution_start`/`:tool_execution_end` fire
  **0/0** (the early return precedes both hook invocations).
- **Path census** (Grounds table, code-cited): all 14 builtins include
  SafeExecute + wrap bodies in the `safe_execute` block (measured
  grep) and MCP::Tool has its own StandardError wall — the reachable
  dangling set is the EXECUTOR layer: before/after hook raises,
  dispatch escapes (TypeError from `**` on malformed args), the
  not-found eventing gap; the join's first-raise kills later siblings
  (subsumed once every child returns). Cancellation shapes + Exception-
  level raises = declared boundary (S6, OQ 1).
- **pi oracle pinned**: agent-loop.ts :806-809 never-rejects law,
  :718-723 not-found immediate result, :770-775 prepare catch, :845-851
  execute catch (the tool's own throw → error result), :898-901
  afterToolCall catch, :470-501 truncated-fail per-call results,
  :623/:741/:760 "Operation aborted"; transform-messages.ts:143-201 —
  the synthetic orphan pass is UPSTREAM pi behavior (fast-llm's is the
  cited port).
- **fast-llm verdict = PARITY-CORRECT, NO CHANGE (measured)**:
  `gems/completions/lib/fast/completions/codec.rb` byte-identical
  across v0.5.0/v0.6.0/v0.7.0/v0.8.0 (sha256 prefix `0603650172d00272`
  at every tag); repos/fast-llm @ `ff11267` = origin/main = v0.8.0,
  tree clean; `Message.tool_result(tool_call_id:, content:, tool_name:
  nil, is_error: false)` SAME signature 0.5.0→0.8.0 (types.rb:141-210);
  the openai wire tool message is `{role,content,tool_call_id}` only
  (codec.rb:204-207 — `is_error` never rides the wire) → the tart fix
  needs NOTHING from the gem. tart pins 0.5.0 (Gemfile:11); the live
  session ran 0.7.0 — the skew changes nothing (owner-routed note).
- Frozen-file shas at base (whole-file, the stays-intact table):
  safe_execute.rb `433cd797…839ec`, schemas/tools.rb `9102b439…ad47`,
  registry.rb `68e8f4fc…91f8`, loop.rb `54bb06cd…eceb`, session.rb
  `bb2c4b71…b1e0`, message.rb `fcd96933…b1ed`, session_sink.rb
  `c01db66e…4bd1`, render/chat.rb `92b442fd…90d9`,
  test/safe_execute_binding_test.rb `0db66450…757` (carried EXACT from
  I97), test/schema_seam_test.rb `9b610fc0…9383`. Wire digest
  invariant `d4cc39c6…7b30` green at base (gate re-run).
- Key seam facts for the builder: the chat hooks ARE the event
  emitters (loop.rb:965-987 `install_chat_callbacks` — no other
  registrants, measured grep); the TUI renders via
  `:tool_execution_end` → `finalize_tool_block` (render/chat.rb:680)
  and the SESSION SINK persists tool results via the same event
  (`tool_execution_record`, session_sink.rb:336-352, `isError`
  projection ready); `message_end` projects user/assistant ONLY —
  tool messages reach the session file through the
  `tool_execution_end` record + the `:tool_message` record arm;
  `Fast::Completions::CancelledError < StandardError` (errors.rb:62 —
  a generic StandardError belt would SWALLOW it: the explicit
  re-raise arm must come first); `Async::Cancel < Exception` (escapes
  all StandardError belts by design).

## Verification commands actually used (exact, tested this session)

- House bar: `TERM=xterm-256color COLORTERM=truecolor bundle exec
  rake` (cwd a tart checkout / lane worktree). Standalone:
  `TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest
  test/<file>.rb`.
- Probe runner (the pin-7 harness idiom works driverless):
  `bundle exec ruby -Itest /tmp/t98-probe.rb` from repos/tart
  (minitest autorun with 0 tests exits 0 — the puts output is the
  evidence).
- Gate-block pre-verification (the I95/I96 law): hand-rolled
  extraction `/tmp/t98-gates/extract.py` (rfind the LAST ```gates
  fence in the acceptance scratch; regex the `- id:` blocks; dedent
  `cmd: |-` by 4), `sh -n` each, then `sh <gate>.sh` cold at repos/
  tart @ base BEFORE `architect rehearse`.
- Sections: `architect section orphan-result-persistence
  grounds|specification|acceptance-criteria --from tmp/t98-spec/
  <file> -m "…"`; prompt `architect section orphan-result-persistence
  prompt --append --lane core --from build/I98-orphan-result-
  persistence/prompt-core.md -m "…"` (scratch carries NO `###`
  heading; the CLI prepends `### core`).
- Rehearse/freeze: `architect rehearse orphan-result-persistence
  --color never` (~7 min incl. the suite), `architect freeze
  orphan-result-persistence --color never` (ec=0 on the fresh stamp;
  no --skip-rehearse).

## Repo seams this iteration touches or discovered

- `lib/tart/agent/chat.rb` `execute_tool_call` (:257-271) — the belt
  lands here; `run_tool_batch` (:249-255) is the FROZEN I50 join (do
  not touch); `error_tool_result`/`append_tool_result`/`result_
  content` are the existing machinery the belt rides.
- Discovered: the not-found arm's hook skip (TUI + status blank);
  the census rows that ALREADY persist (ToolGate consult/handler/
  block arms; SafeExecute binding; safe_execute block; MCP wall) —
  the belt must not double-wrap or re-route them (S4).
- Discovered: `session_sink.rb` `tool_execution_record` carries
  `isError` already — no sink work needed.
- fast-llm: NOTHING touched (read-only verdict); the codec/types
  facts above are the reusable oracle for any future orphan-work.

## House conventions the next spec must honor

- Carried (I88–I97 digests): /bin/sh no `set -e`; NEVER nohup;
  builders never commit/stage; itemize-and-defend; sentinel echo +
  stdout_match; two-arm `"<ID>_OK arm=absent|delivered"`; NO `case`
  inside `$( )`; mktemp-only gate scratch (`/tmp/t98*` this era);
  untracked-scratch exemption `^t[0-9]`; 64-char shas diff-checked
  never re-typed; Gemfile.lock exemption OFF lane branches (scope
  gate owns it); gate-extraction regexes target the LAST ```gates
  fence; lane-branch scope globs SUFFIX-TOLERANT.
- NEW this session: (1) a two-arm gate whose ABSENT arm RUNS the
  defect probe (not just skips) is stronger evidence — the base arm
  asserts the defect shape (`PERSISTED=0`, `SYNTHETIC=true`) so a
  base change that silently cures/pre-changes the defect reds loudly
  pre-lane; (2) `agent.last_error&.class` in probe output (nil-safe)
  so the delivered arm can grep `^LASTERR=$`; (3) gates can reference
  the SPACE build dir from a repo cwd via `../build/...` (the verdict
  gate) — keep such paths out of `$( )` subshells the static analyzer
  flags; (4) the checkout sitting ON the integration branch that IS
  the base needs no detached worktree — re-verify
  `git rev-parse HEAD` + the lib/test zero-diff before freezing
  literals.

## Decisions taken (one-line reasons)

- D1 the belt lives in `Chat#execute_tool_call` alone — every
  dangling row is reachable from that frame; one file, minimal blast
  radius, all frozen neighbors untouched.
- D2 the child RETURNS the error Message (never re-raises
  StandardError) — the join never dies, siblings persist in call
  order, the run continues (pi's never-rejects law, agent-loop.ts:
  806-809); the I60 arms stay for stream failures only.
- D3 the error vocabulary copies the I94 safe_execute idiom
  (`Class: message (at site)`) inline — model-visible WHAT+WHERE,
  consistent with the in-tool belt; safe_execute.rb is byte-frozen so
  no shared helper (OQ 4).
- D4 not-found eventing added (both hooks fire; bytes stay exact) —
  pi emits start-before-prepare + end for immediate outcomes; the
  arm's TUI blank is the same defect family (OQ 2).
- D5 cancellation + Exception-level raises stay OUT (S6) — the plan's
  census omits them, the frozen I50 join contract collides with
  pi's per-call abort records, and Async::Cancel unwinding is
  exception-based where pi's signal is cooperative (OQ 1; follow-up
  candidate with an owner ruling).
- D6 fast-llm = no-change with recorded evidence — codec
  byte-identical 0.5.0→0.8.0, the pass is upstream-pi parity, pi's
  own executor makes orphans unreachable; the net stays as the
  last-resort for foreign/interrupted transcripts (OQ 5).
- D7 exactly 4 pins in ONE new self-contained file; i96pins +
  schema_seam_test green standalone + sha-frozen (the byte-freeze is
  the AC5 proof, not new pins).
- D8 the repro gate's absent arm RUNS the defect (see NEW (1)) —
  the RED-at-base evidence is executable, not transcribed-only.

## Known unknowns / open questions for the judge

1. OQ 1 — ratify the cancellation boundary (S6) or rule the
   per-call abort-record arm in scope with the I50 interaction
   adjudicated.
2. OQ 2 — ratify the not-found eventing addition (S3).
3. OQ 3 — ratify the continue-the-turn semantics (a belted failure
   no longer ends the turn with an error assistant — the observable
   loop-level change; today's I60 with-assistant arm becomes
   stream-only).
4. OQ 4 — ratify the 3-line vocabulary duplication in chat.rb.
5. OQ 5 — ratify the fast-llm no-change verdict + the owner-routed
   0.5.0-pin/0.7.0-ran skew posture.
6. Note: `agent_loop_test.rb` has NO pin on a tool-raise executor
   path (measured grep — only loop-internals raise), so D2's
   behavior change has no frozen-pin conflict; the judge should
   still watch the I90 interrupt-belt + I75 signal-hygiene pins at
   the lane tree (the belt touches the frame they unwind through).

## Lane + Builder Prompt provenance

- `core`: scratch prompt assembled at
  **`build/I98-orphan-result-persistence/prompt-core.md`**; recorded
  into the arch file Builder Prompt section via `architect section
  orphan-result-persistence prompt --append --lane core --from …`
  (commit `57894b1`; the CLI prepends the `### core` heading — the
  scratch carries none). The driver copies it to
  `build/I98-orphan-result-persistence-core/prompt.md` for dispatch.
- Section scratch sources: `tmp/t98-spec/{grounds, specification,
  acceptance}.md` (the arch file is authoritative; the post-freeze
  bytes at `57894b1` are the contract).
- Spec-time probes (reference only, outside the repo):
  `/tmp/t98-probe.rb`, `/tmp/t98-probe2.rb`; pre-verified gate bodies
  + the extractor at `/tmp/t98-gates/`.
