# Forge 0.3 PRD Delta

## Delta Summary

0.3 不改变 Forge 的长期定位：Forge 仍是 AI 生命体工厂 / control plane，Hermes 是 Runtime Engine，Claude Code / Codex 是 Executor。

0.3 对 PRD 的新增强调是：创建新 AI Lifeform 的产品路径必须是持续人机沟通，而不是一键生成。CLI 可以帮助创建、恢复、校验和编译，但不能替代 human dialogue、review 和 approval。

## From 0.2 To 0.3

0.2 证明 Runtime output 可以通过 `RunRecord` 回到 Forge governance。

0.3 要证明：在 Runtime output 回流之前，Forge 也能把“人类想创建一个生命体”的持续沟通过程变成可恢复、可审阅、可验证的 design session，并最终交付 Hermes Runtime Instance handoff。

## PRD Sections Reinforced

- PRD 4.2 `Create a Research Development Lifeform`：持续访谈、生成 draft、请求批准、编译 Runtime assets。
- PRD 5.1 `Factory Flow`：human intent -> LifeformDesignSession -> draft assets -> approval -> Runtime projection -> Runtime result feedback。
- PRD 5.2 `Runtime Instance`：Hermes Runtime Instance 是运行中的生命体实例，不是 Forge canonical source。
- PRD 6.x canonical assets：长期资产变更需要 approval、diff、changelog 和 rollback。

## New Product Constraint For 0.3

0.3 文档、验收和实现不得将 `forge design` 或任何 helper 描述为“一键生成新生命体”。正确表述是：helper 支持持续设计会话的创建、恢复、验证、draft generation 和 Hermes handoff。

## Runtime Delta

0.3 暂时只考虑 Hermes Runtime Instance：

- Hermes 是运行 Lifeform projection 的 Runtime Engine。
- Hermes Profile / System Prompt / Skills / Memory Seed / runtime notes 仍是 projection。
- Runtime Instance handoff 可以记录如何在 Hermes 中运行，但不要求 Forge 变成 Hermes process manager。
- OpenClaw-compatible 仍保留在 canonical model，但 OpenClaw Adapter 不进入 0.3 release gate。

## Factory Architect Boundary For 0.3

0.3 不要求 Factory Architect 自己成为独立 Lifeform，也不要求为 Factory Architect 生成独立 Hermes projection。Factory Architect 仍是 Forge control-plane 侧设计角色；0.3 的 Hermes Runtime Instance handoff 只针对被 human 批准的新 sample Lifeform。
