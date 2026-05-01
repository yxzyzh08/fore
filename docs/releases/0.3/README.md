# Forge 0.3 Release Package

Forge `0.3` 是 0.2 Runtime Result Ingestion 之后的下一次产品纵切。Human direction 已明确：0.3 不追求一条命令生成新生命体，而是支持 Forge 通过与人类持续沟通来创建、审阅、批准并运行一个新的 AI Lifeform；0.3 暂时只考虑 Hermes 作为 Lifeform Runtime Instance。

## Release Intent

0.3 的核心问题是：怎样把“人类持续访谈 + 设计决策 + draft assets + approval + Hermes Runtime Instance”串成可恢复、可验证、可审阅的产品路径。

```text
Human intent
  -> LifeformDesignSession
  -> iterative questions / answers / decisions
  -> draft LifeformSpec / Workspace / ContextPack
  -> human approval / disposition
  -> Hermes Runtime Projection
  -> Hermes Runtime Instance handoff
  -> RunRecord feedback for future evolution
```

## Scope Status

- Status：`implementation-validated`
- Human direction：0.3 应覆盖持续人机沟通创建 Lifeform；不要把它设计成一键生成生命体。
- Runtime decision for 0.3：Hermes-only Runtime Instance；OpenClaw 保持兼容方向但不进入 0.3 release gate。
- Review status：0.3 scope draft read-only review `READY_WITH_CHANGES`，disposition 已处理 blocking boundary ambiguity。
- Current next gate：`software-rd` sample 已完成 implementation validation；id、Forge workspace、owned-project authority、mandatory requirements-confirmation gate、Hermes per-project session 和 learning/memory gate 均已确认；draft canonical assets、approval record、Hermes projection、Runtime Instance handoff、review/disposition 和 captured validation 已生成。

## Navigation

- `brief.md`：0.3 目标、建议 primary slice 和边界。
- `scope/options.md`：0.3 scope options 与工作选择。
- `scope/requirements.md`：draft `F0.3-*` requirement baseline。
- `scope/prd-delta.md`：相对 PRD、0.1、0.2 的变化记录；不是独立需求源。
- `scope/non-goals.md`：0.3 明确不做的事项。
- `scope/open-questions.md`：需要 human / implementation 决策的问题。
- `tracks/00-scope-confirmation/`：scope 确认、requirements baseline 和 review gate。
- `tracks/01-conversational-design-session/`：持续人机沟通与 `LifeformDesignSession` 升级。
- `tracks/02-hermes-runtime-instance/`：Hermes Runtime Instance handoff / manifest / validation。
- `tracks/03-draft-asset-approval/`：draft assets、approval record、canonical application 和 evidence。
- `acceptance/checklist.md`：按 `F0.3-*` IDs 追踪验收。
- `acceptance/evidence-index.md`：按 `F0.3-*` IDs 追踪证据。
- `handoff/canonical-doc-updates.md`：0.3 implementation 需要回写的长期文档。
- `handoff/carryover.md`：0.3 不覆盖的候选能力。
- `handoff/new-session-execution.md`：下一实现会话交接。
- `handoff/release-notes-draft.md`：0.3 release notes 草稿。

## Rule

0.3 的产品方向是“conversation-first lifeform creation”。任何 CLI、validator 或 scaffold 只能服务于持续设计会话、审阅和验证；不能被描述为替代人类沟通的一键生成生命体。
