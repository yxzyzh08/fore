# Disposition: 0.3 Run Hermes Instance Script

Review report：`2026-05-03-claude-opus-4.7-review.md`

Verdict：`VALIDATED_WITH_REVIEW_ATTEMPT_NOT_COMPLETED`

## Summary

本任务新增 `scripts/run-hermes-0.3-instance.py`，用于把 Forge 0.3 `software-rd` Hermes projection / Runtime Instance handoff 组装为 launch prompt，并通过 Hermes CLI 启动本地 per-project session。

该脚本明确不是 production Hermes bridge，也不是 `forge run` 正式产品命令；它保留 0.3 的边界：先 deterministic validation，再手动 handoff 到 Hermes CLI。

## Review Attempt Disposition

Claude Code read-only review was attempted but did not complete because the available Claude provider/model path failed:

- Opus / bare / stdin attempts reached max-turn limits without returning a review report。
- Sonnet and Opus named model attempts returned provider-side `No available Claude accounts support the requested model` errors。

Disposition：记录为 `NOT_COMPLETED_PROVIDER_UNAVAILABLE`，不声称独立 review pass。

## Accepted / Applied Safety Controls

- Script defaults to validating `software-rd` canonical assets、Hermes projection 和 Runtime Instance handoff before launching Hermes。
- `--skip-validation` exists only for prompt/debug workflows and is explicit。
- Interactive launch uses tmux and writes launch prompt under ignored `build/` output。
- One-shot launch uses `hermes chat -q` and passes `--source forge-0.3-software-rd` for session filtering。
- Launch prompt includes 0.3 boundaries：requirements confirmation before project changes, high-risk/destructive/publish/credential changes require explicit user request, and long-term asset evolution requires proposal / disposition。
- Documentation explicitly states this is not production Hermes bridge and does not manage session export / RunRecord auto-ingestion。

## Validation After Disposition

Passed commands:

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance -v
git diff --check
python3 -m forge validate software-rd --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/software-rd
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
python3 -m py_compile scripts/run-hermes-0.3-instance.py
python3 scripts/run-hermes-0.3-instance.py --dry-run --no-attach
python3 scripts/run-hermes-0.3-instance.py --skip-validation --dry-run --query '查看当前项目状态'
```

Results：216 expected files、55 tests OK、canonical validation passed、Hermes projection validation passed、Runtime instance handoff validation passed。

## Remaining Risks

- Independent Claude Code review did not complete; rerun when provider/model availability is restored。
- Script is a local launcher around Hermes CLI, not a durable runtime process manager。
- Dry-run verifies launch shape, but a real `hermes` session was not auto-started in this implementation task to avoid hijacking the current terminal session。
