# Forge 0.2 Acceptance Evidence Index

本文件记录 0.2 版本验收证据。证据可以是命令输出、文件路径、人工评审结论或 review disposition 链接。验收清单见 `docs/releases/0.2/acceptance/checklist.md`。

## Baseline Evidence

| Requirement | Baseline Evidence | Implementation Evidence | Status | Last Updated |
| --- | --- | --- | --- | --- |
| `F0.2-REQ-1` | `docs/releases/0.2/scope/requirements.md` defines Runtime Result Ingestion concept obligations and `RunRecord`/`CaseRecord` boundary | Pending: `docs/concepts/runtime-result-ingestion.md` | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-REQ-2` | `scope/requirements.md` fixes `schemas/run-record.schema.json` and `examples/runtime-results/hermes/research-dev/run-record.json` as target evidence | Pending: schema + example runtime result | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-REQ-3` | `scope/requirements.md` fixes CLI as `python3 -m forge validate-result <path>` | Pending: `forge/result_ingestion.py`、CLI implementation、unit tests、captured validation run | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-REQ-4` | `scope/requirements.md` defines approval-gated proposal / disposition requirements | Pending: proposal / disposition examples and negative validation tests | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-REQ-5` | `acceptance/checklist.md`、`acceptance/evidence-index.md`、Track 00 baseline docs、`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-requirements/2026-05-01-disposition.md` | Pending: implementation review and captured run | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-XREQ-1` | `scope/requirements.md` preserves Forge / Runtime / Executor boundary | Pending: implementation docs and review evidence | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-XREQ-2` | `scope/requirements.md` preserves approval-gated learning boundary | Pending: proposal / disposition examples and validation negative tests | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-XREQ-3` | `scope/requirements.md` separates scaffold, canonical, projection and result validation commands | Pending: `validate-result` CLI output and tests | Baseline Complete / Implementation Pending | 2026-05-01 |
| `F0.2-XREQ-4` | `docs/releases/0.2/tracks/00-scope-confirmation/`、`docs/reviews/release/0.2-scope-draft/`、`docs/reviews/release/0.2-handoff/`、`docs/reviews/release/0.2-requirements/`、`progress.md`、`progress-history.md` | Pending: implementation review | Baseline Complete / Implementation Pending | 2026-05-01 |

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

## Pending Implementation Evidence

- `docs/concepts/runtime-result-ingestion.md`。
- `schemas/run-record.schema.json`。
- `examples/runtime-results/hermes/research-dev/run-record.json`。
- Proposal example under `examples/runtime-results/hermes/research-dev/proposals/`。
- Disposition example under `examples/runtime-results/hermes/research-dev/dispositions/`。
- `forge/result_ingestion.py` and `forge/__main__.py` CLI updates。
- `tests/test_runtime_result_ingestion.py`。
- Captured run：`examples/validation-runs/<date>-runtime-result-ingestion.txt`。
- Implementation review artifacts under `docs/reviews/release/0.2-runtime-result-ingestion/` or equivalent `docs/reviews/` path。

## Evidence Change Log

| Date | Requirement | Change |
| --- | --- | --- |
| 2026-05-01 | `F0.2-REQ-1` / `F0.2-REQ-2` / `F0.2-REQ-3` / `F0.2-REQ-4` | Human confirmed Option A `Runtime Result Ingestion Sample`; stable baseline fixes `RunRecord` as Must Have, `validate-result` as CLI entry, simulated Hermes output as example source, and approval-gated proposal as governance bridge. |
| 2026-05-01 | `F0.2-REQ-5` / `F0.2-XREQ-4` | Acceptance checklist and evidence index now track stable `F0.2-*` IDs; requirements review returned `Ready with changes` and disposition applied NB-1 to NB-10. |
