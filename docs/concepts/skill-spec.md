# SkillSpec

`SkillSpec` 是 Forge 管理的 canonical Skill 定义。它描述可复用的工作方法、检查清单、沟通方式、产物格式和治理规则，再由 Runtime Adapter 编译为 Runtime 或 Executor 可消费的 Skill 文件。

## Ownership

```text
Forge SkillSpec
  -> Hermes skill
  -> OpenClaw skill
  -> Claude Code skill
  -> Codex skill
```

`SkillSpec` 是事实源。Hermes skill、OpenClaw skill、Claude Code skill、Codex skill 都是 projection，不应反向成为 canonical source。

## Skill Categories

| 类型 | 用途 | 示例 |
| --- | --- | --- |
| task skill | 执行某类任务的方法。 | `code-review-skill`, `debugging-workflow` |
| communication skill | 与用户沟通的风格和格式。 | `user-facing-delivery`, `concise-risk-reporting` |
| governance skill | 审批、风险提示、变更提案。 | `approval-request`, `long-term-change-proposal` |
| reflection skill | 任务后归纳和演进建议。 | `task-reflection`, `skill-proposal-drafting` |

沟通方式不作为顶层 `communication_policy`；应优先建模为可复用 Skill，节点通过 `skills` 引用。单节点特殊要求才使用节点级 `communication` 或 `overrides`。

## Suggested Fields

```yaml
id: concise-risk-reporting
name: Concise Risk Reporting
version: 0.1.0
category: communication
purpose: 用简洁格式向用户报告风险、发现和建议
applies_to:
  node_types:
    - review
    - delivery
inputs:
  - findings
  - residual_risks
outputs:
  - user_facing_report
runtime_targets:
  hermes: {}
  openclaw: {}
executor_targets:
  claude_code: {}
  codex: {}
governance:
  owner: forge
  change_requires_approval: true
  generated_files_track_source_version: true
```

## Governance Rules

- Skill 是可复用、可版本化、可评审的流程单元。
- Runtime 或 Executor 可以产生 `SkillProposal`，但不能无审批地修改 canonical `SkillSpec`。
- 生成的 Runtime/Executor Skill 文件应记录来源 `SkillSpec` 的 id、version 和 checksum。
- 手工编辑 generated Skill file 时，Forge 应支持 Drift Detection。
- 高风险 Skill 变更应要求人类批准，并写入 Changelog。

## SkillProposal

`SkillProposal` 表达一次候选 Skill 新增或修改。它通常来自 RunRecord、CaseRecord、人类反馈或 Runtime/Executor 的任务后 reflection。

```yaml
skill_proposal:
  id: proposal-2026-04-30-risk-reporting-v2
  target_skill: concise-risk-reporting
  proposal_type: update
  source_records:
    - run-2026-04-30-001
  motivation: 多次代码评审中用户要求先列风险再给建议
  proposed_changes:
    - 将报告顺序固定为 findings -> residual risks -> next actions
  risk_level: low
  approval:
    state: pending
    approver: human
```

`SkillProposal` 被批准后，才能提升为 canonical `SkillSpec` 变更。拒绝或暂缓的提案应保留理由，供后续评估。

## Projection Requirements

Runtime Adapter 编译 Skill projection 时应尽量保留：

- 来源 `SkillSpec` id、version、checksum。
- 适用节点类型和输入输出约束。
- Runtime/Executor 专属格式和限制。
- 人类可读的目的、步骤和注意事项。
- Drift Detection 所需标记。

Projection 文件可以被用户本地修改，但 Forge 覆盖、合并或删除时必须提示 diff 并请求批准。
