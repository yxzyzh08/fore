# Forge 0.2 Requirements Baseline Review Prompt

你是独立产品需求评审专家，正在评审 Forge 0.2 的版本需求基线。请只评审，不要编辑文件。

## Product Context

Forge 是 AI 生命体工厂 / control plane，用于定义、生成、治理、评估和演进 AI Lifeform。Forge 拥有 canonical `LifeformSpec`、`WorkflowSpec`、`SkillSpec`、`ContextPack`，并将它们编译为 Hermes / OpenClaw 等 Runtime 可消费的 projection。

关键边界：

- Forge = control plane / factory / canonical source owner。
- Hermes / OpenClaw = Runtime Engine，运行 Lifeform Runtime Instance。
- Claude Code / Codex = Executor，不是一等 Runtime。
- Forge 0.2 confirmed primary slice = Runtime Result Ingestion Sample。
- 0.2 Must Have 只实现 `RunRecord` sample；`CaseRecord` 只作为 future service workflow direction。
- `python3 -m forge validate-result <path>` 是 0.2 deterministic local validation entry。
- Runtime result 只能提出 proposal，不能自动固化 Memory / Skill / ContextPack / template。
- OpenClaw Adapter、`forge design` CLI、真实 Hermes Runtime bridge 都不属于 0.2 Must Have。

## Files To Review

请阅读并交叉检查：

1. `AGENTS.md`
2. `progress.md`
3. `docs/releases/0.2/README.md`
4. `docs/releases/0.2/brief.md`
5. `docs/releases/0.2/scope/options.md`
6. `docs/releases/0.2/scope/requirements.md`
7. `docs/releases/0.2/scope/open-questions.md`
8. `docs/releases/0.2/scope/prd-delta.md`
9. `docs/releases/0.2/scope/non-goals.md`
10. `docs/releases/0.2/acceptance/checklist.md`
11. `docs/releases/0.2/acceptance/evidence-index.md`
12. `docs/releases/0.2/tracks/00-scope-confirmation/tasks.md`
13. `docs/releases/0.2/tracks/00-scope-confirmation/acceptance.md`
14. `docs/releases/0.2/tracks/01-runtime-result-ingestion/brief.md`
15. `docs/releases/0.2/tracks/01-runtime-result-ingestion/tasks.md`
16. `docs/releases/0.2/tracks/01-runtime-result-ingestion/acceptance.md`
17. `docs/releases/0.2/handoff/carryover.md`
18. `docs/releases/0.2/handoff/new-session-execution.md`

## Review Goals

请判断当前 0.2 requirements baseline 是否适合进入 Runtime Result Ingestion implementation。重点评审：

1. Baseline：`requirements.md` 是否不再是 draft，且稳定固定 Option A。
2. Scope：0.2 是否保持一个纵切，没有扩大到 OpenClaw Adapter、`forge design` CLI 或真实 Hermes Runtime bridge。
3. Requirement IDs：`F0.2-REQ-*`、`F0.2-XREQ-*`、`F0.2-SHOULD-*`、`F0.2-WONT-*` 是否稳定、粒度合适、可验收。
4. Acceptance：`acceptance/checklist.md` 是否能追踪每个 requirement，并正确区分 baseline complete 与 implementation pending。
5. Evidence：`evidence-index.md` 是否能支撑下一阶段 implementation evidence，不伪造尚未完成的 evidence。
6. Open Questions：是否还有阻塞 implementation 的问题。
7. Boundary：Forge / Runtime / Executor 边界是否一致；是否把 simulated Hermes output 当成真实 Runtime bridge。
8. Governance：Runtime result 是否只能提出 approval-gated evolution proposal，而不能自动固化长期资产。
9. Consistency：README、brief、options、requirements、open questions、tracks、carryover、progress 是否有当前状态矛盾。

注意：本 review report 和 disposition 会在你输出后由 orchestrator 保存；不要因为当前 review report/disposition 文件尚未存在而判定 baseline 阻塞。你可以指出 progress 或 scaffold validator 在 review 后需要同步，但请把它们与 requirements baseline 本身的问题区分开。

## Output Format

请用中文输出评审报告，结构如下：

```markdown
# Forge 0.2 Requirements Baseline Review

## Verdict

给出结论：
- Ready / Ready with changes / Not ready
- 一句话说明原因

## Blocking Findings

按严重程度列出阻塞问题。每条包含：
- ID：`BR-*`
- 文件和行号或章节
- 问题
- 影响
- 建议修改

如果没有阻塞问题，写“无”。

## Non-Blocking Findings

列出非阻塞但建议修复的问题。每条包含：
- ID：`NB-*`
- 文件和行号或章节
- 问题
- 影响
- 建议修改

## Requirement ID Review

逐项评论 `F0.2-REQ-*` 和 `F0.2-XREQ-*`：
- 是否保留
- 是否拆分 / 合并 / 降级 / 升级
- 理由

## Acceptance And Evidence Review

评价 checklist 和 evidence index：
- 哪些验收项足够好
- 哪些验收项不可验证或证据不足
- 应新增哪些证据

## Scope Recommendation

给出 0.2 scope 调整建议：
- Keep in 0.2
- Move to Should / Carryover
- Add to 0.2
- Explicitly keep out of 0.2

## Final Recommendation

给出进入 implementation 前的最小修改清单，按优先级排序。
```

## Constraints

- 不要修改文件。
- 不要运行网络访问。
- 不要暴露任何凭据或环境变量。
- 不要建议把 Claude Code / Codex 作为 Runtime。
- 不要建议把 OpenClaw Adapter、`forge design` CLI 或真实 Hermes Runtime bridge 纳入 0.2 Must Have。
- 不要建议把 release review artifacts 放入 `docs/releases/0.2/reviews/`；review artifacts 必须留在 `docs/reviews/`。
