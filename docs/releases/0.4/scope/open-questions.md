# Forge 0.4 Open Questions

## OQ-1 Session State Persistence

0.4 draft metadata 当前只写 `planned`。是否在 `forge run` 成功启动 tmux 后写回 `running`，以及 `forge stop` 后写回 `stopped`，需要 release gate 前决定。

## OQ-2 Hermes Session ID Capture

Hermes CLI 是否可稳定输出 session id？如果可以，0.4 可把 Hermes session id 写入 metadata；如果不稳定，则只记录 tmux session name。

## OQ-3 Project Registration

当用户要求创建新软件项目时，0.4 是否只让 `software-rd` 在指定路径创建 git repo，还是同时提出 Forge Workspace / ContextPack proposal？当前默认后者作为 future proposal，不进入 must-have。

## OQ-4 Review Replacement Timing

`AGENTS.md` / `CLAUDE.md` 从 hard-coded Claude review 改为 project workflow skill-driven policy 后，旧 release docs 中的 Claude review discipline 是否需要批量改写？当前默认不改写历史，只对未来任务生效。
