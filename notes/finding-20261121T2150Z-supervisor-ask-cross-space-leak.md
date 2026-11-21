# Finding — supervisor-ask cross-space leak (tart harness defect)

**Incident (2026-11-21 13:49 local).** The I103 `test-determinism` core
builder (run `01a1ff99`, this space) posted a supervisor ask (the C2
census-map contradiction). A tart session in ANOTHER space (the
knowledge-builder driver, mid-verification-storm) consumed and replied to
the ask before this space's driver could — the true supervisor's
`subagent action: reply` then failed ("No pending supervisor request"),
and the ruling had to be delivered via steer.

**Root cause (grounded in this repo's own source).**
`lib/tart/subagents/supervisor.rb:517` — the supervisor's pending-ask
discovery is a global glob: `File.join(@home, "*", "control",
"supervisor-requests", "*.json")` — i.e. EVERY run dir under
`~/.tart/subagents`, not just the polling session's own children. Any
supervisor-mode session machine-wide can discover, consume, and rule on
another session's asks. (`lib/tart/subagents/manager.rb:226` is the
child-side channel path — the ask files themselves carry no owner-session
scoping either.)

**Impact.** Benign this time: the foreign ruling and the true ruling were
substantively identical (same posture, same finalization instructions), so
the child was never ambiguous. Potential: a foreign session rules contrary
to a space's house law, consumes asks racing the true supervisor, or
simply confuses governance across spaces.

**Fix direction (for a future iteration; owner-routed).** Scope the
supervisor scan to the session's own children (the manager knows its run
ids — filter the glob), and/or stamp each ask with the owner session id
and verify it on reply. Belt-and-suspenders: log the replier's session id
in the reply record (`supervisor-replies/*.json` already carries
requestId; add responder identity).

**Ledger note.** Same family as the I94 small-fix lane (harness behavior
defects found in flight). Candidate for the next small-fix batch or an
ENTRY added by plan amendment — NOT silently fixed inside a feature entry.
