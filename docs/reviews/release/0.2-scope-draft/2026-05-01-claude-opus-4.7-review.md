# Forge 0.1 Runbook + 0.2 Scope Draft — Read-Only Review

## Verdict

**PASS_WITH_MINOR**

The runbook and the 0.2 scope draft are internally consistent, accurately bound their claims, mark draft status clearly, keep Forge / Runtime / Executor boundaries intact, and recommend a plausible primary slice. Two procedural items (scaffold validator currently failing; progress files not yet updated) must be closed before delivery, but neither contradicts the substance of the documents.

## Blocking Findings

None.

## Important Findings

### I1. Scaffold validator currently fails — disposition file listed but not yet created

`scripts/validate_scaffold.py:48` adds `docs/reviews/release/0.2-scope-draft/2026-05-01-disposition.md` to `EXPECTED_FILES`, but the file does not exist (the directory only contains `README.md`, the prompt, and an empty review report). Running the validator now:

```
$ python3 scripts/validate_scaffold.py
Missing expected files:
- docs/reviews/release/0.2-scope-draft/2026-05-01-disposition.md
```

This conflicts with the runbook’s own promise that the validator should print `Forge scaffold validation passed.` (`docs/runbooks/forge-0.1-self-bootstrap.md:14-28`). It also diverges from the 0.1 pattern in `progress-history.md:5-6`, where `release-gate` review README + prompt + report + disposition were committed together with the validator update. Recommended fix: write the disposition (Codex) immediately after this review, before delivery; do not leave the validator in a failing state at the gate.

### I2. `progress.md` and `progress-history.md` not yet updated

Per `AGENTS.md:55-77` and `CLAUDE.md` (Progress Files section), any task that creates / modifies repo files must update `progress.md` and append to `progress-history.md`. The current diff (4 modified + 3 untracked top-level paths under `docs/runbooks/`, `docs/releases/0.2/`, `docs/reviews/release/0.2-scope-draft/`, `scripts/validate_scaffold.py`) is not reflected anywhere in either file. `progress-history.md` last 2026-05-01 entry is `12:29 codex: 处理 release gate review disposition...` — nothing about the 0.1 runbook, 0.2 package, validator additions, or this review. Both files must be updated as part of disposition.

### I3. `progress.md` frontmatter still scoped to 0.1 only

`progress.md:1-7` shows `current_release: 0.1`, `current_stage: release-gate`, `last_updated: "2026-05-01T12:29"`, and the body has no `## 0.2 当前状态` block. With a 0.2 draft package and Track 00 tasks (some checked) now committed, the dashboard should at minimum carry a short 0.2 awaiting-scope-confirmation row, otherwise a future reader cannot tell from the dashboard alone that 0.2 work has begun. Pick one of:

- Keep `current_release: 0.1` and add `## 0.2 当前状态` block (status: `awaiting-human-scope-confirmation`, link Track 00).
- Move `current_release` to `0.2` with a status like `scope-confirmation-draft` and keep a 0.1 historical summary.

The first option is closer to the existing dashboard idiom.

## Minor Findings

### m1. Empty review report file

`docs/reviews/release/0.2-scope-draft/2026-05-01-claude-opus-4.7-review.md` is 0 bytes, but the directory `README.md:8` already advertises it as the Claude Code review report. Expected behavior is for this file to be populated with this review’s content as part of disposition.

### m2. No `design-contract.md` parallel to 0.1

`docs/releases/0.1/design-contract.md` exists; `docs/releases/0.2/` does not have one. Acceptable while 0.2 is awaiting scope confirmation (the design contract is meaningful only after a primary slice is chosen). Track 00 implicitly schedules it via `scope/requirements.md` baseline. Worth noting so it is not forgotten after Option A is confirmed.

### m3. Track 01 acceptance commits to `RunRecord` ahead of open question

`docs/releases/0.2/tracks/01-runtime-result-ingestion/acceptance.md:4` says “Sample RunRecord 可被本地命令验证”, but `docs/releases/0.2/scope/open-questions.md:7` still asks whether to scope to `RunRecord` only or also `CaseRecord`, and `scope/requirements.md:23` says “定义 `RunRecord` 和 / 或 `CaseRecord`”. Until the question is closed, prefer “Sample runtime result record” in Track 01 acceptance to stay consistent.

### m4. Runbook Quick Start mixes inspection and validation

`docs/runbooks/forge-0.1-self-bootstrap.md:11-19` puts `git status --short --branch` directly inside the validation block, but only the next four commands map to the “Bootstrap Validation” / “Canonical asset / Hermes projection” validations described later. Consider visually separating an `Inspect` step from `Validate` so users do not interpret `git status` as a deterministic gate.

### m5. Runbook’s “Recommended 0.2 Entry” is neutral while package recommends Option A

`docs/runbooks/forge-0.1-self-bootstrap.md:253-262` enumerates the four 0.2 candidates without flagging Runtime Result Ingestion as the package recommendation. `docs/releases/0.2/brief.md:14-24` and `scope/options.md:101-104` both recommend Option A. The runbook neutrality may be intentional (no scope lock-in until human confirms), but a one-line pointer to `docs/releases/0.2/scope/options.md` for the current recommendation would help readers who only see the runbook.

## Evidence Checked

- `README.md`, `docs/index.md`, `docs/runbooks/README.md` — entry-point pointers added; consistent with new artifacts.
- `docs/runbooks/forge-0.1-self-bootstrap.md` — read in full; commands match what 0.1 actually delivers per `progress.md:13-19`. “What 0.1 Does Not Do” section (lines 244-251) correctly excludes Web/TUI, full Runtime, OpenClaw adapter, auto Lifeform generation, auto Memory/Skill固化, and Executor-as-Runtime claims.
- `docs/releases/0.2/{README.md, brief.md}` — explicitly carry `awaiting-human-scope-confirmation` and bound the recommended slice.
- `docs/releases/0.2/scope/{options.md, requirements.md, prd-delta.md, non-goals.md, open-questions.md}` — Option A bounded with deliverables/risks; requirements use draft `F0.2-*` IDs and explicitly say not yet baseline; PRD delta is conditional; non-goals exclude OpenClaw adapter when Option A is chosen; open-questions enumerated with Codex proposed minimum answers.
- `docs/releases/0.2/tracks/00-scope-confirmation/*` — Track 00 brief / tasks / acceptance / notes correctly model the confirmation flow; 2 historical tasks marked `[x]` are accurate.
- `docs/releases/0.2/tracks/01-runtime-result-ingestion/*` — recommended primary; bounded; no premature `[x]`.
- `docs/releases/0.2/tracks/02-openclaw-adapter-prototype/*`, `tracks/03-forge-design-cli/*` — both correctly marked “Candidate alternative. 未被 human 选为 primary slice 前，不进入 0.2 must-have.”
- `docs/releases/0.2/acceptance/{checklist.md, evidence-index.md}` — all entries `[ ]` / `Pending`; no premature completion claims.
- `docs/releases/0.2/handoff/{canonical-doc-updates.md, carryover.md, release-notes-draft.md}` — all conditional on confirmed scope; carryover correctly contains the alternatives if Option A is chosen.
- `ls docs/releases/0.2/` — no nested `reviews/` directory; review artifacts live only at `docs/reviews/release/0.2-scope-draft/`. Compliant with CLAUDE.md / AGENTS.md rule.
- `scripts/validate_scaffold.py` diff — adds the 4 review-artifact paths, the 27 0.2 release-package paths, and the runbook path. Determinism-preserving for paths that exist; currently fails on the missing disposition (see I1).
- `python3 scripts/validate_scaffold.py` — executed; exit 1 with single missing-file message (see I1).
- `git status --short --branch` and `git diff --stat` — confirmed scope of pending changes.
- `progress.md` and `progress-history.md` — read in full; no entry covers this batch of changes (see I2/I3).

## Recommended Disposition

| ID | Disposition |
| --- | --- |
| I1 | **Accept.** Codex must create `docs/reviews/release/0.2-scope-draft/2026-05-01-disposition.md` immediately after this review and before delivery, so `python3 scripts/validate_scaffold.py` returns 0 again. |
| I2 | **Accept.** Update `progress.md` (current state + latest review row) and append a `2026-05-01 - HH:MM codex: ...` entry to `progress-history.md` describing the runbook + 0.2 package + validator + this review’s outcome. |
| I3 | **Accept (preferred form).** Keep `current_release: 0.1` and add a `## 0.2 当前状态` block citing Track 00 and the `awaiting-human-scope-confirmation` status. Update `last_updated`. |
| m1 | **Accept.** Populate the review report file with this report’s content as part of disposition. |
| m2 | **Defer.** Post-confirmation; revisit after human selects primary slice. |
| m3 | **Accept.** Soften `tracks/01-runtime-result-ingestion/acceptance.md:4` to “Sample runtime result record” until `RunRecord` vs `RunRecord + CaseRecord` is decided. |
| m4 | **Optional.** Cosmetic; restructure Quick Start into an `Inspect` and `Validate` block. |
| m5 | **Optional.** Add a one-line pointer from runbook’s “Recommended 0.2 Entry” to `docs/releases/0.2/scope/options.md`. |

After disposition processing, re-run `python3 scripts/validate_scaffold.py`, confirm pass, and re-confirm the progress files reflect this batch and the review outcome.
