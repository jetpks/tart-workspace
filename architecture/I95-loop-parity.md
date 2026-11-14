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

<!-- WHAT / HOW — the full, self-contained delegation contract.
Write + commit: `architect section loop-parity specification --from <file>`. -->

- **Objective** — what to build and why; cite **BRIEF §N** for durable context (e.g. `(BRIEF §3.1)`).
- **Output format** — raw tables, numbers, commit SHAs, test output paths.
- **Tool guidance** — exact verification commands for the target repo; the
  APIs/formats/versions to verify against live dependencies before writing code.
- **Boundaries** — may-touch / must-not-touch / out-of-scope; no placeholders;
  no refactors beyond the task. (Frozen stack: cite `BRIEF §2`.)
- **Lane plan** — 1–4 lanes, each declaring: target repo `repos/<repo>`,
  file-touch set (overlap-checked), objective, output format, boundaries. The
  machine-readable declaration lives in the fenced ```lanes block below — the single
  frozen source of truth `architect freeze` records and `architect provision`
  materializes.
- **Effort** — per lane, set at dispatch: `architect dispatch --effort <level>`,
  translated + clamped to the lane's harness, with one line of why (the
  escalation keywords `think hard` … `ultrathink` still work in-prompt).

```lanes
# One entry per lane (1–4). The frozen out-of-bounds contract: `architect freeze`
# writes each into space.yaml (name, repo, touch_set); `architect provision loop-parity`
# materializes the worktrees + lane branches. Remove the comment markers to activate.
# - name: lane-a            # lane name (required)
#   repo: my-repo           # target repo under repos/ (required)
#   touch:                  # every file this lane may write, enumerated — no globs (required, non-empty)
#     - lib/my_repo/foo.rb
#     - lib/my_repo/bar.rb
#     - test/my_repo_test.rb
```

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
