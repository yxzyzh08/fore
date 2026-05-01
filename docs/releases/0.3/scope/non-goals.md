# Forge 0.3 Non-Goals

0.3 聚焦 Hermes-backed conversational Lifeform creation，不扩成通用 Runtime platform 或一键生命体生成器。

## Product Non-Goals

- 不提供一条命令自动生成完整 AI Lifeform。
- 不实现 Web/TUI 产品界面。
- 不实现 template marketplace、lifeform sharing 或多用户 Cloud Service。
- 不把 Factory Architect 产品化为独立对外 Lifeform；0.3 只要求 Hermes-backed design workflow 可用。

## Runtime Non-Goals

- 不实现 OpenClaw Adapter。
- 不把 Forge CLI 当成 Runtime。
- 不把 Claude Code / Codex 作为一等 Runtime。
- 不要求 Forge 直接管理 Hermes provider credentials、gateway、daemon 或 production session store。
- 不要求真实 Hermes Runtime bridge 成为 release gate；Hermes instance handoff / optional smoke check 足够。

## Governance Non-Goals

- 不绕过 human approval gate。
- 不把 conversation transcript 直接当作 canonical LifeformSpec。
- 不让 Runtime output 或 Executor output 自动写入长期 Memory、Skill、ContextPack 或 template。
- 不实现完整 Evolution Proposal Generator；只要求 design-session approval 与 0.2 RunRecord proposal boundary 可衔接。

## Implementation Non-Goals

- 不实现完整 event sourcing / audit system。
- 不实现 result store、batch ingestion、query、retention policy 或 audit UI。
- 不要求网络访问或 Runtime credentials 才能通过 deterministic release validation。
