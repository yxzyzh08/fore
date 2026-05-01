# Forge 0.3 Scope Draft Review Disposition

## Review

- Review prompt：`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.prompt.md`
- Review report：`docs/reviews/release/0.3-scope-draft/2026-05-01-claude-opus-4.7-review.md`
- Verdict：`READY_WITH_CHANGES`

## Summary

Claude Code read-only review 确认 0.3 产品方向正确：conversation-first、Hermes-only Runtime Instance handoff、保留 approval gate、不做一键生成、不把 OpenClaw / Web/TUI / production Hermes bridge / event sourcing 纳入 Must Have。

Review 同时指出两个 blocking ambiguity：brief 中“在 Hermes Runtime Instance 中承载 Factory Architect”容易被理解为 release gate 必须真实运行 Hermes；Factory Architect 自身是否需要独立 Lifeform / projection 未澄清。本 disposition 已采纳并修正。

## Accepted Findings

### B-1 brief.md Hermes wording ambiguity

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/brief.md` 改为定义 Hermes-backed Factory Architect 访谈协议，并通过 deterministic validation / handoff / optional smoke check 证明，不要求实际启动 Hermes。
- `docs/releases/0.3/scope/requirements.md` 同步弱化为 protocol + handoff，不把真实 Hermes Runtime bridge 作为 release gate。

### B-2 Factory Architect runtime boundary unclear

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/scope/requirements.md` 明确 Factory Architect 在 0.3 仍是 Forge control-plane 设计角色，不需要独立 LifeformSpec、Hermes projection 或 Runtime Instance。
- `docs/releases/0.3/scope/prd-delta.md` 增加 Factory Architect boundary。
- `docs/releases/0.3/handoff/carryover.md` 将 Factory Architect as independent Lifeform / Hermes projection 列为 carryover。
- Track 02 tasks / acceptance 明确 handoff 针对 human-approved sample Lifeform。

### I-1 LifeformDesignSession schema compatibility

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/scope/requirements.md` 要求 `schema_version` 或等价 compatibility 策略，避免破坏 0.1 archival evidence。
- `docs/releases/0.3/scope/open-questions.md` 增加 baseline disposition：validator 区分 0.1 bootstrap shape 与 0.3 conversational shape。
- Track 01 tasks 增加 compatibility strategy。

### I-2 SHOULD requirements missing from acceptance / evidence

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/acceptance/checklist.md` 增加 SHOULD-1..3 optional tracking。
- `docs/releases/0.3/acceptance/evidence-index.md` 增加 SHOULD-1..3 rows。

### I-3 blocking open questions lacked disposition

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/scope/open-questions.md` 将 Q2/Q3/Q4 收敛为 resolved for draft baseline。
- 保留 first sample Lifeform 选择作为 implementation-entry blocker。

### I-4 validation owner missing

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/scope/requirements.md` 推荐 `python3 -m forge validate-design-session <path>` 与 `python3 -m forge validate-runtime-instance hermes <path>`。
- Track 01 / 02 tasks 增加 validation command / captured run expectations。

### I-5 draft asset placement ambiguous

Disposition：accepted。

Applied changes：

- `docs/releases/0.3/scope/open-questions.md` 记录 draft asset path disposition。
- `docs/releases/0.3/scope/requirements.md` 要求 implementation 前明确策略，并推荐 canonical path + proposed/draft status + approval evidence validation。
- Track 03 tasks 增加 proposed/draft status 与 approval evidence。

## Minor Findings

- M-1 accepted：Track 01 / 03 主要正文已改为中文；Track 02 brief boundary 已改为中文核心表述。标题和专业术语保留英文。
- M-2 accepted：`evidence-index.md` 增加 tracks / acceptance / handoff / review refs。
- M-3 accepted：`F0.3-REQ-3` 增加 workflow_spec 内嵌与独立 SkillSpec 非 must-have 说明。
- M-4 accepted：Track 02 acceptance 增加不启动 / 连接 / 监控 Hermes 进程。
- M-5 accepted：requirements 推荐 `validate-design-session` / `validate-runtime-instance` 命名。
- M-6 accepted：progress files 将在本次提交前同步 review / disposition 状态。

## Remaining Risk

0.3 scope 仍保留一个 implementation-entry blocker：必须由 human 确认第一个 sample Lifeform，不应由 agent 在 scope draft 中替 human 猜测。该 blocker 是刻意保留的 product decision gate，不阻塞 scope draft review close-out。

## Final Disposition

0.3 scope draft after disposition：`READY_WITH_CHANGES_APPLIED`。
