# Plan complete — `schema-seam-parity` (+ ENTRY 2 `orphan-result-persistence`)

Plan: `notes/plan-20261115T042354Z-schema-seam-parity.md` (final @ `011bd91`).
Both entries judged **CONTINUE** and integrated on `repos/tart` branch
`project/schema-seam-parity` (**unpushed — owner lands and files the PRs**).

## ENTRY 1 — I97 `schema-seam-parity` (closes jetpks/tart#21)

- Defect: grep wire schema advertises `ignoreCase`, `execute` binds
  `ignore_case` — schema-faithful calls fail. Drift made **unexpressible**:
  wire schema as single source of truth, seam-owned camel→snake translation,
  registry boot bijection, dry contracts derived (`Schemas::Tools.install_derived`),
  nine hand-written contract classes deleted. Wire schemas byte-frozen
  (digest `d4cc39c6…7b30`); kwargs snake-renamed internal-only
  (web_search/web_fetch); suite 1589/0F/0E/5S; I96 battery 7/75 byte-frozen.
- Spec `ea998f33` · builder `0dcfc298` · judge `76b3d5e3` (verdict: continue;
  merge `1e472e9`, integrate sha `f95b682`).

## ENTRY 2 — I98 `orphan-result-persistence` (closes jetpks/tart#22)

- Defect: executor/gate failures BEFORE `SafeExecute#call` left no persisted
  tool-result record (dangling `tool_calls`, silent TUI, codec's
  "No result provided" placeholder masking the real error). Cure: executor
  never-rejects belt in `lib/tart/agent/chat.rb` alone (S1–S6) — every
  StandardError in the belted span becomes the call's persisted
  `{"error": "Class: msg (at site)"}` record; not-found arm evented;
  cancellation boundary preserved. fast-llm measured **no-change**
  (codec byte-identical v0.5.0→v0.8.0) — verdict recorded, zero gem work.
  Suite 1593/0F/0E/5S (+4 pins).
- Spec `f5804c35` (+ resume `9466ca19` for the post-freeze `lanes`-fence
  amendment, re-freeze `3872c8e1`) · builder `2997ff19` · judge `3823af02`
  (verdict: continue, `597e277f`; lane commit `f43ca96`, merge `8952654`;
  OQ 1–5 ratified, ACs 6/6, PHASE 0 12/12).

## Notes

- Verdict-landed narration for I97: `notes/narrative-20261115T073000Z-verdict-landed.md`.
- Failed pings (best-effort, non-blocking): `orphan-result-persistence
  spec-launched` (iteration not yet recorded at ping time); all others 200.
- Known residuals carried in the I97/I98 arch files: I85/I86 Gemfile.lock
  self-checksum heal (pre-existing, not lane drift); fast-llm 0.5.0-pin vs
  0.7.0-ran skew owner-routed; tools-wide idiom cleanup and oracle-diff
  golden pinning remain excluded follow-ups.
