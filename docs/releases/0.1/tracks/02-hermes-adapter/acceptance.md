# Track 02 Acceptance

- [x] Hermes Adapter 最小输出可生成。
- [x] 输出包含 `profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md` 和 `.forge/manifest.json`。
- [x] 输出文件标记为 generated projection，并明确不是 canonical source。
- [x] Manifest 至少包含 `manifest_version`、`projection_id`、`runtime.target`、`runtime.adapter_version`、`lifeform.id`、`workspace.id`、`sources[]`、`generated_at`、`generator.name`、`generator.version`、`drift.baseline_hash`。
- [x] 默认输出路径是 `build/hermes/research-dev/`；提交样例时使用 `examples/projections/hermes/research-dev/`。
- [x] OpenClaw compatibility 不被 Hermes-specific 文件形态破坏：canonical spec 不写入 Hermes-only 字段。
