# Forge 0.2 Draft Release Notes

## Status

Human scope confirmed: Option A `Runtime Result Ingestion Sample`. Requirements baseline has been stabilized as `F0.2-*`; Runtime Result Ingestion implementation and implementation review / disposition are complete.

## Draft Highlights For Confirmed Runtime Result Ingestion Scope

- Define Runtime Result Ingestion concept and governed `RunRecord` boundary.
- Add minimal `RunRecord` schema and `research-dev` example based on simulated Hermes output.
- Add deterministic local validation command: `python3 -m forge validate-result <path>`.
- Connect runtime result evidence to approval-gated evolution proposal / disposition examples.
- Preserve Forge / Runtime / Executor boundary and 0.1 release evidence discipline.

## Validation Draft

- `python3 scripts/validate_scaffold.py`
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v`
- `python3 -m forge validate research-dev --workspace forge`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`
- `python3 -m unittest tests.test_runtime_result_ingestion -v`
- `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json`

## Not In 0.2

- OpenClaw Adapter prototype。
- `forge design <lifeform>` CLI。
- Real Hermes Runtime bridge。
- Full event sourcing / audit system。
