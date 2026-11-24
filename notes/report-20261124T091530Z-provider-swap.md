# Completion report — provider-swap plan (2026-11-24T09:15Z)

The provider-swap plan (`notes/plan-20261124T072500Z-provider-swap.md`,
commit `e0bade3`) is COMPLETE: 3 of 3 entries landed CONTINUE on
`project/pi-1.6-merge`, NO PUSH (origin untouched; the owner lands the PR).
Launched 2026-11-24 from this tart session in driver mode (the
`architect_loop` tool absent from the session's toolset — the playbook
installed manually from the extension's composer, the deviation ENTRY 2
now makes dead).

## Iterations

| # | Iteration | Verdict | Integrated | Child runs (spec/builder/judge) |
|---|---|---|---|---|
| I120 | provider-swap (ENTRY 1) | CONTINUE, 8/8 AC (verdict `3dcedad`) | `a3bea816` | 01a20c71 / 01a20c98 / 01a20c9c |
| I121 | loop-default-on (ENTRY 2) | CONTINUE, 7/7 AC (verdict `9d6798b`) | `82eec00` | 01a20ca1 / 01a20cab / 01a20caf |
| I122 | mcp-streamable-http (ENTRY 3) | CONTINUE, 5/5 AC (verdict `e2e9374`) | `502e4c2` | 01a20cb4 / 01a20ccf / 01a20cd1 |

Suite trajectory: 1795 (I119 base) → 1822 → 1829 → 1845 runs, 0F/0E/5S at
every integrated tip; wire-golden BODY `d7bb1b19…` + TOOLS `af3bf2d7…` EXACT
at every canonical-seat re-prove. All probe arms torn down post-integration
(I120 `6154bb5`, I121 `0239a73`, I122 `2119a43` — plus the I119-era probe
`bbf5549` found un-retired and cleaned).

## What landed

- **I120** — the reported bug fixed: the provider-keyed `Tart::Endpoints`
  registry (NEW `lib/tart/endpoints.rb`); a cross-provider `/model` switch
  routes to the target provider with its key (refusal = error row, never a
  half-switch); pinned subagent children resolve their own provider at
  their own boot; unpinned children follow the parent's LIVE pair;
  compaction follows the swap; `/new` keeps the current pair (owner-
  sanctioned deviation — pi's `newSession` re-resolves the saved default;
  addendum `a50c1f5`); the I49 child-env `@endpoint` fallback tier and
  `Manager#endpoint` deleted; identity env tier boot-only.
- **I121** — the architect-loop surface (I95's `/loop` command +
  `architect_loop` tool + builder guard + `.tart/agents` generation) ON BY
  DEFAULT (the I70 flip shape); settings/env override both directions; the
  stale generated role files self-heal at the next default session start;
  print boot never registers.
- **I122** — the Streamable HTTP MCP transport (pi-oracle-ported, 13
  transport + 3 launcher pins, stdio byte-held) + the never-raise boot law
  at BOTH boots (the owner's recorded `prod-mcp-gw` ConfigError crash
  becomes a named warn; the print boot's default-kwarg crash class covered
  too).

## Driver rulings this plan (supersessions, all itemized)

1. `/new` current-pair carryover reclassified as an owner-sanctioned
   deviation (pi parity premise FALSE; addendum `a50c1f5`).
2. ENTRY 3 scope split (D): the interactive-boot reactor seat deferred —
   option (A) measured DEAD (`Core::Loop#run`'s blocking `Async` wrapper
   under an ambient scheduler = instant session exit); the follow-up entry
   **`mcp-boot-reactor`** named and moved next-up (addendum `31d7f28`).

## Backlog / follow-ups recorded at verdict-landed

- **`mcp-boot-reactor`** (next-up): MCP connects at every boot — the
  kernel reactor-seat re-seating OR the MCP-private-thread shape (the
  Client await path measured Thread::Queue-safe scheduler-free). Until it
  lands, MCP servers (stdio AND HTTP) warn-and-skip at every boot seat.
- **`model-change-recording`**: pi's `model_change` session entries +
  resume restore (also absorbs the I120 menu-only listing residual).
- Owner checkpoints (outside the loop): land the PR (8 commits ahead of
  origin); the I121 test-drive — launch a fresh default tart session and
  try `/loop`; `prod-mcp-gw` may return to `~/.tart/mcp.json` now (named
  warn, no crash).

## Narration

plan-complete narration spawned (kind `plan-complete`, absorbing I122's
verdict-landed per the back-to-back rule); I120/I121 verdict-landed
narrations landed earlier.
