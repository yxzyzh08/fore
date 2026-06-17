# Product Releases

`docs/releases/` 保存 Forge 每个产品版本的发布文档包。这里的版本是产品版本，例如 `0.1`、`0.2`、`0.3`，不是一次临时迭代的名称。

发布文档包回答：这个版本为什么发布、包含什么变化、如何验收、哪些长期事实需要回写到 canonical docs、哪些事项留给下一个版本。当前最新 draft 是 `docs/releases/0.4/`。

## Directory Pattern

```text
docs/releases/
  0.4/
    README.md
    brief.md
    scope/
      requirements.md
      prd-delta.md
      non-goals.md
      open-questions.md
    tracks/
      01-runtime-session-manager/
        brief.md
        tasks.md
        acceptance.md
        notes.md
      02-project-workflow-skill/
        brief.md
        tasks.md
        acceptance.md
        notes.md
      03-session-evidence-and-runbook/
        brief.md
        tasks.md
        acceptance.md
        notes.md
    acceptance/
      checklist.md
      evidence-index.md
    handoff/
      canonical-doc-updates.md
      carryover.md
      release-notes-draft.md
```

已发布的历史版本目录包括 `0.1`、`0.2`、`0.3`；新版本继续使用裸版本号目录，例如 `0.4`。

## Relationship to Other Docs

- `docs/prd/forge-prd.md`：长期产品事实源。
- `docs/concepts/`：长期概念、Spec 语义和 canonical model。
- `docs/architecture/`：长期架构边界和 Runtime Adapter 设计。
- `docs/releases/<version>/`：某个产品版本的发布范围、工作切片、验收证据和交接记录。
- `docs/reviews/`：唯一 review artifact / disposition 目录；release package 只通过 `acceptance/evidence-index.md` 引用相关 review，不建立版本内 reviews 目录。
- `docs/decisions/`：跨版本仍有效的产品或架构决策。

## Rules

- Release package 不复制整个项目文档目录，只记录本版本的控制信息和证据。
- 如果本版本改变长期产品事实，应回写 PRD、concept 或 architecture docs，并在 `handoff/canonical-doc-updates.md` 记录。
- 如果某个内容只服务于本版本计划、验收或复盘，应留在 `docs/releases/<version>/`。
- 每个版本目录使用裸版本号，如 `0.1`、`0.2`、`1.0`；不要使用 `v0.1` 或 `iteration-*` 作为目录名。
