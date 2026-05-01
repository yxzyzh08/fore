# Claude Code Review Prompt: Forge 0.3 Scope Draft

你是 Forge 项目的独立 read-only reviewer。请只阅读文件，不要修改仓库。

## Product Context

Forge 是 AI 生命体工厂 / Control Plane。Hermes / OpenClaw 是 Runtime Engine。Claude Code / Codex 是 Runtime 可调用的 Executor，不是一等 Runtime。Forge canonical assets 包括 LifeformSpec、WorkflowSpec、SkillSpec、ContextPack、LifeformDesignSession、RunRecord 等。

0.1 已完成 LifeformDesignSession、canonical asset validation 和 Hermes projection。0.2 已完成 Runtime Result Ingestion Sample。Human 对 0.3 的明确方向是：不要把创建新 AI Lifeform 设计成一键生成；0.3 应支持 Forge 通过与人类持续沟通来创建生命体，且暂时只考虑 Hermes 作为 Runtime Instance。

## Files To Review

重点阅读：

- `docs/releases/0.3/README.md`
- `docs/releases/0.3/brief.md`
- `docs/releases/0.3/scope/requirements.md`
- `docs/releases/0.3/scope/options.md`
- `docs/releases/0.3/scope/non-goals.md`
- `docs/releases/0.3/scope/open-questions.md`
- `docs/releases/0.3/acceptance/checklist.md`
- `docs/releases/0.3/acceptance/evidence-index.md`
- `docs/releases/0.3/handoff/new-session-execution.md`
- `docs/releases/0.3/tracks/*/*.md`

可对照：

- `docs/prd/forge-prd.md`
- `docs/concepts/lifeform-design-session.md`
- `docs/architecture/runtime-adapters.md`
- `docs/releases/0.2/scope/options.md`
- `docs/releases/0.2/handoff/carryover.md`

## Review Criteria

请检查：

1. 0.3 是否正确响应 human correction：conversation-first，不是一键生成。
2. Hermes Runtime Instance scope 是否清楚；是否避免把 Forge 变成 Runtime/process manager。
3. Requirements 是否可验收、可实现、ID 稳定，且不和 0.1 / 0.2 冲突。
4. Acceptance / evidence / tracks / handoff 是否一致。
5. 是否遗漏了进入 implementation 前必须问 human 的阻塞问题。
6. 是否有 scope creep：OpenClaw、Web/TUI、production Hermes bridge、event sourcing 等是否被错误纳入 must-have。
7. 是否保留 human approval gate 与 Runtime / Executor 边界。

## Output Format

请用中文输出。Findings first，按严重程度排序。每条 finding 请包含：

- Severity：Blocking / Important / Minor
- File / line 或具体 section
- Finding
- Recommendation

最后给出 verdict：`READY_WITH_CHANGES`、`BLOCKED` 或 `PASS`。
