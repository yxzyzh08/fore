# Claude Code Review Prompt: Forge 0.1 Hermes Projection

You are reviewing a Forge 0.1 implementation slice. Read-only review only. Do not modify files.

## Review Target

Evaluate whether the current Hermes Runtime Projection implementation satisfies Forge 0.1 requirements and keeps Forge / Runtime / Executor boundaries clear.

## Context

Forge is the control plane / factory / canonical source owner. Hermes and OpenClaw are Runtime Engines. Claude Code and Codex are Executors under runtime/workflow control, not first-class runtimes.

0.1 requirements include:

- `F0.1-REQ-7`: Hermes Adapter minimum compile output.
- `F0.1-XREQ-2`: Forge / Runtime / Executor boundary.
- `F0.1-XREQ-3`: Generated projection provenance and drift detection.
- `F0.1-XREQ-4`: Progress and evidence discipline.

## Files To Review

- `forge/projection.py`
- `forge/__main__.py`
- `tests/test_hermes_projection.py`
- `examples/projections/hermes/research-dev/profile.yaml`
- `examples/projections/hermes/research-dev/system_prompt.md`
- `examples/projections/hermes/research-dev/skills/index.md`
- `examples/projections/hermes/research-dev/memory_seed.md`
- `examples/projections/hermes/research-dev/runtime_notes.md`
- `examples/projections/hermes/research-dev/.forge/manifest.json`
- `docs/architecture/runtime-adapters.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/tasks.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/acceptance.md`
- `docs/releases/0.1/tracks/02-hermes-adapter/notes.md`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`
- `progress.md`
- `progress-history.md`

## Commands To Consider

- `python3 -m forge compile hermes research-dev --workspace forge --output examples/projections/hermes/research-dev`
- `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`
- `python3 -m unittest tests.test_hermes_projection -v`
- `python3 scripts/validate_scaffold.py`

## Review Questions

1. Does compile output include exactly the minimum 0.1 Hermes projection files and generated markers?
2. Does `.forge/manifest.json` include required minimum fields, source mapping, source checksums, runtime target, generator metadata, and drift baseline hash?
3. Does projection validation catch missing files, missing generated markers, source checksum drift, and output drift?
4. Does the implementation avoid writing Hermes-specific fields back into canonical `LifeformSpec` / `WorkflowSpec` / `ContextPack`?
5. Are CLI commands deterministic, local, and credential/network independent?
6. Are acceptance/evidence/progress updates traceable to `F0.1-REQ-7`, `F0.1-XREQ-2`, and `F0.1-XREQ-3`?
7. Are there any blocking bugs, boundary violations, missing tests, or stale/premature status claims?

## Output Format

Return a concise review with:

- Verdict: PASS / PASS_WITH_MINOR / NEEDS_CHANGES / BLOCKED
- Blocking findings, if any, with file and line references
- Non-blocking findings, if any, with file and line references
- Evidence gaps
- Recommended disposition for each finding
