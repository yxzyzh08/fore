# Forge 0.2 Release Brief

## Goal

在 0.1 已完成最小控制平面闭环之后，0.2 选择一个可验证产品纵切，补强 Forge 从“定义 / 验证 / 编译”走向“运行反馈 / 多 Runtime / 设计入口 / Runtime 可用性”的下一段能力。

## Candidate Primary Slices

1. Runtime Result Ingestion sample：定义并实现最小 `RunRecord` / `CaseRecord` 样例，让 Runtime session / trajectory / task result 能回到 Forge governance。
2. OpenClaw Adapter prototype：把 `research-dev` canonical assets 编译到 OpenClaw projection，证明 Runtime-agnostic 不是口号。
3. `forge design <lifeform>` minimal CLI：把 0.1 文件化 Factory Architect 流程变成最小可操作入口。
4. Hermes runtime execution bridge：提高 Hermes projection 的可直接运行程度，减少 sample projection 与真实 Runtime 的距离。

## Recommended Slice

推荐 0.2 选择 `Runtime Result Ingestion sample` 作为 primary slice。

原因：

- 0.1 已经完成 `Validate -> Hermes compile -> Review generated projection`。
- Forge 的长期价值还需要证明 Runtime 运行结果能回到 Forge，并受 governance 控制。
- Runtime Result Ingestion 不需要先实现完整 Runtime，也不会把 Executor 提升为 Runtime。
- 该 slice 能自然连接 learning/evolution、approval gate、RunRecord/CaseRecord 和后续 Skill / Memory proposal。

## Scope Confirmation Milestones

1. Human 确认 0.2 primary slice。
2. 将 `scope/requirements.md` 从 draft 收敛为 stable `F0.2-*` baseline。
3. 对 0.2 requirements 运行 Claude Code read-only review。
4. 处理 disposition 并更新 acceptance / evidence。
5. 进入实现 track。

## Boundary

- 0.2 仍保持 Forge 是 control plane / canonical source owner。
- 0.2 不把 Hermes、OpenClaw、Claude Code 或 Codex 的 runtime/executor 细节写回 canonical LifeformSpec。
- 0.2 不绕过 human approval gate 自动固化长期 Memory / Skill / template。
- 未被 human 选为 primary slice 的候选能力进入 carryover。