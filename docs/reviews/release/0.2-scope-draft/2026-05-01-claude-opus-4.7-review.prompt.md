# Claude Code Review Prompt: Forge 0.1 Runbook + 0.2 Scope Draft

You are performing a read-only review of recent Forge documentation changes. Do not modify files.

## Repository

`/home/cgs/github_projects/forge`

## Product Context

Forge is an AI lifeform factory / control plane. Hermes and OpenClaw are runtime engines. Claude Code and Codex are executor tools, not first-class Forge runtimes.

Forge docs use Chinese body text. Release docs live under `docs/releases/<version>/` with bare versions such as `0.1`, `0.2`; review artifacts live only under `docs/reviews/`.

## Review Goal

Review whether the new 0.1 self-bootstrap runbook and the 0.2 release package draft are internally consistent, useful, and safe to present to the human for scope confirmation.

## Files to Inspect

- `README.md`
- `docs/index.md`
- `docs/runbooks/README.md`
- `docs/runbooks/forge-0.1-self-bootstrap.md`
- `docs/releases/0.2/README.md`
- `docs/releases/0.2/brief.md`
- `docs/releases/0.2/scope/options.md`
- `docs/releases/0.2/scope/requirements.md`
- `docs/releases/0.2/scope/prd-delta.md`
- `docs/releases/0.2/scope/non-goals.md`
- `docs/releases/0.2/scope/open-questions.md`
- `docs/releases/0.2/tracks/*/*.md`
- `docs/releases/0.2/acceptance/checklist.md`
- `docs/releases/0.2/acceptance/evidence-index.md`
- `docs/releases/0.2/handoff/*.md`
- `scripts/validate_scaffold.py`
- `progress.md`
- `progress-history.md`

## Checks

1. The runbook accurately describes 0.1 usage and does not overclaim runtime/product capability.
2. The 0.2 package clearly marks itself as draft / awaiting human scope confirmation.
3. The 0.2 package uses bare version directory `0.2`, no nested release-local reviews directory.
4. The recommended Option A (Runtime Result Ingestion Sample) is plausible and bounded.
5. Candidate alternatives are clearly carryover unless selected.
6. Draft acceptance/evidence files do not claim completion prematurely.
7. The scaffold validator includes the newly required files and remains deterministic.
8. Any current progress/history updates still needed before delivery are identified.

## Output Format

Return a concise Markdown report with:

- Verdict: PASS / PASS_WITH_MINOR / REQUEST_CHANGES / BLOCKED
- Blocking Findings
- Important Findings
- Minor Findings
- Evidence Checked
- Recommended Disposition

Use file paths and line numbers where possible. If there are no findings in a category, state `None`.
