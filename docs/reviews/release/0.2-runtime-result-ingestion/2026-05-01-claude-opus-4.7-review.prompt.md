# Claude Code Read-Only Review Prompt

你是 Forge 0.2 Runtime Result Ingestion implementation 的独立 reviewer。请只读，不要修改文件。

## Review Scope

仓库：`/home/cgs/github_projects/forge`

0.2 primary slice 已固定为 Runtime Result Ingestion Sample。请评审当前 working tree 中相对 `HEAD` 的实现，重点检查：

- `docs/releases/0.2/scope/requirements.md` 中 `F0.2-REQ-1` 到 `F0.2-REQ-5`、`F0.2-XREQ-1` 到 `F0.2-XREQ-4` 是否被实现或正确标记 pending。
- `docs/concepts/runtime-result-ingestion.md` 是否清楚说明 Runtime Result Ingestion、`RunRecord` lifecycle、`CaseRecord` future direction、proposal gate、validation-only boundary。
- `schemas/run-record.schema.json` 和 `examples/runtime-results/hermes/research-dev/run-record.json` 是否满足最小可验证字段和 provenance 要求。
- `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml` 与 `dispositions/approve-or-defer-example.yaml` 是否证明 human approval gate，且没有直接固化长期资产。
- `forge/result_ingestion.py` 与 `forge/__main__.py` 的 `python3 -m forge validate-result <path>` 是否 validation-only、deterministic、本地可运行、失败输出可复查。
- `tests/test_runtime_result_ingestion.py` 是否覆盖 happy path、missing ref、schema failure、provenance mismatch、approval gate negative case、CLI stderr 和 no-write negative case。
- `docs/releases/0.2/acceptance/*`、Track 01 docs、README/docs index、`scripts/validate_scaffold.py`、`progress.md` / `progress-history.md` 是否一致。
- 是否违反 Forge / Runtime / Executor 边界：Forge 是 control plane / canonical source owner；Hermes / OpenClaw 是 Runtime Engine；Claude Code / Codex 是 Executor，不是一等 Runtime。
- 是否意外扩大到 OpenClaw Adapter、`forge design` CLI、真实 Hermes Runtime bridge、完整 event sourcing / audit system，或 approval-free long-term asset persistence。
- 安全与健壮性：path traversal / unintended file reads, unsafe parsing, secrets, unintended writes, brittle assumptions。

## Known Validation Results

已运行并通过：

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

## Output Format

请按以下格式输出：

```markdown
# Review Result

Verdict: PASS / PASS_WITH_MINOR / REQUEST_CHANGES / BLOCKED

## Findings

### Blocking
- B1: `path:line` — ...

### Important
- I1: `path:line` — ...

### Minor
- m1: `path:line` — ...

## Positive Notes

- ...

## Residual Risks / Testing Gaps

- ...
```

如果没有某一类 finding，请写 `None`。请尽量给出文件和行号。不要修改文件。
