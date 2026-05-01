# Track 02 Tasks

- [x] 写出 Hermes Adapter compile contract。
- [x] 定义输出目录和 generated marker。
- [x] 定义 `.forge/manifest.json` 最小字段和 sample manifest。
- [x] 生成 `research-dev` 的最小 Hermes projection：`profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md`。
- [x] 验证 projection 不成为 canonical source。
- [x] 验证 Hermes-specific 文件形态不回写到 canonical `LifeformSpec` / `WorkflowSpec` / `ContextPack`。
- [x] 增加 projection validation，覆盖 missing file、marker、source checksum drift、output drift baseline。
- [x] 在无 `--force` 时拒绝覆盖 drifted projection，保留人工审阅 gate。
