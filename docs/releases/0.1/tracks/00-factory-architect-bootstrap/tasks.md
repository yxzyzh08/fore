# Track 00 Tasks

## Product Definition

- [x] 明确 Factory Architect 在 0.1 的定位：内置设计角色 + bootstrap module + `LifeformDesignSession` 编排器。
- [x] 定义 Factory Architect 的输入、输出、边界和非目标。
- [x] 定义 Factory Architect 的最小提问框架：目标、用户、Workspace、Workflow、Skills、Memory、Runtime、治理规则、验收。
- [x] 定义 Factory Architect 何时必须停止并请求人类批准。

## LifeformDesignSession

- [x] 选择 `LifeformDesignSession` 的文件路径和格式。
- [x] 定义 session 字段：id、status、intent、questions、answers、decisions、draft_assets、approval_state、handoff。
- [x] 定义 session 可恢复规则：如何继续上次未完成设计。
- [x] 定义 session 与 release evidence / review disposition 的关系。

## Research-Dev Bootstrap

- [x] 使用 Factory Architect path 描述 `research-dev` Lifeform 的生成来源。
- [x] 补齐并验证 `research-dev` 的最小 charter、workflow、skills、workspace attachment 和 context pack。
- [x] 将 `research-dev` 的 unresolved decisions 放入 open questions 或 design session，而不是散落在 PRD。

## Governance

- [x] 定义 draft canonical assets 写入前的人类批准 gate。
- [x] 定义 Runtime Projection 覆盖前的 drift detection 和 approval gate。
- [x] 定义长期 Memory / Skill / template evolution 的 proposal / disposition 路径。
- [x] 定义 Workspace local instructions 与 Lifeform Policy 冲突时的 Conflict Report。

## Handoff

- [x] 将已稳定的 Factory Architect 决策回写到 PRD 或 concepts。
- [x] 将尚未实现的能力记录到 `handoff/carryover.md`。
- [x] 将验收证据登记到 `acceptance/evidence-index.md`。

## Remaining Track 00 Dependencies

- 无 0.1 remaining dependency。`research-dev` canonical assets 已通过 canonical asset validation gate；Runtime Projection drift detection / overwrite gate 已在 Track 02 Hermes Projection Contract 中补齐。
