# Forge 0.4 Brief

## One-Line Goal

把 0.3 `software-rd` Hermes handoff 从临时脚本升级为正式 `forge run` 本地 Runtime Session，让用户能更自然地持续沟通、创建和维护软件项目。

## Why Now

0.3 已证明 `software-rd` Lifeform、Hermes projection 和 Runtime Instance handoff 可以验证，但使用体验仍依赖 `scripts/run-hermes-0.3-instance.py`。用户明确反馈脚本“不行”，希望下一阶段变得方便。

## Primary Slice

`Usable Hermes Runtime Session`：

- `python3 -m forge run software-rd --workspace forge` 可生成 session metadata / launch prompt，并启动或 dry-run Hermes session。
- `python3 -m forge status` 可读取本地 RuntimeSession metadata。
- `python3 -m forge attach` / `python3 -m forge stop` 可基于 metadata 管理 tmux session。
- Runtime launch prompt 引用 project-local workflow skill。
- Review policy 从“每个任务默认 Claude Code review”改为 `risk_based_review`。

## Success Criteria

- 用户无需阅读 0.3 临时脚本即可知道如何启动 `software-rd`。
- RuntimeSession metadata 可复查，包含 projection、handoff、workflow skill 和 governance policy refs。
- `forge run --dry-run` 在无 provider credentials 下可 deterministic 验证。
- 0.4 文档、runbook、acceptance 和 progress 均说明边界：本地 session manager，不是 production bridge。

## Constraints

- 正文使用中文；命令、文件名和 schema 字段保留 English。
- 不覆盖 0.3 已发布证据；0.3 launcher 保留为 transitional helper。
- 不把 Hermes session output 自动写成 canonical assets。
- 不新增 OpenClaw implementation。
