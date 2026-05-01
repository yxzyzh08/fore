# Forge Progress Discipline Reviews

本目录保存 Forge progress discipline 的评审材料。

## Reviewed Sources

- `AGENTS.md`
- `CLAUDE.md`
- `progress.md`
- `progress-history.md`
- `scripts/validate_scaffold.py`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`

## Review Policy

Forge 完成仓库任务后，交付前应尽量执行 Claude Code read-only review；推荐模型为 Opus / Opus 4.7，`effort=max`。评审报告和 disposition 存放于 `docs/reviews/`，release package 只通过 evidence index 引用。

## Files

- `2026-05-01-claude-opus-4.7-review.prompt.md`：Claude Code 评审提示词。
- `2026-05-01-claude-opus-4.7-review.md`：Claude Code 评审报告。
- `2026-05-01-disposition.md`：本次评审处理结论。
