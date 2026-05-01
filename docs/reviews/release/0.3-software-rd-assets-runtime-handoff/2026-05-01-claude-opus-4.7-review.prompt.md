# Review Prompt: Forge 0.3 software-rd assets / Hermes Runtime Instance handoff

You are performing a read-only review of the Forge repository at `/home/cgs/github_projects/forge`.

Do not modify files. Do not run network-dependent commands. Do not use credentials. You may run local read-only commands and deterministic validators.

## Context

Forge 0.3 primary slice is Hermes-backed conversational Lifeform creation. Human selected the first sample Lifeform as `software-rd`, confirmed:

- lifeform id: `software-rd`
- first workspace: Forge repository (`workspace_id=forge`)
- owned-project authority: full authority inside projects owned/managed by software-rd, no per-action confirmation
- mandatory workflow gate: requirements confirmation only
- Hermes runtime surface: option 2, per-project session

0.3 does not require starting, connecting to, or monitoring a real Hermes process. Validation must be local/deterministic.

## Review Scope

Please review the current git diff and these files in particular:

- `examples/design-sessions/software-rd-bootstrap/session.yaml`
- `examples/design-sessions/software-rd-bootstrap/transcript.md`
- `examples/design-sessions/software-rd-bootstrap/approvals/approve-software-rd-draft.yaml`
- `lifeforms/software-rd/lifeform.yaml`
- `workspaces/software/forge/workspace.yaml`
- `workspaces/software/forge/software-rd-context-pack.yaml`
- `examples/projections/hermes/software-rd/`
- `examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`
- `forge/runtime_instance.py`
- `forge/projection.py`
- `forge/validation.py`
- `forge/__main__.py`
- `tests/test_runtime_instance_handoff.py`
- `tests/test_canonical_validation.py`
- `tests/test_hermes_projection.py`
- `docs/architecture/runtime-adapters.md`
- `docs/concepts/lifeform-design-session.md`
- `docs/releases/0.3/acceptance/evidence-index.md`
- `docs/releases/0.3/tracks/02-hermes-runtime-instance/`
- `docs/releases/0.3/tracks/03-draft-asset-approval/`
- `progress.md`
- `progress-history.md`

## Checks

1. Verify the implementation matches 0.3 scope: conversation-first, not one-command generation; Hermes-only; no real Runtime dependency.
2. Verify `software-rd` assets trace back to human decisions in the design session and approval record.
3. Verify `software-rd` workflow follows memory constraints: only requirements confirmation is mandatory; other dev-workflow-skills flow is reference/risk-based.
4. Verify workspace multi-lifeform attachment keeps `research-dev` and `software-rd` context packs separated.
5. Verify Hermes per-project session is reflected consistently in LifeformSpec, ContextPack, projection, runtime notes, handoff, tests and docs.
6. Verify `validate-runtime-instance` is deterministic, validates meaningful refs/provenance, and does not overclaim real Hermes integration.
7. Verify existing 0.1 / 0.2 flows are not broken, especially `research-dev` projection and RunRecord validation.
8. Verify docs/evidence/progress/scaffold are internally consistent.

Suggested local validation commands:

```bash
python3 scripts/validate_scaffold.py
git diff --check
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate software-rd --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-projection hermes examples/projections/hermes/software-rd
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml
```

## Output Format

Return a concise review report in markdown with:

- Verdict: `PASS`, `PASS_WITH_MINOR`, `READY_WITH_CHANGES`, or `BLOCKED`
- Blocking findings, if any
- Important findings, if any
- Minor findings, if any
- Validation commands run and results
- Residual risks / suggested follow-up
