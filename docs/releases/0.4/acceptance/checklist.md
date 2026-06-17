# Forge 0.4 Acceptance Checklist

| Status | Requirement | Acceptance Criteria | Method | Evidence |
| --- | --- | --- | --- | --- |
| [x] | `F0.4-REQ-1` RuntimeSession concept / metadata | RuntimeSession concept exists and metadata includes projection, handoff, workflow skill and governance refs. | doc review + unit test | `docs/concepts/runtime-session.md`, `tests/test_forge_run.py` |
| [x] | `F0.4-REQ-2` Local `forge run` CLI | `forge run software-rd --workspace forge --dry-run --no-attach` writes metadata / prompt and prints Hermes/tmux commands. | unit test + dry-run | `forge/runtime_session.py`, `forge/__main__.py`, `tests/test_forge_run.py` |
| [x] | `F0.4-REQ-3` Session lifecycle commands | `forge status` reads metadata; `attach` / `stop` can derive tmux commands. | unit test | `tests/test_forge_run.py` |
| [x] | `F0.4-REQ-4` Project workflow skill | `software-rd` has project-local workflow skill with `risk_based_review`. | unit test + file review | `lifeforms/software-rd/skills/project-workflow.md`, `tests/test_project_workflow_skill.py` |
| [x] | `F0.4-REQ-5` Transitional 0.3 compatibility | 0.3 script remains; README/runbook point to 0.4 `forge run` as preferred path. | file review | `README.md`, `docs/runbooks/forge-0.4-runtime-session.md` |
| [x] | `F0.4-XREQ-0` Control plane / target project separation | `forge run --here` uses current directory as target project cwd while Forge remains control plane. | unit test + dry-run | `tests/test_forge_run.py`, `forge/runtime_session.py` |
| [x] | `F0.4-XREQ-0a` PEP 668-safe external install | External project docs and helper use a Forge-local source-linked venv instead of writing into system Python. | unit test + venv smoke | `scripts/setup-forge-dev-env.py`, `tests/test_packaging.py`, `README.md` |
| [x] | `F0.4-XREQ-1` Runtime boundary | Docs and launch prompt preserve Forge / Hermes / Executor boundary. | doc review + test | `docs/releases/0.4/scope/requirements.md`, `forge/runtime_session.py` |
| [x] | `F0.4-XREQ-2` Deterministic local validation | Dry-run and tests run without network or provider credentials. | CLI dry-run + unittest | `tests/test_forge_run.py` |
| [x] | `F0.4-XREQ-3` Skill-driven project workflow | RuntimeSession references project-local workflow skill. | unit test | `tests/test_forge_run.py` |
| [x] | `F0.4-XREQ-4` Review / progress / evidence | Review/disposition exists; progress files updated before delivery. | review artifact + progress check | `docs/reviews/release/0.4-runtime-session/`, `progress.md`, `progress-history.md` |
