# Forge 0.3 Scope Options

## Working Decision

Human 已明确 0.3 希望覆盖“通过和人类持续沟通来创建 AI Lifeform”，并暂时只考虑 Hermes 作为 Runtime Instance。推荐将 Option A 作为 0.3 primary slice，并在 requirements review 后稳定为 baseline。

## Option A: Hermes-backed Conversational Lifeform Design

目标：让 Forge 支持一个持续人机设计会话，从 human intent 逐步形成 draft Lifeform assets、approval record、Hermes projection 和 Hermes Runtime Instance handoff。

可能交付：

- `LifeformDesignSession` 0.3 语义扩展：turn log、question backlog、assumptions、decision snapshots、draft asset links、approval state。
- Conversational protocol：Factory Architect 在 Hermes Runtime Instance 中如何提问、何时暂停、何时生成 draft、何时请求 approval。
- Hermes Runtime Instance handoff：记录 profile/projection/session/toolsets/memory scope/resume rules，不把 Hermes instance 当 canonical source。
- Validation：本地 deterministic 校验 design session、draft assets、Hermes projection / instance handoff。
- 一个由人类确认的新 Lifeform sample，从 design session 到 Hermes projection 的证据链。

优点：

- 直接响应 Forge 的核心产品路径：人类持续沟通创建 Lifeform。
- 复用 0.1 `LifeformDesignSession` 和 0.2 `RunRecord`，形成连续产品故事。
- Hermes-only 降低范围，同时保持未来 OpenClaw 兼容边界。

风险：

- 容易被误解为一键生成命令；文档和验收必须反复强调 conversation-first。
- 如果过早接真实 Hermes runtime credentials，会破坏 deterministic release gate。
- 如果不定义 Runtime Instance handoff，就无法说明“使用 Hermes 运行这个生命体”到底差什么。

推荐：primary slice。

## Option B: Minimal `forge design` CLI Scaffold

目标：只做 `forge design <lifeform>` 的 session scaffold / resume / approval 文件创建。

优点：

- 容易实现，能快速改善体验。

风险：

- 容易违背 human direction，被误读为“一条命令生成生命体”。
- 不能回答 Hermes Runtime Instance 缺口。
- 不足以证明持续沟通和治理闭环。

Disposition：不作为 0.3 primary；可作为 Option A 的辅助工具，但不得成为产品主线。

## Option C: Real Hermes Runtime Bridge

目标：让 Forge 直接启动 / 管理 Hermes Runtime Instance，并读取真实 session export。

优点：

- 更接近真实运行。

风险：

- 可能依赖本机 Hermes 配置、凭据、gateway、session store 和 provider 状态。
- 容易把 Forge 扩成 Runtime 管理器。
- 难以保持 release gate deterministic。

Disposition：0.3 可定义 handoff / smoke check，但不实现完整 bridge。

## Option D: OpenClaw Adapter Prototype

目标：实现 OpenClaw projection。

Disposition：继续 carryover。0.3 只承诺 Hermes Runtime Instance；OpenClaw-compatible 保留在 canonical model 里。
