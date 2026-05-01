# Forge 0.3 Release Brief

## Goal

把 0.1 的文件化 `LifeformDesignSession` 和 0.2 的 `RunRecord` 回流能力，推进为一个 Hermes-first 的持续设计闭环：Forge 通过与人类多轮沟通创建一个新的 AI Lifeform，并把设计过程、审批、Hermes Runtime Instance handoff 和后续运行反馈都纳入治理。

## Recommended Primary Slice

0.3 推荐 primary slice：`Hermes-backed Conversational Lifeform Design`。

这不是一条 `forge design <lifeform>` 生成命令。0.3 应定义 Hermes-backed Factory Architect 持续访谈协议，并通过 deterministic local validation、design-session evidence、Hermes projection 和 Runtime Instance handoff 来证明路径成立；实际启动、托管或连接 Hermes 进程不属于 release gate。

## Why This Follows 0.2

- 0.1 已证明：Forge 能用 `LifeformDesignSession`、schema validation 和 Hermes projection 定义 `research-dev`。
- 0.2 已证明：Runtime output 可以通过 `RunRecord` 回到 Forge governance，而不会自动修改长期资产。
- 0.3 应补上中间的人机协作创建路径：如何从“我想要一个生命体”持续沟通到“可运行、可审阅、可回滚的 Hermes Lifeform Runtime Instance”。

## End-to-End Path

```text
Human asks for a new AI Lifeform
  -> Forge creates or resumes a LifeformDesignSession
  -> Hermes-backed Factory Architect asks focused questions
  -> Session records answers, assumptions, decisions and open questions
  -> Forge drafts LifeformSpec / WorkspaceAttachment / ContextPack
  -> Human reviews and approves or defers
  -> Forge validates canonical assets
  -> Forge compiles Hermes projection
  -> Forge records a Hermes Runtime Instance handoff
  -> Future runtime outputs become RunRecord evidence
```

## What 0.3 Must Make Clear

- 持续沟通是产品路径；CLI 只是 scaffold / validation / handoff 工具。
- 设计会话必须可恢复，不依赖单次聊天上下文。
- Draft canonical assets 进入长期 source 前必须有人类 approval / disposition。
- Hermes 是 0.3 唯一 Runtime Instance target；但 Forge Core 仍保持 runtime-agnostic。
- Hermes Runtime Instance 是运行中的生命体实例，不是 Forge canonical source。
- Runtime output 回流时继续使用 0.2 的 `RunRecord` / proposal / disposition 边界。

## Boundary

0.3 不做 OpenClaw Adapter、不做完整 Web/TUI、不做真实多用户 Runtime orchestration、不做生产级 event sourcing，也不把 Claude Code / Codex 变成 Runtime。
