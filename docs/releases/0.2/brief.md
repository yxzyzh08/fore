# Forge 0.2 Release Brief

## Goal

在 0.1 已完成最小控制平面闭环之后，0.2 选择 Runtime Result Ingestion Sample 作为可验证产品纵切，补上 Forge 从 Runtime output 回到 governance 的第一段能力。

## Confirmed Primary Slice

Human 已确认 0.2 primary slice 为 Runtime Result Ingestion Sample：定义并实现最小 `RunRecord` 样例，让 Runtime session / trajectory / task result 能回到 Forge governance。`CaseRecord` 只在概念中说明为 service workflow / standby lifeform 的后续方向，不进入 0.2 Must Have。

## Carryover Alternatives

1. OpenClaw Adapter prototype：把 `research-dev` canonical assets 编译到 OpenClaw projection，证明 Runtime-agnostic 不是口号。
2. `forge design <lifeform>` minimal CLI：把 0.1 文件化 Factory Architect 流程变成最小可操作入口。
3. Hermes runtime execution bridge：提高 Hermes projection 的可直接运行程度，减少 sample projection 与真实 Runtime 的距离。

原因：

- 0.1 已经完成 `Validate -> Hermes compile -> Review generated projection`。
- Forge 的长期价值还需要证明 Runtime 运行结果能回到 Forge，并受 governance 控制。
- Runtime Result Ingestion 不需要先实现完整 Runtime，也不会把 Executor 提升为 Runtime。
- 该 slice 能自然连接 learning/evolution、approval gate、`RunRecord`/future `CaseRecord` 和后续 Skill / Memory proposal。

## Milestones

1. Human 确认 0.2 primary slice：completed，Option A `Runtime Result Ingestion Sample`。
2. `scope/requirements.md` 已收敛为 stable `F0.2-*` baseline；当前状态为 requirements review / disposition。
3. 对 0.2 requirements 运行 Claude Code read-only review。
4. 处理 disposition 并更新 acceptance / evidence / progress / scaffold validator。
5. 进入 Runtime Result Ingestion implementation track。

## Boundary

- 0.2 仍保持 Forge 是 control plane / canonical source owner。
- 0.2 不把 Hermes、OpenClaw、Claude Code 或 Codex 的 runtime/executor 细节写回 canonical LifeformSpec。
- 0.2 不绕过 human approval gate 自动固化长期 Memory / Skill / template。
- 0.2 使用模拟 Hermes output 作为 sample，不连接真实 Hermes Runtime 或 production logs。
- OpenClaw Adapter、`forge design <lifeform>` minimal CLI 和 Hermes runtime execution bridge 进入 carryover。
