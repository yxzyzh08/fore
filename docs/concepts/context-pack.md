# ContextPack

`ContextPack` 是 Workspace 专属上下文包。它是 Forge 的 canonical 输入，用于生成 Runtime、Executor 和 Workspace 侧可读的上下文文件。

## Lifeform and Workspace

一个 Lifeform 可以附着到多个 Workspace。Lifeform 定义长期稳定；Workspace 承载项目、书籍、客户或业务场景的本地上下文。

```text
Lifeform: research-dev
  Workspace: forge repo
    ContextPack: AGENTS.md / CLAUDE.md / progress.md / docs/ / project rules
  Workspace: hermes-agent repo
    ContextPack: AGENTS.md / CLAUDE.md / progress.md / docs/ / repo conventions

Lifeform: novelist
  Workspace: novel-a
    ContextPack: bible / characters / timeline / style notes / progress.md
  Workspace: novel-b
    ContextPack: bible / characters / timeline / style notes / progress.md
```

`ContextPack` 与生成文件的关系：

```text
ContextPack = canonical source
  -> AGENTS.md
  -> CLAUDE.md
  -> .agents/skills/*.md
  -> .claude/skills/*.md
  -> MEMORY.md / memory_seed.md
  -> docs/ and progress files
```

`AGENTS.md`、`CLAUDE.md`、`.agents/skills/`、`.claude/skills/`、`MEMORY.md`、`docs/` 等都是 projection 或 workspace view，不是 canonical source。Forge 覆盖、合并或删除本地手工文件前必须请求用户批准。

## WorkspaceDocumentationProfile

同类型软件项目应使用一致的文档结构。软件项目默认 profile 示例：

```yaml
workspace_documentation_profile:
  id: software-project-default
  applies_to: software_repo
  strict_consistency: true
  empty_dir_policy: create_readme_placeholder
  required_files:
    - README.md
    - AGENTS.md
    - CLAUDE.md
    - progress.md
    - progress-history.md
    - CHANGELOG.md
    - docs/index.md
  conditional_files:
    - docs/roadmap.md
  required_dirs:
    - docs/prd/
    - docs/architecture/
    - docs/design/
    - docs/specs/
    - docs/decisions/
    - docs/research/
    - docs/testing/
    - docs/runbooks/
    - docs/release-notes/
    - docs/archive/
  conditional_dirs:
    - docs/requirements/
    - docs/api/
    - docs/deployment/
    - docs/security/
    - docs/data-model/
    - docs/migrations/
    - docs/integrations/
  executor_skill_dirs:
    - .agents/skills/
    - .claude/skills/
```

## Documentation Boundaries

- `progress.md`：当前状态、正在推进的目标、近期决策、阻塞项和下一步。
- `progress-history.md`：按时间追加的进展历史、重要变更、阶段性结论和被放弃方案。
- `CHANGELOG.md`：面向版本发布和外部使用者，记录用户可见变更、Breaking Changes、迁移说明和修复。
- `docs/prd/`：默认产品事实源，承载产品意图、用户问题、目标用户、范围、成功指标、关键需求、验收标准和重要产品决策。
- `docs/requirements/`：可选；需要独立需求追踪、非功能需求、接口约束或追踪矩阵时启用。

默认保留 `docs/prd/`，不强制同时创建 `docs/requirements/`。这能降低早期个人项目的维护成本，避免 PRD 和需求文档重复维护后产生 drift。


## Workspace Attachment Direction

0.1 只实现 Forge 本仓库样例，但设计必须保留一个 Lifeform 附着多个 Workspace 的方向：

```yaml
workspace_attachment:
  id: forge-repo-attachment
  lifeform_id: research-dev
  workspace_id: forge
  context_pack_id: forge-repo-context
  status: active
  local_instruction_priority: higher_than_lifeform_policy
  projection_targets:
    - AGENTS.md
    - CLAUDE.md
    - build/hermes/research-dev/
```

同一 `research-dev` Lifeform 后续可以附着到 `hermes-agent`、`openclaw` 或其他软件仓库。每个 Workspace 有自己的 ContextPack、local instructions、progress files 和 generated projection，不能把项目事实提升为 Lifeform-level identity。

## Suggested ContextPack Fields

```yaml
context_pack:
  id: forge-repo-context
  workspace_id: forge
  lifeform_id: research-dev
  version: 0.1.0
  workspace_type: software_repo
  source_paths:
    - README.md
    - docs/
    - progress.md
  generated_targets:
    - AGENTS.md
    - CLAUDE.md
    - .agents/skills/
    - .claude/skills/
  documentation_profile: software-project-default
  memory_scope: workspace
  drift_detection:
    enabled: true
    marker_strategy: frontmatter_source_ref
```

## Conflict Handling

当 Lifeform Policy 与项目本地 `AGENTS.md`、`CLAUDE.md` 或用户手工规则冲突时，Forge 不应静默覆盖。推荐流程：

1. 识别冲突来源、冲突字段和影响范围。
2. 生成 diff 与解释。
3. 请求人类选择保留本地规则、更新 canonical ContextPack、或生成 workspace override。
4. 记录决策到 ContextPack changelog 或 Workspace Attachment metadata。

## Drift Detection

生成文件应尽量带有来源标记，例如 source id、version、checksum 或 frontmatter。Forge 检测到 drift 时应区分：

- generated file 未修改，可以安全重生成。
- generated file 有本地修改，需要 diff 和审批。
- canonical ContextPack 变更，需要重新投影。
- projection 已删除，需要询问是否恢复或接受删除。
