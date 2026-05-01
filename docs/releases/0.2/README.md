# Forge 0.2 Release Package

Forge `0.2` 是 0.1 自举闭环之后的下一次产品纵切。本目录已完成 human scope confirmation：0.2 primary slice 固定为 Option A `Runtime Result Ingestion Sample`。在 requirements review / disposition 完成前，0.2 仍处于 requirements baseline 收敛阶段。

## Draft Release Intent

0.2 应从 0.1 的最小控制平面继续前进：选择一个可验证纵切，让 Forge 不只是定义 / 验证 / 编译 `research-dev`，而是开始处理 Runtime 回流、第二 Runtime 兼容性、交互式设计入口或 Hermes projection 可运行性中的一个。

## Scope Confirmation Status

- Status：`human-scope-confirmed-pending-requirements-baseline`
- Human decision：已确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice。
- Current next gate：将 `scope/requirements.md` 从 draft 收敛为 stable `F0.2-*` baseline，并完成 requirements review / disposition。

## Navigation

- `brief.md`：0.2 draft 目标、候选主线和 milestone 方向。
- `scope/options.md`：已确认 Option A 的 scope options、取舍和 carryover 说明。
- `scope/requirements.md`：当前仍是 draft requirement baseline；下一阶段收敛为 stable `F0.2-*` IDs。
- `scope/prd-delta.md`：相对长期 PRD 和 0.1 的变化草案，已记录 Option A 决策。
- `scope/non-goals.md`：0.2 明确不做的事项。
- `scope/open-questions.md`：已记录 scope confirmation 的 resolved answers，剩余问题由 requirements baseline 阶段处理。
- `tracks/00-scope-confirmation/`：scope 确认与 release planning。
- `tracks/01-runtime-result-ingestion/`：confirmed primary slice：Runtime Result Ingestion Sample；当前仍是 implementation draft。
- `tracks/02-openclaw-adapter-prototype/`：carryover alternative：OpenClaw Adapter prototype。
- `tracks/03-forge-design-cli/`：carryover alternative：`forge design <lifeform>` minimal CLI。
- `acceptance/checklist.md`：scope confirmed 后的 draft acceptance model；下一阶段按 stable `F0.2-*` IDs 收敛。
- `acceptance/evidence-index.md`：scope confirmed 后的 evidence placeholders；下一阶段按 stable `F0.2-*` IDs 收敛。
- `handoff/canonical-doc-updates.md`：如 scope 确认后需回写长期文档，在这里追踪。
- `handoff/carryover.md`：未选入 0.2 的候选事项。
- `handoff/new-session-execution.md`：新会话执行交接，记录 human scope decision、下一阶段目标、验证链和禁止事项。
- `handoff/release-notes-draft.md`：发布说明草稿。

## Rule

0.2 release package 已完成 human scope confirmation，但在 requirements review / disposition 完成前，`scope/requirements.md` 仍不是最终 implementation baseline。下一步先完成 stable requirements baseline，再进入 Runtime Result Ingestion implementation。