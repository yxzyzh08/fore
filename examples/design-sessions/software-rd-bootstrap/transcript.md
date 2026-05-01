# Software R&D Lifeform Design Session Transcript

## 2026-05-01 15:37

Human：做一个软件研发 AI 生命体，参考 `../dev-workflow-skills/` 流程进行开发的研发 AI 生命体；这是参考，沟通时候还可以调整。

Factory Architect 初步理解：

- 0.3 第一个 sample Lifeform 方向确定为“软件研发 AI Lifeform”。
- `../dev-workflow-skills/` 是参考流程，不是要原样复制成固定不可变流程。
- 该 Lifeform 应支持持续沟通：先形成初稿，再通过人类反馈调整 id、workspace、权限边界、workflow depth、Hermes handoff surface 和 learning/memory gate。
- 当前只保存 design-session 初稿，不创建 canonical `lifeforms/software-rd/lifeform.yaml`，因为 0.3 approval gate 要求 human 先确认 draft asset 范围。

## Reference Workflow Notes

从 `../dev-workflow-skills/` 提取的参考点：

- `workflow-router`：会话启动时读取项目状态、识别当前阶段、推荐下一步，但不直接执行阶段工作。
- `workflow-protocol`：重要产物写入磁盘；review / evidence / freeze / CR / progress update 有统一纪律；human gate 不应被跳过。
- `requirements-analyst`：先澄清目标、范围、非目标，再写需求基线。
- `acceptance-designer`：把需求转换成可机械验证的验收面。
- `system-architect`：在冻结需求和验收后定义架构边界、authority model 和下游导航层。
- `tech-lead`：把稳定上游基线拆成 release design、detail contract 和 implementation-ready tasks。
- `developer`：严格 TDD，RED-GREEN-REFACTOR；实现后进行 spec compliance review 和 code quality review。
- `test-engineer`：从 acceptance 和 detail design 出发做黑盒 E2E 计划与自动化。
- `delivery-qa`：执行 E2E、记录 run result、分析失败、路由修复、生成 final delivery summary。
- `completion-verifier`：阶段完成前检查文件和命令证据；证据不足则不得标记完成。

## 初始可调整方向

初稿曾建议 software-rd Lifeform 按任务风险选择流程深度：

- 小修小改：Task Contract + Inspect + TDD/验证 + Review + Deliver。
- release / feature：Requirements + Acceptance + Architecture/Design + TDD Implementation + E2E/Delivery QA + Completion Verification。
- 高风险变更：Security Audit、Doc Guardian、Git Manager、Completion Verifier 必须进入 gate。

## 2026-05-01 16:59

Human 确认 / 纠正：

1. `lifeform_id` 就用 `software-rd`。
2. 第一个 workspace 就用 Forge 仓库。
3. software-rd 对归属它管理的项目有完全权限，不希望逐项确认。
4. dev-workflow-skills 只需要强制保留“需求确认”环节；其他流程作为参考。
5. Hermes runtime surface 问题暂时没理解，需要进一步解释后再决策。

Factory Architect disposition：

- 已将 identity / workspace / authority / mandatory gate 写回 `session.yaml`。
- workspace 问题的含义：Forge 的 Lifeform 可以绑定不同项目 / 仓库 / 领域；本次 0.3 样例选择 Forge 仓库，未来同一个 software-rd Lifeform 可以被绑定到其他归属它管理的软件仓库。
- Hermes runtime surface 问题的含义：不是问“要不要 Hermes”，而是问 Hermes 中这个 Lifeform 如何呈现和恢复运行状态。需要在下一轮解释并选择。

## 当前待解释问题：Hermes Runtime Surface

候选解释：

1. 长期 profile：software-rd 是一个长期 Hermes profile，跨多个项目保持同一身份和通用习惯；每个项目再挂 workspace context。
2. Per-project session：每个项目一个 Hermes session / instance；Forge 仓库有自己的 software-rd 实例，其他项目另起实例，项目上下文隔离更强。
3. Per-task runtime instance：每个任务单独启动一个 Hermes runtime instance；最可回放、隔离最好，但连续记忆和长期协作感较弱。

下一轮建议：如果用户仍不确定，默认推荐 `per-project session`，因为它匹配“软件研发 Lifeform 管理归属项目”的心智模型，也更容易隔离不同项目的上下文和权限。

## 2026-05-01 17:16

Human 确认：同意推荐方案 2，Hermes runtime surface 采用 `per-project session`。

Factory Architect disposition：

- 将 `session.yaml` 中的 runtime surface 从 pending 更新为 `per_project_session`。
- 为 Forge workspace 生成 `software-rd-for-forge` 的 Hermes Runtime Instance handoff。
- 创建 draft canonical assets：`lifeforms/software-rd/lifeform.yaml` 与 `workspaces/software/forge/software-rd-context-pack.yaml`。
- 创建 approval record：`examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`，把 human 当前确认视为 0.3 sample draft assets 的 approval evidence。
- 保留 learning / memory gate 的后续细化问题；当前默认策略是 workspace memory 可按 per-project session 沉淀，长期 Lifeform memory / SkillSpec / template evolution 仍需 proposal / disposition。


## 2026-05-01 17:48

Human 确认：同意继续执行建议，包括提交当前 `software-rd` assets / Runtime handoff batch、解决 learning / memory gate，并推进 0.3 release finalization。

Factory Architect disposition：

- 已提交当前 batch：`4370e91 feat: add software-rd Hermes runtime handoff`。
- learning / memory gate 采用 `proposal_disposition` 默认策略。
- Hermes per-project session 可以 append-only 保存带 evidence 的 `workspace_session` memory。
- workspace ContextPack、Lifeform memory、SkillSpec、template 和 cross-workspace memory 必须通过 proposal / disposition 后才能修改长期 canonical assets。
