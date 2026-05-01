# Learning and Evolution

Forge 的学习不是让 Runtime 或 Executor 直接修改长期资产，而是把运行结果归一化为受治理记录，再生成可审阅的变更提案。

## Records

`RunRecord` 是通用运行记录，表示一次任务、事件或会话的结果。`CaseRecord` 是 `service_workflow` 中面向投诉、工单、销售线索等业务 case 的特化记录。

```yaml
run_record:
  lifeform_id: research-dev
  workspace_id: forge
  task_contract_id: task-2026-04-30-001
  runtime: hermes
  session_id: session-abc
  status: completed
  final_result_summary: PRD 已瘦身并拆分 concept docs
  tool_or_executor_summary:
    - codex_executor: generated docs
  human_feedback:
    rating: accepted
  raw_artifact_refs:
    - ~/.hermes/sessions/session-abc.json
```

`CaseRecord` 可以额外包含客户、工单、严重程度、升级记录、响应 SLA、最终处理状态等业务字段。

## Proposal Types

| 类型 | 作用 | 是否需要批准 |
| --- | --- | --- |
| `Memory Update` | 更新长期或 workspace-scoped 记忆。 | 通常需要，尤其是长期记忆。 |
| `SkillProposal` | 新增或修改 canonical SkillSpec。 | 必须需要。 |
| `Policy Change` | 修改 tool、context、learning、evolution 等 policy。 | 必须需要。 |
| `Template Evolution Proposal` | 修改 Lifeform 模板或 WorkspaceDocumentationProfile。 | 必须需要。 |

## Reflection Flow

```text
Runtime session / logs / trajectory / task state
  -> Runtime Adapter imports evidence
  -> Forge normalizes RunRecord / CaseRecord
  -> reflection extracts patterns and friction
  -> Forge creates proposal, not direct mutation
  -> human reviews and approves / rejects / requests changes
  -> approved change updates canonical assets with version and changelog
```

## Approval Expectations

长期资产变更必须满足：

- 有来源记录或人类明确请求。
- 有变更前后 diff。
- 有风险说明和回滚路径。
- 有 approval state。
- 被批准后更新 version metadata 和 changelog。

## Memory Scope

默认建议 workspace-scoped memory 优先，避免一个 Lifeform 在多个 Workspace 之间污染上下文。跨 Workspace 的 global memory 应只保存高度稳定、经过批准的偏好、方法和模板级经验。
