# Run Hermes 0.3 Instance

## Purpose

本操作手册说明如何用本仓库的 `scripts/run-hermes-0.3-instance.py` 启动 Forge 0.3 `software-rd` Hermes Runtime Instance handoff。

该脚本不是 production Hermes bridge。它做的是：

1. 先运行 Forge deterministic validation，确认 `software-rd` canonical assets、Hermes projection 和 Runtime Instance handoff 一致。
2. 组装 Forge 0.3 launch prompt，把 `system_prompt.md`、`runtime_notes.md`、`memory_seed.md`、`skills/index.md` 和 `instance-handoff.yaml` 注入 Hermes 会话。
3. 用 Hermes CLI 启动一个 per-project session，让 Hermes 按 `software-rd` Lifeform 的约束工作。

## Quick Start

交互式启动，并自动 attach 到 tmux：

```bash
cd /home/cgs/github_projects/forge
python3 scripts/run-hermes-0.3-instance.py
```

如果只想后台启动，不自动 attach：

```bash
python3 scripts/run-hermes-0.3-instance.py --no-attach

tmux attach -t software-rd-for-forge
```

一次性执行一个任务：

```bash
python3 scripts/run-hermes-0.3-instance.py --query "查看当前 Forge 项目状态，并告诉我下一步建议"
```

## What The Script Validates

默认启动前会运行：

```bash
python3 -m forge validate software-rd --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/software-rd
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
```

如需调试 prompt 而不运行 validation：

```bash
python3 scripts/run-hermes-0.3-instance.py --skip-validation --print-launch-prompt
```

如需检查会执行什么命令但不启动 Hermes：

```bash
python3 scripts/run-hermes-0.3-instance.py --skip-validation --dry-run --no-attach
python3 scripts/run-hermes-0.3-instance.py --skip-validation --dry-run --query "查看当前项目状态"
```

## Options

| Option | 用途 |
| --- | --- |
| `--query <text>` | 用 `hermes chat -q` 一次性运行任务，不创建 tmux 交互会话。 |
| `--no-attach` | 创建 tmux 会话后不自动 attach。 |
| `--dry-run` | 只打印命令，不运行 Hermes。 |
| `--print-launch-prompt` | 打印生成的 launch prompt。 |
| `--skip-validation` | 跳过启动前 deterministic validation。 |
| `--model <model>` | 传给 Hermes 的 model override。 |
| `--provider <provider>` | 传给 Hermes 的 provider override。 |
| `--toolsets <list>` | 传给 Hermes 的 toolsets，默认 `file,terminal,search,todo`。 |
| `--max-turns <n>` | Hermes 单轮 tool-calling 上限，默认 30。 |
| `--session-name <name>` | tmux session name，默认 `software-rd-for-forge`。 |

## Runtime Capabilities

启动后的 Hermes 会话应按 `software-rd` 的 0.3 handoff 运行：

- 先 intake 和 requirements confirmation，再执行项目变更。
- 对 Forge owned project 默认拥有完整研发权限，不逐项确认普通文件变更。
- 高风险、破坏性、外部发布、credential/provider 修改仍需要明确用户请求。
- 修改 Forge 仓库文件后同步 `progress.md` 与 `progress-history.md`。
- 重要完成任务做 read-only review / disposition。
- 长期 memory、SkillSpec、template 或 canonical ContextPack 演进必须走 proposal / disposition。

## Boundaries

- 这不是 `forge run` 正式产品命令。
- 这不是 production Hermes Runtime bridge，也不管理 Hermes 进程生命周期、session export 或 RunRecord 自动写入。
- `examples/projections/hermes/software-rd/` 仍是 generated projection，不是 canonical source。
- 如果 canonical source 变化导致 projection drift，先重新编译：

```bash
python3 -m forge compile hermes software-rd --workspace forge --output examples/projections/hermes/software-rd --force
```
