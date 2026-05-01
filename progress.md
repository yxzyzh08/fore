---
title: Forge 项目进度
current_stage: "0.3-released"
current_release: 0.3
status: released
last_updated: "2026-05-01T17:58"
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
- Carryover：OpenClaw Adapter prototype、Hermes projection runtime 可直接运行程度、workspace root portable token、`generated_at` provenance 模型。

## 0.1 下一步

1. 0.1 已被 0.2 继承为自举基线；如需单独复刻 0.1，可参考 `docs/runbooks/forge-0.1-self-bootstrap.md`。

## 0.2 当前状态

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| Scope confirmation | completed | Human 已确认 Option A `Runtime Result Ingestion Sample`；`docs/releases/0.2/handoff/new-session-execution.md` 已记录新 session 执行交接 |
| Requirements baseline | completed | `docs/releases/0.2/scope/requirements.md` 已收敛为 stable `F0.2-*` baseline；Claude Code requirements review `Ready with changes`，disposition 已处理 |
| Runtime Result Ingestion implementation | completed | 已新增 concept、schema、sample `RunRecord`、proposal / disposition examples、`validate-result` library/CLI、11 个 tests 和 captured run；Claude Code implementation review `PASS_WITH_MINOR`，disposition 已处理 |
| Release notes / runbook | completed | `docs/release-notes/0.2.md`、`docs/releases/0.2/handoff/release-notes-draft.md` 和 `docs/runbooks/forge-0.2-release.md` 已发布 |
| Release status | released | 0.2 release gate 已完成；release docs 验证通过；annotated tag `0.2` 指向当前 release commit |

## 0.2 阻塞 / 待决

- 无 0.2 must-have blocker。
- Explicit carryover：portable workspace root token、`CaseRecord` schema / validation、OpenClaw Adapter prototype、`forge design <lifeform>` CLI、真实 Hermes Runtime bridge、完整 event sourcing / audit system。

## 0.2 下一步

1. 如需远端发布，执行 `git push origin main` 和 `git push origin 0.2`。
2. 0.2 已被 0.3 scope draft 继承；0.3 不再选择 `forge design` 一键生成方向，而是选择持续人机沟通创建 Lifeform。

## 0.3 当前状态

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| Scope direction | draft | Human 已纠正方向：0.3 应支持通过持续人机沟通创建 AI Lifeform，不做一键生成；暂时只考虑 Hermes Runtime Instance |
| Release package | draft | `docs/releases/0.3/` 已创建，包含 requirements、tracks、acceptance、handoff 和 release notes draft |
| Primary slice | in-progress | `Hermes-backed Conversational Lifeform Design`：当前 sample 方向为软件研发 AI Lifeform，参考 `../dev-workflow-skills/`，后续沟通可调整 |
| Requirements baseline | scope-draft-reviewed | `docs/releases/0.3/scope/requirements.md` 为 draft `F0.3-*` baseline；read-only review `READY_WITH_CHANGES`，disposition 已处理 boundary / validation / compatibility clarifications |
| Sample design session | draft-reviewed | `examples/design-sessions/software-rd-bootstrap/session.yaml` 已记录 conversation state、question backlog、assumptions、reference workflow 和 draft asset plan；id/workspace/owned-project authority/requirements-confirmation gate 已确认；Hermes runtime surface 待确认；canonical assets 尚未创建 |

## 0.3 阻塞 / 待决

- 无 0.3 must-have blocker。
- Carryover：formal `validate-design-session` CLI、Hermes session export / smoke check、production Hermes bridge、OpenClaw Adapter、Full RuntimeInstanceSpec、CaseRecord、event sourcing / audit system。

## 0.3 下一步

1. 创建 annotated tag `0.3` 并记录 tag target。
2. 如需远端发布，配置 remote 后 push `main` 与 `0.3`。
3. 进入 0.4 scope discovery。

## 最新验证 / 评审

- 0.3 release finalization：新增 `docs/release-notes/0.3.md`、`docs/runbooks/forge-0.3-release.md`，`CHANGELOG.md` 已移动 0.3 条目；最终验证链待 tag 前复跑。

- 0.3 learning / memory gate：`docs/concepts/learning-memory-gate.md` 已新增；`software-rd.learning_policy` 已声明 `proposal_disposition`；新增 validator coverage 要求 `MemoryEvolutionProposal.memory_scope` 与 `promotion_gate`；captured validation 保存到 `examples/validation-runs/2026-05-01-software-rd-learning-memory-gate.txt`。

- 0.3 software-rd assets / handoff review：`docs/reviews/release/0.3-software-rd-assets-runtime-handoff/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；`2026-05-01-disposition.md` 已采纳 I1/I2/M1-M4，M5 作为 test hardening 延后，M6/M7 记录为 intentional / future generalization。
- 0.3 software-rd assets / handoff：TDD RED 已观察到缺少 `lifeforms/software-rd/lifeform.yaml`、Hermes projection 和 `forge.runtime_instance`；随后新增 `lifeforms/software-rd/lifeform.yaml`、`workspaces/software/forge/software-rd-context-pack.yaml`、approval record、Hermes projection、`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`、`forge/runtime_instance.py`、`tests/test_runtime_instance_handoff.py`；captured validation 已通过（213 expected files、52 tests OK、canonical software-rd、Hermes projection、Runtime Instance handoff、RunRecord validation、design-session schema），independent review `PASS_WITH_MINOR` and disposition completed。
- 0.3 software-rd design-session draft：`examples/design-sessions/software-rd-bootstrap/session.yaml` 已通过当前 `schemas/lifeform-design-session.schema.json` 校验；输出保存到 `examples/validation-runs/2026-05-01-software-rd-design-session-draft.txt`。Claude Code read-only review：`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-claude-opus-4.7-review.md`，结论 `READY_WITH_CHANGES`；`2026-05-01-disposition.md` 已采纳并处理 B1/B2 与 M2-M8。
- 0.3 scope draft review：`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.md`，结论 `READY_WITH_CHANGES`；`2026-05-01-disposition.md` 已采纳并处理 blocking boundary ambiguity、schema compatibility、validation owner 和 evidence tracking。
- 0.2 release notes / runbook：`docs/release-notes/0.2.md`、`docs/runbooks/forge-0.2-release.md` 已新增。
- 0.2 requirements baseline review：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`，结论 `Ready with changes`；`2026-05-01-disposition.md` 已采纳并应用 NB-1 到 NB-10。
- Runtime Result Ingestion implementation review：`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；`2026-05-01-disposition.md` 已采纳并应用 I1/I2、m2-m7。
- Runtime Result Ingestion validation：`python3 -m unittest tests.test_runtime_result_ingestion -v` 通过，11 个 tests OK；`python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` 通过，输出已捕获到 `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`。
- `python3 scripts/validate_scaffold.py` 通过于 2026-05-01T15:48 复跑，检查 192 个 expected files 和 JSON schema syntax。
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v` 通过，45 个 tests OK。
- `python3 -m forge validate research-dev --workspace forge` 通过，输出 `Canonical asset validation passed.`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` 通过，输出 `Hermes projection validation passed.`

---

## 0.1 历史状态摘要

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| PRD 瘦身与边界重写 | completed | `docs/prd/forge-prd.md`、`docs/concepts/*`、`docs/architecture/*` |
| 0.1 release package 建立 | completed | `docs/releases/0.1/README.md`、`scope/requirements.md`、`scope/prd-delta.md`、tracks、acceptance、handoff |
| 0.1 requirements review disposition | completed | `docs/reviews/release/0.1-requirements/2026-04-30-disposition.md` |
| `LifeformDesignSession` design evidence | completed | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`examples/design-sessions/research-dev-bootstrap/session.yaml` |
