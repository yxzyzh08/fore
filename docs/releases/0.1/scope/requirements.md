# Forge 0.1 Requirements

## Requirement Baseline

Forge 0.1 的需求主线是：用 Factory Architect 驱动一个可恢复的 Lifeform 设计闭环，把人的自然语言意图转化为可审阅、可验证、可编译到 Hermes 的 canonical assets，并以 `research-dev` 管理 Forge 本仓库作为第一个真实自举样例。

本文件是 0.1 scope 下的唯一版本需求源。`prd-delta.md` 只记录本版本相对长期 PRD 的变化，不是独立需求源。

本文件中的 ID 是 0.1 验收、实现、review 和 evidence 的稳定追踪键。需求实质变化时，应新增 ID 或显式标记 `supersedes`，不要复用旧 ID 表达不同需求。

0.1 不追求完整平台能力。它只证明 Forge 作为 AI 生命体工厂 / Control Plane 的最小闭环成立。

```text
Intent
  -> Factory Architect
  -> LifeformDesignSession
  -> Draft canonical assets
  -> Human approval
  -> Validate
  -> Hermes compile
  -> Review generated projection
```

## ID Scheme

- `F0.1-REQ-*`：0.1 Must Have functional requirements。
- `F0.1-XREQ-*`：跨功能治理、边界、证据和过程要求。
- `F0.1-SHOULD-*`：0.1 尽量完成但不阻塞 release 的要求。
- `F0.1-COULD-*`：可选增强，不进入 release gate。
- `F0.1-WONT-*`：0.1 明确不做的范围。

## Core Hypothesis

如果 Forge 能以文件化 canonical assets 定义 `research-dev` Lifeform，并把它附着到 Forge Workspace 后编译为 Hermes 可消费 projection，那么 Forge 的核心产品假设成立：

- Lifeform 可以脱离单次 prompt 或单个 Runtime，被长期定义、审阅和演进。
- Workspace context 可以与 Lifeform 身份分离，避免项目上下文污染。
- Runtime / Executor 只是执行层，Forge 才是 canonical source 和治理层。
- 人类批准可以成为长期资产变更的默认 gate。

## Primary User

0.1 的主要用户是 Forge 的创建者 / maintainer，使用 Forge 自举 `research-dev` Lifeform 来继续开发 Forge 本身。

次要用户只作为设计验证对象：

- `novelist`：验证 Forge 不只适用于软件开发。
- 未来客服 / service workflow Lifeform：验证长期 standby service 方向，但不进入 0.1 Must Have。

## End-to-End Paths

### Path 1: Design Research-Dev Lifeform

用户输入自然语言目标，Factory Architect 创建或恢复 `LifeformDesignSession`，通过固定问题集澄清目标、边界、工具权限、工作流、文档结构、Workspace 范围和学习规则，产出 `research-dev` 的 canonical draft。

覆盖需求：`F0.1-REQ-1`、`F0.1-REQ-2`、`F0.1-REQ-3`、`F0.1-REQ-4`、`F0.1-XREQ-1`。

### Path 2: Validate Canonical Assets

Forge 本地控制平面入口执行 validation，检查核心 schema、必填字段、workflow reference、workspace attachment 和 ContextPack 关联。

覆盖需求：`F0.1-REQ-5`、`F0.1-REQ-6`、`F0.1-XREQ-2`。

### Path 3: Compile to Hermes Projection

Forge 将 `research-dev` 的 canonical assets 编译为 Hermes Runtime Projection，包括 profile、system prompt、skills、memory seed、runtime notes 和 manifest。

覆盖需求：`F0.1-REQ-7`、`F0.1-XREQ-2`、`F0.1-XREQ-3`。

### Path 4: Govern Long-Term Changes

Factory Architect 或 Runtime 运行结果提出的长期 Memory、Skill、ContextPack 或模板变化，不能直接固化，必须进入 proposal / approval / disposition 记录。

覆盖需求：`F0.1-XREQ-1`、`F0.1-XREQ-4`。

## Must-Have Requirements

### F0.1-REQ-1 Factory Architect Bootstrap

Forge 0.1 必须定义 Factory Architect 作为内置 bootstrap module / 设计角色，用于把用户的 Lifeform 目标转化为可追踪的设计会话和 draft canonical assets。

最低要求：

- 定义 Factory Architect 的职责、输入、输出、边界和不负责事项。
- 支持围绕目标、Workspace、工具权限、工作流、文档结构、学习规则和治理 gate 的澄清。
- 0.1 最小入口可以是文档化 prompt / checklist + `design-sessions/<session-id>/session.yaml`；交互式 `forge design` 不作为 release gate。
- 能解释 `research-dev` Lifeform 是如何由 bootstrap path 产生或维护的。
- 明确 Factory Architect 在 0.1 中不是完整可治理 Lifeform，也不是 Runtime。

### F0.1-REQ-2 LifeformDesignSession Record

Forge 0.1 必须定义可恢复的 `LifeformDesignSession` 最小记录格式，用于保存 Lifeform 设计过程和阶段性共识。

最低要求：

- 采用目录式、YAML-first 记录：`design-sessions/<session-id>/session.yaml` 是必需文件，`transcript.md`、`approvals/*.yaml`、`conflict-report.md` 是可选证据。
- 记录 session id、目标 Lifeform、用户意图、目标 Workspace、澄清问题、已决策项、开放问题和 draft asset references。
- 记录设计状态，最小状态集为 `draft`、`awaiting_approval`、`approved`、`rejected`、`deferred`、`applied`。
- 记录 provenance / timestamp / authoring context，使后续 review 能追溯来源。
- 支持从文件恢复设计会话，不依赖单次聊天上下文。

### F0.1-REQ-3 Research-Dev Canonical Assets

Forge 0.1 必须提供 `research-dev` Lifeform 的最小 canonical assets，作为 Forge 自举开发的第一个真实样例。

最低要求：

- `research-dev` 定义包含 `charter`、目标能力、约束、skill policy 和最小 `workflow_spec`。
- `workflow_spec` 使用 actor / node / gate / result contract 表达工作流，不使用顶层 `delegation_policy`；依据见 `docs/concepts/workflow-spec.md`。
- 沟通行为通过 Skill 或节点级 override 表达，不使用顶层 `communication_policy`；依据见 `docs/concepts/skill-spec.md`。
- 0.1 只要求覆盖软件研发 happy path：`intake -> contract -> execute -> review -> deliver -> reflect`。
- `research-dev` 的定义能被 validation 和 Hermes compile path 消费。

### F0.1-REQ-4 Workspace Attachment And ContextPack

Forge 0.1 必须定义 Forge 本仓库作为 Workspace 的 attachment 和 ContextPack，使 `research-dev` 能附着到项目上下文而不污染 Lifeform 身份。

最低要求：

- Workspace record 能表达项目路径、文档结构、开发约束和本地 instructions。
- ContextPack 能表达与 Forge 本仓库相关的上下文、约定、任务边界和排除项。
- Lifeform identity 与 Workspace-specific context 分离。
- 多 Workspace attachment 的设计方向写入 `docs/concepts/context-pack.md`，即使 0.1 只实现 Forge 本仓库样例。

### F0.1-REQ-5 Schema And Semantic Validation

Forge 0.1 必须提供核心 schema / semantic validation，证明 canonical assets 不是纯文档草案。

最低要求：

- `schemas/*.schema.json` 可解析，并覆盖 `LifeformSpec`、`WorkflowSpec`、`SkillSpec`、`ContextPack` 的核心必填字段；0.1 的 canonical validation 实例只校验 `research-dev` 当前存在的 LifeformSpec / WorkflowSpec / ContextPack，`SkillSpec` schema 由 scaffold validation 解析并留待独立 SkillSpec 实例出现后纳入 canonical validation。
- validation 分为三层：scaffold validation、canonical asset validation、projection validation；`scripts/validate_scaffold.py` 只覆盖 scaffold。
- canonical asset validation 能检查 `workflow_spec` 的 start node、end node、actor reference 和 node reference。
- canonical asset validation 能检查 Workspace attachment 与 ContextPack 的 lifeform / workspace 关联。
- projection validation 能检查 generated marker、manifest、source hash 和 drift baseline。
- 失败时错误信息必须指出文件、字段或语义关系，以及失败原因。

### F0.1-REQ-6 Local Forge Control-Plane Entry

Forge 0.1 必须提供本地 deterministic control-plane entry，用于执行 validation 和后续 compile，而不是把 Forge 表达为 Runtime。

最低要求：

- Release gate 入口必须能对 `research-dev` canonical assets 与 Forge Workspace 执行 schema + semantic validation，例如 `forge validate research-dev --workspace forge` 或 0.1 等价命令。
- 不依赖网络、外部凭据或特定 Runtime 才能完成 canonical asset validation。
- 文档必须明确 Forge CLI / library 是工厂控制平面，不运行在 Hermes / OpenClaw 上。
- 0.1 可以保留 `scripts/validate_scaffold.py` 作为 scaffold 完整性过渡入口，但它不能单独作为 `F0.1-REQ-6` release gate 证据。

### F0.1-REQ-7 Hermes Adapter Compile Output

Forge 0.1 必须定义并尽量生成 Hermes-first Runtime Projection 的最小 compile output。

最低要求：

- 最小输出文件固定为 `profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md` 和 `.forge/manifest.json`。
- Projection 必须可读、可审阅、带来源信息，并明确不是 canonical source。
- 默认输出位置是 `build/hermes/research-dev/`；如提交示例 projection，应位于 `examples/projections/hermes/research-dev/`。
- Compile contract 应保持 runtime-agnostic，避免把 Hermes 细节写回 canonical spec。
- OpenClaw compatibility 是 design guardrail；0.1 不实现 OpenClaw Adapter prototype。

### F0.1-REQ-8 Documentation Lifecycle And Release Package

Forge 0.1 必须保持文档生命周期清楚，使后续版本能沿用同样结构。

最低要求：

- PRD、concepts、architecture、decisions、reviews、releases 的职责边界清楚。
- `docs/releases/<version>/` 使用裸版本号，例如 `0.1`，不使用 `v0.1` 或 `docs/iterations/`。
- Review artifacts / prompts / reports / dispositions 统一保存在 `docs/reviews/`。
- Release package 不维护版本内 `reviews/` 目录，只在 acceptance evidence 中引用 review 证据。
- 0.1 结束前，稳定长期事实应回写到 PRD、concepts、architecture 或 decisions。

## Cross-Cutting Requirements

### F0.1-XREQ-1 Human Approval Gate

Forge 0.1 必须把人类批准作为长期资产变更的默认 gate。

最低要求：

- Draft canonical assets 写入、workspace projection 覆盖、长期 Memory / Skill / template 固化前必须可审阅。
- Approval / rejection / deferred disposition 必须能记录到文件或 evidence。
- 最小 disposition 字段包括：`id`、`related_session_id`、`asset_ref`、`change_type`、`proposed_change`、`proposer`、`approver`、`status`、`decided_at`、`rationale`、`evidence_refs`。
- `LifeformDesignSession` 必须能通过 disposition 从 `awaiting_approval` 转入 `approved`、`rejected` 或 `deferred`。
- 本地 Workspace 指令 / 安全约束与 Lifeform Policy 冲突时必须生成 Conflict Report，不得静默覆盖。
- Runtime 或 Executor 运行结果不能无审批直接提升为 Lifeform-level memory、Skill 或 template evolution。

### F0.1-XREQ-2 Runtime And Executor Boundary

Forge 0.1 必须持续保持 Forge / Runtime / Executor 边界一致。

最低要求：

- Forge 是 control plane / factory / canonical source owner。
- Hermes / OpenClaw 是 Runtime Engine，读取 projection 并运行 Lifeform Runtime Instance。
- Claude Code / Codex 是 Executor，被 Runtime 或 workflow 节点调用，不是一等 Runtime。
- 文档、schema 和 adapter 设计不得把 Executor 当作 Runtime 或 canonical owner。

### F0.1-XREQ-3 Generated Projection Provenance And Drift Detection

Forge 0.1 必须定义 generated projection 的 provenance 和 drift detection 原则。

最低要求：

- Generated files 使用短 marker 或 manifest 指明来源。
- `.forge/manifest.json` 或等价 manifest 记录 source mapping、hash、runtime target 和生成时间。
- 最小 manifest 字段包括：`manifest_version`、`projection_id`、`runtime.target`、`runtime.adapter_version`、`lifeform.id`、`workspace.id`、`sources[]`、`generated_at`、`generator.name`、`generator.version`、`drift.baseline_hash`。
- 覆盖 workspace projection 前必须检测 drift，并提示人工审阅。
- Generated projection 不能被误认为 canonical source。

### F0.1-XREQ-4 Progress And Evidence Discipline

Forge 0.1 必须把进度和验收证据作为 release lifecycle 的一部分维护。

最低要求：

- 修改 Forge 仓库文件的任务完成前，必须更新 `progress.md` 并追加 `progress-history.md`。
- `docs/releases/0.1/acceptance/checklist.md` 必须按 requirement ID 追踪验收条件。
- `docs/releases/0.1/acceptance/evidence-index.md` 必须索引命令输出、文件路径、人工评审或 disposition。
- Executor instructions 应提示 Codex、Claude Code 和其他 agent 遵守 progress 规则。

## Should Have

### F0.1-SHOULD-1 Novelist Seed

`novelist` Lifeform 可作为轻量示例 seed，用于验证 Forge 不只适用于软件开发，但不要求完整闭环。

### F0.1-SHOULD-2 Service Workflow Concept Note

0.1 可保留 `service_workflow` 客服 / standby service Lifeform 的概念验证文档，但不要求 runtime 可运行。

### F0.1-SHOULD-3 OpenClaw Compatibility Note

0.1 应说明 OpenClaw compatibility 方向，但不实现 OpenClaw Adapter prototype。

### F0.1-SHOULD-4 Runtime Result Ingestion Draft

0.1 可提供 Runtime Result Ingestion 设计草案，说明 Forge Adapter 如何读取 Runtime session / trajectory / log / task result 并归一化为受治理记录。

### F0.1-SHOULD-5 Skill Proposal Workflow Example

0.1 可提供 Skill Proposal Workflow 的最小示例，用于说明长期 Skill 演进必须经过 proposal / review / approval。

## Could Have

### F0.1-COULD-1 Interactive Forge Design

更友好的交互式 `forge design` 对话体验。

### F0.1-COULD-2 Example Hermes Projection

示例 Hermes projection 提交到 `examples/projections/hermes/research-dev/`。

### F0.1-COULD-3 Richer Drift Diff

更完整的 Drift Detection diff 展示。

## Will Not Have

### F0.1-WONT-1 Multi-User Cloud Service

0.1 不做完整多用户 Cloud Service。

### F0.1-WONT-2 Web Or TUI Product Interface

0.1 不做 Web / TUI 产品界面。

### F0.1-WONT-3 Full Runtime Implementation

0.1 不实现完整 Runtime。

### F0.1-WONT-4 OpenClaw Adapter Prototype

0.1 不实现 OpenClaw Adapter prototype。

### F0.1-WONT-5 Evolution Proposal Generator

0.1 不实现完整 Evolution Proposal Generator。

### F0.1-WONT-6 Automatic Internet Research

0.1 不自动调研互联网并生成 Lifeform。

### F0.1-WONT-7 Approval-Free Long-Term Asset Persistence

0.1 不允许无需批准的长期 Memory、Skill 或模板自动固化；本项与 `F0.1-XREQ-1` 互为边界和验收约束。

### F0.1-WONT-8 Executors As First-Class Runtimes

0.1 不把 Claude Code、Codex 或其他 Executor 当作一等 Runtime。

## Track Mapping

| Requirement | Primary Track | Notes |
| --- | --- | --- |
| `F0.1-REQ-1` | `tracks/00-factory-architect-bootstrap/` | Factory Architect bootstrap scope |
| `F0.1-REQ-2` | `tracks/00-factory-architect-bootstrap/` | LifeformDesignSession format |
| `F0.1-REQ-3` | `tracks/01-schema-and-validation/` | `research-dev` canonical assets |
| `F0.1-REQ-4` | `tracks/01-schema-and-validation/` | Workspace attachment and ContextPack |
| `F0.1-REQ-5` | `tracks/01-schema-and-validation/` | Schema / semantic validation |
| `F0.1-REQ-6` | `tracks/01-schema-and-validation/` | Local validation entry |
| `F0.1-REQ-7` | `tracks/02-hermes-adapter/` | Hermes projection compile contract |
| `F0.1-REQ-8` | `tracks/03-doc-lifecycle/` | Release and review lifecycle |
| `F0.1-XREQ-1` | `tracks/00-factory-architect-bootstrap/` | Approval gates |
| `F0.1-XREQ-2` | `tracks/02-hermes-adapter/` | Runtime / Executor boundary |
| `F0.1-XREQ-3` | `tracks/02-hermes-adapter/` | Generated marker and manifest |
| `F0.1-XREQ-4` | `tracks/03-doc-lifecycle/` | Progress and evidence discipline |

## Success Criteria

0.1 可以发布的条件：

- 用户能从 `research-dev` 目标进入 Factory Architect 设计流程，并得到可恢复的 `LifeformDesignSession` 记录。覆盖 `F0.1-REQ-1`、`F0.1-REQ-2`。
- `research-dev` canonical assets 和 Forge Workspace ContextPack 能通过 validation。覆盖 `F0.1-REQ-3`、`F0.1-REQ-4`、`F0.1-REQ-5`、`F0.1-REQ-6`。
- Hermes Adapter 能生成或清晰定义最小可审阅 Runtime Projection。覆盖 `F0.1-REQ-7`。
- 生成 projection 明确标记来源和非 canonical 地位。覆盖 `F0.1-XREQ-3`。
- 文档中 Forge / Runtime / Executor 边界无冲突。覆盖 `F0.1-XREQ-2`。
- 长期资产变更必须有人类批准的治理路径被文档化并有示例。覆盖 `F0.1-XREQ-1`。
- `docs/releases/0.1/acceptance/evidence-index.md` 能按 requirement ID 索引 0.1 的验收证据。覆盖 `F0.1-XREQ-4`。
