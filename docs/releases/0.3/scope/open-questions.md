# Forge 0.3 Open Questions

## Blocking Before Stable Requirements Baseline

1. 第一个 0.3 sample Lifeform 是什么？
   - Baseline disposition：implementation 开始时先询问 human，确认 `lifeform_id`、目标用户、workspace 和初始边界。
   - 不在 scope draft 中替 human 选择样例生命体；该问题保留为 implementation-entry blocker。

2. `LifeformDesignSession` schema 升级如何处理 0.1 示例兼容？
   - Baseline disposition：0.3 引入 `schema_version` 或等价 compatibility 标记；0.1 `examples/design-sessions/research-dev-bootstrap/session.yaml` 保留为 archival evidence，validator 必须能区分 0.1 bootstrap shape 与 0.3 conversational shape。

## Resolved For Draft Baseline

1. 0.3 Hermes Runtime Instance 的默认 surface 是什么？
   - Disposition：profile / projection / handoff 必须 deterministic；真实 Hermes CLI / gateway smoke check 只能作为 optional evidence，不进入 release gate。

2. 设计会话 transcript 如何保存？
   - Disposition：主 `session.yaml` 保存结构化 `turn_log`、question backlog、assumptions 和 decisions；长 transcript 可放 `transcript.md`，但不是 release gate 必需。

3. 是否新增 CLI command？
   - Disposition：推荐 `python3 -m forge validate-design-session <path>` 与 `python3 -m forge validate-runtime-instance hermes <path>`；任何 scaffold / helper 不得描述为一键生成 Lifeform。

4. Draft assets 在 approval 前放在哪里？
   - Disposition：推荐 implementation 使用 canonical path + proposed/draft 状态 + approval evidence validation，确保 git diff 可审阅；approval 前不得视为 applied canonical asset。若 implementation 选择 examples path，必须同时扩展 validator 参数并记录 disposition。

## Non-Blocking Design Questions

1. Hermes Runtime Instance handoff 是否应单独有 schema？
   - 建议：0.3 可以先用 YAML handoff + deterministic validator；后续再抽象通用 RuntimeInstanceSpec。

2. Factory Architect 是否需要自己的 Hermes projection？
   - Disposition：0.3 不需要。Factory Architect 仍是 Forge control-plane 设计角色；如未来产品化为独立 Lifeform，进入 carryover。

3. Design session 的运行结果是否要形成 `RunRecord`？
   - Disposition：0.3 不实现 full result store；但 `Learning Memory Gate` 已说明 design-session / runtime result 只能通过 `RunRecord` + proposal / disposition 进入长期资产。

4. Learning / memory gate 如何处理？
   - Disposition：已采用 `proposal_disposition` 默认策略；`workspace_session` memory 可 append-only with evidence，workspace / lifeform / SkillSpec / template / cross-workspace memory 必须 proposal/disposition。
   - Evidence：`docs/concepts/learning-memory-gate.md`、`lifeforms/software-rd/lifeform.yaml`、`tests/test_runtime_result_ingestion.py`。

## Implementation Gate

implementation entry blocker 已关闭：sample Lifeform、runtime surface、owned-project authority、mandatory gate 与 learning/memory gate 均已确认。后续只保留 optional / carryover 项。
