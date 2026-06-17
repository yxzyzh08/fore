# Forge Docs Index

## Product

- `docs/prd/forge-prd.md`：产品事实源，包含定位、问题、目标、需求、MVP、指标和开放问题。
- `docs/prd/forge-prd-claude-review.md`：Claude Code 对 PRD v0.2 的旧位置评审报告；后续评审材料应进入 `docs/reviews/`。

## Concepts

- `docs/concepts/lifeform-spec.md`：LifeformSpec 字段语义、charter、policy 和 Task Contract。
- `docs/concepts/lifeform-design-session.md`：LifeformDesignSession 字段、状态机、Factory Architect 问题集、approval record 和恢复规则。
- `docs/concepts/runtime-result-ingestion.md`：Runtime Result Ingestion、`RunRecord` lifecycle、proposal gate 和 validation-only boundary。
- `docs/concepts/runtime-session.md`：RuntimeSession metadata、本地 Hermes session lifecycle 和 project workflow skill boundary。
- `docs/concepts/workflow-spec.md`：task_workflow、service_workflow、actor、node、gate 和 validation expectations。
- `docs/concepts/skill-spec.md`：SkillSpec、SkillProposal、projection 和治理规则。
- `docs/concepts/context-pack.md`：ContextPack、WorkspaceDocumentationProfile、projection 和 drift detection。
- `docs/concepts/learning-and-evolution.md`：RunRecord、CaseRecord、Reflection 和 Evolution Proposal。

## Architecture

- `docs/architecture/runtime-adapters.md`：Hermes/OpenClaw Adapter、runtime bindings、Executor Context 和 result ingestion。
- `docs/architecture/repo-layout.md`：仓库目录职责和 generated assets 约定。

## Reviews and Releases

- `docs/reviews/`：重要文档的评审记录、评审提示词、外部评审报告和处理结论。
- `docs/reviews/prd/forge-prd/`：Forge PRD 的评审生命周期记录。
- `docs/releases/`：每个产品版本的发布文档包，记录版本目标、requirements、PRD delta、工作切片、验收证据和 handoff；review artifacts 统一保存在 `docs/reviews/`。
- `docs/releases/0.1/`：Forge 0.1 的当前发布文档包。
- `docs/releases/0.2/`：Forge 0.2 的 release package；Runtime Result Ingestion Sample 已发布。
- `docs/releases/0.3/`：Forge 0.3 Hermes-backed conversational Lifeform creation release package；`software-rd` 样例已具备 Hermes per-project handoff。
- `docs/releases/0.4/`：Forge 0.4 draft release package；目标是正式 `forge run` 本地 Hermes Runtime Session。
- `docs/release-notes/0.2.md`：Forge 0.2 release notes。

## Working Areas

- `docs/decisions/`：架构和产品决策记录。
- `docs/design/`：交互、CLI、TUI 或 UX 设计稿。
- `docs/specs/`：详细 schema/spec 设计。
- `docs/testing/`：验证策略和测试记录。
- `docs/runbooks/`：操作步骤和发布/维护手册。
- `docs/runbooks/forge-0.1-self-bootstrap.md`：0.1 自举开发操作手册。
- `docs/runbooks/forge-0.2-release.md`：0.2 Runtime Result Ingestion Sample 验证、发布和维护操作手册。
- `docs/runbooks/forge-0.4-runtime-session.md`：0.4 本地 Hermes Runtime Session 启动和维护操作手册。
