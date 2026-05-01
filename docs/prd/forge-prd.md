# Forge PRD

**产品名称:** Forge  
**产品口号:** Forge 设计 AI 生命体，Runtime 让它们运行起来。  
**产品定位:** Forge 是 AI 生命体工厂和控制平面，用于定义、生成、治理、评估和进化 AI 生命体。  
**状态:** Draft v0.3  
**日期:** 2026-04-30

---

## 1. Overview

Forge 的目标不是再造一个 Agent Runtime，而是在 Runtime 之上建立 AI 生命体的工厂层。

```text
Forge               = AI 生命体工厂 / Control Plane
Hermes / OpenClaw   = AI 生命体 Runtime / Execution Plane
Claude Code / Codex = Runtime 可调用的 Executor
```

在本 PRD 中，AI 生命体（`Lifeform`）指由 Forge 设计和治理的长期 AI 协作者定义。它不是一个 Prompt，也不是一次会话，而是一组可治理、可版本化、可编译到不同 Runtime 的 canonical assets，至少包含 `LifeformSpec`、`WorkflowSpec`、`SkillSpec`、`ContextPack`、Runtime Target 和评估标准。

因此，本 PRD 不是某个 AI 生命体本身的定义；它定义的是 Forge 这个产品如何创建、治理、编译和演进 AI 生命体。具体某个生命体的定义保存在对应的 `LifeformSpec` 中，例如 `lifeforms/research-dev/lifeform.yaml`。

Forge 负责把人类意图转化为可审阅、可验证、可运行、可回滚的生命体资产；Hermes/OpenClaw 负责实际运行生命体；Claude Code/Codex 等 Executor 只在 Runtime 控制下执行专项节点。

Forge 不是 Agent Runtime，不是 Prompt Library，也不是 Hermes 或 OpenClaw 的薄封装。Forge 拥有 canonical `LifeformSpec`、`WorkflowSpec`、`SkillSpec` 和 `ContextPack`；Runtime 和 Executor 消费的是这些 canonical assets 的编译视图。

---

## 2. Problem

现有 Agent 系统通常聚焦执行层：接收消息、调用工具、检索记忆、修改文件、运行命令和交付回复。它们缺少面向 AI 生命体的上层生命周期管理：

- 如何从人类意图持续访谈并形成生命体定义。
- 如何保持生命体的长期身份、边界和工作方式稳定。
- 如何在任务执行前形成 Task Contract。
- 如何把工作流、Skill、工具、上下文和评估标准治理为长期资产。
- 如何在不同 Runtime 之间保持同一套 canonical 定义。
- 如何从运行记录中学习，但避免无审批地修改长期模板。
- 如何版本化、评审、发布、回滚和演进生命体。

Forge 解决的是这些执行 Runtime 之上的工厂层问题。

---

## 3. Goals and Non-Goals

### 3.1 Goals

- 通过可恢复的 AI 辅助访谈流程创建具体 AI 生命体的 canonical 定义。
- 定义稳定的 `LifeformSpec`、`WorkflowSpec`、`SkillSpec` 和 `ContextPack`，作为每个 Lifeform 的事实源。
- 支持任务型 `task_workflow` 和长期待命型 `service_workflow`。
- 将生命体编译到 Hermes 和 OpenClaw，保持 Core runtime-agnostic。
- 清晰区分 Forge、Runtime、Runtime Instance、Executor 和 Human 的职责。
- 将 Memory、Skill、模板和文档结构作为受治理资产管理。
- 支持一个 Lifeform 附着到多个 Workspace，避免跨项目上下文污染。
- 在长期资产变更前要求人类审批，并保留版本、Diff、Changelog 和 Rollback 路径。

### 3.2 Non-Goals

Forge v1 不做以下事情：

- 不重建通用 Agent Runtime。
- 不直接替代 Hermes、OpenClaw、Claude Code 或 Codex。
- 不自己管理底层 Model Routing、Session Storage、Gateway、Cron、Memory Runtime 或 Tool Execution。
- 不把 Claude Code 或 Codex 作为一等 Runtime，也不为它们提供独立 Runtime Adapter。
- 不绕过 Runtime 直接调度 Executor。
- 不在无人类批准的情况下自动修改已发布 Lifeform、Skill 或模板。
- 不把零散 Prompt 文件当作没有 Schema、校验和治理的长期事实源。

---

## 4. Target Users and Use Cases

### 4.1 Target Users

主要用户是技术创作者和团队：希望为编码、写作、研究、产品工作、客服或个人运营创建长期专用 AI 协作者的人。

次要用户包括：

- 构建可复用 AI 协作者模板的开发者。
- 希望治理 AI 角色行为、权限和演进边界的团队。
- 探索持久化 AI Agent 和自我改进流程的研究者。
- 希望拥有长期创作搭档的作家和创作者。

### 4.2 Primary Use Cases

#### Create a Research Development Lifeform

用户表达：

```text
为我的编码项目创建一个研发 AI 生命体。
```

Forge 应开启 `LifeformDesignSession`，围绕项目类型、工作方式、编码权限、Review 预期、工具权限、文档结构和学习规则持续访谈；达成阶段性共识后生成 `LifeformSpec` 草案、解释权衡、请求批准，并编译 Runtime 资产。

#### Create a Novel Writer Lifeform

用户表达：

```text
创建一个能和我共同创作长篇小说的小说作家 AI 生命体。
```

Forge 应围绕题材、目标读者、文风、Canon、修订流程、禁区和记忆边界持续访谈；生成 Creative Contract、Style Bible、Memory Seed 和 Runtime 资产。

#### Operate a Customer Support Lifeform

用户表达：

```text
创建一个客服 AI，平时待命，收到投诉后受理、分类、回复或升级给人工。
```

Forge 应生成 `service_workflow`，声明 `standby_node`、事件 `triggers`、投诉处理节点、人工升级 gate、CaseRecord 和处理后回到 standby 的规则。

#### Evolve a Lifeform After Work

用户表达：

```text
检查 research-dev 最近五个任务，并建议模板改进。
```

Forge 应通过 Runtime Adapter 导入 session、trajectory、log、task state 或结果摘要，识别重复摩擦和成功模式，生成 Memory Update、SkillProposal 或 Template Evolution Proposal，并在长期资产变更前请求人类批准。

#### Compare Lifeform Versions

用户表达：

```text
比较 novelist v0.2 和 v0.3。
```

Forge 应展示语义差异、行为影响、高风险变更和 Rollback 选项。

---

## 5. Product Model

### 5.1 Factory Flow

Forge 创建或修改 Lifeform 的流程是持续设计过程，不是一条命令生成定义：

```text
人类意图
  -> Forge 创建或恢复 LifeformDesignSession
  -> Factory Architect 持续访谈、调研、澄清目标和边界
  -> 双方形成阶段性共识
  -> Forge 生成 LifeformSpec / SkillSpec / ContextPack 草案
  -> Forge 做 Schema 校验、风险检查和 Runtime 兼容性检查
  -> 人类审阅、修订并批准
  -> Forge 写入 canonical assets
  -> Runtime Adapter 编译 Runtime-native / Executor-native 资产
  -> Hermes/OpenClaw 运行生命体
  -> Forge Adapter 收集运行结果并提出受治理的演进建议
```

`Factory Architect` 在 v0.1 中定位为 Forge 内置设计角色，优先通过 Hermes Profile 或等价 Runtime Projection 承载可恢复的设计会话。未来它可以演化为可复用 Lifeform，但 v0.1 不要求先把它产品化为独立生命体。

### 5.2 Core Concepts

| 概念 | 一句话定义 |
| --- | --- |
| `Lifeform` | 由一组 canonical assets 定义的长期 AI 协作者，不等于 PRD、Prompt、某次会话或某个 Runtime。 |
| `LifeformDesignSession` | 可恢复的长期设计会话，记录用户回答、假设、分歧、未决问题和阶段性决策。 |
| `LifeformSpec` | Lifeform 的 canonical 结构化定义。 |
| `WorkflowSpec` | Lifeform 的节点式工作流定义，包含 actor、nodes、rules、triggers、gate 和 result contract。 |
| `SkillSpec` | Forge 管理的 canonical Skill 定义，可编译为 Runtime/Executor 专属 Skill。 |
| `ContextPack` | Workspace 专属上下文包，是生成 `AGENTS.md`、`CLAUDE.md`、Memory、docs 等文件的 canonical 输入。 |
| `Runtime Adapter` | 将 Forge canonical assets 编译为某个 Runtime 可使用资产的转换器。 |
| `Executor` | Runtime 可调用的专项执行器，例如 Claude Code、Codex、OpenCode、Shell Tool 或 Subagent。 |
| `RunRecord` | 单次任务、事件或会话运行的通用受治理记录。 |
| `CaseRecord` | `service_workflow` 中面向投诉、工单、线索等业务 case 的 `RunRecord` 特化。 |

Runtime 系列术语关系：

| 术语 | 归属 | 说明 |
| --- | --- | --- |
| `Runtime Engine` | Hermes / OpenClaw | 实际提供 LLM loop、tool calling、session、memory、gateway 和执行能力。 |
| `Runtime Adapter` | Forge | 将 canonical assets 编译为 Runtime-native assets。 |
| `Runtime Projection` | 编译产物 | Hermes Profile、OpenClaw Agent 配置、Runtime Skill、Memory Seed 等。 |
| `Lifeform Runtime Instance` | Runtime | 运行中的生命体实例，例如某个 Hermes Profile + Session。 |

---

## 6. Canonical Assets Overview

PRD 只定义 canonical assets 的产品意图和治理边界。字段细节、完整 YAML 示例和 schema 规则放在 `docs/concepts/` 与 `docs/architecture/` 中维护。

### 6.1 LifeformSpec

`LifeformSpec` 是 Lifeform 的 canonical 事实源。建议高层字段如下：

```yaml
id: research-dev
name: Research Development Lifeform
version: 0.1.0
type: software_research_engineer
charter: {}
workflow_spec: {}
task_contract_policy: {}
tool_policy: {}
skill_policy: {}
context_policy: {}
learning_policy: {}
evolution_policy: {}
runtime_targets: {}
evaluation: {}
```

- `charter` 定义 Lifeform 是谁、为什么存在、长期追求什么、遵循哪些原则和边界。
- `workflow_spec` 定义任务或事件如何进入、由谁处理、如何跳转、如何 Review 和如何结束。
- `task_contract_policy`、`tool_policy`、`skill_policy`、`context_policy`、`learning_policy`、`evolution_policy` 定义跨节点共享的治理约束。
- `runtime_targets` 定义目标 Runtime 和 Adapter 配置。
- `evaluation` 定义成功指标、质量门槛、回归用例和人工评价维度。

`identity` 和 `mission` 不作为并列顶层字段；二者统一进入 `charter`。`delegation_policy` 和 `communication_policy` 也不作为顶层字段：Executor 委派属于 `workflow_spec.actors` 和节点；沟通方式属于节点引用的 Skill 或节点级 `communication` override。

详细字段说明见 `docs/concepts/lifeform-spec.md`。

### 6.2 Policies and Task Contract

`charter` 是高稳定字段，修改通常需要人工批准。它定义长期存在理由；`task_contract_policy` 定义单次任务开始前必须如何澄清目标、范围、交付物、约束和验收标准。

`tool_policy` 定义 Runtime 工具使用边界，例如哪些工具默认允许、哪些需要批准、哪些操作高风险。`skill_policy` 定义 Skill 如何选择、加载、复用、更新和进入 Proposal 流程。`context_policy` 定义 Lifeform 如何读取和更新 Workspace ContextPack。`learning_policy` 定义任务后如何沉淀经验。`evolution_policy` 定义长期模板、Skill 和 Policy 变更如何被评审、批准、版本化和回滚。

Task Contract 是单次任务前的人机约定，通常由 contract 节点产出，并在必要时要求用户批准。它不是 Lifeform 的长期身份，而是某次任务的执行边界。

详细说明见 `docs/concepts/lifeform-spec.md`。

### 6.3 WorkflowSpec

`WorkflowSpec` 是节点图，不是线性 phase list。它定义流程拓扑、actor、节点、条件跳转、循环、并行、人工 gate、触发器、结果契约和记录方式。

WorkflowSpec 必须支持两种模式：

| 模式 | 含义 | 示例 |
| --- | --- | --- |
| `task_workflow` | 一次性任务工作流，执行完进入 end node。 | 软件开发、文档修改、代码审查。 |
| `service_workflow` | 长期待命工作流，等待事件触发，处理完回到 standby。 | 客服、告警处理、销售线索跟进。 |

最小骨架：

```yaml
workflow_spec:
  mode: task_workflow
  start_node: intake
  end_nodes: [delivered, cancelled]
  actors:
    primary_runtime_instance: { type: runtime_instance }
    human: { type: human }
    codex_executor: { type: executor }
  nodes:
    intake: { type: task_intake, actor: primary_runtime_instance, next: contract }
    contract: { type: contract, actor: primary_runtime_instance, next: execute }
    execute: { type: execution, actor: primary_runtime_instance, next: review }
    review: { type: review, actor: primary_runtime_instance, next: deliver }
```

`actor` 不表示 Forge 直接启动 Executor。它只说明节点期望由谁执行；Runtime Adapter 会把 actor 编译成目标 Runtime 能理解的提示、Skill、approval gate、task state 或 Executor binding。

完整 `task_workflow` 和 `service_workflow` 示例见 `docs/concepts/workflow-spec.md`。

### 6.4 SkillSpec

Forge 拥有 canonical `SkillSpec`。Runtime Adapter 将其编译为 Runtime/Executor 专属 Skill 文件；Executor 侧文件是 Runtime Projection 的附属产物，不代表存在独立 Executor Adapter。

Skill 是可复用、可版本化、可评审的流程单元。沟通方式也应建模为 Skill，例如 `user-facing-delivery`、`concise-risk-reporting`、`requirements-clarification` 和 `approval-request`。

Executor 或 Runtime 可以提出 `SkillProposal`，但不能无审批地修改 canonical `SkillSpec`。生成的 Runtime/Executor Skill 文件应记录来源版本，并支持 Drift Detection。

详细说明见 `docs/concepts/skill-spec.md`。

### 6.5 ContextPack and Workspace

一个 Lifeform 可以附着到多个 Workspace。Lifeform 定义长期稳定；Workspace 承载项目、书籍、客户或业务场景的本地上下文。

`ContextPack` 是 canonical 输入；`AGENTS.md`、`CLAUDE.md`、`.agents/skills/`、`.claude/skills/`、`MEMORY.md`、`docs/` 等是从 ContextPack 投影出的 Runtime/Executor/Workspace 视图，不是 canonical 事实源。

Forge 应支持 `WorkspaceDocumentationProfile`，让同类型软件项目使用一致的 `progress.md`、`progress-history.md`、`CHANGELOG.md` 和 `docs/` 结构。默认保留 `docs/prd/` 作为产品事实源；`docs/requirements/` 只在需要独立需求追踪时启用。

详细说明见 `docs/concepts/context-pack.md`。

### 6.6 Records, Learning and Evolution

Forge 不把 Runtime 原始日志直接等同于长期记忆。Runtime Result Ingestion 应生成受治理的 `RunRecord`，并将原始日志作为可追溯证据保存或引用。

`RunRecord` 是通用运行记录；`CaseRecord` 是 `service_workflow` 中面向投诉、工单、线索等业务 case 的特化记录。Memory Update、SkillProposal、Policy Change 和 Template Evolution Proposal 都应从这些记录中归纳，而不是由 Executor 无审批直接固化。

---

## 7. Runtime and Executor Strategy

### 7.1 Runtime Boundary

Forge Core 不依赖 Hermes 或 OpenClaw 内部实现。Forge 拥有 canonical 定义，Runtime Adapter 负责把它们编译为目标 Runtime 可消费资产。

```text
LifeformSpec              = Forge 中的 canonical 生命体定义
Runtime Adapter           = 把 LifeformSpec 编译到某个 Runtime 的转换器
Runtime Projection        = 编译后的 Runtime-native 资产
Lifeform Runtime Instance = Runtime 中实际运行的生命体实例
```

Hermes/OpenClaw 是运行 Lifeform 的 Runtime Engine。所谓“Lifeform 自己执行任务”，实际指编译出的 Runtime Projection/Instance 在执行任务。

### 7.2 Initial Runtime Targets

v0.1 的第一个可运行 Runtime Adapter 明确为 Hermes Adapter。OpenClaw Adapter 保持兼容设计，可作为 v1 或 v1.1 目标。

Hermes Adapter 至少应能编译 Profile、System Prompt Fragment、Skill、Memory Seed、runtime notes 和 workflow/executor actor notes。OpenClaw Adapter 应编译为 OpenClaw Agent/Workspace/Identity/Memory/Skill 等等价资产。

详细 Adapter 设计见 `docs/architecture/runtime-adapters.md`。

### 7.3 Executor Boundary

Forge 不直接管理 Executor，也不绕过 Runtime 启动 Claude Code、Codex 或其他 Executor。Forge 只定义 WorkflowSpec 中的 actor、节点、结果契约和治理边界。

```text
Forge Core       = 定义 WorkflowSpec、Executor Actor 和治理意图
Runtime Adapter  = 编译 Runtime-specific Executor Binding
Runtime          = 实际决定、调度和约束 Executor
Executor         = 执行专项节点并返回 summary、diff、proposal 或 result file
Human            = 批准高风险节点和长期资产变更
```

Executor Context 是 Runtime Projection 的附属产物，由 Runtime Adapter 生成，不是独立 Adapter，也不代表 Claude Code/Codex 成为一等 Runtime。

### 7.4 Runtime Result Ingestion

Forge v1 不要求 Hermes 或 OpenClaw core hard dependency Forge。Forge Adapter 应优先读取 Runtime 已有数据：session export、trajectory export、task state、gateway log、agent log、最终回复、工具调用摘要和人工反馈。

只有当 Forge 需要实时事件流、统一 trace schema、强一致任务状态、自动回调或细粒度 provenance 时，才考虑 Runtime plugin、hook 或小型 Adapter 扩展。

---

## 8. Product Requirements

### 8.1 Lifeform Authoring

Forge 必须支持 AI 辅助创建和修改 Lifeform。

- 用户可以从自然语言意图开启或恢复 `LifeformDesignSession`。
- `LifeformDesignSession` 必须记录用户回答、设计假设、分歧点、未决问题和阶段性决策。
- Forge 在生成草案前必须澄清目标、边界、权限、评价标准和风险。
- Forge 可以建议 Archetype，但必须解释选择理由。
- 只有在阶段性共识形成后，Forge 才生成 `LifeformSpec` 草案。
- Forge 必须解释主要设计选择，并允许用户继续修订或回到访谈阶段。
- 发布前必须要求人类明确批准。

### 8.2 Schema and Validation

Forge 必须定义和校验核心 Schema。

- `LifeformSpec`、`WorkflowSpec`、`SkillSpec` 和 `ContextPack` 必须版本化。
- 必填字段、未知字段、extension namespace 和兼容性规则必须明确。
- Schema Validation 必须产出可执行的错误信息。
- 编译前必须校验 Runtime Target 兼容性。

### 8.3 Workflow and Contract

Forge 必须支持节点式工作流和任务契约。

- `workflow_spec` 必须支持 `task_workflow` 和 `service_workflow`。
- `workflow_spec` 必须支持 actor、nodes、rules、gate、result_contract、triggers、standby_node 和 end_nodes。
- `workflow_spec` 必须支持串行、条件分支、循环，并预留并行和 join 语义。
- 每个节点必须能声明输入、输出、prompt、Skill、policy 引用和跳转规则。
- `service_workflow` 必须能记录每次事件处理的 `CaseRecord`。
- Task Contract 必须能声明目标、范围、约束、交付物、验收标准、允许工具和审批要求。
- 关键门禁必须尽可能生成可检查记录，例如 Contract before Execute、Review before Deliver、Approval before Long-term Change。

### 8.4 Runtime Compilation

Forge 必须将 canonical assets 编译为 Runtime 可使用资产。

- v0.1 必须支持 Hermes Adapter 的最小可用 compile 命令。
- v1 或 v1.1 支持 OpenClaw Adapter。
- 相同输入应产生确定性输出。
- 编译结果必须可读、可审阅、适合 Git 管理。
- 输出必须包含安装、部署或运行说明。
- Runtime Adapter 必须能将 `workflow_spec` 编译为目标 Runtime 可遵循的 System Prompt、Skill、Checklist、Task State、Result File、Approval Gate、gateway/webhook/cron subscription 或 Hook 配置。

### 8.5 Skill Governance

Forge 必须把 Skill 管理为 canonical 资产。

- 定义独立于 Runtime 的 `SkillSpec`。
- 将 `SkillSpec` 编译为 Hermes、OpenClaw、Claude Code 和 Codex 可消费格式。
- 跟踪生成 Skill 文件来自哪个 canonical `SkillSpec` 版本。
- Runtime/Executor 产生的 Skill 变更必须先成为 `SkillProposal`。
- `SkillProposal` 提升为 canonical `SkillSpec` 前必须要求人类批准。
- 手动编辑生成文件时必须支持 Drift Detection。

### 8.6 Context and Workspace Management

Forge 必须将 Lifeform 身份与 Workspace 上下文分开管理。

- 支持一个 Lifeform 附着到多个 Workspace。
- 支持软件仓库、小说、研究项目、客服项目等 Workspace 类型。
- 支持 Workspace 专属 Memory、Canon、Progress、Documentation Profile 和 ContextPack。
- 生成 Runtime-native 或 Executor-native Context File，例如 `AGENTS.md`、`CLAUDE.md`、`.agents/skills/`、`.claude/skills/` 和 `MEMORY.md`。
- 支持 `WorkspaceDocumentationProfile`，保持同类型项目的文档结构一致。
- 覆盖、合并或删除本地手工文件前必须请求用户批准。
- 支持 Detach Workspace，而不删除基础 Lifeform。

### 8.7 Learning and Evolution

Forge 必须支持受治理的学习和进化。

- 区分 Memory Update、SkillProposal、Policy Change 和 Template Evolution Proposal。
- 支持通过 Runtime Adapter 导入 session、trajectory、log、task state 或 summary。
- 支持任务后 Reflection 和模式提取。
- 模板变更、长期 Skill 变更和高风险 Policy 变更必须要求人类批准。
- 已发布 Lifeform 必须版本化、可 Diff、可 Changelog、可 Rollback。

### 8.8 Registry

Forge 应维护本地 Lifeform Registry。

- 列出可用 Lifeform、版本、状态和目标 Runtime。
- 展示发布状态：Draft、Approved、Compiled、Deployed、Retired。
- 定位 canonical 源文件、Workspace Attachment 和编译资产。
- 支持版本比较和回滚入口。

---

## 9. Non-Functional Requirements

- **Transparency:** 重要生成资产必须是可读文件，用户能够检查和编辑。
- **Portability:** `LifeformSpec` 不应将用户锁定在单一 Runtime。
- **Safety:** 权限、工具使用、外部发布和长期资产修改必须受治理。
- **Determinism:** 除非明确请求 AI 生成，编译过程应尽量确定性。
- **Version Control Friendly:** canonical 定义和编译资产应适合 Git 管理。
- **Recoverability:** 设计会话、Workspace 状态和运行记录应可恢复、可追溯。
- **Drift Awareness:** Forge 应能识别 generated artifacts 与 canonical definitions 的偏移，并在覆盖前请求批准。

---

## 10. MVP Scope

### 10.1 Must Have

- 文件化 Forge 项目结构。
- PRD 和核心概念文档。
- 草案版 `LifeformSpec` Schema。
- 草案版 `WorkflowSpec` Schema。
- 草案版 `SkillSpec` Schema。
- 草案版 `ContextPack` Schema。
- `LifeformSpec` / `WorkflowSpec` / `SkillSpec` / `ContextPack` 的基础 validation CLI。
- 示例 `research-dev` Lifeform。
- 示例 `novelist` Lifeform。
- 一个软件 Repo 的 Workspace Attachment 示例。
- 一个小说项目的 Workspace Attachment 示例。
- Hermes Adapter 的最小可用 compile 命令。
- Forge / Runtime / Executor 边界文档。

### 10.2 Should Have

- 可恢复的 `LifeformDesignSession` 原型。
- Hermes 完整 compile target，包括 Profile、Skill、Memory Seed 和 runtime notes。
- OpenClaw Compile Target 设计文档。
- `service_workflow` 客服示例。
- Lifeform Version Metadata。
- Human Approval State Metadata。
- Task Contract 模板示例。
- Skill Proposal Workflow 设计。
- Runtime Result Ingestion 设计。
- 针对 `AGENTS.md`、`CLAUDE.md`、`.agents/skills/` 和 `.claude/skills/` 的 Drift Detection 设计。

### 10.3 Could Have

- Evolution Proposal Generator。
- OpenClaw Adapter 的最小 compile prototype。
- Web 或 TUI 界面。

### 10.4 Will Not Have

- 完整多用户 Cloud Service。
- 无需批准的自动模板修改。
- 完整 Runtime 实现。
- 把 Claude Code 或 Codex 当作一等 Runtime，或为它们提供独立 Runtime Adapter。

---

## 11. Repository Structure

详细 repo layout 移到 `docs/architecture/repo-layout.md`。PRD 中只保留原则：

- `docs/prd/` 保存产品事实源。
- `docs/concepts/` 保存 canonical specs 和领域概念。
- `docs/architecture/` 保存 Runtime Adapter、repo layout 和工程架构。
- `lifeforms/`、`workspaces/`、`examples/`、`schemas/` 保存 Forge v0.1 的核心资产和示例。

---

## 12. Success Metrics

Forge v0.1 成功标准：

- 用户可以创建 `research-dev` 和 `novelist` Lifeform 草案；度量方式：每个示例都能通过 validation CLI。
- Lifeform 定义足够清晰，可以在 Git 中审阅、Diff 和回滚；度量方式：canonical assets 均为可读文件并带版本元数据。
- Hermes Adapter 可以将至少一个 Lifeform 编译为可运行 Runtime 资产；度量方式：生成 Profile、Skill、Memory Seed 和运行说明。
- Runtime 和 Executor 的职责边界清晰；度量方式：文档中没有把 Claude Code/Codex 当作一等 Runtime 的有效字段或流程。
- Canonical Skill 可以编译为 Runtime/Executor 专属 Skill 或上下文文件；度量方式：示例 SkillSpec 至少有 Hermes 与 Codex/Claude Code 两类 projection。
- 一个 Lifeform 可以附着到多个 Workspace，且不会混淆各自上下文；度量方式：`research-dev` 至少有两个 Workspace Attachment 示例。
- 长期资产变更需要明确批准，并产生版本历史；度量方式：Evolution Proposal 示例包含 approval state 和 changelog。
- `service_workflow` 示例能表达待命、事件触发、CaseRecord 和回到 standby；度量方式：客服示例通过 WorkflowSpec validation。

---

## 13. Open Questions

1. Forge v0.1 应先实现为独立 Python CLI、TypeScript CLI，还是先实现为文档加 Schema？
2. 编译后的 Runtime 资产应该提交到 Git，还是作为 build artifact？
3. Workspace ContextPack 应保存在 Forge 内部、目标 Workspace 内部，还是两者都保存？
4. Lifeform 是否拥有跨 Workspace 共享的全局 Memory，还是默认所有 Memory 都应 Workspace-scoped？
5. 当 Lifeform Policy 与项目本地 `AGENTS.md` 或 `CLAUDE.md` 冲突时，Forge 应如何处理？
6. Forge 应如何标记生成的 Context File，才能让 Drift Detection 可靠但不打扰用户？
