# pi-port I123 paused: OpenRouter credits exhausted (exception 20261124T1623Z)

## Where you are

The pi-port space builds **tart**, a single-user Ruby re-implementation of the pi
coding harness the owner runs as a daily driver, with pi kept as the design oracle
at every step. This morning the three-entry provider-swap plan completed and was
integrated on the local branch `project/pi-1.6-merge` (see
`notes/narrative-20261124T091600Z-plan-complete.md`) — that branch is the head of
open pull request **#34** against `main`, and the owner reviewed it live. The
owner's review comments became a new one-iteration plan,
`notes/plan-20261124T155230Z-pr34-review-fixes.md` (iteration I123), covering
three fixes: (1) the MCP Streamable HTTP transport's methods are very long and
want an idiomatic refactor; (2) that transport is the last part of the codebase
still using Ruby's old `Net::HTTP` client while the rest of the app's HTTP traffic
goes over the async-http stack — convert it; (3) the architect-loop's
compaction tool is missing an update pi's own workflow recently got: it should
self-guard on context size, skipping itself when the conversation is still small
rather than compacting on every child launch.

The loop for that iteration is **paused, not dead**. The billing account behind
the role agents ran out of credits mid-spec, and the full record is in
`notes/exception-20261124T162334Z.md`. Nothing was lost that matters, and the PR
#34 branch is untouched at its base — nothing pushed, nothing half-applied.

## What happened

Two consecutive spec-agent runs (the agents that grow and freeze the iteration
specification) died on the same error from the model provider: HTTP 402, the
OpenRouter account out of credits. All the role agents — spec, judge, builder,
narrator — route through OpenRouter, so none of them can start again until the
account can bill. The driver session itself is unaffected (it bills through a
direct provider key), which is why the loop paused cleanly instead of scattering
state.

The remarkable part is how much the **first** run got done before it died, about
25 minutes of work, all of it committed to disk:

- **The full iteration specification** grew section by section into
  `architecture/I123-pr34-review-fixes.md` — grounds, specification, and the
  frozen acceptance criteria for all three fixes. Those criteria say, concretely:
  the transport must ride async-http with `Net::HTTP` gone from the MCP code and
  every existing test passing un-weakened; every method in the transport file
  must fit a cap of at most 20 code lines (the longest is 29 today); and the
  compaction tool must implement the exact threshold from pi's source — skip when
  the context is under the larger of 150,000 tokens or 15% of the model's context
  window — carrying pi's exact wording, plus a hook that re-sends the driver's
  playbook into the session after every compaction.
- **A mid-loop owner decision** was taken by the driver on a spec escalation: the
  compaction port could have been the threshold guard alone, or the full port of
  pi's recent commit, which also adds the playbook re-send after every
  compaction. The driver ruled for the full port (option B), and the grounds are
  sound: the spec was already required to carry pi's new documentation wording,
  which describes the re-send — carrying the words without the machinery would
  have made tart's tools describe behavior they don't have. The ruling is
  recorded at §1 of the architecture file and is binding.
- **A pre-verified reference implementation** exists on the local branch
  `probe/I123-pr34-review-fixes`: both fixes actually built and committed, with
  the whole test suite green — 1,856 runs — at the canonical test seat, including
  the nine acceptance gates for this iteration.

The second run was a relaunch (the loop's one allowed retry). It did one useful
thing before dying: its audit found a small overstatement in the inherited spec
— the reference implementation touches 8 of the 9 declared paths, not all 9
(one test file legitimately needed no change) — and committed that correction.
Seconds later it hit the same 402. The retry allowance is now spent; a third
attempt is not permitted by the loop's own rules.

## What this means

The pause is an infrastructure outage, not a work failure. The expensive,
judgment-heavy part of the iteration — reading the oracle, freezing the
acceptance criteria, making the ruling, and proving the fixes actually build and
pass — is done and committed. What remains is comparatively mechanical: a fresh
spec run audits the corrected state, freeze-verifies it, writes the two work
prompts, and then the loop proceeds normally through builders, judge, verdict,
and the driver's push to update PR #34.

## What the owner needs to do

Two options, recorded at the bottom of `notes/exception-20261124T162334Z.md`:

1. **Add OpenRouter credits.** The loop then resumes exactly at the resume point
   above, no re-work.
2. **Re-pin the role models** to a provider that has balance (for example the
   direct `zai` endpoint the driver already uses). This works but has a caveat:
   OpenRouter's effort-suffix settings (`:high`/`:low`) may not map one-to-one
   onto the direct provider's effort control, so the re-pin needs a brief look.

Either choice unblocks the same resume point; nothing else on the human's side
is needed. The branch, the spec, and the probe are all exactly where the first
run left them.
