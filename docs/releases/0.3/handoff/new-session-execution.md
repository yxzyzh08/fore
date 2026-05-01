# Forge 0.3 New Session Execution Handoff

## Task Contract

Goal：把 0.3 scope draft 稳定为 requirements baseline，并实现 Hermes-backed conversational Lifeform creation 的最小纵切。

Scope：

1. 完成 requirements review / disposition。
2. 更新 `LifeformDesignSession` concept / schema，使其支持持续人机沟通。
3. 实现 deterministic validation for conversational design sessions。
4. 请 human 确认第一个 0.3 sample Lifeform 的 id、目标和 workspace。
5. 保存 sample design session、draft assets、approval/disposition。
6. 编译并验证 Hermes projection。
7. 产出 Hermes Runtime Instance handoff。
8. 保存 captured validation run、review artifacts、disposition 和 progress 更新。

Non-goals：

- 不做一键生成生命体。
- 不做 OpenClaw Adapter。
- 不做 production Hermes Runtime bridge。
- 不做 Web/TUI。
- 不绕过 human approval gate。

Constraints：

- 正文中文，字段名 / 命令 / schema 可用 English。
- 0.3 docs 必须位于 `docs/releases/0.3/`。
- Review artifacts 必须位于 `docs/reviews/`。
- Hermes 是 0.3 唯一 Runtime Instance target，但 Forge Core 仍保持 runtime-agnostic。
- Deterministic validation 不依赖网络、Runtime credentials 或 production logs。

Recommended first commands：

```bash
git status --short --branch
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
```

## First Implementation Question For Human

在创建 sample Lifeform 之前，先问 human：0.3 要用哪个新 Lifeform 作为样例？需要确认：`lifeform_id`、人类展示名、目标用户、workspace、Hermes runtime surface 和明确不做的边界。
