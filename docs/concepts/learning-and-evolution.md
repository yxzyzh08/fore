# Learning and Evolution

Forge 的学习不是让 Runtime 或 Executor 直接修改长期资产，而是把运行结果归一化为受治理记录，再生成可审阅的变更提案。

## Records

`RunRecord` 是通用运行记录，表示一次 finite task / session / trajectory 的结果。0.2 的 canonical shape 由 `schemas/run-record.schema.json` 和 `docs/concepts/runtime-result-ingestion.md` 定义；本文件只保留产品层语义摘要，避免形成第二套字段事实源。

最小 `RunRecord` 语义包括：

- `lifeform`：引用 canonical Lifeform id / version。
- `workspace`：引用 Workspace id / root。
- `runtime`：记录 Runtime target、session id 和 Executor 摘要；Executor 不是 Runtime。
- `projection`：引用 runtime projection manifest 和 canonical source provenance。
- `task`：记录 task contract summary、scope 和 acceptance criteria。
- `result`：记录 status、summary、artifacts、errors 和 warnings。
- `proposed_follow_up`：指向 approval-gated evolution proposal。
- `governance`：声明 record 不是 canonical source，长期资产变更需要 human approval，validation 不应用 canonical changes。

`CaseRecord` 是 `service_workflow` 中面向投诉、工单、销售线索等业务 case 的后续特化记录，可额外包含客户、工单、严重程度、升级记录、响应 SLA、最终处理状态等业务字段。0.2 只实现 `RunRecord`；`CaseRecord` 不进入 0.2 Must Have schema / sample / validation。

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


## 0.3 Learning Memory Gate

0.3 将 `Learning Memory Gate` 固化为 `software-rd` 的默认学习边界：Runtime result 先进入 `RunRecord`，可提出 `MemoryEvolutionProposal` 或其他 evolution proposal；只有经过 `proposal_disposition` gate 后，workspace ContextPack、Lifeform memory、SkillSpec、template 或 cross-workspace memory 才能成为长期 canonical asset。

`workspace_session` memory 可由 Hermes per-project session append-only 保存，但必须引用 RunRecord、design-session 或 validation evidence，且不能把 raw runtime output / executor trajectory 直接当作 memory 本体。详细规则见 `docs/concepts/learning-memory-gate.md`。
