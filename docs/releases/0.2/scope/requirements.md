# Forge 0.2 Requirements

## Requirement Baseline

Forge 0.2 的 confirmed primary slice 是 Runtime Result Ingestion Sample：让 Forge 能读取一份模拟 Runtime session / trajectory / task result，将其归一化为 Forge-governed `RunRecord`，并通过本地 deterministic validation 证明 record 与 `research-dev` Lifeform、Forge Workspace、Hermes projection provenance 和 approval-gated evolution proposal 的关系正确。

本文件是 0.2 scope 下的唯一版本需求源。`prd-delta.md` 只记录本版本相对长期 PRD 和 0.1 的变化，不是独立需求源。

本文件中的 `F0.2-*` ID 是 0.2 implementation、review、acceptance 和 evidence 的稳定追踪键。需求实质变化时，应新增 ID 或显式标记 `supersedes`，不要复用旧 ID 表达不同需求。

0.2 不实现完整 Runtime、真实 Hermes Runtime bridge、OpenClaw Adapter、交互式 `forge design` CLI 或生产级 event sourcing。它只证明 Runtime output 可以进入 Forge governance，而不会自动变成 canonical LifeformSpec、Memory、Skill、ContextPack 或 template。

```text
Simulated Hermes runtime output
  -> RunRecord
  -> validate-result
  -> proposal / disposition example
  -> acceptance evidence
  -> human-approved future evolution
```

## ID Scheme

- `F0.2-REQ-*`：0.2 Must Have functional requirements。
- `F0.2-XREQ-*`：跨功能治理、边界、证据和过程要求。
- `F0.2-SHOULD-*`：0.2 尽量完成但不阻塞 release 的要求。
- `F0.2-WONT-*`：0.2 明确不做的范围。

## Core Hypothesis

如果 Forge 能把 Runtime task result 归一化为可验证、可审阅、带 provenance 的 `RunRecord`，并只允许它提出 approval-gated evolution proposal，那么 Forge 的生命周期闭环开始成立：

- Lifeform 不只被定义和编译，也能从 Runtime output 获得受治理的反馈。
- Runtime / Executor 仍是执行层；Forge 仍是 canonical source owner 和 governance layer。
- 学习与演进不等于自动写入长期资产；proposal / human approval gate 是默认边界。
- 0.2 可以在没有真实 Runtime integration、网络或凭据的情况下，用 deterministic sample 证明产品语义。

## Primary User

0.2 的主要用户是 Forge maintainer，使用 `research-dev` 管理 Forge 本仓库，并需要把一次模拟 Hermes execution 的结果纳入 review / evidence / future evolution 工作流。

次要用户只作为设计方向：service workflow / standby lifeform 的 `CaseRecord`、多 Runtime result source、批量 ingestion、真实 Runtime bridge 均不进入 0.2 Must Have。

## End-to-End Path

### Path 1: Normalize A Runtime Result

Forge 读取一份模拟 Hermes run output，将 task input、runtime output summary、artifacts、errors/warnings、proposed follow-up 和 provenance 归一化为 `RunRecord`。

覆盖需求：`F0.2-REQ-1`、`F0.2-REQ-2`、`F0.2-XREQ-1`。

### Path 2: Validate Record References

Forge 本地 control-plane entry 校验 `RunRecord` schema，并检查 lifeform、workspace、runtime target、projection manifest 和 source provenance references。

覆盖需求：`F0.2-REQ-2`、`F0.2-REQ-3`、`F0.2-XREQ-3`。

### Path 3: Gate Proposed Evolution

Forge 将 Runtime result 中的 follow-up 或 learning 信号表达为 evolution proposal，并用 disposition example 证明长期资产更新仍需要 human approval。

覆盖需求：`F0.2-REQ-4`、`F0.2-XREQ-2`。

### Path 4: Preserve Evidence And Review Discipline

0.2 implementation 必须把 requirements、acceptance、evidence、review、disposition、progress 和 deterministic validation 串成可复查 release lifecycle。

覆盖需求：`F0.2-REQ-5`、`F0.2-XREQ-4`。

## Must-Have Requirements

### F0.2-REQ-1 Runtime Result Ingestion Concept

Forge 0.2 必须定义 Runtime Result Ingestion 的最小概念模型，说明 Runtime session / trajectory / task result 如何归一化为 Forge-governed `RunRecord`。

最低要求：

- 新增 `docs/concepts/runtime-result-ingestion.md` 或等价 concept source，定义 ingestion 目标、边界、record lifecycle 和 failure modes。
- `RunRecord` 是 0.2 Must Have 的唯一 canonical runtime-result record；`CaseRecord` 只在 concept 中说明为 `service_workflow` / standby lifeform 的后续方向或 carryover。
- 明确 record 是 Runtime output 的受治理记录，不是 canonical LifeformSpec、WorkflowSpec、SkillSpec 或 ContextPack。
- 明确 record 如何引用 lifeform、workspace、runtime target、projection manifest、source provenance、task input、runtime output summary、artifacts、errors/warnings 和 proposed follow-up。
- 明确模拟 Hermes run output 只是 sample source，不代表真实 Hermes Runtime bridge。

### F0.2-REQ-2 RunRecord Schema And Research-Dev Example

Forge 0.2 必须提供最小 `RunRecord` schema 和至少一份 `research-dev` 样例。

最低要求：

- 新增 `schemas/run-record.schema.json` 或等价 schema，且 JSON Schema 可解析。
- 新增 `examples/runtime-results/hermes/research-dev/run-record.json` 或等价样例，使用模拟 Hermes output，而非真实 production log。
- 样例必须包含 record id、lifeform ref、workspace ref、runtime target、projection manifest ref、source provenance refs、task input / contract summary、runtime output summary、artifacts refs、errors/warnings、proposed follow-up。
- 样例路径和引用必须能被 deterministic validation 读取；引用的 repo-local evidence paths 必须存在或被明确标记为 intentionally external sample。
- `RunRecord` schema 不要求覆盖完整 audit/event-sourcing，只覆盖 0.2 sample slice 的最小可验证字段。

### F0.2-REQ-3 Local Validate-Result Entry

Forge 0.2 必须提供本地 deterministic control-plane entry 校验 runtime result record。

最低要求：

- CLI 入口固定为 `python3 -m forge validate-result <path>`；该命令只做 validation，不写入 canonical assets。
- Library implementation 建议落在 `forge/result_ingestion.py` 或等价模块，并由 `forge/__main__.py` 暴露 CLI。
- Validation 不依赖网络、外部凭据、真实 Hermes Runtime、真实 OpenClaw Runtime 或 production logs。
- Validation 必须检查 schema、lifeform id、workspace id、runtime target、projection manifest ref、projection source mapping 或 checksum provenance 的最小一致性。
- 失败时输出结构化或可复查错误，至少包含 file、field 或 semantic relation，以及 reason；CLI failure 应把错误输出到 stderr 并返回非零码。
- Tests 必须覆盖 happy path、missing reference、schema failure、provenance mismatch，以及 `validate-result` 不写入 canonical asset 路径的 side-effect negative case。Proposal / disposition gate 的语义测试归属 `F0.2-REQ-4` 和 `F0.2-XREQ-2`。

### F0.2-REQ-4 Approval-Gated Evolution Proposal Example

Forge 0.2 必须说明 Runtime result 如何提出 Memory / Skill / ContextPack / template evolution，但不得自动固化长期资产。

最低要求：

- 新增 runtime result 到 evolution proposal 的最小示例，例如 `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`。
- 新增 proposal disposition 示例，例如 `examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml`。
- Proposal / disposition 可以复用 0.1 approval / disposition 语义；最小语义对齐 `docs/concepts/learning-and-evolution.md` 的 approval expectations、`examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml` 的 disposition 字段风格，以及 `docs/reviews/` 的 review disposition 命名约定，但必须增加 runtime result provenance refs 和 proposed evolution refs。
- 明确哪些 `RunRecord` 字段可以进入 proposal，哪些只能作为 evidence，不得直接成为 Memory、Skill、ContextPack 或 template。
- Human approval gate 必须在 concept、examples、acceptance 和 evidence 中可追踪。

### F0.2-REQ-5 Evidence Capture And Release Lifecycle

Forge 0.2 必须延续 0.1 release / review / evidence discipline，并让 Runtime Result Ingestion 的 evidence 可复查。

最低要求：

- `acceptance/checklist.md` 按 stable `F0.2-*` ID 追踪验收条件、验证方法、证据路径和状态。
- `acceptance/evidence-index.md` 按 stable `F0.2-*` ID 索引 concept、schema、example、CLI validation、unit tests、captured validation run、review report 和 disposition。
- Runtime Result Ingestion implementation 完成后必须保存 captured validation run，例如 `examples/validation-runs/<date>-runtime-result-ingestion.txt`。
- Requirements baseline 和 implementation 各自需要 Claude Code read-only review artifact 和 disposition，统一保存在 `docs/reviews/`。
- `progress.md` 和 `progress-history.md` 必须在每个完成阶段后同步更新。

## Cross-Cutting Requirements

### F0.2-XREQ-1 Runtime Boundary Preservation

Forge 0.2 必须保持 Forge / Runtime / Executor 边界一致。

最低要求：

- Forge 是 control plane / factory / canonical source owner。
- Hermes / OpenClaw 是 Runtime Engine；0.2 sample 可以模拟 Hermes output，但不能把模拟样例描述为真实 Hermes integration。
- Claude Code / Codex 是 Executor，不是一等 Runtime。
- `RunRecord` 是 Runtime output 的受治理记录，不是 generated projection，也不是 canonical source。

### F0.2-XREQ-2 Approval-Gated Learning

Runtime result 只能提出长期资产演进 proposal；不能无审批固化 Memory、Skill、ContextPack 或 template。

最低要求：

- Proposal、disposition、acceptance 和 evidence 都必须表达 human approval gate。
- Validation 或 CLI 不能把 Runtime result 自动写入 `lifeforms/`、`workspaces/`、`schemas/`、`skills/` 或长期 template。
- 无审批自动固化长期资产属于 `F0.2-WONT-7` 明确禁止范围；任何此类需求必须改写为 proposal / approval flow。

### F0.2-XREQ-3 Deterministic Local Validation

0.2 release gate 的核心验证命令必须本地可运行、可复现、不依赖网络或 Runtime credentials。

最低要求：

0.1 baseline commands：

- `python3 scripts/validate_scaffold.py` 继续只作为 scaffold completeness evidence。
- `python3 -m forge validate research-dev --workspace forge` 继续作为 canonical asset baseline evidence。
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` 继续作为 projection provenance baseline evidence。

0.2 new command：

- `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` 是 0.2 Runtime Result Ingestion 的新增 release-gate command。

### F0.2-XREQ-4 Review, Progress, And Evidence Discipline

0.2 的 requirements baseline 与 implementation 都必须有 review/disposition/progress/evidence 闭环。

最低要求：

- Requirements baseline review artifacts 位于 `docs/reviews/release/0.2-requirements/`。
- Implementation review artifacts 应位于 `docs/reviews/release/0.2-runtime-result-ingestion/` 或等价 `docs/reviews/` 路径。
- Review findings 的 accepted 项必须回写 requirements、acceptance、evidence、track docs、progress 或 implementation。
- Scaffold validator 必须纳入新增长期 review artifacts 和 release docs，但不得变成 runtime-result semantic validator。

## Should Have

### F0.2-SHOULD-1 CaseRecord Concept Direction

Concept doc 应说明 `CaseRecord` 如何服务 `service_workflow` / standby lifeform，但 0.2 不要求 schema、样例或 validation。

### F0.2-SHOULD-2 Runtime Result Store Direction

0.2 可说明未来如何把多个 `RunRecord` 组织成 result store / audit trail，但不实现完整 event sourcing。

### F0.2-SHOULD-3 Richer Provenance Notes

0.2 可记录 projection `generated_at`、portable workspace root token 和 source checksum 的后续改进方向，但不阻塞 release gate。

## Will Not Have

### F0.2-WONT-1 OpenClaw Adapter Prototype

0.2 不实现 OpenClaw Adapter prototype；该候选进入 carryover。

### F0.2-WONT-2 Forge Design CLI

0.2 不实现交互式 `forge design <lifeform>` minimal CLI；该候选进入 carryover。

### F0.2-WONT-3 Real Hermes Runtime Bridge

0.2 不连接真实 Hermes Runtime、生产日志、真实 credentials 或网络服务。

### F0.2-WONT-4 Full Event Sourcing Or Audit System

0.2 不实现完整 event sourcing、multi-run audit store、权限系统或长期审计 UI。

### F0.2-WONT-5 Web Or TUI Product Interface

0.2 不实现 Web/TUI 产品界面。

### F0.2-WONT-6 Multi-User Cloud Service

0.2 不实现完整多用户 Cloud Service。

### F0.2-WONT-7 Approval-Free Long-Term Asset Persistence

0.2 不允许 Runtime result 无审批直接固化为长期 Memory、Skill、ContextPack、template 或 canonical LifeformSpec。

### F0.2-WONT-8 Executors As First-Class Runtimes

0.2 不把 Claude Code、Codex 或其他 Executor 当作一等 Runtime。

## Track Mapping

| Requirement | Primary Track | Notes |
| --- | --- | --- |
| `F0.2-REQ-1` | `tracks/01-runtime-result-ingestion/` | Runtime Result Ingestion concept and `RunRecord` lifecycle |
| `F0.2-REQ-2` | `tracks/01-runtime-result-ingestion/` | Schema and `research-dev` sample |
| `F0.2-REQ-3` | `tracks/01-runtime-result-ingestion/` | `validate-result` library / CLI / tests |
| `F0.2-REQ-4` | `tracks/01-runtime-result-ingestion/` | Proposal and disposition example |
| `F0.2-REQ-5` | `tracks/00-scope-confirmation/` + `tracks/01-runtime-result-ingestion/` | Evidence and review lifecycle |
| `F0.2-XREQ-1` | `tracks/01-runtime-result-ingestion/` | Runtime / Executor boundary |
| `F0.2-XREQ-2` | `tracks/01-runtime-result-ingestion/` | Approval-gated learning |
| `F0.2-XREQ-3` | `tracks/01-runtime-result-ingestion/` | Deterministic validation |
| `F0.2-XREQ-4` | `tracks/00-scope-confirmation/` + `tracks/01-runtime-result-ingestion/` | Review / progress / evidence discipline |

## Success Criteria

0.2 可以发布的条件：

- Runtime Result Ingestion concept 定义 `RunRecord`，并清楚说明 `CaseRecord` 是后续方向。覆盖 `F0.2-REQ-1`、`F0.2-SHOULD-1`。
- `RunRecord` schema 和 `research-dev` sample 存在、可解析、引用关系可验证。覆盖 `F0.2-REQ-2`。
- `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` 本地通过，negative tests 覆盖代表性 failure。覆盖 `F0.2-REQ-3`、`F0.2-XREQ-3`。
- Proposal / disposition 示例证明 Runtime result 只能提出 approval-gated evolution，不自动固化长期资产。覆盖 `F0.2-REQ-4`、`F0.2-XREQ-2`。
- 文档中 Forge / Runtime / Executor 边界无冲突，未把 simulated Hermes output 写成真实 Runtime bridge。覆盖 `F0.2-XREQ-1`。
- Acceptance checklist、evidence index、review artifacts、disposition、progress files 和 scaffold validator 均已同步。覆盖 `F0.2-REQ-5`、`F0.2-XREQ-4`。
