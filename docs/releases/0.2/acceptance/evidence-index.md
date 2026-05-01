# Forge 0.2 Acceptance Evidence Index

本文件记录 0.2 版本验收证据。证据可以是命令输出、文件路径、人工评审结论或 review disposition 链接。验收清单见 `docs/releases/0.2/acceptance/checklist.md`。

## Baseline Evidence

| Requirement | Baseline Evidence | Implementation Evidence | Status | Last Updated |
| --- | --- | --- | --- | --- |
| `F0.2-REQ-1` | `docs/releases/0.2/scope/requirements.md` defines Runtime Result Ingestion concept obligations and `RunRecord`/`CaseRecord` boundary | `docs/concepts/runtime-result-ingestion.md` | Complete | 2026-05-01 |
| `F0.2-REQ-2` | `scope/requirements.md` fixes `schemas/run-record.schema.json` and `examples/runtime-results/hermes/research-dev/run-record.json` as target evidence | `schemas/run-record.schema.json`、`examples/runtime-results/hermes/research-dev/run-record.json` | Complete | 2026-05-01 |
| `F0.2-REQ-3` | `scope/requirements.md` fixes CLI as `python3 -m forge validate-result <path>` | `forge/result_ingestion.py`、`forge/__main__.py`、`tests/test_runtime_result_ingestion.py`、`examples/validation-runs/2026-05-01-runtime-result-ingestion.txt` | Complete | 2026-05-01 |
| `F0.2-REQ-4` | `scope/requirements.md` defines approval-gated proposal / disposition requirements | `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`、`examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml`、`tests/test_runtime_result_ingestion.py` | Complete | 2026-05-01 |
| `F0.2-REQ-5` | `acceptance/checklist.md`、`acceptance/evidence-index.md`、Track 00 baseline docs、`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-requirements/2026-05-01-disposition.md` | Track 01 docs、captured validation run、`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-disposition.md`、scaffold validator updates | Complete | 2026-05-01 |
| `F0.2-XREQ-1` | `scope/requirements.md` preserves Forge / Runtime / Executor boundary | `docs/concepts/runtime-result-ingestion.md`、`examples/runtime-results/hermes/research-dev/run-record.json` | Complete | 2026-05-01 |
| `F0.2-XREQ-2` | `scope/requirements.md` preserves approval-gated learning boundary | Proposal / disposition examples plus approval gate negative test in `tests/test_runtime_result_ingestion.py` | Complete | 2026-05-01 |
| `F0.2-XREQ-3` | `scope/requirements.md` separates scaffold, canonical, projection and result validation commands | `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` captured in `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`; runtime result unit tests pass | Complete | 2026-05-01 |
| `F0.2-XREQ-4` | `docs/releases/0.2/tracks/00-scope-confirmation/`、`docs/reviews/release/0.2-scope-draft/`、`docs/reviews/release/0.2-handoff/`、`docs/reviews/release/0.2-requirements/`、`progress.md`、`progress-history.md` | `docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-disposition.md`、progress files、scaffold validator | Complete | 2026-05-01 |

## Current Baseline Evidence Files

- Requirements baseline：`docs/releases/0.2/scope/requirements.md`。
- Open questions：`docs/releases/0.2/scope/open-questions.md`。
- Acceptance checklist：`docs/releases/0.2/acceptance/checklist.md`。
- Evidence index：`docs/releases/0.2/acceptance/evidence-index.md`。
- Scope confirmation handoff：`docs/releases/0.2/handoff/new-session-execution.md`。
- 0.2 scope draft review：`docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.md`。
- 0.2 handoff review：`docs/reviews/release/0.2-handoff/2026-05-01-claude-opus-4.7-review.md`。
- Requirements baseline review：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`，结论 `Ready with changes`。
- Requirements review disposition：`docs/reviews/release/0.2-requirements/2026-05-01-disposition.md`，NB-1 到 NB-10 已采纳并应用。

## Current Implementation Evidence Files

- Concept：`docs/concepts/runtime-result-ingestion.md`。
- Schema：`schemas/run-record.schema.json`。
- Sample RunRecord：`examples/runtime-results/hermes/research-dev/run-record.json`。
- Proposal example：`examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`。
- Disposition example：`examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml`。
- Validator library：`forge/result_ingestion.py`。
- CLI entry：`forge/__main__.py` exposes `validate-result`。
- Tests：`tests/test_runtime_result_ingestion.py`。
- Captured run：`examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`。
- Release notes：`docs/release-notes/0.2.md`、`docs/releases/0.2/handoff/release-notes-draft.md`。
- Release runbook：`docs/runbooks/forge-0.2-release.md`。

## Pending Implementation Evidence

- 无 pending implementation evidence；0.2 release notes 和 release runbook 已发布。

## Evidence Change Log

| Date | Requirement | Change |
| --- | --- | --- |
| 2026-05-01 | `F0.2-REQ-1` / `F0.2-REQ-2` / `F0.2-REQ-3` / `F0.2-REQ-4` | Human confirmed Option A `Runtime Result Ingestion Sample`; stable baseline fixes `RunRecord` as Must Have, `validate-result` as CLI entry, simulated Hermes output as example source, and approval-gated proposal as governance bridge. |
| 2026-05-01 | `F0.2-REQ-5` / `F0.2-XREQ-4` | Acceptance checklist and evidence index now track stable `F0.2-*` IDs; requirements review returned `Ready with changes` and disposition applied NB-1 to NB-10. |
| 2026-05-01 | `F0.2-REQ-1` / `F0.2-XREQ-1` | Added Runtime Result Ingestion concept defining `RunRecord` lifecycle, `CaseRecord` future direction, validation-only boundary, and Forge / Runtime / Executor separation. |
| 2026-05-01 | `F0.2-REQ-2` / `F0.2-REQ-3` / `F0.2-XREQ-3` | Added `RunRecord` schema, sample record, `validate-result` library/CLI, runtime result unit tests, and captured validation run. |
| 2026-05-01 | `F0.2-REQ-4` / `F0.2-XREQ-2` | Added proposal / disposition examples and negative approval-gate validation coverage; canonical changes remain unapplied. |
| 2026-05-01 | `F0.2-REQ-5` / `F0.2-XREQ-4` | Runtime Result Ingestion implementation review returned `PASS_WITH_MINOR`; disposition applied I1/I2 and m2-m7 hardening, closed review/progress/evidence/scaffold lifecycle. |
| 2026-05-01 | Release | Added final 0.2 release notes, release runbook, changelog entry and release status updates. |
