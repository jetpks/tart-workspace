# pi-port / I93 tart-installer — plan complete, CONTINUE + INTEGRATED (2026-11-11T06:57Z)

The tart-installer plan is closed on its only entry. I93 landed **CONTINUE,
INTEGRATED, all 6 acceptance criteria PASS**, and with it the gem's installer
surface finally knows about tart: `architect install --provider tart`,
`install-skills --provider tart`, and `install-agents --provider tart` are
first-class commands in `repos/space-architect`. The work is merged on the
gem repo's integration branch `project/tart-installer` (merge `1962837`, lane
commit `b51f080` on base `2c5ce37`) — nothing pushed; landing is the owner's
per the standing PR-only discipline.

## Why this iteration existed

The immediate trigger was the 2026-11-10 relapse in the
`20261110-knowledge-builder` space, where a tart-driven architect loop
spawned the retired `architect-coordinator` role agent. The root cause was
structural: no installer in the gem knew tart's discovery roots, so
`~/.tart/agents/` still carried coordinator-era playbooks and tart's only
user skill source was the stale `~/.claude/skills`. A manual refresh patched
the drift that day; I93's job was to make the refresh a durable command so it
cannot drift again. The design principle the spec froze was deliberately
conservative: the playbook text has exactly one owner — the installed
architect-loop extension's render script — so tart receives the *same* render
as pi, just written to a second destination root. One render, two dest roots;
no tart-specific playbook text, and no invented `TART_*` env override (tart
hardcodes `~/.tart` and the code respects that). The one-shot
`install --provider tart` deliberately skips the extension step, since tart's
architect surfaces are native per the extension ruling (BRIEF §6).

## What happened

The iteration ran its usual shape: spec (frozen at the arch file, rehearsal
2 GREEN / 7 RED as declared), then a single `core`-lane builder, then judge.
The builder delivered every layer of the contract — the tart arm in
`skill_installer.rb` shaped byte-for-byte on the claude template, provider
validation in `agent_installer.rb` with the pi destination expression
preserved untouched, the new `--provider` option and truthful help text on
the CLI commands, and exactly the 15 named test pins, all additive. The
measured bar: the suite grew from 693 runs / 3520 assertions to **708 runs /
3591 assertions, zero failures / errors / skips** — growth exactly the 15
declared pins — and the frozen gate battery measured 7/9 GREEN.

The two REDs are the story worth remembering, and both were escalated and
owner-ruled under the itemize-and-defend discipline mid-run: **D1**, the
`skills-tart-live` gate's project-cwd leg fails because Bundler resolves the
relative `exe/architect` path against the process cwd (exit 127 for *any*
repo content — latent at rehearsal because the gate died earlier on its
declared-RED leg), and **D2**, the `pr-body` gate's `../..` space-root
resolution is wrong from the three-deep lane worktree nesting (it resolves
to `build/`, not the space root). Neither is a deliverable defect; both are
gate-body mechanics. The judge **ACCEPTED both** on independently reproduced
evidence — each gate's asserted property was proven green by hand and is
carried in-suite — and the frozen gate text stands unamended (the I92
precedent), with one-line re-freeze candidate patches recorded for the next
spec freeze. Integration followed cleanly: `architect integrate` merged the
lane, the lane record's `integration_branch` correctly reads
`project/tart-installer` (not the space-wide `project/pi-port`, per the
normalization precedent), and the integrated tip re-verified cold green at
708/3591/0F/0E/0S.

## On course?

Exactly on course. The plan was a single-entry, single-repo, single-lane
program and it landed precisely as specified: the incident's fix is now a
command, the retired coordinator cannot be resurrected by any tart install
path (stale-coordinator cleanup runs against the tart agents root too), all
existing provider arms behave unchanged, and the loop stopped where the plan
said it would — at an integrated branch plus a PR body, no pushes.

## What's next

The completion report is at `notes/report-20261111T065747Z.md`; the PR body
the owner files is at
`build/land/space-architect-pr-body-20261111T063206Z.md`. The owner's
checkpoint, in order: push `project/tart-installer` and open the PR; merge,
tag an annotated `vX.Y.Z` on main (version.rb was intentionally left at
9.9.1 — releases bump in their own commit), and let the release Action ship
to rubygems; then run `architect install --provider tart` on this machine to
replace the 2026-11-10 manual refresh with the durable command. For the next
spec freeze: adopt the two one-line gate patches (D1 absolute repo path
capture; D2 remap-aware space-root resolution) recorded in the lane report
and judge evidence.
