# Learning Memory Gate

Learning Memory Gate 定义 Runtime result 如何从一次任务输出，进入 workspace memory、Lifeform memory、SkillSpec 或 template evolution 的治理路径。它延续 0.2 `RunRecord` / proposal / disposition 机制，并在 0.3 `software-rd` sample Lifeform 中作为默认学习策略。

## 目标

- 允许 per-project Hermes session 在 workspace 范围内沉淀可恢复的工作记忆。
- 防止 raw runtime output、executor transcript 或临时错误直接变成长期 canonical assets。
- 把可复用研发经验转化为可审阅的 proposal，再由 human disposition 决定是否进入 Lifeform、SkillSpec、template 或 canonical ContextPack。
- 保持 Forge 是 canonical source owner；Runtime 只产生 evidence 和 proposal。

## Memory Scope

| Scope | 语义 | 默认策略 |
| --- | --- | --- |
| `workspace_session` | 单个 Hermes per-project session 的恢复信息、最近决策、任务上下文。 | 可 append-only 记录，但必须引用 RunRecord 或 design-session evidence。 |
| `workspace` | 某个 workspace 的稳定项目事实、命令、约定、验证路径。 | 需要 proposal/disposition；批准后写入 ContextPack 或 workspace doc。 |
| `lifeform` | 跨 workspace 的 Lifeform 行为偏好、策略或边界。 | 必须 human approval；批准后修改 LifeformSpec 或相关 canonical docs。 |
| `skill_spec` | 可复用流程、工具步骤或执行技能。 | 必须 proposal/disposition；Forge canonical SkillSpec governance 处理。 |
| `template` | 影响未来生成或编译的模板。 | 必须 proposal/disposition、diff、rollback path。 |

## Promotion Gate

`software-rd` 采用 `proposal_disposition` promotion gate：

1. Runtime 或 Executor 完成任务后产生 `RunRecord`。
2. Runtime result 只能提出 `MemoryEvolutionProposal`、`ContextPackEvolutionProposal`、`SkillSpecEvolutionProposal` 或 template evolution proposal。
3. Proposal 必须声明：
   - `requires_human_approval: true`
   - `memory_scope`，用于说明影响范围。
   - `promotion_gate: proposal_disposition`
   - `proposed_evolution_refs`，指向待修改的长期资产。
4. Disposition 必须记录 human decision、evidence refs、是否应用 canonical changes 和 rollback path。
5. Validation 不应用 canonical changes；批准后的修改必须作为单独 diff 进入仓库。

## 0.3 Default For `software-rd`

`software-rd` 的默认策略是：

- `workspace_session` 记忆可在 Hermes per-project session 内 append-only 沉淀，用于恢复上下文。
- `workspace` 级稳定事实需要 proposal/disposition 后才能写入 ContextPack。
- `lifeform` memory、SkillSpec、template 和跨 workspace 规则必须 human approval。
- raw runtime output、projection checksum、executor 内部轨迹和临时 warning 只能作为 evidence，不是 memory 本体。

该默认策略已写入 `lifeforms/software-rd/lifeform.yaml` 的 `learning_policy`。

## Validation

0.3 新增 deterministic checks：

- `software-rd.learning_policy` 必须声明 `workspace_memory_promotion_gate: proposal_disposition`。
- `software-rd.learning_policy.memory_update_mode` 必须为 `append_only_with_evidence`。
- `MemoryEvolutionProposal` 必须声明合法 `memory_scope` 和 `promotion_gate: proposal_disposition`。
- `validate-result` 仍然不写 canonical assets。

## Evidence

- Lifeform policy：`lifeforms/software-rd/lifeform.yaml`。
- Concept：`docs/concepts/learning-memory-gate.md`。
- Tests：`tests/test_canonical_validation.py`、`tests/test_runtime_result_ingestion.py`。
- Captured validation：`examples/validation-runs/2026-05-01-software-rd-learning-memory-gate.txt`。
