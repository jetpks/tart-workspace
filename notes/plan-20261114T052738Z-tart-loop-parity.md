# Plan — tart-loop-parity (native driver mode in tart + looplog tart records)

Operator plan 2026-11-14. Two repos in scope: `repos/tart` (lane `driver-mode`) and
`repos/space-architect` (lane `looplog-records`) — one iteration, two disjoint lanes.
Post-landing follow-ups (deliberately OUTSIDE this loop): the tag-driven gem release,
`architect install` refresh, and the KB live-fire (below).

Standing context the spec needs:

- **The defect (evidence, 2026-11-13).** Architect loops driven FROM tart do not work
  like pi-driven ones. In the knowledge-builder space (`~/architect/spaces/20261110-knowledge-builder`)
  the tart driver session reached for `architect dispatch` (31 references) — the old
  detached-CLI flow — and improvised poll-probe subagents ("Sleep 900 seconds FIRST,
  then probe") because it had NO wake source: zero `subagent-notify` completions in the
  whole session (the #14 wake ferry was dead; fixed in tart `0800b2e`/0.2.1). Env gap
  on record: that space's ARCHITECT.md carries a house `export SSH_AUTH_SOCK=…` line
  "(else architect commits hang)". Reference session:
  `~/.tart/sessions/--Users-eric-architect-spaces-20261110-knowledge-builder--/2026-11-14T02-12-02-238Z_*.jsonl`.
- **The reference implementation.** pi's architect-loop extension:
  `~/.pi/agent/git/github.com/jetpks/pi-extensions/architect-loop.ts` (722 lines) —
  `/loop` user command + `architect_loop` tool (two surfaces, one code path),
  `architect_compact` tool (playbook rides compaction as keep-essentials), the driver
  playbook text, per-space role-agent writing, spawn-contract validation (thinking
  levels, model pins). This is the porting source. Read it before writing a word.
- **Owner rulings (2026-11-14, locked):**
  1. Driver mode is NATIVE in tart core on the I47 Hooks seam (the Memory/Herdr
     pattern, BRIEF §6) — no extension-package host, no TS.
  2. `architect dispatch` CLI flow STAYS as fallback — untouched, not deprecated.
  3. Role agents live in `<space>/.tart/agents/` ONLY (the I49 project tier already
     discovers exactly this). NO `.pi/agents` reads — "I don't like pretending that
     tart is pi."
  4. `architect looplog` reading tart run records is MANDATORY first-class scope
     (lane B), not optional. Cost accounting is OUT of scope.
  5. Live-fire acceptance is the KB loop itself as guinea pig (post-landing, not an
     iteration — see below).
- **Bases at plan time.** `repos/tart` `origin/main` = `531f4f5` (0.2.1 release;
  suite at that commit: 1547 runs / 0F / 0E / 5S, 10583 assertions). `repos/space-architect`
  `origin/main` = `2cd5979` (I93 tart-installer, PR #126). `repos/tart` has inert local
  residue (`t90amp/` scratch, a modified `Gemfile.lock`) — provision cuts from
  `origin/main`; the residue is the owner's to clean, not the lanes'.
- **Routing:** standing `architect.yaml` (spec/judge/architect `zai/glm-5.3` high,
  builder `zai/glm-5.3-flash` high). No plan-level pins.
- **Stale-gem note:** this loop runs on installed space-architect 9.9.1. Lane B only
  EXTENDS looplog — nothing this loop itself executes depends on the newer code, so no
  in-loop rebuild is needed. Post-landing the release + `architect install` MUST land
  before the KB fire.
- **Post-landing (owner-paced):** (a) tag-driven gem release of space-architect;
  (b) `architect install`; (c) the live fire — resume the KB plan
  (`notes/plan-20261111T051504Z-kb-foundation.md` in space 20261110-knowledge-builder,
  I04 mid-flight with a dead dispatch run) driven FROM tart under native driver mode;
  if it drives I04 to a verdict + landing with real wakes and zero poll-probes, parity
  is real; (d) owner interactive test-drive.

## ENTRY 1 — iteration `loop-parity` (lanes: `driver-mode` repo tart, `looplog-records` repo space-architect)

**Objective.** Make architect loops driven from tart behave exactly like pi-driven
ones: a native driver-mode module in tart (the brain the KB driver never had) and
looplog visibility into tart run records in the gem. Cite BRIEF §6 (features built in
natively over the minimal seam — this module joins subagents, memory, and herdr as
native seam features). The driver playbook, spawn contract, and role-agent writing are
ported from architect-loop.ts into tart's own surfaces — harness-agnostic prose carried,
mechanisms re-expressed in tart terms.

**Grounds to read.**

- `~/.pi/agent/git/github.com/jetpks/pi-extensions/architect-loop.ts` — the reference
  (all surfaces; playbook text; role-agent frontmatter; validation).
- Lane A (tart): `lib/tart/hooks.rb` (I47 seam: `register_tool`/`register_command`,
  one instance per boot); `lib/tart/subagents.rb` + `lib/tart/subagents/manager.rb`
  (`spawn_run(agent:, task:, async:, model:, timeout_ms:, …)`, steer/stop/status,
  the wake-kernel contract, NOTIFY_CUSTOM_TYPE); `lib/tart/subagents/profiles.rb`
  (I49: user `~/.tart/agents` + project `<cwd>/.tart/agents` tiers, frontmatter
  contract, tools universe); `bin/tart` boot (~:458 `Subagents.wake_bridge(session)`
  wiring — the I94 fix this builds on); `lib/tart/compaction.rb` (customInstructions
  carry — how `architect_compact`'s keep-essentials must ride);
  `lib/tart/child_env.rb` (I73 scrub — the env audit's baseline law).
- Lane A (env audit, folded in): measure under tart 0.2.1 whether a bash-tool child
  inherits `SSH_AUTH_SOCK` (and the mise/rbenv PATH) when tart is launched
  interactively — the KB convention implies it didn't. If broken: cure in-lane at the
  child-env seam. If clean: one recorded paragraph in the lane report closes it.
- Lane A (verdict law): `architecture/ARCHITECT.md` entries I47 (seam), I48
  (subagents core + wake contract), I49 (profiles/intercom), I73 (child env), I78
  (runner health), I90 (interrupt belt), I94 (wake fix) — the frozen laws this module
  must not disturb. `notes/spec-digest-20261114T022118Z-issue-fixes.md` (wake-wiring
  facts, gate literals, provision/integrate commands).
- Lane B (gem): `lib/space_architect/looplog.rb` (reads pi-subagents artifact
  transcripts from two roots — pi's default sessions dir; extend to tart's:
  `~/.tart/sessions/**` + `~/.tart/subagents/**`); `lib/space_architect/loop_cost.rb`
  (same record sources, read-only grounding); `test/dispatch_detach_test.rb` +
  `test/dispatch_liveness_test.rb` (house test shapes); `test/architect_cli_test.rb`.
- Lane B (forensic oddity to ground FIRST): today's pi-driven I94 run is ABSENT from
  `architect looplog --list` in the pi-port space (only stale Oct entries list).
  Ground what actually writes looplog-visible records for subagent-driven runs before
  extending to tart — if pi-side runs aren't tracked, tart-side tracking must define
  its own record law, not inherit a broken one.

**Acceptance direction (spec refines into frozen AC).**

- Lane A: `/loop` command + `architect_loop` tool + `architect_compact` tool
  registered natively on the I47 seam (two surfaces, one code path, the Memory/Herdr
  boot pattern); the driver playbook installed mid-turn with the never-idle-first-spawn
  law; role agents written to `<space>/.tart/agents/architect-*.md` (I49-discoverable;
  `.tart/agents` ONLY — no `.pi/agents` read anywhere); spawn-contract validation
  (model pins resolve, thinking levels valid, loud pre-spawn rejection) against tart's
  model registry; `architect dispatch` untouched and still functional (fallback
  ruling); a toy live-fire proof — freeze a trivial iteration in a scratch space and
  drive spec→builder→judge from tart with real completion wakes, tend, and at least
  one staged escalation through the intercom; the env-audit outcome recorded with
  measurements; suite green with new pins covering the module's public surface.
- Lane B: `architect looplog` (follow + `--list`) reads tart run records
  (`~/.tart/sessions/…`, `~/.tart/subagents/…`) alongside the existing pi roots,
  same rendering, no regression on pi-record listing (pinned by test); the forensic
  grounding of what looplog can and cannot see for subagent-driven loops recorded in
  the lane report; gem test suite green with new pins.

**Constraints.**

- Gates (exact): tart — `TERM=xterm-256color COLORTERM=truecolor bundle exec rake`
  in the lane worktree (floor: strictly greater than the frozen base run count;
  0F/0E). Gem — `bundle exec rake test` in `repos/space-architect` (0F/0E).
- Bases: lanes cut from `origin/main` of each repo (tart `531f4f5`,
  space-architect `2cd5979`); integration per lane repo into `project/loop-parity`
  branches (`--into` named per repo at provision time; driver verifies records).
- Do-not-change (tart): I47 seam semantics; the I48 wake contract and KernelBridge
  landing rail (bin/tart :458); Poller; web tools (PR #13); the I94 fixes
  (wake_bridge.rb, edit metadata guard, surface warn); drain semantics; settled
  wire/session/screen digests — an additive observing module must move no settled
  byte (the I74 precedent).
- Do-not-change (gem): dispatch and its tests stay functional (fallback ruling);
  looplog's pi-record behavior unchanged; no new gem dependencies.
- Both lanes: no pushes (owner lands); builders never commit; scratch under
  `build/I95-loop-parity-<lane>/`.
- House style: frozen warn strings and pinned literals where the module emits
  user-visible text; every new thread site is a frozen decision (threads-budget law).
