# Forge 0.2 Draft Requirements

## Status

本文件是 0.2 scope confirmation 前的 draft requirements，不是已冻结 baseline。Human 确认 primary slice 后，本文应收敛为稳定 `F0.2-*` requirement baseline，并接受 Claude Code read-only review。

## Draft Primary Recommendation

推荐 0.2 primary slice：Runtime Result Ingestion Sample。

## Draft Requirement ID Scheme

- `F0.2-REQ-*`：0.2 Must Have functional requirements。
- `F0.2-XREQ-*`：跨功能治理、边界、证据和过程要求。
- `F0.2-SHOULD-*`：0.2 尽量完成但不阻塞 release 的要求。
- `F0.2-WONT-*`：0.2 明确不做的范围。

## Draft Must-Have Requirements If Option A Is Confirmed

### F0.2-REQ-1 Runtime Result Record Concept

Forge 0.2 必须定义 Runtime Result Ingestion 的最小概念模型，说明 Runtime session / trajectory / task result 如何归一化为 Forge-governed record。

最低要求：

- 定义 `RunRecord` 和 / 或 `CaseRecord` 的职责、字段、生命周期和非目标。
- 明确 record 是 Runtime output 的受治理记录，不是 canonical LifeformSpec。
- 明确 record 如何引用 lifeform、workspace、runtime target、projection manifest 和 source provenance。

### F0.2-REQ-2 Runtime Result Schema And Example

Forge 0.2 必须提供最小 runtime result record schema 和至少一份 `research-dev` 样例。

最低要求：

- JSON Schema 可解析。
- 样例可被 deterministic validation 读取。
- 样例包含 task input、runtime output summary、artifacts refs、errors/warnings、proposed follow-up。

### F0.2-REQ-3 Local Ingestion Validation Entry

Forge 0.2 必须提供本地 deterministic entry 校验 runtime result record。

最低要求：

- 不依赖网络、外部凭据或真实 Runtime。
- 检查 record 与 known lifeform/workspace/projection 的引用关系。
- 失败时输出文件路径、字段或语义关系，以及失败原因。

### F0.2-REQ-4 Governance Bridge For Proposed Evolution

Forge 0.2 必须说明 runtime result 如何提出 Memory / Skill / ContextPack / template evolution，但不得自动固化。

最低要求：

- 至少一份 proposal / disposition 示例。
- 明确 human approval gate。
- 明确哪些 runtime result 字段可以进入 proposal，哪些只能留作 evidence。

### F0.2-REQ-5 Evidence And Review Loop

Forge 0.2 必须延续 0.1 release / review / evidence discipline。

最低要求：

- `acceptance/checklist.md` 按 `F0.2-*` 追踪。
- `acceptance/evidence-index.md` 索引 schema、example、commands、tests、review 和 disposition。
- 重要任务有 Claude Code read-only review artifact 和 disposition。

## Draft Cross-Cutting Requirements

### F0.2-XREQ-1 Runtime Boundary Preservation

Runtime result record 不得把 Hermes / OpenClaw Runtime 细节写回 canonical LifeformSpec，除非经过明确 adapter / projection contract。

### F0.2-XREQ-2 Approval-Gated Learning

Runtime result 只能提出长期资产演进 proposal；不能无审批固化 Memory、Skill、ContextPack 或 template。

### F0.2-XREQ-3 Deterministic Local Validation

0.2 release gate 的核心验证命令必须本地可运行、可复现、不依赖网络或 Runtime credentials。

## Draft WONT For Option A

- 不实现完整 event sourcing / audit system。
- 不连接真实 Hermes production logs。
- 不自动生成 Skill / Memory 更新。
- 不实现 OpenClaw Adapter prototype。
- 不实现完整 `forge design` 交互 UI。

## Confirmation Questions

1. 是否确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice？
2. 如果确认，`RunRecord` 与 `CaseRecord` 是否都进入 0.2，还是只做 `RunRecord`？
3. 0.2 是否需要新增 CLI 命令，例如 `forge ingest-result <path>`，还是先只做 validator/library entry？
4. Runtime result 样例优先使用 Hermes projection 的模拟输出，还是基于真实 Hermes run artifact？