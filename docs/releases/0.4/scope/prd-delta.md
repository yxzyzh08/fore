# Forge 0.4 PRD Delta

## Product Delta

0.4 把 Forge 从“可验证 handoff”推进到“可本地启动 Runtime Session”。这仍服务于 PRD 中的 AI lifeform factory / control plane 定位：Forge 定义、生成、治理和评估；Hermes 运行 Lifeform。

## New Product Facts

- `RuntimeSession` 是 Runtime Instance handoff 的本地运行计划和 lifecycle metadata。
- `forge run` 是本地 Hermes Runtime Session 的主入口。
- Project workflow skill 是执行流程事实源；global/default skills 不是项目流程事实源。
- Review policy 使用 risk-based review，高风险和 release gate 必须 review，低风险任务可记录 skipped reason。

## No Change

- Forge 不变成 Runtime。
- Hermes / OpenClaw 仍是 Runtime Engine。
- Claude Code / Codex 仍是 Executor。
- Runtime output 不会无审批成为 canonical assets。
