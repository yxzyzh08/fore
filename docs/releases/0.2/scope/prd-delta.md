# Forge 0.2 Draft PRD Delta

## Purpose

本文件记录 0.2 draft 相对长期 PRD 和 0.1 release 的变化。Human 确认 0.2 scope 前，本文件只作为候选变化说明，不是需求源。

## Added If Runtime Result Ingestion Is Confirmed

- 引入 Runtime Result Ingestion 作为 Forge control plane 的回流能力。
- 定义 `RunRecord` / `CaseRecord` 的最小语义：Runtime output 的受治理记录。
- 增加 Runtime result 到 evolution proposal 的边界：只提出 proposal，不自动固化长期资产。
- 增加本地 deterministic ingestion validation entry。

## Deferred From 0.1 Carryover

0.1 carryover 中以下事项是 0.2 候选：

- Runtime Result Ingestion sample。
- OpenClaw Adapter prototype。
- Hermes projection runtime 可直接运行程度。
- Workspace root portable token。
- `generated_at` provenance 模型。
- `forge design <lifeform>` 交互式体验。

## Still Deferred Unless Chosen As Primary Slice

- OpenClaw Adapter prototype。
- Web/TUI 产品界面。
- Evolution Proposal Generator。
- 完整 `forge design` 体验。
- 完整 Runtime execution bridge。