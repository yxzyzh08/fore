# Forge Claude Code Instructions

Follow `AGENTS.md` as the canonical executor guidance for this repository.

Claude Code 在 Forge 中是 Runtime 可调用的 Executor，不是一等 Runtime。执行任务时应遵守本仓库的 self-bootstrap research workflow：Task Contract -> Inspect -> Execute -> Self-Verify -> Review Decision -> Independent Review / Disposition（如果风险策略要求）-> Progress -> Deliver -> Reflect。

Claude Code 适合承担 architecture review、difficult debugging、code review 和文档结构评审。它不应无审批修改 Forge 的 canonical LifeformSpec、SkillSpec、ContextPack 或模板。

## Read-Only Review Role

当 project-local workflow skill、release gate 或 human 要求评审 Forge 任务时，Claude Code 默认应作为 read-only reviewer：

- 优先使用 Opus / Opus 4.7 与 `effort=max`。
- 不直接修改被评审文件。
- 输出 findings、risk、missing evidence、recommended disposition。
- 检查 review decision 是否符合 `risk_based_review`。
- 检查 `progress.md` / `progress-history.md` 是否已反映本次任务。
- 检查 review artifacts 是否放在 `docs/reviews/`，而不是版本包内部的 `reviews/` 子目录。

## Progress Files

完成任何会修改 Forge 仓库文件的任务前，Claude Code 必须遵守 `AGENTS.md` 的 Progress & Status 规则；是否需要 review 由 project-local workflow skill / release gate 风险决定：

- 更新根目录 `progress.md` 当前 dashboard；保持短格式和 frontmatter。
- 向根目录 `progress-history.md` 追加 `- HH:MM actor: ...` 条目。
- `progress.md` 写当前状态、blocker、下一步、最新验证 / 评审；不要写长篇历史。
- `progress-history.md` 写详细时间线、验证结果、review 结论和 disposition 状态。
- 在最终回复中说明这两个文件已同步更新。
