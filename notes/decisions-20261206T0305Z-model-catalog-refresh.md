# Note — vendored pi model-catalogue refresh (2026-12-06)

Inline architect work, no loop. Branch **`project/model-catalog-refresh`** in
`repos/tart` @ `23db19e` (local only — NOT pushed, no PR opened).

## What was asked

Pull pi's latest model information into tart; compatibility target was
`deepseek-v4.1-flash-1017`, `qwen4-35b-a3b`, `glm-5.4`,
`thinkingmachines/inkling-2-small` — expectation: no code change.

## What was found

- tart's model metadata has two tiers: the user's `models.json` and the
  **vendored pi catalogue** (`vendor/pi-models/`, fill-only facts for
  `contextWindow`/`maxTokens`/compat behind a baseUrl+id match). The four
  target models were absent from every tier: not in the old vendored data
  (pi v1.1.0), and not in pi's in-tree data at v1.6.0/v1.8.0/main either.
- pi **no longer commits** `packages/ai/src/providers/data/*.json`. Since the
  v1.1.0-era tags the shards are a build artifact hydrated from
  `https://pi.dev/api/models`, pinned per checkout by `nix/model-catalog.json`.
  So "pi's latest model information" now means the published catalogue, not a
  git checkout's bytes.
- Repos/pi was at `oracle-v1.1.0` with `origin` fetched (origin/main
  `582e60be8`, latest tag **v1.8.0** = `867444aa6`).

## What was done

1. `git worktree add build/pi-catalog-v1.8.0 -b catalog-v1.8.0 v1.8.0` in
   `repos/pi` (the pinned clone and the I67 v1.1.0 oracle dist untouched; the
   worktree-oracle law held).
2. Fetched the live catalogue
   (`tmp/pi-catalog-latest.json`, revision
   `sha256-0b9f0a938191b131a041eb98f9b1b03406c8d5de652239e63e51b0f3d6ebbccf`,
   last-modified 2026-12-04) and hydrated the worktree with pi's own offline
   hydrator: `node build/pi-catalog-v1.8.0/packages/ai/scripts/hydrate-model-catalog.ts tmp/pi-catalog-latest.json`
   (node 24.18.0 strips the TS types; no `npm ci` needed — 43 provider shards).
3. `PI_REPO=…/build/pi-catalog-v1.8.0 PI_CATALOG_REVISION=sha256-0b9f0a93… bundle exec rake models:vendor:refresh`
   in tart → **45 files**: 42 provider shards modified, 1 added
   (`qwen-token-plan-individual-cn`), `.manifest.json`, plus the docs/source
   edits below.
4. Code: **none** to `lib/`. The fill-only seam, the baseUrl match rule and
   the six-key compat pick are untouched.
5. Tooling/docs (the only non-data edits): `Rakefile` abort messages name the
   hydration step and `PI_CATALOG_REVISION` records `catalogRevision` in the
   manifest (unset ⇒ historical manifest shape byte-for-byte); `ATTRIBUTION.md`
   now carries the real three-step recipe; `CHANGELOG.md` under `Unreleased`.

Why the LIVE catalogue rather than v1.8.0's pinned revision
(`sha256-b7931392…`, fetched and verified byte-equal to the nix pin): the pin
has `deepseek-v4.1-flash-1017`, `glm-5.4`, `thinkingmachines/inkling-2-small`
and fireworks' inkling-2-small but **not** `alibaba/qwen4-35b-a3b` (nor
nvidia's inkling-2-small) — those exist only in the live catalogue
(1849 vs 1845 entries, same 43 providers).

## Verification

- `bundle exec rake test` at the new data: **1857 runs, 13550 assertions,
  0 failures, 0 errors** (5 pre-existing skips).
- Targeted rerun after the Rakefile/doc edits: models, models_listing,
  settings, chat, render/model_menu — 421 runs, 0 failures.
- Functional check through the real load path (`Models.load` on a synthetic
  `models.json`, then `entry_context_window` / `entry_max_tokens` /
  `resolved_compat`):

  | provider | model | window | cap | compat |
  |---|---|---|---|---|
  | fireworks | accounts/fireworks/models/inkling-2-small | 1048576 | 262144 | — |
  | zai | glm-5.4 | 1000000 | 131072 | zai |
  | vercel-ai-gateway | alibaba/qwen4-35b-a3b | 1000000 | 262144 | — |
  | qwen-token-plan | deepseek-v4.1-flash-1017 | 1000000 | 384000 | qwen* |
  | openrouter | deepseek/deepseek-v4.1-flash-1017 | 1048576 | 384000 | openrouter* |
  | openrouter | thinkingmachines/inkling-2-small | 1048576 | 943718 | openrouter* |
  | nvidia | thinkingmachines/inkling-2-small | 1048576 | 131072 | — |

  \* non-zai `thinkingFormat` ⇒ dropped to the default dialect (the frozen
  I46/I64 "only-zai arms" boundary) — pre-existing, unchanged.
- Diff census old→new: **+449 / −321** model entries. Tests pin
  `zai/glm-5.3` → 1_000_000/131_072 and `zai/glm-5.2` facts; both hold in the
  new data.

## Compatibility caveats worth knowing

- **Provider baseUrls moved** in pi's data: `opencode`/`opencode-go`
  (`opencode.ai/zen*` → `opencode.ai/inference*`), `qwen-token-plan*` domains
  (`token-plan.*.maas.aliyuncs.com` → `token-plan.maas.*`), `kimi-coding`
  (`…/coding` → `…/coding/v1`). The vendored match rule (a) is an exact
  normalised baseUrl compare with no bare-id fallback, so a `models.json`
  block still declaring an old endpoint silently loses the fill — a
  pre-existing behavior of the rule, not a new defect, but the operator
  should know their `baseUrl` must track pi's.
- **`vendor/` grew**: +449/−321 entry churn means many ids a user relied on
  for fill were retired upstream (e.g. fireworks `gpt-oss-120b`, `inkling`;
  together `Qwen/Qwen3-235B-A22B`). A declared entry just loses the fill and
  falls back to pi's definition defaults (128000/16384) — the documented
  never-raise degraded tier.
- `build/pi-catalog-v1.8.0` (worktree) and the `catalog-v1.8.0` branch are
  local scratch, safe to remove: `git -C repos/pi worktree remove ../../build/pi-catalog-v1.8.0`
  + `git -C repos/pi branch -D catalog-v1.8.0`.
- `tmp/pi-catalog-latest.json` and `tmp/pi-catalog-v180-pinned.json` are the
  exact source bytes (live / v1.8.0 pin) — keep for audit.

## Open

- Branch is local: push + PR are the owner's call.
- If the oracle pin ever moves past v1.8.0, re-check
  `catalogRevision`-style provenance for that refresh (same three-step
  recipe; the pinned revision will then be the right default).

## Landing (2026-12-06)

- Pushed: branch `project/model-catalog-refresh` → **PR jetpks/tart#44**
  (https://github.com/jetpks/tart/pull/44), base `main`, MERGEABLE,
  CI = the two `tests` jobs (3.4.13 / 4.0.10).

## Oracle-pin verification (same session)

Asked to confirm tart's target is pi 1.6.0 and "check out that tag".

- **The repin is real and ~2 weeks old:** I114 `oracle-repin` landed
  2026-11-23 (`9f1cb89`/`f77dc7e`, merged as `7b9a83c` = PR #33);
  `Identity::ORACLE_VERSION = "1.6.0"` (`lib/tart/identity.rb:32`).
- **The oracle checkout IS on tag v1.6.0** —
  `build/pi-oracle-v1.6.0` worktree, branch `oracle-v1.6.0` ==
  `v1.6.0` == `faac58588`, tracked tree clean, dist built,
  `env -u PI_PACKAGE_DIR node …/cli.js --version` → `1.6.0`. Nothing to
  check out; both I114 gates re-run GREEN:
  `ORACLE_PINS_OK retired=abe508e1b@1.1.0_dist_byte_stable promoted=faac58588@1.6.0 local_only=1`
  and
  `REPIN_STATE_OK oracle_version=1.6.0 default=…/build/pi-oracle-v1.6.0/packages/coding-agent/dist/bundle/cli.js`.
- **`repos/pi` is NOT the oracle any more and must not move:** I114 retired
  it in place (`oracle-v1.1.0` @ `abe508e1b`, branch local-only, dist
  byte-stable, boots 1.1.0, 1070-file census / tree digest pinned by the
  `oracle-pins` gate). The worktree-oracle law puts every oracle candidate
  under `build/`. Moving `repos/pi` HEAD to v1.6.0 would fail that gate and
  leave the v1.1.0 dist (gitignored, so a checkout neither updates nor
  deletes it) lying about its version — it would take an I-iteration to
  re-shape the pin, not a checkout.
