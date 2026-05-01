# Forge 0.2 Canonical Doc Updates

## Required After Stable Baseline

- [x] Runtime Result Ingestion implementation 已新增 `docs/concepts/runtime-result-ingestion.md`，作为 `RunRecord`、future `CaseRecord`、record lifecycle、proposal boundary 和 validation expectations 的 concept source。
- [ ] 如果 implementation review 发现 `docs/concepts/learning-and-evolution.md` 中的 RunRecord / CaseRecord 语义与 0.2 baseline 冲突，应通过 review disposition 回写该 concept，而不是只改 release package。
- [ ] 如果 implementation review 要求新增 runtime adapter provenance 约束，应同步更新 `docs/architecture/runtime-adapters.md`。

## Not Required For 0.2 Must Have

- OpenClaw Adapter prototype 不回写 `docs/architecture/runtime-adapters.md` 为实现状态；只保留 compatibility direction。
- `forge design <lifeform>` CLI 不更新 `docs/concepts/lifeform-design-session.md` 为已实现能力。
- Hermes runtime execution bridge 不更新为真实 integration 状态。

## Rule

确认进入 0.2 must-have 的长期事实必须回写 PRD、concepts、architecture 或 decisions，不能只留在 release package。Release-specific implementation evidence 仍放在 `docs/releases/0.2/acceptance/` 和 `docs/reviews/`。
