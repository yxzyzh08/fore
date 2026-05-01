# Forge 0.1 Design Contract

## Purpose

本文件是 0.1 requirements baseline review 之后的下一环节入口。它把已关闭的 0.1 最小答案转化为设计任务，目标是在进入实现前冻结三个 contract：`LifeformDesignSession`、canonical asset validation、Hermes Runtime Projection。

## 0.1 Completion Status

0.1 release gate 时，本文件不再是待执行计划：三个 contract 均已落地到 concept / schema / CLI / projection evidence。独立 review gate 在执行中拆分为 requirements baseline review、canonical validation review、Hermes projection review 和 release-gate sweep review，artifact 统一保存在 `docs/reviews/`。

## Inputs

- `docs/releases/0.1/scope/requirements.md`
- `docs/releases/0.1/scope/open-questions.md`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.md`
- `docs/reviews/release/0.1-requirements/2026-04-30-disposition.md`
- `docs/concepts/lifeform-spec.md`
- `docs/concepts/workflow-spec.md`
- `docs/concepts/context-pack.md`
- `docs/architecture/runtime-adapters.md`

## Design Scope

### 1. LifeformDesignSession Contract

覆盖：`F0.1-REQ-1`、`F0.1-REQ-2`、`F0.1-XREQ-1`。

必须定义：

- `design-sessions/<session-id>/session.yaml` 的字段、状态机和恢复规则。
- Factory Architect 的固定问题集、输入、输出、停止条件和非目标。
- Draft canonical assets 如何引用 session provenance。
- Approval / rejection / deferred disposition 如何让 session 从 `awaiting_approval` 进入 `approved`、`rejected`、`deferred` 或 `applied`。
- Conflict Report 如何记录本地 Workspace 指令与 Lifeform Policy 冲突。

候选产物：

- `docs/concepts/lifeform-design-session.md`
- `schemas/lifeform-design-session.schema.json`
- `examples/design-sessions/research-dev-bootstrap/session.yaml`
- `examples/design-sessions/research-dev-bootstrap/approvals/*.yaml`

### 2. Canonical Asset Validation Contract

覆盖：`F0.1-REQ-3`、`F0.1-REQ-4`、`F0.1-REQ-5`、`F0.1-REQ-6`。

必须定义：

- `LifeformSpec`、`WorkflowSpec`、`SkillSpec`、`ContextPack` 的最低 JSON Schema 覆盖。
- semantic validation 最小集合：start node、end node、node references、actor references、workspace / context-pack / lifeform link。
- `validate_scaffold.py` 与 `forge validate research-dev --workspace forge` 的职责边界。
- 错误输出最低要求：文件、字段或语义关系，以及失败原因。

候选产物：

- 更新 `schemas/*.schema.json`。
- `forge validate research-dev --workspace forge` 或 0.1 等价命令。
- validation evidence 写入 `docs/releases/0.1/acceptance/evidence-index.md`。

### 3. Hermes Projection Contract

覆盖：`F0.1-REQ-7`、`F0.1-XREQ-2`、`F0.1-XREQ-3`。

必须定义：

- Hermes Adapter 输入：canonical LifeformSpec、Workspace attachment、ContextPack、SkillSpec references。
- Hermes Adapter 最小输出：`profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md`、`.forge/manifest.json`。
- Generated marker 格式和 manifest 最小字段。
- `build/hermes/research-dev/` 与 `examples/projections/hermes/research-dev/` 的边界。
- OpenClaw compatibility guardrail：Hermes-specific 文件形态不得写回 canonical spec。

候选产物：

- 更新 `docs/architecture/runtime-adapters.md`。
- `examples/projections/hermes/research-dev/.forge/manifest.json` 或等价 sample manifest。
- Hermes compile evidence 写入 `docs/releases/0.1/acceptance/evidence-index.md`。

## Review Gate

Design Contract 完成后，进入 `0.1 Design Contract Review`。0.1 执行中该 gate 被拆分为多次 read-only review，以便在每个实现切片完成后收口：

- Reviewer：Claude Code read-only，Opus / Opus 4.7，`effort=max`。
- Review artifacts：`docs/reviews/release/0.1-requirements/`、`docs/reviews/release/0.1-canonical-validation/`、`docs/reviews/release/0.1-hermes-projection/`、`docs/reviews/release/0.1-release-gate/`。
- Minimum pass：无 blocking finding 阻塞 `F0.1-REQ-1..8` 和 `F0.1-XREQ-1..4` 的实现；如有 finding，必须有 disposition。

## Exit Criteria

- 0.1 的三个 design contract 都有具体文件、字段和命令边界。
- `open-questions.md` 不再包含阻塞 Must-Have 的问题。
- `acceptance/checklist.md` 和 `evidence-index.md` 能指向即将生成的设计 / 实现证据。
- 下一步可进入 canonical assets、validation command 和 Hermes Adapter 的实现。
