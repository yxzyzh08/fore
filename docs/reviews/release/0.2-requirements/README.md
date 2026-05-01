# Forge 0.2 Requirements Reviews

本目录保存 `docs/releases/0.2/scope/requirements.md` 的需求基线评审材料。

## Reviewed Source

- 需求源：`docs/releases/0.2/scope/requirements.md`
- 验收清单：`docs/releases/0.2/acceptance/checklist.md`
- 验收证据：`docs/releases/0.2/acceptance/evidence-index.md`
- Open questions：`docs/releases/0.2/scope/open-questions.md`

## Review Policy

0.2 requirements baseline review 应优先使用 Claude Code read-only print mode 执行，推荐模型为 Opus / Opus 4.7，`effort=max`。评审命令不得写文件；评审报告由 orchestrator 保存到本目录。

## Files

- `2026-05-01-claude-opus-4.7-review.prompt.md`：Claude Code 评审提示词。
- `2026-05-01-claude-opus-4.7-review.md`：Claude Code 评审报告；如果认证或模型不可用，则记录未完成原因。
- `2026-05-01-disposition.md`：处理结论，记录 accepted / rejected / deferred 建议。
