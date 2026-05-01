# Forge 0.2 Non-Goals

0.2 已选择 Option A `Runtime Result Ingestion Sample` 作为 primary slice，不一次性实现所有 0.1 carryover。

## Product Non-Goals

- 不实现完整多用户 Cloud Service。
- 不实现 Web/TUI 产品界面。
- 不实现完整 marketplace、template catalog 或 lifeform sharing。
- 不实现交互式 `forge design <lifeform>` minimal CLI。

## Runtime Non-Goals

- 不实现完整 Runtime。
- 不实现真实 Hermes Runtime bridge。
- 不连接真实 Hermes production logs 或 Runtime credentials。
- 不把 Forge CLI 解释为 Runtime。
- 不把 Claude Code / Codex 作为一等 Runtime。
- 不同时实现 OpenClaw Adapter prototype。

## Governance Non-Goals

- 不自动固化长期 Memory、Skill、ContextPack 或 template。
- 不绕过 human approval gate。
- 不把 runtime result record 当作 canonical LifeformSpec。
- 不实现完整 Evolution Proposal Generator；0.2 只需要 sample proposal / disposition。

## Implementation Non-Goals

- 不要求生产级 audit/event-sourcing system。
- 不要求 result store、multi-run query、权限 UI 或 retention policy。
- 不要求真实 Runtime credentials 或网络访问。
- 不要求 package / installer / release automation。
