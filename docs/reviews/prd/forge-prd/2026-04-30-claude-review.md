# Forge PRD 评审报告

## 总体结论

- **方向正确，定位清晰**：Factory / Runtime / Executor 三层分工已贯穿全文，identity+mission 合并 charter、删除 delegation_policy / communication_policy 等关键决策已落地。
- **PRD 体量偏大、半 PRD 半设计文档**：v0.2 已经有大量 YAML schema 示例（约 250 行 YAML），第 6 节实际上是 spec 设计文档而非 PRD 章节，需要往 `docs/concepts/` 拆分。
- **概念表（5.2）与详细章节（6.x）有重叠和不对称**：Charter 被单独成节，task_contract / tool_policy / skill_policy 等未单独展开，层次不一致。
- **MVP 范围与 Open Questions 部分自相矛盾**：Must Have 已写明 "一个目标 Runtime 的基础 Compile 命令"，Open Question 又问 "第一个 Adapter 应该是 Hermes 还是 OpenClaw"。
- **service_workflow 示例与 use case 已对齐**，但客服示例仍被放进 Could Have，与 4.2 中作为主要 use case 的地位不符。
- **整体可作为 v0.1 基线，但建议先做一轮"瘦身 + 决策"修订**再正式冻结。

## 主要问题

### P0 — 章节边界不清，PRD 与 spec 设计混在一起
- **问题**：第 6 节 "Canonical Specifications" 把 LifeformSpec 字段表、Charter 示例、WorkflowSpec 节点结构、两个完整 workflow YAML 示例、Task Contract、SkillSpec、ContextPack、WorkspaceDocumentationProfile 全塞在一起，约占 PRD 一半篇幅。这是 spec 设计文档的内容，不是 PRD 该承载的。
- **影响**：读者难以快速回答"Forge 是什么 / 解决什么问题 / v0.1 要交付什么"；PRD 改动一处会牵动多处；后续概念演进时 PRD 与 concept docs 容易 drift。
- **建议修改**：第 6 节只保留"我们有这些 canonical 资产、各自解决什么产品问题、关键字段一览（不超过 5 个一句话说明）、产品级要求"，把 YAML 示例、字段详尽语义、规则放置规则全部移出。
- **涉及章节**：6.1–6.6。

### P0 — Open Questions 与 MVP / 正文有冲突或已过时
- **问题**：
  - Q2（第一个 Adapter 是 Hermes 还是 OpenClaw）已经在 7.2 和 10.1 默认 Hermes，应升级为决策。
  - Q6（Task Contract Enforcement 多严格）已被 8.3 "尽可能生成可检查记录"部分回答。
  - Q4（v0.1 最小 Schema 边界）和 10.1 Must Have 直接相关，应在 MVP 章节解决而非作为开放问题。
- **影响**：让读者怀疑 PRD 自身一致性，也让评审者不清楚哪些已经决定。
- **建议修改**：把已决策的问题移到正文（或 Decisions 子节），剩下真正未决的 4–6 条聚焦于"v0.1 形态、Workspace 存储位置、Memory scope、冲突处理"。
- **涉及章节**：13；与 7.2 / 8.3 / 10.1 交叉。

### P1 — Section 5.2 概念表与 Section 6 各节重复定义，语义不完全对齐
- **问题**：5.2 概念表以一句话定义 LifeformSpec / WorkflowSpec / SkillSpec 等；6.1–6.6 又重新展开。两处定义偶有重要遗漏（如 5.2 没提到 Charter，6.1–6.2 没强调 LifeformDesignSession 的可恢复性）。
- **影响**：两套定义偏移会让 v0.2 之后的 concept docs 难以选择 canonical 描述源。
- **建议修改**：5.2 改为"导览表"，每条 1 行只点出名词与一行宗旨，详细定义全部下沉到 6.x 或 concept docs；同时统一术语缩写（例如 RunRecord vs CaseRecord 的关系应在一处说清）。
- **涉及章节**：5.2、6.1、6.3、7.5。

### P1 — Charter 与其他 LifeformSpec 顶层字段层次不对称
- **问题**：6.1 用表格列出 11 个顶层字段；6.2 单独把 `charter` 展开成完整子节并给 YAML 示例；其他字段（task_contract_policy、tool_policy、skill_policy、context_policy、learning_policy、evolution_policy、runtime_targets、evaluation）没有同等展开，task_contract 反而以"任务实例"的视角出现在 6.4。
- **影响**：读者会以为 Charter 是 LifeformSpec 的"主角"，其他 policy 是次要附属物，弱化了 LifeformSpec 是一个 policy 总成的产品意图。
- **建议修改**：把 6.2–6.4 拍平为同一类目录："Charter / Policies / Workflow / Task Contract / Skill / Context"。每条只保留产品视角的 1–3 段说明，detail 移到 concept docs。
- **涉及章节**：6.1、6.2、6.4。

### P1 — Workflow 示例占用过多正文空间
- **问题**：6.3 task_workflow 示例约 80 行 YAML，service_workflow 示例约 90 行 YAML，加起来超过 PRD 总篇幅 1/6。这些示例本质是 schema 的可读性证据，不是产品需求。
- **影响**：稀释了 PRD 的产品判断力；后续微调示例时会反复提交 PRD diff。
- **建议修改**：PRD 内只保留 5–10 行的最小骨架，把完整示例移到 `docs/concepts/workflow-spec.md`。
- **涉及章节**：6.3。

### P2 — Task Contract 章节字段无说明
- **问题**：6.4 给出研发任务和创作任务两段 YAML 但所有字段值都为空且没有解释每个字段含义、必填与否、与 Charter / WorkflowSpec 的关系。
- **影响**：读者无法判断 Task Contract 是模板、是 schema 还是某种 instance，评审无法落地。
- **建议修改**：删除空 YAML，改为产品级描述（Task Contract 是"单次任务前的人机约定"，由谁生成、何时生成、何时审批、放到哪里）；详细字段表移到 concept docs。
- **涉及章节**：6.4。

### P2 — "ContextPack 可以生成 AGENTS.md / CLAUDE.md / docs / project rules" 表述容易引起所有权混淆
- **问题**：6.6 让人误以为 Forge 拥有 AGENTS.md / CLAUDE.md，但这些文件实际上是 Runtime / Executor 的本地视图。同节也提到 Workspace 是 Lifeform 之外的本地上下文容器。
- **影响**：与 7.4 "为该 Executor 编译专属上下文。它们是生成视图，不是 canonical 事实源" 风格不一致；用户会怀疑 Forge 是否在偷偷修改项目内文件。
- **建议修改**：明确"ContextPack 是 canonical 输入，生成的 AGENTS.md / CLAUDE.md 是 projection"。在 8.6 已经隐含此意，但应在概念层显式落地。
- **涉及章节**：6.6、7.4、8.6。

### P2 — RunRecord / CaseRecord 关系不统一
- **问题**：5.2 概念表把它俩并列定义；6.3 service_workflow 示例只用 CaseRecord；7.5 Runtime Result Ingestion 只用 RunRecord；8.3 又出现 "CaseRecord 或 RunRecord"。
- **影响**：读者不清楚二者是 alias、subtype 还是两种独立模型。
- **建议修改**：建议统一为 `RunRecord` 是基类，`CaseRecord` 是 service_workflow 下的特化（或反过来）。在 5.2 给出一行明确关系，并在 6.3、7.5、8.3 保持一致用法。
- **涉及章节**：5.2、6.3、7.5、8.3。

### P2 — service_workflow 客服示例在 Could Have 与正文 use case 矛盾
- **问题**：4.2 把"Operate a Customer Support Lifeform"列为 4 个 primary use case 之一；10.3 又把"service_workflow 客服示例"放到 Could Have。
- **影响**：MVP 优先级看不出来；Should/Could 分级失去意义。
- **建议修改**：要么把客服示例移到 Should Have，要么把 4.2 客服 case 标注为"v1+ targeted"，不要同时双向。
- **涉及章节**：4.2、10.3。

### P3 — Factory Architect 角色定位模糊
- **问题**：5.2 把它定义为 "Forge 的 AI 辅助设计师"，但没说它是 Lifeform、Hermes Profile、还是 CLI 中的子模块。13.Q3 才把它作为开放问题。
- **影响**：读者不确定 Factory Architect 是 Forge 的内置组件还是可替换 Lifeform。
- **建议修改**：在 5 节给一个临时定位（"v0.1 内置组件、未来可演化为 Lifeform"），并在 Q3 中说明决策影响范围。
- **涉及章节**：5.2、13。

### P3 — "Compile" 一词被同时用于 Runtime 与 Executor，可能产生 Executor 升级为 Runtime 的错觉
- **问题**：7.4 "为该 Executor 编译专属上下文" 和 7.2 "编译 Runtime-native 资产" 都用 compile。这种用法本身没错，但和 "Executor 不是一等 Runtime" 的核心边界并列时容易误解。
- **建议修改**：可以保留 compile，但在 7.4 开篇加一句 "Executor 上下文是 Runtime Projection 的附属产物，由 Runtime Adapter 生成，不是独立 Adapter"。
- **涉及章节**：7.2、7.3、7.4。

## 结构调整建议

当前 14 个章节可保留主干，但内部需要瘦身。建议结构如下（章节序号变化标 →）：

1. Overview（保留）
2. Problem（保留）
3. Goals and Non-Goals（保留）
4. Target Users and Use Cases（保留，但把客服 case 与 MVP 范围对齐）
5. Product Model（保留 Factory Flow + 简化的概念导览表）
6. **Canonical Assets Overview**（重写：每个 canonical 资产 1 段，删除所有完整 YAML 示例，只保留最小骨架）
7. Runtime and Executor Strategy（保留，但缩减 7.2 / 7.4 的目录树示例）
8. Product Requirements（保留，但删除与 6 重复的"必须支持 task / service workflow"等表述，改为引用 6）
9. Non-Functional Requirements（保留）
10. MVP Scope（重写优先级，让 service_workflow 示例进 Should Have）
11. → 删除或下沉为附录："Proposed Project Structure" 是实现细节，建议移到 `docs/architecture/repo-layout.md`
12. Success Metrics（保留，可量化项加上"如何度量"）
13. Open Questions（精简到 4–6 条真未决项）
14. → 与 Section 1 合并为"Positioning"开头段落，删除独立章节

调整后总章节数 11 左右，PRD 体量预计可缩减 30%–40%。

## 冗余与可迁移内容

**移到 `docs/concepts/lifeform-spec.md`**
- 6.1 LifeformSpec 字段详尽表（保留 PRD 内的 1 行简表）
- 6.2 Charter YAML 示例和字段语义
- 关于"identity / mission 合并 charter，delegation/communication 不作为顶层"的设计理由

**移到 `docs/concepts/workflow-spec.md`**
- 6.3 task_workflow 完整 YAML 示例
- 6.3 service_workflow 完整 YAML 示例
- 节点最小结构 YAML
- 节点放置规则的详细列表（PRD 内只保留一句"流程拓扑放节点、共享治理放 policy、执行方法放 Skill"）

**移到 `docs/concepts/skill-spec.md`**
- 6.5 Skill 编译目标列表（Forge SkillSpec → Hermes / OpenClaw / Claude Code / Codex）
- Skill 治理原则列表（在 PRD 内只保留 1 段总结，重点引用 8.5）

**移到 `docs/concepts/context-pack.md`**
- 6.6 WorkspaceDocumentationProfile YAML
- "文档边界" 条目细节（progress.md / progress-history.md / CHANGELOG.md / docs/prd 的语义）
- ContextPack 多 Workspace 附着的 ASCII 图

**移到 `docs/architecture/runtime-adapters.md`**
- 7.2 Hermes / OpenClaw Adapter 输出目录树
- 7.3 runtime_bindings YAML 完整示例
- 7.4 Executor Context Compilation 的目录列表
- 7.5 RunRecord 字段清单

**保留在 PRD 内**
- 各资产的产品意图、解决问题、谁拥有、谁审批、变更如何治理
- v0.1 验收点和指标

## 术语一致性检查

**应作为 canonical 的术语（保留并统一使用）**
- `Lifeform`、`LifeformSpec`、`LifeformDesignSession`、`Factory Architect`
- `WorkflowSpec`、`task_workflow`、`service_workflow`、`standby_node`
- `Charter`、`Task Contract`
- `SkillSpec`、`SkillProposal`
- `ContextPack`、`Workspace`、`WorkspaceDocumentationProfile`
- `Runtime Adapter`、`Runtime Projection`、`Lifeform Runtime Instance`
- `Executor`、`Executor Context`
- `RunRecord`、`CaseRecord`（需明确二者关系）
- `Memory Update`、`Template Evolution Proposal`、`Policy Change`

**应避免或删除的术语**
- "phase"（已经统一使用 "node"，但 5.1 Factory Flow 中"阶段性共识"等仍可保留为通用表达，不是 schema 术语）。
- "Lifeform 自己执行任务"这种省略所有权的口吻（7.1 已警示，但 6.3 节点示例中 actor: codex_executor 的解读注释要继续强调）。
- "Forge 调用 Executor" 这类表达（应统一为 "Runtime 调用 Executor"）。

**容易混淆的术语对**
- `Runtime` vs `Runtime Engine` vs `Runtime Adapter` vs `Runtime Projection` vs `Lifeform Runtime Instance` — 建议在 5.2 或 7.1 给一张关系一表。
- `Skill` vs `SkillSpec` vs `Runtime Skill File` vs `Executor Skill File` — 建议明确"canonical = SkillSpec, projection = file"。
- `ContextPack` vs `Context File` vs `Executor Context` — 同上。
- `RunRecord` vs `CaseRecord` — 见 P2 主要问题。
- `Workspace` vs `Workspace Attachment` — 8.6 出现"Detach Workspace"，建议在概念表里把"附着 / 分离"语义说清。

## MVP 范围评审

**Must Have**
- 当前条目都偏文档与 schema，对 v0.1 是合理的（Forge 是控制平面、文档为先）。
- 但"一个目标 Runtime 的基础 Compile 命令"应改为"Hermes Adapter 的最小可用 compile 命令"，与 Open Question Q2 决策同步。
- 建议追加："Lifeform / Workflow / Skill / ContextPack 的 schema validation CLI"（已有"基础 Validation"，但表述模糊，可以更具体）。

**Should Have**
- "Hermes Compile Target" 与 Must Have 中"一个目标 Runtime 基础 Compile"重叠，建议合并到 Must Have，把 Should Have 留给"Hermes 的完整 compile + memory seed + skills"。
- 建议把 "service_workflow 客服示例" 从 Could Have 提到 Should Have（与 4.2 use case 一致）。
- "Drift Detection 设计" 是设计稿就够了，建议保留。

**Could Have**
- "可恢复 LifeformDesignSession 原型" 在 v0.1 里是核心体验之一（4.2 use case 都依赖访谈），应该至少进 Should Have，不是 Could。
- "Web 或 TUI 界面" 是合理的 Could。
- "Evolution Proposal Generator" 适合 Could。

**Will Not Have**
- "完整多用户 Cloud Service" 合理。
- "无需批准的自动模板修改" 合理。
- "完整 Runtime 实现" 合理。
- "直接 Claude Code 或 Codex Runtime Adapter" 措辞容易让读者误以为 v1 不为它们生成上下文。建议改为："不把 Claude Code / Codex 当作一等 Runtime；不会为它们提供独立 Runtime Adapter，但会作为 Runtime 调用的 Executor 编译上下文"。

**新增建议**
- Must Have 加一条："Forge / Runtime / Executor 边界文档（一图一表）"，避免读者每次回忆 14 章里的散落说明。

## 可执行修改清单

按优先级排列，尽量精确到章节：

**P0**
1. 把 6.1 字段表瘦身为 1 行 1 字段，所有字段详尽语义移到 `docs/concepts/lifeform-spec.md`。
2. 6.3 删除两段完整 workflow YAML，PRD 内只保留 5–10 行最小骨架，详细示例移到 `docs/concepts/workflow-spec.md`。
3. 6.5 / 6.6 内详细 schema、目录列表移到对应 concept docs；PRD 内每个资产保留 2–3 段产品级说明。
4. 13.Open Questions 删除已决策项（Q2、Q6、Q4 中的 schema 边界问题），从 11 条压到 4–6 条真未决项。
5. 10.1 / 10.2 与 13.Q2 同步：明确 v0.1 第一个 Adapter 是 Hermes。

**P1**
6. 6.2 之外，为 task_contract_policy / tool_policy / skill_policy / context_policy / learning_policy / evolution_policy 各加 1 段产品级说明，保持层次对称。
7. 6.4 删除空字段 YAML，改写为"Task Contract 是单次任务前的人机约定，由 contract 节点产出，由人类审批"。
8. 5.2 概念表精简为导览表（每条 1 行），并新增一行说明 RunRecord 与 CaseRecord 的关系。
9. 10.3 客服 service_workflow 示例移到 Should Have；10.2 LifeformDesignSession 原型移到 Should Have。
10. 14 节合并到 1 节末段或 Open Questions 之前的"Positioning"，删除独立章节。

**P2**
11. 6.6 增加一句"AGENTS.md / CLAUDE.md / docs 等是从 ContextPack 投影出的 Runtime/Executor 视图，不是 canonical 事实源"。
12. 7.4 增加一句强调"Executor Context 是 Runtime Adapter 的附属产物，不是独立 Adapter"。
13. 7.1 / 7.2 / 5.2 增加一张"Runtime 系列术语关系表"。
14. 11 节"Proposed Project Structure"移到 `docs/architecture/repo-layout.md` 或保留为附录。
15. 10.4 Will Not Have 中"直接 Claude Code 或 Codex Runtime Adapter"措辞调整，避免和 Executor Context Compilation 矛盾。

**P3**
16. 5.2 / 13.Q3 给 Factory Architect 一个临时定位（v0.1 内置 / 未来可演化为 Lifeform）。
17. 12 节每个指标后追加一句"度量方法"，例如"用户能在 30 分钟内完成访谈并产出 LifeformSpec 草案"。
18. 全文统一 RunRecord / CaseRecord 用法。

## 最终建议

这份 PRD 已经把 Forge / Runtime / Executor 的产品定位、关键 canonical 资产、治理原则讲清楚，**思路对、边界清、决策落地完整**，可以作为 v0.1 产品基线的种子；但如果**直接冻结为 v0.1 基线，篇幅与抽象层次还不够稳定**：第 6 节 spec 设计混入 PRD、Open Questions 与正文不同步、MVP 内部矛盾，会让后续 concept docs 和实现 plan 持续返工。

**最小必要修改**（按上面 P0 / P1 完成）大约 1 个工作日量级：

1. 把 6 / 7 中所有 YAML 示例和字段详尽表迁移到 `docs/concepts/*` 与 `docs/architecture/runtime-adapters.md`，PRD 内只保留产品意图与最小骨架。
2. 同步 Open Questions（删除已决策项）与 MVP 范围（Hermes 优先、客服示例提级、LifeformDesignSession 原型提级）。
3. 在 5.2 加 Runtime 系列术语关系表；在 6 节为各 policy 字段补对称的产品级说明。

完成上述三项修订后，这份 PRD 即可作为 v0.1 基线对外发布，并为后续 concept docs / architecture docs / implementation plan 提供稳定的参考点。
