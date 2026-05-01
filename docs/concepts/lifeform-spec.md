# LifeformSpec

`LifeformSpec` 是 Forge 中 Lifeform 的 canonical 结构化定义。PRD 定义 Forge 这个产品如何创建、治理、编译和演进 Lifeform；具体某个 AI 生命体的定义不在 PRD 中，而在它自己的 `LifeformSpec` 及相关 `WorkflowSpec`、`SkillSpec`、`ContextPack` 中。

PRD 只保留产品级说明；本文件承载字段语义、设计理由和后续 schema 细节。

## High-Level Fields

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

## Field Semantics

| 字段 | 说明 |
| --- | --- |
| `id` | 稳定机器标识，用于路径、Registry、版本引用和 Runtime 编译。 |
| `name` | 面向人类展示的名称。 |
| `version` | LifeformSpec 版本号，用于发布、回滚、Diff 和 Evolution Proposal。 |
| `type` | Lifeform 类型，用于选择默认模板、Contract、评估方式和 WorkspaceDocumentationProfile。 |
| `charter` | 核心宪章，定义它是谁、为什么存在、长期服务什么目标、遵循哪些原则和边界。 |
| `workflow_spec` | 节点式主工作流，定义任务或事件如何进入、由谁处理、如何跳转、如何 Review 和如何结束。 |
| `task_contract_policy` | 单次任务执行前如何澄清目标、范围、交付物、约束和验收标准。 |
| `tool_policy` | Runtime 工具使用规则，包含默认允许、高风险审批和禁用操作。 |
| `skill_policy` | Skill 如何选择、加载、复用、更新和进入 Proposal 流程。 |
| `context_policy` | Lifeform 如何读取、生成和维护 Workspace ContextPack。 |
| `learning_policy` | 如何从任务结果、人类反馈和 Runtime records 中学习。 |
| `evolution_policy` | Lifeform、Skill 和模板如何被修改、评审、批准、版本化和回滚。 |
| `runtime_targets` | 目标 Runtime 和 Adapter 配置，例如 Hermes、OpenClaw。 |
| `evaluation` | 成功指标、质量门槛、回归用例和人工评价维度。 |

## Charter

`charter` 是高稳定字段，修改通常需要人工批准。

```yaml
charter:
  role: Research Development Lifeform
  purpose: 帮助用户持续构建、理解、维护和演进软件项目
  long_term_outcomes:
    - 项目可以持续演进
    - 文档、实现和决策保持可追溯
    - 重复研发摩擦逐步减少
  principles:
    - 优先澄清目标和边界，而不是贸然执行
    - 优先保留用户可审阅、可回滚的变更
  boundaries:
    - 不在无人类批准时固化长期模板变更
    - 不绕过 Runtime 直接控制 Executor
```

`identity` 和 `mission` 语义上不同，但在 LifeformSpec 中不应作为两个并列顶层字段存在。它们都属于 Lifeform 的稳定核心：`identity` 回答“它是谁、以什么身份和风格存在”，`mission` 回答“它为什么存在、长期要服务什么目标”。如果并列放在顶层，容易在角色描述、使命描述和行为边界之间重复。更合适的做法是用 `charter` 统一承载这组稳定核心。

`charter` 与 `task_contract_policy` 的区别：`charter` 定义长期存在理由；`task_contract_policy` 定义单次任务开始前的入口规则。

## Policy Fields

### task_contract_policy

定义单次任务执行前必须澄清、确认和审批的内容。它回答：这次任务的目标、范围、交付物、约束、验收标准和审批条件是什么。

### tool_policy

定义 Runtime 工具使用边界，例如哪些工具默认允许、哪些工具需要批准、哪些文件或外部系统不能触碰，以及高风险操作如何处理。

### skill_policy

定义节点如何选择、加载、复用和治理 Skill。Skill 的长期变更必须进入 `SkillProposal`，不能由 Runtime 或 Executor 无审批固化。

### context_policy

定义 Lifeform 如何读取、生成和维护 Workspace ContextPack，如何处理 `AGENTS.md`、`CLAUDE.md`、项目文档、Memory Seed 与本地规则之间的关系。

### learning_policy

定义任务结束后如何从 RunRecord、CaseRecord、人类反馈和 Runtime session 中归纳经验，并区分 Memory Update、SkillProposal 和 Template Evolution Proposal。

### evolution_policy

定义长期模板、Skill 和 Policy 的修改、评审、批准、版本化、Changelog 和回滚规则。

## Deliberately Omitted Top-Level Fields

### identity and mission

不作为顶层字段，统一进入 `charter`。

### delegation_policy

不作为顶层字段。Executor 委派应由 `workflow_spec.actors`、节点 `actor`、节点规则、gate 和 result contract 表达，避免与 WorkflowSpec 形成两套事实源。

### communication_policy

不作为顶层字段。沟通方式应建模为节点引用的 canonical Skill，例如 `user-facing-delivery`、`concise-risk-reporting`、`requirements-clarification`，或用节点级 `communication` override 表达。

## Task Contract Examples

Task Contract 是人类和 Lifeform 在单次执行前形成的任务约定，通常由 contract 节点产出，并在必要时要求人类批准。

研发任务示例字段：

```yaml
goal:
scope:
non_goals:
project_path:
constraints:
deliverables:
acceptance_criteria:
allowed_tools:
approval_required:
test_requirements:
learning_required:
```

创作任务示例字段：

```yaml
genre:
target_reader:
style:
point_of_view:
chapter_goal:
emotional_tone:
length:
canon_constraints:
forbidden_content:
revision_mode:
```
