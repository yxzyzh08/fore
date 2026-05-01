# Forge 0.2 Release Notes

## Status

Release status：released。

Forge 0.2 选择并完成 Option A `Runtime Result Ingestion Sample`。本版本证明 Forge 不只定义、验证和编译 `research-dev` Lifeform，也能把模拟 Runtime output 归一化为受治理 `RunRecord`，并通过本地 deterministic validation 与 approval-gated proposal / disposition 维持 Forge / Runtime / Executor 边界。

## Highlights

- 新增 Runtime Result Ingestion concept：`docs/concepts/runtime-result-ingestion.md`。
- 新增最小 `RunRecord` schema：`schemas/run-record.schema.json`。
- 新增 `research-dev` sample runtime result：`examples/runtime-results/hermes/research-dev/run-record.json`。
- 新增 approval-gated proposal / disposition examples：`examples/runtime-results/hermes/research-dev/proposals/` 与 `examples/runtime-results/hermes/research-dev/dispositions/`。
- 新增 deterministic local validation command：`python3 -m forge validate-result <path>`。
- 新增 runtime result validation library：`forge/result_ingestion.py`。
- 新增 runtime result tests：`tests/test_runtime_result_ingestion.py`。
- 同步长期 concept / architecture docs，使 `RunRecord` canonical shape 指向 schema 和 Runtime Result Ingestion concept。

## Release Gate Validation

0.2 release gate 使用以下本地命令，无需网络、凭据、真实 Hermes Runtime 或 production logs：

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

最后一次发布前复跑结果：

- `python3 scripts/validate_scaffold.py`：152 expected files and JSON schema syntax OK。
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v`：45 tests OK。
- `python3 -m forge validate research-dev --workspace forge`：`Canonical asset validation passed.`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`：`Hermes projection validation passed.`
- `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json`：`Runtime result validation passed.`

Captured validation run：`examples/validation-runs/2026-05-01-runtime-result-ingestion.txt`。

## Review / Disposition

- Requirements review：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`，结论 `Ready with changes`；disposition 已采纳并应用 NB-1 到 NB-10。
- Implementation review：`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`，结论 `PASS_WITH_MINOR`；disposition 已采纳并应用 I1/I2 与 m2-m7 hardening。

## Not In 0.2

- OpenClaw Adapter prototype。
- `forge design <lifeform>` CLI。
- Real Hermes Runtime bridge。
- Full event sourcing / audit system。
- Runtime result store / batch ingestion / retention policy UI。
- Approval-free long-term Memory / Skill / ContextPack / template persistence。

## Carryover

- Portable workspace root token for RunRecord / Workspace references。
- `CaseRecord` schema / validation for service workflow standby lifeforms。
- OpenClaw Adapter prototype。
- `forge design <lifeform>` minimal CLI。
- Real Hermes Runtime bridge。
- Projection `generated_at` provenance improvement。
- Richer captured validation transcript format。
