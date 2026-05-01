# LifeformDesignSession

`LifeformDesignSession` 是 Factory Architect 在 0.1 中使用的可恢复设计记录。它保存从用户意图到 draft canonical assets 的澄清过程、阶段性共识、开放问题、审批状态和证据引用。

它不是 Runtime session，也不是 Hermes / OpenClaw 的运行日志。它属于 Forge control plane，用于生成、审阅和治理 canonical assets。

## Purpose

0.1 的目标是证明 Forge 可以通过文件化设计闭环创建或维护 Lifeform：

```text
Intent
  -> Factory Architect questions
  -> LifeformDesignSession
  -> Draft canonical assets
  -> Human approval
  -> Applied canonical assets
```

`LifeformDesignSession` 解决三个问题：

- 设计过程可恢复：不依赖单次聊天上下文。
- 设计结论可审阅：每个 draft asset 都能追溯到 intent、decision 和 evidence。
- 长期资产变更可治理：进入 canonical source 前必须有 approval / disposition。

## File Layout

0.1 使用目录式、YAML-first 记录：

```text
design-sessions/<session-id>/
  session.yaml           # required
  transcript.md          # optional, long-form discussion notes
  conflict-report.md     # optional, workspace policy conflicts
  approvals/
    <approval-id>.yaml   # optional, approval/rejection/deferred records
```

示例路径：

```text
examples/design-sessions/research-dev-bootstrap/
  session.yaml
  conflict-report.md
  approvals/
    approve-research-dev-draft.yaml
```

`session.yaml` 是唯一必需文件。附属文件只保存长文本证据或审批记录，避免把 session 主记录变成不可读的大文档。

## Status Model

| Status | Meaning | Allowed Next Status |
| --- | --- | --- |
| `draft` | 正在澄清，尚未提交审批。 | `awaiting_approval`, `deferred` |
| `awaiting_approval` | draft assets 已生成，等待人类 disposition。 | `approved`, `rejected`, `deferred` |
| `approved` | 人类批准 draft assets 可进入 canonical source 或 projection generation。 | `applied`, `deferred` |
| `rejected` | 人类拒绝当前 draft，需要回到设计或关闭。 | `draft`, `deferred` |
| `deferred` | 当前设计被暂缓，保留上下文供未来恢复。 | `draft`, `awaiting_approval` |
| `applied` | 批准后的变更已写入 canonical assets 或完成指定 projection。 | terminal for this approval cycle |

状态变更必须记录在 `status_history` 中，包含 timestamp、actor、from、to 和 reason。

## Required Fields

```yaml
id: design-session-2026-04-30-research-dev-bootstrap
lifeform_id: research-dev
workspace_id: forge
status: awaiting_approval
created_at: 2026-04-30T00:00:00Z
updated_at: 2026-04-30T00:00:00Z
authoring_context:
  factory_architect_version: 0.1.0
  source_release: docs/releases/0.1/
intent:
  summary: Build research-dev lifeform for maintaining Forge.
  raw_user_request: "..."
question_set:
  - id: q1
    topic: goal
    question: What should this lifeform optimize for?
    answer: Maintain Forge docs, schemas, validation and adapter contracts.
decisions:
  - id: d1
    summary: Factory Architect is a bootstrap module, not a Runtime.
    rationale: Forge owns canonical assets; Hermes/OpenClaw run projections.
open_questions: []
draft_assets:
  - id: draft-lifeform-research-dev
    asset_type: LifeformSpec
    path: lifeforms/research-dev/lifeform.yaml
    status: proposed
approval_state:
  required: true
  status: pending
  approval_refs: []
evidence_refs:
  - docs/releases/0.1/scope/requirements.md
status_history:
  - at: 2026-04-30T00:00:00Z
    actor: factory_architect
    from: null
    to: draft
    reason: Session created.
```

## 0.3 Conversation-First Extension

0.3 将 `LifeformDesignSession` 从单次 bootstrap snapshot 扩展为可暂停、可恢复的多轮设计状态。新增或明确的字段包括：

- `schema_version`：区分 0.1 archival shape 和 0.3 conversational shape。
- `conversation_state`：当前阶段、暂停状态、下一步问题、人类可读 summary 和 resume prompt。
- `turn_log`：每轮沟通提取出的决策、开放问题和证据链接；长文本仍可放入 `transcript.md`。
- `question_backlog`：必问 / 可选 / 已回答 / deferred 问题，缺少关键信息时记录为 open question，而不是编造字段。
- `assumptions`：Forge 暂用假设及可被谁修改。
- `draft_asset_plan`：尚未生成或已生成的 draft asset 计划，用于连接 approval gate、canonical asset diff 和 Runtime handoff。

0.3 的 sample `software-rd` 使用持续沟通确认 id、workspace、authority、mandatory gate 和 Hermes `per_project_session` surface 后，才生成 draft canonical assets、approval record、Hermes projection 和 Runtime Instance handoff。

## Field Semantics

| Field | Semantics |
| --- | --- |
| `id` | Stable session id, usually `design-session-<date>-<slug>`. |
| `lifeform_id` | Target Lifeform id. May be new or existing. |
| `workspace_id` | Primary Workspace attachment for the design session. |
| `status` | Current session status from the status model. |
| `created_at` / `updated_at` | ISO-like timestamps for provenance. |
| `authoring_context` | Factory Architect version, source release, runtime assumptions and input docs. |
| `intent` | User-facing goal summary and optional raw request. |
| `question_set` | Fixed or adaptive questions, answers and whether each answer is resolved. |
| `decisions` | Design decisions accepted during the session. |
| `open_questions` | Remaining non-blocking questions or blockers. Must be empty or deferred before release gate. |
| `draft_assets` | Draft canonical assets proposed by the session. |
| `approval_state` | Whether approval is required and current disposition status. |
| `evidence_refs` | Files, review reports, command outputs or examples supporting the design. |
| `status_history` | Append-only state transition history. |

## Factory Architect Question Set

0.1 的固定问题集至少覆盖：

1. Goal：这个 Lifeform 要优化什么长期结果？
2. Users：谁会使用它，主要场景是什么？
3. Workspace：它会附着到哪些 Workspace？哪些上下文不能污染 Lifeform 身份？
4. Workflow：任务如何进入、如何澄清、如何执行、如何 review、如何交付？
5. Actors：Runtime、human、Executor 分别承担什么角色？
6. Skills：哪些 reusable skills 是 canonical？哪些只是 runtime/executor projection？
7. Memory：哪些内容可以进入 workspace-scoped memory？哪些必须经过审批才可成为 lifeform-level memory？
8. Runtime：0.1 是否 Hermes-first？如何保持 OpenClaw-compatible？
9. Governance：哪些长期资产变更需要 proposal / approval / disposition？
10. Validation：这个设计怎样被 schema、semantic validation 和 review 证明？

## Approval Record

Approval record 放在 `approvals/<approval-id>.yaml`。最小字段：

```yaml
id: approval-2026-04-30-research-dev-draft
related_session_id: design-session-2026-04-30-research-dev-bootstrap
asset_ref: lifeforms/research-dev/lifeform.yaml
change_type: create
proposed_change: Create initial research-dev LifeformSpec.
proposer: factory_architect
approver: human
status: approved
proposed_at: 2026-04-30T00:00:00Z
decided_at: 2026-04-30T00:00:00Z
rationale: The draft satisfies Forge 0.1 bootstrap needs.
evidence_refs:
  - docs/releases/0.1/scope/requirements.md
```

Allowed `status` values：`approved`、`rejected`、`deferred`。

Approval record 是长期资产进入 canonical source 的最小证据。Runtime 或 Executor 的输出不能跳过 approval record 直接修改 Lifeform-level memory、SkillSpec 或 template。

## Conflict Report

当 Lifeform Policy 与 Workspace local instructions 冲突时，Factory Architect 不得静默覆盖。0.1 最小 Conflict Report 应记录：

- `session_id`
- conflicting file or policy
- local rule
- proposed lifeform rule
- impact
- recommended resolution
- human decision / disposition link

Conflict Report 可以是 `conflict-report.md`，也可以在后续版本结构化为 YAML。0.1 先要求可读、可审阅、可链接到 approval disposition。

## Resume Rules

恢复 session 时：

1. 读取 `session.yaml`。
2. 检查 `status` 和最后一条 `status_history` 是否一致。
3. 检查 `draft_assets` 路径是否仍存在或仍是 proposed。
4. 若 `status` 为 `awaiting_approval`，必须先处理 approval record，不得继续写入 canonical source。
5. 若发现 workspace drift 或 policy conflict，生成 / 更新 Conflict Report，再请求人类 disposition。

## Relation to Runtime Sessions

`LifeformDesignSession` 与 Runtime session 不同：

| Type | Owner | Purpose |
| --- | --- | --- |
| `LifeformDesignSession` | Forge | Design and approve canonical assets. |
| Runtime session | Hermes / OpenClaw | Run a Lifeform Runtime Instance. |
| Executor run | Claude Code / Codex | Perform a bounded task under Runtime or human orchestration. |

Forge 可以从 Runtime session、trajectory 或 Executor summary 中提取 evidence，但提取结果必须进入 `RunRecord` / proposal / approval flow，不能直接变成 canonical asset。
