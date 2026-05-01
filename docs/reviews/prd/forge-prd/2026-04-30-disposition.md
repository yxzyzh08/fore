# Forge PRD Claude Review Disposition

**日期:** 2026-04-30  
**评审对象:** `docs/prd/forge-prd.md`  
**评审来源:** `docs/prd/forge-prd-claude-review.md`

## Accepted

- PRD 需要瘦身，详细 schema / workflow / adapter 内容下沉到 concept 和 architecture docs。
- Open Questions 中已决策项应删除。
- v0.1 第一个 Runtime Adapter 应明确为 Hermes。
- `service_workflow` 客服示例应从 Could Have 提升到 Should Have。
- `RunRecord` / `CaseRecord` 关系应统一。
- ContextPack 与 `AGENTS.md` / `CLAUDE.md` 的 canonical/projection 边界应明确。

## Not Fully Accepted

- 没有机械把 PRD 一级章节压缩到 11 个；当前保留 13 个章节，因为边界清晰比章节数更重要。
- 没有删除 Product Requirements 中所有与第 6 节重复的 requirement bullets；第 6 节是模型概览，第 8 节是可验收需求。

## Changes Made

- `docs/prd/forge-prd.md` 升级到 Draft v0.3 并瘦身。
- 新增 `docs/concepts/lifeform-spec.md`、`docs/concepts/workflow-spec.md`、`docs/concepts/skill-spec.md`、`docs/concepts/context-pack.md`、`docs/concepts/learning-and-evolution.md`。
- 新增 `docs/architecture/runtime-adapters.md`、`docs/architecture/repo-layout.md`。

## Follow-Up

后续评审材料应放入 `docs/reviews/`，而不是继续混放在 `docs/prd/`。
