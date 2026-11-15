# Plan — supervisor-ask-delivery + session-succession (two entries: cure the foreground ask hang; port pi's succession chain)

Operator plan 2026-11-15. Repo in scope: **tart** (`repos/tart`, one lane `core`
per entry, driven sequentially — ENTRY 2 bases on ENTRY 1's integrated tip).

Standing context the spec needs:

- ENTRY 1's base is **main @ `8a9d1e1`** (PR #24 merged — I97+I98+I99 landed;
  provision the SHA, not the ref). ENTRY 2 provisions on ENTRY 1's landing.
- The defect chain for ENTRY 1 is captured in `new_problems.md` § "sunday
  november 15, 2026 13:08 mst" (committed `c68bda6`, rulings `45e5ddf` +
  `a842fef`) with tart file:line cites and the pi 0.88.1 oracle cites.
- **Oracle version discipline**: the installed pi-subagents moved 0.79.1 →
  0.88.1 mid-day 2026-11-15. Every spec re-verifies oracle cites against the
  installed tree at `~/.pi/agent/npm/node_modules/pi-subagents/` and RECORDS
  the version it read (the I99 precedent).
- Post-landing follow-ups this plan deliberately EXCLUDES (named so they
  aren't lost): mid-call ask injection into blocking tool calls (owner-punted
  — pi's own concession; no new mid-turn machinery), runs-root relocation
  (owner-punted), pre-I99 orphan disk leak (owner-routed oh-well; unstamped
  dirs stay tolerated, never rewritten).
- Verification gate (house bar, both entries): `TERM=xterm-256color
  COLORTERM=truecolor bundle exec rake`; standalone `bundle exec ruby -Itest
  test/<file>.rb`. House conventions per the I99 spec digest
  (`notes/spec-digest-20261115T203325Z-subagent-session-ownership.md`) —
  itemize-and-defend, /bin/sh no `set -e`, sentinel echo + stdout_match,
  two-arm absent/delivered gates with the absent arm RUNNING the defect
  shape, mktemp-only gate scratch, builders never commit.
- Standing role routing applies (architect.yaml): spec/judge
  `zai/glm-5.3:high`, builder `zai/glm-5.3-flash:high`, narrator
  `zai/glm-5.3-flash:low`.

## ENTRY 1 — iteration `supervisor-ask-delivery` (repo: tart, 1 lane)

**Objective.** Cure the foreground `contact_supervisor` hang: a foreground
(sync tool-call) child's ask mid-run surfaces NOTHING today — the parent loop
is blocked in the subagent tool call awaiting that very child, `Hooks#send_next_turn`
is queue-only, and `Loop#wake` no-ops while a run is in flight (I48), so the
ask drains only after Escape + a new user message, and the child otherwise
rides the full 10-minute ask deadline
(`DEFAULT_ASK_TIMEOUT_MS = 600_000`, `lib/tart/subagents/supervisor.rb:57`).
Scope per the owner's two rulings (commit `45e5ddf`, amendment `a842fef`):

1. **The blocked-parent valve** (pi's real answer to this shape): when the
   parent is blocked in a foreground subagent tool call awaiting the asking
   child, the ask receives an immediate deterministic auto-reply so the child
   reports the blocker and proceeds — it NEVER silently hangs to the
   deadline. Oracle: `src/intercom/native-supervisor-channel.js:809-823`
   (0.88.1) — the auto tool-error reply with the "Supervisor unavailable…"
   posture.
2. **Foreground attention marks**: the box surfaces the asking child as
   needing-attention with the asking tool visible, so a human SEES the ask
   event even when the valve auto-answers it (why did the child report
   "supervisor unavailable"? — because it asked). Oracle:
   `markForegroundSupervisorAttention` (:389-403, called :839/:877) — the
   remembered foreground child gets `needs_attention` / `currentTool =
   contact_supervisor` with request timestamps; the clear is skipped while
   another `expectsReply` request is pending for the same run.

**Mid-call injection is PUNTED** (owner ruling): no new machinery steers asks
into blocking tool calls. Delivery at natural turn boundaries where the loop
law already permits it stays as-is.

**Grounds to read.** `new_problems.md` § 2026-11-15 13:08 MST (the verified
defect chain with cites); oracle 0.88.1 `src/intercom/native-supervisor-channel.js`
(the request-poll block ~:790-:880 + `markForegroundSupervisorAttention`
:389-403); tart seams: `lib/tart/subagents/supervisor.rb` (the surface path,
ask deadline, I99's `scan_requests`/`discover_request` guards),
`lib/tart/hooks.rb:115` (`send_next_turn` — queue-only), `lib/tart/agent/loop.rb`
(the I48 wake law + `running?`), `lib/tart/subagents/manager.rb` (:590 the
foreground blocking wait; `box_snapshot` + the `attention` fact :1123-1124;
I99's `session_owner_id`), `lib/tart/render/subagent_box.rb` (the row law —
what the attention fact renders today), `lib/tart/render/chat.rb:1875-:1947`
(the render seam). Prior digests: I99 (session ownership), I79 (the box).

**Acceptance direction (spec refines into frozen AC).** (1) A foreground
child's ask while the parent is blocked awaiting IT receives the valve reply
within a small measured bound — never the deadline, never a silent hang;
(2) the box marks the asking foreground child (attention + the asking tool
visible) at ask time, and the mark clears when the ask resolves (valve reply
or otherwise), with the pi pending-skip posture respected; (3) async asks
are unaffected (the standing wake path, unchanged bytes where untouched);
(4) the valve reply's bytes are pinned (pi's message adapted to tart's voice
or verbatim — spec decides and records why); (5) the hermetic proof covers
both arms: at base the ask hangs (absent arm runs the defect shape with a
bounded probe), delivered it answers + marks; (6) I99 ownership scoping and
all standing pins hold (foreign/unstamped invisible; suite floor grows by
exactly the declared pins).

**Constraints.** Touch set is the supervisor/manager seam as proven plus
tests; `lib/tart/render/subagent_box.rb` changes only if the Manager seam
provably cannot carry the marks (itemize-and-defend, the I99 precedent);
`lib/tart/render/chat.rb` same discipline; I96 SafeExecute / I97 schema seam
/ I98 chat.rb belt byte-intact; status.json keys additive-only at most; no
new threads; no mid-call injection machinery (punted). The ask deadline
itself (10 min) stays — the valve makes it unreachable for this shape, it
is not shortened.

## ENTRY 2 — iteration `session-succession` (repo: tart, 1 lane)

**Objective.** Port pi's session-succession chain: a session REPLACED in the
same process (tart's `/new` or resume path — the spec grounds the exact
replacement seam) re-owns its predecessors' async runs, so the operator
replacing a session does not strand its own running children as foreign
orphans (today's I99 D7 posture: a resumed/replaced parent inherits nothing).
A fresh startup still inherits nothing (D7's crash-recovery default stands).
This is pi-parity work: the oracle exists and tart deliberately deferred it.

**Grounds to read.** Oracle 0.88.1 `src/shared/session-succession.js` (the
whole file: the `Symbol.for` registry, `recordSessionReplacement` /
`recordSessionStart` / `keepSessionWork` / `releaseSessionWork`, the
MAX_INHERITED_SESSIONS = 8 / MAX_RECORDED_SESSIONS = 64 bounds, the
resume-back-and-forth de-dup law); `src/runs/shared/run-ownership.js`
(`ownerSessionIds` = self + inherited chain — the owner-SET consult); the
record event sites `src/extension/index.js:902-905` (startup vs replacement)
and `src/extension/session-switch.js:129` (`keepSessionWork` — the operator
switches away and CHOOSES to leave work: the successor inherits nothing);
consumers `src/intercom/native-supervisor-channel.js:372`,
`src/runs/background/result-delivery-ownership.js:35`,
`src/runs/foreground/subagent-executor.js:327`. Tart seams: I99's
`Manager#session_owner_id` (D2's memoized seat — this entry widens the
owned test to an owner SET: current + predecessors replaced in-process),
the I99 admission guards (`sweep_home`, `disk_find`, the channel's
`scan_requests`/`discover_request`), `lib/tart/subagents/manager.rb`
(`parent_session_id` :447, I74); tart's session replacement events (where
`/new` and resume mint or reuse recorder ids — the spec grounds this from
`lib/tart/agent/session.rb` + the TUI's session lifecycle); the I99 spec
digest + arch file (D2/D7/D6 language anticipating exactly this port).

**Acceptance direction (spec refines into frozen AC).** (1) After an
in-process session replacement, the successor's box/fleet/targeted surfaces
see the predecessor's stamped runs as owned (listed, steerable, stoppable,
result-readable); (2) a fresh startup inherits nothing — foreign/unstamped
tolerance byte-identical to I99; (3) the keep-work posture is honored (an
operator-declared "leave work behind" replacement inherits nothing —
tart's UX surface for the declaration is a spec decision with recorded
reason; minimal is acceptable, absent is not silently); (4) chain bounds
and the back-and-forth de-dup law port faithfully (8/64 or tart-idiomatic
equivalents, reasoned); (5) the stamp key/vocabulary is unchanged
(`sessionId` = recorder id; D1 stands) — succession widens WHO owns, not
HOW runs are stamped; (6) hermetic proofs for both arms (replaced-in-process
re-owns; fresh start does not) and the I99 pins hold.

**Constraints.** Touch set is the manager identity/ownership seam plus
tests; the succession registry is in-process state (pi's own posture — the
chain lives in the host, not on disk); no on-disk chain persistence (that
would be session-continuity-at-a-distance, a different feature — out of
scope); I96/I97/I98 frozen surfaces byte-intact; status.json keys
additive-only at most; no new threads.
