# Forge Progress History

## 2026-05-01


- 14:45 codex: 完成 0.2 发布收口；新增 `docs/release-notes/0.2.md`、`docs/runbooks/forge-0.2-release.md`，将 `docs/releases/0.2/handoff/release-notes-draft.md` 从草稿更新为 release notes 源稿，同步 `CHANGELOG.md`、README、docs index、runbooks index、release notes index、0.2 README、acceptance/evidence 和 progress；验证链通过（152 expected files，45 tests OK，canonical/projection/result validation passed）；提交发布文档并创建 annotated tag `0.2`。
- 14:25 claude-reviewer: 完成 0.2 Runtime Result Ingestion implementation read-only review，报告 `docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；无 blocking finding，I1/I2 要求同步 legacy RunRecord docs 和关闭 review/progress/evidence gate，m2-m7 为 validation hardening / coverage。
- 14:25 codex: 处理 Runtime Result Ingestion review disposition，新增 `docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-disposition.md`；更新 `docs/concepts/learning-and-evolution.md` 和 `docs/architecture/runtime-adapters.md` 对齐 nested `RunRecord` shape；强化 `forge/result_ingestion.py` repo-local refs、proposal evolution refs、date-time 和 multi-proposal disposition 校验；`tests/test_runtime_result_ingestion.py` 扩展到 11 tests；同步 acceptance/evidence、Track 01、scaffold validator 和 progress；完整验证链通过（149 expected files，45 tests OK，canonical/projection/result validation passed），下一步提交。
- 14:18 codex: 启动 0.2 Track 01 Runtime Result Ingestion implementation；先写 `tests/test_runtime_result_ingestion.py` 并观察 `forge.result_ingestion` 缺失导致 RED failure，再实现 `docs/concepts/runtime-result-ingestion.md`、`schemas/run-record.schema.json`、`examples/runtime-results/hermes/research-dev/run-record.json`、proposal / disposition examples、`forge/result_ingestion.py` 和 `forge __main__ validate-result`；`python3 -m unittest tests.test_runtime_result_ingestion -v` 7 tests OK，`python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` 通过并捕获到 `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`；下一步执行 Claude Code implementation review / disposition。
- 14:01 claude-reviewer: 完成 0.2 requirements baseline read-only review，报告 `docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`，结论 `Ready with changes`；无 blocking findings，NB-1 到 NB-10 均为非阻塞同步 / 措辞 / evidence clarity。
- 14:01 codex: 处理 0.2 requirements review disposition，新增 `docs/reviews/release/0.2-requirements/2026-05-01-disposition.md`；将 `docs/releases/0.2/scope/requirements.md` 稳定为 `F0.2-*` baseline，关闭 implementation blockers，更新 acceptance/evidence、Track 00/01/02/03、carryover、release notes、docs index、README 和 scaffold validator；最终验证 `python3 scripts/validate_scaffold.py` 通过（137 expected files），`python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v` 34 tests OK，canonical validation 与 Hermes projection validation 均通过；下一步进入 Runtime Result Ingestion implementation。
- 13:37 codex: Human 确认 0.2 primary slice 采用 Option A `Runtime Result Ingestion Sample`；新增 `docs/releases/0.2/handoff/new-session-execution.md` 作为新 session 执行交接，明确先完成 stable requirements baseline 和 requirements review / disposition，再进入 Runtime Result Ingestion implementation。
- 13:37 claude-reviewer: 完成 0.2 handoff read-only review，报告 `docs/reviews/release/0.2-handoff/2026-05-01-claude-opus-4.7-review.md`，初始结论 `BLOCKED`；blocking findings 为 progress/dashboard 未同步、history 缺条目、acceptance/evidence 仍写等待 human confirmation。
- 13:37 codex: 处理 0.2 handoff review disposition，新增 `docs/reviews/release/0.2-handoff/2026-05-01-disposition.md`；更新 0.2 README、brief、scope/options、requirements、open questions、PRD delta、non-goals、acceptance/evidence、Track 00/01 notes、release notes draft、progress 和 scaffold validator，使当前状态统一为 `human-scope-confirmed-pending-requirements-baseline`。
- 13:18 claude-reviewer: 完成 0.1 自举操作手册与 0.2 scope draft read-only review，报告 `docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；无 blocking finding，I1/I2/I3/m1/m3/m4/m5 已采纳处理，m2 延后到 human 确认 0.2 primary slice 后处理。
- 13:18 codex: 新增 `docs/runbooks/forge-0.1-self-bootstrap.md` 和 `docs/releases/0.2/` scope confirmation 草案，推荐 Option A Runtime Result Ingestion Sample 作为 0.2 primary slice；新增 `docs/reviews/release/0.2-scope-draft/` review artifacts 和 disposition，更新 scaffold validator、README、docs index、runbooks index 和 progress；最终验证 `python3 scripts/validate_scaffold.py` 通过（128 expected files），`python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v` 34 tests OK，canonical validation 与 Hermes projection validation 均通过。
- 12:29 claude-reviewer: 完成 0.1 release gate sweep read-only review，报告 `docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；无 blocking finding，I1/I2/m1/m4 为 review close-out / stale count，m2/m3 为非阻塞 cosmetic / informational。
- 12:29 codex: 处理 release gate review disposition，新增 `docs/reviews/release/0.1-release-gate/README.md`、review prompt、review report 和 `2026-05-01-disposition.md`；更新 Track 00/03、`design-contract.md`、`prd-delta.md`、evidence index 和 progress，最终验证 `python3 scripts/validate_scaffold.py` 通过（95 expected files），`python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v` 34 tests OK，`python3 -m forge validate research-dev --workspace forge` 与 `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` 均通过。
- 11:07 codex: 开始下一步 0.1 canonical asset validation，实现 `forge/validation.py` 与 `forge/__main__.py`，新增 `tests/test_canonical_validation.py`，先观察测试因 `forge.validation` 缺失失败，再实现本地入口 `python3 -m forge validate research-dev --workspace forge`；更新 Track 01 tasks / acceptance、0.1 checklist、evidence index、README、scaffold validator 和 review prompt，随后执行 Claude Code read-only review。
- 11:14 codex: 处理 canonical validation Claude Code review，结论 `PASS_WITH_MINOR`；接受 M1/M2 和 m1-m9，延期 m10，修复 missing-file structured error、stderr failure output、relative path normalization、service_workflow checks、end node duplicate check，并把 tests 扩展到 18 个；新增 captured run `examples/validation-runs/2026-05-01-canonical-validation.txt`，更新 requirements、Track 01 notes、acceptance/evidence、disposition 和 progress。
- 11:47 codex: 启动 Hermes Runtime Projection slice，先按 TDD 写 `tests/test_hermes_projection.py` 观察 `forge.projection` 缺失失败，再实现 `forge/projection.py`、扩展 `forge/__main__.py` 的 `compile hermes` / `validate-projection hermes`，生成 `examples/projections/hermes/research-dev/`，覆盖 manifest source mapping、generated marker、source checksum drift、output baseline drift 和 `--force` overwrite gate。
- 12:06 codex: 完成 Hermes projection Claude Code read-only review/disposition，结论 `PASS_WITH_MINOR`；采纳 N1-N7，更新 progress/history、runtime adapter manifest example、Track 02 notes、0.2 carryover、evidence index 和 disposition，补 malformed manifest / wrong runtime target / canonical validation failure tests，并将 CLI test 改为 temp `--output` 以避免删除真实 `build/` 内容。
- 12:11 codex: 继续 release gate sweep，更新 `docs/releases/0.1/README.md`、`handoff/canonical-doc-updates.md` 和 `handoff/release-notes-draft.md`，确认 0.1 must-have evidence 无 pending，并把剩余事项归入 carryover。
- 10:14 codex: 根据 human 要求参考 `../persona-agent-platform5/docs/workflow/progress.md` 与 `progress-history.md`，将 Forge 进度文件职责调整为 `progress.md` 当前状态 dashboard + `progress-history.md` append-only history；同步更新 `AGENTS.md` / `CLAUDE.md` 的 Progress & Status 规则，新增每个完成任务需 Claude Code read-only review 的流程要求；当前等待 Claude Code review 和 disposition 收口。
- 10:20 codex: 完成 progress discipline Claude Code read-only review，报告为 `docs/reviews/repo-governance/progress-discipline/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；采纳并处理 M1、m1、m2、m3、m4、m5，新增 review 目录 README 与 disposition，更新 evidence index、validator、progress dashboard 和 AGENTS 日期排序规则；最终验证 `python3 scripts/validate_scaffold.py` 通过，检查 70 个 expected files 和 JSON schema syntax。

## 2026-04-30

- 确定产品名 Forge。
- 明确 Forge / Runtime / Executor 三层边界。
- 将 PRD 瘦身为 v0.3，并把详细 spec / workflow / adapter 内容拆到 concept 和 architecture docs。
- 启动 Forge 自举：本仓库作为 `research-dev` Lifeform 的首个 Workspace，开始创建最小脚手架。

- 收敛 0.1 release scope：将版本需求源明确为 `docs/releases/0.1/scope/requirements.md`，将相对长期 PRD 的变化记录改为 `scope/prd-delta.md`。
- 删除版本内 `docs/releases/0.1/reviews/`，确认 `docs/reviews/` 是唯一 review artifact / disposition 目录，release package 只通过 evidence index 引用 review。
- 更新 `AGENTS.md` 和 `CLAUDE.md`，要求 Codex、Claude Code 和其他 Executor 完成 Forge 仓库文件修改任务时同步更新 `progress.md` 并追加 `progress-history.md`。
- 更新 scaffold validator 并验证通过：`python3 scripts/validate_scaffold.py` 检查 56 个 expected files 和 JSON schema syntax。

- 将 `docs/releases/0.1/scope/requirements.md` 重构为带稳定 ID 的 0.1 需求基线，新增 `F0.1-REQ-*`、`F0.1-XREQ-*`、`F0.1-SHOULD-*`、`F0.1-COULD-*` 和 `F0.1-WONT-*` 追踪键。
- 将 `docs/releases/0.1/acceptance/checklist.md` 改为 requirement-traceable acceptance，并同步 `docs/releases/0.1/acceptance/evidence-index.md`，使验收和证据按 requirement ID 追踪。
- 更新 `progress.md`，记录 0.1 已进入带稳定需求 ID 的需求基线阶段，下一步聚焦 `LifeformDesignSession`、`research-dev` assets、validation 和 Hermes Adapter。

- 创建 `docs/reviews/release/0.1-requirements/`，保存 0.1 requirements baseline review 的 README、Claude Code review prompt、review report 和初始 disposition。
- 使用 Claude Code read-only、Opus、`effort=max` 完成 0.1 requirements baseline review；由于 Hermes 工具进程未自动加载 `/home/cgs/.bashrc` 中的 Claude API 环境，改用 `env -u ANTHROPIC_AUTH_TOKEN bash -ic ...` 显式加载交互式 bashrc 后运行成功。
- 评审结论为 `Ready with changes`，主要 blocking findings：repo-layout 与 track/projection 路径不一致、REQ-6 验收口径与 `validate_scaffold.py` 不匹配、open questions 阻塞 must-have、XREQ-1 approval gate 不够可验收。
- 更新 scaffold validator 纳入 0.1 requirements review artifacts，并验证通过：`python3 scripts/validate_scaffold.py` 检查 60 个 expected files 和 JSON schema syntax。

- 处理 Claude Code 0.1 requirements baseline review disposition：接受并应用 BR-1 到 BR-5；接受 NB-1、NB-2、NB-3、NB-5、NB-6、NB-7、NB-8；部分接受 NB-4，保持轻量 reviewer 规则而不引入复杂 release-captain 体系。
- 更新 `docs/architecture/repo-layout.md`，补齐 `tracks/00-factory-architect-bootstrap/`、`examples/projections/<runtime>/<lifeform>/` 和 `build/<runtime>/<lifeform>/` 边界。
- 关闭 0.1 实施前阻塞 open questions：`forge design` 不作为 release gate；`LifeformDesignSession` 采用目录式 YAML-first；Hermes Adapter 最小输出固定为 5 个可读文件 + `.forge/manifest.json`；`research-dev` 0.1 只覆盖软件研发 happy path；validation 分为 scaffold / canonical asset / projection 三层。
- 收紧 `F0.1-REQ-6`、`F0.1-XREQ-1`、`F0.1-XREQ-3`：明确 scaffold validation 不是 release gate，approval disposition 最小字段和 session 状态转换，generated manifest 最小字段和 drift baseline。
- 创建 `docs/releases/0.1/design-contract.md` 作为下一环节入口，聚焦 `LifeformDesignSession`、canonical asset validation 和 Hermes Projection contract；同步 acceptance checklist、evidence index、track tasks/notes 和 handoff 文件。
- 验证通过：`python3 scripts/validate_scaffold.py` 检查 61 个 expected files 和 JSON schema syntax。

- 创建 `docs/concepts/lifeform-design-session.md`，定义 `LifeformDesignSession` 的目录式 YAML-first 记录、状态机、Factory Architect 固定问题集、approval record、Conflict Report 和恢复规则。
- 创建 `schemas/lifeform-design-session.schema.json`，为 `session.yaml` 提供最小 JSON Schema，覆盖 id、lifeform/workspace、状态、intent、questions、decisions、draft assets、approval state、evidence refs 和 status history。
- 创建 `examples/design-sessions/research-dev-bootstrap/session.yaml`、`approvals/approve-research-dev-draft.yaml` 和 `conflict-report.md`，使 `research-dev` bootstrap path、human approval gate 和 conflict reporting 有可审阅示例。
- 更新 0.1 release README、acceptance checklist、evidence index、track 00 tasks / acceptance、repo layout、docs index、handoff 和 release notes draft；`F0.1-REQ-1`、`F0.1-REQ-2`、`F0.1-XREQ-1` 的 design evidence 标记为 Complete。
- 更新 scaffold validator，将 LifeformDesignSession concept、schema 和 example evidence 纳入 expected files；`python3 scripts/validate_scaffold.py` 通过，检查 66 个 expected files 和 JSON schema syntax。
- 验证 `examples/design-sessions/research-dev-bootstrap/session.yaml` 和 approval YAML 可解析；`session.yaml` 通过 `schemas/lifeform-design-session.schema.json` 校验，draft assets、approval refs 和 evidence refs 指向的路径存在。
