# Forge 0.3 Requirements

## Requirement Baseline

Forge 0.3 的 draft primary slice 是 `Hermes-backed Conversational Lifeform Design`：让 Forge 通过和人类持续沟通来创建一个新的 AI Lifeform，并把设计会话、draft canonical assets、human approval、Hermes projection / Runtime Instance handoff 和后续 `RunRecord` feedback 连接成可恢复、可验证、可审阅的闭环。

本文件是 0.3 scope 下的 draft 需求源。进入 implementation 前需要 requirements review / disposition；稳定后这些 `F0.3-*` ID 不应被复用表达不同需求。

0.3 不做一键生成生命体。任何 CLI 或 helper 只能做 scaffold、resume、validate、compile 或 handoff，不能替代人类持续沟通和 approval gate。

```text
Human intent
  -> conversational LifeformDesignSession
  -> draft assets
  -> human approval / disposition
  -> canonical validation
  -> Hermes projection
  -> Hermes Runtime Instance handoff
  -> RunRecord evidence for future evolution
```

## ID Scheme

- `F0.3-REQ-*`：0.3 Must Have functional requirements。
- `F0.3-XREQ-*`：跨功能治理、边界、证据和过程要求。
- `F0.3-SHOULD-*`：尽量完成但不阻塞 release 的要求。
- `F0.3-WONT-*`：明确不做的范围。

## Core Hypothesis

如果 Forge 能定义 Hermes-backed Factory Architect 持续访谈协议，记录设计状态、生成可审阅 draft assets、要求 approval，并输出被批准 sample Lifeform 的 Hermes Runtime Instance handoff，那么 Forge 的 Lifeform creation 路径就从文档样例变成可复用工作流。

## Primary User

0.3 的主要用户是正在创建新 AI Lifeform 的人类设计者。该用户不希望输入一条命令后得到黑箱结果，而是希望和 Forge 共同澄清目标、边界、工作流、记忆、Skill、工具权限和运行方式。

## End-to-End Path

### Path 1: Start Or Resume A Conversational Design Session

Forge 创建或恢复 `LifeformDesignSession`，明确 lifeform id、workspace、Hermes runtime assumption、问题队列、已确认决策、开放问题和 draft asset 状态。

覆盖需求：`F0.3-REQ-1`、`F0.3-XREQ-1`。

### Path 2: Conduct Human Dialogue And Record Decisions

Hermes-backed Factory Architect 按问题集持续询问人类，记录 answers、assumptions、decision snapshots、conflicts 和 next questions。会话可暂停、恢复和审阅。

覆盖需求：`F0.3-REQ-2`、`F0.3-XREQ-1`、`F0.3-XREQ-2`。

### Path 3: Draft And Approve Canonical Assets

Forge 从会话中产生 draft `LifeformSpec`、Workspace attachment、ContextPack 和必要的 Hermes runtime bindings。写入长期 canonical source 前必须有 human approval / disposition。

覆盖需求：`F0.3-REQ-3`、`F0.3-XREQ-2`。

### Path 4: Prepare Hermes Runtime Instance Handoff

Forge 编译 Hermes projection，并生成 Hermes Runtime Instance handoff，说明 profile/projection、session surface、toolsets、memory scope、resume rules、result ingestion path 和安全边界。

覆盖需求：`F0.3-REQ-4`、`F0.3-XREQ-3`。

### Path 5: Validate And Preserve Evidence

0.3 release gate 必须本地 deterministic：验证 design session、canonical assets、Hermes projection、Hermes instance handoff，以及 review/disposition/evidence/progress 链路。

覆盖需求：`F0.3-REQ-5`、`F0.3-XREQ-4`。

## Must-Have Requirements

### F0.3-REQ-1 Conversational Design Session Model

Forge 0.3 必须升级 `LifeformDesignSession` 的概念和 schema，使其能表达持续沟通而不是单次设计快照。

最低要求：

- 记录 `conversation_state`：当前阶段、下一步问题、暂停/恢复提示和 human-facing summary。
- 记录 `turn_log` 或等价摘要：每轮沟通的用户意图、Forge 问题、回答、提取的决策和证据引用。
- 记录 `question_backlog`：必问问题、可选问题、已回答、待回答、被推迟的问题。
- 记录 `assumptions`：Forge 暂时采用的假设，且必须能被人类确认、修改或驳回。
- 继续保留 `draft_assets`、`approval_state`、`status_history` 和 `evidence_refs`。
- 引入或明确 `schema_version` / compatibility 策略，避免破坏 0.1 `examples/design-sessions/research-dev-bootstrap/session.yaml` 作为 archival evidence；validator 应能区分 0.1 bootstrap shape 与 0.3 conversational shape。
- 明确 `LifeformDesignSession` 不是 Runtime session；它由 Forge 管理。0.3 只定义 Hermes-backed 访谈协议和 handoff，不要求实际启动 Hermes 来承载 Factory Architect。

### F0.3-REQ-2 Conversational Factory Architect Protocol

Forge 0.3 必须定义 Hermes-backed Factory Architect 如何和人类持续沟通来创建 Lifeform。Factory Architect 在 0.3 仍是 Forge control-plane 侧设计角色，不要求产品化为独立 Lifeform、独立 LifeformSpec 或独立 Hermes projection。

最低要求：

- 问题集必须覆盖 goal、users、workspace、workflow、Hermes runtime instance、tools、skills、memory、context、learning、evaluation、approval 和 boundaries。
- 每轮沟通都应产生可审阅状态：已确认事项、假设、开放问题、风险和建议下一步。
- 允许人类跳过、延后或修改问题；Forge 必须记录原因。
- 当信息不足以生成 draft asset 时，Forge 应继续澄清，而不是编造字段。
- 当 Forge 准备生成或修改 draft asset 时，必须先说明将生成什么、为什么、风险和需要 approval 的内容。

### F0.3-REQ-3 Draft Asset And Approval Flow For A New Lifeform

Forge 0.3 必须用一个 human-approved new Lifeform sample 证明持续沟通可以落到 canonical assets。

最低要求：

- 由 human 在 implementation 初期确认第一个 sample Lifeform 的 id、目标和 workspace；不要在 scope draft 中替人类决定具体生命体。
- 保存 design session example：`examples/design-sessions/<lifeform>-bootstrap/session.yaml` 或等价路径。
- 生成 draft `lifeforms/<lifeform>/lifeform.yaml`、Workspace attachment 和 ContextPack；`workflow_spec` 内嵌在 `lifeform.yaml`，新增独立 `SkillSpec` 不是 0.3 must-have，sample Lifeform 可引用现有 canonical Skills。
- Draft asset 路径策略需在 implementation 前明确：推荐先在 canonical path 创建 proposed/draft 状态文件，只有 approval / disposition 后才视为 applied；validator 必须能检查 approval evidence，防止未批准 draft 被误当作发布资产。
- 保存 approval / disposition record，说明哪些 draft assets 被批准、延后或拒绝。
- Canonical application 必须可验证、可回滚、可通过 git diff 审阅。
- 不允许 Runtime output、Executor output 或 helper CLI 无审批写入长期 assets。

### F0.3-REQ-4 Hermes Runtime Instance Handoff

Forge 0.3 必须定义并产出被 human 批准的新 sample Lifeform 的 Hermes Runtime Instance handoff，使人类能理解如何在 Hermes 中运行该 Lifeform。Factory Architect 本身的 Hermes projection / Runtime Instance 不属于 0.3 must-have。

最低要求：

- 明确 `Hermes Runtime Instance` 是某个被批准 Lifeform projection 在 Hermes 中运行的实例，不是 canonical source。
- Handoff 至少记录：lifeform id/version、workspace id/root、Hermes projection path、profile/session surface、toolsets、skills、memory seed、approval boundaries、resume rules、expected RunRecord path。
- Handoff 不应要求真实 provider credentials、gateway connection 或 production logs 才能通过 release validation。
- Hermes projection validation 必须继续检查 manifest、source checksum 和 generated marker。
- 如果提供 Hermes CLI smoke check，只能作为 optional evidence；release gate 仍应有 deterministic local validation。

### F0.3-REQ-5 Validation, Evidence And Review Lifecycle

Forge 0.3 必须延续 0.1 / 0.2 的 evidence discipline。

最低要求：

- 新增或更新 deterministic validation，至少覆盖 design session schema/semantics、approval state、draft asset refs、Hermes projection refs 和 instance handoff refs。推荐 CLI 入口为 `python3 -m forge validate-design-session <path>` 与 `python3 -m forge validate-runtime-instance hermes <path>`，或在 disposition 中记录等价命名。
- `acceptance/checklist.md` 按 stable `F0.3-*` IDs 追踪验收条件、验证方法、证据路径和状态。
- `acceptance/evidence-index.md` 索引 concept/schema/example/validation/review/disposition/progress evidence。
- Requirements baseline 和 implementation 各自需要 read-only review artifact 和 disposition。
- `progress.md` 和 `progress-history.md` 必须同步阶段状态。

## Cross-Cutting Requirements

### F0.3-XREQ-1 Conversation-First, Not One-Shot Generation

0.3 必须把持续沟通作为产品路径。任何命令、模板或 helper 都不能宣称“自动生成完整生命体”。

最低要求：

- 文档、runbook、acceptance 和 release notes 明确使用 conversation-first 语言。
- Scaffold / validator 命令只能服务于设计会话，不替代 human answers、review 或 approval。
- 缺少关键信息时必须产生 open question，而不是填充不可审阅假设。

### F0.3-XREQ-2 Human Approval Gate

所有长期 canonical assets 变更仍必须经过 human approval / disposition。

最低要求：

- `LifeformDesignSession` 和 approval record 能追踪人类批准了哪些 draft assets。
- Validation 或 helper 不能自动写入 `lifeforms/`、`workspaces/`、`schemas/`、`skills/` 或 template 而无 approval evidence。
- Runtime result 只能通过 `RunRecord` / proposal / disposition 影响未来演进。

### F0.3-XREQ-3 Hermes-Only Runtime Instance For 0.3

0.3 暂时只支持 Hermes Runtime Instance handoff。

最低要求：

- `runtime_targets` 和 handoff 使用 Hermes。
- OpenClaw-compatible 不被删除，但 OpenClaw Adapter implementation 不进入 0.3 release gate。
- Claude Code / Codex 仍是 Hermes 可调用的 Executor，不是一等 Runtime。

### F0.3-XREQ-4 Deterministic Local Validation

0.3 release gate 必须能在本地无网络、无 Runtime credentials、无 production logs 的情况下验证。

最低要求：

- 继续运行 0.2 validation chain。
- 新增 0.3 design-session / Hermes-instance validation command 或 script；推荐延续 `python3 -m forge validate-*` 命名体系。
- Captured validation run 必须保存到 `examples/validation-runs/`。

## Should Have

### F0.3-SHOULD-1 Hermes Session Export Notes

如果本地 Hermes 支持 session export，可记录如何把真实 Hermes conversation 摘要转成 `LifeformDesignSession` evidence；但 release gate 不依赖真实 export。

### F0.3-SHOULD-2 Design Session Resume Prompt

可提供 human-facing resume prompt，使人类下一次继续设计时能快速看到已确认事项、未决问题和建议下一步。

### F0.3-SHOULD-3 Runtime Result Loop For Design Session

可用 0.2 `RunRecord` 记录一次 design-session dry run 或 Hermes instance smoke conversation，作为 future evolution evidence。

## Will Not Have

### F0.3-WONT-1 One-Command Lifeform Generation

0.3 不提供也不宣传一条命令生成完整 Lifeform。

### F0.3-WONT-2 OpenClaw Adapter Implementation

0.3 不实现 OpenClaw projection。

### F0.3-WONT-3 Production Hermes Runtime Bridge

0.3 不要求 Forge 直接启动、控制或读取真实 Hermes production sessions。

### F0.3-WONT-4 Web/TUI Product Interface

0.3 不实现 Web/TUI。

### F0.3-WONT-5 Full Event Sourcing Or Multi-Run Store

0.3 不实现生产级 event sourcing、multi-run query、retention policy 或 audit UI。

### F0.3-WONT-6 Approval-Free Long-Term Asset Mutation

0.3 不允许任何无审批写入长期 Memory、Skill、ContextPack、LifeformSpec 或 template 的路径。
