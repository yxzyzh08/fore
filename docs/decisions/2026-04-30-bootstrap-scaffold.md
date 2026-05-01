# Bootstrap Minimal Scaffold Decision

**日期:** 2026-04-30  
**状态:** Accepted  
**相关 Lifeform:** `research-dev`  
**相关 Workspace:** `forge`

## Task Contract

```yaml
goal: 为 Forge 自举创建最小可维护项目脚手架
scope:
  - 顶层项目上下文文件
  - 进展与变更记录文件
  - docs/index 与必备 docs 子目录 placeholder
  - schemas 草案文件
  - research-dev Lifeform 草案
  - forge Workspace Attachment 与 ContextPack 草案
  - scaffold validation script
non_goals:
  - 不实现完整 CLI
  - 不实现完整 Runtime Adapter
  - 不生成真实 Hermes/OpenClaw projection
  - 不创建 docs/requirements/，因为当前尚不需要独立需求追踪
constraints:
  - 不覆盖已有 PRD、concept docs、architecture docs
  - 正文使用中文，专业术语和字段名可用 English
  - Claude Code / Codex 只作为 Executor，不作为 Runtime
acceptance_criteria:
  - 必备目录和占位文件存在
  - JSON schema 文件可被 Python json 模块解析
  - `scripts/validate_scaffold.py` 能通过
  - README 指向主要文档入口
```

## Decision

接受最小脚手架方案。当前阶段优先建立清晰目录、上下文投影、示例 Lifeform 与基础 schema；不提前实现完整 CLI 或 Runtime Adapter。

## Rationale

Forge 自举阶段最需要的是稳定事实源和可持续工作流。先建立最小脚手架可以让后续任务在相同文档结构、相同 Lifeform/Workspace 边界和相同验证入口下迭代。
