# Forge 0.1 Non-Goals

0.1 只证明 Forge 的最小控制平面闭环成立，不试图一次性实现完整平台。

## Product Non-Goals

- 不实现完整多用户 Cloud Service。
- 不实现 Web/TUI 产品界面。
- 不把 0.1 做成完整 SaaS 或团队协作系统。
- 不支持完整 marketplace、template catalog 或 lifeform sharing。

## Runtime Non-Goals

- 不实现完整 Runtime。
- 不把 Forge CLI 解释为运行在 Hermes / OpenClaw 上的 Runtime。
- 不把 Claude Code / Codex 作为一等 Runtime。
- 不实现 OpenClaw Adapter prototype，只保留兼容设计。
- 不实现完整 Runtime Result Ingestion，只定义后续 adapter 读取结果的边界。

## Factory Architect Non-Goals

- 不把 Factory Architect 在 0.1 做成完整可治理 Lifeform。
- 不要求 Factory Architect 自动完成互联网调研、竞品分析和复杂任务分解。
- 不要求 Factory Architect 无人值守生成 canonical assets。
- 不允许 Factory Architect 绕过 human approval 直接固化长期资产。

## Governance Non-Goals

- 不自动固化长期 Memory、Skill 或模板变更。
- 不自动覆盖目标 Workspace 的 `AGENTS.md`、`CLAUDE.md` 或其他本地约束。
- 不把 generated Runtime Projection 当作 canonical source。
- 不默认把真实 build projection 提交到 Git。

## Implementation Non-Goals

- 不把 Python、TypeScript 或 Rust 写成产品原则；0.1 只要求本地 deterministic control-plane 入口。
- 不要求完整 package / installer / release automation。
- 不要求生产级错误恢复、权限系统或审计系统。
