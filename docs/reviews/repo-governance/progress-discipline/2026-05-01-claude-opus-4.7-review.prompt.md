# Claude Code Review Prompt: Forge Progress Discipline

You are reviewing a Forge repository governance/documentation change. Read-only review only. Do not modify files.

## Review Target

Evaluate whether Forge now correctly adopts the progress dashboard/history split inspired by `../persona-agent-platform5/docs/workflow/progress.md` and `progress-history.md`, while preserving Forge-specific release-package conventions.

## Files To Review

- `AGENTS.md`
- `CLAUDE.md`
- `progress.md`
- `progress-history.md`
- `scripts/validate_scaffold.py`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`

## Expected Contract

- `progress.md` should be a concise current-state dashboard with YAML frontmatter and a stage table.
- `progress-history.md` should remain append-only history, grouped by date, with timestamped actor entries going forward.
- `AGENTS.md` must teach all executors exactly how to update both files.
- `CLAUDE.md` must point Claude Code back to `AGENTS.md` and mirror the key progress rules.
- Every completed Forge task should run Claude Code read-only review before final delivery when feasible; artifacts should live under `docs/reviews/`.
- Review artifacts must not be placed under `docs/releases/<version>/reviews/`.
- The change should not disrupt 0.1 release package conventions: bare version directories under `docs/releases/<version>/`, requirement ID tracking, and `docs/reviews/` as the review lifecycle root.

## Output Format

Return a concise review report in Markdown with:

1. Overall judgment: `PASS`, `PASS_WITH_MINOR`, or `NOT_PASS`.
2. Findings ordered by severity, with file/line references when possible.
3. Missing evidence or validation gaps.
4. Recommended disposition for each finding.

Focus on actual blockers, inconsistencies, stale instructions, or evidence gaps. If there are no findings, say so explicitly.
