# pi-port: pi-1.6-repin plan complete — four entries landed, ledger retired (2026-11-23)

## The project and where this plan sat

This space ports the used parts of the pi coding harness to async-Ruby as `tart`, a
single-user daily driver on socketry `async` and `ratatui_ruby`, with the LLM wire owned
end-to-end by the space's own `fast-completions` gem. Its parity oracle — the running pi
binary the TUI rig diffs tart's settled screens against — had been pinned at v1.1.0 since
the I67 era with eleven mapped-surface behaviors open. The I113 spike measured the drift
and returned a clean `RECOMMENDATION: REPIN`: every screen divergence was either the
tracked version-banner constant or a both-arms environmental artifact, the style pass was
clean on all twenty legs, all six moved wire digests had mapped mechanisms, and session
format showed zero inventory divergence. On 2026-11-23 the owner ratified Phase B as
REPIN, ruled LaTeX rendering GATED (a sanctioned deviation, not a work item), and
chartered the pi-1.6-repin plan (`notes/plan-20261123T030434Z-pi-1.6-repin.md`): four
entries, in order, to move the oracle to v1.6.0 and close the measured drift.

## The four entries

- **I114 oracle-repin** — the REPIN mechanics: `Identity::ORACLE_VERSION` → "1.6.0", the
  rig's default arm promoted to the standing worktree `build/pi-oracle-v1.6.0/`, the v1.1.0
  dist retired byte-stable, the banner pair gone from every scenario, the battery clean
  13/13 at the new pin, the two owner rulings recorded as named rows.
- **I115 gem-wire-1.6** — the wire-parity half, two lanes in one iteration: the gem absorbed
  the three v1.6.0 wire fixes (#10741 developer→system default flip, #10995 cross-model
  thinking drop, #11843 tools-on-history gate), the six moved frozen digests re-pinned via
  the judge's own hermetic re-capture, version 0.9.0→0.10.0, merged to fast-llm main via
  PR #12 and published by the owner; the tart lock lane re-pinned to match.
- **I116 print-summary-semantics** — #10799 print-mode truncation (the exact v1.6.0 literal
  `Response was truncated: the model reached its output token limit.` on stderr after the
  text lands) and #9512 summarize-cap semantics (`summarization_max_tokens` removed with
  zero code residue; the s7 `max_completion_tokens` wire class converged).
- **I117 grep-resume-restore** — the last two rows: #9276 grep context from rg's own
  `context` events (the matched-file `File.read` OOM exposure dead, pinned by a raising
  stub and a hostile 24MiB probe) and #10785 resume tool-restore (sessions record their
  effective loadout as a pi-shaped `toolsAdded`/`toolsRemoved` system delta; `--resume`
  restores it exactly, `+name`/`-name` composing both directions).

## The headline rulings

**LaTeX is GATED.** v1.6.0 renders LaTeX; tart does not. The owner ruled this a sanctioned
deviation, recorded in I114's verdict, reopened only on owner pain — never a build item.

**The wire-golden pointer-literal class ended.** The frozen BODY literal `25b2d9e9…` proved
unsatisfiable at I114's delivered tree: the system prompt embeds the running oracle's
package dir, which the repin moves by design — the third era of the pointer-derived-literal
defect class. The judge adjudicated the literal INVALID-as-written, and the I115 carrying
spec landed the standing fix: a PATH-NORMALIZED digester hashing `<ORACLE_PKG>` out, held
at BODY `d7bb1b19…` at the canonical seat ever since. Lane-seat reds are the recorded
I105-F9 seat classes — re-prove at the canonical seat, never amend the gate.

**The fast-completions 0.10.0 release stands.** PR #12 merged, the owner published gem
0.10.0, and the sequence is repo-main == published == tart-locked at 0.10.0 — the published
sha judge-verified byte-identical to the lock's recorded checksum, so PR #31's CI resolves
the new gem cleanly.

**The I117 boot-default-names cure.** The frozen launcher letter's fast-path comparison
would have dropped the I70 default-on subagent tool on every default boot, contradicting
the spec's own "byte-identical default sessions" invariant. Under the invariant-governs law
(the I109-F1/I111 lineage), the one-line (B) cure was ACCEPTED: the judge re-ran the probe
live at both arms and verified gate-equivalence. The default-boot subagent tool survives.

## What stands now

The gated LaTeX deviation; the named backlog residue, all measured-zero today and
owner-priced: the CJK bare-URL punctuation stop (markdown.ts:15), images client-side
dimension sniffing (terminal-image.ts:727-738), and the I112 D-0.1 ≈30-row height-cap gap
(cosmetic worst case). The eleven-item mapped-surface ledger retired 11/11 — four rows free
(already ported), seven closed by work across I115/I116/I117. Open PRs awaiting the owner:
jetpks/RatatuiRuby#1 (the fork, reworking) then jetpks/tart#31, which carries I109–I112 plus
the whole repin slice; nothing was pushed by the loop, per standing discipline. The suite
ends at **1754 runs / 0 failures / 0 errors / 5 skips**, green at the integrated tip on
`project/ratatui-event-fd-seam`, with the full 8-gate battery judge-run green including the
wire goldens and the 13/13 battery sweep.

## What's next

Nothing in this plan — it is closed, judged in a fresh session with the final entry's
verdict closing it. The next spec belongs to a new owner plan. The owner's checkpoint: push
the standing branch, land PRs #1 and #31 in that order; the gem sequence stands at 0.10.0.
The ruling grounds live in the plan file, per-entry detail in `architecture/ARCHITECT.md`.
