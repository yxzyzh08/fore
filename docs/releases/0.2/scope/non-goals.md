# Forge 0.2 Draft Non-Goals

0.2 应选择一个 primary slice，不一次性实现所有 0.1 carryover。

## Product Non-Goals

- 不实现完整多用户 Cloud Service。
- 不实现 Web/TUI 产品界面，除非 human 明确把 0.2 scope 改为 UI slice。
- 不实现完整 marketplace、template catalog 或 lifeform sharing。

## Runtime Non-Goals

- 不实现完整 Runtime。
- 不把 Forge CLI 解释为 Runtime。
- 不把 Claude Code / Codex 作为一等 Runtime。
- 如果 0.2 选择 Runtime Result Ingestion，则不同时实现 OpenClaw Adapter prototype。

## Governance Non-Goals

- 不自动固化长期 Memory、Skill、ContextPack 或 template。
- 不绕过 human approval gate。
- 不把 runtime result record 当作 canonical LifeformSpec。

## Implementation Non-Goals

- 不要求生产级 audit/event-sourcing system。
- 不要求真实 Runtime credentials 或网络访问。
- 不要求 package / installer / release automation。