Validation commands run; now compiling the review report.

# Forge 0.1 Release Gate Sweep — Read-Only Review Report

**Reviewer:** Claude Code (Opus 4.7), read-only
**Date:** 2026-05-01
**Scope:** `docs/releases/0.1/` release package + supporting validation scripts and tests

## Verdict

**PASS_WITH_MINOR**

The 0.1 must-have content (requirements, acceptance, evidence, validation code, projection) is internally consistent and traces cleanly. Three small follow-ups remain — all of them are the natural close-out of this very review and a stale numeric claim that should be updated once the disposition lands.

## Blocking Findings

None. The substantive release content is consistent. Items below are the natural close-out of this review and do not require new design work.

## Important Findings

### I1. `python3 scripts/validate_scaffold.py` currently fails (exit=1)

```
Missing expected files:
- docs/reviews/release/0.1-release-gate/2026-05-01-disposition.md
```

`scripts/validate_scaffold.py:41-44` was updated in this sweep to include the four release-gate review files:

```
docs/reviews/release/0.1-release-gate/README.md
docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.prompt.md
docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md
docs/reviews/release/0.1-release-gate/2026-05-01-disposition.md
```

Disk state: README + prompt are present; the report file (`2026-05-01-claude-opus-4.7-review.md`) is a 0-byte placeholder; the disposition file does not exist. Until both are populated, the validator — which is one of the four release-gate validation commands listed in the prompt — will fail.

This is expected mid-review state, not a defect in the release content. It will resolve once this report is written into the placeholder and Codex writes the disposition.

### I2. Stale "91 expected files" claim now mismatches the validator

The validator's `EXPECTED_FILES` list has 95 entries (`scripts/validate_scaffold.py:11-107`). Two locations still cite the prior count of 91:

- `progress.md:33` — "`python3 scripts/validate_scaffold.py` 通过于 2026-05-01，检查 91 个 expected files 和 JSON schema syntax."
- `docs/releases/0.1/acceptance/evidence-index.md:16` — `F0.1-REQ-8` row references "`python3 scripts/validate_scaffold.py`（91 expected files）".

After the disposition is written and the validator passes again, both lines should be updated to "95 expected files".

## Minor Findings

### m1. Empty release-gate review report file

`docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md` exists with zero bytes. The scaffold validator only checks file existence, not content, so this currently passes the file-existence assertion. The natural close-out is to overwrite it with this report.

### m2. "Pending" headers in fully-resolved sections

`docs/releases/0.1/handoff/canonical-doc-updates.md:16-19` and `docs/releases/0.1/acceptance/evidence-index.md:55-57` keep `## Pending` / `## Pending Evidence` headers whose body is "无 0.1 must-have ... pending". The wording is unambiguous, but a reader skimming for stale pending markers might pause on the heading. Optional cleanup: rename to `## Pending Status` or fold into a one-line "no pending" note.

### m3. Carryover overlaps with `F0.1-WONT-*` (informational)

`docs/releases/0.1/handoff/carryover.md` re-lists items that are explicitly `F0.1-WONT-*` in `scope/requirements.md` (e.g., OpenClaw Adapter prototype = `F0.1-WONT-4`; Evolution Proposal Generator = `F0.1-WONT-5`; Web/TUI = `F0.1-WONT-2`). Both framings are internally consistent (WONT for 0.1 scope, carryover as 0.2 candidate). No change required, just noting that some readers may wonder whether a WONT item can also be a carryover. The carryover.md "Rule" sentence at the bottom mitigates this.

### m4. `progress.md:11` still characterizes 文档治理 as "Claude Code review dispositions 已处理"

That summary line predates the in-flight release-gate review. After the release-gate disposition is processed it will become accurate again; flagging only because the dashboard claims "all" dispositions are processed while this review's disposition is still pending.

## Release-Gate Evidence Checked

| Item | Result |
| --- | --- |
| `acceptance/checklist.md` traces every `F0.1-REQ-1..8` and `F0.1-XREQ-1..4` to `[x]` with verification method + evidence | Pass (`acceptance/checklist.md:23-34`) |
| `acceptance/evidence-index.md` lists Complete evidence for every Must-Have/Cross-Cutting requirement | Pass (`evidence-index.md:9-20`) |
| `F0.1-SHOULD-*` items either Complete or explicitly carryover-tracked | Pass (`F0.1-SHOULD-3` Complete; `F0.1-SHOULD-4` Partial → carryover noted at `evidence-index.md:22, 57`) |
| `handoff/release-notes-draft.md` matches scope and validation commands | Pass |
| `handoff/canonical-doc-updates.md` declares no must-have pending | Pass (`canonical-doc-updates.md:16-19`) |
| `handoff/carryover.md` items consistent with `prd-delta.md` Deferred + `F0.1-WONT-*` | Pass |
| `scope/open-questions.md` declares no blocker | Pass (`open-questions.md:7`) |
| `design-contract.md` 0.1 Completion Status section reflects "all three contracts landed" | Pass (`design-contract.md:7-9`) |
| Tracks 00–03 `tasks.md` / `acceptance.md` all `[x]`, with explicit "Remaining Dependencies" closure | Pass |
| No version-internal `docs/releases/0.1/reviews/` directory | Pass (`ls docs/releases/0.1/` shows only `acceptance/`, `handoff/`, `scope/`, `tracks/`, plus top-level `.md` files) |
| All review artifacts under `docs/reviews/` | Pass (`docs/reviews/{prd,release,repo-governance}/...`) |
| `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v` | **Pass** — 34 tests OK |
| `python3 -m forge validate research-dev --workspace forge` | **Pass** — "Canonical asset validation passed." |
| `python3 -m forge validate-projection hermes examples/projections/hermes/research-dev` | **Pass** — "Hermes projection validation passed." |
| `python3 scripts/validate_scaffold.py` | **Fails (expected mid-review)** — missing release-gate disposition file (see I1) |

## Recommended Disposition

1. **Persist this report** into `docs/reviews/release/0.1-release-gate/2026-05-01-claude-opus-4.7-review.md` (currently the 0-byte placeholder at that path).
2. **Write the disposition** at `docs/reviews/release/0.1-release-gate/2026-05-01-disposition.md`. Suggested decisions:
   - Accept I1: file lands automatically by writing the disposition itself.
   - Accept I2: update `progress.md:33` and `evidence-index.md:16` from "91 expected files" to "95 expected files".
   - Defer m2/m3 as cosmetic; leave m4 to be self-resolved by the disposition.
3. **Re-run** `python3 scripts/validate_scaffold.py` and confirm it prints "Checked 95 expected files and JSON schema syntax."
4. **Update `progress.md` and `progress-history.md`** per `AGENTS.md` Progress & Status rules: append a `2026-05-01 HH:MM claude-reviewer:` history entry summarizing this review and a `codex:` entry summarizing disposition + final scaffold-validator pass; refresh dashboard "最新验证 / 评审" with the release-gate review and disposition links.
5. After steps 1–4, 0.1 release gate is internally consistent and ready for sign-off; no further substantive changes required to release-package content.
