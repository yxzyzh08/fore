---
title: Forge 项目进度
current_stage: runtime-result-ingestion-review-complete
current_release: 0.2
status: active
last_updated: "2026-05-01T14:25"
---

## 0.1 当前状态

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| 产品定义 | completed | `docs/prd/forge-prd.md` 已明确 Forge / Runtime / Executor 边界，以及 `WorkspaceDocumentationProfile` 方向 |
| 需求基线 | completed | `docs/releases/0.1/scope/requirements.md` 已使用 `F0.1-*` 稳定 ID；Claude Code requirements review 与 disposition 已完成 |
| 验收与证据 | completed | `docs/releases/0.1/acceptance/checklist.md` 与 `evidence-index.md` 已按 requirement ID 追踪；0.1 must-have evidence 无 pending |
| Factory Architect Bootstrap | completed | `LifeformDesignSession` concept、schema、example session、approval record、Conflict Report 已完成 |
| Canonical Asset Validation | completed | `python3 -m forge validate research-dev --workspace forge` 已可校验 canonical assets；18 个 tests 覆盖 happy path、missing file、workflow、workspace/context 和 stderr failure |
| Hermes Runtime Projection | completed | `python3 -m forge compile hermes research-dev --workspace forge --output examples/projections/hermes/research-dev` 已生成最小 projection；manifest、generated marker、source checksum 和 drift baseline validation 已完成 |
| 文档治理 | completed | `progress.md` / `progress-history.md` 已调整为 dashboard + append-only history 分工；release-gate review / disposition 已处理 |

## 0.1 阻塞 / 待决

- 无 0.1 must-have blocker。
- Carryover：Runtime Result Ingestion sample、OpenClaw Adapter prototype、Hermes projection runtime 可直接运行程度、workspace root portable token、`generated_at` provenance 模型。

## 0.1 下一步

1. 0.1 release gate 可签出；如需正式发布，执行人工 sign-off / tag / release note 发布流程。
2. 0.2 已完成 stable requirements baseline；下一步进入 Runtime Result Ingestion implementation。

## 0.2 当前状态

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| Scope confirmation | completed | Human 已确认 Option A `Runtime Result Ingestion Sample`；`docs/releases/0.2/handoff/new-session-execution.md` 已记录新 session 执行交接 |
| 0.1 自举操作手册 | completed | `docs/runbooks/forge-0.1-self-bootstrap.md` 已说明 0.1 日常自举开发、validation、projection、review、progress 和 git discipline |
| Requirements baseline | completed | `docs/releases/0.2/scope/requirements.md` 已收敛为 stable `F0.2-*` baseline；Claude Code requirements review 结论 `Ready with changes`，disposition 已处理 |
| Runtime Result Ingestion implementation | review-complete | 已新增 concept、schema、sample `RunRecord`、proposal / disposition examples、`validate-result` library/CLI、11 个 tests 和 captured run；Claude Code implementation review `PASS_WITH_MINOR`，disposition 已处理 I1/I2 和 m2-m7 hardening |

## 0.2 阻塞 / 待决

- 无 requirements-baseline blocker。
- 无 0.2 must-have blocker；Runtime Result Ingestion implementation review / disposition 已完成。
- Explicit carryover：OpenClaw Adapter prototype、`forge design <lifeform>` CLI、真实 Hermes Runtime bridge、完整 event sourcing / audit system。

## 0.2 下一步

1. 0.2 release gate 可进入人工 sign-off / tag / release notes 发布流程。
2. 下一开发 slice 可从 carryover 选择：portable workspace root token、OpenClaw Adapter prototype、`forge design <lifeform>` CLI、真实 Hermes Runtime bridge 或 `CaseRecord` direction。

## 最新验证 / 评审

- 0.2 requirements baseline review：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`，结论 `Ready with changes`；`2026-05-01-disposition.md` 已采纳并应用 NB-1 到 NB-10。
- Runtime Result Ingestion implementation review：`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；`2026-05-01-disposition.md` 已采纳并应用 I1/I2、m2-m7。
- Runtime Result Ingestion validation：`python3 -m unittest tests.test_runtime_result_ingestion -v` 通过，11 个 tests OK；`python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` 通过，输出已捕获到 `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`。
- `python3 scripts/validate_scaffold.py` 通过于 2026-05-01T14:25 复跑，检查 149 个 expected files 和 JSON schema syntax。
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v` 通过，45 个 tests OK。
- `python3 -m forge validate research-dev --workspace forge` 通过，输出 `Canonical asset validation passed.`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` 通过，输出 `Hermes projection validation passed.`
- 0.2 scope draft review：`docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；`2026-05-01-disposition.md` 已处理并应用。
- 0.2 handoff review：`docs/reviews/release/0.2-handoff/2026-05-01-claude-opus-4.7-review.md`，初始结论 `BLOCKED`；`2026-05-01-disposition.md` 已处理 B1/B2/B3 和 M1-M6，交接文档可用于新 session。
- 0.1 release-gate sweep review：`docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；0.1 must-have evidence 无 pending。

---

## 0.1 历史状态摘要

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| PRD 瘦身与边界重写 | completed | `docs/prd/forge-prd.md`、`docs/concepts/*`、`docs/architecture/*` |
| 0.1 release package 建立 | completed | `docs/releases/0.1/README.md`、`scope/requirements.md`、`scope/prd-delta.md`、tracks、acceptance、handoff |
| 0.1 requirements review disposition | completed | `docs/reviews/release/0.1-requirements/2026-04-30-disposition.md` |
| `LifeformDesignSession` design evidence | completed | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`examples/design-sessions/research-dev-bootstrap/session.yaml` |
