# Forge 0.2 Release Package

Forge `0.2` 是 0.1 自举闭环之后的下一次产品纵切。本目录是 scope confirmation 草案；在 human 确认主线前，不把任何候选能力视为 committed release gate。

## Draft Release Intent

0.2 应从 0.1 的最小控制平面继续前进：选择一个可验证纵切，让 Forge 不只是定义 / 验证 / 编译 `research-dev`，而是开始处理 Runtime 回流、第二 Runtime 兼容性、交互式设计入口或 Hermes projection 可运行性中的一个。

## Scope Confirmation Status

- Status：`awaiting-human-scope-confirmation`
- Current recommendation：优先选择 `Runtime Result Ingestion sample`，因为它直接补上 Forge 生命周期中“运行结果如何回到治理层”的闭环。
- Human decision needed：在 `scope/options.md` 的候选主线中选择一个 primary slice，或给出新的 0.2 主线。

## Navigation

- `brief.md`：0.2 draft 目标、候选主线和 milestone 方向。
- `scope/options.md`：待确认 scope 选项、取舍、推荐顺序。
- `scope/requirements.md`：确认前的 draft requirement baseline，使用 `F0.2-*` 临时 ID。
- `scope/prd-delta.md`：相对长期 PRD 和 0.1 的变化草案。
- `scope/non-goals.md`：0.2 草案明确不做的事项。
- `scope/open-questions.md`：human scope confirmation 前必须回答的问题。
- `tracks/00-scope-confirmation/`：scope 确认与 release planning。
- `tracks/01-runtime-result-ingestion/`：候选 primary slice：Runtime Result Ingestion sample。
- `tracks/02-openclaw-adapter-prototype/`：候选 alternative：OpenClaw Adapter prototype。
- `tracks/03-forge-design-cli/`：候选 alternative：`forge design <lifeform>` minimal CLI。
- `acceptance/checklist.md`：确认前的 draft acceptance model。
- `acceptance/evidence-index.md`：确认前的 evidence placeholders。
- `handoff/canonical-doc-updates.md`：如 scope 确认后需回写长期文档，在这里追踪。
- `handoff/carryover.md`：未选入 0.2 的候选事项。
- `handoff/release-notes-draft.md`：发布说明草稿。

## Rule

0.2 release package 在 human 确认 scope 前只承担规划和对齐功能。确认后，`scope/requirements.md` 才成为 0.2 版本需求基线。