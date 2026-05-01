# Forge 0.2 Runtime Result Ingestion Review Disposition

## Review Summary

- Review report：`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`。
- Verdict：`PASS_WITH_MINOR`。
- Blocking findings：None。
- Disposition owner：codex。
- Disposition date：2026-05-01。

## Accepted / Applied

| Finding | Disposition | Applied change |
| --- | --- | --- |
| I1 | Accepted | Reconciled legacy `RunRecord` field shape in `docs/concepts/learning-and-evolution.md` and `docs/architecture/runtime-adapters.md`; both now point to `schemas/run-record.schema.json` and `docs/concepts/runtime-result-ingestion.md` as canonical shape. |
| I2 | Accepted | Closed implementation review lifecycle by updating `acceptance/checklist.md`, `acceptance/evidence-index.md`, Track 01 tasks/acceptance, scaffold validator, progress files and this disposition. |
| m1 | Accepted as carryover | Workspace root portability remains deferred under `F0.2-SHOULD-3`; disposition notes the sample currently uses `/home/cgs/github_projects/forge` and future work should introduce a portable workspace-root token. |
| m2 | Accepted | `forge/result_ingestion.py` now validates each `proposal.proposed_evolution_refs[]` as repo-local and existing; test coverage added. |
| m3 | Accepted | Disposition proposal cross-check now validates `disposition.proposal_ref` against the full set of RunRecord proposal refs, not only the first item. |
| m4 | Accepted | `source_kind` is now a required top-level `RunRecord` field. |
| m5 | Accepted | `created_at` now has `format: date-time` in schema and explicit ISO 8601 validation in `forge/result_ingestion.py` for the installed jsonschema version. |
| m6 | Accepted | Runtime result repo-local refs now must resolve under repository root unless an artifact is explicitly marked `intentionally_external`. |
| m7 | Accepted | Added missing lifeform reference test coverage in `tests/test_runtime_result_ingestion.py`. |
| m8 | Accepted as known limitation | `workspaces/software/` remains consistent with 0.1 canonical validation; future multi-workspace-type support is carryover. |
| m9 | Accepted as follow-up note | Captured run remains minimal and consistent with 0.1 examples; future captured runs may include echoed command lines. |
| m10 | No action | Existing argparse `Path` behavior is consistent across CLI commands. |

## Verification After Disposition

Commands rerun after accepted changes:

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

Results are recorded in `progress.md` and `progress-history.md`.

## Remaining Carryover

- Portable workspace root token for RunRecord / Workspace references.
- Multiple workspace layout support beyond `workspaces/software/`.
- Richer captured validation transcripts with command headers.
- Future `CaseRecord` schema / sample / validation for `service_workflow` standby lifeforms.
