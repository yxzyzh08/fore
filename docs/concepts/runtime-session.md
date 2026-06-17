# Runtime Session

`RuntimeSession` 是 Forge 0.4 引入的本地运行会话记录，用来把已批准 Lifeform 的 Runtime Instance handoff 转换成可启动、可恢复、可停止和可审阅的本地 Hermes session。

## Boundary

- Forge 是 control plane，负责生成 session plan、写入 metadata、校验 projection / handoff，并保存 evidence。
- Hermes 是 Runtime Engine，负责真实对话和工具执行。
- Claude Code / Codex 是 Executor，只能在 Runtime workflow 控制下承担实现、调试或 review 子任务。
- `RuntimeSession` 不是 canonical LifeformSpec，也不是 Runtime output 的长期记忆。

## Relationship To Runtime Instance Handoff

```text
LifeformSpec + Workspace + ContextPack
  -> Hermes Runtime Projection
  -> Runtime Instance Handoff
  -> RuntimeSession plan
  -> Hermes CLI / tmux session
  -> optional RunRecord / evidence export
```

`Runtime Instance Handoff` 描述一个 Lifeform 如何交给 Runtime 运行；`RuntimeSession` 记录一次本地会话如何被启动和管理。

## Minimal Metadata

0.4 draft metadata 默认保存位置按目标项目区分：

- Forge control plane 自身：`build/hermes/<lifeform>/runtime-session/runtime-session.json`。
- 外部目标项目：`<target-project>/.forge/runtime-sessions/<lifeform>/runtime-session.json`。

metadata 至少包含：

- `record_type`: `runtime_session`。
- `release`: 产生该 session plan 的 Forge release，例如 `0.4-draft`。
- `runtime`、`lifeform_id`、`workspace_id`、`session_name`。
- `control_plane_root`：Forge control plane 仓库路径。
- `target_project_root`：Hermes 运行和开发任务的 cwd。
- `projection_ref`、`handoff_ref`、`project_workflow_skill_ref`。
- `launch_prompt_ref` 与 `metadata_ref`。
- `toolsets`。
- `governance.review_policy`，当前为 `risk_based_review`。
- `commands.attach` / `commands.stop`。

## Here Mode

`python3 -m forge run software-rd --here` 用当前目录作为目标项目 root。Forge 仍作为 control plane 读取 LifeformSpec、Hermes projection、Runtime Instance handoff 和 `software-rd` workflow skill；Hermes 的 tmux cwd 切换到目标项目目录，launch prompt 要求优先读取目标项目本地规则和文档，避免把 Forge 仓库上下文污染到目标项目开发。

## State Model

0.4 只实现本地最小状态：

- `planned`：Forge 已写出 metadata 和 launch prompt；`--dry-run` 也会停在这个状态。
- `running`：后续版本可在 tmux / Hermes session 可检测时提升。
- `stopped`：后续版本可在 `forge stop` 成功后写回。

0.4 不实现生产级 event sourcing、multi-run query、session retention 或 audit UI。

## Project Workflow Skill

RuntimeSession 必须引用 project-local workflow skill。对 `software-rd`，当前引用为：

- `lifeforms/software-rd/skills/project-workflow.md`

该 skill 决定 Task Contract、Inspect、Self-Verify、Risk-Based Review、Progress 和 Deliver 的执行顺序。通用 Hermes skills 只能作为该 project workflow 选择后的方法，不应成为项目流程事实源。

## Validation Expectations

0.4 的 deterministic validation 重点是：

- canonical assets 可通过 `python3 -m forge validate software-rd --workspace forge`。
- Hermes projection 可通过 `python3 -m forge validate-projection hermes examples/projections/hermes/software-rd`。
- Runtime Instance handoff 可通过 `python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`。
- `python3 -m forge run software-rd --workspace forge --dry-run --no-attach` 能写出 Forge workspace session metadata / launch prompt 并打印 Hermes/tmux 命令。
- 在目标项目目录执行 `python3 -m forge run software-rd --here --dry-run --no-attach --skip-validation` 能把 metadata / prompt 写入目标项目 `.forge/runtime-sessions/software-rd/`，并让 tmux cwd 指向目标项目。

