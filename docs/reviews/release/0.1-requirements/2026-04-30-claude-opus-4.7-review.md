# Forge 0.1 Requirements Baseline Review

## Verdict

- Ready with changes
- 主线闭环、ID 体系和治理结构已经成形，可以进入设计与实现阶段；但仍存在跨文件不一致、F0.1-REQ-6 验收与现实脱节、若干 must-have 受未关闭 open question 直接阻塞，需要先收敛后再开工。

## Blocking Findings

### BR-1
- 文件：`docs/architecture/repo-layout.md`（约 26-31 行的 `tracks/` 目录） vs `docs/releases/0.1/scope/requirements.md`（Track Mapping，第 282-297 行）
- 问题：repo-layout.md 中 `tracks/` 仅列 `01-schema-and-validation/`、`02-hermes-adapter/`、`03-doc-lifecycle/`；requirements.md Track Mapping 已新增 `00-factory-architect-bootstrap/`（实际文件系统也已存在该目录）。
- 影响：架构文档与 release 包脱节，Factory Architect bootstrap 这一 0.1 主线工作没有出现在 canonical repo layout 中，会让后续 reviewer 误以为 track 00 不是合法目录。
- 建议修改：在 `docs/architecture/repo-layout.md` 的 `tracks/` 列表里补充 `00-factory-architect-bootstrap/`，并在 directory responsibilities 中加注此 track 是 Factory Architect 设计闭环的归属。

### BR-2
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-REQ-7 第 152 行；F0.1-COULD-2 第 242 行；以及 `docs/architecture/repo-layout.md`
- 问题：requirements.md 多处引用 `examples/projections/hermes/research-dev/`，但 `docs/architecture/repo-layout.md` 的 `examples/` 树只列 `examples/lifeforms/`，且实际仓库只有 `examples/lifeforms/`，没有 `examples/projections/` 子树。
- 影响：示例 projection 的目标路径在两份 canonical 文档之间不一致。一旦 0.1 实施时按 requirements.md 提交示例 projection，就会偏离 repo-layout.md，从而触发 0.1 自己定义的 drift 风险。
- 建议修改：在 `docs/architecture/repo-layout.md` 的 `examples/` 子树中显式加上 `projections/<runtime>/<lifeform>/`，并在 Generated Assets 段落中说明 `examples/projections/` 是“示例 projection 提交位置”，与 `build/<runtime>/<lifeform>/` 的“常规 build artifact”区分。

### BR-3
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-REQ-6（第 134-143 行）；`docs/releases/0.1/acceptance/checklist.md` 第 22 行；`scripts/validate_scaffold.py`
- 问题：F0.1-REQ-6 的核心交付是“本地 deterministic control-plane entry 执行 validation 和 compile”，acceptance 也写“一键执行基础 validation”。但现有 `scripts/validate_scaffold.py` 只校验 release scaffold 文件存在，不读取/校验任何 canonical YAML（`lifeform.yaml`、`workflow_spec`、`context-pack.yaml` 等）。requirement 在文末把它列为“过渡入口”，但 checklist.md 仍把它直接挂为 F0.1-REQ-6 的证据，会让 release gate 误判通过。
- 影响：会出现“F0.1-REQ-6 acceptance 已通过 / 但 F0.1-REQ-5 schema validation 仍 pending”的不可调和状态；过渡入口被当成最终入口验收。
- 建议修改：（a）在 F0.1-REQ-6 中明确区分“过渡入口（scaffold 完整性）”与“0.1 release gate 入口（canonical asset validation）”；（b）在 checklist 中把 `validate_scaffold.py` 标为 partial 或在 Verification 列里写清楚它只覆盖 doc scaffold；（c）增加一个明确的最低集合，例如“0.1 release gate 要求 `forge validate research-dev` 或等价命令对 `lifeforms/research-dev/lifeform.yaml` 与对应 ContextPack 跑通 schema + semantic check”。

### BR-4
- 文件：`docs/releases/0.1/scope/open-questions.md`（Still Open Before Implementation 第 1-5 项）；`docs/releases/0.1/scope/requirements.md` F0.1-REQ-2、REQ-3、REQ-5、REQ-7
- 问题：`Still Open` 中 5 条问题（forge design 是否进 CLI、LifeformDesignSession 文件格式、Hermes Adapter 文件边界、research-dev WorkflowSpec 深度、validation 分层）每一条都直接锁住一条 Must-Have 的可验收性。例如不确定 LifeformDesignSession 文件格式，就无法判定 F0.1-REQ-2 的 acceptance “最小记录格式已定义、支持恢复、状态、决策、开放问题和 draft references”。
- 影响：requirements.md 自称是 0.1 的“唯一版本需求源”，但其多个 must-have 验收都依赖未关闭的设计决策。如果开工前不收敛，会反复出现“需求看似冻结、实现却被反复 reroute”的浪费。
- 建议修改：在进入实施前，至少对每条 open question 给出 0.1 的“最小可接受答案”（不必是最终设计），并把答案合并进对应 requirement 的最低要求段落或 acceptance verification 中；剩下未决项移入 carryover 或 0.2 open questions。

### BR-5
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-XREQ-1（第 169-178 行）；`docs/releases/0.1/acceptance/checklist.md` 第 25 行
- 问题：XREQ-1 是 0.1 的核心治理 gate（“长期资产变更必须有人类批准”），但需求层只描述“Approval / rejection / deferred disposition 必须能记录到文件或 evidence”，acceptance 写“有 approval / disposition 路径 + example disposition”，未规定最小字段、文件位置、谁来发起、谁来批准、与 LifeformDesignSession 状态机如何衔接。
- 影响：作为 release gate 的 must-have governance 项目验收太软；可能出现“随便贴一份 markdown 即视为通过”，无法支撑 0.1 的核心产品假设“人类批准是默认 gate”。
- 建议修改：把 XREQ-1 的最低要求收紧为可验收清单：（a）approval/disposition 文件的最小字段（asset id、proposed change、proposer、approver、status、timestamp、related session id）；（b）至少一条覆盖 canonical asset 写入路径的端到端示例，以及 LifeformDesignSession 状态从 `awaiting_approval` 转 `approved`/`rejected`/`deferred` 的文件级证据。

## Non-Blocking Findings

### NB-1
- 文件：`docs/releases/0.1/scope/prd-delta.md`（Resolved 第 29 行）；`docs/releases/0.1/scope/open-questions.md`（Resolved 第 32 行）
- 问题：两处都把“Forge 遇到本地 Workspace 冲突时生成 Conflict Report”记为已 resolved，但 requirements.md 没有任何 must-have 或 should 显式要求 Forge 输出 Conflict Report。
- 影响：一项已决策的产品行为没有被 ID 化追踪，未来回写 PRD 时容易遗漏。
- 建议修改：在 F0.1-XREQ-1 或新增 `F0.1-XREQ-5`（Workspace Constraint Conflict Report）显式要求 Conflict Report 的最小输出，或者在 XREQ-1 的最低要求中并入“与本地 Workspace 约束冲突时必须生成 Conflict Report，不得静默覆盖”。

### NB-2
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-SHOULD-3、F0.1-SHOULD-4
- 问题：runtime-adapters.md 已包含 OpenClaw Adapter Output 段与 Runtime Result Ingestion 段，这两条 should 实质上已经写完了对应的“说明文档”。
- 影响：should-have 列表显得空转，无法看出当前是否已达成。
- 建议修改：在 evidence-index.md 中把 SHOULD-3、SHOULD-4 的证据指向 runtime-adapters.md 对应章节并标注 Complete / Partial；或在 SHOULD 描述中明确缺失的最后一步（例如 SHOULD-4 缺少 RunRecord 字段示例）。

### NB-3
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-REQ-3（第 100-109 行）
- 问题：要求 `workflow_spec` “使用 actor / node / gate / result contract 表达”，但 0.1 不允许顶层 `delegation_policy` / `communication_policy`。这条是“反向规约”，依赖 reviewer 知道历史背景。
- 影响：未来加入项目的开发者不查 reviews/ 历史会困惑。
- 建议修改：在 F0.1-REQ-3 加一句脚注或交叉引用，指向 `docs/concepts/workflow-spec.md` 中说明为何取消顶层 policy 字段；或在 acceptance 中把这条作为可被自动 schema check 的硬约束。

### NB-4
- 文件：`docs/releases/0.1/acceptance/checklist.md` 第 16-28 行
- 问题：多条 Verification method 仅写“文件审阅”，没有指定审阅角色或最小通过条件。
- 影响：审阅主观性高，release gate 难以复制。
- 建议修改：补充“审阅人 = release captain（或指定 reviewer）” + “最小通过条件”（例如：F0.1-REQ-1 要求 brief/tasks/acceptance 三件套各自至少覆盖职责/输入/输出/边界/非目标五项），并把通过判据放在 acceptance.md 或 checklist 列里。

### NB-5
- 文件：`docs/releases/0.1/acceptance/evidence-index.md`
- 问题：当前 evidence index 是平铺表，没有日期/版本/状态变化追踪。当某项从 Pending → Partial → Complete 时，无法看出何时变化、由哪个 review/disposition 触发。
- 影响：作为 release gate 证据，可追溯性弱。
- 建议修改：每行多一列“最近更新”或在文末追加 `## Evidence Change Log`，按日期 append 记录证据状态迁移。

### NB-6
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-REQ-4（第 111-120 行）
- 问题：要求“多 Workspace attachment 的设计方向清楚，即使 0.1 只实现 Forge 本仓库样例”，但没有指明这条“清楚”的载体（哪个文件 / 哪一节）。
- 影响：会被默认顺延到下一个 review，增加返工。
- 建议修改：把“设计方向描述写在 `docs/concepts/context-pack.md` 或 `docs/architecture/runtime-adapters.md` 的 Workspace Attachment 段”作为可验收输出。

### NB-7
- 文件：`docs/releases/0.1/scope/requirements.md` F0.1-XREQ-3（第 190-199 行）
- 问题：要求“`.forge/manifest.json` 或等价 manifest 记录 source mapping、hash、runtime target 和生成时间”，但没有给最小字段示例或 schema 锚点。
- 影响：实施期会反复争论字段。
- 建议修改：把最小 manifest 字段固化为列表（例：`source.lifeform_id`、`source.version`、`source.checksum`、`runtime.target`、`generated_at`、`generator.version`），并在 0.1 acceptance evidence 中要求至少一份 sample manifest。

### NB-8
- 文件：`docs/releases/0.1/brief.md` 第 31-40 行（Milestones）
- 问题：Milestones 与 requirements.md 的 ID 没有显式映射；下个版本若要把 milestone 复用为 release gate 项，需要再次手动连接。
- 影响：可读性轻度受损。
- 建议修改：每条 Milestone 后括注覆盖的 `F0.1-REQ-*` / `F0.1-XREQ-*`。

## Requirement ID Review

- `F0.1-REQ-1` Factory Architect Bootstrap：保留。粒度合适，是 0.1 闭环必经入口。建议在 acceptance 中把“职责/输入/输出/边界/非目标五项必须明确”做成显式 checklist 项。
- `F0.1-REQ-2` LifeformDesignSession Record：保留，但与 Open Question 2 强耦合。实施前必须给出最小可接受文件格式，否则 acceptance 不具备可验证性。
- `F0.1-REQ-3` Research-Dev Canonical Assets：保留。建议在文末加一条“与 `docs/concepts/workflow-spec.md` 一致性的引用”，使反向约束可复查。
- `F0.1-REQ-4` Workspace Attachment And ContextPack：保留，但应说明“多 Workspace attachment 设计方向”落点（见 NB-6）。
- `F0.1-REQ-5` Schema And Semantic Validation：保留，可加“最低 schema 集合 = lifeform / workflow / skill / context-pack 四个 JSON Schema 全部可加载，且至少 N 条 semantic 检查（actor reference、start/end node、ws/lifeform link）跑通”。
- `F0.1-REQ-6` Local Forge Control-Plane Entry：保留但需改写 acceptance（见 BR-3）。强烈建议拆为：6a “0.1 必须存在可对 canonical YAML 跑 schema + semantic 检查的入口”；6b “Forge CLI/library 在文档中明确为 control-plane，不是 Runtime”。这样能让 6a 真实通过，6b 早已通过。
- `F0.1-REQ-7` Hermes Adapter Compile Output：保留，但与 Open Question 3 耦合。建议在 acceptance 中允许“最小 compile output = profile.yaml + system_prompt.md + skills/index + memory_seed.md + runtime_notes.md 文件存在 + 顶部含 generated marker + manifest 记录”作为最低门槛，明确不强求语义完整。
- `F0.1-REQ-8` Documentation Lifecycle And Release Package：保留，已 `[x]`。无需变更。
- `F0.1-XREQ-1` Human Approval Gate：保留并收紧（见 BR-5）。这是 0.1 核心治理项，不能停留在抽象。
- `F0.1-XREQ-2` Runtime And Executor Boundary：保留，已 `[x]`。无需变更。
- `F0.1-XREQ-3` Generated Projection Provenance And Drift Detection：保留并固化最小 manifest 字段（见 NB-7）。
- `F0.1-XREQ-4` Progress And Evidence Discipline：保留，已 `[x]`。无需变更。

无需新增 ID（除 NB-1 提议的 Conflict Report 视讨论结果决定是否单立）。无需删除或合并已有 ID。

## Acceptance And Evidence Review

足够好的项：

- F0.1-REQ-8、F0.1-XREQ-2、F0.1-XREQ-4 已经 `[x]`，证据指向具体文件，可复查。
- F0.1-REQ-3、F0.1-REQ-5、F0.1-REQ-7 的验收已分别要求“文件审阅 + validation / compile output”，方向正确。

不足或不可验证的项：

- F0.1-REQ-1：仅“文件审阅”，无最小通过条件（NB-4）。
- F0.1-REQ-2：依赖未决文件格式（BR-4）。
- F0.1-REQ-6：当前证据 `validate_scaffold.py` 与 acceptance 措辞不匹配（BR-3）。
- F0.1-XREQ-1：未规定 disposition 文件最小字段与端到端示例（BR-5）。
- F0.1-XREQ-3：未规定 manifest 字段与 sample（NB-7）。

应新增的证据：

- 一份 `LifeformDesignSession` 范例文件（一旦格式 resolved，作为 F0.1-REQ-2 evidence）。
- 至少一条 approval / disposition 范例（覆盖 canonical asset 写入路径，作为 F0.1-XREQ-1 evidence）。
- 一份 Hermes Adapter sample manifest 与 generated marker 示例（作为 F0.1-XREQ-3 evidence）。
- `lifeforms/research-dev/lifeform.yaml` 跑 schema + semantic validation 的命令输出（作为 F0.1-REQ-3、F0.1-REQ-5 evidence）。
- 一份 Conflict Report 模板或最小示例（如采纳 NB-1）。

## Scope Recommendation

Keep in 0.1：

- 全部 F0.1-REQ-1..8 与 F0.1-XREQ-1..4，理由：缺任何一项都会破坏 Intent → Approval → Hermes compile 闭环或长期资产治理。

Move to Should / Carryover：

- 暂无 must-have 需要降级。但建议把 F0.1-REQ-7 中“尽量生成 Hermes-first Runtime Projection”的“尽量”落实为“最小 5 文件 + manifest 必须生成；语义完整性可以延后”，避免无形扩张。

Add to 0.1：

- 把 NB-1 的 Conflict Report 显式纳入 XREQ-1 的最低要求（不必新增 ID，加最低条目即可）。
- 在 0.1 实施前，把 5 条 Open Question 的最小可接受答案合并到对应 requirement 中（参见 BR-4）。

Explicitly keep out of 0.1：

- F0.1-WONT-1..8 列举合理，无需调整。建议在 WONT-7（“无审批长期资产固化”）旁加一行交叉引用 XREQ-1，以强化语义对齐。

## Final Recommendation

按优先级，进入下一阶段前的最小修改清单：

1. **修复跨文档不一致**（BR-1、BR-2）：更新 `docs/architecture/repo-layout.md`，加入 `tracks/00-factory-architect-bootstrap/` 与 `examples/projections/<runtime>/<lifeform>/`。
2. **关闭 5 条阻塞性 Open Question**（BR-4）：为 F0.1-REQ-2、REQ-3、REQ-5、REQ-7 与 forge CLI 命名给出 0.1 的最小可接受答案，并合并到 requirements.md 对应段。
3. **收紧 F0.1-REQ-6 acceptance**（BR-3）：拆分为“canonical asset validation 入口”与“Forge 是 control-plane 文档化”两条 verifiable 条件，调整 checklist 证据。
4. **收紧 F0.1-XREQ-1 治理 acceptance**（BR-5）：固化 disposition 最小字段、approval 路径示例、与 LifeformDesignSession 状态衔接。
5. **固化 F0.1-XREQ-3 manifest 最小字段并补 sample 路径**（NB-7）。
6. **补强 acceptance 验证方法**（NB-4）：为每条“文件审阅”指定审阅人与最小通过条件。
7. **补遗（次要）**：处理 NB-1 Conflict Report、NB-2 SHOULD-3/4 证据回链、NB-3 反向规约脚注、NB-5 evidence 变更日志、NB-6 多 Workspace 设计方向落点、NB-8 Milestone-ID 映射。

完成 1-5 后，0.1 baseline 即具备进入设计与实现阶段的最小条件；6-7 可在实施过程中并行修补。

---

注：本次任务为只评审，未修改任何文件，因此根据 `AGENTS.md` 和 `CLAUDE.md` 的 Progress Update Rules，未触发 `progress.md` / `progress-history.md` 的同步更新条件。
