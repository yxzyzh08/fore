# Forge 0.1 PRD Delta

## Purpose

0.1 的版本需求文档是 `docs/releases/0.1/scope/requirements.md`。

长期产品事实源仍是 `docs/prd/forge-prd.md`。本文件只记录 0.1 版本相对长期 PRD 的新增、延后和已决策变化，用来辅助后续回写 PRD；它不是 0.1 的需求源。

## Added for 0.1

- 将 0.1 MVP 明确为 Factory Architect 驱动的 Lifeform 定义闭环，而不只是 schema / docs scaffold。
- 引入 Factory Architect bootstrap module：Forge 内置设计角色、启动入口和 `LifeformDesignSession` 编排器。
- 引入 `LifeformDesignSession` 的最小需求：记录目标、澄清问题、关键决策、draft assets、approval state 和 handoff。
- 明确本仓库作为 `research-dev` Lifeform 的首个 Workspace 自举。
- 增加 Forge Workspace Attachment 与 ContextPack 的 0.1 验收要求。
- 增加本地 deterministic control-plane 入口要求：可先用 Python CLI / script 实现，但语言不是产品原则。
- 增加 Hermes Adapter 最小 compile output 要求：Profile、system prompt、skills、memory seed、runtime notes 和 manifest。
- 增加 generated projection marker、manifest 和 drift detection 原则。
- 增加长期资产变更的人类批准 gate：Memory、Skill、ContextPack、template evolution 不得由 Runtime / Executor 自动固化。
- 增加文档评审目录 `docs/reviews/`。
- 增加产品版本发布文档包目录 `docs/releases/`。
- 增加 `docs/releases/0.1/design-contract.md` 作为 requirements baseline review 后的设计阶段入口。

## Resolved for 0.1

- Forge 0.1 需要本地 control-plane executable / library；实现语言可以先是 Python，但不作为长期产品原则。
- Runtime Projection 默认作为 build artifact；只有示例 projection 可以提交到 `examples/projections/<runtime>/<lifeform>/`。
- ContextPack 采用双层策略：Forge 保存 canonical ContextPack，目标 Workspace 保存 runtime/executor-specific projection。
- Memory 默认 workspace-scoped；lifeform-level memory 只允许少量显式批准的稳定偏好和通用能力。
- 本地 Workspace 指令 / 安全约束优先于 Lifeform Policy；冲突时 Forge 生成 Conflict Report，不自动覆盖本地规则。
- Generated Context File 使用短 generated marker，并由 `.forge/manifest.json` 记录 provenance、hash 和 source mapping。
- `forge design` 不作为 0.1 release gate；0.1 以文件化 Factory Architect prompt / checklist 和 `design-sessions/<session-id>/session.yaml` 证明设计闭环。
- `LifeformDesignSession` 采用目录式、YAML-first 记录：必需 `session.yaml`，可选 transcript、approval records 和 conflict report。
- Hermes Adapter 0.1 最小输出固定为 `profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md`、`.forge/manifest.json`。
- `research-dev` WorkflowSpec 0.1 只覆盖软件研发 happy path，不实现完整 research loop 或 service workflow。
- validation 分为 scaffold validation、canonical asset validation、projection validation；`validate_scaffold.py` 不等于 release gate。

## Deferred

- OpenClaw Adapter 最小 prototype 延后到 0.1 之后，0.1 只保留兼容设计。
- Web/TUI 界面延后。
- Evolution Proposal Generator 延后。
- 完整 Runtime Result Ingestion 延后，0.1 只记录 adapter 读取 runtime artifacts 的边界。
- 完整多用户 Cloud Service 延后。
- 完整 service workflow Runtime 示例延后。
- 交互式 `forge design <lifeform>` 延后；0.1 只要求文件化设计闭环。

## Design Contract Closure

以下 requirements baseline 后的 design contract inputs 已在 0.1 内落成文件、字段和命令：

- `LifeformDesignSession` schema、示例和 approval 状态机。
- canonical asset validation 命令、semantic checks、negative tests 和 captured validation run。
- Hermes Adapter compile contract、manifest sample、generated marker、source checksum 和 drift baseline。
- 0.1 must-have evidence index 中的 Pending / Partial 项已关闭；`F0.1-SHOULD-4` 作为 carryover / partial evidence 留到 0.2。
