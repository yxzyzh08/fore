# Track 00 Notes

## 0.1 Product Cut

0.1 先证明 Factory Architect 能把意图变成可审阅、可验证、可编译的 canonical assets。交互体验可以很薄，甚至先由 prompt + session file + manual approval 完成；关键是形成稳定产品闭环。

## Why Factory Architect Comes First

Forge 是 AI 生命体工厂。如果 0.1 只能手写 schema 和示例，产品假设还没有被真正验证。Factory Architect 让 Forge 有一个实际入口：从“我想要一个什么样的 AI 生命体”开始，持续澄清并沉淀 Lifeform 定义。

## Why It Is Not A Runtime

Factory Architect 不执行 Lifeform Runtime Instance。它生成和治理 canonical assets；Hermes / OpenClaw 才运行编译后的 Runtime Projection。

## Design Principles

- 文件优先：0.1 所有关键输出都应可 diff、可审阅、可恢复。
- 人类批准优先：长期资产变更必须有 approval / disposition。
- Runtime-agnostic：0.1 Hermes-first，但不把 Hermes 写死进 canonical assets。
- Workspace isolation：Workspace context 默认不污染 Lifeform-level memory。
- Local constraints priority：目标 Workspace 本地规则高于 Lifeform Policy。

## 0.1 Closed Answers

- `forge design` 不作为 0.1 release gate；最小实现是 Factory Architect prompt / checklist + session file。
- `LifeformDesignSession` 采用 `design-sessions/<session-id>/session.yaml` 作为必需记录。
- 状态机最小覆盖 `draft`、`awaiting_approval`、`approved`、`rejected`、`deferred`、`applied`。
- Approval disposition 与 Conflict Report 是 0.1 governance gate 的一部分。

## Open Implementation Notes

- `LifeformDesignSession` 的完整 transcript 格式可以延后；0.1 只要求可恢复、可 diff 的 `session.yaml`。
- `forge design` 可以延后；0.1 最小实现可以是 session template + validation。
- 需要避免让 Factory Architect 变成“自动生成一堆 YAML”的工具；它的核心价值是澄清、共识、治理和可追溯设计。
