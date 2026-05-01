# Forge 0.1 Carryover

## Candidate Carryover to 0.2

- OpenClaw Adapter prototype。
- Evolution Proposal Generator。
- Web/TUI 界面。
- 更完整的 Runtime Result Ingestion。
- 交互式 `forge design <lifeform>` 体验。
- `LifeformDesignSession` transcript 的完整格式和 UI。
- Hermes projection 的语义完整度与 Runtime 可直接运行程度。
- Hermes projection `generated_at` 的 provenance 模型：0.1 使用 deterministic release-baseline timestamp；0.2 可改为 canonical source commit / mtime 派生。
- Workspace canonical `root` 目前是本地绝对路径；0.2 可引入 `${WORKSPACE_ROOT}` token 或相对 root 约定，减少 sample projection 跨机器 drift。

## Rule

只有未完成但仍有产品价值的事项进入 carryover。已经成为长期事实的内容应回写 canonical docs，而不是只留在 carryover。
