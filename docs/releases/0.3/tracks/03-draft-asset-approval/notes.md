# Track 03 Notes

这个 track 用一个真实 sample 证明 0.3 的 conversation-first creation。具体 Lifeform 应在 implementation 开始时由 human 选择，不在 scope draft 中替 human 猜测。


## 2026-05-01 Software-rd Draft Assets

Human 已确认 `software-rd`、Forge workspace、owned-project full authority、requirements-confirmation-only mandatory gate，以及 Hermes `per-project session` runtime surface。

Draft assets 已创建：

- `lifeforms/software-rd/lifeform.yaml`
- `workspaces/software/forge/software-rd-context-pack.yaml`
- `examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`

Workspace `forge` 通过 `workspaces/software/forge/workspace.yaml` 的 `lifeform_ids` 和 `context_packs` 同时保留 `research-dev` 与 `software-rd` attachment；默认 `context-pack.yaml` 仍服务 `research-dev`，`software-rd-context-pack.yaml` 服务 `software-rd`。
