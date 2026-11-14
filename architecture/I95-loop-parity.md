# I95: loop-parity

> One self-contained iteration of the Architect Loop. Grown section by section, one
> commit per section. The builder NEVER edits this file — the architect writes
> every section, and transcribes the Builder Report verbatim from the builder's
> scratch report in build/. Frozen sections (Grounds, Specification, Acceptance Criteria)
> are read-only after the freeze commit; only Builder Prompt, Builder Report, and
> Verdict are appended afterward.

## Grounds

# I95 grounds — loop-parity (lanes: `driver-mode` repo tart, `looplog-records` repo space-architect)

## Why (owner directive, cited not restated)

Operator plan `notes/plan-20261114T052738Z-tart-loop-parity.md` — ENTRY 1 of 1, this
iteration, TWO lanes in TWO DISJOINT REPOS. The defect (plan standing context, evidence
2026-11-13): architect loops driven FROM tart do not work like pi-driven ones — the KB
space's tart driver session reached for `architect dispatch` 31 times (the old detached
CLI flow) and improvised poll-probe subagents ("Sleep 900 seconds FIRST, then probe")
because it had NO wake source: zero `subagent-notify` completions in the whole session
(the #14 wake ferry was dead then; fixed in tart `0800b2e`/0.2.1, verified by I94).
Reference session
`~/.tart/sessions/--Users-eric-architect-spaces-20261110-knowledge-builder--/2026-11-14T02-12-02-238Z_*.jsonl`.

The owner's five locked rulings (plan + owner memory `tart-loop-parity`, 2026-11-14):

1. Driver mode is NATIVE in tart core on the I47 Hooks seam (the Memory/Herdr boot
   pattern, BRIEF §6) — no extension-package host, no TS.
2. `architect dispatch` CLI flow STAYS as fallback — untouched, not deprecated.
3. Role agents live in `<space>/.tart/agents/` ONLY (the I49 project tier already
   discovers exactly this). NO `.pi/agents` reads — "I don't like pretending that tart
   is pi."
4. `architect looplog` reading tart run records is MANDATORY first-class scope (lane
   B). Cost accounting is OUT of scope (loop_cost.rb untouched).
5. Live-fire acceptance is the KB loop itself as guinea pig — POST-landing, owner-paced
   (release + `architect install` first); NOT this iteration's AC. This iteration
   proves the mechanics with a TOY live fire in scratch.

BRIEF §6 (amended 2026-10-13): "build features in natively over a minimal internal
seam" — the enumerated built-ins (subagents, memory, herdr reporter) grow by this
module. The seam's two owner-feature carriers are exactly what this module uses:
`register_tool`/`register_command` + `tool_call` block semantics (the builder guard is
the pi-cited example of a permission gate) + nextTurn injection. Citing, not amending,
BRIEF.md this iteration; the list-grows fact is logged HERE (Grounds OQ 2 asks the
judge/owner whether a BRIEF §6 word-edit is wanted).

## The reference implementation (read in full this session, 722 lines)

`~/.pi/agent/git/github.com/jetpks/pi-extensions/architect-loop.ts` — the porting
source. Its surfaces, each grounded to its tart seam below:

- **Config resolution** (`parseArchitectYaml` :162-222, `resolveConfig` :225-265):
  layered — global `~/.config/space-architect/architect.yaml` (env
  `SPACE_ARCHITECT_GLOBAL_CONFIG` overrides) as base, space-local (a space root = dir
  with BOTH `space.yaml` and `architect.yaml`, walked up from cwd) overrides per role
  key. `version: 1`; roles map `{model, thinking?}`; unknown role keys tolerated,
  collected, informed ONCE per surface invocation; every AGENT role (spec, builder,
  judge, narrator) must be routed or the parse fails LOUD naming file + key + expected
  vs got. `splitModelSpec` (:77-86): a `:level` suffix counts only when it names one
  of `["off","minimal","low","medium","high","xhigh","max"]` — tart's identical ladder
  is `Tart::Settings::THINKING_LEVELS` (settings.rb:80) and `Tart::Subagents::LEVELS`
  aliases it. `composeModelSpec` (:89-93): suffix beats the `thinking` key.
- **Spawn-contract validation** (`validateModelRef` :268-289): loud check that each
  role's `provider/model-id` resolves in the session's model registry; failure names
  the role, the raw ref, the parsed provider/id, and lists every valid choice.
- **Role agents** (`renderAgentFile` :352-363, `writeAgentFiles` :378-399): one file
  per role under `<spaceRoot>/.pi/agents/architect-<role>.md` — YAML frontmatter
  (name, description, tools, model, thinking?, `systemPromptMode: replace`,
  `inheritProjectContext: true`) over the playbook body; write-if-changed; self-cleans
  retired `architect-coordinator.md`. ROLE_TOOLS (:66-72): spec/judge
  `read, grep, find, ls, bash, edit, write`; builder adds pi web tools; narrator
  `read, grep, find, ls, write` (no bash, no edits). For tart the BUILDER web set
  re-expresses to tart's universe (`web_search`, `web_fetch` — both in
  `Schemas::Subagents::ProfileFields::TOOLS_UNIVERSE`, schemas/subagents.rb:37); every
  other ROLE_TOOLS name already exists in that universe.
- **Two surfaces, one code path** (`/loop` :599-609, `architect_loop` tool :578-597,
  `installDriverMode` :541-552): both resolve config, pre-flight regenerate agent
  files + validate models, install driver mode (module state = the composed playbook,
  reset at session_start — "driver mode is never inherited"). The tool's result text
  IS the playbook. Params `from|plan` exactly-one; error results carry the reason.
- **The driver playbook** (`driverPlaybook` :479-539) — the element list this port
  must carry is frozen in the Specification (A-Law 6); harness-agnostic prose carried,
  mechanisms re-expressed in tart terms (spawns via the `subagent` tool, replies via
  its `reply` action, pings via bash `architect ping`).
- **`architect_compact`** (:652-681): no params; while driving, compacts with the
  playbook as `customInstructions`; outside driver mode, a plain compaction. Result
  texts byte-carried. The never-compact laws ride the tool description + playbook.
- **The builder guard** (`builder-guard.ts` `guardDenial` + the `tool_call` handler
  :583-591): denies git-write verbs in bash commands when the session cwd is a lane
  worktree (`<space>/build/<id>-<lane>/wt` — `isLaneWorktree` :554-558). GIT_WRITE_VERBS
  = commit, push, pull, reset, merge, rebase, checkout, switch, branch, tag,
  cherry-pick, revert, stash, worktree, clean, restore, rm, mv, am, apply; global
  value-flags `-C`, `-c` skipped when locating the subcommand; segments split at
  newline/`||`/`&&`/`;`/`|`; the first truthy block wins (the I47 tool_call channel's
  exact semantics).
- **session_start** (:573-582): captures ctx.cwd, resets driver state, regenerates
  agent files (mid-session architect.yaml edits land before the spawns); no config
  anywhere = quiet no-op.

pi's compaction carry (the mechanism `architect_compact` rides):
`packages/coding-agent/src/core/compaction/compaction.ts:719-720` — when custom
instructions are present, `basePrompt = basePrompt + "\n\nAdditional focus: " +
customInstructions`. tart's compaction has NO such seam today —
`Commands#dispatch_compact` records the reduction verbatim: "custom instructions are
unsupported by the port's compaction seam (recorded reduction)" (commands.rb:223-225).
This iteration removes that reduction.

## The tart seams lane A builds on (all read this session at `531f4f5`)

- **I47 Hooks seam** (`lib/tart/hooks.rb`): one instance per boot, threaded into every
  Agent::Loop construction. `register_tool` (Registry merges registered tools LAST,
  same-name overrides — pi's registry merge), `register_command` (builtins always win;
  `dispatch_registered` commands.rb:175-190 hands the handler the arg string),
  `on(channel)` plain channels, `on_tool_call` block semantics (first truthy `block`
  result wins, no isolation — `dispatch_tool_call` consulted by the Registry gate,
  registry.rb:92/:172; `tool_call_handlers?` false = unwrapped build, zero behavior
  change), `send_next_turn` (queue-only; drained after the next user message), the
  CustomMessage struct. I47's verdict law: these semantics are FROZEN — the module
  consumes them, never edits them.
- **Boot pattern** (`bin/tart` interactive boot): `Memory.register(hooks:, identity:)`
  at :442 (settings-gated, default OFF), `Herdr.register(hooks:)` at :443
  (unconditional), `SessionSink.register` at :448, `Subagents.register(hooks:, kernel:
  Subagents.wake_bridge(session), agent: -> { surface.agent }, cwd: workdir, env:,
  identity:)` at :458-461 (settings-gated, default ON since I70) — the register lines
  sit BEFORE `build_tools` (tools merge into the loadout). The wake rail at :576-583
  (the synthetic-Proc ferry) is BYTE-FROZEN: region sha256 at 531f4f5 =
  `69fc1a57f176ac57b9a75d17edb4731dcb53c2c3a0a22236b8171b6772fbf0d4` (measured this
  session; identical to the I94-frozen value — the rail survived the 0.2.1 release).
  `wake_bridge.rb` sha256 = `1f8c67a9c239c77a0f2849cb436bd7f5cab67a622f958b115846b145930768fc`.
- **I48/I78 Manager** (`lib/tart/subagents/manager.rb`): `spawn_run(agent:, task:,
  async:, model:, timeout_ms:, tool_timeout_ms:, …)`; run dir
  `~/.tart/subagents/<uuidv7>/{status.json, result.json, runner.stdout.log,
  runner.stderr.log, system-prompt.md, control/{steer-requests/, stop-requests/,
  steer-log.jsonl}, sessions/}`; status.json is atomic (temp+rename) and carries the
  run identity (id, agent, task, taskChars, mode, state, pid, cwd, asyncDir,
  sessionRoot, startedAt, lastUpdate, timeoutMs). The child is ONE path:
  `spawn_argv_and_env` builds `[ruby, bin/tart, "-p", task, "--tools", …,
  "--system-prompt-file", …, "--session-root", <run-dir>, "--steer-inbox", …]` (I81
  Law 3: the child's session lands at `<run-dir>/sessions/<cwd-slug>/<ts>_<uuid>.jsonl`).
  `Subagents.resolve_model(spec, catalog:, fallback:)` (subagents.rb:294-339) is the
  I78 validation seat: `catalog nil` = parse-only; an EMPTY registry never validates
  (a corrupt models.json must not turn a spawn into a raise); otherwise exact-match
  `Config#resolve` with the loud `Unknown subagent model '<spec>' …` raise.
- **I49 profiles** (`lib/tart/subagents/profiles.rb`): user tier `<agent root>/agents`
  + project tier `<cwd>/.tart/agents` (the LATER project write wins same-name — the
  owner's ruling-3 slot); pure functions over disk, NO caching (an edited profile
  takes effect on the next spawn); frontmatter contract
  `Schemas::Subagents::ProfileContract` (name/description/tools/model/thinking/context;
  `validate_keys = false` — pi-only fields like `systemPromptMode` are tolerated and
  ignored, system-prompt replace IS the port's only mode); tools default = the builtin
  seven; the body IS the system prompt. Discovery NEVER raises.
- **I48/I49 wake + intercom**: async completion → `subagent-notify` custom block +
  interactive wake through the tested `Subagents.wake_bridge(session)` seam (I94,
  verified live by the I94 W3/W4 pins). The child-side `contact_supervisor` tool +
  parent-side `SupervisorChannel`: the ask surfaces in the parent's NEXT request as
  user-role wire text with byte-pinned strings — reasonHeading
  `Subagent needs a supervisor decision.` + `Run: <runId>` + `Agent: <name>` + the
  message + the hint `Reply with: subagent({ action: "reply", reply_to: "<requestId>",
  message: "..." })` + the live-guidance tail; the driver replies via the `subagent`
  tool's reply action ON THE LEAF CHILD'S REQUEST ID (the loop-supervisor-mechanics
  memory: replying to a relay alone leaves the child blocked). In-tree round-trip
  reference: `test/subagents_intercom_test.rb:462-543`.
- **Compaction** (`lib/tart/compaction.rb`, `lib/tart/agent/loop.rb`): pure-function
  prompt assembly — `Compaction.summarization_prompt(messages, previous_summary:)`
  (compaction.rb:451-461) composes `<conversation>` + optional `<previous-summary>` +
  the initial/update prompt; `Agent::Loop#summarize` runs the one-shot call inline on
  the turn fiber (loop.rb:663-675); `Agent::Loop#compact` (loop.rb:391-393, the
  /compact seam) is reactor-fiber-only, "the port dispatches /compact only when
  idle"; the post-run compaction check after EVERY run lives at loop.rb:493-496
  (`run_threshold_compaction`). No customInstructions seam exists (the commands.rb
  recorded reduction above).
- **I73 child env** (`lib/tart/child_env.rb`): `ChildEnv.scrub(env)` — self-describing
  bundler scrub, applied at every env-composing child seam. The bash tool's BOTH arms
  pass an explicit scrubbed copy of the parent env (`session_env_for_spawn` /
  `ChildEnv.scrub(ENV.to_h)`, bash.rb:134/:202/:217) with `unsetenv_others` — a
  NON-bundler key like `SSH_AUTH_SOCK` rides through IFF tart's own process has it.
  The SUBAGENT child env is a CLOSED pick list (manager.rb `child_env`): PATH, HOME,
  TART_IDENTITY, API key/base, model keys, timeouts, SUBAGENTS_HOME,
  SUPERVISOR_CHANNEL, SUBAGENTS_AGENT, depth keys, sink keys — `SSH_AUTH_SOCK` is NOT
  in the list, by I48's frozen closed-env law (pinned by
  `test/subagents_test.rb`'s sanctioned-env list).

## The env audit's pre-grounding (folded into lane A; measured shape known)

The KB space's ARCHITECT.md carries a house `export SSH_AUTH_SOCK=… (else architect
commits hang)` line — implying a tart child once lacked it. Mechanism pre-analysis at
531f4f5: (a) bash-tool children receive `ChildEnv.scrub(ENV.to_h)` — an explicit
full-copy minus bundler keys, so SSH_AUTH_SOCK and the mise/rbenv PATH inherit IFF the
launching shell had them (I73's cure, verified live by I73's `bash-child-env-live`
gate from a REAL bundle-exec'd parent); (b) subagent children receive the CLOSED pick
list — no SSH_AUTH_SOCK BY CONSTRUCTION, regardless of launch. The audit's frozen
deliverable (A-Law 10) measures (a) live under 0.2.1 and records both facts; the cure
arm exists only if (a) measures broken. Loop need: role children work in LOCAL
worktrees (builders never push — the no-push constraint; git reads need no ssh), so
(b) is a recorded fact, not a defect, unless the owner rules otherwise later.

## Lane B grounding — the record laws, measured this session (2026-11-14)

**pi-side (the existing law, `lib/space_architect/looplog.rb`):** discovery reads TWO
roots — pi's default sessions dir for the space slug (`PI_SESSIONS_DIR` else
`~/.pi/agent/sessions`; slug = `-` + path with `/`→`-` + `--`) and the space's
`build/` tree (the retired headless `--session-dir build/loop/<launch>/` pattern),
both scanned at any depth for `*_transcript.jsonl` (pi-subagents' artifact
transcripts), `wt/` pruned. Rendering: runlog's display discipline (thinking dim,
assistant plain, tool calls one-lined from `argsPayload`, results one-lined with a
line count, ✓ done / ✗ failed with usage summed across the exchange, clip at
RUNLOG_LIMIT). `--list` inventories every transcript mtime-desc with active ●/stale ·
by the 900 s window; follow adopts only fresh-window transcripts and streams appended
bytes.

**The forensic oddity (plan Grounds, "ground FIRST") — RESOLVED NOT-BROKEN, measured
this session:** `architect looplog --list` in THIS space lists today's pi-driven I94
program completely — spec 19:23, builder ×2 19:57/19:59, judge 20:19, narrator 20:21
(all 2026-11-13 local), plus the in-flight I95 spec child (0 m old) and the stale Oct
entries. Measured with the INSTALLED gem 9.9.1 (`which architect` →
mise gem-space-architect/9.8.0 path, `architect --version` → 9.9.1) from BOTH the
space root and `repos/space-architect`, AND with the dev checkout
(`bundle exec exe/architect looplog --list`) — identical rows. The records exist at
`~/.pi/agent/sessions/--Users-eric-architect-spaces-20261009-pi-port--/subagent-artifacts/
<runid>_<agent>_transcript.jsonl` (41 entries; newest the in-flight I95 spec child).
Conclusion: pi-subagents writes looplog-visible artifact transcripts under the
SPAWNING session's dir; subagent-driven loops ARE tracked; the plan-time "absent"
observation does not reproduce and was most plausibly a follow-mode read (follow
adopts nothing outside the 900 s window) or a transient. Lane B therefore EXTENDS a
working record law — it does not inherit a broken one. The lane report records this
grounding with the exact commands and head rows (B-Law 6).

**tart-side record shapes (measured this session, real corpus on this machine):**
- Run records: `~/.tart/subagents/<run-id>/status.json` = the run identity (id, agent,
  task, taskChars, mode, state, pid, cwd, asyncDir, sessionRoot, startedAt epoch-ms,
  lastUpdate, timeoutMs) — 38 run dirs exist; the KB poll-probe run
  `01a1d885-…` (agent `worker`, state `running`, task "Timed builder check (cycle 3)…
  Sleep 900 seconds FIRST", cwd = the KB space) grounds the defect AND the shape.
- The child transcript: `<run-dir>/sessions/<cwd-slug>/<ts>_<uuid>.jsonl` — tart
  session format v3: line 1 `{"type":"session","version":3,"id","timestamp","cwd"}`;
  then `{"type":"message","id","parentId","timestamp","message":{role, content,
  …}}` entries — user content a String; assistant entries carry String content PLUS
  `tool_calls`, `thinking`, `thinking_signature`, usage keys (`input_tokens`,
  `output_tokens`, `cache_write_tokens`), `provider`, `model`, `finish_reason`;
  tool results are `role:"tool"` + `tool_call_id` + String content. Verified over the
  three largest real child transcripts (672K/636K/613K).
- The space's own tart sessions: `~/.tart/sessions/<space-slug>/*.jsonl` — the same
  record format, no agent identity in the file or filename (the driver/interactive
  seats; e.g. the KB reference driver session). `architect cost` already has a law
  for exactly this artifact kind: session files fold under the agent label
  `"(session)"` (`LoopCost::SESSION_AGENT`, loop_cost.rb:36-38) — lane B adopts the
  same label.
- Tart's own env keys for these roots (spawn-side law): the subagents home resolves
  as `<IDENTITY>_SUBAGENTS_HOME` else `~/.tart/subagents` (subagents.rb `home`);
  the sessions root is `~/.tart` + `/sessions/<slug>` (`Agent::Session.dir_path`,
  no env tier — tests inject). The GEM defines its OWN reader-side env overrides
  (B-Law 2) mirroring `PI_SESSIONS_DIR`'s reader-side role.

## Spec-time measurements (this session, 2026-11-14, at the checkouts)

- `repos/tart` @ `531f4f5983fad0df70c6f8a32611749d322ff7f0` = `origin/main` (branch
  `main`; the 0.2.1 release commit). Full suite at the exact gate command
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`:
  **1547 runs / 10593 assertions / 0F / 0E / 5S**, wall 3m38s, ec=0. Assertions
  drift across runs (the standing dynamic-counter band, I84/I87) — gates pin runs +
  F/E/S only. Local residue (the plan's standing note, the owner's to clean): a
  MODIFIED tracked `Gemfile.lock` (2+/2−) and untracked `t90*/` scratch dirs —
  tolerated by the gates' declarations; provision cuts clean worktrees from
  `origin/main`.
- `repos/space-architect` @ `2cd5979e45585a0ffd83ca5b0f090fa34f8f0cd9` =
  `origin/main` (branch `main`, tree clean). `bundle exec rake test`:
  **708 runs / 3591 assertions / 0F / 0E / 0S**, wall 1m45s, ec=0 (identical to the
  I93 verdict's frozen base — stable).
- Both checkouts re-read at freeze time (the I94 lesson: the checkout can move
  mid-spec; a base change is a supervisor decision).

## The frozen laws this module must not disturb (verdict citations)

I47 (seam semantics — register/emit/tool_call/nextTurn byte-laws), I48 (subagents
core: the wake contract, the closed child-env pick list, the on-disk lifecycle, the
KernelBridge landing rail bin/tart :576-583 — sha above), I49 (profiles two-tier
discovery + the intercom byte-pinned strings), I73 (the scrub), I78 (runner health;
the catalog validation seat + never-validate-empty), I90 (the interrupt belt), I94
(wake_bridge seam, edit metadata guard, surface warn). Do-not-change list per the
plan: I47 seam semantics; the I48 wake contract + KernelBridge rail; Poller; web
tools (PR #13); the I94 fixes; drain semantics; settled wire/session/screen digests —
an additive module gated default-off moves NO settled byte at base (the I74
precedent: an observing change, every settled wire/session/screen byte frozen; the
module's own gates cover its ON behavior).

## Deliberately excluded (plan rulings + spec decisions — do not build)

- The KB live fire (ruling 5 — post-landing, owner-paced: release, `architect
  install`, then the I04 resume). This iteration's live fire is the TOY in scratch.
- Any `architect dispatch` change (ruling 2 — untouched, still functional).
- Cost accounting / `architect cost` tart extension (ruling 4 — loop_cost.rb is
  READ-ONLY grounding; not in lane B's touch set).
- Any `.pi/agents` read or write anywhere in tart (ruling 3).
- Extension-package hosting, TS, jiti analogs (BRIEF §6 cap).
- A BRIEF.md §6 word-edit (logged decision here; OQ 2 for the judge).
- Default-ON for the new module (a follow-up owner call, the I70 subagents
  flip precedent; default-off keeps every settled digest trivially frozen at base).
- Flipping any loop gate command to the parallel test path (the standing I84
  exclusion).

## Open questions for the judge

1. **The compact scheduling deviation (A-Law 7).** pi's `ctx.compact` ABORTS the
   in-flight turn; the port schedules the compaction at the existing post-run
   compaction point (no abort — the tool result returns, the run ends, the
   compaction lands, the child wake resumes the idle session). Strictly safer
   (no-abort cannot strand a turn), observably different in that the driver's
   post-tool reasoning completes. Ratify as the sanctioned §5.1-style mechanism
   re-expression or rule it closer to pi.
2. **BRIEF §6 list growth** — cite-only this iteration (as frozen) or a BRIEF edit?
3. **Lane B's `(session)` arm breadth** (B-Law 3): tart sessions under the space slug
   list with the LoopCost `"(session)"` label — including historical interactive
   sessions ("hi" chats). Alternative: suppress non-task sessions (no reliable
   marker exists in the session format — mode is not recorded). Ratify the simple
   law or rule a filter.
4. **The env-audit cure arm** (A-Law 10): if the live measurement shows the bash-tool
   child NOT inheriting SSH_AUTH_SOCK/PATH from an interactively-launched tart, the
   cure lands IN-LANE at the child-env seam (touch set carries the conditional
   files). If clean (expected by mechanism analysis), one recorded paragraph closes
   it. Judge adjudicates the measurement's honesty either way.

## Specification

# I95 specification — loop-parity (repo tart lane `driver-mode`; repo space-architect lane `looplog-records`)

## Objective

Make architect loops driven FROM tart behave exactly like pi-driven ones. Lane A
ships a native driver-mode module in tart (the brain the KB driver never had):
`/loop` + `architect_loop` + `architect_compact` on the I47 seam (two surfaces, one
code path), role-agent writing to `<space>/.tart/agents/` (I49 project tier, tart
only), spawn-contract validation against tart's model registry, the driver playbook
installed mid-turn with the never-idle-first-spawn law, the compaction
customInstructions carry, and the builder guard — with a toy live-fire proof and the
env audit folded in. Lane B makes `architect looplog` (follow + `--list`) read tart
run records alongside the pi roots, same rendering. Prose is carried
harness-agnostic from `architect-loop.ts`; mechanisms are re-expressed in tart terms.

## Base, lanes, and driver notes (exact)

- Lane `driver-mode`: repo **tart**, base `531f4f5983fad0df70c6f8a32611749d322ff7f0`
  (= `origin/main`, the 0.2.1 release), integration branch `project/loop-parity`.
- Lane `looplog-records`: repo **space-architect**, base
  `2cd5979e45585a0ffd83ca5b0f090fa34f8f0cd9` (= `origin/main`), integration branch
  `project/loop-parity`.
- Provision cuts both lanes from `origin/main` (NOT from the space's local checkouts —
  `repos/tart` carries the owner's inert residue: a modified `Gemfile.lock` and
  `t90*/` scratch; the residue is the owner's to clean). Driver:
  `architect provision loop-parity` (the default `project/loop-parity` path is
  correct per repo); integration `architect integrate --into project/loop-parity`;
  both lane records' `integration_branch` reads `project/loop-parity` (the I86/I92
  normalization precedent; the driver verifies). NO pushes; builders never commit.
- Scratch: lane A `build/I95-loop-parity-driver-mode/`, lane B
  `build/I95-loop-parity-looplog-records/` (prompt copies + scratch/** + report.md).
- Gates (exact): tart — `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` in
  the lane worktree. Gem — `bundle exec rake test` in `repos/space-architect` (lane
  worktree at judge time).
- Standing routing (`architect.yaml`): spec/judge/architect `zai/glm-5.3` high,
  builder/narrator `zai/glm-5.3-flash`; no plan-level pins. Builders run under pi
  (the standing harness).

## Lane `driver-mode` (repo tart) — the native driver-mode module

### A-Law 1 — module shape, boot, and gate

NEW `lib/tart/architect_loop.rb`, module `Tart::ArchitectLoop` — one module, the
Memory/Herdr house shape: `register(hooks:, cwd:, identity:, agent:, output:, env:
ENV)` called ONCE from the INTERACTIVE boot in `bin/tart` beside the Memory/Herdr
register lines (BEFORE `build_tools`, so the tools merge into the loadout), gated by
a NEW boot helper `architect_loop_enabled?(settings, identity)` — the memory gate's
exact idiom: the resolved settings row `"architect_loop"` or the
`<IDENTITY>_ARCHITECT_LOOP` env tier, spellings `"1"`/`"true"`, **DEFAULT OFF** (an
observing module moves no settled byte at base; flipping default-on is the owner's
follow-up, the I70 precedent). The PRINT boot does NOT register (driver mode is the
launching interactive session's concept; the detached-coordinator shape is retired).
`register` wires, onto the ONE Hooks instance: the two tools (A-Law 5), the `/loop`
command (A-Law 4), the session_start handler (A-Law 3), and the tool_call builder
guard (A-Law 8); it holds the module state (the installed driver playbook text, or
nil). `agent:` is the callable resolving the Agent::Loop (the `-> { surface.agent }`
idiom — /new and resume swap it); `output:` is a one-line surface callable (the
`surface.command_line` shape) for the `/loop` command's notices. NO new threads
(the threads-budget law: zero `Thread.new` sites — everything rides existing
channels/fibers). NO new gem dependencies (YAML via stdlib Psych, as Skills already
uses for frontmatter).

### A-Law 2 — config resolution (the port of resolveConfig, tart-shaped)

Pure functions in `Tart::ArchitectLoop`, unit-pinnable without a session:
`find_space_root(dir)` (walk up for a dir with BOTH `space.yaml` and
`architect.yaml` — pi's law verbatim); `parse_architect_yaml(text, file)` (Psych
parse; `version` must be 1; roles a map of `{model, thinking?}`; unknown role keys
tolerated + collected in first-seen order; every failure raises LOUD naming the
file, the key, the expectation, and the got — pi's `fail` shape); `resolve_config(
start_dir, global_file: nil)` — layered: the global file (`env
["SPACE_ARCHITECT_GLOBAL_CONFIG"]` else `~/.config/space-architect/architect.yaml`)
as base, the space-local file per-role override; `nil` (the quiet no-op) when
NEITHER exists; every AGENT role (spec, builder, judge, narrator) must be routed or
the resolution raises naming the layered files. `split_model_spec(ref)` /
`compose_model_spec(role_config)` — a `:level` suffix counts only when it names a
`Tart::Settings::THINKING_LEVELS` entry; the suffix beats the `thinking` key. The
result carries `space_root`, `files` (honored layers in order), `unknown_roles`.

### A-Law 3 — role agents: render + write (`.tart/agents` ONLY)

`render_agent_file(role, config)` → the complete markdown file: YAML frontmatter
carrying EXACTLY the fields tart's profile contract consumes — `name`
(`architect-spec`/`architect-builder`/`architect-judge`/`architect-narrator`),
`description` (ROLE_DESCRIPTIONS carried verbatim from architect-loop.ts :45-50),
`tools` (ROLE_TOOLS as a comma string — spec/judge `read, grep, find, ls, bash,
edit, write`; builder `read, grep, find, ls, bash, edit, write, web_search,
web_fetch`; narrator `read, grep, find, ls, write`), `model`, `thinking` (present
only when composed), `context: fresh` — over the body = the ROLE_PLAYBOOKS carried
verbatim (they are already harness-agnostic: `architect section`, `git log`,
scratch reports). pi-only frontmatter fields (`systemPromptMode`,
`inheritProjectContext`) are NOT emitted (tart's contract ignores them; replace is
tart's only mode; ruling 3 — tart does not pretend to be pi). Every scalar on one
line (the I49 line-based-parser discipline).
`write_agent_files(space_root, config)` → `<space_root>/.tart/agents/architect-<role>.md`
for the four agent roles: mkdir_p, write-if-changed (byte-identical files left
untouched), and SELF-CLEAN a stale `architect-coordinator.md` in the same dir (pi's
RETIRED_AGENT_FILES law). NO read or write of `.pi/agents` anywhere (ruling 3 — a
grep of the module for `.pi` finds nothing but comments that say so). The write
failures are LOUD (a half-generated space is loud — raise through the calling
surface). The session_start handler (A-Law 3 wiring): on every `session_start`
(fresh, resume, /new) — reset the driver state to not-driving, re-resolve config,
and when a config exists regenerate the agent files (mid-session architect.yaml
edits land before the spawns) + validate (A-Law 9); no config anywhere = quiet
no-op. One deprecation inform per surface invocation when `unknown_roles` is
non-empty: the pi message carried verbatim
(`architect-loop: unknown role key(s) in architect.yaml — ignored: <keys>. Known
roles: architect, spec, builder, judge, narrator.`) through the module's output
callable.

### A-Law 4 — the `/loop` command surface

`hooks.register_command("loop", description:, args: true)` — the description carried
from pi (`Enter driver mode on a plan: installs the driver playbook — driving starts
this turn (no entry compaction)`). The handler: parse the arg string
(`extract_plan` ported verbatim: `--from <file>` reads + trims the plan file with
pi's three error messages carried byte-exact — needs-a-path, cannot-read, is-empty;
bare args are the inline plan; empty usage error carried); resolve config — no
config raises pi's `noConfigMessage` + INIT_HINT carried verbatim (they name the
`architect` CLI, harness-agnostic); pre-flight `generate_agent_files` (validate +
write + the trust-footgun inform SKIPPED — the pi trust mechanic has no tart analog;
`.tart/` resources are not trust-requiring); `install_driver_mode` (A-Law 6). The
handler RESCUES its own errors and prints them via the output callable (one line,
the message verbatim — loud, never a silent no-op, never a crash of the submit
path); the success notice is pi's carried verbatim:
`architect loop: driver mode engaged — this session now drives the plan (<planRef>);
driving starts this turn, first architect_compact after the first child launch.`

### A-Law 5 — the two tool surfaces (one code path, pi's byte-carried texts)

NEW `lib/tart/tools/architect_loop.rb` (`Tools::ArchitectLoop`, `pi_name
"architect_loop"`) and NEW `lib/tart/tools/architect_compact.rb`
(`Tools::ArchitectCompact`, `pi_name "architect_compact"`), the
`Fast::Completions::Tool` + `SafeExecute` house shape (tools/memory.rb).
`architect_loop`: parameters `{from, plan}` (pi's ARCHITECT_LOOP_PARAMS shape,
descriptions carried); execute validates exactly-one-of (pi's error byte-carried:
`architect_loop: pass exactly one of `+"`from`"+` (path to the plan file, preferred)
or `+"`plan`"+` (the plan text)`), extracts the plan, resolves config (no-config →
pi's noConfigMessage carried), pre-flight generates agent files + validates, then
`install_driver_mode` — and returns THE PLAYBOOK as the result text (pi's contract:
the playbook is the tool's result; the model reads its operating instructions
in-turn). The tool description is pi's carried verbatim (it names the retired
coordinator, the from|plan contract, the compaction carry, the
begin-driving-this-turn law, and the space requirement). `architect_compact`: no
parameters; while driving → schedules the pending compaction with the playbook as
custom instructions (A-Law 7) and returns pi's byte-carried success text
(`Session compaction scheduled with the driver playbook as customInstructions — the
keep-essentials (plan reference, routing pins, per-iteration procedure) survive;
ground everything else from disk.`); not driving → schedules a plain compaction and
returns pi's other carried text; scheduling failure → pi's error shape carried. The
tool description is pi's carried verbatim including both never-compact laws.

### A-Law 6 — the driver playbook (the ported element list — every element REQUIRED)

`driver_playbook(config, plan_ref, plan = nil)` — ONE composer, TWO consumers (the
`architect_loop` result text and the compaction carry; they cannot drift). The
INLINE marker `inline plan text` + the two plan-line laws carried verbatim
(file: `read it from disk at every wake, never from a remembered copy`; inline:
`it lives nowhere on disk, so it is embedded verbatim below and rides in this
playbook (the compaction keep-essentials)`). The body carries, in pi's order and
near-verbatim prose (harness-agnostic sentences carried; mechanism sentences
re-expressed in tart terms):
(a) the role sentence (`You are the architect session driving one space-architect
plan to completion by spawning role subagents and tending them. You never do lane
work yourself.`);
(b) the mid-turn install + NEVER-IDLE-FIRST-SPAWN law — carried verbatim: `Never
end your turn before the first child of this session is in flight; an idle driver
with no child in flight has no wake source, and the loop stalls.`;
(c) the ground-from-disk law (space.yaml, the plan under notes/plan-,
`architect looplog` — never conversation memory; crash/resume re-derivation);
(d) the per-iteration procedure 1–5: spawn architect-spec (cwd = the space root;
task = the iteration's plan entry verbatim) — re-expressed: spawn via the
`subagent` tool with `agent: "architect-spec"`, async, the role timeout, the
routing model pin; `architect ping <iteration-id> spec-launched` via bash;
`architect provision` via bash; copy each lane prompt to
`build/<iteration-id>-<lane>/prompt.md`; spawn one architect-builder per lane (cwd
= the lane worktree; task points at the prompt file); ping
builders-settled; spawn architect-judge; ping judge-running;
(e) the phase-ping best-effort law (one line in the completion report, never an
exception/gate/retry-loop) — carried;
(f) the spawn contract: an explicit `timeout_ms` per role — spec 3600000, builder
7200000, judge 7200000, narrator 300000, never the 30-minute default — and an
explicit model pin per spawn from the standing routing, spelled out as one line
`architect-<role> <provider/id[:level]>` per role (composed via
compose_model_spec); plan-pinned models override for that spawn — carried;
(g) the compaction law: call `architect_compact` after every child launch while a
child is in flight — the playbook is the keep-essentials; NEVER before this
session's first child launch and never once every child has settled (no wake
source, the loop stalls) — carried (the no-abort port note, A-Law 7, is a
mechanism fact the builder may add as ONE sentence; the law text stays pi's);
(h) the tending law: native async completion wakes; NEVER sleep, NEVER poll-loop;
infrastructure death (failed to start / crashed before work) → relaunch ONCE;
timeout death → exactly ONE replacement in the same cwd with a larger explicit
timeout, first task = audit the inherited uncommitted diff; never attempt session
resume (deterministically fails upstream); anything un-root-causeable → the
exception path — carried;
(i) the narration law (rare; kinds verdict-landed/exception/plan-complete with
their settle points; back-to-back absorption — the more-final kind absorbs;
narrator contract: timeout 300000, the standing pin, best-effort — one line in a
report or the next narration, never an exception/relaunch/gate) — carried;
(j) the escalation one-hop law — re-expressed in tart terms: a child's
`need_decision` surfaces in THIS session as the supervisor-request block; relay it
mechanically to the human (verbatim question + one triage line: iteration, lane,
what is blocked); never re-author or provisionally answer; when the ruling arrives,
deliver it to the child UNCHANGED via the `subagent` tool's reply action on the
PENDING REQUEST'S id (`subagent({ action: "reply", reply_to: "<requestId>",
message: … })`); no ruling obtainable → write the verbatim question + triage line
to `notes/escalation-<UTC timestamp>.md` and stop via the exception path;
(k) the exception law (notes/exception-<UTC timestamp>.md raw facts — what, which
iteration, child run ids, last command outputs; narrate exception; tend that one
narration; terminate; no improvised repairs) — carried;
(l) the closing laws: never edit files except own notes/ reports (bash redirect
fine), never write into architecture/; on CONTINUE → narrate verdict-landed once
integration is in hand, work the next unfinished planned iteration; on KILL →
narrate + stop; on normal completion of the last planned iteration → write
notes/report-<UTC timestamp>.md (iterations, verdicts, child run ids) and narrate
plan-complete (absorbing the final verdict-landed) — carried.

### A-Law 7 — the compaction customInstructions carry (the recorded reduction removed)

- `lib/tart/compaction.rb`: `summarization_prompt(messages, previous_summary: nil,
  custom_instructions: nil)` — when custom instructions are present, append pi's
  EXACT bytes to the base prompt: `"\n\nAdditional focus: " + custom_instructions`
  (compaction.ts:719-720); nil leaves today's bytes byte-identical.
- `lib/tart/agent/loop.rb` (additive, default-nil everywhere): `#compact(
  custom_instructions: nil)` (the idle /compact seam, today's bytes when nil);
  `run_compaction(reason:, custom_instructions: nil)` threading into `summarize`;
  PLUS the scheduling seam: `request_manual_compaction(custom_instructions: nil)`
  sets a pending request (plain ivar; single request slot — a second call replaces
  the first), and the EXISTING post-run compaction point (the
  `run_threshold_compaction` call site, loop.rb:493-496) checks the pending request
  FIRST: pending → `run_compaction(reason: :manual, custom_instructions:)` and
  clear. `architect_compact` (A-Law 5) calls `request_manual_compaction` on the
  agent callable and returns its result text; the compaction itself runs at
  post-run on the reactor fiber (today's discipline — compact never runs on a tool
  worker). This is the sanctioned mechanism re-expression of pi's
  abort-the-in-flight-turn scheduling (Grounds OQ 1): no turn abort — the tool
  result returns, the run ends, the compaction lands, the in-flight child's
  completion wake resumes the session.

### A-Law 8 — the builder guard (the tool_call channel's permission gate)

The module registers ONE `hooks.on_tool_call` handler (the I47 block-semantics
channel — the Registry gate consults it): when the session cwd (the register
`cwd:`) is a lane worktree — `is_lane_worktree(cwd)` ported verbatim (basename
`wt` AND `basename(dirname(dirname(cwd))) == "build"`) — and the event's tool is
`bash` with a String `command`, run the ported `guard_denial(command)`: split
segments at `/\r?\n|\|\||&&|;|\|/`; per segment, tokenize on whitespace; skip
global value flags `-C`/`-c` (and their values) after a leading `git` token; the
first positional after `git` in the frozen verb set {commit, push, pull, reset,
merge, rebase, checkout, switch, branch, tag, cherry-pick, revert, stash, worktree,
clean, restore, rm, mv, am, apply} → block with reason
`architect builder guard: <denial>` (pi's prefix carried; the denial sentence is
pi's `guardDenial` text ported verbatim — the builder transcribes it from
builder-guard.ts, including the never-substring-match rule). Non-matching events
return nil (no block — zero behavior change; when the module is OFF the registry
stays unwrapped, today's path). Bash parse-checking (`bash -n`) is NOT ported (pi's
second denial is a pi-harness turn-economy guard; tart's bash tool surface differs
— declared exclusion, itemized in the lane report).

### A-Law 9 — spawn-contract validation (loud, pre-spawn, tart's registry)

`validate_model_ref(role, ref, catalog)`: split `provider/model-id` (a `:level`
suffix stripped first via split_model_spec; malformed → pi's error carried,
naming the role and the raw ref); resolve through the tart catalog — the SAME
seat + laws as I78's validation: `catalog nil` = skip (parse-only), an EMPTY
registry (`model_entries.empty?`, or a load `error`) NEVER validates (a corrupt
models.json must not break the loop's launches), otherwise `catalog.resolve(
"provider/id")` must hit or the error is LOUD naming the role, the raw ref, the
parsed provider/id, and every valid choice (the catalog's `provider/id` entries
joined `, ` — pi's shape). The boot threads the loaded catalog (the
`Models.load(root: Agent::Session.default_root)` law, loaded fresh at each
validation pass — the I78 per-spawn-fresh precedent). Validation runs inside every
generation pass (session_start, /loop, architect_loop) — a bad pin rejects BEFORE
any file write or spawn, loudly, at the surface.

### A-Law 10 — the env audit (folded in; measured, recorded, conditionally cured)

Deliverables, all recorded under the lane report's `## Environment audit` heading:
(1) a HERMETIC pin — a staged parent env (`SSH_AUTH_SOCK=/tmp/fake-agent.sock` +
a PATH whose first entry is a mise-shaped shim dir) flows through the bash tool's
composed child env verbatim post-scrub (`session_env_for_spawn` / `ChildEnv.scrub`)
— the I73 law's explicit-copy arm;
(2) a LIVE measurement under tart 0.2.1 — a real interactively-launched tart (a
pty boot, the signal-hygiene-harness / rig idiom, mock model scripted to call the
bash tool with `env`-printing commands), launched WITH the staged env, capturing
the bash-tool child's actual `SSH_AUTH_SOCK`, `PATH` head, and `command -v mise
rbenv` — the honest "launched interactively" answer;
(3) the SUBAGENT closed-env fact recorded: role children receive the I48 closed
pick list — no `SSH_AUTH_SOCK` by construction (cite manager.rb `child_env`); the
loop-need assessment (builders work local worktrees, no network git; no cure
without an owner ruling);
(4) the CURE ARM (conditional): IF (2) shows the parent HAD the env but the
bash-tool child did NOT — cure in-lane at the child-env seam (the touch set
carries `lib/tart/child_env.rb` + `lib/tart/tools/bash.rb` for exactly this arm,
untouched otherwise). IF clean (the expected outcome by mechanism analysis): one
recorded paragraph closes the audit. Either way the report carries the raw
measurement output.

### A-Law 11 — the toy live-fire proof (the e2e that proves parity mechanics)

NEW pins (in `test/architect_loop_test.rb`, name-filtered `/live/`): a scratch
SPACE (mktmpdir: `space.yaml` + `architect.yaml` routing every role to the mock
provider + a staged models.json catalog + a trivial one-entry plan file + the
space's `architecture/` + `notes/` dirs) in which a REAL driver session — an
Agent::Loop with the module's tools + the real `subagent` tool + a real Manager +
real SupervisorChannel over a MockLLMServer — performs the full arc:
(1) `architect_loop` (from: the plan file) → the tool RESULT text is the playbook
    (first + last lines pinned), the four role files exist under
    `<scratch>/.tart/agents/` with the routed model + tools + playbook body
    (byte-asserted against the composer), NO `.pi/` dir anywhere under the
    scratch space;
(2) the driver spawns `architect-spec` (async, timeout_ms 3600000, the routing
    model pin) — a REAL `bin/tart -p` child that boots with the PROJECT-TIER
    profile (system-prompt = the spec playbook; tools from the role file), runs
    its scripted task, and COMPLETES;
(3) the completion notify + wake fire — the real KernelBridge/notify path lands
    the wake turn: the driver's NEXT captured request carries the `subagent-notify`
    content and the prior turn's history (the I94 W3/W4 pin idiom;
    zero-sleep-asserted where the intercom reference shows how);
(4) the driver tends and chains `architect-builder` then `architect-judge`
    (each a real child, each woken the same way — at least the three-role chain);
(5) ONE staged escalation: a child calls `contact_supervisor`
    (reason `need_decision`), the ask surfaces in the driver's next request as
    user-role wire text with the byte-pinned strings (reasonHeading + the
    `Reply with: subagent({ action: "reply", … })` hint), the driver replies via
    the subagent tool's reply action ON THE LEAF REQUEST ID, the child unblocks
    and completes (the intercom round-trip reference shape,
    subagents_intercom_test.rb:462-543);
(6) after a child launch the driver calls `architect_compact` — the pending
    compaction runs at the post-run point with the playbook as custom
    instructions: the summarization request captured by the mock server contains
    `\n\nAdditional focus: ` + the playbook text.
Helpers are SELF-CONTAINED in the new file (the I90 precedent — reference files'
helpers are class-private); the intercom + e2e reference files are named in the
lane prompt. Every child pid reaped; every run dir terminal-asserted.

### A-Law 12 — settled bytes and seams (the do-not-change law, gate-enforced)

The module is additive and default-off; with the gate off, ZERO settled bytes move
(wire/session/screen digests, the frozen suite). With the gate ON, the module's own
pins cover its behavior. Untouched by construction: the I47 seam file, the wake
contract (manager/supervisor/notify/kick), `wake_bridge.rb` (sha-frozen), the
bin/tart wake rail (region sha-frozen), Poller, web tools, the I94 fixes
(wake_bridge.rb, the edit metadata guard, the surface warn), drain semantics,
`lib/tart/agent/session.rb`, `lib/tart/session_sink.rb`. Frozen user-visible
strings: every error/notice/result text named above is carried byte-exact from
architect-loop.ts / builder-guard.ts (itemized in the lane report's deviation
table); the module's only new-minted strings are the tart re-expressions named in
A-Law 6 (spawn-command spelling, reply-action spelling) — each frozen in a pin.

## Lane `looplog-records` (repo space-architect) — looplog reads tart run records

### B-Law 1 — two tart roots, additive discovery

`Looplog::Support.discover(space, env)` keeps BOTH existing pi roots byte-unchanged
and appends TWO tart roots (dedup by path, as today):
- the tart SUBAGENTS home: `env["TART_SUBAGENTS_HOME"]` else `~/.tart/subagents`
  (the reader-side override mirrors `PI_SESSIONS_DIR`'s role; tart's own spawn-side
  key is the identity-namespaced `PI_SUBAGENTS_HOME` — the gem's reader key is its
  own, documented in a comment);
- the tart SESSIONS root: `env["TART_SESSIONS_DIR"]` else `~/.tart/sessions`,
  narrowed to the space's slug dir (`session_slug(space)` — the same formula tart's
  `Agent::Session.dir_path` produces; verified identical this session).

### B-Law 2 — the run-record law (the subagents home)

For each `<home>/<run-id>/` dir whose `status.json` PARSES: the run is IN SCOPE iff
its `cwd` is the space or under it (`File.expand_path(cwd)` == the space or
starts_with?(space + "/") — lane worktrees stay in scope and keep the `wt` tag law
via the existing `tag_label`). The run's transcript = the NEWEST
`<run-dir>/sessions/**/*.jsonl` (a run with no transcript is NOT listed — the
transcript is the unit, pi-side parity). Transcript fields: `path` = that file;
`run_id` = status `id` (fallback the dir name); `agent` = status `agent`; `mtime`/
`size` = the transcript stat; `cwd` = status `cwd`; `task` = the status `task`'s
FIRST line, chomped, clipped to 110 (the pi-side clip law). Malformed status.json
or missing keys → the run is skipped silently (discovery never raises — the pi-side
discipline).

### B-Law 3 — the session-record law (the sessions root)

Every `*.jsonl` under the tart slug dir (any depth, `Find.find`, `wt/` pruned as
today) is a transcript with agent label `"(session)"` — the gem's own existing law
for agent-less session files (`LoopCost::SESSION_AGENT`, loop_cost.rb:36-38; Grounds
OQ 3). `cwd` from the first line's `session` header record (`type == "session"` →
its `cwd`); `task` = the FIRST user-message entry's content first line, chomped,
clipped 110; `run_id` = the session header `id`; mtime/size from the file.
Malformed/empty files skip silently.

### B-Law 4 — the tart renderer adapter (same rendering, tart records)

An adapter projecting tart session entries onto the EXISTING Renderer's record
vocabulary — the display law, paint helpers, clip budgets, exchange accounting,
✓/✗ lines, stamps, and tags are SHARED, not forked:
- `{"type":"session"}` → no output;
- user message → the exchange-opening user record (text = content String);
- assistant message → `message.content` blocks: String → text block;
  `thinking` → thinking block; each `tool_calls` entry → a toolCall block (name +
  args) AND a synthesized `tool_start` record (toolName + argsPayload =
  JSON.generate(args)) so the one-lined tool-call line renders exactly as pi's;
  `finish_reason` maps to stopReason (`tool_calls`→`toolUse`, `stop`→`end_turn`,
  else verbatim) and drives the ✓ done line; usage maps `output_tokens`→output,
  `cache_write_tokens`→cache-write (the ✓ line's cache-read field stays nil for
  tart — no fabricated numbers), cost absent (never fabricated);
- `role:"tool"` entries → toolResult records (text = content, `isError` false —
  tart records carry no error flag; the ✗ arm stays pi-only);
- timestamps: the entry `timestamp` (ISO) → the record stamp law unchanged.
The adapter is pinned against FIXTURES transcribed from REAL run-dir transcripts
(the lane report names the source run dirs; fixtures live under
`test/fixtures/looplog/` — the existing pi fixtures are BYTE-UNTOUCHED).

### B-Law 5 — no regression, no scope creep

The six existing looplog tests and both existing pi fixtures are untouched and
green (pi-record listing pinned by them — `git diff` empty on
`test/fixtures/looplog/records.jsonl` + `render.expected`); the pi discovery code
path is byte-stable except for the additive tart-root append; `--list` output gains
tart rows ONLY when tart roots exist for the space; follow/follow-window/replay/
--all semantics unchanged for both kinds; NO new gem dependencies; `loop_cost.rb`
UNTOUCHED (ruling 4); `architect dispatch` + its tests untouched (ruling 2 —
different repo area, named here because the plan binds it).

### B-Law 6 — the forensic grounding recorded

The lane report carries a `## Looplog record-law grounding` section with: (1) the
oddity RESOLUTION — the plan-time "I94 absent from --list" does NOT reproduce;
record the exact commands + the head rows measured this session (installed 9.9.1
from the space root AND the dev checkout — identical; the I94 program rows list
19:23→20:21 on 2026-11-13 local, newest-first, beside the stale Oct rows) and the
mechanism (pi-subagents writes `subagent-artifacts/<runid>_<agent>_transcript.jsonl`
under the SPAWNING session's dir — subagent-driven loops ARE tracked; the plan-time
observation was most plausibly a follow-mode read outside the 900 s window);
(2) the record-law statement for BOTH harnesses (who writes what where — the pi
artifact law above; the tart run-dir + session laws of B-Law 2/3); (3) the boundary
note: `architect cost` tart extension is OUT of scope by ruling 4.

## Lane plan (the frozen source of truth)

- Lane `driver-mode` (repo tart, base 531f4f5, integration `project/loop-parity`):
  NEW `lib/tart/architect_loop.rb`, NEW `lib/tart/tools/architect_loop.rb`, NEW
  `lib/tart/tools/architect_compact.rb`, NEW `test/architect_loop_test.rb`,
  MODIFIED `bin/tart` (the register call + gate helper, interactive boot only),
  MODIFIED `lib/tart/agent/loop.rb` (A-Law 7), MODIFIED `lib/tart/compaction.rb`
  (A-Law 7), CONDITIONAL `lib/tart/child_env.rb` + `lib/tart/tools/bash.rb` (the
  A-Law 10 cure arm ONLY — untouched when the audit measures clean), plus
  `build/I95-loop-parity-driver-mode/{prompt.md,scratch/**,report.md}`.
- Lane `looplog-records` (repo space-architect, base 2cd5979, integration
  `project/loop-parity`): MODIFIED `lib/space_architect/looplog.rb`, MODIFIED
  `test/looplog_test.rb`, NEW `test/fixtures/looplog/tart-*.jsonl` (fixture files
  as needed — `test/fixtures/looplog/**` in the touch set), plus
  `build/I95-loop-parity-looplog-records/{prompt.md,scratch/**,report.md}`.
- Both lanes: never commit/stage; no pushes; itemize-and-defend every hunk;
  `/bin/sh` no `set -e`; never nohup; explicit timeouts on long commands.

## Verification commands (exact; tested this session at the bases)

- House bar (tart, cwd a tart checkout or lane worktree):
  `TERM=xterm-256color COLORTERM=truecolor bundle exec rake` → base
  1547 runs / 0F / 0E / 5S.
- Standalone files (tart): `TERM=xterm-256color COLORTERM=truecolor bundle exec
  ruby -Itest test/<file>.rb` (optionally `--name "/live/"`).
- Gem bar (cwd a space-architect checkout or lane worktree):
  `bundle exec rake test` → base 708 runs / 3591 assertions / 0F / 0E / 0S.
- Gem standalone: `bundle exec ruby -Itest test/looplog_test.rb`.
- Gem CLI smoke (the lane's own staged roots):
  `TART_SESSIONS_DIR=… TART_SUBAGENTS_HOME=… bundle exec exe/architect looplog
  --list <staged-space>`.
- Sections: `architect section loop-parity grounds|specification|
  acceptance-criteria --from tmp/t95-spec/<file> -m "…"`; prompts
  `architect section loop-parity prompt --append --lane <lane> --from
  build/I95-loop-parity/prompt-<lane>.md -m "…"` (the CLI prepends `### <lane>`;
  scratch files carry NO `###` heading). Rehearse/freeze:
  `architect rehearse loop-parity --color never` /
  `architect freeze loop-parity --color never` (fresh stamp only; never
  --skip-rehearse).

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
`architect rehearse loop-parity` — RED (clean non-zero) discriminates; GREEN
is a declared regression guard or a gate that measures nothing; BROKEN is
advisory (a correct RED can look broken — confirm it); EMPTY is no gates or an
untouched placeholder.
`architect freeze loop-parity` needs a fresh rehearsal stamp — editing gates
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
# Draft, then run `architect rehearse loop-parity` — before the freeze, while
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
subsection per lane. A copy is written to build/I95-loop-parity-<lane>/prompt.md
for stdin dispatch. Record + commit:
`architect section loop-parity prompt --append --lane <lane> --from build/I95-loop-parity-<lane>/prompt.md`. -->

## Builder Report

<!-- RAW EVIDENCE ONLY — tables, numbers, command output. The builder writes this
to build/I95-loop-parity-<lane>/report.md; the architect transcribes it here
VERBATIM with `architect evidence loop-parity --lane <lane>` (byte-for-byte, no
interpretation). One ### subsection per lane; includes the builder's PHASE 0
disagreements and its STATUS line. -->

## Verdict

<!-- ARCHITECT JUDGMENT, written in a LATER session than the dispatch.
Write + commit: `architect section loop-parity verdict --from <file>`. -->

- **Disagreement rulings** — each PHASE 0 disagreement: ACCEPT / REJECT / MODIFY + why; cite the
  BRIEF §section in tension beside file:line.
- **Acceptance Criteria integrity** — frozen sections unchanged since freeze (`architect verify loop-parity`)?

| AC# | Raw result | Brief § | Verdict |
|-----|------------|---------|---------|
|     |            |         | PASS/FAIL/INVALID |

- **Iteration** — KILL / CONTINUE + the single decisive reason (e.g. "diff vs BRIEF §1/§3.3 faithful — CONTINUE").
