# Forge 0.2 Release Package

Forge `0.2` 是 0.1 自举闭环之后的下一次产品纵切。本目录已完成 human scope confirmation：0.2 primary slice 固定为 Option A `Runtime Result Ingestion Sample`。当前 requirements baseline 已收敛为 stable `F0.2-*` IDs，requirements review / disposition 与 Runtime Result Ingestion implementation review / disposition 均已完成。Release status：released。

## Release Intent

0.2 从 0.1 的最小控制平面继续前进：证明 Forge 不只是定义 / 验证 / 编译 `research-dev`，也能把 Runtime output 归一化为受治理 record，并只通过 approval-gated proposal 影响长期资产。

## Scope Confirmation Status

- Status：`released`
- Human decision：已确认 Option A `Runtime Result Ingestion Sample` 为 0.2 primary slice。
- Current next gate：选择 0.3 / 下一 carryover slice。

## Navigation

- `brief.md`：0.2 目标、confirmed primary slice 和 milestone 方向。
- `scope/options.md`：已确认 Option A 的 scope options、取舍和 carryover 说明。
- `scope/requirements.md`：stable `F0.2-*` requirement baseline，是 0.2 版本需求源。
- `scope/prd-delta.md`：相对长期 PRD 和 0.1 的变化记录；不是独立需求源。
- `scope/non-goals.md`：0.2 明确不做的事项。
- `scope/open-questions.md`：已关闭 implementation blockers，剩余问题均为 non-blocking carryover / design direction。
- `tracks/00-scope-confirmation/`：scope 确认、requirements baseline 和 requirements review gate。
- `tracks/01-runtime-result-ingestion/`：confirmed primary slice：Runtime Result Ingestion Sample；implementation 和 review / disposition 已完成。
- `tracks/02-openclaw-adapter-prototype/`：carryover scaffold，OpenClaw Adapter prototype 不在 0.2 release gate 内。
- `tracks/03-forge-design-cli/`：carryover scaffold，`forge design <lifeform>` minimal CLI 不在 0.2 release gate 内。
- `acceptance/checklist.md`：按 stable `F0.2-*` IDs 追踪验收条件、验证方法、证据路径和状态。
- `acceptance/evidence-index.md`：按 stable `F0.2-*` IDs 追踪 baseline 与 implementation evidence。
- `handoff/canonical-doc-updates.md`：Runtime Result Ingestion implementation 后需要回写的长期文档。
- `handoff/carryover.md`：未选入 0.2 primary slice 的候选事项。
- `handoff/new-session-execution.md`：上一新会话执行交接，记录 human scope decision、第一阶段目标、验证链和禁止事项。
- `handoff/release-notes-draft.md`：0.2 release notes 源稿。
- `docs/release-notes/0.2.md`：面向版本发布的 release notes。
- `docs/runbooks/forge-0.2-release.md`：0.2 验证、发布和维护操作手册。

## Rule

0.2 release package 已完成 human scope confirmation、stable requirements baseline、requirements review / disposition、Runtime Result Ingestion implementation、implementation review / disposition、release notes 和 release runbook。下一步选择 0.3 或下一 carryover slice；不要把 0.2 release gate 继续扩大到 OpenClaw Adapter、`forge design` CLI 或真实 Hermes Runtime bridge。
