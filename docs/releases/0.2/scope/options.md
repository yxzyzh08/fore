# Forge 0.2 Scope Options

## Decision

Human 已确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice。0.2 只选择一个主线作为 release gate，其他候选进入 carryover，避免一次扩太大。

## Option A: Runtime Result Ingestion Sample

目标：让 Forge 能读取 Runtime session / trajectory / task result，并归一化为受治理的 `RunRecord` 样例。0.2 Must Have 只实现 `RunRecord`；`CaseRecord` 作为 service workflow / standby lifeform 的后续方向保留在概念说明或 carryover 中。

已确认交付方向：

- `docs/concepts/runtime-result-ingestion.md`。
- `schemas/run-record.schema.json`。
- `examples/runtime-results/hermes/research-dev/run-record.json`，使用模拟 Hermes output。
- `python3 -m forge validate-result <path>` deterministic local validation entry。
- Validation tests，检查 record 与 lifeform/workspace/projection provenance 关联。
- Proposal / disposition 示例：哪些结果可以提议为 Memory / Skill / ContextPack 变更，且必须经过 human approval gate。

优点：

- 补上 Forge 生命周期的回流闭环。
- 直接服务 learning/evolution，但不自动固化长期资产。
- 可在没有完整 Runtime 的情况下用 sample result 做最小验证。

风险：

- 需要小心定义 Runtime artifact 与 Forge governed record 的边界。
- 可能诱发过早设计完整 event sourcing / audit system，应控制为 sample slice。

推荐：confirmed。

## Option B: OpenClaw Adapter Prototype

目标：把 `research-dev` canonical assets 编译到 OpenClaw projection，验证 Forge Core runtime-agnostic、Hermes-first、OpenClaw-compatible。

可能交付：

- `forge compile openclaw research-dev --workspace forge`。
- `examples/projections/openclaw/research-dev/`。
- OpenClaw manifest / runtime notes / executor binding 样例。
- Projection validation tests。

优点：

- 直接证明 Forge 不是 Hermes-only。
- 推动 Runtime Adapter abstraction 更清楚。

风险：

- 如果 OpenClaw projection contract 还不稳定，可能变成猜测式设计。
- 不补 Runtime result 回流，learning/evolution 仍断开。

Disposition：carryover。

## Option C: `forge design <lifeform>` Minimal CLI

目标：把 0.1 文件化 Factory Architect 流程产品化为最小命令入口。

可能交付：

- `python3 -m forge design research-dev --workspace forge` 或等价命令。
- session template generator。
- resume existing `LifeformDesignSession`。
- approval record scaffold。
- conflict report scaffold。

优点：

- 改善人类使用体验。
- 让 Factory Architect 不只是文档流程。

风险：

- 容易做成半成品交互体验。
- 对控制平面能力的本质扩展弱于 Runtime Result Ingestion。

Disposition：carryover。

## Option D: Hermes Runtime Execution Bridge

目标：提高 Hermes projection 的可直接运行程度，减少 0.1 projection sample 与真实 Hermes Runtime 的距离。

可能交付：

- Hermes projection runtime smoke test。
- Hermes profile / system prompt / skill index 与真实 Hermes Agent config 的映射。
- `forge run hermes research-dev --workspace forge` 的最小 dry-run 或 adapter check。

优点：

- 让 projection 更接近真实使用。
- 能暴露 Hermes runtime binding 的实际缺口。

风险：

- 容易越界到 Runtime 实现，而 Forge 应保持 control plane。
- 可能依赖 Hermes 环境和凭据，破坏 deterministic local validation。

Disposition：carryover。

## Confirmed Decision

已确认：选择 Option A `Runtime Result Ingestion Sample` 作为 0.2 primary slice。Stable requirements baseline 已固定 Must Have 为 `RunRecord` sample、`validate-result` local validation、proposal / disposition example 和 evidence / review loop；其他候选进入 carryover。
