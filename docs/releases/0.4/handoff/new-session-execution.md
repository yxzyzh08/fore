# Forge 0.4 New Session Execution

## Current State

0.4 draft has started. The first implementation slice added local RuntimeSession manager code and project workflow skill.

## Continue From Here

1. Run full validation chain:
   - `python3 scripts/validate_scaffold.py`
   - `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance tests.test_forge_run tests.test_project_workflow_skill -v`
   - `git diff --check`
   - `python3 -m forge run software-rd --workspace forge --dry-run --no-attach`
2. Save captured validation run if release gate requires it.
3. Run or attempt independent review according to project workflow skill `risk_based_review`.
4. Update `docs/releases/0.4/acceptance/evidence-index.md` and progress files after review/disposition.
5. Decide whether to update `AGENTS.md` / `CLAUDE.md` now or after review.

## Main Commands

```bash
python3 -m forge run software-rd --workspace forge
python3 -m forge run software-rd --workspace forge --dry-run --no-attach
python3 -m forge status
python3 -m forge attach
python3 -m forge stop
```
