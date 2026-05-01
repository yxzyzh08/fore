# Forge 0.1 Acceptance Checklist

## Acceptance Model

本清单按 `docs/releases/0.1/scope/requirements.md` 中的稳定 requirement ID 追踪 0.1 release gate。每个验收项必须能连接到文件、命令输出、人工 review 或 disposition 证据；证据索引见 `docs/releases/0.1/acceptance/evidence-index.md`。

状态约定：

- `[ ]`：未完成或证据不足。
- `[x]`：已完成且 evidence index 有可追踪证据。
- `[~]`：部分完成，仍需补证据或实现。

审阅约定：

- 文档审阅默认由 maintainer 或 Claude Code read-only reviewer 执行，并在 `docs/reviews/` 或 evidence index 中留下结论。
- 最小通过条件必须能被复查：文件存在、字段/边界明确、无阻塞 open question、证据状态更新。
- `scripts/validate_scaffold.py` 只证明 scaffold 完整性；canonical asset validation 必须由 `forge validate research-dev --workspace forge` 或 0.1 等价命令证明。

## Requirement-Traceable Acceptance

| Status | Requirement | Acceptance condition | Verification method | Evidence |
| --- | --- | --- | --- | --- |
| [x] | `F0.1-REQ-1` | Factory Architect bootstrap module 的职责、输入、输出、边界、非目标和问题集已定义；`research-dev` bootstrap path 有示例。 | 文件审阅；最小通过 = track 00 三件套、concept doc 和 example session 无 blocking gap。 | `tracks/00-factory-architect-bootstrap/`、`docs/concepts/lifeform-design-session.md`、`examples/design-sessions/research-dev-bootstrap/session.yaml` |
| [x] | `F0.1-REQ-2` | `LifeformDesignSession` 最小记录格式已定义，且支持恢复、状态、决策、开放问题、draft references、approval refs 和 evidence refs。 | 文件审阅 + schema / example parse；最小通过 = `session.yaml` 字段、状态机、schema 和 example 存在。 | `docs/concepts/lifeform-design-session.md`、`schemas/lifeform-design-session.schema.json`、`examples/design-sessions/research-dev-bootstrap/session.yaml` |
| [x] | `F0.1-REQ-3` | `research-dev` Lifeform 最小 canonical assets 存在，并表达 charter、workflow、skill policy 和治理边界。 | 文件审阅 + canonical validation；最小通过 = 无顶层 `delegation_policy` / `communication_policy`，workflow actors/nodes 可解析。 | `lifeforms/research-dev/lifeform.yaml`、`python3 -m forge validate research-dev --workspace forge`、`tests/test_canonical_validation.py` |
| [x] | `F0.1-REQ-4` | Forge Workspace attachment 与 ContextPack 能表达项目上下文，且与 Lifeform identity 分离。 | 文件审阅 + canonical validation；最小通过 = workspace/context-pack/lifeform 三者 ID 互相一致。 | `workspaces/software/forge/workspace.yaml`、`workspaces/software/forge/context-pack.yaml`、`python3 -m forge validate research-dev --workspace forge` |
| [x] | `F0.1-REQ-5` | 核心 schema / semantic validation 覆盖必填字段、workflow references、workspace / context references。 | 命令输出；最小通过 = JSON Schema + semantic checks 均跑通，错误信息包含文件和字段/关系。 | `forge/validation.py`、`tests/test_canonical_validation.py`、`examples/validation-runs/2026-05-01-canonical-validation.txt` |
| [x] | `F0.1-REQ-6` | 本地 deterministic control-plane entry 能对 canonical assets 执行 schema + semantic validation，且不依赖网络或 Runtime。 | 命令输出；最小通过 = `forge validate research-dev --workspace forge` 或等价命令通过；`validate_scaffold.py` 仅为 scaffold evidence。 | `python3 -m forge validate research-dev --workspace forge`；`examples/validation-runs/2026-05-01-canonical-validation.txt`；`python3 scripts/validate_scaffold.py` scaffold-only |
| [x] | `F0.1-REQ-7` | Hermes Adapter 最小 compile output 已定义并生成，包含 `profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md`、`.forge/manifest.json`。 | 文件审阅 + compile output；最小通过 = 5 个可读 projection 文件 + manifest + generated marker。 | `forge/projection.py`、`python3 -m forge compile hermes research-dev --workspace forge --output examples/projections/hermes/research-dev`、`examples/projections/hermes/research-dev/`、`tests/test_hermes_projection.py` |
| [x] | `F0.1-REQ-8` | release package、review lifecycle、PRD / concepts / architecture / decisions 边界清楚，且无版本内 reviews 目录。 | 文件审阅 + scaffold validation；最小通过 = repo layout 与 release package 一致。 | `docs/releases/0.1/`、`docs/reviews/`、`python3 scripts/validate_scaffold.py` |
| [x] | `F0.1-XREQ-1` | Draft canonical assets、workspace projection 覆盖、长期 Memory / Skill / template 固化前有 approval / disposition 路径、最小字段、状态机衔接和 Conflict Report 示例。 | 文件审阅 + example disposition；最小通过 = 一份 canonical asset approval 示例、一份 conflict report 模板和 session 状态转换证据。 | `docs/concepts/lifeform-design-session.md`、`examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`、`examples/design-sessions/research-dev-bootstrap/conflict-report.md` |
| [x] | `F0.1-XREQ-2` | Forge / Runtime / Executor 边界在 release docs 和 architecture docs 中一致。 | 文件审阅；最小通过 = Forge/Hermes/OpenClaw/Executor 四类职责无冲突。 | `docs/architecture/runtime-adapters.md`、`scope/requirements.md` |
| [x] | `F0.1-XREQ-3` | Generated projection marker、manifest、source mapping、drift detection 原则已定义并有示例或 contract。 | 文件审阅 + example output；最小通过 = manifest 最小字段和 sample manifest 存在。 | `examples/projections/hermes/research-dev/.forge/manifest.json`、`tests/test_hermes_projection.py`、`python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` |
| [x] | `F0.1-XREQ-4` | progress / history / evidence discipline 已写入 executor instructions，并在本次任务中执行。 | 文件审阅；最小通过 = `AGENTS.md`、`CLAUDE.md` 和 progress files 同步。 | `AGENTS.md`、`CLAUDE.md`、`progress.md`、`progress-history.md` |

## Release Gate

0.1 release gate 需要满足：

- 所有 `F0.1-REQ-*` must-have requirements 达到 `[x]`。
- 所有 `F0.1-XREQ-*` cross-cutting requirements 达到 `[x]`。
- `F0.1-SHOULD-*` 可以未完成，但必须在 `handoff/carryover.md` 或 release notes 中记录去向。
- `F0.1-WONT-*` 不应被实现任务误纳入 0.1 release scope。

## Supporting Evidence

证据索引见 `docs/releases/0.1/acceptance/evidence-index.md`。当验收状态从 `[ ]` 或 `[~]` 改为 `[x]` 时，应同步更新 evidence index，并在 `Evidence Change Log` 追加状态变化原因。
