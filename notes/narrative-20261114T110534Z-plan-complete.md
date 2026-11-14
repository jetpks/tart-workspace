# tart loop-parity: plan complete, both lanes landed (2026-11-14T11:05Z)

## Where this fits

This space is the long-running pi→tart port program: making tart (the Ruby CLI in
`repos/tart`) a first-class host for architect loops, which until now only worked
well when driven from pi. The 2026-11-13 evidence was embarrassing: a tart-driven
session in the knowledge-builder space reached for the old detached
`architect dispatch` CLI 31 times and improvised "sleep 900 seconds, then probe"
polling subagents, because it simply had no completion-wake source. The owner
locked five rulings on 2026-11-14 — driver mode built NATIVELY into tart on the
I47 hooks seam (no TS, no extension host), the `architect dispatch` fallback
untouched, role agents under `.tart/agents` only ("I don't like pretending tart
is pi"), looplog visibility into tart records as mandatory first-class scope, and
the knowledge-builder loop itself as the eventual live-fire guinea pig. The plan
(`notes/plan-20261114T052738Z-tart-loop-parity.md`) was a single-entry plan: one
iteration, I95 `loop-parity`, two disjoint lanes in two repos.

## What happened

The iteration ran to plan-complete with verdict CONTINUE (recorded `8c36c86`),
both lanes integrated into `project/loop-parity` branches (tart `0e56007`,
space-architect `efa89e6`). The full completion report is
`notes/report-20261114T110534Z-loop-parity.md`; the contract is
`architecture/I95-loop-parity.md`.

**Lane A — native driver mode in tart.** The builder shipped a 686-line module
(`lib/tart/architect_loop.rb`) on the I47 seam, carrying the pi reference
implementation's playbook, `/loop` command plus `architect_loop` and
`architect_compact` tools (two surfaces, one code path), per-space role-agent
writing to `.tart/agents` only, and spawn-contract validation. It is default-off,
so the base suite moved no settled byte. Proof was not paper: three real live-fire
legs drove actual `bin/tart -p` role children through the real KernelBridge,
including a full escalation round trip and playbook carry through compaction. The
folded-in environment audit came back **clean** — `SSH_AUTH_SOCK` inherits
verbatim into live-pty children, so the KB space's house workaround had no defect
behind it and no cure arm was needed.

**Lane B — looplog reads tart records.** The gem's `architect looplog` now reads
tart run records (status.json law plus slug sessions) through the existing shared
renderer via a drain-level adapter, with six new pins on heredoc fixtures of real
corpus. The pi side is byte-untouched. One escalation fired during the lane —
where fixtures live, against the anchored gem-scope gate — and the owner ruled
A (heredoc fixtures), which the judge then adjudicated as ruled. The plan-time
oddity "I94 absent from looplog" was resolved honestly: it did not reproduce;
subagent-driven runs ARE tracked, and the original observation was a follow-mode
window artifact, not a broken record law.

**Verdict.** The judge verified 8/8 with an empty frozen diff, gates cold ×3:
tart 1573 runs / 0 failures / 0 errors / exactly 5 skips (above the 1547 base),
gem 714 / 0 / 0 / 0 (above its 708 base). All twelve acceptance criteria PASS;
AC10 carries a MODIFY note on the cacheRead slot — the usage table's cache-read
slot is filled by `cache_write_tokens` because real-corpus cache-read numbers are
uniformly zero, and the correction rides an existing open follow-up rather than
blocking the landing.

## On course?

Exactly on course. The spec froze first-try after rehearsal caught two
pre-freeze defects (a sha typo, a bash-3.2 parse failure), both lanes completed
without scope drift, the single escalation was resolved by ruling rather than
improvisation, and integration verified 10/10 gates green at the merged branches.
Nothing in the plan's intent was renegotiated.

## What's next (owner-paced, outside the loop)

1. Tag-driven release of the space-architect gem (the `project/loop-parity`
   branch holds the code).
2. `architect install` refresh — the loop itself still runs on 9.9.1.
3. The real test: resume the knowledge-builder plan
   (`notes/plan-20261111T051504Z-kb-foundation.md`, I04 mid-flight) driven FROM
   tart under native driver mode. Parity is real iff it reaches verdict +
   landing with real wakes and zero poll-probes.
4. Owner interactive test-drive. Open follow-up: the looplog ✓-line cache-read
   slot if tart's real cache-read numbers should ever display.

Residuals on record: the cacheRead slot correction, the `(session)` arm showing
historical "hi" chats under slug dirs (ratified default), and the owner's
pre-existing cosmetic residue in `repos/tart` (`t90amp/`, modified Gemfile.lock).
