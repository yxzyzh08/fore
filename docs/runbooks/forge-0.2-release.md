# Forge 0.2 Release Runbook

## Purpose

本操作手册说明如何签出、验证、发布和继续维护 Forge 0.2。0.2 的定位是 Runtime Result Ingestion Sample：让 Forge 能读取模拟 Runtime output，归一化为受治理 `RunRecord`，并通过本地 deterministic validation 与 approval-gated proposal / disposition 证明学习闭环不会绕过 human approval gate。

0.2 不连接真实 Hermes Runtime，不实现 OpenClaw Adapter，不提供 `forge design <lifeform>` CLI，不实现完整 event sourcing / audit system。

## Release Scope

| Capability | Evidence |
| --- | --- |
| Runtime Result Ingestion concept | `docs/concepts/runtime-result-ingestion.md` |
| `RunRecord` schema | `schemas/run-record.schema.json` |
| Sample runtime result | `examples/runtime-results/hermes/research-dev/run-record.json` |
| Proposal / disposition examples | `examples/runtime-results/hermes/research-dev/proposals/`、`examples/runtime-results/hermes/research-dev/dispositions/` |
| Validation library / CLI | `forge/result_ingestion.py`、`python3 -m forge validate-result <path>` |
| Tests | `tests/test_runtime_result_ingestion.py` |
| Captured run | `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt` |
| Review / disposition | `docs/reviews/release/0.2-runtime-result-ingestion/` |

## Quick Start

```bash
cd /home/cgs/github_projects/forge

git status --short --branch
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

期望结果：

```text
Forge scaffold validation passed.
Ran 45 tests ... OK
Canonical asset validation passed.
Hermes projection validation passed.
Runtime result validation passed.
```

## Command Reference

### Validate Runtime Result

```bash
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

用途：校验 `RunRecord` schema、Lifeform / Workspace refs、Hermes projection manifest、source provenance checksum、proposal refs、disposition refs 和 human approval gate。

该命令只做 validation，不写入 canonical assets。

### Expected Failure Shape

失败时 CLI 输出到 stderr 并返回非零码，格式包含 file / field / reason，例如：

```text
Runtime result validation failed:
- run-record.json: projection.source_provenance.0.checksum: does not match projection manifest checksum
```

### Captured Run

更新 sample 或 validator 后重新捕获：

```bash
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json \
  > examples/validation-runs/2026-05-01-runtime-result-ingestion.txt
```

如果日期变更，应使用实际日期创建新的 captured run，并同步 acceptance evidence、scaffold validator 和 progress files。

## Release Gate Checklist

发布 0.2 前必须确认：

1. `docs/releases/0.2/acceptance/checklist.md` 中所有 `F0.2-REQ-*` 和 `F0.2-XREQ-*` 为 `[x]`。
2. `docs/releases/0.2/acceptance/evidence-index.md` 指向 requirements review、implementation review、disposition、captured run 和 validator/test evidence。
3. `docs/releases/0.2/handoff/release-notes-draft.md` 与 `docs/release-notes/0.2.md` 已更新。
4. `progress.md` 当前阶段为 0.2 released 或 release-ready 状态。
5. `progress-history.md` 追加 release sign-off / validation / tag 记录。
6. 完整验证链通过。
7. Git 工作区干净。
8. 如果创建 tag，tag 名使用 bare version：`0.2`，不要使用 `v0.2`。

## Release Tag Procedure

```bash
git status --short
git log --oneline -3

git tag -a 0.2 -m "Forge 0.2 Runtime Result Ingestion Sample"
git tag --list '0.2'
```

如需发布到远端：

```bash
git push origin main
git push origin 0.2
```

推送前应确认远端目标和权限；不要在未确认时强推。

## Updating The RunRecord Sample

当 sample record、projection manifest 或 canonical source checksum 改变时：

1. 更新 `examples/runtime-results/hermes/research-dev/run-record.json`。
2. 确认 `projection.source_provenance` 与 `examples/projections/hermes/research-dev/.forge/manifest.json` sources 完全一致。
3. 运行：

```bash
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
python3 -m unittest tests.test_runtime_result_ingestion -v
```

4. 更新 captured run、acceptance evidence、scaffold validator 和 progress files。
5. 对重要语义变更运行 Claude Code read-only review / disposition。

## Common Failure Modes

### `projection.source_provenance` mismatch

原因：record 的 checksum 或 path 与 projection manifest 不一致，或 canonical source 文件已 drift。

处理：先运行 projection validation；确认 manifest 是否需要重新生成，再更新 RunRecord sample。

```bash
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
```

### repo-local ref escapes root

原因：RunRecord、proposal 或 disposition 中的 repo-local ref 使用绝对路径或 `..` 逃出仓库根目录。

处理：改为仓库内相对路径；只有 artifact 明确 `intentionally_external: true` 时才允许跳过 repo-local existence check。

### approval gate failure

原因：proposal 缺少 `requires_human_approval: true`，或 governance / disposition 声称已应用 canonical changes。

处理：保持 validation-only；长期资产变更必须另走 human-approved proposal / disposition。

### portable workspace root failure

0.2 sample 使用 `/home/cgs/github_projects/forge`，因此移动仓库后可能需要同步更新：

- `workspaces/software/forge/workspace.yaml`
- `examples/runtime-results/hermes/research-dev/run-record.json`

Portable workspace root token 是 0.2 carryover，不属于本 release gate。

## Carryover After 0.2

- Portable workspace root token。
- `CaseRecord` schema / validation for service workflow standby lifeforms。
- OpenClaw Adapter prototype。
- `forge design <lifeform>` minimal CLI。
- Real Hermes Runtime bridge。
- Projection `generated_at` provenance improvement。
- Runtime result store / batch ingestion / query / retention policy UI。
