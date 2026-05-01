# Forge 0.1 Canonical Doc Updates

本文件记录 0.1 版本结束前需要回写长期文档的事项。

## Completed

- PRD 明确 Forge PRD 与具体 Lifeform 定义的边界。
- Repo layout 增加 review lifecycle 和 release package 目录约定。
- Repo layout 增加 track 00、`examples/projections/<runtime>/<lifeform>/` 和 `build/<runtime>/<lifeform>/` 边界。
- `LifeformDesignSession` 最小格式已回写到 `docs/concepts/lifeform-design-session.md`。
- Approval disposition 与 Conflict Report 的 0.1 最小字段已写入 `docs/concepts/lifeform-design-session.md`，并有 `examples/design-sessions/research-dev-bootstrap/` 示例。
- 0.1 schema / semantic validation 边界已落地到 `forge/validation.py`、`docs/releases/0.1/tracks/01-schema-and-validation/notes.md` 和 captured run；长期概念层仍保持轻量。
- Hermes Adapter 最小 compile contract 已回写到 `docs/architecture/runtime-adapters.md` 和 `docs/releases/0.1/tracks/02-hermes-adapter/notes.md`。
- Generated manifest 的稳定字段、source mapping、generated marker 和 drift baseline 已在 `docs/architecture/runtime-adapters.md`、Track 02 notes 与 `examples/projections/hermes/research-dev/.forge/manifest.json` 中形成样例。

## Pending

- 无 0.1 must-have canonical-doc update pending。
- 0.2 可将 Runtime Result Ingestion sample、OpenClaw Adapter prototype、portable workspace root 和 projection provenance 模型进一步回写为长期 architecture / concept docs。
