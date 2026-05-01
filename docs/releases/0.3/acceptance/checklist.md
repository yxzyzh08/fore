# Forge 0.3 Acceptance Checklist

本清单按 draft `docs/releases/0.3/scope/requirements.md` 中的 `F0.3-*` requirement ID 追踪 0.3 release gate。当前状态是 implementation validated；software-rd draft assets、Hermes handoff、learning/memory gate、implementation review / disposition 和 captured validation 已完成。

## Must-Have Requirements

- [x] `F0.3-REQ-1` Conversational Design Session Model。
  - Evidence target：concept/schema updates、sample design session、validation tests。
- [x] `F0.3-REQ-2` Conversational Factory Architect Protocol。
  - Evidence target：question set、conversation state examples、resume prompt / protocol docs。
- [x] `F0.3-REQ-3` Draft Asset And Approval Flow For A New Lifeform。
  - Evidence target：human-confirmed sample Lifeform, approval/disposition, canonical asset diff。
- [x] `F0.3-REQ-4` Hermes Runtime Instance Handoff。
  - Evidence target：Hermes projection, instance handoff, validation evidence。
- [x] `F0.3-REQ-5` Validation, Evidence And Review Lifecycle。
  - Evidence target：captured validation run、review report、disposition、progress updates。

## Cross-Cutting Requirements

- [x] `F0.3-XREQ-1` Conversation-first, not one-shot generation。
- [x] `F0.3-XREQ-2` Human approval gate。
- [x] `F0.3-XREQ-3` Hermes-only Runtime Instance for 0.3。
- [x] `F0.3-XREQ-4` Deterministic local validation。

## Should-Have Requirements

- [ ] `F0.3-SHOULD-1` Hermes Session Export Notes（optional, not release-blocking）。
- [x] `F0.3-SHOULD-2` Design Session Resume Prompt（covered by `session.yaml` `resume_prompt`，optional）。
- [x] `F0.3-SHOULD-3` Runtime Result Loop For Design Session（covered by `Learning Memory Gate` / `RunRecord` proposal path，optional）。

## Scope Draft Gate

- [x] 0.3 release package scaffold exists。
- [x] Draft requirements, non-goals, open questions and tracks exist。
- [x] Human correction is captured：0.3 should support sustained human dialogue, not one-command generation。
- [x] Requirements baseline review / disposition completed。
