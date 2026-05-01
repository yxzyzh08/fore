I have enough material for the review. Note: the suggested verification commands (`python3 -m forge ...`, `python3 -m unittest ...`, `python3 scripts/validate_scaffold.py`) require permission approval and were declined; I've relied on the captured run at `examples/validation-runs/2026-05-01-hermes-projection.txt` plus static reading of all listed files.

---

# Forge 0.1 Hermes Projection Review

**Verdict: PASS_WITH_MINOR**

The Hermes Adapter implementation, sample projection, manifest, drift detection, and tests satisfy `F0.1-REQ-7`, `F0.1-XREQ-2`, and `F0.1-XREQ-3` as written. No blocking bugs or boundary violations were found. A handful of doc/provenance/process gaps should be cleaned up at disposition time, plus three small test/UX hardening opportunities deferrable to 0.2.

## Blocking Findings

None.

## Non-Blocking Findings (severity-ordered)

### N1 — `progress.md` and `progress-history.md` not yet reflecting Hermes projection delivery
- **Where:** `progress.md:18` (`Hermes Runtime Projection | pending`), `progress.md:23-24` (blocker still says “Hermes Adapter compile output 尚未实现”), `progress.md:27-30` (next-steps list work that is already done), `progress-history.md:3-8` (no 2026-05-01 entry covering Hermes projection implementation).
- **Why it matters:** `evidence-index.md:15,19` already mark `F0.1-REQ-7` and `F0.1-XREQ-3` Complete; track tasks/acceptance are all `[x]`. The dashboard contradicts the evidence and the chronicle has no record of how/when the implementation landed. `F0.1-XREQ-4` (`AGENTS.md:49-76`) requires both files to be reconciled before delivery.
- **Disposition:** Accept. Update `progress.md` to mark `Hermes Runtime Projection` Complete (with link to 0.1 Hermes review disposition once filled), shift blockers/next-steps to remaining items only, and append a `2026-05-01 - HH:MM codex: ...` history entry summarizing implementation + Claude review + disposition. Must be done as part of this review's disposition step.

### N2 — `2026-05-01-claude-opus-4.7-review.md` is an empty placeholder
- **Where:** `docs/reviews/release/0.1-hermes-projection/2026-05-01-claude-opus-4.7-review.md` (1 line, no content); `2026-05-01-disposition.md:3` says `Status: pending review`.
- **Why it matters:** The scaffold validator and evidence index point to this file as the review artifact. Until it contains the actual report, evidence is incomplete.
- **Disposition:** Accept. Save the contents of this Markdown report into the placeholder file, then transition the disposition file from `pending review` to per-finding accept/reject decisions.

### N3 — `docs/architecture/runtime-adapters.md` example manifest drifted from implementation
- **Where:** `docs/architecture/runtime-adapters.md:73-85`. The illustrative manifest lists only `lifeform.yaml` and `context-pack.yaml` under `sources` (omits `workspace.yaml`) and uses `generated_at: 2026-04-30T00:00:00Z`. The implementation (`forge/projection.py:103-114`, `examples/projections/hermes/research-dev/.forge/manifest.json:15-29`) records all three sources and uses `2026-05-01T00:00:00Z`.
- **Disposition:** Accept. Update the architecture sample to include the workspace source and the actual `generated_at` value, or rewrite as a generic placeholder with `<N source files>`.

### N4 — `generated_at` is a frozen constant, not the actual compile time
- **Where:** `forge/projection.py:16` (`GENERATED_AT = "2026-05-01T00:00:00Z"`).
- **Why it matters:** Determinism is desirable, but a manifest field literally named `generated_at` that never changes confuses provenance: a projection generated months later still claims the 2026-05-01 timestamp. Tests assert this exact value (`tests/test_hermes_projection.py:64`), so any future change to the constant is a one-shot tax.
- **Disposition:** Accept (deferrable). Either (a) document explicitly in `runtime-adapters.md` and the manifest field semantics that 0.1 `generated_at` is a fixed schema-baseline date, not wall-clock time, or (b) plan a 0.2 change to derive it from canonical source mtimes / git commit time so determinism is preserved without misleading naming.

### N5 — Sample projection embeds absolute local path
- **Where:** `examples/projections/hermes/research-dev/profile.yaml:13` (`root: /home/cgs/github_projects/forge`), inherited from `workspaces/software/forge/workspace.yaml:5`.
- **Why it matters:** Anyone recompiling on a different machine to `examples/...` will produce a different `profile.yaml`, source checksum, and baseline hash — diff will fail on PRs from other contributors. The root cause is a canonical-asset choice, not a projection bug, so the fix may be out of scope for `F0.1-REQ-7`, but the projection inherits the leak.
- **Disposition:** Note for 0.2; out of scope for this review. Optional follow-up: introduce a `${WORKSPACE_ROOT}` token or relative-root convention in canonical workspace specs.

### N6 — Test gap: malformed manifest JSON, missing-canonical-asset path through `compile`, and wrong `runtime.target`
- **Where:** `tests/test_hermes_projection.py:20-198`. Existing 12 tests cover the happy path and main drift modes. Not exercised: `validate_hermes_projection` JSON decode failure (`forge/projection.py:371-374`), `_manifest_errors` missing-field branch (`forge/projection.py:336-348`), and `compile_hermes_projection` returning a canonical-validation failure (`forge/projection.py:310-312`).
- **Disposition:** Accept (small). Add three targeted tests; cheap and increase confidence in error pathways without changing implementation.

### N7 — Default-build CLI test uses real `build/hermes/research-dev/` and `rmtree`s it
- **Where:** `tests/test_hermes_projection.py:165-183`.
- **Why it matters:** If a developer is actively working in that build dir, running tests deletes their content. Low risk because `build/` is intended as a generated working dir, but the test should at least skip or back up rather than silently clobber.
- **Disposition:** Note. Optional: refactor the test to invoke the CLI with `--output` pointing at a temp dir and rely on a separate, lighter assertion that the default path is what `default_hermes_output_dir` returns.

## Evidence Gaps

- I could not execute `python3 -m forge compile ...`, `python3 -m forge validate-projection ...`, `python3 -m unittest tests.test_hermes_projection -v`, or `python3 scripts/validate_scaffold.py` directly because the harness required approval. I relied on the captured run at `examples/validation-runs/2026-05-01-hermes-projection.txt` (12/12 tests `OK`; compile + validate-projection both pass). Re-running these once after disposition updates will confirm the sample projection still validates against the regenerated baseline hash.
- No captured run for `validate_scaffold.py` is present in `examples/validation-runs/`; the latest scaffold-pass evidence is reported only in `progress.md:34`.

## Residual Risks

- Drift between canonical `workspace.yaml` (absolute path) and the checked-in sample projection means cross-machine reproducibility is fragile (N5). Until canonical workspace `root` is normalized, the `examples/projections/hermes/research-dev/` artifact is effectively author-specific evidence rather than a reproducible build target.
- `GENERATED_AT` constant ties test invariants to a fixed date; future regeneration of the sample (e.g., when canonical assets change) requires synchronously bumping the constant and the test assertion, or the sample's manifest baseline silently drifts. Worth tracking in 0.2 backlog (N4).
- `compile_hermes_projection` rewrites a *valid* existing projection without `--force`; behaviour is byte-idempotent today, but if any non-determinism slips into projection serialization later (e.g., timestamp-tagged content), this becomes a silent overwrite path. Not currently exploitable.

## Recommended Disposition Summary

| Finding | Action | Owner |
| --- | --- | --- |
| N1 | Reconcile `progress.md` + append `progress-history.md` entry | codex (this disposition) |
| N2 | Save this report into the empty review file; fill disposition statuses | codex (this disposition) |
| N3 | Update `runtime-adapters.md` example manifest | codex (this disposition) |
| N4 | Document `generated_at` semantics now; plan real timestamp source for 0.2 | codex / handoff |
| N5 | Track in 0.2 carryover; not blocking 0.1 | handoff |
| N6 | Add three error-path tests | codex (this disposition or 0.2) |
| N7 | Harden default-build test or move to temp dir | codex (this disposition or 0.2) |

After N1–N3 are applied and the captured commands re-run, 0.1 `F0.1-REQ-7` / `F0.1-XREQ-2` / `F0.1-XREQ-3` are ready for release-gate sign-off.
