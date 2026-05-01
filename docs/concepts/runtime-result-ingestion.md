# Runtime Result Ingestion

Runtime Result Ingestion 是 Forge 0.2 的最小学习闭环：Forge 读取 Runtime session / trajectory / task result 的输出，把它归一化为受治理的 `RunRecord`，再用 deterministic validation 证明它与 Lifeform、Workspace、Runtime projection provenance 和 approval-gated evolution proposal 的关系正确。

## 目标

- 让 Runtime output 可以进入 Forge governance，而不是停留在临时日志中。
- 保持 Forge 是 control plane / canonical source owner；Hermes / OpenClaw 是 Runtime Engine；Claude Code / Codex 是 Executor。
- 用一份模拟 Hermes output 证明本地可验证路径，不依赖真实 Runtime bridge、网络、凭据或 production logs。
- 让 result 只能提出 Memory / Skill / ContextPack / template evolution proposal，不自动固化长期资产。

## 边界

`RunRecord` 是 Runtime output 的受治理记录，不是 canonical LifeformSpec、WorkflowSpec、SkillSpec、ContextPack、Memory 或 generated projection。它可以引用这些资产和 projection manifest，但不能替代它们。

0.2 不实现：

- 真实 Hermes Runtime bridge。
- OpenClaw Adapter prototype。
- 完整 event sourcing / audit store。
- Web / TUI result review UI。
- 无审批长期资产写入。

## RunRecord

`RunRecord` 表示一次 finite task / session / trajectory 的归一化结果。0.2 Must Have 只实现 `RunRecord`；`CaseRecord` 仅作为后续方向。

最小字段语义：

| 字段 | 语义 |
| --- | --- |
| `record_type` | 固定为 `RunRecord`。 |
| `id` / `created_at` | 可追踪记录 ID 和创建时间。 |
| `source_kind` | 标记 sample source，例如 `simulated_hermes_output`。 |
| `lifeform` | 引用 canonical Lifeform id / version。 |
| `workspace` | 引用 Workspace id / root。 |
| `runtime` | 记录 runtime target、session id 和 executor 摘要；Executor 不是 Runtime。 |
| `projection` | 引用 runtime projection manifest 和 canonical source provenance。 |
| `task` | 记录 task contract summary、scope 和 acceptance criteria。 |
| `result` | 记录 status、summary、artifacts、errors 和 warnings。 |
| `proposed_follow_up` | 指向 approval-gated evolution proposal。 |
| `governance` | 明确 record 不是 canonical source，长期资产变更需要 human approval，且 validation 不应用 canonical changes。 |

## Lifecycle

```text
Simulated Hermes runtime output
  -> examples/runtime-results/hermes/research-dev/run-record.json
  -> python3 -m forge validate-result <path>
  -> proposal / disposition examples
  -> acceptance evidence
  -> future human-approved canonical evolution
```

1. Runtime 或 sample source 产出 task result。
2. Forge 将输出归一化为 `RunRecord`。
3. `validate-result` 校验 schema、canonical refs、projection manifest、source checksum provenance 和 approval gate。
4. Runtime result 可以产生 proposal / disposition evidence。
5. Human 可在后续任务中批准、拒绝或要求修改 proposal。
6. 只有批准后的独立变更才能写入 canonical assets，并应保留 diff、changelog 和 rollback path。

## Validation Rules

`python3 -m forge validate-result <path>` 是 validation-only entry，不写入 canonical assets。它必须本地 deterministic，可在没有网络、凭据或真实 Runtime 的情况下运行。

0.2 validation 覆盖：

- `schemas/run-record.schema.json` 可解析，record 满足 required fields。
- `lifeform.id` / `workspace.id` 指向 repo-local canonical assets。
- `runtime.target` 与 projection manifest runtime target 一致。
- `projection.manifest_ref` 存在，并与 `lifeform`、`workspace` 和 `projection_id` 一致。
- `projection.source_provenance` 与 manifest `sources` 精确匹配，checksum 与当前 canonical source file 一致。
- Repo-local artifact / proposal / disposition refs 存在；明确 external sample 才可跳过 repo-local existence check。
- Proposal 必须 `requires_human_approval: true`，并列出 `proposed_evolution_refs`。
- `governance.canonical_changes_applied` 必须为 `false`。

失败输出必须包含 file、field 或 semantic relation，以及 reason；CLI failure 输出到 stderr 并返回非零码。

## Proposal Gate

Runtime result 中可以进入 proposal 的内容应是 summary、warning、follow-up 和明确 evidence refs。以下内容只能作为 evidence，不应直接成为长期 Memory / Skill / ContextPack / template：

- raw session id 或 trajectory details。
- executor 内部摘要。
- projection source checksum。
- transient error / warning，除非经人工确认具备长期价值。

Proposal / disposition 示例位于：

- `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`
- `examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml`

这些示例 intentionally deferred：它们证明 approval-gated path，但 0.2 validation 不应用 ContextPack 变更。

## CaseRecord Future Direction

`CaseRecord` 是 `service_workflow` / standby lifeform 的后续方向，用于把多次 event、ticket、customer interaction 或 escalation 组织成一个业务 case。它应引用多个 `RunRecord` / event records，并在 case 结束或阶段 gate 时提出 proposal。

0.2 不提供 `CaseRecord` schema、sample 或 validation。该方向进入 0.3+ 或专门 release slice。

## Failure Modes

- Schema failure：record 缺字段或字段类型错误。
- Missing reference：lifeform、workspace、projection manifest、artifact、proposal 或 disposition ref 不存在。
- Provenance mismatch：record source provenance 与 manifest sources 或当前 canonical source checksum 不一致。
- Boundary violation：record 声称自己是 canonical source，或把 simulated Hermes output 描述为真实 runtime bridge。
- Approval gate violation：proposal 不要求 human approval，或 validation 尝试应用 canonical asset change。

## 0.2 Evidence

- Concept：`docs/concepts/runtime-result-ingestion.md`。
- Schema：`schemas/run-record.schema.json`。
- Sample：`examples/runtime-results/hermes/research-dev/run-record.json`。
- Validator：`forge/result_ingestion.py`。
- Tests：`tests/test_runtime_result_ingestion.py`。
- Captured run：`examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`。
