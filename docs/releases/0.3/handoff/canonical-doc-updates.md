# Forge 0.3 Canonical Doc Updates

## Required During 0.3 Implementation

- [ ] Update `docs/concepts/lifeform-design-session.md` with conversation-first fields: `conversation_state`、`question_backlog`、`turn_log` / transcript refs、assumptions、resume prompts and draft asset transitions。
- [ ] Update `schemas/lifeform-design-session.schema.json` to validate the 0.3 conversational session shape。
- [ ] Update `docs/architecture/runtime-adapters.md` or add a dedicated Hermes Runtime Instance architecture note for handoff semantics。
- [ ] If new validation commands are implemented, update `README.md`、`docs/index.md` and relevant runbooks。
- [ ] If 0.3 confirms a new long-term RuntimeInstanceSpec, add it to `docs/concepts/` and `schemas/` with review / disposition。

## Not Required For 0.3 Must Have

- OpenClaw Adapter implementation。
- Web/TUI design surface。
- Production Hermes gateway / provider / session-store integration。
- Full event sourcing / audit store。

## Rule

0.3 的长期事实不能只留在 release package。任何进入 canonical model 的 conversation-first design session、Hermes Runtime Instance 或 approval semantics，都必须回写 PRD、concept 或 architecture docs，并通过 review disposition 记录。
