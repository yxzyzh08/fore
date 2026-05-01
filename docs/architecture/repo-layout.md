# Repository Layout

Forge repo layout should keep product intent, concept specs, architecture, release packages, review artifacts, schemas, examples, build artifacts and generated projections separate.

## Proposed Layout

```text
forge/
  README.md
  docs/
    prd/
      forge-prd.md
    reviews/
      prd/
        forge-prd/
          2026-04-30-claude-review.md
          2026-04-30-claude-review.prompt.md
          2026-04-30-disposition.md
      release/
        0.1-requirements/
          2026-04-30-claude-opus-4.7-review.md
          2026-04-30-claude-opus-4.7-review.prompt.md
          2026-04-30-disposition.md
    releases/
      0.1/
        README.md
        brief.md
        design-contract.md
        scope/
          requirements.md
          prd-delta.md
          non-goals.md
          open-questions.md
        tracks/
          00-factory-architect-bootstrap/
          01-schema-and-validation/
          02-hermes-adapter/
          03-doc-lifecycle/
        acceptance/
          checklist.md
          evidence-index.md
        handoff/
          canonical-doc-updates.md
          carryover.md
          release-notes-draft.md
    architecture/
      runtime-adapters.md
      repo-layout.md
    concepts/
      lifeform-spec.md
      lifeform-design-session.md
      workflow-spec.md
      skill-spec.md
      context-pack.md
      learning-and-evolution.md
  lifeforms/
    research-dev/
      lifeform.yaml
      skills/
      context-packs/
    novelist/
      lifeform.yaml
      skills/
      context-packs/
  workspaces/
    software/
      forge/
      hermes-agent/
      openclaw/
    writing/
      novel-a/
      novel-b/
  examples/
    lifeforms/
      research-dev/
      novelist/
    design-sessions/
      research-dev-bootstrap/
        session.yaml
        conflict-report.md
        approvals/
          approve-research-dev-draft.yaml
    projections/
      hermes/
        research-dev/
      openclaw/
        research-dev/
  build/
    hermes/
      research-dev/
    openclaw/
      research-dev/
  schemas/
    lifeform.schema.json
    lifeform-design-session.schema.json
    workflow.schema.json
    skill.schema.json
    context-pack.schema.json
  forge/
    __init__.py
```

## Directory Responsibilities

| Path | Responsibility |
| --- | --- |
| `docs/prd/` | Product fact source: problem, goals, users, requirements, MVP, success metrics, open questions. |
| `docs/reviews/` | Review lifecycle records: prompts, review reports, dispositions and accepted/rejected actions. |
| `docs/releases/` | Product release packages by version: requirements, PRD deltas, tracks, acceptance evidence and handoff records; review artifacts stay in `docs/reviews/`. |
| `docs/releases/<version>/tracks/00-factory-architect-bootstrap/` | Factory Architect bootstrap, `LifeformDesignSession`, approval gate and design-session handoff workstream. |
| `docs/releases/<version>/tracks/01-schema-and-validation/` | Canonical asset examples, JSON Schema coverage and semantic validation workstream. |
| `docs/releases/<version>/tracks/02-hermes-adapter/` | Hermes-first Runtime Projection compile contract, generated markers, manifest and drift checks. |
| `docs/releases/<version>/tracks/03-doc-lifecycle/` | Release package, review artifact, evidence and progress lifecycle workstream. |
| `docs/concepts/` | Canonical concepts and spec semantics: LifeformSpec, LifeformDesignSession, WorkflowSpec, SkillSpec, ContextPack, learning. |
| `docs/architecture/` | Runtime Adapter design, repo layout, integration boundaries and engineering architecture. |
| `lifeforms/` | Canonical Lifeform assets and versioned definitions. |
| `workspaces/` | Workspace attachments and workspace-specific ContextPack data. |
| `examples/lifeforms/` | Human-readable canonical examples used for documentation and tests. |
| `examples/design-sessions/<session>/` | Committed LifeformDesignSession examples, approval records and conflict reports used as design evidence. |
| `examples/projections/<runtime>/<lifeform>/` | Committed sample Runtime Projections for review and tests; examples only, not the default generated output. |
| `build/<runtime>/<lifeform>/` | Default local build artifact output for generated Runtime Projections; should not be treated as canonical source. |
| `schemas/` | JSON Schema or equivalent validation artifacts. |
| `forge/` | CLI/library implementation when 0.1 moves beyond docs and schemas. |

## Documentation Rules

- PRD should stay product-facing and not become the schema reference.
- Detailed YAML examples belong in `docs/concepts/` or `examples/`.
- Runtime-specific compile details belong in `docs/architecture/`.
- Review artifacts belong in `docs/reviews/<doc-type>/<doc-id>/`, not beside the canonical document.
- Version-specific scope, tracks, acceptance evidence and handoff records belong in `docs/releases/<version>/`, not in the PRD.
- Release package directories use bare product versions like `0.1`, `0.2`, `0.3`, not `v0.1` or `iteration-*`.
- Release packages do not keep a version-local `reviews/` directory; they reference review evidence from `acceptance/evidence-index.md`.
- Generated Runtime/Executor projections should be clearly marked and should not become canonical source.
- `docs/prd/` is the default product fact source; `docs/requirements/` is optional and should only be added when independent requirement tracking is needed.

## Release Package Boundary

A release package is not a copy of the whole docs tree. It is a control packet for one product version:

- `brief.md` records why this version exists, what success means, and which requirement IDs each milestone covers.
- `design-contract.md` records the next design-phase contract after requirements baseline review.
- `scope/` records requirements, PRD delta, non-goals and open questions relative to canonical docs.
- `tracks/` groups work by capability slice, not by global doc category.
- `acceptance/` records checklist, evidence, review links and evidence status history for this version.
- `handoff/` records canonical doc updates, carryover and release notes draft.

## Generated Assets

Generated Runtime assets normally live under `build/<runtime>/<lifeform>/` or another ignored artifact directory. If a generated projection is committed for review, documentation or tests, it should live under `examples/projections/<runtime>/<lifeform>/` and be clearly marked as an example projection.

Projection files must not become canonical source. A generated projection should include a short generated marker and be tied to a manifest such as `.forge/manifest.json` containing source asset IDs, source checksums, runtime target, generator version and generation time.
