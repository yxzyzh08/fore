# Claude Code Read-Only Review Prompt: Forge 0.2 Handoff

You are performing a read-only review of the Forge 0.2 new-session handoff.

Repository: `/home/cgs/github_projects/forge`

Read only. Do not edit files.

## Context

Human confirmed Forge 0.2 should use Option A: `Runtime Result Ingestion Sample` as the primary slice. The orchestrator wrote a handoff for starting a fresh session, because the next session should first stabilize 0.2 requirements before implementing runtime result ingestion.

## Files To Inspect

- `AGENTS.md`
- `progress.md`
- `progress-history.md`
- `docs/runbooks/forge-0.1-self-bootstrap.md`
- `docs/releases/0.2/README.md`
- `docs/releases/0.2/scope/options.md`
- `docs/releases/0.2/scope/requirements.md`
- `docs/releases/0.2/scope/open-questions.md`
- `docs/releases/0.2/tracks/00-scope-confirmation/tasks.md`
- `docs/releases/0.2/tracks/00-scope-confirmation/acceptance.md`
- `docs/releases/0.2/tracks/00-scope-confirmation/notes.md`
- `docs/releases/0.2/handoff/new-session-execution.md`

## Review Questions

1. Does the handoff clearly state the confirmed 0.2 primary slice and next gate?
2. Does it prevent scope creep into OpenClaw Adapter, `forge design` CLI, or real Hermes runtime bridge?
3. Does it preserve Forge / Runtime / Executor boundaries?
4. Does it require requirements baseline + review/disposition before implementation?
5. Does it give a new session enough exact files, commands, verification steps, and completion criteria?
6. Does it avoid instructing the next agent to commit ignored human scratch files such as `temp.md`?
7. Are there stale draft/status contradictions in the touched 0.2 docs that would confuse a new session?

## Output Format

Return a concise review with:

- Verdict: PASS, PASS_WITH_MINOR, or BLOCKED.
- Blocking findings, if any, with file/line references.
- Minor findings, if any, with file/line references.
- Suggested fixes.

Do not make changes.
