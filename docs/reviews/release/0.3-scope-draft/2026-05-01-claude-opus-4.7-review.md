我以独立 read-only reviewer 身份完成了对 `docs/releases/0.3/` scope draft 的评审。已交叉对照 PRD、`docs/concepts/lifeform-design-session.md`、`docs/architecture/runtime-adapters.md`、0.2 options.md / carryover.md 与当前 `progress.md`。本次评审未修改任何仓库文件。

# Findings

## Blocking

### B-1 brief.md 关于 "Factory Architect 在 Hermes Runtime Instance 中运行" 的表述与 F0.3-XREQ-4 / F0.3-WONT-3 冲突

- **File**：`docs/releases/0.3/brief.md` `## Recommended Primary Slice` 段落（第 11 行）
- **Finding**：原文 "0.3 应证明：Forge 可以在 Hermes Runtime Instance 中承载 Factory Architect 式持续访谈" 字面读起来要求 0.3 必须真的在 Hermes 中运行 Factory Architect 才能算"证明"。这与 `F0.3-WONT-3 Production Hermes Runtime Bridge` 与 `F0.3-XREQ-4` 中"无网络、无 Runtime credentials、无 production logs 即可通过 release validation"的要求直接冲突，也与 `non-goals.md` "不要求真实 Hermes Runtime bridge 成为 release gate" 不一致。这是 implementation 时极可能引发 scope creep 的根源句，必须在 baseline 稳定前消除歧义。
- **Recommendation**：将 brief.md 表述改为"0.3 应定义 Hermes-backed Factory Architect 持续访谈协议，并通过 deterministic local validation、handoff 与可选 smoke check 来证明"，让 brief 与 F0.3-REQ-2 的"定义协议"语义、F0.3-REQ-4 的 handoff 语义保持一致；明确禁止把"实际启动 Hermes 实例运行 Factory Architect"作为 release gate。

### B-2 0.3 中 Factory Architect 自身的运行边界与 Lifeform 身份未澄清

- **File**：`docs/releases/0.3/scope/requirements.md` `F0.3-REQ-2`、`F0.3-REQ-4`；`docs/releases/0.3/tracks/02-hermes-runtime-instance/*`
- **Finding**：`F0.3-REQ-2` 把 Factory Architect 描述为 "Hermes-backed"，但全文没有说清 0.3 中 Factory Architect 自身是否需要：(a) 自己的 Hermes projection / Runtime Instance handoff；(b) 自己的 LifeformSpec；还是 (c) 仅作为系统角色，由设计者在 0.3 sample Lifeform 之外另行处理。Track 02 acceptance "Handoff records projection path, profile, memory seed, skills, toolsets..." 没有说清这个 handoff 是为新 sample Lifeform，还是为 Factory Architect。PRD 5.1 当前态度是 "Factory Architect 在 v0.1 中不要求产品化为独立生命体"，但 0.3 brief 又要求它跑在 Hermes 中。这会直接影响 Track 01 / Track 02 / Track 03 的工作量与产出。
- **Recommendation**：在 requirements 与 Track 02 中明确：0.3 的 Hermes Runtime Instance handoff 仅针对"被 human 批准的新 sample Lifeform"，Factory Architect 仍是 Forge 控制平面侧的角色，不要求在 0.3 中产品化为独立 Lifeform 或独立 projection。如果未来需要 Factory Architect 自己的 projection，作为 carryover 列出。同时把这一决定回写 `prd-delta.md`。

## Important

### I-1 schema 升级后 0.1 已有 design session 例子的兼容/迁移策略缺失

- **File**：`docs/releases/0.3/scope/requirements.md` `F0.3-REQ-1`；`docs/releases/0.3/scope/open-questions.md`；`docs/releases/0.3/handoff/canonical-doc-updates.md`
- **Finding**：F0.3-REQ-1 要求"升级 `LifeformDesignSession` 的概念和 schema"，但全套 scope draft 没有讨论 `examples/design-sessions/research-dev-bootstrap/session.yaml`（0.1 baseline 例子）在新 schema 下的迁移策略；也没有讨论是否引入 `schema_version` 字段、是否要求向后兼容、是否在 validator 中允许多版本。这是会触发回归与"无声破坏 0.1 evidence"的高风险点。
- **Recommendation**：把它列为 blocking open question 并给出方向，例如：(i) 在新 schema 引入 `schema_version`；(ii) 为 0.1 例子提供 migration（或保持其作为 archival evidence）；(iii) validator 兼容旧/新 shape，但 release gate 默认验证新 shape。Track 01 tasks 应显式包含一项"决定并实现 schema 兼容/迁移路径"。

### I-2 F0.3-SHOULD-1..3 在 checklist 与 evidence-index 中完全缺失

- **File**：`docs/releases/0.3/acceptance/checklist.md`；`docs/releases/0.3/acceptance/evidence-index.md`
- **Finding**：requirements.md 定义了 `F0.3-SHOULD-1`（Hermes Session Export Notes）、`F0.3-SHOULD-2`（Design Session Resume Prompt）、`F0.3-SHOULD-3`（Runtime Result Loop For Design Session），但 checklist.md 与 evidence-index.md 都没有跟踪这些 ID。0.1 / 0.2 的标准做法是 should-have 也在 checklist 中以可选条目出现，便于 release 时 explicit defer。
- **Recommendation**：在 checklist.md 增加 `## Should-Have Requirements` 段落，把 SHOULD-1..3 列为可选条目；evidence-index.md 增加对应行（即使是 "Optional, not tracked for release gate"），保持 evidence 链路一致。

### I-3 open-questions.md 中 Q2/Q3/Q4 给了"建议"但未正式落入 baseline disposition

- **File**：`docs/releases/0.3/scope/open-questions.md` `## Blocking Before Stable Requirements Baseline`
- **Finding**：四条 blocking 问题中，Q1 显式延后到 implementation；Q2/Q3/Q4 都给了"建议"但没有形成 disposition。文档自身规定 "blocking questions 必须在 0.3 requirements review / disposition 前关闭或显式转为 non-blocking"，但 review 启动时这些仍是开放状态，会导致 baseline 在 review/disposition 后仍然不稳定。
- **Recommendation**：在 disposition 中显式选择：Q2 取"profile/projection/handoff deterministic + smoke check optional"；Q3 取"结构化 turn_log + 可选 transcript.md"；Q4 取明确的命令命名（如 `validate-design-session`、`validate-runtime-instance`），并把它们写回 `F0.3-REQ-1 / F0.3-REQ-4 / F0.3-XREQ-4` 的最低要求中。如果不打算决定，则显式标注为 non-blocking。

### I-4 F0.3-REQ-5 与 F0.3-XREQ-4 缺乏专门 track owner

- **File**：`docs/releases/0.3/tracks/00-scope-confirmation/`、`docs/releases/0.3/tracks/01-conversational-design-session/`、`docs/releases/0.3/tracks/02-hermes-runtime-instance/`、`docs/releases/0.3/tracks/03-draft-asset-approval/`
- **Finding**：F0.3-REQ-5（Validation, Evidence And Review Lifecycle）与 F0.3-XREQ-4（Deterministic Local Validation）被分散到 Track 00 / 01 / 03，没有显式 owner。0.1 / 0.2 通常对应"validation track"或在 Track 任务中显式列出 `python3 -m forge validate-*` 命令的产出与 captured run 路径。这个分散容易造成实施时遗漏 captured validation run / review artifacts。
- **Recommendation**：在 Track 01 与 Track 02 的 tasks.md 中显式列出 "Add `python3 -m forge validate-design-session ...` (or equivalent) and capture run to `examples/validation-runs/2026-..-...txt`"；并新增 Track 04 或在 Track 00 acceptance 末尾明确"validation chain captured + review/disposition 路径"作为 release gate。

### I-5 Draft asset 在 approval 前的存放路径未在 baseline 内决定，但已被 Track 03 任务隐含约束

- **File**：`docs/releases/0.3/scope/open-questions.md` non-blocking #3；`docs/releases/0.3/tracks/03-draft-asset-approval/tasks.md`
- **Finding**：open-questions 把 "draft assets 是否保存在 `examples/`、还是直接创建 canonical 路径并标记 proposed" 列为非阻塞；但 Track 03 tasks 已经写"Create draft LifeformSpec, WorkspaceAttachment and ContextPack"且 Track 03 acceptance 又要求 "python3 -m forge validate <lifeform-id> --workspace <workspace-id> passes for the sample Lifeform"——后者需要文件落到 canonical 路径才能 validate。这之间存在隐含矛盾：如果 draft 还在 examples/ 路径，0.1 validator 默认不会找到；如果直接落到 canonical 路径，又会污染未批准的 canonical source。
- **Recommendation**：在 baseline 中明确策略，例如"draft 落在 canonical 路径但 LifeformSpec 标 `release_status: draft / awaiting_approval`，仅在 approval 后清除该字段"，或"draft 落在 examples/ 且 validate 时通过 `--workspace` / `--source` 显式指向 examples/"。否则 Track 03 任务 + acceptance 之间会在执行时再次产生争议。

## Minor

### M-1 Tracks 01–03 正文使用英文，与 AGENTS.md "正文描述使用中文" 规则不一致

- **File**：`docs/releases/0.3/tracks/01-conversational-design-session/{brief,notes,acceptance,tasks}.md`、`tracks/02-hermes-runtime-instance/*`、`tracks/03-draft-asset-approval/*`
- **Finding**：releases/0.3/ 顶层和 scope/* 都使用中文叙述；但 tracks/01–03 几乎全英文。AGENTS.md 明确"正文描述使用中文；文件名、标题、命令、Schema 字段和专业术语可以使用 English"。Track 00 是部分中文，01–03 几乎纯英文。
- **Recommendation**：把 tracks/01–03 brief / notes 等正文段落改为中文，保留 schema 字段、命令、概念名英文。这条不阻塞 release，但会被 0.1/0.2 的 doc style 审查者作为 minor 反复提及。

### M-2 `evidence-index.md` 当前 scope evidence 列表未含 tracks/ 与 acceptance/ 文件

- **File**：`docs/releases/0.3/acceptance/evidence-index.md` `## Current Scope Evidence Files`
- **Finding**：仅列举 README、brief、scope/*；没有列入 `tracks/*`、`acceptance/checklist.md`、`handoff/*`，与 0.1 / 0.2 evidence-index 风格略有差异，会让外部 reviewer 不能从 evidence-index 一站式找到全部 scope evidence。
- **Recommendation**：扩展该段，或单独增加一段 "Track / Handoff Evidence" 列出 tracks/、handoff/、acceptance/ 路径。

### M-3 F0.3-REQ-3 未提及 `WorkflowSpec` 与 `SkillSpec` 的处理

- **File**：`docs/releases/0.3/scope/requirements.md` `F0.3-REQ-3`
- **Finding**：F0.3-REQ-3 仅要求生成 `lifeforms/<lifeform>/lifeform.yaml`、Workspace attachment 与 ContextPack；没有交代 `workflow_spec`（PRD 6.3 内嵌于 lifeform.yaml 是允许的）以及是否新增 `SkillSpec`。reviewer 容易误解为 0.3 不需要 workflow / skill。
- **Recommendation**：补一句 "workflow_spec 内嵌在 lifeform.yaml；新增 SkillSpec 非 must-have，sample Lifeform 可引用现有 canonical Skills"。

### M-4 Track 02 acceptance 未显式禁止 Forge 启动 Hermes 进程

- **File**：`docs/releases/0.3/tracks/02-hermes-runtime-instance/acceptance.md`
- **Finding**：Track 02 brief 提到 "without turning Forge into a Hermes process manager"，但 acceptance 列表里没有 "Forge does not start, exec or supervise Hermes processes during release validation" 这条。容易在 implementation 时被解释为"可以以代码方式启动 Hermes"。
- **Recommendation**：在 Track 02 acceptance 增加一条 "Forge 不直接启动、连接或监控 Hermes 进程；release validation 不依赖任何运行中的 Hermes runtime"。

### M-5 Validation 命令命名 / 入口未与现有 `python3 -m forge` 体系对齐

- **File**：`docs/releases/0.3/scope/requirements.md` `F0.3-XREQ-4`；`docs/releases/0.3/tracks/01/tasks.md`、`tracks/02/tasks.md`
- **Finding**：F0.3-XREQ-4 仅说 "新增 0.3 design-session / Hermes-instance validation command 或 script"。0.1/0.2 已建立 `python3 -m forge validate <lifeform>`、`validate-projection hermes`、`validate-result <path>` 体系，0.3 应该延续这一命名风格。
- **Recommendation**：建议命名为 `python3 -m forge validate-design-session <path>` 与 `python3 -m forge validate-runtime-instance hermes <path>`（或类似形式），并在 baseline 中显式记录。

### M-6 `progress.md` 已声明 0.3 进入 scope-draft，但 review/disposition 链路尚未在进度文件落点

- **File**：`progress.md`、`progress-history.md`
- **Finding**：`progress.md` 第 50–67 行已记录 0.3 scope-draft；本次 review 完成后需要把 review report 与 disposition 同步进 `## 最新验证 / 评审` 与 `progress-history.md`。这是流程提醒，不是 scope 内容缺陷。
- **Recommendation**：本 review 报告与后续 disposition 文件落地后，按 CLAUDE.md / AGENTS.md 规则更新两份 progress 文件。

# Verdict

`READY_WITH_CHANGES`

理由：0.3 的产品方向（conversation-first、Hermes-only Runtime Instance handoff、approval gate 保留、不一键生成）与 human direction 完全一致，结构与 0.1/0.2 evidence discipline 同构，没有把 OpenClaw、Web/TUI、production Hermes bridge、event sourcing 错误纳入 must-have。但在 baseline 稳定前需处理 B-1、B-2 两条 blocking 表述/边界歧义，连带处理 I-1（schema 兼容）、I-2（should-have 跟踪）、I-3（open question disposition）、I-4（validation owner）、I-5（draft 路径）。Minor 项可在 disposition 一并清理。完成上述修订后，0.3 requirements baseline 即可固化进入 implementation 阶段。
