# Forge 0.2 PRD Delta

## Purpose

本文件记录 0.2 相对长期 PRD 和 0.1 release 的变化。Human 已确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice；stable version requirements source 是 `docs/releases/0.2/scope/requirements.md`。

## Added By Confirmed Runtime Result Ingestion Scope

- 引入 Runtime Result Ingestion 作为 Forge control plane 的回流能力。
- 定义 `RunRecord` 的最小语义：Runtime output 的受治理记录。
- 将 `CaseRecord` 保留为 service workflow / standby lifeform 的后续方向，不作为 0.2 Must Have。
- 增加 Runtime result 到 evolution proposal 的边界：只提出 proposal，不自动固化长期资产。
- 增加本地 deterministic validation entry：`python3 -m forge validate-result <path>`。
- 增加 simulated Hermes output sample 的边界：样例不代表真实 Hermes Runtime bridge。

## Deferred From 0.1 Carryover

0.1 carryover 中以下事项进入 0.2 planning；其中 Runtime Result Ingestion sample 已被 human 选为 0.2 primary slice：

- Runtime Result Ingestion sample：0.2 primary slice。
- OpenClaw Adapter prototype：carryover。
- Hermes projection runtime 可直接运行程度：carryover。
- Workspace root portable token：carryover。
- `generated_at` provenance 模型：carryover。
- `forge design <lifeform>` 交互式体验：carryover。

## Carryover Outside 0.2 Primary Slice

- OpenClaw Adapter prototype。
- Web/TUI 产品界面。
- Evolution Proposal Generator beyond sample proposal / disposition。
- 完整 `forge design` 体验。
- 完整 Runtime execution bridge。
- 完整 event sourcing / audit system。
