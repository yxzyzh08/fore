---
title: Forge 项目进度
current_stage: "0.4-runtime-session-draft"
current_release: 0.4
status: draft-in-progress
last_updated: "2026-05-05T10:43"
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
| Scope direction | released | Human 已纠正方向：0.3 支持通过持续人机沟通创建 AI Lifeform，不做一键生成；0.3 只考虑 Hermes Runtime Instance |
| Release package | released | `docs/releases/0.3/`、`docs/release-notes/0.3.md`、`docs/runbooks/forge-0.3-release.md` 已发布；annotated tag `0.3` 已存在 |
| Sample design session | completed | `examples/design-sessions/software-rd-bootstrap/session.yaml` 已记录 conversation state、question backlog、assumptions、reference workflow 和 draft asset plan |
| Software-rd handoff | completed | `lifeforms/software-rd/lifeform.yaml`、Hermes projection、Runtime Instance handoff 和 learning/memory gate 已完成验证 |
| Hermes local launcher | transitional | `scripts/run-hermes-0.3-instance.py` 保留为 transitional helper；0.4 起推荐 `python3 -m forge run software-rd --workspace forge` |

## 0.3 阻塞 / 待决

- 无 0.3 must-have blocker。
- Carryover 已进入 0.4：formal `forge run` / RuntimeSession manager；仍待后续版本处理 production Hermes bridge、OpenClaw Adapter、Full RuntimeInstanceSpec、CaseRecord、event sourcing / audit system。

## 0.3 下一步

1. 历史复刻可用 `python3 scripts/run-hermes-0.3-instance.py`；日常使用改用 0.4 `python3 -m forge run software-rd --workspace forge`。
2. 如需远端发布，配置 remote 后 push `main` 与 `0.3`。

## 0.4 当前状态

| 阶段 | 状态 | 关键产物 |
|------|------|----------|
| Scope direction | draft-confirmed | Human 已同意继续 0.4；primary slice 为 `Usable Hermes Runtime Session`，不扩大到 production bridge |
| Release package | draft-in-progress | `docs/releases/0.4/` 已创建，包含 requirements、tracks、acceptance、handoff 和 release notes draft |
| RuntimeSession concept | drafted | `docs/concepts/runtime-session.md` 定义 RuntimeSession metadata、本地 lifecycle、handoff 边界和 project workflow skill 引用 |
| Forge run CLI | validated | `forge/runtime_session.py` 与 `forge/__main__.py` 新增 `run/status/attach/stop`；支持 `--here` / `--project-root`，Hermes cwd 指向目标项目，Forge 仅作为 control plane；已处理 existing tmux session，避免 `duplicate session` 报错；新增 PEP 668-safe `scripts/setup-forge-dev-env.py` |
| Project workflow skill | validated | `lifeforms/software-rd/skills/project-workflow.md` 定义 Task Contract、execution flow 和 `risk_based_review`；`AGENTS.md` / `CLAUDE.md` 已改为项目 skill / 风险驱动 review policy |
| Review / disposition | completed | `docs/reviews/release/0.4-runtime-session/2026-05-03-claude-review.md` 返回 `CHANGES_REQUESTED`；B1 已修复，B2 partial-diff limitation 已记录 disposition |

## 0.4 阻塞 / 待决

- 无当前 slice blocker。
- 已修复真实启动时 existing tmux session 导致 `duplicate session: software-rd-for-forge` 的问题。
- 已补 `--here` / target project cwd，可从外部项目目录启动 `software-rd`，避免默认污染新项目上下文。
- 已修复 Debian / Ubuntu PEP 668 下 `python3 -m pip install -e .` 报 `externally-managed-environment` 的安装路径：改为 Forge-local source-linked venv。
- 已修复 external `--here` real launch 中 Hermes/tmux 立即退出导致后续 `tmux send-keys` 报 `can't find pane` 时缺少清晰诊断的问题：现在 `tmux new-session` 后先确认 session 仍存在，失败时停止并输出 hermes 启动诊断命令。
- 已修复 `tmux new-session` 后立即检查 session 存在导致的 readiness race：现在等待短时间确认 tmux session 可见后再发送 bootstrap message。
- 已修复 external `--here` 在真实 Hermes 启动较慢时 2.5s readiness 窗口过短导致误报 not ready 的问题：等待窗口扩展到 10s，并保留真实退出时的清晰诊断。
- 待决：是否写回 `running/stopped` state、是否捕获 Hermes session id、真实 Hermes smoke check、session export / RunRecord 自动化、创建新项目后的 Forge Workspace / ContextPack proposal 流程。

## 0.4 下一步

1. 开发 Forge 自身：`python3 -m forge run software-rd --workspace forge`。
2. 开发外部新项目：先在 Forge 仓库执行 `python3 scripts/setup-forge-dev-env.py`，再到目标项目目录执行 `/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here`。
3. 用一次真实外部项目任务 smoke `--here` 交互体验，再决定是否补 `running/stopped` state write-back 和 Workspace / ContextPack proposal workflow。
4. release gate 前如需发布 0.4，再保存 captured validation run、补 release notes、更新 CHANGELOG 并创建 tag。

## 最新验证 / 评审

- 0.4 Runtime Session：TDD RED 已观察到 `forge.runtime_session` 缺失和 `lifeforms/software-rd/skills/project-workflow.md` 缺失；随后新增 RuntimeSession manager、`forge run/status/attach/stop`、project workflow skill、0.4 release package 和 runbook。验证通过：`python3 scripts/validate_scaffold.py`（260 expected files）、61 tests OK、`git diff --check`、`py_compile`、canonical/projection/handoff validation、`forge run --dry-run --no-attach`、`forge status`、`forge attach --dry-run`、`forge stop --dry-run`、one-shot query dry-run。22:41 修复真实运行遇到 existing tmux session 的 `duplicate session`：新增回归测试，`forge run` 现在先检查 `tmux has-session`，存在时提示 attach，不再重复创建；新 session 只发送一条读取 launch prompt 文件的 bootstrap message。12:01 补 `--here` / `--project-root`：TDD 覆盖 Forge control plane root 与目标项目 cwd 分离、目标项目 `.forge/runtime-sessions/software-rd/` metadata、tmux `-c <target_project>` 和 editable install packaging；12:03 验证通过：261 expected files、67 tests OK、Forge workspace dry-run、外部目录 `--here` dry-run metadata smoke、`py_compile` 和 `git diff --check`。09:57 修复 PEP 668 安装阻塞：新增 `scripts/setup-forge-dev-env.py` 创建 source-linked venv，避免写系统 Python；验证通过：262 expected files、69 tests OK、`.venv/bin/python -m forge --help`、Forge workspace dry-run、外部目录 `.venv/bin/python -m forge run software-rd --here --dry-run --no-attach --skip-validation` metadata smoke、`py_compile` 和 `git diff --check`。10:09 修复 `can't find pane` 启动路径：TDD 新增 Hermes 立即退出的 tmux readiness regression test，`launch_runtime_session()` 在 `tmux new-session` 后确认 session 仍存在，若不存在则不再 `send-keys`，而是返回非零并打印 hermes startup 诊断命令；验证通过：`tests.test_forge_run` 11 tests OK、focused 15 tests OK、完整相关 70 tests OK、真实 `/home/cgs/github_projects/dev-workflow-skills2` `--here --skip-validation --no-attach` 启动成功并清理 session、`py_compile` 和 `git diff --check`。10:21 修复 post-new-session readiness race：新增等待 tmux session 可见的回归测试和 `wait_for_tmux_session()`，避免刚创建 session 时立即 has-session 误判；验证通过：262 expected files、16 focused tests OK、71 full tests OK、Forge `--here --skip-validation --no-attach` 真实启动成功并清理 session、`py_compile` 和 `git diff --check`。10:43 修复 external `--here` readiness 窗口过短：确认 Hermes/tmux 在 `dev-workflow-skills2` 可正常启动但 2.5s wait 仍可能误报 not ready，新增 10s readiness window regression test，`TMUX_READY_ATTEMPTS` 调整为 40；验证通过：真实 `dev-workflow-skills2 --here --no-attach` 启动成功并清理 session、262 expected files、17 focused tests OK、72 full tests OK、`py_compile` 和 `git diff --check`。
- 0.4 review / disposition：`docs/reviews/release/0.4-runtime-session/2026-05-03-claude-review.md` 结论 `CHANGES_REQUESTED`；采纳 B1 并修复 argparse eager default，B2 记录为 partial-diff review limitation 且确认 `launch_runtime_session()` 返回 int；disposition 为 `ACCEPTED_WITH_FIXES_AND_LIMITED_REVIEW`。
- 0.3 Hermes local launcher：新增 `scripts/run-hermes-0.3-instance.py`、`tests/test_run_hermes_0_3_instance.py`、`docs/runbooks/run-hermes-0.3-instance.md` 和 review attempt artifacts；`python3 scripts/validate_scaffold.py` 通过（216 expected files），55 tests OK，canonical/projection/handoff validation、`py_compile`、dry-run one-shot / interactive launch 均通过。Claude Code review attempt 因 provider/model availability 未完成，已记录 disposition。
- 0.3 release finalization：新增 `docs/release-notes/0.3.md`、`docs/runbooks/forge-0.3-release.md`，`CHANGELOG.md` 已移动 0.3 条目；annotated tag `0.3` 已存在。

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
