# Forge 0.1 Self-Bootstrap Runbook

## Purpose

本操作手册说明如何使用 Forge 0.1 继续自举开发 Forge 本仓库。0.1 的定位是最小可验证控制平面：用 canonical assets 定义 `research-dev` Lifeform，把它附着到 Forge Workspace，执行 validation，编译 Hermes projection，并用 review / disposition / progress 纪律收口。

0.1 不是完整 UI、完整 Runtime 或自动 Lifeform 生成器。它适合维护 Forge 自身、验证 canonical assets、生成 Hermes projection 样例，并为 0.2 之后的功能纵切提供治理基线。

## Quick Start

Inspect：

```bash
cd /home/cgs/github_projects/forge

git status --short --branch
```

Validate：

```bash
python3 scripts/validate_scaffold.py
python3 -m forge validate research-dev --workspace forge
python3 -m forge compile hermes research-dev --workspace forge
python3 -m forge validate-projection hermes build/hermes/research-dev
```

期望结果：

```text
Forge scaffold validation passed.
Canonical asset validation passed.
Hermes projection compiled to build/hermes/research-dev.
Hermes projection validation passed.
```

## 0.1 Assets

| Asset | Path | Role |
| --- | --- | --- |
| LifeformSpec | `lifeforms/research-dev/lifeform.yaml` | `research-dev` 的 canonical identity、charter、workflow 和 governance policy |
| Workspace attachment | `workspaces/software/forge/workspace.yaml` | Forge 本仓库作为 Workspace 的绑定记录 |
| ContextPack | `workspaces/software/forge/context-pack.yaml` | Forge Workspace 的项目上下文、约束和排除项 |
| Design session example | `examples/design-sessions/research-dev-bootstrap/session.yaml` | Factory Architect bootstrap 的可恢复设计记录样例 |
| Approval example | `examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml` | 长期资产变更 approval / disposition 样例 |
| Conflict report example | `examples/design-sessions/research-dev-bootstrap/conflict-report.md` | Workspace local rules 与 Lifeform Policy 冲突样例 |
| Hermes projection sample | `examples/projections/hermes/research-dev/` | 提交用于 review / docs / tests 的 Hermes projection 样例 |

## Command Reference

### Validate Scaffold

```bash
python3 scripts/validate_scaffold.py
```

用途：检查必备 docs、schemas、review artifacts、release package、examples 和 tests 是否存在，并解析 JSON Schema。

### Validate Canonical Assets

```bash
python3 -m forge validate research-dev --workspace forge
```

用途：检查 `research-dev` Lifeform、Forge Workspace 和 ContextPack 的 schema / semantic references。失败时应先修 canonical source，不要继续编译 projection。

### Compile Hermes Projection

```bash
python3 -m forge compile hermes research-dev --workspace forge
```

默认输出到：

```text
build/hermes/research-dev/
```

`build/` 是本地 build artifact，已被 `.gitignore` 忽略。

### Validate Build Projection

```bash
python3 -m forge validate-projection hermes build/hermes/research-dev
```

用途：检查 generated marker、manifest、runtime target、source checksum 和 output drift baseline。

### Regenerate Checked-In Sample Projection

只有当你明确要更新提交样例时才执行：

```bash
python3 -m forge compile hermes research-dev --workspace forge \
  --output examples/projections/hermes/research-dev
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
```

如果现有 projection 已 drift，先审阅变化；确认要覆盖后才使用：

```bash
python3 -m forge compile hermes research-dev --workspace forge \
  --output examples/projections/hermes/research-dev \
  --force
```

`--force` 表示人工已经完成 drift review，允许覆盖 projection。

## Standard Development Loop

每个 Forge 自举开发任务遵循这个顺序：

1. Task Contract：明确目标、范围、非目标、交付物、约束、验收标准。
2. Inspect：检查相关文件和 `git status`，避免覆盖人类或前序工作。
3. Execute：只做当前任务范围内的最小必要变更。
4. Self-Verify：运行 deterministic validation 和相关 tests。
5. Independent Review：重要任务运行 Claude Code read-only review，保存 prompt/report/disposition。
6. Progress：更新 `progress.md`，并向 `progress-history.md` 追加历史。
7. Commit：使用 git 提交，保持仓库可追踪。

推荐命令：

```bash
git status --short --branch
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge compile hermes research-dev --workspace forge
python3 -m forge validate-projection hermes build/hermes/research-dev
```

## Task Contract Template

```text
Task Contract:
- Goal: <本任务要完成什么>
- Scope: <会创建或修改哪些文件 / 能力>
- Non-goals: <明确不做什么>
- Deliverables: <交付物>
- Constraints: <release docs、review、approval、runtime boundary 等约束>
- Acceptance: <命令、review、evidence、progress 更新要求>
```

## Review Artifact Pattern

重要任务完成前应保存 Claude Code read-only review：

```text
docs/reviews/<scope>/<topic>/README.md
docs/reviews/<scope>/<topic>/<date>-claude-opus-4.7-review.prompt.md
docs/reviews/<scope>/<topic>/<date>-claude-opus-4.7-review.md
docs/reviews/<scope>/<topic>/<date>-disposition.md
```

规则：

- review artifact 只放在 `docs/reviews/`，不要放到 `docs/releases/<version>/reviews/`。
- disposition 需要逐条记录 accepted / rejected / deferred。
- accepted finding 要回写到 requirements、acceptance、evidence、docs 或代码。
- 如果无法运行 Claude Code review，必须在 `progress-history.md` 记录原因。

## Progress Discipline

只要修改 Forge 仓库文件，就必须更新：

```text
progress.md
progress-history.md
```

`progress.md` 是当前 dashboard，只写当前状态、阻塞、下一步、最新验证 / 评审。

`progress-history.md` 是 append-only 时间线，使用：

```text
- HH:MM actor: 完成事项、验证结果、review 结论、disposition 状态和下一步。
```

不要把长日志堆进 `progress.md`。

## Git Discipline

Forge 项目必须由 git 管理。每个任务完成后检查：

```bash
git status --short --branch
git diff --stat
```

提交前确认：

- `temp.md`、`build/`、`__pycache__/` 等人类临时文件或生成文件没有被纳入提交。
- review artifacts、progress 文件、release evidence 已同步。
- deterministic validation 已通过。

提交示例：

```bash
git add <changed-files>
git commit -m "docs: add Forge 0.1 self-bootstrap runbook"
```

## Common Failure Modes

### Canonical validation fails

先看 stderr 中的 file / field / reason。常见原因：

- workflow `start_node` 不存在。
- node `actor` 未在 `workflow_spec.actors` 中定义。
- node `next` 或 rule `then` 指向不存在的 node / end node。
- Workspace 与 ContextPack 的 `workspace_id` 或 `lifeform_id` 不一致。

修复 canonical source 后重新运行：

```bash
python3 -m forge validate research-dev --workspace forge
```

### Projection validation fails

常见原因：

- projection 文件缺 generated marker。
- `.forge/manifest.json` 损坏或 runtime target 不对。
- source checksum drift，说明 canonical source 已变。
- output baseline drift，说明 projection 被手工改过。

处理顺序：

1. 审阅 canonical source 和 projection diff。
2. 如需更新 projection，重新 compile。
3. 如需覆盖 drifted sample projection，使用 `--force` 并记录 review / disposition。

### Scaffold validation fails

说明 release/docs/review/scaffold 预期文件缺失或 JSON Schema 无法解析。先补齐文件或修 schema，再重新运行：

```bash
python3 scripts/validate_scaffold.py
```

## What 0.1 Is Good For

- 继续开发 Forge 本仓库。
- 维护 `research-dev` Lifeform 的 canonical definition。
- 验证 Lifeform / Workflow / Workspace / ContextPack 关系。
- 生成和审阅 Hermes projection。
- 建立 0.2 release package 和后续 release governance。

## What 0.1 Does Not Do

- 不提供完整 Web/TUI 产品界面。
- 不运行完整 Hermes / OpenClaw Runtime Instance。
- 不实现 OpenClaw Adapter prototype。
- 不自动生成任意 Lifeform。
- 不自动固化长期 Memory / Skill / template。
- 不把 Claude Code / Codex 当作一等 Runtime。

## Recommended 0.2 Entry

0.1 之后，优先把 0.2 scope 收敛到一个可验证纵切。候选方向：

1. Runtime Result Ingestion sample：把 Runtime session / trajectory / task result 归一化为受治理记录。
2. OpenClaw Adapter prototype：证明 Forge canonical assets 可以编译到第二个 Runtime。
3. `forge design <lifeform>` minimal CLI：把文件化 Factory Architect 流程产品化为最小交互入口。
4. Hermes runtime execution bridge：提高 projection 可直接运行程度。

当前 0.2 推荐主线见 `docs/releases/0.2/scope/options.md`。0.2 scope 确认前，应先创建 `docs/releases/0.2/` release package 草案，并由 human 确认主线。