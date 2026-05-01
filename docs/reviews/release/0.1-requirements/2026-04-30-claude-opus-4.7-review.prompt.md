# Forge 0.1 Requirements Baseline Review Prompt

你是独立产品需求评审专家，正在评审 Forge 0.1 的版本需求基线。请只评审，不要编辑文件。

## Product Context

Forge 是 AI 生命体工厂 / control plane，用于定义、生成、治理、评估和演进 AI Lifeform。Forge 拥有 canonical `LifeformSpec`、`WorkflowSpec`、`SkillSpec`、`ContextPack`，并将它们编译为 Hermes / OpenClaw 等 Runtime 可消费的 projection。

关键边界：

- Forge = control plane / factory / canonical source owner。
- Hermes / OpenClaw = Runtime Engine，运行 Lifeform Runtime Instance。
- Claude Code / Codex = Executor，不是一等 Runtime。
- Forge 0.1 = Hermes-first，但应 runtime-agnostic、OpenClaw-compatible。
- 长期资产变更必须有人类审批。
- 0.1 的核心闭环是：Intent -> Factory Architect -> LifeformDesignSession -> Draft canonical assets -> Human approval -> Validate -> Hermes compile -> Review generated projection。

## Files To Review

请阅读并交叉检查：

1. `docs/releases/0.1/scope/requirements.md`
2. `docs/releases/0.1/acceptance/checklist.md`
3. `docs/releases/0.1/acceptance/evidence-index.md`
4. `docs/releases/0.1/brief.md`
5. `docs/releases/0.1/scope/non-goals.md`
6. `docs/releases/0.1/scope/open-questions.md`
7. `docs/architecture/runtime-adapters.md`
8. `docs/architecture/repo-layout.md`

## Review Goals

请判断当前 0.1 requirements baseline 是否适合进入设计和实现阶段。重点评审：

1. Scope：0.1 是否过大、过小，或混入了后续版本事项？
2. Requirement IDs：`F0.1-REQ-*`、`F0.1-XREQ-*` 是否稳定、粒度合适、可验收？
3. Must / Should / Could / Won't：优先级是否合理？是否有 must-have 应降级，或 should-have 应升级？
4. Acceptance：`acceptance/checklist.md` 是否能证明每个 requirement 完成？是否存在无法验证的验收项？
5. Evidence：`evidence-index.md` 是否能支撑 release gate？是否缺少关键证据类型？
6. Boundary：Forge / Runtime / Executor 边界是否一致？是否又把 Hermes、Claude Code、Codex 混成 Forge 的一部分？
7. Governance：human approval、generated projection provenance、drift detection、progress discipline 是否覆盖了 0.1 必要治理风险？
8. Open Questions：是否还有必须在实现前关闭的问题？
9. Consistency：requirements、brief、non-goals、open-questions、architecture docs 是否互相冲突？

## Output Format

请用中文输出评审报告，结构如下：

```markdown
# Forge 0.1 Requirements Baseline Review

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

逐项评论 `F0.1-REQ-*` 和 `F0.1-XREQ-*`：
- 是否保留
- 是否拆分 / 合并 / 降级 / 升级
- 理由

## Acceptance And Evidence Review

评价 checklist 和 evidence index：
- 哪些验收项足够好
- 哪些验收项不可验证或证据不足
- 应新增哪些证据

## Scope Recommendation

给出 0.1 scope 调整建议：
- Keep in 0.1
- Move to Should / Carryover
- Add to 0.1
- Explicitly keep out of 0.1

## Final Recommendation

给出进入下一阶段前的最小修改清单，按优先级排序。
```

## Constraints

- 不要修改文件。
- 不要运行网络访问。
- 不要暴露任何凭据或环境变量。
- 不要建议把 Claude Code / Codex 作为 Runtime。
- 不要建议把 release review artifacts 放回 `docs/releases/0.1/reviews/`；review artifacts 必须留在 `docs/reviews/`。
