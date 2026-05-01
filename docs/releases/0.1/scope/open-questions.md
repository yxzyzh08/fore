# Forge 0.1 Open Questions

本文件记录 0.1 实施前问题的关闭状态。0.1 requirements baseline review 之后，阻塞 Must-Have 的问题必须有“最小可接受答案”，否则不能进入设计与实现阶段。

## Blocking Questions Before Implementation

当前无阻塞 0.1 requirements baseline 的开放问题。以下问题已经给出 0.1 最小可接受答案；更完整形态进入 Design Contract 或后续版本。

## Minimum Answers for 0.1

1. `forge design` 是否进入 0.1 CLI？

   0.1 不把交互式 `forge design <lifeform>` 作为 release gate。最小可接受方案是：Factory Architect prompt / checklist + `design-sessions/<session-id>/session.yaml` 文件模板能驱动并恢复设计过程。CLI 可以先提供 `forge validate` / `forge compile`，`forge design` 进入 `F0.1-COULD-1` 或 0.2。

2. `LifeformDesignSession` 的文件格式是什么？

   0.1 选择目录式、YAML-first 格式：`design-sessions/<session-id>/session.yaml` 是必需记录；`transcript.md`、`approvals/*.yaml`、`conflict-report.md` 是可选附属证据。`session.yaml` 必须可 diff、可恢复，并记录 status、intent、questions、answers、decisions、open_questions、draft_assets、approval_state、evidence_refs。

3. Hermes Adapter 最小 compile output 的文件边界是什么？

   0.1 最小输出固定为：`profile.yaml`、`system_prompt.md`、`skills/index.md`、`memory_seed.md`、`runtime_notes.md`、`.forge/manifest.json`。默认输出目录是 `build/hermes/research-dev/`；如提交样例，则放在 `examples/projections/hermes/research-dev/`。

4. `research-dev` WorkflowSpec 的 0.1 深度到哪里？

   0.1 只要求覆盖软件研发 happy path：`intake -> contract -> execute -> review -> deliver -> reflect`，并具备 actor、node、gate/result contract 的最小结构。完整 research loop、多 Executor 编排、service workflow 和长期 standby 不进入 0.1 Must-Have。

5. Validation 分层如何切分？

   0.1 分为三层：`validate_scaffold.py` 只验证文档脚手架；canonical asset validation 负责 JSON Schema 和语义引用检查；projection validation 负责 generated marker、manifest、source hash 和 drift baseline。0.1 release gate 不能只依赖 scaffold validation，必须有 `forge validate research-dev --workspace forge` 或等价命令验证 canonical assets。

## Deferred Refinements

- 交互式 `forge design <lifeform>` 体验。
- `LifeformDesignSession` transcript 的完整格式和 UI。
- Hermes projection 的语义完整度与 Runtime 可直接运行程度。
- OpenClaw Adapter prototype。
- 更完整 Runtime Result Ingestion 和自动 Evolution Proposal Generator。

## Resolved for 0.1

- Forge 0.1 需要本地 control-plane executable / library；语言可以先用 Python，但不是产品原则。
- Runtime Projection 默认是 build artifact，不是 canonical source；示例 projection 可单独提交到 `examples/projections/<runtime>/<lifeform>/`。
- ContextPack 采用 canonical + workspace projection 双层保存。
- Memory 默认 workspace-scoped；lifeform-level memory 必须显式批准。
- 本地 Workspace 约束优先，Forge 遇到冲突时生成 Conflict Report。
- Generated Context File 使用短 marker + `.forge/manifest.json` provenance。
