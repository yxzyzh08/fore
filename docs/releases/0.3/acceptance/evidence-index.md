# Forge 0.3 Acceptance Evidence Index

本文件记录 0.3 版本验收证据。当前 `software-rd` sample Lifeform、Hermes per-project Runtime handoff、learning/memory gate、review/disposition 与 deterministic validation evidence 均已生成。

## Baseline Evidence

| Requirement | Baseline Evidence | Implementation Evidence | Status | Last Updated |
| --- | --- | --- | --- | --- |
| `F0.3-REQ-1` | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`docs/releases/0.3/scope/requirements.md` | `examples/design-sessions/software-rd-bootstrap/session.yaml`、`examples/design-sessions/software-rd-bootstrap/transcript.md`、`examples/validation-runs/2026-05-01-software-rd-design-session-draft.txt` | Sample assets generated | 2026-05-01 |
| `F0.3-REQ-2` | `docs/prd/forge-prd.md` Factory Flow、`docs/releases/0.3/scope/requirements.md` | `examples/design-sessions/software-rd-bootstrap/session.yaml` 的 `workflow_reference`、`question_backlog`、`assumptions`、`decisions.d9`；human 已确认需求确认为唯一强制 gate 与 Hermes per-project session | Sample assets generated | 2026-05-01 |
| `F0.3-REQ-3` | 0.1 approval pattern、`examples/design-sessions/research-dev-bootstrap/`、0.3 requirements | `lifeforms/software-rd/lifeform.yaml`、`workspaces/software/forge/software-rd-context-pack.yaml`、`workspaces/software/forge/workspace.yaml` attachment、`examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml` | Implemented and reviewed | 2026-05-01 |
| `F0.3-REQ-4` | `docs/architecture/runtime-adapters.md` Hermes Adapter Output / Runtime Instance Handoff、0.3 requirements | `examples/projections/hermes/software-rd/`、`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`、`forge/runtime_instance.py`、`tests/test_runtime_instance_handoff.py`、`scripts/run-hermes-0.3-instance.py`、`docs/runbooks/run-hermes-0.3-instance.md` | Implemented; launcher validated with review attempt recorded | 2026-05-03 |
| `F0.3-REQ-5` | 0.1 / 0.2 review and evidence discipline、0.3 checklist、`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.3-scope-draft/2026-05-01-disposition.md` | `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt`、`examples/validation-runs/2026-05-01-software-rd-learning-memory-gate.txt`、`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-disposition.md`、`docs/reviews/release/0.3-run-hermes-instance/2026-05-03-claude-opus-4.7-review.md`、`docs/reviews/release/0.3-run-hermes-instance/2026-05-03-disposition.md` | Implementation validated; latest launcher review attempt did not complete | 2026-05-03 |
| `F0.3-XREQ-1` | Human correction captured in 0.3 README / requirements / non-goals；scope review / disposition verified one-command generation is explicitly out of scope | `docs/releases/0.3/README.md` Rule 段落、`docs/releases/0.3/handoff/release-notes-draft.md` conversation-first 文案、`examples/design-sessions/software-rd-bootstrap/session.yaml` 记录多轮 human decisions；assets 由 approval evidence 连接，不是命令生成替代沟通 | Implemented and reviewed | 2026-05-01 |
| `F0.3-XREQ-2` | Approval gate docs from 0.1 / 0.2 and 0.3 requirements | `examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`、`examples/design-sessions/software-rd-bootstrap/session.yaml` approval_state、`lifeforms/software-rd/lifeform.yaml` evolution_policy | Implemented and reviewed | 2026-05-01 |
| `F0.3-XREQ-3` | 0.3 runtime decision：Hermes-only | `lifeforms/software-rd/lifeform.yaml` runtime_targets、`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`、`tests/test_runtime_instance_handoff.py` | Implemented and reviewed | 2026-05-01 |
| `F0.3-XREQ-4` | 0.2 deterministic validation chain and 0.3 requirements | `python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`、52-test suite、213-file scaffold validation captured in `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt` | Implemented and captured reviewed | 2026-05-01 |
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
- Software R&D design-session draft：`examples/design-sessions/software-rd-bootstrap/session.yaml`、`examples/design-sessions/software-rd-bootstrap/transcript.md`、`examples/validation-runs/2026-05-01-software-rd-design-session-draft.txt`。
- Software R&D design-session review：`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-claude-opus-4.7-review.md`，verdict `READY_WITH_CHANGES`；disposition：`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-disposition.md`。

## Pending Implementation Evidence

- Optional `validate-design-session` CLI remains future hardening; 0.3 release uses schema validation script as captured deterministic evidence.
- Optional Hermes session export / smoke check remains non-blocking; `scripts/run-hermes-0.3-instance.py` is a local Hermes CLI handoff launcher, not production bridge evidence.
- Final release notes and runbook are available at `docs/release-notes/0.3.md` and `docs/runbooks/forge-0.3-release.md`; tag evidence is recorded in progress after release sign-off.

## Evidence Change Log

| Date | Requirement | Change |
| --- | --- | --- |
| 2026-05-01 | Scope | Created 0.3 scope draft for Hermes-backed conversational Lifeform creation based on human correction that Forge must support sustained dialogue rather than one-command generation. |
| 2026-05-01 | Scope review | Claude Code scope draft review returned `READY_WITH_CHANGES`; disposition applied boundary, validation, compatibility, should-have tracking and evidence fixes. |
| 2026-05-01 | Sample design session | Captured human-selected software R&D Lifeform direction in `examples/design-sessions/software-rd-bootstrap/session.yaml`, using `../dev-workflow-skills/` as adjustable reference and preserving open questions before canonical asset creation. |
| 2026-05-01 | Sample design review | Claude Code review returned `READY_WITH_CHANGES`; disposition resolved scaffold/progress blockers and applied minor fixes to session timestamps, evidence refs, inherited assumptions and question backlog. |
| 2026-05-01 | Human confirmations | Human confirmed `software-rd`, Forge workspace, full authority inside owned projects, requirements confirmation as the only mandatory gate, and Hermes per-project session runtime surface. |
| 2026-05-01 | Software-rd assets / handoff | Created `lifeforms/software-rd/lifeform.yaml`, `software-rd-context-pack.yaml`, approval record, Hermes projection, Runtime Instance handoff, `validate-runtime-instance` CLI and tests. |
| 2026-05-01 | Software-rd assets review | Claude Code read-only review returned `PASS_WITH_MINOR`; disposition accepted I1/I2/M1-M4, documented M5/M6/M7, and final validation captured 209 expected files / 50 tests OK. |

| 2026-05-01 | Learning memory gate | Added `docs/concepts/learning-memory-gate.md`; updated `software-rd.learning_policy`; added validator coverage requiring `MemoryEvolutionProposal.memory_scope` and `promotion_gate: proposal_disposition`. |
| 2026-05-01 | Release finalization | Added `docs/release-notes/0.3.md`, `docs/runbooks/forge-0.3-release.md`, changelog entry, final progress update and release tag procedure. |
| 2026-05-03 | Hermes launcher helper | Added `scripts/run-hermes-0.3-instance.py` and `docs/runbooks/run-hermes-0.3-instance.md` to start a local Hermes CLI session from the 0.3 projection / handoff; validation passed, Claude Code review attempt recorded as not completed due provider/model availability. |
