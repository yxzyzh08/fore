I have all the evidence I need. Below is the read-only review.

---

# Forge 0.1 Canonical Asset Validation — Read-Only Review

**Reviewer:** Claude Opus 4.7 (read-only, effort=max)
**Date:** 2026-05-01
**Target:** Validation slice for `F0.1-REQ-3`, `F0.1-REQ-4`, `F0.1-REQ-5`, `F0.1-REQ-6`
**Note on verification:** I requested permission to run `python3 -m unittest`, `python3 -m forge validate ...`, and `python3 scripts/validate_scaffold.py`; the calls were denied. Findings below are based on static reading of source, schemas, canonical YAML, tests, and acceptance/evidence docs. The user's `progress.md`/`progress-history.md` already record those three commands as passing on 2026-05-01, but they were not re-confirmed during this review.

## 1. Overall Judgment

**`PASS_WITH_MINOR`**

The slice cleanly separates scaffold validation from canonical validation, the CLI entry is local/deterministic with no Runtime dependency, error output carries `path: field: reason`, and tests cover the happy path and four representative failures (start node, node actor, next target, context-pack lifeform link) plus an end-to-end CLI subprocess. Acceptance checklist and evidence index are updated by requirement ID, and review artifacts live under `docs/reviews/`. Several minor gaps remain that should be dispositioned before delivery; none of them block the release gate intent of the four requirements.

## 2. Findings (ordered by severity)

### Major

**M1. Unhandled `FileNotFoundError` for invalid `lifeform_id` / `workspace_id` (forge/validation.py:182-184, forge/__main__.py:18-24).**
`load_yaml(root / lifeform_path)` raises a bare `FileNotFoundError` (and similarly for the workspace and context-pack) when an unknown ID is passed. `__main__.main` does not catch it, so a user typo prints a Python traceback to stderr instead of a structured `path: field: reason` error. The slice prompt states *"Error output must include file path plus field or semantic relation and reason."* Add an explicit pre-existence check (or wrap the loads) and return a `ValidationError` like `lifeforms/<id>/lifeform.yaml: file: missing canonical asset`.

**M2. Schema coverage of `SkillSpec` is asymmetric vs. F0.1-REQ-5 (forge/validation.py:186-201).**
The review prompt scopes JSON-Schema validation to LifeformSpec / WorkflowSpec / ContextPack, which the implementation matches. However, `F0.1-REQ-5` in `docs/releases/0.1/scope/requirements.md:131` explicitly lists `SkillSpec` alongside the other three for *"核心必填字段"* coverage. There is no canonical SkillSpec instance in this slice, but the canonical validator never references `schemas/skill.schema.json`. Either tighten the prompt scope language and the requirement footnote to acknowledge that 0.1 has no standalone SkillSpec instance to validate, or add a note in `evidence-index.md` that `skill.schema.json` is parsed only by `validate_scaffold.py` because `research-dev` 0.1 expresses skills via `skill_policy` only. Today neither place explains the asymmetry.

### Minor

**m1. `validate_workspace_links` is brittle to relative-path notation (forge/validation.py:141-149).**
`expected_context_pack_path = workspace_path.parent / str(workspace.get("context_pack", ""))` is compared with `!=` against `context_pack_path`. Today `workspace.context_pack: context-pack.yaml` works, but `./context-pack.yaml` would compare unequal to `workspaces/software/forge/context-pack.yaml`. Normalize via `Path(...).as_posix()` or `os.path.normpath` before comparing, and add a regression test (e.g., the leading `./` form).

**m2. `validate_workflow_semantics` only enforces `end_nodes` for `mode == "task_workflow"` (forge/validation.py:78-79).**
`service_workflow` is in scope per `schemas/workflow.schema.json:18-22`. There is no semantic check for `service_workflow` (no validation that `standby_node` is in `nodes`, no validation that triggers reference real nodes). For 0.1 `research-dev` is `task_workflow`, so this is forward-looking. Either add a TODO/comment and call this out in `tracks/01-schema-and-validation/notes.md`, or add the missing checks now and one test. Today the gap is silent.

**m3. `next` target may resolve to an `end_node`, but `end_nodes` items are not required to be disjoint from `nodes` (forge/validation.py:64-66).**
`valid_targets = node_ids | terminal_ids` accepts both. Two issues: (1) if a string appears in both `nodes` and `end_nodes`, it is silently a duplicate and not flagged; (2) there is no test that `next: <end_node>` is actually permitted (the `reflect -> delivered` edge in `lifeform.yaml:65-71` exercises it, but only via the happy-path test). Adding a focused test would lock the contract in.

**m4. Several semantic checks are untested (tests/test_canonical_validation.py).**
- `rules.then` invalid target (forge/validation.py:106-115)
- `context_pack.workspace_id` mismatch (forge/validation.py:160-167)
- `workspace.context_pack` mismatch (forge/validation.py:141-149)
- `workspace.lifeform_id` mismatch (forge/validation.py:132-139)
- `mode == "task_workflow"` with empty `end_nodes`
The prompt asks for *"representative semantic failures"*; what's there is representative but slim. Add one test per untested branch, or note explicitly in `tracks/01-schema-and-validation/notes.md` which branches are intentionally untested.

**m5. JSON Schemas are deliberately minimal — `additionalProperties: true` + `actors`/`nodes` typed only as `object` (schemas/lifeform.schema.json:60, schemas/workflow.schema.json:38-43, schemas/context-pack.schema.json:51).**
Many obvious mistakes (e.g., `nodes: []` instead of `{}`) would slip past JSON Schema and only fail later. F0.1-REQ-5 calls for *"核心必填字段"* coverage, which is met, but Track 01 acceptance (`docs/releases/0.1/tracks/01-schema-and-validation/acceptance.md`) does not document this minimality decision. Add a one-liner in track notes (or in `docs/concepts/lifeform-spec.md`) that 0.1 schemas are intentionally permissive on inner structure and rely on `validation.py` semantic checks plus 0.2 schema tightening.

**m6. `progress.md` row marks `Canonical Asset Validation` as `completed` while the blockers section (`progress.md:25`) still flags the review as pending.**
That is internally consistent if `completed` refers to implementation rather than review closure, but a casual reader could read it as "all done." Suggest either downgrading the row to `active` until disposition lands, or adding "(review pending)" in the artifact column. The same row references `tests` covering "代表性语义错误" — once m4 is dispositioned this row will be more defensible.

**m7. `evidence-index.md:11-14` lists three commands as "Complete (2026-05-01)" but does not link to a captured stdout/log.**
0.1 evidence discipline allows command output as evidence, but there is no archived run output. For a deterministic local entry this is low-risk, but a one-line `examples/validation-runs/2026-05-01.txt` (or similar) makes evidence verifiable later. Optional.

**m8. `forge/__main__.py:23` prints to stdout on both pass and fail.**
Failure output today goes to stdout. Convention is to send failure messages to stderr so CI logs separate them. Minor; not required by the slice spec.

**m9. `validate_canonical_assets` always loads `workspaces/software/<workspace_id>/context-pack.yaml` regardless of `workspace.context_pack` (forge/validation.py:179-184).**
The check then verifies workspace's `context_pack` field points at that file — so a misconfigured workspace fails by file-mismatch error rather than by file-not-found. Behavior is correct; document it in the function docstring or add a brief comment so future readers don't assume the workspace's `context_pack` field is honored as a path.

**m10. `lifeform.id` is not cross-checked against the directory name (`lifeforms/<id>/lifeform.yaml`).**
A drift between directory and `id` field would not be caught. F0.1-REQ-3 does not mandate this, but it is a cheap, one-line semantic check that prevents a foot-gun. Optional.

## 3. Acceptance & Evidence Sufficiency

- `docs/releases/0.1/acceptance/checklist.md:23-28` updates the four requirements to `[x]` with command-output verification methods. The wording for `F0.1-REQ-6` correctly distinguishes scaffold-only evidence from canonical release-gate evidence.
- `docs/releases/0.1/acceptance/evidence-index.md:11-14` and the change log entry at line 64 cleanly attribute the new evidence to the four requirement IDs.
- `scripts/validate_scaffold.py` adds the new files (forge/, tests/) and the canonical-validation review artifacts (lines 33-36) without elevating itself to canonical gate. Good.
- `docs/reviews/release/0.1-canonical-validation/` contains README, prompt, empty review report (1 line), and pending disposition. Layout matches `AGENTS.md` repo governance — no `docs/releases/0.1/reviews/` directory was created (verified via `Grep`; matches are only references *to* `docs/reviews/`).
- `progress.md` and `progress-history.md` reflect the implementation; the dashboard row should be tightened (m6) once this disposition lands.

Sufficient overall, with the m6/m7 nits to consider.

## 4. Required Disposition Actions Before Delivery

The following must be recorded in `docs/reviews/release/0.1-canonical-validation/2026-05-01-disposition.md` (`accepted` / `rejected` / `deferred` per item) before declaring the slice delivered:

1. **M1** — Decide whether to harden CLI error path for missing canonical files now or defer to 0.1.x. If accepted, expected change is a small wrapper in `validate_canonical_assets` plus one test. Recommend accept.
2. **M2** — Either tighten the F0.1-REQ-5 wording (drop SkillSpec from the canonical-validation enumeration with a footnote) or add a no-op SkillSpec validation hook plus a note in evidence index. Recommend accept-and-clarify in `requirements.md` + `evidence-index.md`, since there is no SkillSpec instance to validate in 0.1.
3. **m1, m2, m3, m4** — Pick a subset to land now (recommend at least m1 path normalization + m4 untested branches) and explicitly defer the rest with a track note in `docs/releases/0.1/tracks/01-schema-and-validation/notes.md`.
4. **m5** — Add a one-line schema-minimality note to `tracks/01-schema-and-validation/notes.md` or `docs/concepts/lifeform-spec.md`.
5. **m6** — Update `progress.md:17` to either `active (review pending)` or to `completed` *after* this disposition is filed.
6. **m7, m8, m9, m10** — Optional; record `deferred` if not actioned now.

After disposition is filed, append a `progress-history.md` entry summarizing accepted/deferred items and re-run the three validation commands as the closing evidence; update `progress.md` accordingly per `AGENTS.md` Progress & Status rules.

---

**Bottom line:** the slice is technically sound and matches the prompt's intent. Land the disposition for the items above, decide on M2's wording, and the four-requirement validation gate is closable.
