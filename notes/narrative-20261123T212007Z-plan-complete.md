# pi-port: env-templates verdict lands, the one-entry plan closes (2026-11-23)

This space ports the used parts of pi — the TypeScript coding-agent harness — to
async-Ruby as `tart`, the owner's single-user daily driver, with parity as the done bar:
the running pi binary is the oracle, and behavior parity through features is the
contract (BRIEF §8). Earlier this same day the pi-1.6-repin plan closed: the parity
oracle moved to v1.6.0, the fast-completions gem published 0.10.0, the eleven-item
mapped-surface ledger retired, and the fork-dependent fd seam was split out and parked,
leaving `project/pi-1.6-merge` as the standing integration branch. Into that fresh
state the owner chartered a new, deliberately small plan.

The env-templates plan (`notes/plan-20261123T194800Z-env-templates.md`) has exactly one
entry, and it exists because of one concrete owner fact: the owner's pi `models.json`
stores the Fireworks credential as the template `"$FIREWORKS_API_KEY"`. pi expands such
references when the key is used; tart did not — it sent the literal template as the
bearer token, which is precisely the 401 the owner reported. I46 had parked this as
open question OQ-3, and the tart README even documented the non-expansion. This entry
was the owner demand OQ-3 was waiting for.

**What landed.** I119 ports pi's `$ENV` config-value grammar as a new pure resolver,
`lib/tart/config_value.rb`: a bare `$VAR` takes the longest valid name, `${VAR}`
resolves only when the braced text is a full valid name (`${VAR:-default}` is literal —
pi has no such form), an unclosed `${` is a literal `$`, `$$` and `$!` are escapes, a
stray `$` is literal, and an empty-string variable counts as unset. Exactly two fields
expand — models.json `providers.<id>.apiKey` and mcp.json server `env` values — and
they resolve at use, never at load: the catalog loads byte-untouched, and `baseUrl`,
provider and model names, ids, and settings.json stay literal forever. Four consumer
seams carry the resolution: `endpoint_facts` in `bin/tart` resolves the provider
block's key (or records the named error), `Agent::Chat` raises it before the wire, the
`/model` live listing resolves the block key at menu open, and MCP resolves server env
values at connect inside the existing connect rescue — composing with the I73
child-env scrub without touching a line of it.

**The failure shape and the one cut.** An unresolvable template fails with pi's exact
strings (`Failed to resolve … from environment variable: NAME`, plural and deduped for
several missing names) and never falls through to another key: interactive boots fine
and the first request fails through the I60 error transcript, print exits 1 with the
message on stderr, MCP skips the server with its connect warn. The plan's single
itemized deviation is pi's `!command` arm — shell execution for a config value — cut
by the owner's same-day ruling pending their review of the RCE surface: a leading `!`
value is never run and never sent, failing instead with tart's own message pointing at
`$VAR` or the identity env override, pinned with a canary proving no child spawns.

**Two behaviors held, not changed.** After a mid-session `/model` switch the wire keeps
the boot provider's endpoint and resolved key — pre-existing since I52, ruled out of
scope (ruling A), and pinned explicitly *as held* so the judge could tell held from
changed, while the listing does resolve the switched provider's block. Follow-up named
`endpoint-follows-switch`. Also discovered during grounds and recorded rather than
fixed: MCP servers never connect in print mode (a pre-existing reactor defect), named
`mcp-print-reactor`.

**The verdict.** Judged in a fresh session: CONTINUE, all eight acceptance criteria
pass. The judge ran the twelve frozen gates cold at the lane seat (eleven green; the
wire-golden red was exactly the recorded seat-path class), re-proved 12/12 at the
canonical seat with the delivered arm staged byte-identical, re-proved the base seat
where the eight new gates read red with their declared discriminating lines —
including the owner's defect reproduced cold, the hermetic mock receiving the literal
template as a credential — and then 12/12 again on the integrated tip. The centerpiece
was a differential fuzz the judge wrote itself, driving the delivered resolver against
pi v1.6.0's own `resolve-config-value` module on 19,323 cases (exhaustive string
alphabets, the edge table, seeded randoms) with zero mismatches across `resolve`,
`resolve!`, and `env_var_names`. The one phase-0 disagreement — the delivered resolver
returns Strings from `env_var_names` per the frozen API letter where the pre-verified
probe had returned Symbols — was accepted; all six open questions were ratified,
including the single-source env law (tart reads only the injected hash where pi also
falls through to `process.env`; observably identical at every seam — the judge's own
fuzz harness initially tripped over exactly that fall-through before scrubbing its
environment).

**Findings, all non-blocking:** a one-off suite stall at the base seat (one timeout
past 600 s inside the judge's gate run, then three clean re-runs at 1765/0F/0E; the
base tree carries none of this lane's code); a comment-only line-cite nit in
`mcp.rb`; and two tooling notes — `architect evidence` blocks on ssh commit signing
without the agent socket, and a post-teardown `architect verify` re-materializes the
torn-down lane worktree and re-points `base_sha` (removed by hand; the committed lane
record is the integrate's).

**Where it stands.** The lane delivered its work as a dirty worktree with zero builder
commits, the delta exactly the frozen 15-path touch set: the new resolver, the four
consumer seams, 30 new pins, and the three docs (README paragraph flipped, CHANGELOG
entry, one `bin/tart` help sentence). The suite stands at 1795 runs = 1765 + 30,
failures and errors zero, cold green at both seats and at the integrated tip, with the
wire and session goldens exact — the zero-change bar held for every non-templated
config. The lane commit is merged onto `project/pi-1.6-merge` and the worktree and
lane branch are torn down. Nothing is pushed: origin still sits at the pre-I119 tip,
and landing the PR (base `main`) is the owner's post-loop step, per standing
discipline.

**On course.** Against the plan's intent this landed exactly as chartered: parity
flows through features (the owner's pi-copied catalog now works), the deviation is
itemized and named per BRIEF §5, the never-raise boot law held, and I46 OQ-3 — the
last parked open question from the zai-provider iteration — is closed. Nothing in the
verdict redirects the program.

**What's next.** Nothing from this plan: one entry, now closed. `!command` values are
revisited only on an explicit owner ruling, as their own entry; `baseUrl` templates
are not planned (pi does not expand it; the identity env override covers it). The
named backlog additions from verdict-landed are `endpoint-follows-switch` and
`mcp-print-reactor`. The next spec belongs to a new owner plan. To catch up in full:
`architecture/I119-env-templates.md` (Grounds through Verdict),
`notes/plan-20261123T194800Z-env-templates.md`, and the ARCHITECT.md index.
