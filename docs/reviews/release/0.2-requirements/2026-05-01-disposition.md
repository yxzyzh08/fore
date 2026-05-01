# Forge 0.2 Requirements Review Disposition

## Status

Accepted and applied for requirements baseline. The 0.2 stable baseline can enter Runtime Result Ingestion implementation after final validation passes.

## Review Source

- Review prompt：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.prompt.md`
- Review report：`docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`
- Reviewer：Claude Code，Opus / Opus 4.7，`effort=max`，read-only。
- Reviewed requirement source：`docs/releases/0.2/scope/requirements.md`
- Disposition date：2026-05-01

## Summary

Claude Code returned `Ready with changes`. No blocking findings were reported. Non-blocking findings were accepted and applied or recorded as implementation follow-up. The baseline remains scoped to Option A `Runtime Result Ingestion Sample`; OpenClaw Adapter、`forge design` CLI 和真实 Hermes Runtime bridge 均保持 carryover / WONT。

## Accepted Recommendations

| Finding | Decision | Applied Changes |
| --- | --- | --- |
| `NB-1` progress dashboard stale after baseline stabilization | Accepted | Updated `progress.md` and `progress-history.md` after review / disposition to show stable baseline and requirements review result. |
| `NB-2` `F0.2-XREQ-2` wording inverted the `F0.2-WONT-7` boundary | Accepted | Rewrote `F0.2-XREQ-2` so approval-free long-term persistence is explicitly within the `F0.2-WONT-7` prohibited scope. |
| `NB-3` `F0.2-REQ-3` mixed validate-result tests with proposal gate semantics | Accepted | Reworded `F0.2-REQ-3` tests around schema / refs / provenance / no-canonical-write side effects, and assigned proposal gate semantics to `F0.2-REQ-4` / `F0.2-XREQ-2`. |
| `NB-4` `F0.2-REQ-4` did not cite the 0.1 approval / disposition source | Accepted | Added explicit alignment refs to `docs/concepts/learning-and-evolution.md`, the 0.1 approval example, and `docs/reviews/` disposition naming. |
| `NB-5` `F0.2-REQ-5` status readability in acceptance checklist | Accepted | Kept `[~]` for lifecycle requirements whose baseline is defined but review / implementation evidence remains pending; this disposition clarifies the boundary, and final progress updates record review completion. |
| `NB-6` `brief.md` milestone wording mixed completed and pending review | Accepted | Reworded milestone 2 as stable baseline completed with current state in requirements review / disposition. |
| `NB-7` README called Tracks 02 / 03 carryover alternatives | Accepted | Reworded README and Track 02 / 03 briefs/tasks/acceptance/notes as carryover scaffolds outside the 0.2 release gate. |
| `NB-8` Track 01 tasks split library and CLI too finely | Accepted | Merged the `forge/result_ingestion.py` library and `validate-result` CLI task into one implementation task. |
| `NB-9` `F0.2-XREQ-3` did not separate 0.1 baseline commands from 0.2 new command | Accepted | Split `F0.2-XREQ-3` into `0.1 baseline commands` and `0.2 new command`. |
| `NB-10` scaffold validator expects review artifacts after they are saved | Accepted | Review report and this disposition now exist; final validation will rerun `python3 scripts/validate_scaffold.py`. |

## Deferred Recommendations

| Item | Deferred To | Rationale |
| --- | --- | --- |
| Captured stderr examples for runtime result negative cases | Runtime Result Ingestion implementation | Requires `validate-result` CLI and tests, which are intentionally Phase 2. |
| Proposal / disposition structure validation | Runtime Result Ingestion implementation | Requires examples under `examples/runtime-results/hermes/research-dev/`. |

## Rejected Recommendations

None.

## Applied Files

- `docs/releases/0.2/README.md`
- `docs/releases/0.2/brief.md`
- `docs/releases/0.2/scope/requirements.md`
- `docs/releases/0.2/acceptance/checklist.md`
- `docs/releases/0.2/acceptance/evidence-index.md`
- `docs/releases/0.2/tracks/01-runtime-result-ingestion/tasks.md`
- `docs/releases/0.2/tracks/02-openclaw-adapter-prototype/brief.md`
- `docs/releases/0.2/tracks/02-openclaw-adapter-prototype/tasks.md`
- `docs/releases/0.2/tracks/02-openclaw-adapter-prototype/acceptance.md`
- `docs/releases/0.2/tracks/02-openclaw-adapter-prototype/notes.md`
- `docs/releases/0.2/tracks/03-forge-design-cli/brief.md`
- `docs/releases/0.2/tracks/03-forge-design-cli/tasks.md`
- `docs/releases/0.2/tracks/03-forge-design-cli/acceptance.md`
- `docs/releases/0.2/tracks/03-forge-design-cli/notes.md`
- `progress.md`
- `progress-history.md`
- `scripts/validate_scaffold.py`

## Verification Plan

Run before delivery:

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
```
