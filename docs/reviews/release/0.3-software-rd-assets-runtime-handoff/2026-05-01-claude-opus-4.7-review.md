---

# Forge 0.3 software-rd assets / Hermes Runtime Instance handoff — Read-Only Review

- Reviewer: Claude Opus 4.7 (read-only, `effort=max`)
- Date: 2026-05-01
- Scope: `software-rd` canonical draft assets, Hermes projection, Runtime Instance handoff, validator implementation, related docs / tests / progress / scaffold.

## Verdict

**`PASS_WITH_MINOR`**

50 tests pass. All Forge deterministic validators (`validate research-dev|software-rd`, `validate-projection hermes` for both projections, `validate-result`, `validate-runtime-instance hermes`) pass. The 0.3 scope is correctly conversation-first / Hermes-only / no real Runtime dependency; software-rd assets trace back to design-session decisions and an approval record; only requirements confirmation is a mandatory gate; per-project session is consistently reflected across LifeformSpec, ContextPack, projection, runtime notes, handoff, tests and docs; existing 0.1 / 0.2 flows are preserved. I1 / I2 are real semantic inconsistencies the validators do not catch and should be cleaned up in disposition; M1–M7 are minor follow-ups.

## Blocking Findings

None.

## Important Findings

### I1 — `session.yaml` top-level status disagrees with `status_history` and `approval_state`

`examples/design-sessions/software-rd-bootstrap/session.yaml`:

- `status: draft` (top-level, line 4)
- `approval_state.status: approved`
- `status_history[-1]`: `from: draft`, `to: approved`, at `2026-05-01T09:16:23Z`

`docs/concepts/lifeform-design-session.md` Resume Rules step 2 explicitly requires `status` to match the latest `status_history` transition. The schema does not enforce this, so `python3 -m forge validate ...` does not catch it, but it violates the documented semantic and complicates resume. Disposition should set top-level `status: approved` (and consider `applied` once canonical assets are treated as applied), or document why `draft` is intentional despite the approved history.

### I2 — Approval record uses a non-canonical `status` and a different shape than the documented pattern

`examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`:

- `status: approved_for_0_3_sample`
- `asset_refs: [...]` (plural list)

`docs/concepts/lifeform-design-session.md` Approval Record section says `Allowed status values：approved、rejected、deferred` and uses `asset_ref` (singular). The 0.1 reference (`examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml`) follows that pattern. The new approval invented `approved_for_0_3_sample` and `asset_refs` without updating the concept doc. Either align the approval with the documented enum/shape, or extend the concept doc to record the new options with rationale.

## Minor Findings

- **M1 — Approval `decided_at` predates the human's last decision.** `decided_at: 2026-05-01T09:10:00Z` is 6 minutes earlier than `status_history[-1].at: 2026-05-01T09:16:23Z` (turn-003 / d9 — the very decision the approval covers). Set `proposed_at` / `decided_at` to a value at or after the latest decision.
- **M2 — `q8` vs `q-learning-memory` disagree.** `question_set.q8` says `answer: Pending., resolved: false`; `question_backlog.q-learning-memory` says `status: deferred` with a default-policy answer. Reconcile the two parallel records.
- **M3 — `next_questions` and `open_questions` use different id namespaces.** `conversation_state.next_questions: ['q-learning-memory']` vs `open_questions: [{id: oq-learning-memory, ...}]`. Same conceptual question, two id prefixes; resume tooling cannot follow the cross-reference.
- **M4 — Scaffold validator currently fails until disposition is written.** `scripts/validate_scaffold.py` lists `docs/reviews/release/0.3-software-rd-assets-runtime-handoff/2026-05-01-disposition.md` as expected (file does not yet exist). Captured run `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt` says `Checked 205 expected files`; validator now lists 209. Re-run and re-capture scaffold validation immediately after the disposition lands.
- **M5 — `tests/test_runtime_instance_handoff.py` has narrow negative coverage.** Only happy / CLI happy / `projection_id` mutation. Validator covers many other failure modes (missing required field, out-of-repo ref, runtime-target mismatch, session_surface mismatch, governance flag mismatch, lifeform/workspace id mismatch, missing referenced file, stderr CLI failure path). At least one negative test per category would harden regression coverage.
- **M6 — `_semantic_errors` hardcodes `session_surface == "per_project_session"`.** `forge/runtime_instance.py:128` rejects any other surface. Correct for the software-rd 0.3 sample, but blocks future Lifeforms with a different runtime surface. Consider deriving the expected surface from the projection / lifeform or adding a TODO comment.
- **M7 — research-dev `runtime_notes.md` legitimately omits a Runtime Instance section.** `forge/projection.py:_runtime_notes_content` only emits the section when the ContextPack declares `runtime_instance` (or a derived `session_surface`). research-dev does not, so the omission is intentional and consistent. No action — flagged only because diff readers may wonder.

## Validation Commands and Results

| Command | Result |
| --- | --- |
| `python3 scripts/validate_scaffold.py` | FAIL — missing `docs/reviews/release/0.3-software-rd-assets-runtime-handoff/2026-05-01-disposition.md` (expected during in-progress review; M4). |
| `git diff --check` | PASS (no whitespace errors). |
| `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion` | PASS — 50 tests OK. |
| `python3 -m forge validate research-dev --workspace forge` | PASS — `Canonical asset validation passed.` |
| `python3 -m forge validate software-rd --workspace forge` | PASS — `Canonical asset validation passed.` |
| `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` | PASS. |
| `python3 -m forge validate-projection hermes examples/projections/hermes/software-rd` | PASS. |
| `python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json` | PASS. |
| `python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml` | PASS. |
| Spot-check SHA-256 of software-rd manifest sources vs files | OK — all 3 sources match. |
| Spot-check SHA-256 of research-dev manifest sources vs files | OK — research-dev projection still consistent after `workspace.yaml` gained `lifeform_ids` / `context_packs`. |
| `jsonschema` of `software-rd-bootstrap/session.yaml` against `schemas/lifeform-design-session.schema.json` | PASS. |

## Scope Check Summary

1. 0.3 scope conformance — PASS. Conversation-first / Hermes-only / no real Hermes dependency consistently described.
2. software-rd traceability — PASS with I1 / I2 / M1 / M2. Decisions d1, d5–d9 connect to draft assets and the approval record; transcript captures three turns.
3. Workflow memory constraints — PASS. `task_contract_policy.mandatory_gate: requirements_confirmation`; `skill_policy.mandatory_skills: [requirements-clarification]`; other dev-workflow stages live in `optional_risk_based_skills` / `workflow_reference`.
4. Multi-Lifeform workspace attachment — PASS. `workspace.yaml` now carries `lifeform_ids` and `context_packs`; `forge/validation.py` resolves the lifeform-specific context pack first; both lifeforms' `validate` and projection checksums pass.
5. Hermes per-project session consistency — PASS. Reflected across lifeform, ContextPack, profile, runtime_notes, handoff, validator semantic check, projection test, docs (`runtime-adapters.md`, `lifeform-design-session.md`, 0.3 README / tracks / evidence index / release notes draft).
6. `validate-runtime-instance` boundary — PASS. Local-only checks (schema, repo-local refs, projection-manifest provenance, governance flags). Adapter version, session-surface, runtime target verified. Negative coverage thin (M5).
7. 0.1 / 0.2 regression — PASS. research-dev canonical / projection / RunRecord / drift / generated-marker tests all green.
8. Docs / evidence / progress / scaffold consistency — PASS with M4. Captured validation run needs refresh after disposition.

## Residual Risks / Suggested Follow-Up

- After disposition: refresh `examples/validation-runs/2026-05-01-software-rd-assets-runtime-handoff.txt` so the captured `Checked N expected files` matches the validator (closes M4, re-validates F0.3-XREQ-4).
- After disposition: tick `F0.3-REQ-5` in `acceptance/checklist.md` (only remaining unchecked must-have).
- Consider whether the future `validate-design-session` (a 0.3 carryover) should add status<->history consistency and approval-status enum checks so the schema, not human discipline, enforces I1 / I2 rules.
- Long-term: `forge/__init__.py:__version__ = "0.1.0"`, projection manifests still report `adapter_version: 0.1.0` / `generator.version: 0.1.0`. Not a 0.3 finding, but worth planning when the version bumps.

---

Note for disposition author: per AGENTS.md / CLAUDE.md Progress & Status rules, when applying this review, please update `progress.md` (latest review section) and append a `progress-history.md` entry recording this review verdict and the disposition outcome. The empty `2026-05-01-claude-opus-4.7-review.md` placeholder still needs to be populated with the report above (Write permission was not granted to me as a read-only reviewer).
