# Disposition: 0.3 software-rd assets / Hermes Runtime Instance handoff review

Review report：`2026-05-01-claude-opus-4.7-review.md`

Verdict：`PASS_WITH_MINOR`

## Summary

Claude Code read-only review confirmed that the `software-rd` assets / Hermes handoff slice matches the 0.3 scope: conversation-first, Hermes-only, deterministic local validation, no real Runtime dependency, and no elevation of Claude Code / Codex to first-class Runtime.

## Accepted Findings

### I1 — Session top-level status mismatch

Disposition：Accepted.

Action：Updated `examples/design-sessions/software-rd-bootstrap/session.yaml` top-level `status` from `draft` to `approved`, matching `approval_state.status` and the latest `status_history.to`.

### I2 — Approval status / shape inconsistent with documented pattern

Disposition：Accepted.

Action：Updated `examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`:

- `status: approved`
- `proposed_at` / `decided_at`: `2026-05-01T09:16:23Z`
- added `asset_ref: lifeforms/software-rd/lifeform.yaml` while retaining `asset_refs` as an additional 0.3 multi-asset convenience field.

### M1 — Approval timestamp predates latest human decision

Disposition：Accepted.

Action：Set `proposed_at` and `decided_at` to `2026-05-01T09:16:23Z`, matching the runtime-surface confirmation turn.

### M2 — Learning / memory question records disagree

Disposition：Accepted.

Action：Updated `question_set.q8.answer` to match the deferred default policy recorded in `question_backlog.q-learning-memory`: workspace memory may accrue inside the per-project session; Lifeform memory / SkillSpec / template evolution require proposal / disposition before becoming long-term assets.

### M3 — next_questions and open_questions use different ids

Disposition：Accepted.

Action：Updated `conversation_state.next_questions` to use `oq-learning-memory`, matching `open_questions`.

### M4 — Scaffold captured run stale until disposition exists

Disposition：Accepted.

Action：Added this disposition file, then reran scaffold and full validation; refreshed `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt` to the final 209 expected files count.

### M5 — Runtime handoff negative coverage is thin

Disposition：Deferred.

Reason：Current 0.3 slice includes happy path, CLI path and projection mismatch failure; deeper negative matrix is useful but not required before this handoff slice can proceed. Carry forward as test hardening after release or before generalizing RuntimeInstanceSpec.

### M6 — Runtime handoff validator hardcodes per-project session

Disposition：Accepted as explicit 0.3 sample constraint.

Action：Kept the behavior because 0.3 only validates the human-confirmed `software-rd` sample and its chosen `per_project_session` surface. Generalizing the expected surface belongs with a future RuntimeInstanceSpec.

### M7 — research-dev runtime notes omit Runtime Instance section

Disposition：Acknowledged, no action.

Reason：Review confirmed omission is intentional for 0.1 `research-dev` projection.

## Validation After Disposition

Final captured validation：`examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt`

Commands included:

- `python3 scripts/validate_scaffold.py`
- `git diff --check`
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion -v`
- `python3 -m forge validate research-dev --workspace forge`
- `python3 -m forge validate software-rd --workspace forge`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`
- `python3 -m forge validate-projection hermes examples/projections/hermes/software-rd`
- `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json`
- `python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`
- design-session schema checks for `research-dev` and `software-rd`.

## Remaining Risks

- Formal `validate-design-session` CLI is still pending; current design-session validation uses direct schema validation in the captured run.
- Runtime Instance handoff validation is intentionally sample-specific for `software-rd` / `per_project_session`; a generalized RuntimeInstanceSpec remains future work.
- Learning / memory gate has a safe default policy but still needs human refinement in a later design turn.
