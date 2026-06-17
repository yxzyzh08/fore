---
id: software-rd-project-workflow
name: Software R&D Project Workflow
version: 0.4.0-draft
category: governance
purpose: skill-driven project workflow and risk-based review policy for software-rd Runtime Sessions
applies_to:
  lifeforms:
    - software-rd
  workflow_nodes:
    - intake
    - requirements-confirmation
    - execute
    - verify
    - deliver
inputs:
  - user_task
  - project_context
  - git_diff
  - risk_level
outputs:
  - task_contract
  - verification_summary
  - risk_based_review_decision
  - delivery_report
runtime_targets:
  hermes:
    load_as: project_workflow_skill
executor_targets:
  codex:
    role: executor_under_runtime_control
  claude_code:
    role: optional_independent_reviewer
    trigger: risk_based_review
review_policy:
  mode: risk_based_review
  default_review_required: false
  required_when:
    - release_gate
    - canonical_schema_change
    - lifeform_spec_change
    - skill_spec_or_project_workflow_change
    - context_pack_or_workspace_policy_change
    - runtime_adapter_or_session_manager_change
    - destructive_or_external_publish_action
    - high_risk_code_or_security_change
  optional_when:
    - documentation_only
    - low_risk_local_script
    - deterministic_test_only_change
    - progress_dashboard_update
  reviewer_preferences:
    - claude_code_read_only
    - fresh_context_subagent
    - human_review
governance:
  owner: forge
  canonical_source: SkillSpec
  change_requires_approval: true
  generated_files_track_source_version: true
---

# Software R&D Project Workflow

该文件是 `software-rd` 在 Forge workspace 中使用的 project-local workflow skill。它把任务执行流程、review 触发条件和交付格式放在项目资产中，而不是依赖 broad global/default rule。

## Task Contract

每个会修改项目的任务先形成最小 Task Contract：

- Goal：本次要解决什么问题。
- Scope：会触碰哪些文件、命令、文档或 runtime session。
- Non-goals：本次明确不做什么。
- Constraints：审批边界、语言、目录规则、git 状态、运行环境。
- Deliverables：代码、文档、测试、review/disposition 或 progress 更新。
- Acceptance criteria：用户可复查的通过条件和验证命令。

只读检查、查看状态或回答当前事实时，可以把 Task Contract 简化为一句目标和验证来源。

## Execution Flow

Runtime Session 按以下顺序执行：

1. Intake：确认用户意图；如果默认解释足够明确，直接进入 inspect。
2. Requirements confirmation：对会写文件、改 schema、改策略、执行外部发布或破坏性操作的任务先确认边界。
3. Inspect：读取 `AGENTS.md`、`progress.md`、相关 release package、相关 canonical assets 和 git 状态。
4. Execute：只做 Task Contract 范围内的最小必要变更。
5. Self-Verify：运行确定性验证；代码变更优先使用 TDD。
6. Risk-Based Review：按本文件 Review Policy 判断是否需要 independent review / disposition。
7. Progress：如果修改 Forge 仓库文件，更新 `progress.md` 并追加 `progress-history.md`。
8. Deliver：说明改了什么、如何验证、review 结论或未执行原因、剩余风险和下一步。
9. Reflect：只有长期流程确需变化时，提出 proposal；不要自动固化为 canonical assets。

## Review Policy

不是每个任务都默认触发 Claude Code review。review 由风险、产物类型和 release gate 决定。

`risk_based_review` 的默认规则：

- 必须 review：release gate、canonical schema、LifeformSpec、SkillSpec、ContextPack、Workspace authority、Runtime Adapter、Runtime Session manager、external publish、credential/provider、security-sensitive code、高风险破坏性操作。
- 建议 review：跨多个模块的功能变更、测试覆盖不足的代码、复杂迁移、用户明确要求 review。
- 可跳过 review：纯只读回答、低风险文档小修、progress dashboard 更新、确定性测试覆盖充分的低风险局部脚本。

当 review 被跳过时，交付说明必须写清 skipped reason。当前项目规则仍要求重要 Forge 任务把 review prompt/report/disposition 放入 `docs/reviews/`；若 provider 不可用，必须记录不可行原因。

## Tool And Executor Use

- Hermes 是 Runtime；Forge 是 control plane；Claude Code / Codex 是 Executor，不是一等 Runtime。
- Codex 适合实现、TDD、局部重构和本地验证。
- Claude Code 适合 read-only architecture review、复杂 bug review、release gate review。
- 通用 Hermes skills 可以被加载，但必须服从本 project workflow skill 和仓库 `AGENTS.md`。

## Progress Discipline

只要修改 Forge 仓库文件，就必须：

- 更新 `progress.md` 当前 dashboard，保持短格式。
- 向 `progress-history.md` append 一条 `HH:MM actor:` 历史。
- 在 validation / review / disposition 完成后再同步最终状态。

## Verification Checklist

- [ ] Task Contract 已足够明确。
- [ ] 已检查相关项目文件和 git 状态。
- [ ] 没有覆盖用户未批准的手工改动。
- [ ] 验证命令已运行或说明为什么不可运行。
- [ ] Review decision 符合 `risk_based_review`。
- [ ] 修改仓库文件后已更新 progress 文件。
