# Forge 0.4 Release Package

Forge `0.4` 是 0.3 `software-rd` Hermes handoff 之后的可用性纵切。核心方向是把临时脚本升级为正式本地 Runtime Session 体验，让用户可以通过 `forge run` 启动、查看、恢复和停止 `software-rd` 的 Hermes session。

## Release Intent

0.4 的目标不是 production bridge，而是让本地使用路径从“读 runbook + 执行临时脚本”变成“Forge control plane 生成 session plan + Hermes Runtime 运行”。

```text
Human task
  -> forge run software-rd --workspace forge
  -> validate canonical / projection / handoff
  -> write RuntimeSession metadata + launch prompt
  -> start Hermes CLI / tmux
  -> user keeps talking to software-rd
  -> optional RunRecord / session evidence
```

## Scope Status

- Status：`draft-in-progress`。
- Human direction：继续 0.4，让下个阶段真正方便使用。
- Runtime decision：Hermes-first；OpenClaw-compatible 只保留设计边界。
- Primary slice：`Usable Hermes Runtime Session`。
- Governance decision：执行流程应基于 project-local workflow skill，而不是 broad global/default rule。

## Navigation

- `brief.md`：0.4 目标、成功标准和边界。
- `scope/options.md`：0.4 scope options 与当前选择。
- `scope/requirements.md`：draft `F0.4-*` requirement baseline。
- `scope/prd-delta.md`：相对 PRD / 0.3 的变化。
- `scope/non-goals.md`：0.4 明确不做的事项。
- `scope/open-questions.md`：后续实现和 release gate 需要解决的问题。
- `tracks/00-scope-confirmation/`：scope baseline 与 review policy 调整。
- `tracks/01-runtime-session-manager/`：`forge run/status/attach/stop` 本地 session manager。
- `tracks/02-project-workflow-skill/`：project-local workflow skill 与 risk-based review policy。
- `tracks/03-session-evidence-and-runbook/`：session metadata、runbook、evidence 和 handoff。
- `acceptance/checklist.md`：按 `F0.4-*` IDs 追踪验收。
- `acceptance/evidence-index.md`：按 `F0.4-*` IDs 追踪证据。
- `handoff/`：canonical doc updates、carryover、下一会话交接和 release notes draft。

## Rule

0.4 只能承诺本地可用 Runtime Session manager。它不声称拥有 production Hermes bridge、完整 session export、自动创建新项目 canonical registration、event sourcing 或 multi-runtime RuntimeInstanceSpec。
