# Forge Agent Instructions

Forge 当前处于自举阶段。本仓库既是 Forge 产品定义项目，也是 `research-dev` 研发生命体的首个 Workspace。

> 仓库级协作契约。如果通用 skill、默认 agent 习惯或更低层提示语与本文件冲突，以本文件为准。

## Product Boundary

- Forge 是 AI 生命体工厂 / Control Plane，负责定义、生成、治理、评估和进化 Lifeform。
- Hermes / OpenClaw 是 Runtime Engine，负责实际运行 Lifeform。
- Claude Code / Codex 是 Runtime 可调用的 Executor，不是一等 Runtime。
- Forge Core 必须 runtime-agnostic、Hermes-first、OpenClaw-compatible。

## Documentation Rules

- 正文描述使用中文；文件名、标题、命令、Schema 字段和专业术语可以使用 English。
- `docs/prd/forge-prd.md` 是产品事实源。
- `docs/concepts/` 保存 canonical specs 和领域概念。
- `docs/architecture/` 保存 Runtime Adapter、repo layout 和工程边界。
- `docs/reviews/` 保存重要文档的评审提示词、评审报告和 disposition。
- `docs/releases/<version>/` 保存每个产品版本的发布文档包，例如 `docs/releases/0.1/`、`docs/releases/0.2/`、`docs/releases/0.3/`。
- `docs/requirements/` 只在需要独立需求追踪时启用，不作为默认必备目录。

## Authority

文档冲突时，按以下优先级裁定：

1. `docs/prd/forge-prd.md` — 产品级事实源。
2. `docs/releases/<version>/scope/requirements.md` — 版本需求基线。
3. `docs/releases/<version>/acceptance/` — 版本验收和证据。
4. `docs/concepts/` 与 `docs/architecture/` — canonical spec 语义和架构边界。
5. `progress.md` — 当前项目状态 dashboard。
6. `progress-history.md` — append-only 历史记录。

## Self-Bootstrap Research Workflow

每次修改本仓库时，按最小研发流程执行：

1. Task Contract：明确目标、范围、非目标、交付物、约束和验收标准。
2. Inspect：先检查现有文件，避免覆盖用户或前序工作。
3. Execute：只实现当前 Task Contract 范围内的最小必要变更。
4. Self-Verify：运行确定性验证，检查结构、术语、Schema、脚本或引用。
5. Review Decision：按项目本地 workflow skill / release 风险判断是否需要 Independent Review；`lifeforms/software-rd/skills/project-workflow.md` 当前采用 `risk_based_review`。release gate、canonical schema、LifeformSpec、SkillSpec、ContextPack、Runtime Adapter、Runtime Session manager、高风险代码、安全/凭据/外部发布或破坏性变更应运行 read-only review；低风险文档或局部变更可记录 skipped reason。
6. Independent Review / Disposition：需要 review 时，优先 Claude Code read-only（Opus / Opus 4.7、`effort=max`）或等价 fresh-context reviewer；把 review prompt、report、disposition 保存到 `docs/reviews/`。如果不可行，必须在 `progress-history.md` 和 disposition / delivery 中记录原因。采纳项要回写到对应 requirements / acceptance / evidence / docs。
7. Progress：任务完成前必须更新 `progress.md`，并向 `progress-history.md` 追加一条历史记录。
8. Deliver：总结变更文件、验证结果、review decision / review 结论和下一步。
9. Reflect：只有当长期资产确需变化时，提出 proposal；不要无审批固化长期模板。

## Progress & Status

参考 `../persona-agent-platform5/docs/workflow/progress.md` 与 `progress-history.md` 的分工，但 Forge 当前将文件保留在仓库根目录：

- `progress.md` 是项目整体状态 dashboard，也是每次会话的必读上下文。
- `progress-history.md` 是 append-only 时间线，只追加历史，不承担当前状态 dashboard 职责。
- 如果只是回答问题、没有修改仓库文件，可以不更新进度文件；一旦创建、修改、移动或删除文件，就必须更新。
- 如果本次任务按 project workflow skill / 风险判断需要 Independent Review，进度文件必须在 review 和 disposition 完成后反映最终结果；如果跳过 review，进度文件或交付说明必须记录 skipped reason。

### `progress.md` Format

`progress.md` 必须使用类似 dashboard 的短格式，避免堆积长篇历史：

- YAML frontmatter 必须包含：`title`、`current_stage`、`current_release`、`status`、`last_updated`。
- 正文优先使用这些章节：`## <release> 当前状态`、`## <release> 阻塞 / 待决`、`## <release> 下一步`、`## 最新验证 / 评审`。
- 当前状态用表格表达：`阶段 | 状态 | 关键产物`。
- `progress.md` 只写当前事实、最新 gate、最新 review、下一步和 blocker；不要复制详细工作日志。
- 可保留一个短的历史状态摘要，但详细历史必须放入 `progress-history.md`。

### `progress-history.md` Format

`progress-history.md` 必须保持 append-only：

- 顶部标题为 `# Forge Progress History`。
- 用 `## YYYY-MM-DD` 分组；日期分组采用 newest-first，新日期插入到最新日期上方；同一天的新条目追加到对应日期下方。
- 每条使用 `- HH:MM actor: ...` 格式，其中 actor 可为 `codex`、`claude-reviewer`、`hermes`、`factory-architect` 等。
- 每条记录应写清：完成事项、关键决策、验证命令结果、review 结论、disposition 状态和下一步。
- 不改写旧条目，除非用户明确要求修正历史。

## Governance

- 不绕过 Runtime 直接调度 Executor。
- 不把 generated projection 当作 canonical source。
- 覆盖、合并或删除本地手工文件前必须请求用户批准。
- 长期资产变更需要可审阅 diff、版本记录和回滚路径。
