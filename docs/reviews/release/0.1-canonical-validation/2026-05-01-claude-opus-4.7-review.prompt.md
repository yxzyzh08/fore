# Claude Code Review Prompt: Forge 0.1 Canonical Asset Validation

You are reviewing a Forge 0.1 implementation slice. Read-only review only. Do not modify files.

## Review Target

Evaluate whether this change correctly implements the 0.1 equivalent of:

```bash
python3 -m forge validate research-dev --workspace forge
```

and whether it satisfies the validation parts of `F0.1-REQ-3`, `F0.1-REQ-4`, `F0.1-REQ-5`, and `F0.1-REQ-6` without mixing scaffold validation and canonical validation.

## Files To Inspect

- `forge/validation.py`
- `forge/__main__.py`
- `tests/test_canonical_validation.py`
- `schemas/lifeform.schema.json`
- `schemas/workflow.schema.json`
- `schemas/context-pack.schema.json`
- `lifeforms/research-dev/lifeform.yaml`
- `workspaces/software/forge/workspace.yaml`
- `workspaces/software/forge/context-pack.yaml`
- `scripts/validate_scaffold.py`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`
- `progress.md`
- `progress-history.md`

## Requirements

- The validation entry must be deterministic and local: no network, no credentials, no Runtime dependency.
- It must parse schemas and canonical YAML, validate `LifeformSpec`, `WorkflowSpec`, and `ContextPack`, and run semantic checks for start node, end nodes, node actor refs, next/rules target refs, and workspace/context-pack/lifeform links.
- Error output must include file path plus field or semantic relation and reason.
- `scripts/validate_scaffold.py` must remain scaffold-only evidence, not the canonical release gate.
- Tests should demonstrate passing happy path and representative semantic failures.
- Review artifacts must stay under `docs/reviews/`, not under `docs/releases/<version>/reviews/`.

## Requested Output

1. Overall judgment: `PASS`, `PASS_WITH_MINOR`, or `NOT_PASS`.
2. Findings ordered by severity, with file/line references when possible.
3. Whether release acceptance/evidence updates are sufficient.
4. Required disposition actions before delivery.
