# Claude Code PRD Review Prompt

你是资深产品架构评审专家，请评审 Forge PRD，并输出一份中文评审报告。

## Review Target

请读取并评审：

`/home/cgs/github_projects/forge/docs/prd/forge-prd.md`

只做评审，不要修改文件。

## Product Context

Forge 是 AI 生命体工厂 / Control Plane，不是 Agent Runtime。Forge 负责定义、生成、治理、评估和进化 AI Lifeform，并将 canonical assets 编译到 Runtime。

核心边界：

```text
Forge               = AI 生命体工厂 / Control Plane
Hermes / OpenClaw   = AI 生命体 Runtime / Execution Plane
Claude Code / Codex = Runtime 可调用的 Executor，不是一等 Runtime
```

Forge 应 runtime-agnostic、Hermes-first、OpenClaw-compatible。Forge 不应 hardcode Hermes，也不应重新实现 Hermes/OpenClaw 已有的 Runtime 能力。

## Current Design Decisions

请基于以下决策评审 PRD 是否一致、清晰、不过度设计：

- `LifeformSpec` 是 Lifeform 的 canonical 定义。
- 顶层字段应包含：`charter`、`workflow_spec`、`task_contract_policy`、`tool_policy`、`skill_policy`、`context_policy`、`learning_policy`、`evolution_policy`、`runtime_targets`、`evaluation`。
- `identity` 和 `mission` 不应作为两个顶层字段，应合并进 `charter`。
- 顶层不应保留 `delegation_policy`。Executor 委派应由 `workflow_spec.actors`、节点 `actor`、节点规则、gate 和 result contract 表达。
- 顶层不应保留 `communication_policy`。沟通方式应建模为节点引用的 canonical Skill，例如 `user-facing-delivery`、`concise-risk-reporting`、`requirements-clarification`，或用节点级 `communication` override 表达。
- `WorkflowSpec` 应支持：
  - `task_workflow`：有限的一次性任务。
  - `service_workflow`：长期待命、事件触发、处理完成后回到 standby 的服务型生命体，例如客服 AI。
- `SkillSpec` 应由 Forge 作为 canonical asset 治理，再编译为 Hermes/OpenClaw/Claude Code/Codex 专属 Skill 或上下文文件。
- `ContextPack` 和 `Workspace` 要分离 Lifeform 全局定义与项目/小说/客户等本地上下文。
- 一个 Lifeform 可附着多个 Workspace，不能混淆项目上下文。
- `WorkspaceDocumentationProfile` 用来让同类型软件项目保持一致文档结构。
- 默认保留 `docs/prd/` 作为产品事实源；`docs/requirements/` 只在需要独立需求追踪时启用。
- Runtime 运行结果回流不要求 Hermes/OpenClaw core 依赖 Forge；v1 可由 Forge Adapter 读取现有 session、trajectory、log、task state、summary 并归一化为 `RunRecord` / `CaseRecord`。
- Memory、Skill、Template 等长期资产变更必须经过 Proposal 和人类审批。

## What To Review

请重点评审：

1. PRD 结构是否合理：章节顺序、层次、信息归属是否清楚。
2. 内容是否清晰：读者是否能理解 Forge、Runtime、Executor、Lifeform、WorkflowSpec、SkillSpec、ContextPack 的边界。
3. 是否仍有冗余：哪些段落重复、哪些示例过长、哪些内容应该移动到概念文档或架构文档。
4. 是否有概念冲突：尤其是 Runtime/Executor、WorkflowSpec/Policy、Skill/Communication、Workspace/ContextPack、RunRecord/Memory。
5. MVP 范围是否合理：是否过大、过小、缺少关键验收点。
6. Open Questions 是否聚焦：是否应该删减、合并或新增。
7. 成功指标是否可验证。
8. 是否存在潜在误导：例如让人误以为 Forge 会直接运行 Executor、直接替代 Runtime、或自动修改长期资产。

## Output Format

请输出中文评审报告，结构如下：

# Forge PRD 评审报告

## 总体结论

用 3-6 条 bullet 给出总体判断。

## 主要问题

按严重程度排序。每条包含：

- 问题
- 影响
- 建议修改
- 涉及章节或关键词

## 结构调整建议

给出建议的 PRD 章节结构。如果当前结构已经合理，请说明只需微调。

## 冗余与可迁移内容

列出哪些内容应从 PRD 移到：

- `docs/concepts/lifeform-spec.md`
- `docs/concepts/workflow-spec.md`
- `docs/concepts/skill-spec.md`
- `docs/concepts/context-pack.md`
- `docs/architecture/runtime-adapters.md`

## 术语一致性检查

列出：

- 应作为 canonical 的术语
- 应避免或删除的术语
- 容易混淆的术语对

## MVP 范围评审

判断 Must / Should / Could / Will Not 是否合理，并给出调整建议。

## 可执行修改清单

给出按优先级排序的修改清单，尽量具体到章节。

## 最终建议

说明这份 PRD 是否已经适合作为 v0.1 产品基线；如果还不适合，说明最小必要修改。

## Constraints

- 不要修改文件。
- 不要泄露或猜测任何凭据。
- 正文用中文；英文术语、文件名、字段名可以保留英文。
- 保持评审直接、具体、可执行。
