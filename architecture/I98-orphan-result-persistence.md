# I98: orphan-result-persistence

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

Facts measured this session (2026-11-14/15) unless cited. Every literal
below was re-measured at the derived base; nothing is trusted from the
plan or prior digests.

### The plan, the issue, the base

- Plan: `notes/plan-20261115T042354Z-schema-seam-parity.md` @ `1c87d31`
(read from disk), ENTRY 2 of 2 — this iteration IS ENTRY 2. Standing
context applies. ENTRY 1 (I97 `schema-seam-parity`) landed
CONTINUE-integrated: lane commit `f95b682` merged `1e472e9` on branch
`project/schema-seam-parity` (unpushed; the owner lands and files the
PR `fixes #21`).
- **Base derived at spec time (measured):** `origin/main` still sits at
`52566e6` (0.2.2 — I97 NOT merged to main yet); the I97 integrated tip
`1e472e9ee61d9f2b5c5c7ef39e84bae299e87752` is AHEAD of main. ENTRY 2's
constraint (plan + task): build ON TOP of I97's integrated state —
ENTRY 1's derivation outputs and SafeExecute pinned bytes stay
byte-exact, and they exist only at `1e472e9`. **Base = `1e472e9`** (the
`project/schema-seam-parity` tip). The checkout `repos/tart` sits ON
that branch at exactly `1e472e9` (measured: `lib/`+`test/` tree
zero-diff vs the sha; the tolerated owner residue is the standing
`Gemfile.lock` heal + `t90*` untracked scratch — scope-gate discipline,
I97 precedent). If the owner lands I97 to main before dispatch, main
will contain `1e472e9`'s tree — the provision base stays the SHA, not
the ref.
- The defect (jetpks/tart#21 owner comment, 2026-11-15, transcribed):
"the real defect chain for the observed session: (1) a tool call that
fails in the executor/gate layer BEFORE SafeExecute#call leaves NO
persisted tool-result record (dangling tool_calls in the session file,
nothing user-visible in the TUI); (2) the codec then papers over the
orphan with the placeholder on the wire only — the model sees a generic
error, the real one is dropped." The placeholder is
`"No result provided"` minted by fast-completions
`codec.rb:96 insert_orphan_synthetic_results` (request-build-time
synthetic for orphaned tool calls).

### The defect, measured RED at base (this session's probes)

Probe harness: the I96 pin-7 idiom (loopback `MockLLMServer` + real
`Agent::Chat` + real `Agent::Loop` + `Core::Loop`/`ScriptedSession`,
scripted responses, no network, no sleeps). Probes live at
`/tmp/t98-probe.rb`, `/tmp/t98-probe2.rb` (outside the repo; nothing
applied).

- **Probe 1 — a tool whose `call` raises a non-ArgumentError
StandardError** (a custom `BoomTool < Fast::Completions::Tool` raising
`RuntimeError, "the REAL failure: kaboom"` — the executor/gate-layer
raise family: a bare tool in the loadout has no ToolGate, no
safe_execute belt): run 1 ends with roles `[:user, :assistant]`,
`last_error: RuntimeError: the REAL failure: kaboom`, **0 persisted
tool messages**, **0 `:tool_execution_end` events** (the pending block
never finalizes — nothing user-visible), and async logs "Task may have
ended with unhandled exception". Run 2 (follow-up turn): the next
request's wire tool message is exactly `{"role"=>"tool", "content"=>
"No result provided", "tool_call_id"=>"call_1"}` — **the codec
synthetic papers over the orphan; the real error is dropped.** The
assistant-with-calls IS recorded (chat.rb:236 `@messages <<
from_gem_assistant` runs before `run_tool_batch`), so the orphan is
reachable from the very next request.
- **Probe 2 — the not-found arm** (model calls `missing_tool`): the
error record `{"error":"Tool not found: missing_tool"}` IS persisted
and rides the wire — but **`:tool_execution_start` / `:tool_execution_
end` fire 0/0** (the early return at chat.rb:262 precedes both hook
invocations) — the TUI shows nothing for the call.

### The path census (code-cited, every exit of `Chat#execute_tool_call`)

`execute_tool_call` (lib/tart/agent/chat.rb:257-271) exits, and who
catches what today:

| # | Path | Today's outcome | Persists? | TUI events? |
|---|------|-----------------|-----------|-------------|
| 1 | `Fast::Completions::Cancellation.check` raise | propagates; turn tears down | NO | partial |
| 2 | tool not found (chat.rb:262) | `error_tool_result` early return | YES | **NO (probe 2)** |
| 3 | `@before_tool_call_hooks` raise (chat.rb:265) | propagates → batch dies → I60 error-assistant arm | NO | partial |
| 4 | `tool.call` — contract validation failure (ToolGate consult, registry.rb:164-166) | returns `{error:}` result | YES | YES |
| 5 | `tool.call` — handler StandardError (ToolGate rescue, registry.rb:181-183) | returns `e.message` | YES | YES |
| 6 | `tool.call` — handler block arm (registry.rb:185-189) | returns reason/default | YES | YES |
| 7 | `tool.call` — ArgumentError at binding (SafeExecute I96/I97 seam) | returns `{error:}` result | YES | YES |
| 8 | `tool.call` — tool-body StandardError (safe_execute belt, safe_execute.rb:175-182; MCP wall, mcp/tool.rb:93) | returns `{error: "Class: msg (at site)"}` | YES | YES |
| 9 | `tool.call` — CancelledError re-raise (gate registry.rb:178-180; safe_execute.rb:172-174) | propagates (the ladder) | NO | partial |
| 10 | `tool.call` — non-StandardError raise (Exception-level) | propagates | NO | partial |
| 11 | `@after_tool_result_hooks` raise (chat.rb:268) | propagates → batch dies | NO | partial |
| 12 | batch join: first child raise kills `children.map(&:wait)` (chat.rb:253-255, the frozen I50 join: re-raises immediately) | later siblings' completed results never append | NO | partial |

All 14 builtins include SafeExecute and wrap their bodies in the
`safe_execute` block (measured grep), and `Tart::MCP::Tool#call` has
its own StandardError wall — so the reachable DANGLING set is the
executor layer itself: rows 2 (events only), 3, 11 (hook raises), and
any raise escaping `tool.call` that is not StandardError-shaped
(TypeError from the `**` splat on a malformed arguments object;
Exception-level row 10 stays a declared boundary). Row 12 is subsumed
for the StandardError family once every child RETURNS a record (no
child raises, the join never dies); the cancellation rows (1, 9) are a
declared boundary (below).

### The pi oracle (how upstream answers each row)

- **Never-rejects law** — `packages/agent/src/agent-loop.ts:806-809`:
"Never rejects for tool failures: unknown tools, validation errors,
blocked calls, and thrown errors come back as `isError: true`."
- Not-found: `agent-loop.ts:718-723` — immediate error result
`` `Tool ${toolCall.name} not found` ``, emitted through the FULL event
path (start at :541-548/:604-611 BEFORE prepare, end at :568-573).
- Prepare/gate throw (hooks, validation): `:770-775` `catch (error)` →
immediate error result with `error.message`.
- The tool's own throw (incl. aborts): `:845-851` `catch (error)` →
error result, `isError: true`.
- afterToolCall throw: `:898-901` → `isError: true`.
- Even output-token-truncated calls get per-call error results:
`failToolCallsFromTruncatedMessage` `:470-501`.
- Abort vocabulary: `"Operation aborted"` immediate results at
`:623/:741/:760`.
- Every path ends `createToolResultMessage(finalized)` +
`messages.push` + emits — pi has NO dangling row in the failure census.
- **The synthetic pass is upstream pi too**: `packages/ai/src/api/
transform-messages.ts:143-201` inserts `content: [{type: "text", text:
"No result provided"}], isError: true` for orphaned tool calls — the
last-resort net, identical in shape to fast-completions' port.

### fast-llm verdict: PARITY-CORRECT, NO CHANGE (measured)

- `repos/fast-llm` sits at `ff11267` = origin/main = **v0.8.0**
(measured; `version.rb` v0.8.0, tag v0.8.0 contains HEAD). Branch
`project/pi-port`, tree clean.
- `gems/completions/lib/fast/completions/codec.rb` is **byte-identical
across v0.5.0 / v0.6.0 / v0.7.0 / v0.8.0** (measured: `git show` of
each tag → same sha256 prefix `0603650172d00272…`). The orphan pass
(`insert_orphan_synthetic_results`, codec.rb:83-130) is unchanged over
the whole 0.5.0→0.8.0 range — the version skew (tart pins 0.5.0 in
Gemfile:11; the owner's live session ran 0.7.0) changes NOTHING about
the defect or the fix.
- The pass is a cited parity port of pi `transform-messages.ts:
143-201` (upstream behavior; the plan's "last-resort net" reading), and
pi's OWN executor never produces orphans (the never-rejects law) — the
net exists for foreign/incomplete transcripts, exactly its tart role
post-fix.
- The tart-side fix needs nothing from the gem: `Message.tool_result(
tool_call_id:, content:, tool_name: nil, is_error: false)` has the SAME
signature at 0.5.0 and 0.8.0 (types.rb:141-210 both tags), and the
openai wire shape `{role: "tool", content:, tool_call_id:}` never
carries `is_error` (codec.rb:204-207) — no pin bump, no release, no
gem change. Recorded as the plan's AC4 "no-change with evidence" arm.

### The frozen surface this iteration must not move (shas at base `1e472e9`, whole-file)

- `lib/tart/tools/safe_execute.rb` `433cd797c4cc91af5e3d2027870cf81c
7587a13a4271697f16d16e4e55b839ec` (I96 rescue + I97 Laws 1-5)
- `lib/tart/schemas/tools.rb` `9102b439887a4271bbad96e46fc5173d8af085
541ae46a6b4ce88169c314ad47` (I97 derived contracts)
- `lib/tart/tools/registry.rb` `68e8f4fcd1f593f81cd560f90a93aa937fc2
0dd5c49684a67f94c17a84a191f8` (I97 boot proof + ToolGate)
- `lib/tart/agent/loop.rb` `54bb06cdcbf6e1a101663529a3879e34640d677e
0f9d7cbf6ca30d94df9cecec` (I60 error arms, I50 join contract)
- `lib/tart/agent/session.rb` `bb2c4b71a097d8bf4d29a80395f9e3787e0190
44a77fd46d254cb8f6b781b1e0`; `lib/tart/agent/message.rb` `fcd96933ea
3eb1fd35fe1c94d0d3feb6977437703875a7c6789812cddf71b1ed`
- `lib/tart/session_sink.rb` `c01db66edfa83f43f721f9da0940f1d4d5a85b
5f9faf044b40712e028bd4bd1` (I74 projection law — `tool_execution_
end` records incl. `isError`)
- `lib/tart/render/chat.rb` `92b442fd5683a5c489b62fae0bd952f7ec15453
1afb5da715e24e787faf690d9` (the render contract)
- `test/safe_execute_binding_test.rb` `0db664506a462830ae95a7be8d06a
173d98f9c8fcd8a32eb83aee7d8a0f27357` (I96 7 pins);
  `test/schema_seam_test.rb` `9b610fc06e4c36032e51b6241d79f4fa48e86e
b402680e5d45b9d8b3575b9383` (I97 9 pins)
- The wire digest invariant `d4cc39c63f9363f07985550861d40f67f4711d9d
e8021afb1e69bee4f0407b30` (I97's canonical 14-schema blob; green at
base this session's gate re-run lineage).

### Suite + harness literals at base (measured cold this session)

- `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` at
`1e472e9`: **1589 runs / 11281 assertions / 0F / 0E / 5S**, wall
234.1 s (assertions float ±11 — the standing dynamic-counter band;
gates pin runs + F/E/S only).
- Standalone at base: `test/safe_execute_binding_test.rb` **7 runs /
75 assertions / 0F/0E/0S**; `test/schema_seam_test.rb` **9 runs /
0F/0E/0S**.
- The pin harness: MockLLMServer script + `Tart::Test::TestChat.build`
+ `Agent::Loop.new(on_event:)` + `Core::Loop.new(session:
ScriptedSession.new).run { agent.run(prompt) }` (test_helper/
mock_llm_server.rb; the I96 pin-7 precedent). Custom tools:
`class BoomTool < Fast::Completions::Tool` with the `parameters` DSL
(probe-proven this session). Request capture:
`server.captured_requests` (parsed bodies).

### Scope boundary: cancellation stays OUT (recorded, OQ 1)

The interrupt family (rows 1/9 + the join's immediate re-raise) is NOT
in the plan's AC1 census ("pre-execute rejection, gate refusal,
SafeExecute binding failure, tool raise, timeout") and collides with
the FROZEN I50 join contract (chat.rb:250-255: "the join re-raises
Async::Cancel immediately — it never waits out natural completion"):
pi's per-call "Operation aborted" records ride a cooperative signal
architecture tart does not have (exception-based unwinding; Async::
Cancel < Exception escapes every StandardError belt BY DESIGN — the
D10/I50 ladder owns it). Full pi-parity here needs an owner ruling on
the I50 interaction — recorded as the follow-up candidate, not silently
half-fixed. The synthetic net remains the net for interrupted
transcripts (pi keeps it for the same corner).

### Standing rulings honored

BRIEF §8 (exact parity, measured bar); builders never commit/stage; NO
pushes — the owner lands; itemize-and-defend; the house gate idioms
(I88-I97 digests): /bin/sh no `set -e`, NEVER nohup, sentinel echo +
stdout_match, two-arm `"<ID>_OK arm=absent|delivered"`, mktemp-only
scratch `/tmp/t98*`, untracked-scratch exemption `^t[0-9]`, no `case`
inside `$( )`, 64-char shas diff-checked never re-typed, lane-branch
scope globs SUFFIX-TOLERANT, Gemfile.lock exemption OFF lane branches
(scope gate owns it), gate-extraction targets the LAST ```gates fence,
no pyyaml on this box (hand-rolled extraction).

## Specification

ONE lane `core`, repo **tart**, base `1e472e9` (the I97 integrated
tip — see Grounds). The fast-llm repo is READ-ONLY this iteration (the
no-change verdict is a deliverable, not a diff). Provision
`--base 1e472e9` (pin the SHA; if the owner has landed I97 to main by
dispatch time, the tree is the same — do not re-derive).

### The deliverable (production: ONE file)

`lib/tart/agent/chat.rb` — the executor belt. Everything else in the
census already persists (Grounds table). The belt restructures
`execute_tool_call` to pi's never-rejects law:

- **S1 — the StandardError belt.** Every `StandardError` raised
  between the executor's entry and the `Message.tool` return —
  `@before_tool_call_hooks` invocation, the `tool.call` dispatch
  (including a TypeError from the `**` splat on a malformed arguments
  object, and any raise escaping the gate/seams that is
  StandardError-shaped) — becomes the call's RESULT, never a re-raise:
  the child RETURNS a `Message.tool` so `run_tool_batch`'s join
  completes normally, `step` appends via `append_tool_result` in call
  order, the run CONTINUES to the next round with the real error in
  context (pi agent-loop.ts:806-809 — the model self-corrects in-turn;
  the I60 error-assistant arms stay for STREAM failures only).
  `Fast::Completions::Cancellation.check` stays FIRST and UNTOUCHED —
  cancellation is not caught by the belt (S6).
- **S2 — true-error vocabulary.** The belted record's content is
  `JSON.generate({error: text})` where `text` follows the I94
  safe_execute idiom VERBATIM: `"#{e.class}: #{e.message} (at
  #{e.backtrace&.first})"` with the site clause omitted when the
  backtrace is nil — the model sees WHAT broke and WHERE, consistent
  with the in-tool belt (safe_execute.rb:175-182). The format is
  re-implemented inline in chat.rb (three lines): `safe_execute.rb`
  is byte-frozen and cannot grow a shared helper — declared cost.
- **S3 — the event law (not-found included).** Every dispatched call
  fires BOTH `@before_tool_call_hooks` (`:tool_execution_start`) and
  `@after_tool_result_hooks` (`:tool_execution_end`) — pi emits start
  BEFORE prepare (agent-loop.ts:541-548) and end for immediate error
  outcomes too (:568-573). The not-found arm therefore fires both
  hooks (duration 0.0) around its existing result; its message bytes
  stay EXACTLY `JSON.generate({error: "Tool not found: #{name}"})`
  (probe-2 measured shape — no rewording). The `@after_tool_result`
  invocation fires with the belted error result on failure arms, so
  the TUI's pending block finalizes through the EXISTING machinery
  (render/chat.rb `:tool_execution_end` → `finalize_tool_block`; the
  session sink's `tool_execution_end` record with `isError` lands via
  the same event — no render/sink edits).
- **S4 — the green path is untouched.** Rows 4-8 of the census keep
  today's bytes and flow: no wrapper adds to the happy path's result
  content, duration, hook order, or message shape. A call that
  succeeds is byte-indistinguishable from base.
- **S5 — byte-frozen neighbors.** The Grounds sha table is the
  regression freeze: `safe_execute.rb`, `schemas/tools.rb`,
  `registry.rb`, `loop.rb`, `session.rb`, `message.rb`,
  `session_sink.rb`, `render/chat.rb`, both frozen test files — all
  byte-exact at the lane tree. No edits outside
  `lib/tart/agent/chat.rb` in production. Wire schemas untouched (the
  digest invariant gate).
- **S6 — cancellation boundary.** `Fast::Completions::CancelledError`
  and `Async::Cancel` keep today's semantics: propagate, no record
  (Grounds "Scope boundary"). The belt must NOT swallow them: rescue
  StandardError only, with the CancelledError re-raise arm FIRST if
  the implementation ever wraps a region where the gem raises it (the
  safe_execute idiom, safe_execute.rb:172-174). Exception-level raises
  (non-StandardError, non-cancellation) stay un-belted — Ruby signals
  must reach the ladder; declared boundary.

### The deliverable (tests: ONE new file)

`test/tool_result_persistence_test.rb` — self-contained, terse
minitest on public interfaces, EXACTLY 4 pins (suite literal
1589 + 4 = 1593), no sleeps, no network, no skips:

1. **raise-persists** — the probe-1 shape: a scripted session whose
   model issues a call to a raising custom tool COMPLETES
   (`%i[user assistant tool assistant]`, `last_error` nil), the tool
   message content decodes to `{"error": …}` starting
   `"RuntimeError: the REAL failure…"` with the `(at …)` site clause,
   and the SECOND captured request's wire tool message carries that
   REAL error and does NOT contain `"No result provided"`.
2. **hook-raise-persists** — a `before_tool_call` hook registered on
   the chat raises StandardError: the call still lands a persisted
   record carrying the hook error's class+message, the batch
   completes, the second round replies.
3. **not-found-events** — the probe-2 shape: a call to a missing tool
   fires BOTH `:tool_execution_start` and `:tool_execution_end`
   (today 0/0 — RED at base), the persisted bytes stay
   `{"error":"Tool not found: <name>"}` EXACT, the wire message
   unchanged.
4. **mixed-batch** — one round with TWO calls (one raising, one
   succeeding): BOTH records land in CALL order, the batch completes,
   the next request carries both real contents (the join never dies —
   row 12 subsumed).

### The deliverable (fast-llm: read-only verdict)

`build/I98-orphan-result-persistence-core/scratch/fast-llm-verdict.md`
— the no-change verdict with the Grounds evidence transcribed (codec
sha identical v0.5.0→v0.8.0 measured at the lane tree; pi
transform-messages.ts:143-201 parity; pi's never-rejects executor law
making orphans unreachable from pi sessions; `Message.tool_result`
signature stable; the openai wire never carries `is_error`; the
0.5.0-pinned / 0.7.0-ran skew note). ZERO commits, ZERO diffs in
repos/fast-llm — the owner's pin-bump/release decisions stay owner
routed (none required by this fix).

### Constraints

- House style: idiomatic Ruby, frozen_string_literal, terse minitest
  on public interfaces (test_helper), no new dependencies.
- Builders never commit, never stage; NO pushes — the owner lands.
- No refactors, no comment rewrites, no cleanup beyond the belt (the
  owner-decoupled idiom-cleanup program stays separate).
- PHASE 0 itemize-and-defend on any deviation from S1-S6, any pin
  count drift, or any frozen-byte movement.

### Lane plan (the frozen source of truth)

Effort at dispatch: **high** — the production diff is ONE file but the
byte-exactness obligations are dense (the I94 vocabulary verbatim, the
not-found message bytes, the frozen-neighbor sha table, the I50 join
and I60 arms untouched), and the 4 pins ride the full loopback harness.

```lanes
- name: core
  repo: tart
  touch:
    - lib/tart/agent/chat.rb
    - test/tool_result_persistence_test.rb
    - build/I98-orphan-result-persistence-core/scratch/**
    - build/I98-orphan-result-persistence-core/report.md
```

## Acceptance Criteria

Frozen at spec time. RED-at-base evidence (hand-run this session at
`1e472e9`, probes `/tmp/t98-probe.rb` + `/tmp/t98-probe2.rb`):

- A raising tool call mid-batch → `persisted tool messages: 0`,
  `tool_execution_end fired: 0`, `last_error: RuntimeError: the REAL
  failure: kaboom`, run ends `[:user, :assistant]`; the NEXT request's
  wire tool message is `{"role"=>"tool", "content"=>"No result
  provided", "tool_call_id"=>"call_1"}` — the codec synthetic papers
  over the orphan.
- A not-found tool call → record persisted
  (`{"error":"Tool not found: missing_tool"}`) but
  `tool_execution_start fired: 0 / end: 0`.

- **AC1 — Persistence invariant.** For every reachable
  tool-execution StandardError failure path — pre-execute rejection
  (hook raise), gate/dispatch escape (raise-shaped), tool raise
  escaping the in-tool belts, malformed-dispatch TypeError — a
  tool-result record (role `:tool`, the call's `tool_call_id`) lands
  in the chat transcript via `append_tool_result` (after_message →
  record → session sink). No reachable StandardError input leaves a
  dangling tool_call; the batch join never dies on a tool failure
  (mixed batches persist ALL calls' records in call order). Declared
  boundaries (not ACs): cancellation shapes and Exception-level
  raises (S6, Grounds boundary, OQ 1).
- **AC2 — Real error surfaces.** The persisted record's content is
  the `{"error": …}` JSON with the I94 vocabulary — `"Class: message
  (at first-backtrace-line)"`, site clause omitted only when the
  backtrace is nil — never a placeholder. On the wire, the next
  request carries that real error; `"No result provided"` is absent
  from every tart-built request for a StandardError failure (the gem's
  synthetic stays as the last-resort net for foreign/interrupted
  transcripts — untouched in fast-llm).
- **AC3 — TUI visibility.** Every dispatched call — including the
  not-found arm — fires BOTH `:tool_execution_start` and
  `:tool_execution_end` (the pending block finalizes through the
  existing render machinery; the session sink's `tool_execution_end`
  record with `isError` lands through the same event). The not-found
  message bytes stay `{"error":"Tool not found: <name>"}` exactly.
- **AC4 — fast-llm verdict recorded, no change.**
  `build/I98-orphan-result-persistence-core/scratch/fast-llm-verdict.md`
  exists and carries: the codec byte-identity across v0.5.0-v0.8.0
  (sha re-measured at the lane tree), the pi transform-messages.ts:
  143-201 parity citation, pi's never-rejects executor law
  (agent-loop.ts:806-809), the stable `Message.tool_result` signature,
  the `is_error`-never-on-the-openai-wire fact, and the 0.5.0-pinned/
  0.7.0-ran skew note. repos/fast-llm has ZERO diffs (the verdict is
  evidence, not a patch); no pin bump, no release (owner-routed
  follow-ups, none required).
- **AC5 — No collateral byte moves.** The Grounds sha table
  (safe_execute.rb, schemas/tools.rb, registry.rb, loop.rb,
  session.rb, message.rb, session_sink.rb, render/chat.rb, both
  frozen test files) byte-exact at the lane tree; production diff
  confined to `lib/tart/agent/chat.rb`; the wire digest invariant
  `d4cc39c6…7b30` holds; the green path is byte-indistinguishable
  from base (S4).
- **AC6 — Suite green, pins additive.** `bundle exec rake` at the
  lane tree: exactly 1589 + 4 = **1593 runs / 0F / 0E / 5S** (the 4
  declared pins in the ONE new file
  `test/tool_result_persistence_test.rb`; no other test file moves);
  the new file standalone: **4 runs / 0F / 0E / 0S**; i96 battery
  7/75/0F/0E/0S and schema_seam 9/0F/0E/0S green (frozen bytes).

```gates
---
# I98 gate battery — bespoke, 9 gates, era prefix t98 (mktemp-only
# scratch /tmp/t98*; no repo-local gate residue). Base literals frozen
# from this session's measurements at repos/tart @ 1e472e9 (the
# checkout SITS at base on project/schema-seam-parity; its tolerated
# owner residue = Gemfile.lock heal + t90* scratch). The lane suite
# literal is by construction (1589 + 4 when the declared pin file is
# present). /bin/sh: no set -e — every leg chains its own exit; every
# gate ends in a sentinel echo + stdout_match; NO case inside $( );
# shas diff-checked; two-arm gates use "<ID>_OK arm=absent|delivered".
# NEVER nohup.
- id: suite
  ac: AC1, AC4, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at the rehearsal tree (the checkout sits at base: 1589,
    # pin file absent). Lane tree: ec=0, exactly 1589 + 4 when the
    # declared pin file is present, 0F/0E/5S. No declared flake
    # classes — a red is real.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec rake 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL suite: rake ec=$ec"; exit 1; }
    want=1589
    [ -f test/tool_result_persistence_test.rb ] && want=$((want + 4))
    echo "$out" | grep -q "$want runs, " || { echo "FAIL suite: runs literal drift (want $want)"; exit 1; }
    echo "$out" | grep -q "0 failures, 0 errors, 5 skips" || { echo "FAIL suite: F/E/S drift"; exit 1; }
    echo SUITE_OK
  expect:
    exit_code: 0
    stdout_match: SUITE_OK
- id: pins
  ac: AC1, AC2, AC3
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (pin file absent at base).
    # Deliverable arm: the new file standalone — exactly 4 runs,
    # 0F/0E, 0S (no live-keyed legs in this file).
    if [ ! -f test/tool_result_persistence_test.rb ]; then echo "PINS_OK arm=absent"; exit 0; fi
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/tool_result_persistence_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "4 runs, " || { echo "FAIL pins: runs literal drift (want 4)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo "PINS_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: PINS_OK
- id: i96pins
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # The I96 battery exists AT BASE — unconditional run, both trees:
    # exactly 7 runs / 75 assertions / 0F / 0E / 0S (the file is
    # byte-frozen this iteration; any drift here means the design is
    # wrong).
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/safe_execute_binding_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL i96pins: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "7 runs, " || { echo "FAIL i96pins: runs literal drift (want 7)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL i96pins: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo I96PINS_OK
  expect:
    exit_code: 0
    stdout_match: I96PINS_OK
- id: seam
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # The I97 derivation pins, standalone, BOTH trees (the file is
    # byte-frozen this iteration): exactly 9 runs, 0F/0E/0S.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest test/schema_seam_test.rb 2>&1); ec=$?
    echo "$out" | tail -3
    [ "$ec" -eq 0 ] || { echo "FAIL seam: standalone ec=$ec"; exit 1; }
    echo "$out" | grep -q "9 runs, " || { echo "FAIL seam: runs literal drift (want 9)"; exit 1; }
    echo "$out" | grep -q " 0 failures, 0 errors, 0 skips" || { echo "FAIL seam: F/E/S drift (want 0F/0E/0S)"; exit 1; }
    echo SEAM_OK
  expect:
    exit_code: 0
    stdout_match: SEAM_OK
- id: digest
  ac: AC5
  cwd: repos/tart
  cmd: |-
    # An INVARIANT, green at BOTH trees: the canonical wire blob over
    # the 14 declared schemas (the I97 gate, byte-for-byte). Any byte
    # movement in any PARAMETERS_SCHEMA literal reds here.
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -e '
      require "tart"
      require "digest"
      require "json"
      m = {"read"=>Tart::Tools::Read,"edit"=>Tart::Tools::Edit,"write"=>Tart::Tools::Write,
           "bash"=>Tart::Tools::Bash,"find"=>Tart::Tools::Find,"grep"=>Tart::Tools::Grep,
           "ls"=>Tart::Tools::Ls,"web_search"=>Tart::Tools::WebSearch,"web_fetch"=>Tart::Tools::WebFetch,
           "memory"=>Tart::Tools::Memory,"subagent"=>Tart::Tools::Subagent,
           "contact_supervisor"=>Tart::Tools::ContactSupervisor,
           "architect_loop"=>Tart::Tools::ArchitectLoop,"architect_compact"=>Tart::Tools::ArchitectCompact}
      blob = m.keys.sort.map { |n| "#{n}:#{JSON.generate(m[n].parameters)}" }.join("\n")
      puts "DIGEST=#{Digest::SHA256.hexdigest(blob)}"
    ' 2>&1); ec=$?
    echo "$out" | tail -1
    [ "$ec" -eq 0 ] || { echo "FAIL digest: probe ec=$ec"; exit 1; }
    echo "$out" | grep -q "DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30" || {
      sha=$(echo "$out" | grep -o "DIGEST=[0-9a-f]*" | cut -d= -f2)
      echo "FAIL digest: wire declaration moved (got $sha)"; exit 1; }
    echo WIRE_IMMUTABLE_OK
  expect:
    exit_code: 0
    stdout_match: WIRE_IMMUTABLE_OK
- id: repro
  ac: AC1, AC2
  cwd: repos/tart
  cmd: |-
    # TWO ARM, both RUN the defect probe end-to-end (no network, no
    # sleeps): a scripted session whose model issues a call to a
    # RAISING custom tool, then a follow-up turn. ABSENT arm (base):
    # the defect shape measured this session — 0 persisted records,
    # the synthetic on the next wire request. DELIVERED arm (lane):
    # the cure — 1 persisted record with the REAL error, 1 end event,
    # the run completes, NO synthetic on the wire.
    arm=absent
    [ -f test/tool_result_persistence_test.rb ] && arm=delivered
    out=$(TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Itest -e '
      require "test_helper"
      require "support/mock_llm_server"
      class BoomTool < Fast::Completions::Tool
        description "Raises a RuntimeError from call"
        parameters({"type" => "object",
                    "properties" => {"label" => {"type" => "string"}},
                    "required" => ["label"]})
        def name = "boom"
        def call(tool_call: nil, **_arguments)
          raise RuntimeError, "the REAL failure: kaboom"
        end
      end
      server = MockLLMServer.new.start
      events = []
      chat = Tart::Test::TestChat.build(server, tools: [BoomTool.new], system_prompt: "probe")
      agent = Tart::Agent::Loop.new(chat:, tools: {"boom" => BoomTool.new},
        on_event: ->(event) { events << event[:type] })
      server.script([
        {type: :stream, content: "", tool_calls: [{id: "call_1", name: "boom", arguments: {"label" => "x"}}]},
        {type: :message, content: "second-round reply"},
      ])
      run1 = nil
      Tart::Core::Loop.new(session: Tart::Test::ScriptedSession.new).run { run1 = agent.run("go") }
      tool_msgs = chat.messages.select { |m| m.role == :tool }
      puts "PERSISTED=#{tool_msgs.size}"
      puts "ROLES=#{run1.map(&:role).inspect}"
      puts "LASTERR=#{agent.last_error&.class}"
      puts "ENDEVENTS=#{events.count(:tool_execution_end)}"
      server.script([{type: :message, content: "third reply"}])
      Tart::Core::Loop.new(session: Tart::Test::ScriptedSession.new).run { agent.run("continue") }
      wire = server.captured_requests.last["messages"].find { |m| m["role"] == "tool" }
      content = wire ? wire["content"].to_s : ""
      puts "SYNTHETIC=#{content.include?("No result provided")}"
      err = begin; JSON.parse(content)["error"]; rescue StandardError; nil; end
      puts "REAL=#{err.is_a?(String) && err.start_with?("RuntimeError: the REAL failure")}"
      server.stop
    ' 2>&1); ec=$?
    echo "$out" | grep -E "^(PERSISTED|ROLES|LASTERR|ENDEVENTS|SYNTHETIC|REAL)="
    [ "$ec" -eq 0 ] || { echo "FAIL repro: probe ec=$ec"; exit 1; }
    if [ "$arm" = "absent" ]; then
      echo "$out" | grep -q "^PERSISTED=0$" || { echo "FAIL repro absent: base must show 0 persisted (defect)"; exit 1; }
      echo "$out" | grep -q "^SYNTHETIC=true$" || { echo "FAIL repro absent: base must carry the synthetic"; exit 1; }
      echo "REPRO_OK arm=absent"
      exit 0
    fi
    echo "$out" | grep -q "^PERSISTED=1$" || { echo "FAIL repro delivered: record did not persist"; exit 1; }
    echo "$out" | grep -q "^ROLES=\[:user, :assistant, :tool, :assistant\]$" || { echo "FAIL repro delivered: session must complete"; exit 1; }
    echo "$out" | grep -q "^LASTERR=$" || { echo "FAIL repro delivered: last_error must be nil"; exit 1; }
    echo "$out" | grep -q "^ENDEVENTS=1$" || { echo "FAIL repro delivered: end event must fire"; exit 1; }
    echo "$out" | grep -q "^SYNTHETIC=false$" || { echo "FAIL repro delivered: synthetic leaked to the wire"; exit 1; }
    echo "$out" | grep -q "^REAL=true$" || { echo "FAIL repro delivered: real error absent from the wire"; exit 1; }
    echo "REPRO_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: REPRO_OK
- id: verdict
  ac: AC4
  cwd: repos/tart
  cmd: |-
    # Absent arm GREEN at rehearsal (the verdict file is a lane
    # deliverable in the SPACE build dir, not the repo). Deliverable
    # arm: the no-change verdict carries the required evidence.
    f="../build/I98-orphan-result-persistence-core/scratch/fast-llm-verdict.md"
    if [ ! -f "$f" ]; then echo "VERDICT_OK arm=absent"; exit 0; fi
    grep -q "0603650172d00272" "$f" || { echo "FAIL verdict: codec sha evidence absent"; exit 1; }
    grep -q "transform-messages" "$f" || { echo "FAIL verdict: pi parity citation absent"; exit 1; }
    grep -q "806-809\|never-rejects\|Never rejects" "$f" || { echo "FAIL verdict: never-rejects law citation absent"; exit 1; }
    grep -qi "no.change\|no change" "$f" || { echo "FAIL verdict: the no-change ruling absent"; exit 1; }
    echo "VERDICT_OK arm=delivered"
  expect:
    exit_code: 0
    stdout_match: VERDICT_OK
- id: scope
  ac: AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (the base-sitting branch carries only the
    # tolerated owner residue: Gemfile.lock + t90* gate scratch).
    # Lane branch: every porcelain path inside the frozen touch set
    # (the Gemfile.lock exemption is OFF lane branches; the only
    # legitimate movement there is the I85/I86 bundler heal class,
    # itemized in the report). The lane glob is SUFFIX-TOLERANT (the
    # I96 verdict lesson). case/esac as a STATEMENT only — never
    # inside $( ).
    branch=$(git rev-parse --abbrev-ref HEAD)
    case "$branch" in
      lane/*orphan-result-persistence*)
        allow='^(lib/tart/agent/chat\.rb|test/tool_result_persistence_test\.rb)$' ;;
      *)
        allow='^(lib/tart/agent/chat\.rb|test/tool_result_persistence_test\.rb|Gemfile\.lock)$' ;;
    esac
    bad=$(git status --porcelain | sed 's/^...//' | grep -vE "$allow" | grep -vE '^t[0-9]' || true)
    if [ -n "$bad" ]; then echo "FAIL scope: out-of-touch-set paths (branch $branch):"; echo "$bad"; exit 1; fi
    echo "SCOPE_OK branch=$branch"
  expect:
    exit_code: 0
    stdout_match: SCOPE_OK
- id: stays-intact
  ac: AC5, AC6
  cwd: repos/tart
  cmd: |-
    # GREEN at rehearsal (tree == base; Gemfile.lock discipline lives
    # in the scope gate, not here). The regression freeze at the lane
    # tree: the Grounds sha table byte-exact; the production diff
    # confined to lib/tart/agent/chat.rb; tracked test files
    # zero-diff vs base.
    base=1e472e9ee61d9f2b5c5c7ef39e84bae299e87752
    for pair in "lib/tart/tools/safe_execute.rb 433cd797c4cc91af5e3d2027870cf81c7587a13a4271697f16d16e4e55b839ec" "lib/tart/schemas/tools.rb 9102b439887a4271bbad96e46fc5173d8af085541ae46a6b4ce88169c314ad47" "lib/tart/tools/registry.rb 68e8f4fcd1f593f81cd560f90a93aa937fc20dd5c49684a67f94c17a84a191f8" "lib/tart/agent/loop.rb 54bb06cdcbf6e1a101663529a3879e34640d677e0f9d7cbf6ca30d94df9cecec" "lib/tart/agent/session.rb bb2c4b71a097d8bf4d29a80395f9e3787e019044a77fd46d254cb8f6b781b1e0" "lib/tart/agent/message.rb fcd96933ea3eb1fd35fe1c94d0d3feb6977437703875a7c6789812cddf71b1ed" "lib/tart/session_sink.rb c01db66edfa83f43f721f9da0940f1d4d5a85bb5f9faf044b40712e028bd4bd1" "lib/tart/render/chat.rb 92b442fd5683a5c489b62fae0bd952f7ec154531afb5da715e24e787faf690d9" "test/safe_execute_binding_test.rb 0db664506a462830ae95a7be8d06a173d98f9c8fcd8a32eb83aee7d8a0f27357" "test/schema_seam_test.rb 9b610fc06e4c36032e51b6241d79f4fa48e86eb402680e5d45b9d8b3575b9383"; do
      set -- $pair
      sha=$(shasum -a 256 "$1" | cut -d" " -f1)
      [ "$sha" = "$2" ] || { echo "FAIL stays-intact: $1 drifted ($sha)"; exit 1; }
    done
    extra=$(git diff --name-only "$base" -- lib bin | grep -v "^lib/tart/agent/chat.rb$" || true)
    [ -z "$extra" ] || { echo "FAIL stays-intact: production diff beyond chat.rb:"; echo "$extra"; exit 1; }
    git diff --quiet "$base" -- test || { echo "FAIL stays-intact: tracked test files drifted"; git diff --stat "$base" -- test; exit 1; }
    echo STAYS_INTACT_OK
  expect:
    exit_code: 0
    stdout_match: STAYS_INTACT_OK
```

### Open questions for the judge

1. **OQ 1 — the cancellation boundary.** Ratify that interrupt-family
   dangles (Async::Cancel unwind, the CancelledError checkpoint, the
   frozen I50 immediate-re-raise join) stay OUT of this iteration's
   census (S6), or rule the per-call abort-record arm in scope with
   the I50 interaction adjudicated (pi's "Operation aborted" records
   at agent-loop.ts:623/741/760 are the parity target).
2. **OQ 2 — the not-found eventing addition.** Ratify S3's addition
   (both events fire for the not-found arm — pi's order) as in-scope
   alongside the persistence fix, given its message bytes stay exact.
3. **OQ 3 — the continue-the-turn semantics.** Ratify that a belted
   tool failure lets the run CONTINUE to the next round (pi's
   never-rejects law; the model self-corrects in-turn) rather than
   ending the turn with an error assistant (today's I60 with-assistant
   arm) — the observable loop-level change of this iteration.
4. **OQ 4 — the vocabulary duplication.** Ratify the 3-line inline
   re-implementation of the I94 error format in chat.rb (the frozen
   safe_execute.rb cannot grow a shared helper).
5. **OQ 5 — the fast-llm no-change verdict.** Ratify AC4's no-change
   arm (evidence-recorded) and the owner-routed posture for the
   0.5.0-pin vs 0.7.0-ran skew (no bump required by this fix).

## Builder Prompt

### core

## The task in one paragraph

Kill the error-swallowing chain documented in the jetpks/tart#21 owner
comment (2026-11-15): in tart today, a tool call that fails in the
executor layer — a hook raise, a raise escaping the gate/dispatch —
leaves NO persisted tool-result record (dangling tool_calls, nothing
user-visible in the TUI), and fast-completions' request-build codec
then papers over the orphan with a synthetic `{"No result provided"}`
tool result, dropping the real error. Make every tool-execution
outcome land as a persisted tool-result record carrying the true
failure — the executor-level sibling of the I96/#19 SafeExecute
rescue — by belting `Chat#execute_tool_call` to pi's never-rejects law.
The fast-llm side is MEASURED parity-correct (no change; verdict
evidence is a deliverable).

## Where you work

- Repo **tart**, lane branch provisioned from base `1e472e9` (the I97
  `schema-seam-parity` integrated tip — ENTRY 1's derivation outputs
  and SafeExecute pinned bytes exist only there and stay byte-exact).
- `repos/fast-llm` is READ-ONLY (v0.8.0 @ `ff11267`): inspect, never
  edit, never commit.
- Scratch + report: `build/I98-orphan-result-persistence-core/scratch/`
  and `build/I98-orphan-result-persistence-core/report.md` (the space
  build dir, NOT inside either repo).
- Builders never commit, never stage, never push. The owner lands.

## Read first (grounds, in order)

1. The #21 owner comment (2026-11-15) — the mechanism, transcribed in
   the Grounds.
2. `lib/tart/agent/chat.rb` — `step` (:200-247), `run_tool_batch`
   (:249-255, the FROZEN I50 join), `execute_tool_call` (:257-271),
   `append_tool_result`, `error_tool_result`, `result_content`.
3. `lib/tart/tools/registry.rb` — `ToolGate#call` (:146-189): which
   gate outcomes RETURN results (validation failure, handler
   StandardError, block arm) vs re-raise (CancelledError).
4. `lib/tart/tools/safe_execute.rb` — the I96/I97 seam (byte-frozen)
   and the `safe_execute` block's error idiom (:172-182) your belt's
   vocabulary copies.
5. `lib/tart/agent/loop.rb` — `install_chat_callbacks` (:965-987: the
   hooks ARE the event emitters), `handle_item` (:989-1022),
   `step_on_reactor`/`record_terminal_error`/`synthesize_failure_
   message` (:725-805, the I60 arms — they stay, for stream failures).
6. pi oracle: `repos/pi/packages/agent/src/agent-loop.ts` — :806-809
   never-rejects, :718-723 not-found, :770-775 prepare catch, :845-851
   execute catch, :898-901 afterToolCall catch, :470-501 truncated;
   `repos/pi/packages/ai/src/api/transform-messages.ts:143-201` — the
   synthetic pass (upstream pi behavior; fast-llm's is the port).
7. `notes/spec-digest-20261115T050417Z-schema-seam-parity.md` and
   `notes/spec-digest-20261114T224904Z-tool-arg-crash.md` — the I97/I96
   facts, gate idioms, pinned bytes.
8. `test/safe_execute_binding_test.rb` pin 7 — the loop-harness idiom
   your pins reuse (MockLLMServer + TestChat + Core::Loop +
   ScriptedSession); `test/support/mock_llm_server.rb`
   (`captured_requests`, `script`, the `BoomTool < Fast::
   Completions::Tool` shape from the Grounds probes).

## The measured defect (RED at base — re-run it yourself)

The Grounds transcribe two probes (at `/tmp/t98-probe.rb`,
`/tmp/t98-probe2.rb` — copy them into your scratch, they are NOT in
the repo): a raising tool call → 0 persisted tool messages, 0
`:tool_execution_end` events, the run dies on `last_error`, and the
NEXT request's wire tool message is the codec synthetic `"No result
provided"`; a not-found call → record persisted but 0/0 events.
The `repro` gate runs this end-to-end in both arms — study its
expected output before you design.

## The laws (frozen — S1 through S6 of the Specification)

- **S1** every StandardError raised between the executor's entry and
  the `Message.tool` return (before_tool_call hooks, the
  `tool.call(**tool_call.arguments, tool_call:)` dispatch incl. a
  TypeError from a malformed arguments object, after_tool_result
  hooks) becomes the call's RESULT — the child RETURNS a
  `Message.tool`, the join completes, `step` appends via
  `append_tool_result`, the run CONTINUES to the next round (pi
  agent-loop.ts:806-809). `Fast::Completions::Cancellation.check`
  stays FIRST and untouched.
- **S2** the belted record's content: `JSON.generate({error: text})`,
  `text` = the I94 idiom `"#{e.class}: #{e.message} (at #{site})"`
  with the site clause omitted when `e.backtrace` is nil
  (safe_execute.rb:175-182 — copy the format inline; the file is
  byte-frozen).
- **S3** every dispatched call fires BOTH `@before_tool_call_hooks`
  and `@after_tool_result_hooks` — including the not-found arm
  (duration 0.0), whose message bytes stay EXACTLY
  `JSON.generate({error: "Tool not found: #{tool_call.name}"})`.
  pi order: start BEFORE prepare (agent-loop.ts:541-548).
- **S4** the green path is byte-indistinguishable from base: result
  content, duration, hook order, message shape all unchanged.
- **S5** byte-frozen neighbors (the Grounds sha table):
  safe_execute.rb, schemas/tools.rb, registry.rb, loop.rb, session.rb,
  message.rb, session_sink.rb, render/chat.rb, both frozen test
  files. Production diff confined to `lib/tart/agent/chat.rb`. Wire
  schemas untouched (digest invariant `d4cc39c6…7b30`).
- **S6** cancellation is NOT caught: `Fast::Completions::
  CancelledError` and `Async::Cancel` keep today's propagate-and-tear-
  down semantics; Exception-level raises stay un-belted. If your
  implementation wraps a region where the gem can raise
  CancelledError, the explicit re-raise arm comes FIRST
  (safe_execute.rb:172-174 idiom).

## Deliverables

1. `lib/tart/agent/chat.rb` — the belt (S1-S6).
2. `test/tool_result_persistence_test.rb` — NEW, self-contained,
   EXACTLY 4 pins (see the Specification's census: raise-persists,
   hook-raise-persists, not-found-events, mixed-batch), terse minitest
   on public interfaces, no sleeps, no network, no skips. Suite
   literal by construction: 1589 + 4 = 1593.
3. `build/I98-orphan-result-persistence-core/scratch/
   fast-llm-verdict.md` — the no-change verdict with the evidence
   (re-measure the codec shas at the lane tree; the Grounds' facts are
   the floor, not a ceiling).
4. `build/I98-orphan-result-persistence-core/report.md` — the
   itemized diff, gate evidence (verbatim sentinel lines), PHASE 0
   declarations.

## Constraints

- House style: idiomatic Ruby, frozen_string_literal, terse minitest,
  no new dependencies.
- No refactors, no comment rewrites, no cleanup beyond the belt.
- The I50 join contract (re-raise immediately) and the I60 arms are
  FROZEN — if your design needs them moved, STOP and declare the
  disagreement (PHASE 0) instead.
- If any frozen pin (i96pins, schema_seam, the suite's existing
  literals) cannot stay green, the design is wrong, not the pin.

## PHASE 0 (declare before you build)

Itemize-and-defend every deviation from S1-S6, every pin-count drift,
every frozen-byte movement, every judgment call the spec leaves open.
Zero surprises at review.

## Builder Report

### core

# Builder report — I98 orphan-result-persistence, lane `core` (repo tart)

Builder: architect-builder subagent. Worktree:
`build/I98-orphan-result-persistence-core/wt`, branch
`lane/I98-orphan-result-persistence-core`, HEAD = base =
`1e472e9ee61d9f2b5c5c7ef39e84bae299e87752` (the I97 integrated tip —
verified `git rev-parse HEAD` at session start). NOTHING committed,
staged, or pushed; repos/fast-llm untouched (zero diffs, zero git writes).

## PHASE 0 declarations (itemize-and-defend — zero deviations from S1-S6, zero pin drift, zero frozen-byte movement)

1. **Hook payload on failure arms = symbol-keyed `{error: text}` Hash**
   (not string-keyed). Defense: matches the sibling producer shape
   (`safe_execute.rb:181` returns `{error: message}`), the frozen
   end-event golden (`flow_test.rb:231` —
   `'{error: "Could not edit file: …"}'.inspect`), and the render family's
   error detection, which reads `result[:error]` (`panel.rb:83`,
   `tool_block.rb:21`, `edit_block.rb:83`, `file_blocks.rb:38,58`) — a
   string-keyed payload would render as a SUCCESS-styled block with empty
   text. Consequence, declared: the session sink's `error_result?` reads
   `result["error"]` (session_sink.rb:288) and lands `isError: false` on
   these arms — identical to every live in-tool failure today (producers
   are symbol-keyed; the sink rule's string-key shape never fires live).
   Fixing that pre-existing seam needs a session_sink.rb edit (byte-frozen,
   out of the touch set); S3's "record with isError lands via the same
   event" holds (the key is present, today's family value).
2. **Belt durations**: not-found = `0.0` exactly (S3-pinned); other belted
   arms = elapsed CLOCK_MONOTONIC seconds at rescue time (pi's
   execute-catch shape, agent-loop.ts:848-856 `durationMs: elapsed()`).
   pi's immediate outcomes carry no duration; S3 pins 0.0 for the
   not-found arm only.
3. **After-hook-raise arm (census row 11) does NOT re-fire the end
   hooks** — an `ended` local guards the belt's end-fire. Defense: the
   hooks ARE the end-event emitters (loop.rb:971-975); a raise from one
   means the emitter chain already ran. Re-firing would double-emit for
   hooks that succeeded (render falls back to append → duplicate block;
   sink writes a duplicate record) and re-raise through the raiser (an
   exception raised inside a rescue body escapes the belt entirely — the
   ruby-rescue-body-semantics lesson). pi parity: the afterToolCall catch
   (:898-901) replaces the result without re-running the hook. S1's demand
   holds: the child still RETURNS the error `Message.tool` (record lands,
   join completes, no dangle).
4. **Emit-raise boundary**: a raise from the belt-arm's own end-hook
   delivery (inside the rescue body) escapes un-belted. Defense: pi-exact
   — pi's `await emitToolExecutionEnd(finalized, emit)` sits OUTSIDE every
   catch in executeToolCallsSequential (agent-loop.ts:617/:624); a broken
   emitter channel is un-beltable without swallowing. Declared beside S6's
   boundary; no reachable census row dangles on it (row 11's record still
   returns — only the end event can be missed when the emitter itself
   raises).
5. **Not-found arm + raising end hook**: the arm's message becomes the
   hook error (S1's row-11 law takes precedence on that compound corner);
   the not-found bytes-exact law (S3) governs the arm's own outcome
   (probe-2 shape, verified byte-exact).
6. **Belt vocabulary has NO ArgumentError special case** (unlike
   safe_execute.rb:181's `e.is_a?(ArgumentError) ? e.message : …`).
   Defense: S2's verbatim format string is
   `"#{e.class}: #{e.message} (at #{site})"` with the site clause omitted
   only on nil backtrace; in-tool binding ArgumentErrors never reach the
   belt (the I96/I97 seam converts them INSIDE the tool — i96pins stays
   7/75 green, byte-frozen).
7. **The `@tools.find` moved after the before-hooks** (pi start-before-
   prepare order, agent-loop.ts:541-548; S3 requires it so the not-found
   arm fires start). Green-path observables unchanged: find is pure, hook
   order/duration/result/message shape identical (S4) — pinned by the
   existing suite (chat_test, flow_test frozen byte-pins, golden parity).
8. **The green `Message.tool` construction sits inside the belted span**
   (S1's span ends at "the Message.tool return"). Struct construction is
   practically infallible; the belt covers it for law-completeness.
9. **The belt's rescue re-fires the end hooks ONLY when no after hook had
   run** (`ended == false`): dispatch/prepare-stage failures deliver the
   end event with the belted error result (repro gate: ENDEVENTS=1).
10. **Verdict-gate cwd**: the gate's `../build/…` target resolves to the
    space build dir only from a cwd whose parent IS the space root. From
    `repos/tart` it resolves to `repos/build/…` (nonexistent — the
    rehearsal only ever exercised that gate's ABSENT arm). Delivered-arm
    run recorded at `cwd = <space>/repos` (the path's only valid
    resolution); the absent-arm run at `repos/tart` reproduced the
    rehearsal shape. The gate inspects only the verdict file — tree-independent.
11. **Gemfile.lock heal (the standing I85/I86 owner-residue class)**: the
    first `bundle exec` in the worktree healed the lock
    (`tart (0.2.0)` → `tart (0.2.2)`, 2-line diff — the base gemspec
    version vs the stale lock; bundler rewrites it on EVERY `bundle exec`,
    re-verified). The lane branch scope gate exempts nothing → the lock
    was restored to base bytes (`git show HEAD:Gemfile.lock >`
    redirect — no git write command used) after the bundle-dependent
    gates ran, and the scope gate ran green on the restored tree. The
    worktree is left with ZERO Gemfile.lock movement; the heal re-appears
    on the owner's next `bundle exec` exactly as it does at the base
    checkout (tolerated residue, owner-routed).
12. **Suite literal by construction**: 1589 + exactly the 4 declared pins
    = 1593; new file standalone = 4 runs / 0F / 0E / 0S. Assertion counts
    float in the standing dynamic band (11276-11281 at base; 11317/11327
    observed at the lane tree = base band + the 32 new assertions ± the
    dynamic counters) — gates pin runs + F/E/S only, per the freeze.

## The deliverable diff (production: ONE file)

`lib/tart/agent/chat.rb` — `execute_tool_call` (base :257-273) restructured
into the never-rejects belt. 55 insertions, 11 deletions, one hunk;
NO other production file touched. Post lane sha256
`b251f05da5c18ff704eedbbb6f1eb74ce3c7b7f295865f62a92e99690b06cd09`.

Mechanics (verbatim from the diff):

- `Fast::Completions::Cancellation.check` stays FIRST and untouched (S6).
- `started_at` taken, then the `begin` block: before-hooks → find →
  dispatch `tool.call(**tool_call.arguments, tool_call: tool_call)` →
  duration → after-hooks → `Message.tool(...)` (green path lines carried
  verbatim; only the find moved above the hooks — declaration 7).
- Not-found arm inside the belt: fires after-hooks with
  `{error: "Tool not found: #{tool_call.name}"}` at `duration: 0.0`,
  returns `error_tool_result(...)` — message bytes stay EXACTLY
  `JSON.generate({error: "Tool not found: …"})` (S3).
- `rescue Fast::Completions::CancelledError → raise` FIRST (safe_execute
  idiom, S6).
- `rescue StandardError => e`: the I94 vocabulary inline —
  `site = e.backtrace&.first; message = "#{e.class}: #{e.message}#{" (at
  #{site})" if site}"` — end-hooks fire with `{error: message}` + elapsed
  duration when `ended == false` (declaration 9), then
  `error_tool_result(tool_call, message)` → persisted
  `JSON.generate({error: "Class: msg (at site)"})` bytes (S2).

`test/tool_result_persistence_test.rb` — NEW, 185 lines, EXACTLY 4 pins,
self-contained (nested BoomTool/EchoTool `< Fast::Completions::Tool` with
the probe-proven `parameters` DSL), I96 pin-7 loopback harness
(MockLLMServer + TestChat + Agent::Loop + Core::Loop/ScriptedSession), no
sleeps, no network, no skips. sha256
`0ea6ec5af4be5a0247650ab86e0168f7cedcd5c11bbf7e6c07c7f692a32ee6f8`.

1. raise-persists — probe-1 shape cured: roles `[:user, :assistant, :tool,
   :assistant]`, last_error nil, record content decodes
   `{"error" => "RuntimeError: the REAL failure: kaboom (at …)"}`, wire
   carries the REAL error, `"No result provided"` absent.
2. hook-raise-persists — a `before_tool_call` hook raise (registered after
   loop construction: the loop's own start emitter fires first) lands the
   record `RuntimeError: hook pre-flight detonation (at …)`; batch
   completes; second round replies.
3. not-found-events — probe-2 shape cured: start+end fire 1/1 (0/0 at
   base), end duration `0.0`, end result `{error: "Tool not found:
   missing_tool"}`, persisted bytes EXACT
   `{"error":"Tool not found: missing_tool"}`, wire identical.
4. mixed-batch — boom+echo in ONE round: records land in CALL order
   (`call_1`, `call_2`), the frozen join never dies, next request carries
   both real contents, no synthetic anywhere.

Scratch deliverables (space build dir):
- `scratch/fast-llm-verdict.md` (AC4 — below)
- `scratch/t98-probe.rb`, `scratch/t98-probe2.rb` (copies of the
  spec-time probes per the prompt)
- `scratch/t98-boundary-probe.rb`, `scratch/t98-typeerror-probe.rb`
  (this session's boundary probes)

## RED-at-base re-verification (this session, `git archive 1e472e9` → /tmp/t98-base, probes as dispatched)

Probe 1 (raising tool) at BASE:
```
RUN1 new_messages roles: [:user, :assistant]
RUN1 last_error: RuntimeError: the REAL failure: kaboom
RUN1 tool_execution_end fired: 0
RUN1 persisted tool messages: 0 (content: [])
RUN2 roles: [:user, :assistant]
RUN2 wire tool message: {"role" => "tool", "content" => "No result provided", "tool_call_id" => "call_1"}
VERDICT synthetic-on-wire: true
```

Probe 2 (not-found) at BASE:
```
roles: [:user, :assistant, :tool, :assistant]
persisted tool messages: ["{\"error\":\"Tool not found: missing_tool\"}"]
tool_execution_start fired: 0 / end: 0
wire tool: {"role" => "tool", "content" => "{\"error\":\"Tool not found: missing_tool\"}", "tool_call_id" => "call_9"}
```

Same probes at the LANE tree (cured):
```
RUN1 new_messages roles: [:user, :assistant, :tool, :assistant]
RUN1 last_error: NilClass:            # nil — &.class of nil
RUN1 tool_execution_end fired: 1
RUN1 persisted tool messages: 1 (content: ["{\"error\":\"RuntimeError: the REAL failure: kaboom (at /tmp/t98-probe.rb:21:in 'BoomTool#call')\"}"])
RUN2 roles: [:user, :assistant]
RUN2 wire tool message: {"role" => "tool", "content" => "{\"error\":\"RuntimeError: the REAL failure: kaboom (at /tmp/t98-probe.rb:21:in 'BoomTool#call')\"}", "tool_call_id" => "call_1"}
VERDICT synthetic-on-wire: false
```
```
persisted tool messages: ["{\"error\":\"Tool not found: missing_tool\"}"]
tool_execution_start fired: 1 / end: 1
wire tool: {"role" => "tool", "content" => "{\"error\":\"Tool not found: missing_tool\"}", "tool_call_id" => "call_9"}
```

## Boundary probes (declared S6 / census covers)

S6 cancellation (tool body raises `Fast::Completions::CancelledError`) —
BASE vs LANE identical (semantics preserved; belt re-raises through the
first arm):
```
S6 roles: run raised            # (both trees)
S6 interrupted: true            # (both trees)
S6 persisted tool messages: 0   # (both trees — cancellation stays unrecorded)
S6 end events: 0                # (both trees)
```

Malformed-arguments probe: the gem coerces unparseable streaming
arguments to `{}` at the protocol seam (`protocol.rb:222-229
parse_streaming_json` rescues JSON::ParserError → `{}`), so a malformed
arguments STRING never reaches the `**` splat from the wire path; the
belt nevertheless wraps the whole dispatch expression, so any
StandardError-shaped escape there (TypeError included) belts into the
record (ruby -e verified: `def m(tool_call: nil, **kw)` accepts
string-keyed splats; `m(**"garbage")` raises `TypeError: no implicit
conversion of String into Hash` — a StandardError, belted).

## fast-llm verdict (AC4) — scratch/fast-llm-verdict.md

- `repos/fast-llm` @ `ff11267cc6da7459808d76372df58bdb96eb8fdf` =
  `project/pi-port`, v0.8.0, `git status --porcelain` = 0 lines. ZERO
  diffs, ZERO commits this iteration.
- codec.rb sha256 IDENTICAL at HEAD and at v0.5.0/v0.6.0/v0.7.0/v0.8.0
  (re-measured at the lane tree):
  `0603650172d00272691cbdcb3fd04be13c821bd956b6fba0a98ae692ac17a0bc`.
- `Message.tool_result(tool_call_id:, content:, tool_name: nil, is_error:
  false)` — types.rb:208, same signature at v0.5.0.
- openai wire tool message `{role, content, tool_call_id}` — `is_error`
  never rides the wire (codec.rb wire_tool_result).
- The orphan pass (`insert_orphan_synthetic_results`, codec.rb:83-130,
  `"No result provided"` mint at :96) is the cited port of pi
  transform-messages.ts:143-201 (verified in repos/pi); pi's own executor
  never produces orphans (agent-loop.ts:806-809 "Never rejects for tool
  failures … come back as `isError: true`").
- Skew note: tart pins 0.5.0 (Gemfile:11), the live session ran 0.7.0 —
  codec byte-identical across both; no bump required by this fix.

## Gate battery (all 9, frozen bodies extracted from the arch file's ```gates fence, `sh -n` clean, run at the lane worktree unless noted)

```
SUITE_OK                        # suite: 1593 runs, 11317 assertions, 0 failures, 0 errors, 5 skips
PINS_OK arm=delivered           # pins: 4 runs, 32 assertions, 0 failures, 0 errors, 0 skips
I96PINS_OK                      # i96pins: 7 runs, 75 assertions, 0 failures, 0 errors, 0 skips
SEAM_OK                         # seam: 9 runs, 72 assertions, 0 failures, 0 errors, 0 skips
WIRE_IMMUTABLE_OK               # digest: DIGEST=d4cc39c63f9363f07985550861d40f67f4711d9de8021afb1e69bee4f0407b30
REPRO_OK arm=delivered          # repro: PERSISTED=1 ROLES=[:user, :assistant, :tool, :assistant] LASTERR= ENDEVENTS=1 SYNTHETIC=false REAL=true
VERDICT_OK arm=delivered        # verdict (cwd=<space>/repos — see declaration 10); absent-arm at repos/tart: VERDICT_OK arm=absent
SCOPE_OK branch=lane/I98-orphan-result-persistence-core
STAYS_INTACT_OK                 # stays-intact: all 10 frozen shas byte-exact; diff confined to chat.rb; tracked tests zero-diff
```

Gate notes:
- Full suite also run directly pre-gates: `1593 runs, 11327 assertions,
  0 failures, 0 errors, 5 skips` (assertion float inside the declared band).
- FINAL re-run after the last bundle-executing probe (the S6/TypeError
  probes re-healed the lock post-restore): lock restored to base bytes,
  then scope / stays-intact / verdict re-run at the FINAL tree — all
  green (`SCOPE_OK branch=lane/I98-orphan-result-persistence-core`,
  `STAYS_INTACT_OK`, `VERDICT_OK arm=delivered`); final porcelain =
  exactly ` M lib/tart/agent/chat.rb` +
  `?? test/tool_result_persistence_test.rb`; `git log 1e472e9..HEAD` =
  0 commits; `git diff --cached` empty.
- repro gate at the lane tree ran the DELIVERED arm; the ABSENT arm shape
  (PERSISTED=0 / SYNTHETIC=true) re-verified independently at
  /tmp/t98-base via the probes above.
- scope gate ran after the Gemfile.lock restore (declaration 11); final
  porcelain = exactly ` M lib/tart/agent/chat.rb` +
  `?? test/tool_result_persistence_test.rb`.
- stays-intact: the 10-entry Grounds sha table byte-exact at the lane
  tree; `git diff --name-only 1e472e9 -- lib bin` = `lib/tart/agent/chat.rb`
  only; `git diff --quiet 1e472e9 -- test` clean (the new test file is
  untracked).

## Residual risks / owner notes

1. After-hook raises (row 11) return the record but can leave the end
   event unfired when the raising hook IS the emitter (declaration 3/4) —
   pi-parity boundary; the TUI pending block then finalizes at the next
   reset/run end, not in place.
2. The session sink's `isError` stays `false` for belt/not-found arms
   (symbol-keyed producers, frozen sink rule) — pre-existing live-shape,
   unchanged by this lane; a sink-side fix is owner-routed.
3. Gemfile.lock re-heals on the owner's first `bundle exec` at the landed
   branch (2-line tart-version heal — the standing residue class).
4. The interrupt family (cancellation dangles, I50 join, per-call abort
   records) stays OUT per S6/OQ 1 — untouched, follow-up candidate.

STATUS: COMPLETE

## Verdict

- **Disagreement rulings** — all 12 PHASE 0 declarations reviewed against
  the frozen S1-S6 and the pi oracle (citations spot-checked at
  repos/pi agent-loop.ts). Rulings:

  1. Symbol-keyed `{error:}` end-hook payload (sink `isError` stays
     false on belt arms) — **ACCEPT**: identical to every live in-tool
     failure today (safe_execute.rb:181 returns symbol-keyed; the
     sink's string-key rule at session_sink.rb:288 never fires live —
     pre-existing seam, byte-frozen out-of-touch-set); a string-keyed
     payload would render as a SUCCESS block through the frozen
     `result[:error]` reads (panel.rb:83, tool_block.rb:21) — the
     render-correct shape; residual #2 stays owner-routed. BRIEF §8
     (measured parity) supports: pi's isError-on-event rides an event
     schema tart's sink derives differently; the family value is kept.
  2. Belt durations elapsed-at-rescue, not-found pinned `0.0` —
     **ACCEPT**: pi :845-856 carries `durationMs: elapsed()` in the
     catch; S3 pins 0.0 for the not-found arm only (as frozen).
  3. `ended` guard (after-hook raise does not re-fire end hooks) —
     **ACCEPT**: re-firing double-emits for succeeded hooks and a raise
     inside a rescue body escapes the belt (Ruby semantics — a real
     dangle would be CREATED); pi :898-901 replaces the result without
     re-running the hook. S1's record-still-returns law holds.
  4. Emit-raise boundary un-belted — **ACCEPT**: pi's
     emitToolExecutionEnd sits outside every catch (:617/:624); a
     broken emitter channel is un-beltable without swallowing; no
     reachable census row dangles (row 11's record still returns).
  5. Not-found + raising end hook: row-11 law precedence — **ACCEPT**:
     unspecified compound corner; the record lands either way and the
     arm's own outcome stays byte-pinned (pin 3).
  6. No ArgumentError special case in the belt vocabulary — **ACCEPT**:
     S2's quoted format string excludes it; in-tool binding
     ArgumentErrors convert inside the tool (I96/I97 seam — i96pins
     7/75 green cold confirms they never reach the belt).
  7. `@tools.find` moved after the before-hooks — **ACCEPT**: S3/pi
     :541-548 (start before prepare) REQUIRES it for the not-found
     start event; find is pure and the green path's observables are
     pinned unchanged by the frozen suite (chat_test/flow_test green
     in the 1593).
  8. Green `Message.tool` inside the belted span — **ACCEPT**: S1's
     span is "entry → Message.tool return"; construction practically
     infallible; no observable change.
  9. End hooks re-fire only when `ended == false` — **ACCEPT**: the
     S3 delivery mechanism itself (repro ENDEVENTS=1 pins it).
  10. Verdict-gate cwd quirk — **ACCEPT**: the frozen gate's
      `../build/…` relative target resolves only from a parent-of-build
      cwd; the gate inspects only the verdict file — judge re-ran the
      delivered arm at `<space>/repos`: VERDICT_OK arm=delivered.
      Frozen-gate defect (absent arm fires in the worktree), evidence
      unaffected; recorded for the gate-idiom digest, no lane impact.
  11. Gemfile.lock heal restored to base bytes — **ACCEPT**: the
      standing I85/I86 residue class (2-line tart 0.2.0→0.2.2, base
      gemspec vs stale lock, re-fires on every bundle exec); judge
      reproduced the exact sequence (battery → heal → restore →
      SCOPE_OK); zero lock movement left in the worktree.
  12. Suite literal by construction, assertion float in band —
      **ACCEPT**: the freeze pins runs + F/E/S only; 1593/0F/0E/5S
      observed cold (11317/11327 assertions — inside the standing
      dynamic band).

- **Acceptance Criteria integrity** — frozen sections unchanged since
  freeze: `architect verify` 4/4 PASS; the one post-freeze arch-file
  change (commit 3872c8e1, re-frozen `--force`) is verified APPEND-ONLY
  against the original freeze region (+17 lines: the `lanes` fence;
  the only removed lines are the Builder-Prompt placeholder HTML
  comment — a post-freeze-appendable section); lane committed nothing
  (`git log 1e472e9..` empty, nothing staged). Gate battery run COLD
  by the judge at the lane worktree: suite/pins/i96pins/seam/digest/
  repro/verdict/stays-intact PASS; scope initially FAIL on the healed
  Gemfile.lock only (the declared I85/I86 class) → base bytes
  restored → SCOPE_OK re-verified green, stays-intact re-verified at
  the restored tree. RED-at-base independently re-run by the judge at
  the base checkout (1e472e9): PERSISTED=0, LASTERR=RuntimeError,
  ENDEVENTS=0, SYNTHETIC=true — the frozen RED evidence is genuine.
  fast-llm re-measured by the judge: clean tree, codec.rb sha256
  identical at v0.5.0/v0.6.0/v0.7.0/v0.8.0 + working tree
  (`06036501…7a0bc`). S6 boundary re-run by the judge at the lane
  tree: CancelledError → run raised / interrupted / 0 records / 0 end
  events — identical to base, the belt does not swallow cancellation.

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
| AC1 | repro gate cold: PERSISTED=1, ROLES=[:user,:assistant,:tool,:assistant], join survives; pins 1/2/4 green incl. mixed-batch call order; hook-raise pinned; splat-TypeError belt by construction (dispatch inside the begin); RED-at-base re-confirmed by judge | §8 | PASS |
| AC2 | pin 1: record decodes {"error"=>"RuntimeError: the REAL failure: kaboom (at …)"}; repro cold: SYNTHETIC=false, REAL=true; S2's quoted format implemented verbatim incl. nil-backtrace site omission | §8 | PASS |
| AC3 | pin 3: start 1 / end 1 (0/0 at base), duration 0.0, bytes `{"error":"Tool not found: missing_tool"}` EXACT, wire identical; end record lands through the event with today's family value (PHASE 0 #1 ACCEPTED — sink seam owner-routed, no render/sink edits per the AC's own constraint) | §8 | PASS |
| AC4 | fast-llm-verdict.md complete (codec identity, transform-messages.ts:143-201, never-rejects :806-809, tool_result signature, is_error-never-on-wire, skew note); judge re-measured: zero diffs/commits at ff11267 | §8 | PASS |
| AC5 | stays-intact cold: 10/10 frozen shas byte-exact, production diff confined to chat.rb, tracked tests zero-diff, digest d4cc39c6…7b30 green, green path carried verbatim (frozen chat/flow/golden suites green in the 1593) | §8 | PASS |
| AC6 | suite 1593 runs / 0F / 0E / 5S cold (1589+4); pins standalone 4/0F/0E/0S; i96pins 7/75; seam 9 — all green | §8 | PASS |

- **Open questions ratified** — OQ 1 RATIFIED (cancellation stays out:
  pi's per-call abort records ride a cooperative signal architecture
  tart lacks; Async::Cancel < Exception escapes every StandardError
  belt by design — the D10/I50 ladder owns it; the S6 boundary was
  re-verified preserved, and full parity needs an owner ruling on the
  frozen I50 join interaction — follow-up candidate, not half-fixed
  here). OQ 2 RATIFIED (not-found eventing is pi's own order
  :541-548/:568-573/:718-723 and fixes the TUI-invisible arm; bytes
  exact). OQ 3 RATIFIED (continue-the-turn IS the never-rejects law
  :806-809 — the observable change #21 demands; the I60 arms stay for
  stream failures). OQ 4 RATIFIED (3-line inline vocabulary: the
  byte-frozen safe_execute.rb cannot grow a helper — declared cost).
  OQ 5 RATIFIED (no-change arm: judge-re-measured codec identity
  across the tag range, stable tool_result signature, is_error never
  on the openai wire; 0.5.0-pin/0.7.0-ran skew is a no-op for this
  fix; owner-routed posture correct).

- **Iteration** — **CONTINUE** — the diff is a faithful, fully-gated
  implementation of the frozen S1-S6 against the #21 defect chain:
  every reachable executor-layer StandardError now lands a persisted
  `{"error": "Class: msg (at site)"}` record through the existing
  append/event machinery, both events fire for every dispatched call
  (not-found included, bytes exact), the run continues in-turn, the
  synthetic is demoted back to a last-resort net, and every frozen
  surface (I96/I97 pins, I50 join, I60 arms, wire digest, green path)
  is byte-untouched — verified cold by the judge, not trusted from
  the report. Residuals are declared, pre-existing, and owner-routed
  (sink isError seam, after-hook-emit corner, Gemfile.lock heal
  class, cancellation family). Closes jetpks/tart#22 ENTRY 2.
