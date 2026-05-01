# Forge 0.2 Acceptance Checklist

## Acceptance Model

本清单按 `docs/releases/0.2/scope/requirements.md` 中的 stable `F0.2-*` requirement ID 追踪 0.2 release gate。当前阶段已完成 human scope confirmation、stable requirements baseline、Runtime Result Ingestion implementation、review / disposition、release notes 和 release runbook；0.2 release status 为 released。

状态约定：

- `[ ]`：未完成或 implementation evidence 不足。
- `[x]`：已完成且 evidence index 有可追踪证据。
- `[~]`：baseline 已定义或部分证据存在，但 release gate implementation evidence 尚未完成。

## Baseline Gate

| Status | Gate | Acceptance condition | Verification method | Evidence |
| --- | --- | --- | --- | --- |
| [x] | Human scope confirmation | Human 已确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice。 | release docs review | `docs/releases/0.2/handoff/new-session-execution.md` |
| [x] | Stable requirements baseline | `scope/requirements.md` 不再是 draft，`F0.2-*` IDs 稳定且可追踪。 | file review | `docs/releases/0.2/scope/requirements.md` |
| [x] | Requirements review / disposition | Claude Code read-only requirements review report 和 disposition 已保存，并处理 accepted findings。 | review artifact + disposition | `docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-requirements/2026-05-01-disposition.md` |
| [x] | Release notes / runbook | 0.2 release notes 和 release runbook 已保存。 | file review | `docs/release-notes/0.2.md`、`docs/runbooks/forge-0.2-release.md` |

## Requirement-Traceable Acceptance

| Status | Requirement | Acceptance condition | Verification method | Evidence |
| --- | --- | --- | --- | --- |
| [x] | `F0.2-REQ-1` | Runtime Result Ingestion concept 已定义；`RunRecord` 是 0.2 Must Have，`CaseRecord` 仅为 future direction；record 不被误认为 canonical source。 | 文件审阅 + implementation tests + review disposition | `docs/concepts/runtime-result-ingestion.md` |
| [x] | `F0.2-REQ-2` | `RunRecord` schema 和 `research-dev` sample runtime result 存在、可解析，并包含 required provenance / output / proposal fields。 | JSON Schema parse + example validation | `schemas/run-record.schema.json`、`examples/runtime-results/hermes/research-dev/run-record.json` |
| [x] | `F0.2-REQ-3` | `python3 -m forge validate-result <path>` 本地可运行，校验 schema、lifeform/workspace/projection refs 和 provenance mismatch，并提供可复查 failure output。 | CLI output + unit tests | `forge/result_ingestion.py`、`forge/__main__.py`、`tests/test_runtime_result_ingestion.py`、`examples/validation-runs/2026-05-01-runtime-result-ingestion.txt` |
| [x] | `F0.2-REQ-4` | Runtime result 到 evolution proposal 的 proposal / disposition 示例存在，且不会自动固化长期资产。 | 文件审阅 + validation negative tests | `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`、`examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml` |
| [x] | `F0.2-REQ-5` | 0.2 acceptance、evidence、review、disposition、progress 和 scaffold validator 形成可复查 release lifecycle。 | scaffold validation + review artifacts + progress files | `docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-claude-opus-4.7-review.md`、`docs/reviews/release/0.2-runtime-result-ingestion/2026-05-01-disposition.md` |
| [x] | `F0.2-XREQ-1` | Forge / Runtime / Executor 边界在 requirements、acceptance、evidence 和 implementation docs 中一致。 | 文件审阅 + review disposition | `docs/concepts/runtime-result-ingestion.md`、`examples/runtime-results/hermes/research-dev/run-record.json` |
| [x] | `F0.2-XREQ-2` | Runtime result 只能提出 approval-gated proposal，不自动写入 Memory / Skill / ContextPack / template。 | 文件审阅 + proposal/disposition example + negative tests | `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml`、`examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml`、`tests/test_runtime_result_ingestion.py` |
| [x] | `F0.2-XREQ-3` | 0.2 新增 runtime result validation gate 本地 deterministic 可运行。 | CLI output + tests + captured validation run | `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` captured in `examples/validation-runs/2026-05-01-runtime-result-ingestion.txt` |
| [x] | `F0.2-XREQ-4` | Requirements baseline 和 implementation 均有 review/disposition/progress/evidence 闭环。 | review artifacts + progress files + scaffold validation | Requirements review 和 implementation review / disposition complete |

## Release Gate

0.2 release gate 需要满足：

- 所有 `F0.2-REQ-*` must-have requirements 达到 `[x]`。
- 所有 `F0.2-XREQ-*` cross-cutting requirements 达到 `[x]`。
- `F0.2-SHOULD-*` 可以未完成，但必须在 `handoff/carryover.md` 或 release notes 中记录去向。
- `F0.2-WONT-*` 不应被实现任务误纳入 0.2 release scope。

## Supporting Evidence

证据索引见 `docs/releases/0.2/acceptance/evidence-index.md`。当验收状态从 `[ ]` 或 `[~]` 改为 `[x]` 时，应同步更新 evidence index，并在 `Evidence Change Log` 追加状态变化原因。
