# Track 01: Conversational Design Session

## Goal

把 `LifeformDesignSession` 从一次性 bootstrap 记录升级为可暂停、可恢复、可审阅的持续沟通状态，用于支持人类多轮协作创建 AI Lifeform。

## Candidate Deliverables

- Conversation-first Lifeform creation 的 concept update。
- `conversation_state`、`question_backlog`、`turn_log` / transcript refs、assumptions、decision snapshots 的 schema update。
- Design-session semantic validation。
- Human-confirmed first 0.3 sample Lifeform 的 example design session。

## Boundary

本 track 只记录和验证设计过程，不启动真实 Hermes daemon，也不自动应用 canonical assets。
