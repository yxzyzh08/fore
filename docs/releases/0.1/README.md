# Forge 0.1 Release Package

Forge `0.1` 是自举版本，目标是把 Forge 从产品定义推进到最小可验证控制平面。

本版本的中心不是“先做一组 schema”，而是证明 Forge 的最小产品闭环成立：

```text
Intent -> Factory Architect -> LifeformDesignSession -> Draft canonical assets -> Human approval -> Validate -> Hermes compile
```

## Release Contract

0.1 的 requirements document 见 `scope/requirements.md`。本目录记录 0.1 的版本范围、PRD delta、能力 tracks、验收证据和 release handoff；review artifact 统一保存在外层 `docs/reviews/`，长期事实仍需回写到 PRD、concepts、architecture 或 decisions。

当前 0.1 must-have loop 已完成：`LifeformDesignSession`、canonical assets、canonical validation、Hermes projection、review disposition 和 progress/evidence discipline 均已落地，作为 `F0.1-REQ-*` 与 `F0.1-XREQ-*` 的 release-gate 证据。

## Navigation

- `brief.md`：版本章程、目标、范围和里程碑。
- `design-contract.md`：requirements baseline review 后的下一环节入口，定义 design contract scope、review gate 和 exit criteria。
- `scope/requirements.md`：0.1 需求定义、端到端路径、Must Have / Should Have / Will Not Have。
- `scope/prd-delta.md`：相对长期 PRD 的需求变化。
- `scope/non-goals.md`：本版本明确不做的事项。
- `scope/open-questions.md`：本版本仍未关闭的问题，以及已在 0.1 固化的决策。
- `tracks/00-factory-architect-bootstrap/`：Factory Architect bootstrap 与 LifeformDesignSession。
- `tracks/01-schema-and-validation/`：canonical schema 与 validation。
- `tracks/02-hermes-adapter/`：Hermes-first Runtime Projection compile contract。
- `tracks/03-doc-lifecycle/`：review、release package 与 handoff 文档生命周期。
- `acceptance/checklist.md`：版本验收清单。
- `acceptance/evidence-index.md`：验收证据索引；本版本吸收的 review 也在这里引用外层 `docs/reviews/`。
- `handoff/canonical-doc-updates.md`：需要回写长期文档的事项。
- `handoff/carryover.md`：进入后续版本的事项。
- `handoff/release-notes-draft.md`：发布说明草稿。

## Design Contract Evidence

- `docs/concepts/lifeform-design-session.md`：`LifeformDesignSession` 字段、状态机、Factory Architect 问题集、approval record、Conflict Report 和恢复规则。
- `schemas/lifeform-design-session.schema.json`：`session.yaml` 的最小 JSON Schema。
- `examples/design-sessions/research-dev-bootstrap/session.yaml`：`research-dev` bootstrap design session 示例。
- `examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`：human approval disposition 示例。
- `examples/design-sessions/research-dev-bootstrap/conflict-report.md`：Workspace local instructions 与 Lifeform Policy 冲突报告模板。
- `forge/validation.py` 与 `examples/validation-runs/2026-05-01-canonical-validation.txt`：canonical asset validation evidence。
- `forge/projection.py`、`examples/projections/hermes/research-dev/` 与 `examples/validation-runs/2026-05-01-hermes-projection.txt`：Hermes projection evidence。
- `docs/reviews/release/0.1-hermes-projection/2026-05-01-disposition.md`：Hermes projection review disposition。

## Canonical Sources

本目录不是新的产品事实源。长期事实仍应回写到：

- `docs/prd/forge-prd.md`
- `docs/concepts/`
- `docs/architecture/`
- `docs/decisions/`
