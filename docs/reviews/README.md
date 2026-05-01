# Document Reviews

`docs/reviews/` 保存对重要文档的评审记录、评审提示词、外部评审报告和处理结论。

## Directory Pattern

```text
docs/reviews/
  prd/
    forge-prd/
      2026-04-30-claude-review.md
      2026-04-30-claude-review.prompt.md
      2026-04-30-disposition.md
  concepts/
    workflow-spec/
      YYYY-MM-DD-review.md
      YYYY-MM-DD-disposition.md
```

## Rules

- 被评审文档仍保存在原目录，例如 `docs/prd/forge-prd.md`。
- 评审材料不和被评审文档混放，避免 PRD / concept doc 目录被 review artifacts 淹没。
- 每次外部或 AI 评审至少应保留 review report；如果产生行动项，应增加 disposition 文件说明认可、拒绝和执行情况。
- Review report 可以保留原始问题和建议；canonical 决策应沉淀到被评审文档、`docs/decisions/` 或后续 iteration docs。

## File Naming

- `YYYY-MM-DD-<reviewer>-review.md`
- `YYYY-MM-DD-<reviewer>-review.prompt.md`
- `YYYY-MM-DD-disposition.md`

`disposition` 用于回答：哪些建议被接受、哪些被拒绝、理由是什么、修改落到哪些文件。
