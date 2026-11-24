# pi-port: provider-swap plan complete — three fixes land, plan closed (20261124T0916Z)

## Where you are

The pi-port space builds **tart**, a single-user Ruby re-implementation of the pi
coding harness that the owner runs as a daily driver — the point being software the
owner can read and fix line by line, with pi kept as the design oracle. The long
pi-1.6-repin plan closed yesterday; since then the space has been working the
three-entry owner plan `notes/plan-20261124T072500Z-provider-swap.md`, written
directly from the owner's live-run pain of 2026-11-23/24. That plan is now **complete**:
all three iterations were judged CONTINUE with every acceptance criterion passing,
all three integrated in sequence on the local branch `project/pi-1.6-merge`, and
nothing was pushed — the branch sits eight commits ahead of origin, and landing the
PR (base `main`, head `project/pi-1.6-merge`) is the owner's move, per the standing
disposition that only the owner lands PRs. The completion report with the
iteration table is `notes/report-20261124T091530Z-provider-swap.md`; each
iteration's judged record lives in `architecture/I120-provider-swap.md`,
`architecture/I121-loop-default-on.md`, and `architecture/I122-mcp-streamable-http.md`.
This narration covers the whole plan, absorbing the final iteration's verdict
(I122) under the one-narration rule.

## Beat one — I120: the mid-session provider switch works

The plan's namesake defect: boot on one provider, switch models mid-session with
`/model` to a different provider, and the next request posted the new model id to
the **boot** provider's endpoint with the **boot** provider's key — a 400 invalid
model. The root cause was that "the endpoint" was a session-lifetime fact, built
once at boot and cached or inherited by every consumer. The fix is a
provider-keyed endpoint registry (`lib/tart/endpoints.rb`) that everything now
derives from instead of caching: a cross-provider `/model` switch routes the wire,
compaction, and unpinned subagent children to the target provider with its key,
and a switch whose key can't resolve is refused with an error row before anything
half-applies. Pinned subagent children resolve their own provider at their own
boot, in both directions; `/new` keeps the model you switched to — honestly
recorded as an owner-sanctioned deviation, because re-checking the pi oracle
showed pi actually does the opposite. The suite grew from 1795 to 1822 green.

## Beat two — I121: the architect loop is on by default

tart has carried the full architect-loop driver-mode surface since I95 — the
`/loop` command, the `architect_loop` tool, the playbook install, the generated
role files under `.tart/agents/` — but gated default-off, so an architect session
inside tart had to install the playbook by hand, which is exactly what happened at
this plan's own launch. I121 flipped the gate, in the established I70 pattern: a
fresh default tart session now gets the loop natively, settings and env overrides
work in both directions, the print boot still never registers, and stale generated
agent files self-heal at the next session start (the generator was frozen as the
sole tart-side carrier of that freshness). The suite moved to 1829; the wire bytes
held through the flip.

## Beat three — I122: no mcp.json failure can kill a boot

The final entry fixed the owner's recorded crash: a `~/.tart/mcp.json` declaring a
streamable-HTTP MCP server (the production gateway "prod-mcp-gw") killed **both**
boots — interactive and print — with a raw ConfigError backtrace. Two things
landed. First, the Streamable HTTP transport itself, ported against pi's own
v1.6.0 source with a loopback fixture server proving connect, tool list, and call
round-trip hermetically. Second, the never-raise boot law at both boots: every
mcp.json failure class — malformed JSON, bad schema, unsupported transport,
unreachable server, even an unreadable file — is now a named warning while the
good servers still load, and the boot completes. The spec's forensics also
uncovered something bigger: **MCP has been unconnectable at every boot seat since
I107**, including interactive boots with plain stdio servers, because the boot
runs with no host reactor — every server warn-and-skips. The obvious quick fix
(wrapping the boot in a Sync) was built, measured, and killed: the kernel's
blocking Async wrapper exits the session instantly under an ambient scheduler.
So the connect-at-boot work was deliberately split out as the named follow-up
entry **`mcp-boot-reactor`**, and I122's scope was re-baselined around the
supervisor-relayed owner ruling. The honest bottom line for the owner: the crash
is dead and cannot return (the lenient loader reads the same file), the transport
exists and is proven, but MCP servers still warn-and-skip rather than connect
until `mcp-boot-reactor` lands. The suite stands at 1845 green.

## On course?

Squarely. Three entries, three CONTINUE verdicts, each judged cold in a fresh
session with the pre-verified-probe discipline catching real defects before any
frozen section cited a measurement — including I122's discovery that the plan's
own "connects on the interactive boot" premise had been false since I107, handled
by an itemized, owner-ratified scope split rather than a silent gap. Both premises
that turned out false (pi's `/new` behavior, the interactive-connect assumption)
were re-verified against the oracle, ruled on, and recorded as sanctioned
deviations — the parity discipline working as designed. The branch ends the plan
integrated and internally consistent at every tip, with the standing wire and
suite guards green throughout.

## What's next

On the tart side, the plan is closed and the next spec belongs to a **new owner
plan**; the named follow-up `mcp-boot-reactor` (MCP connects at every boot, both
transports) is next-up, with `model-change-recording` (pi's model-change session
entries + resume restore) queued behind it. The owner's checkpoints, outside the
loop: land the PR (8 commits ahead of origin on `project/pi-1.6-merge`); test-drive
I121 by launching a fresh tart session and trying `/loop`; and `prod-mcp-gw` can
safely return to `~/.tart/mcp.json` now — it will warn by name instead of crashing,
with its tools arriving when `mcp-boot-reactor` lands.
