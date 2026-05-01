# Forge 0.3 Release Runbook

## Purpose

本操作手册说明如何签出、验证、发布和继续维护 Forge 0.3。0.3 的定位是 conversation-first Lifeform creation：通过持续人机沟通创建 `software-rd`，并输出 human-approved canonical assets、Hermes per-project Runtime Instance handoff 和 learning/memory governance evidence。

0.3 不连接真实 Hermes Runtime，不实现 OpenClaw Adapter，不提供一键生成 Lifeform，不实现生产级 event sourcing / audit system。

## Release Scope

| Capability | Evidence |
| --- | --- |
| Conversational design session | `examples/design-sessions/software-rd-bootstrap/session.yaml` |
| Software R&D Lifeform | `lifeforms/software-rd/lifeform.yaml` |
| Forge workspace ContextPack | `workspaces/software/forge/software-rd-context-pack.yaml` |
| Approval evidence | `examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml` |
| Hermes projection | `examples/projections/hermes/software-rd/` |
| Runtime Instance handoff | `examples/runtime-instances/hermes/software-rd/instance-handoff.yaml` |
| Runtime Instance validator | `forge/runtime_instance.py`、`python3 -m forge validate-runtime-instance hermes <path>` |
| Learning Memory Gate | `docs/concepts/learning-memory-gate.md` |
| Captured validation | `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt`、`examples/validation-runs/2026-05-01-software-rd-learning-memory-gate.txt` |
| Review / disposition | `docs/reviews/release/0.3-software-rd-design-session-draft/`、`docs/reviews/release/0.3-software-rd-assets-runtime-handoff/` |

## Quick Start

```bash
cd /home/cgs/github_projects/forge

git status --short --branch
python3 scripts/validate_scaffold.py
git diff --check
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate software-rd --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-projection hermes examples/projections/hermes/software-rd
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
```

期望结果：

```text
Forge scaffold validation passed.
Ran 52 tests ... OK
Canonical asset validation passed.
Hermes projection validation passed.
Runtime result validation passed.
Runtime instance handoff validation passed.
```

## Command Reference

### Validate Software-rd Canonical Assets

```bash
python3 -m forge validate software-rd --workspace forge
```

用途：校验 LifeformSpec、WorkflowSpec、Workspace attachment 和 ContextPack link。

### Validate Hermes Projection

```bash
python3 -m forge validate-projection hermes examples/projections/hermes/software-rd
```

用途：校验 generated marker、manifest、source checksum 和 drift baseline。

### Validate Runtime Instance Handoff

```bash
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
```

用途：校验 Runtime Instance handoff 与 Hermes projection manifest / canonical source provenance 一致。

### Validate Learning Memory Gate

```bash
python3 -m unittest   tests.test_canonical_validation.CanonicalValidationTests.test_software_rd_learning_policy_requires_approval_gate   tests.test_runtime_result_ingestion.RuntimeResultIngestionTests.test_learning_memory_proposal_must_declare_memory_scope_and_gate   -v
```

用途：校验 `software-rd.learning_policy` 和 `MemoryEvolutionProposal` 的 scope / promotion gate。

## Release Gate Checklist

发布 0.3 前必须确认：

1. `docs/releases/0.3/acceptance/checklist.md` 中所有 must-have 和 cross-cutting requirements 为 `[x]`。
2. `docs/releases/0.3/acceptance/evidence-index.md` 指向 design session、canonical assets、projection、handoff、learning gate、review、disposition 和 captured run evidence。
3. `docs/releases/0.3/handoff/release-notes-draft.md` 与 `docs/release-notes/0.3.md` 已更新。
4. `CHANGELOG.md` 包含 `0.3 - 2026-05-01`。
5. `progress.md` 当前阶段为 0.3 released 或 release-ready 状态。
6. `progress-history.md` 追加 release sign-off / validation / tag 记录。
7. 完整验证链通过。
8. Git 工作区干净。
9. 如果创建 tag，tag 名使用 bare version：`0.3`，不要使用 `v0.3`。

## Release Tag Procedure

```bash
git status --short
git log --oneline -3

git tag -a 0.3 -m "Forge 0.3 Conversational Lifeform Creation"
git tag --list '0.3'
```

如需发布到远端：

```bash
git push origin main
git push origin 0.3
```

推送前应确认远端目标和权限；不要在未确认时强推。

## Updating The Software-rd Sample

当 `software-rd` Lifeform、ContextPack、projection 或 handoff 改变时：

1. 更新 canonical source 或 handoff 文件。
2. 如果 source checksum 变化，重新编译 Hermes projection：

```bash
python3 -m forge compile hermes software-rd --workspace forge --output examples/projections/hermes/software-rd --force
```

3. 运行 canonical / projection / handoff validation。
4. 更新 captured run、acceptance evidence、scaffold validator 和 progress files。
5. 对重要语义变更运行 read-only review / disposition。

## Common Failure Modes

### handoff manifest mismatch

原因：handoff 指向的 projection manifest 与 lifeform / workspace / projection id 不一致。

处理：先重新编译 projection，再运行 `validate-runtime-instance`。

### projection source checksum drift

原因：canonical source 更新后没有重新编译 projection。

处理：运行 `python3 -m forge compile hermes software-rd --workspace forge --output examples/projections/hermes/software-rd --force`。

### memory proposal gate failure

原因：`MemoryEvolutionProposal` 缺少 `memory_scope` 或 `promotion_gate: proposal_disposition`。

处理：补齐 proposal scope / gate，并确认 long-term assets 只能通过 human disposition 修改。

### design session schema failure

原因：`session.yaml` 使用了 schema enum 外的 status，或 question / status_history shape 不兼容。

处理：按 `schemas/lifeform-design-session.schema.json` 修正，并重新捕获 validation evidence。

## Carryover After 0.3

- Formal `validate-design-session` CLI。
- Hermes session export / smoke-check evidence。
- Production Hermes Runtime bridge。
- OpenClaw Adapter prototype。
- Full RuntimeInstanceSpec across multiple runtimes。
- `CaseRecord` schema / validation。
- Full event sourcing / audit system。
