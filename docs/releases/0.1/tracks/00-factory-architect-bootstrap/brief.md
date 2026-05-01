# Track 00: Factory Architect Bootstrap

## Goal

把 Factory Architect 定义为 Forge 0.1 的内置设计角色、启动入口和 `LifeformDesignSession` 编排器，让 Forge 可以从自然语言意图进入可审阅的 Lifeform 定义流程。

Factory Architect 在 0.1 不是完整 Runtime，也不是完整可治理 Lifeform。它是 Forge 自举阶段的产品能力：帮助用户持续澄清一个 Lifeform 应该是什么、如何工作、使用哪些 Workspace、如何治理长期资产，并生成 draft canonical assets 供人类批准。

## Scope

- 定义 Factory Architect 的职责、边界、输入和输出。
- 定义 `LifeformDesignSession` 的最小记录要求。
- 定义从用户 intent 到 draft canonical assets 的 happy path。
- 定义 human approval gate：写入 canonical assets、覆盖 projection、固化长期 Memory / Skill / template 前必须人工批准。
- 以 `research-dev` 管理 Forge 本仓库作为 0.1 自举样例。

## Inputs

- 用户自然语言意图和约束。
- 目标 Lifeform 名称、使命、适用 Workspace 和工作类型。
- 现有 PRD、concept docs、architecture docs、local instructions。
- Runtime 目标：0.1 默认 Hermes-first，同时保持 OpenClaw-compatible。

## Outputs

- `LifeformDesignSession` 记录。
- Draft `LifeformSpec` / `WorkflowSpec` / `SkillSpec` / `ContextPack`。
- Open questions、risk notes、conflict report。
- Approval request / disposition records。
- Handoff 给 validation 和 Hermes compile 的输入。

## Boundaries

- Factory Architect 不直接运行用户任务；Runtime Engine 运行 Runtime Projection。
- Factory Architect 不绕过人类批准写入长期资产。
- Factory Architect 不把 Claude Code / Codex 当作一等 Runtime。
- Factory Architect 生成的是 draft canonical assets；被批准后才进入 canonical source。
