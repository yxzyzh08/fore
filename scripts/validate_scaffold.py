#!/usr/bin/env python3
"""Validate the minimal Forge bootstrap scaffold."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_FILES = [
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "progress.md",
    "progress-history.md",
    "CHANGELOG.md",
    "docs/index.md",
    "docs/prd/forge-prd.md",
    "docs/reviews/README.md",
    "docs/reviews/prd/forge-prd/README.md",
    "docs/reviews/prd/forge-prd/2026-04-30-claude-review.md",
    "docs/reviews/prd/forge-prd/2026-04-30-claude-review.prompt.md",
    "docs/reviews/prd/forge-prd/2026-04-30-disposition.md",
    "docs/reviews/release/0.1-requirements/README.md",
    "docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.md",
    "docs/reviews/release/0.1-requirements/2026-04-30-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.1-requirements/2026-04-30-disposition.md",
    "docs/reviews/repo-governance/progress-discipline/README.md",
    "docs/reviews/repo-governance/progress-discipline/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/repo-governance/progress-discipline/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/repo-governance/progress-discipline/2026-05-01-disposition.md",
    "docs/reviews/release/0.1-canonical-validation/README.md",
    "docs/reviews/release/0.1-canonical-validation/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.1-canonical-validation/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/release/0.1-canonical-validation/2026-05-01-disposition.md",
    "docs/reviews/release/0.1-hermes-projection/README.md",
    "docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/release/0.1-hermes-projection/2026-05-01-disposition.md",
    "docs/reviews/release/0.1-release-gate/README.md",
    "docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/release/0.1-release-gate/2026-05-01-disposition.md",
    "docs/reviews/release/0.2-scope-draft/README.md",
    "docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/release/0.2-scope-draft/2026-05-01-disposition.md",
    "docs/reviews/release/0.2-handoff/README.md",
    "docs/reviews/release/0.2-handoff/2026-05-01-claude-opus-4.7-review.prompt.md",
    "docs/reviews/release/0.2-handoff/2026-05-01-claude-opus-4.7-review.md",
    "docs/reviews/release/0.2-handoff/2026-05-01-disposition.md",
    "docs/releases/README.md",
    "docs/releases/0.1/README.md",
    "docs/releases/0.1/brief.md",
    "docs/releases/0.1/design-contract.md",
    "docs/releases/0.1/scope/requirements.md",
    "docs/releases/0.1/scope/prd-delta.md",
    "docs/releases/0.1/scope/non-goals.md",
    "docs/releases/0.1/scope/open-questions.md",
    "docs/releases/0.1/tracks/00-factory-architect-bootstrap/brief.md",
    "docs/releases/0.1/tracks/00-factory-architect-bootstrap/tasks.md",
    "docs/releases/0.1/tracks/00-factory-architect-bootstrap/acceptance.md",
    "docs/releases/0.1/tracks/00-factory-architect-bootstrap/notes.md",
    "docs/releases/0.1/tracks/01-schema-and-validation/brief.md",
    "docs/releases/0.1/tracks/01-schema-and-validation/tasks.md",
    "docs/releases/0.1/tracks/01-schema-and-validation/acceptance.md",
    "docs/releases/0.1/tracks/01-schema-and-validation/notes.md",
    "docs/releases/0.1/tracks/02-hermes-adapter/brief.md",
    "docs/releases/0.1/tracks/02-hermes-adapter/tasks.md",
    "docs/releases/0.1/tracks/02-hermes-adapter/acceptance.md",
    "docs/releases/0.1/tracks/02-hermes-adapter/notes.md",
    "docs/releases/0.1/tracks/03-doc-lifecycle/brief.md",
    "docs/releases/0.1/tracks/03-doc-lifecycle/tasks.md",
    "docs/releases/0.1/tracks/03-doc-lifecycle/acceptance.md",
    "docs/releases/0.1/tracks/03-doc-lifecycle/notes.md",
    "docs/releases/0.1/acceptance/checklist.md",
    "docs/releases/0.1/acceptance/evidence-index.md",
    "docs/releases/0.1/handoff/canonical-doc-updates.md",
    "docs/releases/0.1/handoff/carryover.md",
    "docs/releases/0.1/handoff/release-notes-draft.md",
    "docs/releases/0.2/README.md",
    "docs/releases/0.2/brief.md",
    "docs/releases/0.2/scope/options.md",
    "docs/releases/0.2/scope/requirements.md",
    "docs/releases/0.2/scope/prd-delta.md",
    "docs/releases/0.2/scope/non-goals.md",
    "docs/releases/0.2/scope/open-questions.md",
    "docs/releases/0.2/tracks/00-scope-confirmation/brief.md",
    "docs/releases/0.2/tracks/00-scope-confirmation/tasks.md",
    "docs/releases/0.2/tracks/00-scope-confirmation/acceptance.md",
    "docs/releases/0.2/tracks/00-scope-confirmation/notes.md",
    "docs/releases/0.2/tracks/01-runtime-result-ingestion/brief.md",
    "docs/releases/0.2/tracks/01-runtime-result-ingestion/tasks.md",
    "docs/releases/0.2/tracks/01-runtime-result-ingestion/acceptance.md",
    "docs/releases/0.2/tracks/01-runtime-result-ingestion/notes.md",
    "docs/releases/0.2/tracks/02-openclaw-adapter-prototype/brief.md",
    "docs/releases/0.2/tracks/02-openclaw-adapter-prototype/tasks.md",
    "docs/releases/0.2/tracks/02-openclaw-adapter-prototype/acceptance.md",
    "docs/releases/0.2/tracks/02-openclaw-adapter-prototype/notes.md",
    "docs/releases/0.2/tracks/03-forge-design-cli/brief.md",
    "docs/releases/0.2/tracks/03-forge-design-cli/tasks.md",
    "docs/releases/0.2/tracks/03-forge-design-cli/acceptance.md",
    "docs/releases/0.2/tracks/03-forge-design-cli/notes.md",
    "docs/releases/0.2/acceptance/checklist.md",
    "docs/releases/0.2/acceptance/evidence-index.md",
    "docs/releases/0.2/handoff/canonical-doc-updates.md",
    "docs/releases/0.2/handoff/carryover.md",
    "docs/releases/0.2/handoff/new-session-execution.md",
    "docs/releases/0.2/handoff/release-notes-draft.md",
    "docs/runbooks/forge-0.1-self-bootstrap.md",
    "docs/concepts/lifeform-spec.md",
    "docs/concepts/lifeform-design-session.md",
    "docs/concepts/workflow-spec.md",
    "docs/concepts/skill-spec.md",
    "docs/concepts/context-pack.md",
    "docs/concepts/learning-and-evolution.md",
    "docs/architecture/runtime-adapters.md",
    "docs/architecture/repo-layout.md",
    "schemas/lifeform.schema.json",
    "schemas/lifeform-design-session.schema.json",
    "schemas/workflow.schema.json",
    "schemas/skill.schema.json",
    "schemas/context-pack.schema.json",
    "examples/design-sessions/research-dev-bootstrap/session.yaml",
    "examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml",
    "examples/design-sessions/research-dev-bootstrap/conflict-report.md",
    "examples/validation-runs/2026-05-01-canonical-validation.txt",
    "lifeforms/research-dev/lifeform.yaml",
    "workspaces/software/forge/workspace.yaml",
    "workspaces/software/forge/context-pack.yaml",
    "examples/projections/hermes/research-dev/.forge/manifest.json",
    "examples/projections/hermes/research-dev/profile.yaml",
    "examples/projections/hermes/research-dev/system_prompt.md",
    "examples/projections/hermes/research-dev/skills/index.md",
    "examples/projections/hermes/research-dev/memory_seed.md",
    "examples/projections/hermes/research-dev/runtime_notes.md",
    "examples/validation-runs/2026-05-01-hermes-projection.txt",
    "forge/__init__.py",
    "forge/__main__.py",
    "forge/projection.py",
    "forge/validation.py",
    "tests/test_canonical_validation.py",
    "tests/test_hermes_projection.py",
]


def main() -> int:
    missing = [path for path in EXPECTED_FILES if not (ROOT / path).exists()]
    if missing:
        print("Missing expected files:")
        for path in missing:
            print(f"- {path}")
        return 1

    for schema_path in sorted((ROOT / "schemas").glob("*.schema.json")):
        with schema_path.open("r", encoding="utf-8") as fh:
            json.load(fh)

    print("Forge scaffold validation passed.")
    print(f"Checked {len(EXPECTED_FILES)} expected files and JSON schema syntax.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
