# Forge 0.1 Release Brief

## Goal

把 Forge 从产品定义推进到最小可验证控制平面：以 Factory Architect 驱动 `LifeformDesignSession`，把人的意图转化为可审阅、可验证、可编译到 Hermes 的 canonical assets，并用 `research-dev` 管理 Forge 本仓库作为第一个真实自举样例。

```text
Intent
  -> Factory Architect
  -> LifeformDesignSession
  -> Draft canonical assets
  -> Human approval
  -> Validate
  -> Hermes compile
  -> Review generated projection
```

## Scope

- 冻结 0.1 requirements document：`scope/requirements.md`。
- 定义 Factory Architect bootstrap module：角色、职责、输入、输出、边界和验收。
- 定义 `LifeformDesignSession` 的最小记录格式：目标、澄清问题、设计决策、draft assets、approval state。
- 完善 `LifeformSpec` / `WorkflowSpec` / `SkillSpec` / `ContextPack` schema 的核心校验。
- 让 `lifeforms/research-dev/lifeform.yaml` 通过 schema + semantic validation。
- 创建 Forge workspace attachment 和 ContextPack。
- 产品化本地 deterministic control-plane 入口：`forge validate research-dev --workspace forge` 或 0.1 等价命令。
- 设计并实现 Hermes Adapter 的最小 compile output。
- 明确 generated projection 的 marker、manifest、drift detection 和 human approval gate。
- 保持文档生命周期：canonical docs、review artifacts、release package、handoff records 分层清楚。

## Milestones

1. 0.1 requirements document 完成并进入 release package（`F0.1-REQ-8`、`F0.1-XREQ-4`）。
2. Factory Architect bootstrap track 完成需求和验收定义（`F0.1-REQ-1`、`F0.1-XREQ-1`）。
3. `LifeformDesignSession` 最小记录格式完成并可恢复（`F0.1-REQ-2`、`F0.1-XREQ-1`）。
4. `research-dev` Lifeform 与 Forge Workspace ContextPack 能表达最小自举场景（`F0.1-REQ-3`、`F0.1-REQ-4`）。
5. Schema + semantic validation 可以校验现有示例与核心引用关系（`F0.1-REQ-5`、`F0.1-REQ-6`）。
6. 本地 control-plane validation 入口可用（`F0.1-REQ-6`、`F0.1-XREQ-2`）。
7. Hermes Adapter 最小输出可生成并可人工审阅（`F0.1-REQ-7`、`F0.1-XREQ-3`）。
8. Human approval / disposition 路径覆盖长期资产变更（`F0.1-XREQ-1`）。
9. 0.1 acceptance checklist 完成并索引证据（`F0.1-XREQ-4`）。

## Boundary

- Forge CLI / library 是本地控制平面，不是 Runtime。
- Hermes / OpenClaw 是 Runtime Engine，运行 Forge 编译出的 Runtime Projection。
- Claude Code / Codex 是 Executor，被 Runtime 或开发者调用，不是一等 Runtime。
- Runtime Projection 默认是 build artifact，不是 canonical source。
