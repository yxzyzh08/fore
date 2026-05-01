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
- `docs/releases/0.2/`：0.2 release package；Human 已确认 Runtime Result Ingestion Sample，requirements baseline 已收敛为 stable `F0.2-*`。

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
