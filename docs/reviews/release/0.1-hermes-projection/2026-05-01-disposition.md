# Hermes Projection Review Disposition

Review report: `docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.md`
Verdict: `PASS_WITH_MINOR`
Disposition status: accepted/applied for release-blocking cleanup; non-blocking carryover recorded.

## Summary

Claude Code found no blocking issues for `F0.1-REQ-7` / `F0.1-XREQ-2` / `F0.1-XREQ-3`. The implementation, sample projection, manifest, drift detection, and tests satisfy the 0.1 Hermes Projection contract after the disposition updates below.

## Findings

| ID | Review Finding | Decision | Changes |
|----|----------------|----------|---------|
| N1 | `progress.md` / `progress-history.md` still showed Hermes projection as pending. | Accepted / applied | Updated `progress.md` to mark Hermes Runtime Projection completed and appended this task to `progress-history.md`. |
| N2 | Review report/disposition placeholders were incomplete. | Accepted / applied | Saved the Claude Code report at the expected review path and replaced this disposition with per-finding decisions. |
| N3 | `docs/architecture/runtime-adapters.md` manifest example omitted `workspace.yaml` and used an outdated timestamp. | Accepted / applied | Updated manifest example to include `workspaces/software/forge/workspace.yaml` and align with the 0.1 sample timestamp. |
| N4 | `generated_at` is deterministic rather than wall-clock compile time. | Accepted / documented; carryover | Documented 0.1 semantics in `docs/architecture/runtime-adapters.md` and Track 02 notes; added 0.2 carryover for provenance improvement. |
| N5 | Sample projection embeds canonical workspace absolute root. | Accepted as carryover | Added 0.2 carryover for `${WORKSPACE_ROOT}` or relative-root convention. |
| N6 | Additional error-path tests would improve confidence. | Accepted / applied | Added tests for malformed manifest JSON, wrong `runtime.target`, and canonical-validation failure through compile. |
| N7 | Default-build CLI test deleted `build/hermes/research-dev`. | Accepted / applied | Refactored CLI test to use explicit temp `--output`; added separate default path assertion. |

## Verification After Disposition

- `python3 -m unittest tests.test_hermes_projection.HermesProjectionTests.test_projection_validation_rejects_malformed_manifest_json tests.test_hermes_projection.HermesProjectionTests.test_projection_validation_rejects_wrong_runtime_target tests.test_hermes_projection.HermesProjectionTests.test_compile_returns_canonical_validation_failure tests.test_hermes_projection.HermesProjectionTests.test_cli_compile_projection_writes_requested_output tests.test_hermes_projection.HermesProjectionTests.test_default_output_dir_points_to_build_tree -v` passed during N6/N7 fix.
- Full final validation is recorded in `examples/validation-runs/2026-05-01-hermes-projection.txt` and the final task delivery notes.

## Residual Risks

- The sample projection remains an evidence artifact, not a portable runtime package, because `workspaces/software/forge/workspace.yaml` still contains a local absolute root.
- `generated_at` is intentionally deterministic for 0.1; future releases should revisit timestamp semantics when projection provenance is tied to commits or release builds.
