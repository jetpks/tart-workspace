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
`architect rehearse orphan-result-persistence` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze orphan-result-persistence` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse orphan-result-persistence` — before the freeze, while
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
subsection per lane. A copy is written to build/I98-orphan-result-persistence-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section orphan-result-persistence prompt --append --lane <lane> --from build/I98-orphan-result-persistence-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I98-orphan-result-persistence-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence orphan-result-persistence --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section orphan-result-persistence verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify orphan-result-persistence`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
