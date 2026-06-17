# Forge 0.4 Evidence Index

## Evidence By Requirement

| Requirement | Evidence | Status | Notes |
| --- | --- | --- | --- |
| `F0.4-REQ-1` | `docs/concepts/runtime-session.md`; `tests/test_forge_run.py::test_plan_contains_runtime_session_metadata_and_launch_prompt` | complete | Defines RuntimeSession boundary and metadata refs. |
| `F0.4-REQ-2` | `forge/runtime_session.py`; `forge/__main__.py`; `tests/test_forge_run.py::test_forge_run_dry_run_writes_metadata_and_prints_tmux_commands` | complete | Replaces transitional script as preferred CLI path. |
| `F0.4-REQ-3` | `tests/test_forge_run.py::test_forge_status_reports_runtime_session_metadata` | complete | Attach / stop commands derive from metadata in implementation. |
| `F0.4-REQ-4` | `lifeforms/software-rd/skills/project-workflow.md`; `tests/test_project_workflow_skill.py` | complete | Project workflow skill sets `risk_based_review`. |
| `F0.4-REQ-5` | `scripts/run-hermes-0.3-instance.py`; `docs/runbooks/run-hermes-0.3-instance.md`; `docs/runbooks/forge-0.4-runtime-session.md` | complete | 0.3 launcher remains transitional helper. |
| `F0.4-XREQ-0` | `tests/test_forge_run.py::test_forge_run_here_dry_run_uses_current_directory_as_target_project`; `tests/test_forge_run.py::test_plan_for_here_mode_keeps_forge_as_control_plane_and_targets_project_root` | complete | `--here` separates Forge control plane root from target project cwd. |
| `F0.4-XREQ-0a` | `tests/test_packaging.py::test_external_project_docs_use_pep668_safe_source_linked_venv`; `tests/test_packaging.py::test_setup_script_provides_pep668_safe_source_linked_venv`; `scripts/setup-forge-dev-env.py` | complete | External project path uses Forge-local source-linked venv and avoids PEP 668 system Python writes. |
| `F0.4-XREQ-1` | `docs/releases/0.4/scope/requirements.md`; `docs/concepts/runtime-session.md` | complete | Runtime / Executor boundary preserved. |
| `F0.4-XREQ-2` | `python3 -m unittest tests.test_forge_run tests.test_project_workflow_skill -v` | complete | Initial TDD validation passed. |
| `F0.4-XREQ-3` | RuntimeSession metadata `project_workflow_skill_ref` | complete | Launch prompt reads project-local workflow skill. |
| `F0.4-XREQ-4` | `docs/reviews/release/0.4-runtime-session/2026-05-03-claude-review.md`; `docs/reviews/release/0.4-runtime-session/2026-05-03-disposition.md`; `progress.md`; `progress-history.md` | complete | Review returned changes requested; B1 fixed, B2 disposition documents review-packaging limitation. |

## Change Log

| Date | Slice | Evidence |
| --- | --- | --- |
| 2026-05-03 | 0.4 draft start | Added RuntimeSession manager tests, implementation, project workflow skill and release package draft. |
| 2026-05-03 | 0.4 review disposition | Claude Code review found eager CLI default risk; disposition accepted and fixed it, while documenting partial-diff limitation for untracked files. |
| 2026-05-04 | PEP 668 install fix | Added `scripts/setup-forge-dev-env.py` and updated docs/tests to use a Forge-local source-linked venv, avoiding system Python writes. |
| 2026-05-03 | 0.4 here mode usability patch | Added `--here` / `--project-root`, target project cwd, project-local `.forge/runtime-sessions/`, and packaging support for editable install. |
