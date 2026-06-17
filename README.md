# Forge

Forge 是 AI 生命体工厂和控制平面，用于定义、生成、治理、评估和进化 AI 生命体，并将生命体编译到 Hermes、OpenClaw 等 Runtime 运行。

当前状态：自举阶段。本仓库既是 Forge 产品定义项目，也是 `research-dev` 研发生命体的首个 Workspace。

## Document Entry Points

- `docs/prd/forge-prd.md`：产品事实源。
- `docs/index.md`：文档索引。
- `docs/concepts/`：canonical specs 和领域概念。
- `docs/architecture/`：Runtime Adapter、repo layout 和工程边界。
- `docs/decisions/`：阶段性产品和架构决策。
- `docs/runbooks/forge-0.1-self-bootstrap.md`：使用 0.1 继续自举开发 Forge 的操作手册。
- `docs/runbooks/forge-0.2-release.md`：0.2 Runtime Result Ingestion Sample 的验证、发布和维护操作手册。
- `docs/releases/0.2/`：0.2 release package；Runtime Result Ingestion Sample 已发布。
- `docs/releases/0.3/`：0.3 Hermes-backed conversational Lifeform creation release package；当前样例 Lifeform 为 `software-rd`，Hermes runtime surface 采用 per-project session。
- `docs/releases/0.4/`：0.4 draft release package；目标是正式 `forge run` 本地 Hermes Runtime Session。
- `docs/release-notes/0.2.md`：0.2 release notes。

## Bootstrap Validation

```bash
python3 scripts/validate_scaffold.py
```

## Canonical Asset Validation

```bash
python3 -m forge validate research-dev --workspace forge
```

该入口校验 `research-dev` Lifeform、Forge Workspace 和 ContextPack 的 schema / semantic references。

## Hermes Projection

```bash
python3 -m forge compile hermes research-dev --workspace forge
python3 -m forge validate-projection hermes build/hermes/research-dev
```

默认生成路径是 `build/hermes/research-dev/`；提交的样例 projection 位于 `examples/projections/hermes/research-dev/`，只作为 review / docs / tests 证据。

## Runtime Result Ingestion

```bash
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

该入口校验 0.2 sample `RunRecord` 的 schema、canonical refs、Hermes projection provenance 和 approval-gated proposal boundary；它只做 validation，不写入 canonical assets。

## Runtime Instance Handoff

```bash
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
```

该入口校验 0.3 sample Hermes Runtime Instance handoff，确认 handoff refs 指向 projection manifest、profile、skills、memory seed 和 runtime notes；验证不需要 Hermes credentials 或运行中的 Runtime。

## Run Software-RD Runtime Session

0.4 draft 推荐使用正式 Forge CLI 启动本地 Hermes Runtime Session。开发 Forge 自身时：

```bash
python3 -m forge run software-rd --workspace forge
```

开发外部新项目时，先用仓库本地 source-linked venv 暴露 Forge，再到目标项目目录运行 `--here`。Debian / Ubuntu 的系统 Python 启用 PEP 668，不能直接对系统环境执行 `python3 -m pip install -e .`。

```bash
cd /home/cgs/github_projects/forge
python3 scripts/setup-forge-dev-env.py
cd /home/cgs/github_projects/my-new-project
/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here
```

只验证计划、不启动 Hermes：

```bash
python3 -m forge run software-rd --workspace forge --dry-run --no-attach
/home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --dry-run --no-attach --skip-validation
python3 -m forge status
```

该入口先校验 `software-rd` canonical assets、Hermes projection 和 Runtime Instance handoff，再写出 RuntimeSession metadata / launch prompt，并用 Hermes CLI/tmux 启动 session。`--here` 会让 Hermes cwd 指向目标项目，Forge 仅作为 control plane。详情见 `docs/runbooks/forge-0.4-runtime-session.md`。

0.3 兼容脚本 `python3 scripts/run-hermes-0.3-instance.py` 仍保留为 transitional handoff helper；详情见 `docs/runbooks/run-hermes-0.3-instance.md`。
