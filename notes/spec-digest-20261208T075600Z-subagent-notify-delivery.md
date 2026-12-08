# Spec digest — I124 subagent-notify-delivery (2026-12-08T07:56Z)

Facts for the judge / the driver / the next spec. No narrative.
(Plan `notes/plan-20261208T0548Z-subagent-notify-delivery.md` ENTRY 1 of 1, ordinal 124.
This is the REPLACEMENT spec session for run `01a25435` (timed out at 1 h, mid-rehearsal,
no spec content written). Session clock: start 06:54:39Z → freeze 07:53:37Z → this digest
~07:58Z. The previous digest is `notes/spec-digest-20261124T205639Z-pr34-review-fixes.md`
(I123), whose conventions are ALL carried forward binding.)

## 0. Inheritance audit (the first task)

**(1) The arch file.** `architecture/I124-subagent-notify-delivery.md` was the bare scaffold
at `097b7fd` (127 lines; Grounds / Specification / ```lanes / Acceptance Criteria /
```gates all commented templates). Nothing of the previous spec's research was on disk in
it. Authored fresh this session (§1).

**(2) The rehearsal probe** `tmp/i124/wt`, branch `probe/I124-subagent-notify-delivery` @
`ba6db1f`, UNCOMMITTED delta = exactly the plan's six fence files (`git diff --stat`:
`loop.rb` +33/−18, `hooks.rb` +8, `manager.rb` +85/−50, `agent_loop_test.rb` +207,
`hooks_test.rb` +13, `subagents_test.rb` +154 = 500 insertions, 68 deletions). Full diff
read (`tmp/i124/probe-lib.diff`, `tmp/i124/probe-test.diff`), tests run cold from inside
the worktree.

Cold at the probe tip (0F/0E): `hooks` **19 runs / 50 assertions**, `agent_loop` **84 / 469**,
`subagents` **49 / 375**. The same probe TESTS over the BASE lib (scratch worktree, since
removed): `hooks` 19 / 45 / **1 error** (`NoMethodError … next_turn_pending?`); `subagents`
49 / 350 / **3 failures** (the box-sweep race leg, the reaper-refusal leg, the armed-once
leg); `agent_loop` 84 / 412 / **4 failures + 1 error** (model-call, tool-call, compaction,
FIFO legs fail; the idle leg errors; the steering + follow-up precedence legs PASS — both-arms
pins by design).

The five audit points — each satisfied BY THE LETTER:

| point | verdict | evidence |
|---|---|---|
| `@in_run` guard in `wake` stays | KEPT | `return false if @in_run` byte-held; only the drain-then-restore emptiness check is replaced by the pure peek |
| `reap_run` refuses owned up front | YES | `return reconcile_run(record) if record[:owned]` is the first statement; `sweep_home` guards `!record[:owned]` too |
| readers armed once per record, no `Thread.new` | YES | `arm_exit_reader` returns early while `record[:exit_reader]&.alive?`; `Async::Task.current.async(transient: true)`; `Thread.new` count 0 |
| notify body byte-identical | YES | `notify_completion` and `settle_run` untouched by the diff; the only nearby edit is `kick_wake`'s doc comment |
| `disk_find` unchanged | YES in behavior | return-existing path untouched; the probe adds `exit_reader: nil` to the synthesized record (key normalization only) |

Test kind: right (cold, mock-server-request-gated, the race driven on the bare seat with the
sweep invoked at the exited-not-yet-settled point). Weakness: its "first exit at once while a
sibling runs" leg passes at the BASE too (≤ `POLL_INTERVAL` delay only) — a both-arms pin.

**The probe is a NEGATIVE reference on one point (found by bisection this session):** its
MANAGER half hangs the LIVE legs of `test/architect_loop_test.rb` (outside both fences).
Measured: base = the file runs 38 clean in ~3 s, the cadence live leg alone in **1 s**;
probe `loop.rb`+`hooks.rb` only → that leg passes; probe `manager.rb` (alone or with the
loop half) → it never returns (**150 s** timeout; three different live legs hang under four
seeds). TracePoint (no file edited): at the base the watcher armed by `spawn_run` on the
driver run's own reactor (the harness's `Async do |root| root.async { agent.run }.wait end`
background thread) makes its pass and calls `settle_run` on its own fiber; at the probe tip
the watcher makes exactly ONE pass, arms one reader (`arm_exit_reader` once), and is never
resumed — the child process exits after finishing its work ("toy spec complete: digest
written" on its stdout), `status.json` stays `running`, no `result.json`, no notify, no
wake. That run reactor completes when the run ends and takes its transient tasks with it (the
I107 post-reactor seat): the base's in-fiber sequential wait completed the settle inside its
pass, the probe's reader → `exits.push` → parked-watcher handoff needs a further scheduling
hop. The probe's own `subagents_test.rb` legs never exercise this seat. This became
Specification **M8** + AC3's proof + OQ-4. The probe was NOT fixed (the task allows "only as
needed to rehearse the gates" — every gate's own leg rehearses GREEN at the tip without it).

Technique note: instrumenting `manager.rb` by EDITING it is invalid here — even a harmless
appended line at the base made the same live leg hang (two runs). Use `TracePoint` from a
`-r` script (`tmp/i124/tp.rb`).

**(3) Other scratch under `tmp/i124/`:** only `wt/` existed. Created this session:
`probe.diff` / `probe-lib.diff` / `probe-test.diff` (the full diff), `grounds.md`,
`specification.md`, `acceptance-head.md` / `acceptance-tail.md` / `acceptance.md` (the
assembled AC section; the tail is the two carried gates extracted from the I123 arch file),
`gates/*.sh` (each gate's `cmd`, run by hand), `gates/out-tip/` (per-gate outputs at the
probe tip), `scope-arms.log`, `rungates.sh`, `build-prompt.rb` (the prompt assembler),
`template-i123.txt` (the operating-rules template), `prompt-loop.md`, `prompt-manager.md`,
`tp.rb`, `rehearse-1.out`, and the bisection/transcript captures (`i124-*.txt`). All
disposable scratch; nothing committed.

## 1. The frozen iteration (state at handoff)

- Iteration `subagent-notify-delivery` (ordinal 124), arch file
  `architecture/I124-subagent-notify-delivery.md`. Section commits: `b7f86bd` grounds →
  `a5a869c` specification → `8a51a8c` acceptance criteria → the audit refinement `d4330f8`
  grounds / `68ab654` specification / `ff1ceaa` acceptance criteria (M8 + OQ-4 + the
  lineage-fact correction). **Freeze SHA `ff1ceaaad0cee15ca4645cab9867d45acb2b7bab`**
  (`ba6db1f…` is NOT it — that is the repo base), recorded by `ee712a4`.
- Frozen region verified byte-identical to `ff1ceaa` after the prompt recordings
  (`git diff ff1ceaa HEAD -- architecture/I124-…md`: the only deletions are the four
  Builder Prompt template comment lines; everything through the ```gates block's closing
  fence at line 588 is unchanged; `## Builder Prompt` begins at line 590).
- TWO lanes, repo tart, fences DISJOINT (frozen, exactly the ENTRY's): `loop` 6 paths
  (`lib/tart/agent/loop.rb`, `lib/tart/hooks.rb`, `test/agent_loop_test.rb`,
  `test/hooks_test.rb`, `test/subagents_wake_wiring_test.rb`, `test/subagents_e2e_test.rb`)
  + `manager` 3 paths (`lib/tart/subagents/manager.rb`, `test/subagents_test.rb`,
  `test/subagent_box_test.rb`). Base `main` @ `ba6db1f`. **NO PUSH.**
- `architect verify subagent-notify-delivery` pre-dispatch is NOT vacuous for this
  iteration: it attempts lane materialization and **REFUSED** — "repos/tart has diverged:
  main (ba6db1f2) and project/pi-1.6-merge (2501d4ff) each hold commits the other lacks
  (main ahead by 17, project/pi-1.6-merge ahead by 13)". Nothing was materialized (no
  `build/I124-*` worktree, no `lane/I124-*` branch; `space.yaml` clean after the freeze
  commit). See §7 (driver).

## 2. The rehearsal stamp (fresh, in the freeze commit)

- **`build/rehearse/I124-subagent-notify-delivery-20261208T005055.971277.md` = 4 GREEN /
  3 RED** at the base (`repos/tart @ ba6db1f` clean, the rehearsal seat) — the designed
  vector exactly. RED, each on its declared discriminator (read in the transcript):
  `loop-run-end-drain` "Hooks has no non-draining next-turn peek (base RED class)";
  `manager-owned-settle` "reap_run does not refuse an owned record UP FRONT (its first
  statement must route an owned record to reconcile_run)"; `manager-watcher-queue` "the
  per-pass read_tasks fan-out survives (the sequential sibling wait's vehicle — tripwire)".
  GREEN on the four guards: `notify-contract`, `scope` (`SCOPE_OK lane=union delta_files=0`),
  `suite-par` (**CACHE_MISS**, `SUITE_PAR_OK arm=subagent-notify-delivery runs=1857`,
  wall 43 s, count-agnostic), `seam-bench` (`SEAM_BENCH_SENTINEL`). Zero BROKEN/EMPTY.
- space.yaml carries `rehearsal.gates_digest 032f88975432dbe5ef117a6ccb8e38e9025f5cd3726e9fa58888ed9b2d680ec9
  @ 2026-12-08T00:50:55-07:00`.
- Scope-asymmetry advisory (rehearse's analyzer, reports only):
  `manager-owned-settle`'s presence grep ("Marked run failed by stale-run
  reconciliation.") also matches `test/subagents_health_test.rb` and
  `test/subagents_session_ownership_test.rb` — both pin the NON-OWNED path's text and stay
  green untouched; no lane needs to "fix" them. Twelve grep invocations "not analyzed"
  (pipeline / no path operand / `grep -v`) — the standing advisory-noise class.

## 3. The gates (7, frozen; names for the judge)

`loop-run-end-drain` (AC1), `manager-owned-settle` (AC2), `manager-watcher-queue` (AC3),
`notify-contract` (AC4), `scope` + `suite-par` + `seam-bench` (AC5).

- **`scope` is GENERATED from the ```lanes block** (the I32 carry-in): it parses the arch
  file's block at run time (`ruby -ryaml`, absolute path — runs from any seat), selects the
  fence from the branch name (`lane/*-loop` / `lane/*-manager`; any other seat = the union),
  and checks the delta vs `ba6db1f` = `git diff --name-only --no-renames` + untracked
  (`git status --porcelain -uall`), `t[0-9]*cache/*` excluded. No fence is hand-written
  anywhere in the file outside the ```lanes block.
- **`suite-par` / `seam-bench` are carried from the I123 frozen fence** with the era swap
  only (`t123cache`→`t124cache`, `T123_CACHE`→`T124_CACHE`, `arm=subagent-notify-delivery`,
  the two header lines).
- NOT carried: `wire-golden`, `oracle-pins` (decision §6).

**At the synthetic tip (the probe, hand-run with each gate's `cmd` under `/bin/sh` from
`tmp/i124/wt`, `tmp/i124/gates/out-tip/log.txt`):** `scope` GREEN (`lane=union
delta_files=6`, 1 s), `seam-bench` GREEN (17 s), `loop-run-end-drain` GREEN
(`LOOP_RUN_END_DRAIN_OK guard=@in_run_kept peek=pure busy_shapes=3 fifo=exactly_once
idle=no_request`, 19 s), `manager-watcher-queue` GREEN (9 s), `manager-owned-settle` GREEN
(`REAP_RUN_REFUSES_UP_FRONT first_statement=return reconcile_run(record) if record[:owned]`,
73 s). `notify-contract` **RED by timeout at the tip** (ec=124 after 360 s: the byte-identity
legs print `NOTIFY_BUILDER_OK … settle_order=notify<broadcast<close`, then
`test/architect_loop_test.rb` hangs — §0's lost-settle). `suite-par` was NOT run at the tip
(the same hang would stall it; not a gate fault).

## 4. Verification commands actually used this session (exact, tested)

- Rehearsal: `architect rehearse subagent-notify-delivery` (transcript path in §2).
- Freeze: `architect freeze subagent-notify-delivery` (after `export
  SSH_AUTH_SOCK=/Users/eric/.ssh/agent/agent.sock`).
- Per-file cold: `env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/<f>_test.rb`
  — base counts: `agent_loop` 77/390, `hooks` 18/45, `subagents` 44/335, `subagent_box`
  30/128, `subagents_wake_wiring` 6/155, `subagents_e2e` 12/264, `loop` 15/28,
  `session_succession` 10/180, `subagents_health` 11/104, `architect_loop` 38/541. Name
  filter form: `… test/<f>_test.rb -n "/name_a|name_b/"`.
- A single leg bounded (the live legs hang at the reference arm — bound every run):
  `timeout 120 env -u BUNDLE_GEMFILE TERM=xterm-256color COLORTERM=truecolor bundle exec ruby -Ilib -Itest test/architect_loop_test.rb`.
- Read-only tracing (never edit `lib/`): `TP_TAG=x env -u BUNDLE_GEMFILE … bundle exec ruby -r<path>/tp.rb -Ilib -Itest test/…`
  with `TracePoint.new(:call)` filtered on `subagents/manager.rb` method ids.
- Gate hand-runs at a synthetic tip: extract each gate's `cmd` from the ```gates block
  (`YAML.safe_load` of the fenced text) to `<id>.sh`, then `( cd <worktree> && /bin/sh <id>.sh )`
  bounded by the gate's frozen `timeout`.
- Scope arms (`tmp/i124/scope-arms.log`, scratch branches `lane/I124-…-loop|manager`
  created and deleted, never committed): in-fence uncommitted tracked → PASS; cross-lane
  file → FAIL (`delta outside the lane 'loop' fence: test/subagents_test.rb`); must-not
  file → FAIL (`lib/tart/wake.rb`); untracked out-of-fence → FAIL (`lib/tart/wake2.rb`);
  untracked `t124cache/a.log` → ignored; staged rename → FAIL on the new path; per-lane
  `manager` + loop's files → FAIL; in-fence delete → PASS by scope (the floor gates catch it).

## 5. Repo seams measured this session (at `ba6db1f`)

- `lib/tart/agent/loop.rb`: `@in_run` :389/:400; `wake` :253-272; `run_loop` :471 (drain
  arm :500-501, exit check :511-512); `request_manual_compaction` :444; the post-run
  compaction call :555; `add_user_message` :939; `drain_next_turn_messages` :958;
  `context_usage` :285.
- `lib/tart/hooks.rb`: `@next_turn = []` :41 — **no mutex** (a same-reactor Array since
  I107); `send_next_turn` :114-118; `pending_next_turn` :121-125 (the only drain).
- `lib/tart/subagents/manager.rb`: `POLL_INTERVAL` :71; spawn record :284; `drain` :466;
  `reconcile_outstanding` :482; `wait_state_change` :448 (parks on `@ready`); `exited?`
  :960; `settle_run` :978-1040 (notify :1032, broadcast :1035, pipe close :1037; the file
  holds no Ruby Mutex — the guarantee is the absence of a suspension point);
  `reconcile_run` :1047/:1048; `close_exit_pipe` :1065; `ensure_watcher` :1080 (callers:
  spawn :330, `drain` :467 only); `watch_loop` :1088-1150; `sweep_home` :1236/:1254;
  `reap_run` :1271; `reap_dead_repair` :1354; `disk_find` :1441; `notify_completion`
  :1475; `kick_wake` :1492; `box_sweep` :1549. `Thread.new` 0; `read_tasks` 4.
- `NOTIFY_CUSTOM_TYPE = "subagent-notify"` → `lib/tart/subagents.rb:38` (outside both
  fences). The `send_next_turn` producers: `manager.rb:1483` (notify),
  `supervisor.rb:615` (the request custom type), `architect_loop.rb:706` (the playbook
  re-send on `:compaction`), `memory.rb:65` — all ride the run-end drain (A5).
- `test/support/mock_llm_server.rb#take_spec`: an exhausted / unmatched script answers an
  EMPTY assistant message (no park, no error).
- async 2.46.0: `Sync { Async::Queue.new.pop(timeout: 0.1) }` → nil after 0.10 s (verified).
- Line-cite drift vs the ENTRY (content-correct, the I39 ACCEPT precedent): `drain_next_turn_messages` :958 (ENTRY :950-976),
  `box_sweep` :1549 (ENTRY :1546), `settle_run` :978-1040 (ENTRY :978-1040 ✓).
- `main` @ `ba6db1f` carries the I110–I123 content under new SHAs (PR #42 "land-stack-chain"):
  the I123 integrate SHAs are not ancestors; `main` vs `project/pi-1.6-merge` diverge 17 / 13.

## 6. Decisions taken this session (one line each)

- Leg NAMES frozen as contract (gates filter by name) — the ENTRY's "proven cold for all
  three busy shapes" needs stable handles; the bodies stay the builder's (OQ-1 for the peek name).
- OQ-2: "first EOF at once" proven by armed-once/no-leak + structural tripwires, not a
  latency bound — a single-run bound cannot discriminate the base deterministically.
- `scope` generated from the ```lanes block and GREEN-at-base by design (a declared guard) —
  its arms were exercised by hand (§4).
- `wire-golden` / `oracle-pins` not carried — literals measured on the pre-landing lineage,
  not re-measured at this base; no lane touches the wire, tool schemas or the recorder; the
  plan's C3 names the parallel suite, the seam bench and scope (OQ-3).
- The probe NOT fixed for the lost-settle — every gate's own leg rehearses GREEN at the tip;
  the defect is specified (M8), proven by untouched suites, and handed to the lane (OQ-4).
- The Grounds' first-commit claim "main does not carry I110–I123" was WRONG and was corrected
  pre-freeze (`d4330f8`).
- Frozen sections rewritten three times pre-freeze (allowed; the stamp was taken after the
  last edit); zero edits after freeze.

## 7. Named scope findings / PHASE 0 items for the driver and the judge

1. **Provision refuses with the defaults.** `architect verify` (pre-dispatch) tried to
   materialize and refused: main and `project/pi-1.6-merge` have diverged (17 / 13). The
   plan's base is `main` @ `ba6db1f` and its integrate target is
   `project/subagent-notify-delivery` (space.yaml's project default is
   `integration_branch: project/pi-1.6-merge`). `architect provision` documents `--base=REF`
   ("skips the sync and cuts exactly the given ref") and `--into=BRANCH`; the driver decides
   the exact invocation — this session never provisioned.
2. **The reference arm's manager half is a negative reference** (lost settle in the
   post-reactor seat, §0). Lane `manager` must prove `test/architect_loop_test.rb` 38 clean
   untouched. If the builder reports that the fix needs a file outside its fence, that is a
   BLOCKED for the judge to rule on (the I83/I87/I105/I109 bounds-override precedent) — the
   ENTRY's fences were left exactly as stated.
3. The scope-asymmetry advisory on `manager-owned-settle`'s text grep (§2) — not a scope defect.
4. At a lane seat the OTHER lane's gate is RED by construction (both prompts say so).

## 8. Builder Prompt provenance

- Assembled programmatically by `tmp/i124/build-prompt.rb <lane>` from the FROZEN arch file
  (HEAD `ee712a4`; frozen region = `ff1ceaa`): the Specification (from `## Objective` to
  `## Acceptance Criteria`), the AC prose, and the gates (the lane's own first, then the
  shared four) are spliced by heading-delimited line ranges and re-extracted from the
  finished prompt for a byte-exact diff-verify (`regions=8` loop / `9` manager,
  `diff-verify=BYTE_EXACT`). The operating-rules template is the I123 prompt's verbatim
  (`architecture/I123-pr34-review-fixes.md`, 58 lines == `tmp/i123/phase-rules.md` 1-59
  modulo the trailing blank). The "May touch" / "Must NOT touch" fences are read from the
  ```lanes block; the intros, ground rules, measured facts, hazards, verification and
  rulings are hand-written lane text.
- Lane `loop`: scratch `tmp/i124/prompt-loop.md` (651 lines, sha256
  `a750c414b803da637cd7a9edddc9a5899bf9cc3342418eeb84c308a7203b7086`) → copied
  byte-for-byte (`cmp` clean) to `build/I124-subagent-notify-delivery-loop/prompt.md` →
  recorded **`6ed0f74`**.
- Lane `manager`: scratch `tmp/i124/prompt-manager.md` (701 lines, sha256
  `4b4e515a675b9c6732536651f66c4c79933488b354e49a9c929e5cbcd7b51558`) → copied
  byte-for-byte to `build/I124-subagent-notify-delivery-manager/prompt.md` → recorded
  **`a97c725`**.
- Scratch report paths the prompts name:
  `build/I124-subagent-notify-delivery-<lane>/report.md`.

## 9. House conventions carried (binding for the next spec)

- ALL I123 digest conventions stand (PARALLEL-ONLY suite; count is a FINDING; `t<NN>cache/`
  disposable; programmatic prompt assembly; the agent socket before any committing CLI
  step; builders never commit; judge against the CONTRACT; re-prove lane-seat reds at the
  canonical seat).
- The ```lanes block is the single source of truth: generate the scope gate from it.
- The scope gate must measure the UNCOMMITTED delta (`git diff --no-renames BASE` + untracked
  `-uall`) — builders never commit, so HEAD == base at a lane seat.
- Do not instrument `lib/` by editing it in live-child harnesses — use TracePoint.
- Bound every run of a live-child leg (`test/architect_loop_test.rb`) with `timeout`.
- This session's prompt template source: the previous iteration's recorded prompt (there is
  no template file in the gem); carry it forward byte-verbatim.

## 10. Known unknowns

- Whether lane `manager` can satisfy M8 inside its fence — the reference arm cannot; the
  builder's PHASE 0 will say; the judge rules on a bounds override if BLOCKED.
- `suite-par` at the probe tip: not run (the tip's live-leg hang would stall it). The
  delivered arms' suite counts: loop seat expected ≈ 1857 + 8 = 1865 (a FINDING), manager
  seat ≈ +5.
- Whether `wire-golden`'s literals hold at `ba6db1f` — unmeasured.
- `t124cache/` exists at the canonical seat from the rehearsal (CACHE_MISS → now warm for
  the same key).
- The C4 live-run oracle (≥5 async children with siblings in flight) was not attempted —
  not feasible in the loop; the post-landing follow-up 1 (`classify.py`) closes it.
- The probe worktree `tmp/i124/wt` + branch `probe/I124-subagent-notify-delivery` remain
  (LOCAL, uncommitted delta) — tear down POST-INTEGRATION; `tmp/i124/wt-base` was removed
  this session.

## 11. Open questions for the judge (frozen in the Grounds)

- OQ-1 the frozen peek name `Hooks#next_turn_pending?`; OQ-2 the armed-once + tripwire proof
  instead of a latency bound; OQ-3 `wire-golden` / `oracle-pins` not carried; OQ-4 the
  negative reference arm and the fences standing as the ENTRY states them.
