# Track 00 Acceptance

## Acceptance Criteria

- [x] `brief.md` 清楚说明 Factory Architect 是 0.1 bootstrap module，不是 Runtime，也不是完整 Lifeform。
- [x] `tasks.md` 覆盖 Product Definition、LifeformDesignSession、Research-Dev Bootstrap、Governance 和 Handoff。
- [x] `notes.md` 记录 0.1 的关键取舍：先可审阅文件闭环，再做完整交互体验。
- [x] 0.1 文档中出现的 Factory Architect 输出都被标记为 draft，进入 canonical source 前需要 approval。
- [x] `LifeformDesignSession` 的最小记录格式可以被验证或人工审阅。
- [x] `LifeformDesignSession` 最小状态机覆盖 `draft`、`awaiting_approval`、`approved`、`rejected`、`deferred`、`applied`。
- [x] Approval disposition 最小字段覆盖 `id`、`related_session_id`、`asset_ref`、`change_type`、`proposed_change`、`proposer`、`approver`、`status`、`decided_at`、`rationale`、`evidence_refs`。
- [x] `research-dev` 的 0.1 assets 可以追溯到 Factory Architect bootstrap path。
- [x] Human approval gate 覆盖 Memory、Skill、ContextPack、template 和 Runtime Projection 覆盖。
- [x] Conflict Report 覆盖 Workspace local instructions 与 Lifeform Policy 冲突，不允许静默覆盖。

## Evidence

- `docs/releases/0.1/scope/requirements.md`
- `docs/releases/0.1/design-contract.md`
- `docs/concepts/lifeform-design-session.md`
- `schemas/lifeform-design-session.schema.json`
- `examples/design-sessions/research-dev-bootstrap/session.yaml`
- `examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`
- `examples/design-sessions/research-dev-bootstrap/conflict-report.md`
- `docs/releases/0.1/tracks/00-factory-architect-bootstrap/brief.md`
- `docs/releases/0.1/tracks/00-factory-architect-bootstrap/tasks.md`
- `docs/releases/0.1/tracks/00-factory-architect-bootstrap/notes.md`

## Remaining Dependencies

Track 00 design acceptance is complete. Release acceptance no longer has Track 00 blockers: canonical asset validation and Hermes Projection Contract evidence are complete for 0.1.
