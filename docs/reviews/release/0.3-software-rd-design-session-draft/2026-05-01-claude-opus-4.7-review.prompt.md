# Claude Code Review Prompt: Forge 0.3 software-rd design-session draft

You are reviewing a Forge repository change in read-only mode.

## Review Goal

Review the 0.3 `software-rd` conversational design-session draft. This change captures the human-selected first sample Lifeform direction: a software R&D AI Lifeform that references `../dev-workflow-skills/` as an adjustable process reference. It must not prematurely create canonical Lifeform assets before human confirmation.

## Must Respect

- Do not write, edit, move, delete or generate files.
- Do not run destructive commands.
- Do not expose or print secrets. Treat credentials as `[REDACTED]`.
- Body language may be Chinese; findings first.

## Context

Forge 0.3 scope requires conversation-first Lifeform creation, Hermes-only Runtime Instance handoff, no one-command generation, and human approval before canonical assets are applied.

The reviewed draft should:

1. Capture that the sample direction is software R&D AI Lifeform.
2. Treat `../dev-workflow-skills/` as reference, not as an immutable imported SkillSpec set.
3. Preserve open questions for id/name, workspace, autonomy boundary, workflow depth, Hermes surface and learning/memory.
4. Avoid creating canonical `lifeforms/software-rd/` assets before human confirmation.
5. Keep docs/evidence/progress/scaffold consistent.
6. Keep deterministic validation evidence local.

## Files To Review

- `examples/design-sessions/software-rd-bootstrap/session.yaml`
- `examples/design-sessions/software-rd-bootstrap/transcript.md`
- `examples/validation-runs/2026-05-01-software-rd-design-session-draft.txt`
- `docs/releases/0.3/tracks/01-conversational-design-session/tasks.md`
- `docs/releases/0.3/tracks/01-conversational-design-session/acceptance.md`
- `docs/releases/0.3/tracks/03-draft-asset-approval/tasks.md`
- `docs/releases/0.3/acceptance/evidence-index.md`
- `docs/releases/0.3/handoff/release-notes-draft.md`
- `docs/releases/0.3/README.md`
- `progress.md`
- `progress-history.md`
- `scripts/validate_scaffold.py`

Useful context files:

- `docs/releases/0.3/scope/requirements.md`
- `docs/releases/0.3/scope/open-questions.md`
- `docs/releases/0.3/tracks/01-conversational-design-session/brief.md`
- `schemas/lifeform-design-session.schema.json`
- `examples/design-sessions/research-dev-bootstrap/session.yaml`

## Commands You May Run Read-Only

- `git diff --stat`
- `git diff -- <reviewed files>`
- `python3 scripts/validate_scaffold.py`
- A read-only schema validation command for the two design-session YAML files.

## Output Format

Findings first, ordered by severity.

For each finding:

- Severity: `blocking` or `minor`
- File/line reference
- What is wrong
- Why it matters
- Suggested fix

Then include:

- Open questions / assumptions
- Verification run summary
- Overall verdict: one of `PASS`, `PASS_WITH_MINOR`, `READY_WITH_CHANGES`, `BLOCKED`
