# Forge 0.1 Requirements Review Disposition

## Status

Accepted and applied for requirements baseline. The 0.1 baseline can enter the Design Contract phase after the changes listed below.

## Review Source

- Review prompt：`docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.prompt.md`
- Review report：`docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.md`
- Reviewer：Claude Code，Opus / Opus 4.7，`effort=max`，read-only。
- Reviewed requirement source：`docs/releases/0.1/scope/requirements.md`
- Disposition date：2026-04-30

## Accepted Recommendations

| Finding | Disposition | Applied Changes |
| --- | --- | --- |
| `BR-1` | Accepted | Updated `docs/architecture/repo-layout.md` to include `tracks/00-factory-architect-bootstrap/` and track responsibilities. |
| `BR-2` | Accepted | Updated `docs/architecture/repo-layout.md` to define `examples/projections/<runtime>/<lifeform>/` as committed sample projection path and `build/<runtime>/<lifeform>/` as default generated artifact path. |
| `BR-3` | Accepted | Updated `docs/releases/0.1/scope/requirements.md`, `acceptance/checklist.md`, and `acceptance/evidence-index.md` to distinguish scaffold validation from canonical asset validation. `validate_scaffold.py` is now partial evidence only. |
| `BR-4` | Accepted | Updated `scope/open-questions.md` with 0.1 minimum answers and moved non-blocking refinements to deferred. Folded those answers into `requirements.md`, `prd-delta.md`, and `design-contract.md`. |
| `BR-5` | Accepted | Updated `F0.1-XREQ-1` with disposition minimum fields, `LifeformDesignSession` status transitions, and Conflict Report requirement. Track 00 acceptance now checks these. |
| `NB-1` | Accepted | Folded Workspace Constraint Conflict Report into `F0.1-XREQ-1` rather than creating a new ID. |
| `NB-2` | Accepted | Updated `acceptance/evidence-index.md` to mark `F0.1-SHOULD-3` as Complete and `F0.1-SHOULD-4` as Partial with `runtime-adapters.md` evidence. |
| `NB-3` | Accepted | Added cross-references from `F0.1-REQ-3` to `docs/concepts/workflow-spec.md` and `docs/concepts/skill-spec.md`. |
| `NB-5` | Accepted | Added `Last Updated` column and `Evidence Change Log` to `acceptance/evidence-index.md`. |
| `NB-6` | Accepted | Updated `F0.1-REQ-4` and `docs/concepts/context-pack.md` to make multi-Workspace attachment design direction explicit. |
| `NB-7` | Accepted | Updated `F0.1-XREQ-3`, `runtime-adapters.md`, and Track 02 acceptance / notes with manifest minimum fields. |
| `NB-8` | Accepted | Updated `brief.md` milestones to reference requirement IDs. |

## Partially Accepted Recommendations

| Finding | Disposition | Rationale |
| --- | --- | --- |
| `NB-4` | Partially accepted | Added reviewer / minimum pass conditions to `acceptance/checklist.md`, but did not introduce a heavier release-captain role or new review organization. Maintainer or Claude Code read-only reviewer is enough for 0.1. |

## Rejected Recommendations

None.

## Deferred Recommendations

| Item | Deferred To | Rationale |
| --- | --- | --- |
| Interactive `forge design <lifeform>` | `F0.1-COULD-1` / 0.2 | 0.1 release gate uses file-first Factory Architect prompt / checklist plus `LifeformDesignSession` record. |
| Full `LifeformDesignSession` transcript UI | 0.2+ | 0.1 needs recoverable YAML-first design record; transcript format can mature later. |
| Complete Runtime-ready Hermes projection semantics | 0.2+ | 0.1 requires minimal generated output and manifest; semantic completeness can expand after contract review. |
| OpenClaw Adapter prototype | Post-0.1 | 0.1 keeps OpenClaw-compatible canonical design but implements Hermes-first. |

## Follow-Up Changes

Applied files:

- `docs/architecture/repo-layout.md`
- `docs/architecture/runtime-adapters.md`
- `docs/concepts/context-pack.md`
- `docs/releases/0.1/README.md`
- `docs/releases/0.1/brief.md`
- `docs/releases/0.1/design-contract.md`
- `docs/releases/0.1/scope/requirements.md`
- `docs/releases/0.1/scope/open-questions.md`
- `docs/releases/0.1/scope/prd-delta.md`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`
- `docs/releases/0.1/tracks/00-factory-architect-bootstrap/acceptance.md`
- `docs/releases/0.1/tracks/00-factory-architect-bootstrap/notes.md`
- `docs/releases/0.1/tracks/01-schema-and-validation/tasks.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/acceptance.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/tasks.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/notes.md`
- `docs/releases/0.1/tracks/03-doc-lifecycle/tasks.md`
- `docs/releases/0.1/handoff/canonical-doc-updates.md`
- `docs/releases/0.1/handoff/carryover.md`
- `docs/releases/0.1/handoff/release-notes-draft.md`

Next phase:

- Enter `docs/releases/0.1/design-contract.md` and design `LifeformDesignSession`, canonical asset validation, and Hermes Projection contract.
- After design contract files are ready, run Claude Code read-only Design Contract Review and store artifacts in `docs/reviews/release/0.1-design-contract/`.
