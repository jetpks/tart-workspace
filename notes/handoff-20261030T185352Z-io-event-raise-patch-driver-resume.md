# Handoff — io-event-raise-patch driver resume (20261030T185352Z)

Supersedes `notes/handoff-20261030T184116Z-io-event-raise-patch.md` (that
note assumed a fresh **coordinator** resume; that role no longer exists).

## Architecture change (why this note exists)

space-architect 9.8.0 (landed with the 2026-10-30 pi restart) removed the
architect-coordinator role: `.pi/agents/architect-coordinator.md` is deleted
(role regen committed as `d83ba03`), and `architect_loop --from <plan>` now
installs the driver playbook into **the calling session** instead of
spawning a detached coordinator. The driving session IS the loop: it spawns
spec/builders/judge/narrator children, tends them via native async wakes,
and relays escalations one hop to the human.

## Exact resume point

Program: `notes/plan-20261030T181034Z-io-event-raise-patch.md` (2 ENTRYs,
ordering load-bearing: ENTRY 2 `raise-fix` must NOT start before ENTRY 1
`raise-mechanism` is judged).

**Iteration I91 `raise-mechanism`: SPEC COMPLETE AND FROZEN — skip the spec
step.**

- Freeze SHA `f64b2a4fd08a4c5939b5d97e3a8c51291dd8eeb6` (freeze-record
  `ec06fc2`, digest `0cf1e0b`; first-read
  `notes/spec-digest-20261030T183811Z-raise-mechanism.md`).
- Arch file `architecture/I91-raise-mechanism.md` — Laws 0–8, 7 ACs,
  frozen 8-gate t91 block, ONE lane `forensics` on repo io-event; touch
  `build/I91-raise-mechanism/scratch/**` + `build/I91-raise-mechanism/report.md`.
- Rehearsal stamp 3 GREEN / 5 RED — all five REDs are the declared
  absent-at-base deliverable legs (expected for investigate-only).
- Spec run `e6478f0f` (kimi-coding/k3:high) completed pre-restart;
  verdict PENDING in space.yaml.
- Space at `d83ba03`, tree clean. repos/io-event clean at `6cc4bfd`
  (upstream main, 1.22.3), zero tracked diff.

## Driver next steps (per the 9.8.0 playbook)

1. `architect_loop --from notes/plan-20261030T181034Z-io-event-raise-patch.md`
   — installs the playbook into the fresh session (compact as usual).
2. I91 spec frozen — go straight to `architect provision` for
   raise-mechanism's lanes.
3. Copy each lane prompt (paths named in the spec report) to
   `build/I91-raise-mechanism-<lane>/prompt.md`.
4. Spawn one architect-builder per lane — model `zai/glm-5.3-flash:high`,
   `timeoutMs 7200000`, cwd = lane worktree, task points at the prompt.md.
   Once every builder runs, narrate builders-settled (architect-narrator,
   `zai/glm-5.3-flash:low`, `timeoutMs 300000`).
5. Tend builders to completion; spawn architect-judge (`kimi-coding/k3:high`,
   `timeoutMs 7200000`, cwd = space root, task = judge raise-mechanism by
   id); narrate judge-settled; tend.
6. Verdict CONTINUE → spawn ENTRY 2 `raise-fix` spec, narrate
   verdict-landed, work it. KILL → narrate verdict-landed (integration
   result in hand), stop.
7. Compaction after every child launch; never sleep/poll; infra-death
   relaunch ONCE; timeout-death gets ONE replacement (larger timeoutMs,
   first task = audit inherited uncommitted diff); anything unexplainable →
   `notes/exception-<UTC>.md`, narrate exception, terminate.
8. Escalations land in the driving session: relay the child's question
   verbatim to the human with one triage line; steer the ruling back
   unchanged. No ruling available → `notes/escalation-<UTC>.md`, stop via
   exception path.

## Standing context (unchanged)

- io-event house mechanics: bundler via `gems.rb` (no root Gemfile),
  verification gate `bundle exec sus`, build `bundle exec bake build`;
  sus test style (`describe`/`with`/`it`, `let`), tabs,
  frozen_string_literal, MIT headers.
- ENTRY 1 investigate-only: zero tracked diff in repos/io-event; scratch
  under `build/I91-raise-mechanism/**`. ENTRY 2 tracked diff must be
  upstream-legible (no rig-specific code); rig assets under
  `build/I92-raise-fix/**`.
- Linux epoll leg via Apple `container` CLI; if it needs privileges or
  fails, escalate — never improvise host config changes.
- Tart pins stand until upstream merges AND releases: io-event 1.22.1 +
  I90 belt merge `48c34de` on `project/pi-port`.
- Owner-owed (outside the loop): file the upstream dossier issue
  (`build/I89-io-event-ab-forensics/scratch/upstream-dossier.md`); after
  ENTRY 2 lands, push fork branch `project/io-event-raise-patch` and open
  the PR (body template to `build/land/io-event-pr-body-<ts>.md`).
