# GLM-5.4 wired into ~/.tart/models.json (2026-11-24)

Z.ai released GLM-5.4 (Loop Transformer flagship, ~750B effective, vision input)
on 2026-11-23, available to all GLM Coding Plan tiers via the existing coding
endpoint and key. Config change, decided inline (architect mode):

- `zai` provider (`https://api.z.ai/api/coding/paas/v4`) gains `glm-5.4`:
  1M context, 131072 max output, `thinkingFormat: zai`, same compat flags as
  glm-5.3 (inherited per models.dev PR #14293), plus `input: [text, image]`
  (vision is new vs 5.3).
- `default` flipped `zai/glm-5.3` → `zai/glm-5.4`. Unpinned sessions now use
  5.4; loop dispatches that pin `zai/glm-5.3-flash` are unaffected. No
  `glm-5.4-flash` exists yet; OpenRouter has not added 5.4.

Quota: weekly-quota plans get **1.5× usable tokens on 5.4 vs 5.3** for the
same quota (docs.z.ai/guides/llm/glm-5.4; applies to current plans only, not
legacy V1). Caveat: 5.4 thinks long by default (`max` effort, "marathon
thinking"), so per-task token burn can exceed 5.3 despite the multiplier —
pin effort where it matters.

Verified live: curl chat completion against the coding endpoint returned
`model: glm-5.4`, content "ok", no error (2026-11-24T04:0xZ).

`~/.tart` is not a git repo, so the config file itself is uncommittable —
this note is the record.
