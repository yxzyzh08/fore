# Claude Code Review Prompt: Forge 0.1 Release Gate Sweep

You are performing a read-only review of the Forge 0.1 release gate. Do not modify files.

## Repository

`/home/cgs/github_projects/forge`

## Product Context

Forge is an AI lifeform factory / control plane. Hermes and OpenClaw are runtime engines. Claude Code and Codex are executor tools, not first-class Forge runtimes.

Forge docs use Chinese body text. Release docs live under `docs/releases/<version>/` with bare versions such as `0.1`; review artifacts live only under `docs/reviews/`.

## Review Goal

Determine whether the 0.1 release package is internally consistent and ready for release-gate sign-off after the latest sweep.

Focus on:

1. `docs/releases/0.1/acceptance/checklist.md` and `docs/releases/0.1/acceptance/evidence-index.md` trace all `F0.1-REQ-*` and `F0.1-XREQ-*` requirements to concrete evidence.
2. `docs/releases/0.1/handoff/`, `docs/releases/0.1/tracks/*`, `docs/releases/0.1/scope/*`, and `docs/releases/0.1/design-contract.md` do not contain stale 0.1 must-have pending/blocker language.
3. Carryover items are explicitly deferred and do not block 0.1 release.
4. Review artifacts remain under `docs/reviews/`; there is no `docs/releases/0.1/reviews/` directory.
5. Validation commands are sufficient and reproducible:
   - `python3 scripts/validate_scaffold.py`
   - `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v`
   - `python3 -m forge validate research-dev --workspace forge`
   - `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev`

## Files to Inspect

- `AGENTS.md`
- `progress.md`
- `progress-history.md`
- `docs/releases/0.1/README.md`
- `docs/releases/0.1/scope/requirements.md`
- `docs/releases/0.1/scope/prd-delta.md`
- `docs/releases/0.1/scope/open-questions.md`
- `docs/releases/0.1/design-contract.md`
- `docs/releases/0.1/acceptance/checklist.md`
- `docs/releases/0.1/acceptance/evidence-index.md`
- `docs/releases/0.1/handoff/canonical-doc-updates.md`
- `docs/releases/0.1/handoff/carryover.md`
- `docs/releases/0.1/handoff/release-notes-draft.md`
- `docs/releases/0.1/tracks/*/*.md`
- `scripts/validate_scaffold.py`
- `forge/validation.py`
- `forge/projection.py`
- `tests/test_canonical_validation.py`
- `tests/test_hermes_projection.py`

## Output Format

Return a concise Markdown report with:

- Verdict: PASS / PASS_WITH_MINOR / REQUEST_CHANGES / BLOCKED
- Blocking Findings
- Important Findings
- Minor Findings
- Release-Gate Evidence Checked
- Recommended Disposition

Use file paths and line numbers where possible. If there are no findings in a category, state `None`.
