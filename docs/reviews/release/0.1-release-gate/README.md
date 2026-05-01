# Forge 0.1 Release Gate Review

本目录保存 0.1 release gate sweep 的 read-only review prompt、review report 和 disposition。

## Artifacts

- `2026-05-01-claude-opus-4.7-review.prompt.md`：Claude Code read-only review prompt。
- `2026-05-01-claude-opus-4.7-review.md`：Claude Code review report。
- `2026-05-01-disposition.md`：Codex 对 review findings 的处理记录。

## Scope

本次 review 聚焦 0.1 release package 是否已经可签出：

- `F0.1-REQ-*` 和 `F0.1-XREQ-*` 是否均有可追踪 evidence。
- release notes、handoff、track task / acceptance 是否仍有 stale pending 文案。
- canonical validation、Hermes projection validation 和 scaffold validation 是否能复现。
- review artifacts 是否统一位于 `docs/reviews/`，且没有版本内 `reviews/` 目录。
