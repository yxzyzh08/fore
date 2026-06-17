# Forge 0.4 Requirements

## Requirement Baseline

Forge 0.4 的 draft primary slice 是 `Usable Hermes Runtime Session`：让 Forge 能用正式 CLI 管理本地 Hermes Runtime Session，并让执行流程基于 project-local workflow skill。

本文件是 0.4 scope 下的 draft 需求源。稳定后这些 `F0.4-*` ID 不应被复用表达不同需求。

```text
software-rd handoff
  -> forge run
  -> RuntimeSession metadata
  -> Hermes launch prompt
  -> tmux / Hermes local session
  -> status / attach / stop
```

## ID Scheme

- `F0.4-REQ-*`：0.4 Must Have functional requirements。
- `F0.4-XREQ-*`：跨功能治理、边界、证据和过程要求。
- `F0.4-SHOULD-*`：尽量完成但不阻塞 release 的要求。
- `F0.4-WONT-*`：明确不做的范围。

## Core Hypothesis

如果 Forge 能把 approved Lifeform handoff 转换为可验证的本地 RuntimeSession plan，并通过 `forge run` 启动 Hermes，那么 `software-rd` 就能从“文档样例 / 临时脚本”进入可持续使用路径。

## Must-Have Requirements

### F0.4-REQ-1 RuntimeSession Concept And Metadata

Forge 0.4 必须定义 `RuntimeSession` 的最小概念和 metadata。

最低要求：

- 新增或更新 concept doc，说明 RuntimeSession 与 Runtime Instance handoff、RunRecord、LifeformSpec 的边界。
- metadata 至少包含 runtime、lifeform、workspace、session name、projection ref、handoff ref、launch prompt ref、project workflow skill ref、toolsets 和 governance review policy。
- metadata 默认写入 ignored build tree，不作为 canonical source。
- metadata 可被 `forge status` 读取。

### F0.4-REQ-2 Local Forge Run CLI

Forge 0.4 必须提供正式本地 CLI 入口替代 0.3 临时脚本。

最低要求：

- `python3 -m forge run software-rd --workspace forge` 是 Forge workspace 主入口。
- `python3 -m forge run software-rd --here` 是外部目标项目主入口，使用当前目录作为 target project cwd。
- 外部项目入口必须有 PEP 668-safe 安装路径：推荐 `python3 scripts/setup-forge-dev-env.py` 创建 Forge 本地 source-linked venv，再用 `.venv/bin/python -m forge ...`，不得要求用户破坏系统 Python。
- `--project-root <path>` 支持显式指定目标项目目录。
- `--dry-run --no-attach` 必须在无 provider credentials 下可运行，并写出 metadata / launch prompt。
- `--query` 支持 one-shot Hermes command dry-run。
- 运行前默认执行 canonical / projection / handoff validation；`--skip-validation` 只用于开发和测试。
- 失败时返回非零码；dry-run 不调用 Hermes 或 tmux。

### F0.4-REQ-3 Session Lifecycle Commands

Forge 0.4 必须提供最小本地 session lifecycle 命令。

最低要求：

- `python3 -m forge status` 读取 RuntimeSession metadata。
- `python3 -m forge attach` 打印或执行 tmux attach。
- `python3 -m forge stop` 打印或执行 tmux kill-session。
- lifecycle 命令不要求生产级 Hermes session store integration。

### F0.4-REQ-4 Project Workflow Skill

Forge 0.4 必须把 `software-rd` 的执行流程基线放到 project-local workflow skill。

最低要求：

- 新增 `lifeforms/software-rd/skills/project-workflow.md` 或等价 SkillSpec source。
- launch prompt 必须引用该 skill。
- skill 必须定义 Task Contract、Inspect、Execute、Self-Verify、Risk-Based Review、Progress、Deliver 和 Reflect。
- review policy 使用 `risk_based_review`，不是每个任务默认 Claude Code review。

### F0.4-REQ-5 Transitional 0.3 Compatibility

Forge 0.4 必须保留 0.3 launcher 作为 transitional helper / evidence，不应破坏 0.3 release docs。

最低要求：

- README / runbook 指向新的 `forge run` 路径，并说明 0.3 script 是兼容入口。
- 0.3 acceptance evidence 不被改写为 0.4 release evidence。
- 0.4 scaffold / tests 覆盖新 CLI，而不是依赖手工 Hermes session。

## Cross-Cutting Requirements

### F0.4-XREQ-0 Control Plane / Target Project Separation

`forge run --here` 必须把 Forge control plane root 与目标项目 root 分离：Forge 读取 canonical assets，Hermes 的 cwd 指向目标项目，launch prompt 不应要求把 Forge 的 `AGENTS.md` / `progress.md` 当作目标项目规则。

### F0.4-XREQ-1 Runtime Boundary Preservation

Forge 仍是 control plane；Hermes 仍是 Runtime；Claude Code / Codex 仍是 Executor。

### F0.4-XREQ-2 Deterministic Local Validation

0.4 release gate 必须可在本地无网络、无 Runtime credentials 的情况下验证。

### F0.4-XREQ-3 Skill-Driven Project Workflow

项目执行流程优先来自 project-local workflow skill；全局/default skills 只能作为方法库。

### F0.4-XREQ-4 Review, Progress, And Evidence Discipline

重要 0.4 变更仍需 independent review / disposition；review 触发由 project workflow skill 的风险策略决定。

## Should Have

### F0.4-SHOULD-1 Hermes Smoke Check

如果本地 Hermes 可用，可补一个非阻塞 smoke check，证明 session 可启动并可 attach。

### F0.4-SHOULD-2 Session Export Sketch

如果 Hermes session export 足够稳定，可记录如何把真实 session 摘要转为 RunRecord evidence。

## Will Not Have

### F0.4-WONT-1 Production Hermes Bridge

0.4 不直接读取或管理 Hermes production session store。

### F0.4-WONT-2 Full RuntimeInstanceSpec

0.4 不建立完整多 Runtime RuntimeInstanceSpec。

### F0.4-WONT-3 OpenClaw Adapter Implementation

0.4 不实现 OpenClaw projection / launcher。

### F0.4-WONT-4 Event Sourcing Or Audit UI

0.4 不实现生产级 event sourcing、retention、query 或 audit UI。

### F0.4-WONT-5 Approval-Free Long-Term Asset Mutation

RuntimeSession output 不会自动写入 LifeformSpec、ContextPack、SkillSpec、Memory 或 template。
