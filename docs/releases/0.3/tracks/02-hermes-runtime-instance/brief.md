# Track 02: Hermes Runtime Instance

## Goal

定义最小 handoff，让人类理解一个已批准 Lifeform projection 如何作为 Hermes Runtime Instance 运行，同时避免把 Forge 变成 Hermes process manager。

## Candidate Deliverables

- Hermes Runtime Instance handoff format。
- Optional architecture doc or runtime-adapter update explaining instance boundary。
- Validation that handoff refs point to canonical assets and Hermes projection manifest。
- Optional local Hermes CLI smoke-check instructions, not required for deterministic release gate。

## Boundary

0.3 只支持 Hermes。OpenClaw 保持 future-compatible 但不实现。真实 Hermes credentials、gateway setup 和 production session export 不属于 release validation。Factory Architect 在 0.3 仍是 Forge control-plane 设计角色，不要求独立 Hermes Runtime Instance。
