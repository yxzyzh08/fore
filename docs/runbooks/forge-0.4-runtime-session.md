# Forge 0.4 Runtime Session Runbook

本 runbook 说明如何用 0.4 draft 的 `forge run` 启动 `software-rd` Hermes Runtime Session。

## Preferred Start

开发 Forge 自身时：

```bash
python3 -m forge run software-rd --workspace forge
```

开发外部新项目时，推荐先在 Forge 仓库创建 source-linked venv 暴露 Forge，然后在目标项目目录使用 `--here`。不要对 Debian / Ubuntu 的系统 Python 直接执行 `python3 -m pip install -e .`，否则会触发 PEP 668 `externally-managed-environment`。

```bash
cd /home/cgs/github_projects/forge
python3 scripts/setup-forge-dev-env.py
cd /home/cgs/github_projects/my-new-project
/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here
```

也可以显式指定目标项目：

```bash
/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --project-root /home/cgs/github_projects/my-new-project
```

默认行为：

1. 校验 canonical assets：`software-rd` + Forge control plane 中的 `forge` workspace baseline。
2. 校验 Hermes projection：`examples/projections/hermes/software-rd`。
3. 校验 Runtime Instance handoff：`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`。
4. 写入 RuntimeSession metadata：Forge 自身写到 `build/hermes/software-rd/runtime-session/runtime-session.json`；外部目标项目写到 `.forge/runtime-sessions/software-rd/runtime-session.json`。
5. 写入 launch prompt：Forge 自身写到 `build/hermes/software-rd/runtime-session/launch-prompt.md`；外部目标项目写到 `.forge/runtime-sessions/software-rd/launch-prompt.md`。
6. 若目标 tmux session 不存在，则以目标项目为 cwd 启动 Hermes CLI，并发送一条让 Hermes 读取 launch prompt 文件的 bootstrap message。
7. 若目标 tmux session 已存在，则不会重复创建；直接提示 `tmux attach -t <session-name>`。

## Dry Run

```bash
python3 -m forge run software-rd --workspace forge --dry-run --no-attach
/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --dry-run --no-attach --skip-validation
```

Dry-run 会写 metadata / launch prompt 并打印将要执行的 Hermes / tmux 命令，但不启动 Hermes，也不需要 provider credentials。`--here` 的 metadata / prompt 会写到目标项目 `.forge/runtime-sessions/software-rd/`。

## One-Shot Query

```bash
python3 -m forge run software-rd --workspace forge --dry-run --query "查看当前项目状态"
```

去掉 `--dry-run` 后会调用 `hermes chat -q`。

## Status / Attach / Stop

```bash
python3 -m forge status
python3 -m forge attach
python3 -m forge stop
```

如果只想查看命令，不实际 attach / stop：

```bash
python3 -m forge attach --dry-run
python3 -m forge stop --dry-run
```

## Project Workflow Skill

0.4 launch prompt 会要求 Hermes 读取：

- `lifeforms/software-rd/skills/project-workflow.md`

该 skill 是 `software-rd` 的 project-local workflow source，定义 Task Contract、execution flow 和 `risk_based_review`。不是每个任务都默认触发 Claude Code review；高风险、release gate、canonical schema、Runtime Adapter 和 SkillSpec / ContextPack 等变更仍需要 independent review。

## Transitional 0.3 Script

`python3 scripts/run-hermes-0.3-instance.py` 仍保留为 0.3 handoff helper，但 0.4 起推荐使用 `python3 -m forge run ...`。

## Boundaries

- 0.4 是本地 session manager，不是 production Hermes bridge。
- RuntimeSession metadata 是 generated/local evidence，不是 canonical source。
- Hermes transcript 不会自动进入 Memory、SkillSpec、ContextPack、LifeformSpec 或 template。
- `--here` 支持用 `software-rd` 开发外部普通软件项目，但不会自动把目标项目注册为 Forge canonical Workspace / ContextPack。
- 新项目创建后，如需纳入 Forge canonical workspace，应走 proposal / approval / disposition。
