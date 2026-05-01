# Research-Dev Bootstrap Conflict Report

## Status

No blocking conflict recorded for the initial 0.1 research-dev bootstrap example.

## Checked Sources

- `AGENTS.md`
- `CLAUDE.md`
- `docs/releases/0.1/scope/requirements.md`
- `lifeforms/research-dev/lifeform.yaml`
- `workspaces/software/forge/context-pack.yaml`

## Rule

If Lifeform policy conflicts with Workspace local instructions, Forge must not silently overwrite local rules. It should record the conflict, explain impact, recommend a resolution, and link the human disposition.

## Minimal Conflict Record Template

```yaml
session_id: design-session-2026-04-30-research-dev-bootstrap
conflicting_source: AGENTS.md
local_rule: Local workspace instruction has priority.
proposed_lifeform_rule: Proposed generated instruction would replace local rule.
impact: Could erase user-authored project policy.
recommended_resolution: Keep local rule and update ContextPack projection instead.
disposition_ref: examples/design-sessions/research-dev-bootstrap/approvals/approve-research-dev-draft.yaml
```
