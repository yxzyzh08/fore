# Forge 0.1 Release Notes Draft

## Highlights

- 建立 Forge 产品定义和最小自举脚手架。
- 明确 Forge / Runtime / Executor 边界。
- 建立 canonical Lifeform / Workflow / Skill / ContextPack 文档入口。
- 建立 `LifeformDesignSession` concept、schema、example session、approval disposition 示例和 Conflict Report 模板。
- 建立 canonical asset validation CLI、semantic checks、negative tests 和 captured validation run。
- 建立 Hermes Runtime Projection compile / validation CLI、sample projection、manifest、generated marker、source checksum 和 drift baseline evidence。
- 建立文档评审生命周期、版本发布文档包、progress dashboard/history discipline 和 Claude Code read-only review disposition loop。

## Validation

- `python3 scripts/validate_scaffold.py`
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v`
- `python3 -m forge validate research-dev --workspace forge`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`

## Release Status

- 0.1 must-have requirements (`F0.1-REQ-*`) complete.
- 0.1 cross-cutting requirements (`F0.1-XREQ-*`) complete.
- Carryover items are tracked in `docs/releases/0.1/handoff/carryover.md`.
