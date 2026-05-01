# Forge 0.1 Acceptance Evidence Index

本文件记录 0.1 版本验收证据。证据可以是命令输出、文件路径、人工评审结论或 review disposition 链接。验收清单见 `docs/releases/0.1/acceptance/checklist.md`。

## Baseline Evidence

| Requirement | Evidence | Status | Last Updated |
| --- | --- | --- | --- |
| `F0.1-REQ-1` | `docs/releases/0.1/tracks/00-factory-architect-bootstrap/`、`docs/concepts/lifeform-design-session.md`、`examples/design-sessions/research-dev-bootstrap/session.yaml` | Complete | 2026-04-30 |
| `F0.1-REQ-2` | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`examples/design-sessions/research-dev-bootstrap/session.yaml` | Complete | 2026-04-30 |
| `F0.1-REQ-3` | `lifeforms/research-dev/lifeform.yaml`、`python3 -m forge validate research-dev --workspace forge`、`tests/test_canonical_validation.py`、`examples/validation-runs/2026-05-01-canonical-validation.txt` | Complete | 2026-05-01 |
| `F0.1-REQ-4` | `workspaces/software/forge/workspace.yaml`、`workspaces/software/forge/context-pack.yaml`、`python3 -m forge validate research-dev --workspace forge`、`examples/validation-runs/2026-05-01-canonical-validation.txt` | Complete | 2026-05-01 |
| `F0.1-REQ-5` | `forge/validation.py`、`tests/test_canonical_validation.py`、`python3 -m unittest tests.test_canonical_validation -v`、`docs/releases/0.1/tracks/01-schema-and-validation/notes.md`、`examples/validation-runs/2026-05-01-canonical-validation.txt` | Complete | 2026-05-01 |
| `F0.1-REQ-6` | `forge/__main__.py`、`python3 -m forge validate research-dev --workspace forge`、`examples/validation-runs/2026-05-01-canonical-validation.txt`；`python3 scripts/validate_scaffold.py` remains scaffold-only evidence | Complete | 2026-05-01 |
| `F0.1-REQ-7` | `forge/projection.py`、`forge/__main__.py`、`tests/test_hermes_projection.py`、`examples/projections/hermes/research-dev/`、`examples/validation-runs/2026-05-01-hermes-projection.txt`、`docs/reviews/release/0.1-hermes-projection/2026-05-01-disposition.md` | Complete | 2026-05-01 |
| `F0.1-REQ-8` | `docs/releases/0.1/`、`docs/reviews/`、`docs/architecture/repo-layout.md`、`python3 scripts/validate_scaffold.py`（95 expected files） | Complete | 2026-05-01 |
| `F0.1-XREQ-1` | `docs/concepts/lifeform-design-session.md`、`examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`、`examples/design-sessions/research-dev-bootstrap/conflict-report.md` | Complete | 2026-04-30 |
| `F0.1-XREQ-2` | `docs/architecture/runtime-adapters.md`、`docs/releases/0.1/scope/requirements.md` | Complete | 2026-04-30 |
| `F0.1-XREQ-3` | `examples/projections/hermes/research-dev/.forge/manifest.json`、generated markers in projection files、`tests/test_hermes_projection.py`、`examples/validation-runs/2026-05-01-hermes-projection.txt`、`docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.md` | Complete | 2026-05-01 |
| `F0.1-XREQ-4` | `AGENTS.md`、`CLAUDE.md`、`progress.md`、`progress-history.md`、`docs/reviews/repo-governance/progress-discipline/2026-05-01-disposition.md` | Complete | 2026-05-01 |
| `F0.1-SHOULD-3` | OpenClaw compatibility direction：`docs/architecture/runtime-adapters.md` 的 OpenClaw Adapter Output / Runtime Bindings sections | Complete | 2026-04-30 |
| `F0.1-SHOULD-4` | Runtime Result Ingestion draft：`docs/architecture/runtime-adapters.md` 的 Runtime Result Ingestion section | Partial | 2026-04-30 |

## Current Evidence Files

- Requirements baseline：`docs/releases/0.1/scope/requirements.md`。
- Requirements baseline review：`docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.md`。
- Requirements review disposition：`docs/reviews/release/0.1-requirements/2026-04-30-disposition.md`。
- Release brief：`docs/releases/0.1/brief.md`。
- Design contract entry：`docs/releases/0.1/design-contract.md`。
- LifeformDesignSession concept：`docs/concepts/lifeform-design-session.md`。
- LifeformDesignSession schema：`schemas/lifeform-design-session.schema.json`。
- LifeformDesignSession example：`examples/design-sessions/research-dev-bootstrap/session.yaml`。
- Approval disposition example：`examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`。
- Conflict Report example：`examples/design-sessions/research-dev-bootstrap/conflict-report.md`。
- Factory Architect bootstrap track：`docs/releases/0.1/tracks/00-factory-architect-bootstrap/`。
- Acceptance checklist：`docs/releases/0.1/acceptance/checklist.md`。
- Scaffold validation command：`python3 scripts/validate_scaffold.py`。
- Canonical validation command：`python3 -m forge validate research-dev --workspace forge`。
- Canonical validation implementation：`forge/validation.py`、`forge/__main__.py`。
- Canonical validation tests：`tests/test_canonical_validation.py`。
- Captured validation run：`examples/validation-runs/2026-05-01-canonical-validation.txt`。
- Hermes projection implementation：`forge/projection.py`、`forge/__main__.py`。
- Hermes projection tests：`tests/test_hermes_projection.py`。
- Hermes projection sample：`examples/projections/hermes/research-dev/`。
- Hermes projection commands：`python3 -m forge compile hermes research-dev --workspace forge --output examples/projections/hermes/research-dev`、`python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`。
- Hermes projection captured run：`examples/validation-runs/2026-05-01-hermes-projection.txt`。
- Hermes projection review：`docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.md`。
- Hermes projection disposition：`docs/reviews/release/0.1-hermes-projection/2026-05-01-disposition.md`。
- Canonical validation review：`docs/reviews/release/0.1-canonical-validation/2026-05-01-claude-opus-4.7-review.md`。
- Canonical validation disposition：`docs/reviews/release/0.1-canonical-validation/2026-05-01-disposition.md`。
- Release-gate review：`docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md`。
- Release-gate disposition：`docs/reviews/release/0.1-release-gate/2026-05-01-disposition.md`。
- Review artifact source：`docs/reviews/`。
- PRD review disposition：`docs/reviews/prd/forge-prd/2026-04-30-disposition.md`。

## Pending Evidence

- 无 0.1 must-have evidence pending；`F0.1-SHOULD-4` 仍为 carryover / partial evidence。

## Evidence Change Log

| Date | Requirement | Change |
| --- | --- | --- |
| 2026-04-30 | `F0.1-REQ-8` | Scaffold validation 和 release/review layout evidence 已达到 Complete。 |
| 2026-04-30 | `F0.1-REQ-6` | 明确 `validate_scaffold.py` 只作为 scaffold partial evidence，不再视为 canonical asset validation release gate。 |
| 2026-04-30 | `F0.1-XREQ-1` | requirements 中补充 approval disposition 最小字段、session 状态衔接和 Conflict Report 要求，状态从 Pending 调整为 Partial。 |
| 2026-04-30 | `F0.1-XREQ-3` | requirements 中补充 manifest 最小字段，sample manifest 尚未生成，状态从 Pending 调整为 Partial。 |
| 2026-04-30 | `F0.1-SHOULD-3` | OpenClaw compatibility note 指向 `runtime-adapters.md`，标记 Complete。 |
| 2026-04-30 | `F0.1-SHOULD-4` | Runtime Result Ingestion draft 指向 `runtime-adapters.md`，因缺 sample RunRecord / ingestion evidence 保持 Partial。 |
| 2026-04-30 | `F0.1-REQ-1` | 增加 `LifeformDesignSession` concept 和 `research-dev` bootstrap session 示例，Factory Architect bootstrap design evidence 达到 Complete。 |
| 2026-04-30 | `F0.1-REQ-2` | 增加 `docs/concepts/lifeform-design-session.md`、schema 和 `session.yaml` 示例，状态从 Pending 调整为 Complete。 |
| 2026-04-30 | `F0.1-XREQ-1` | 增加 approval disposition 示例和 Conflict Report 模板，状态从 Partial 调整为 Complete。 |
| 2026-05-01 | `F0.1-XREQ-4` | 参考 persona-agent-platform5 的 dashboard/history 分工，更新 `AGENTS.md`、`CLAUDE.md`、`progress.md`、`progress-history.md`，并通过 Claude Code progress-discipline review disposition 收口。 |
| 2026-05-01 | `F0.1-REQ-3` / `F0.1-REQ-4` / `F0.1-REQ-5` / `F0.1-REQ-6` | 增加 canonical validation implementation、CLI entry 和 tests；`python3 -m forge validate research-dev --workspace forge` 通过，相关 validation evidence 达到 Complete。 |
| 2026-05-01 | `F0.1-REQ-3` / `F0.1-REQ-4` / `F0.1-REQ-5` / `F0.1-REQ-6` | 处理 Claude Code canonical validation review：结构化 missing-file error、stderr failure output、service_workflow semantic checks、path normalization、expanded branch tests、schema-minimality/SkillSpec scope notes 和 captured validation run 均已落盘。 |
| 2026-05-01 | `F0.1-REQ-7` / `F0.1-XREQ-3` | 增加 Hermes projection compile / validate entry、sample projection、manifest source mapping、generated markers、source checksum drift check、output drift baseline 和 tests；状态达到 Complete。 |
| 2026-05-01 | `F0.1-REQ-7` / `F0.1-XREQ-3` / `F0.1-XREQ-4` | 处理 Hermes projection Claude Code review：更新 progress/history、保存 disposition、同步 runtime adapter manifest sample、记录 `generated_at` deterministic 语义与 0.2 carryover，并补 error-path tests。 |
| 2026-05-01 | `F0.1-REQ-8` | Release gate sweep 更新 0.1 track、design-contract、handoff 和 release-gate review artifacts，并以 `python3 scripts/validate_scaffold.py` 95 expected files 作为最新 scaffold evidence。 |
| 2026-05-01 | `F0.1-REQ-8` / `F0.1-XREQ-4` | Release-gate read-only review 结论 `PASS_WITH_MINOR`，I1/I2/m1/m4 已处理，m2/m3 作为非阻塞 cosmetic / informational 记录。 |
