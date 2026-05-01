# Track 01 Acceptance

- [x] Design session draft 能表达已暂停和可恢复的多轮人机沟通：见 `examples/design-sessions/software-rd-bootstrap/session.yaml` 的 `conversation_state`、`turn_log`、`resume_prompt`；当前 evidence 由人工对照 YAML 确认，formal validator 待 `validate-design-session` CLI。
- [x] 关键信息缺失时保留 open question，而不是编造字段：当前已解析 identity、workspace、autonomy、workflow strictness 与 runtime surface；memory learning 保留为可后续细化的非阻塞问题；当前 evidence 由人工对照 YAML 确认，formal validator 待 `validate-design-session` CLI。
- [x] Assumptions 显式可审阅，并能被 human 确认、修改或驳回：`assumptions` 均标记 `pending_human` 或继承自 release disposition；当前 evidence 由人工对照 YAML 确认，formal validator 待 `validate-design-session` CLI。
- [ ] Draft asset refs 被 validation 检查，并能追溯到 source decisions（下一轮生成 draft canonical assets 后完成）。
- [ ] Validation failure 通过 CLI 暴露时，输出结构化错误到 stderr（待 `validate-design-session` CLI 实现）。
