# Forge 0.3 Acceptance Evidence Index

本文件记录 0.3 版本验收证据。当前为 scope draft；implementation evidence 尚未产生。

## Baseline Evidence

| Requirement | Baseline Evidence | Implementation Evidence | Status | Last Updated |
| --- | --- | --- | --- | --- |
| `F0.3-REQ-1` | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`docs/releases/0.3/scope/requirements.md` | Pending | Draft | 2026-05-01 |
| `F0.3-REQ-2` | `docs/prd/forge-prd.md` Factory Flow、`docs/releases/0.3/scope/requirements.md` | Pending | Draft | 2026-05-01 |
| `F0.3-REQ-3` | 0.1 approval pattern、`examples/design-sessions/research-dev-bootstrap/`、0.3 requirements | Pending | Draft | 2026-05-01 |
| `F0.3-REQ-4` | `docs/architecture/runtime-adapters.md` Hermes Adapter Output、0.3 requirements | Pending | Draft | 2026-05-01 |
| `F0.3-REQ-5` | 0.1 / 0.2 review and evidence discipline、0.3 checklist、`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.3-scope-draft/2026-05-01-disposition.md` | Pending implementation evidence | Draft reviewed | 2026-05-01 |
| `F0.3-XREQ-1` | Human correction captured in 0.3 README / requirements / non-goals；scope review / disposition verified one-command generation is explicitly out of scope | Pending implementation evidence | Draft reviewed | 2026-05-01 |
| `F0.3-XREQ-2` | Approval gate docs from 0.1 / 0.2 and 0.3 requirements | Pending | Draft | 2026-05-01 |
| `F0.3-XREQ-3` | 0.3 runtime decision：Hermes-only | Pending | Draft | 2026-05-01 |
| `F0.3-XREQ-4` | 0.2 deterministic validation chain and 0.3 requirements | Pending | Draft | 2026-05-01 |
| `F0.3-SHOULD-1` | `scope/requirements.md` optional Hermes Session Export Notes | Optional | Draft | 2026-05-01 |
| `F0.3-SHOULD-2` | `scope/requirements.md` optional Design Session Resume Prompt | Optional | Draft | 2026-05-01 |
| `F0.3-SHOULD-3` | `scope/requirements.md` optional Runtime Result Loop | Optional | Draft | 2026-05-01 |

## Current Scope Evidence Files

- 0.3 README：`docs/releases/0.3/README.md`。
- 0.3 brief：`docs/releases/0.3/brief.md`。
- Draft requirements：`docs/releases/0.3/scope/requirements.md`。
- Scope options：`docs/releases/0.3/scope/options.md`。
- PRD delta：`docs/releases/0.3/scope/prd-delta.md`。
- Non-goals：`docs/releases/0.3/scope/non-goals.md`。
- Open questions：`docs/releases/0.3/scope/open-questions.md`。
- Acceptance checklist：`docs/releases/0.3/acceptance/checklist.md`。
- Tracks：`docs/releases/0.3/tracks/00-scope-confirmation/`、`docs/releases/0.3/tracks/01-conversational-design-session/`、`docs/releases/0.3/tracks/02-hermes-runtime-instance/`、`docs/releases/0.3/tracks/03-draft-asset-approval/`。
- Handoff：`docs/releases/0.3/handoff/canonical-doc-updates.md`、`docs/releases/0.3/handoff/carryover.md`、`docs/releases/0.3/handoff/new-session-execution.md`、`docs/releases/0.3/handoff/release-notes-draft.md`。
- Scope draft review：`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.md`，verdict `READY_WITH_CHANGES`。
- Scope draft disposition：`docs/reviews/release/0.3-scope-draft/2026-05-01-disposition.md`。

## Pending Implementation Evidence

- Requirements review report / disposition。
- Updated `LifeformDesignSession` concept / schema。
- Design-session validation tests and captured run。
- Human-confirmed sample Lifeform design session。
- Approval / disposition record for sample Lifeform。
- New Lifeform canonical assets and validation evidence。
- Hermes projection / Runtime Instance handoff and validation evidence。

## Evidence Change Log

| Date | Requirement | Change |
| --- | --- | --- |
| 2026-05-01 | Scope | Created 0.3 scope draft for Hermes-backed conversational Lifeform creation based on human correction that Forge must support sustained dialogue rather than one-command generation. |
| 2026-05-01 | Scope review | Claude Code scope draft review returned `READY_WITH_CHANGES`; disposition applied boundary, validation, compatibility, should-have tracking and evidence fixes. |
