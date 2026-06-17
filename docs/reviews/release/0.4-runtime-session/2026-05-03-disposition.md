# Disposition: 0.4 Runtime Session

Review report: `2026-05-03-claude-review.md`

Verdict: `ACCEPTED_WITH_FIXES_AND_LIMITED_REVIEW`

## Summary

The 0.4 Runtime Session slice adds a formal local `forge run` path, RuntimeSession metadata, session lifecycle commands and project-local workflow skill. Because this changes Runtime Session manager code and project governance policy, `risk_based_review` required independent review.

## Finding Disposition

| Finding | Decision | Action |
| --- | --- | --- |
| B1 eager default evaluation | Accepted | Changed `status` / `attach` / `stop` argparse defaults to `None` and resolved the default RuntimeSession directory inside handlers. |
| B2 partial diff omitted new files | Accepted | Confirmed `launch_runtime_session()` returns `int`; noted review packaging limitation and kept deterministic tests covering command return behavior. Future review prompts should include untracked files. |
| A1 duplicated toolsets arg | Accepted as intentional for 0.4 draft | `toolsets` is stored in metadata and passed to Hermes command construction; tests keep them synchronized. |

## Validation After Fixes

Passed commands:

```bash
python3 -m unittest tests.test_forge_run tests.test_project_workflow_skill -v
python3 -m forge validate software-rd --workspace forge
python3 -m forge status
python3 -m forge attach --dry-run
python3 -m forge stop --dry-run
```

Full validation still needs a final post-progress rerun before delivery.

## Follow-up Bug Fix: Existing tmux Session

After the first real `forge run` attempt, tmux reported `duplicate session: software-rd-for-forge`. The root cause was that `launch_runtime_session()` always ran `tmux new-session` without checking whether the target session already existed.

Disposition update:

| Finding | Decision | Action |
| --- | --- | --- |
| B3 existing tmux session duplicate | Accepted | Added an existing-session check before launch; existing sessions now print the attach command instead of failing. |
| B4 multi-line launch prompt paste interrupts Hermes | Accepted | New interactive sessions now receive a short bootstrap message instructing Hermes to read `build/hermes/software-rd/runtime-session/launch-prompt.md`, instead of pasting the full prompt through tmux. |

Additional validation:

```bash
python3 -m unittest tests.test_forge_run -v
python3 -m forge run software-rd --workspace forge --dry-run --no-attach --skip-validation
python3 -m forge run software-rd --workspace forge --skip-validation --no-attach
python3 -m forge status
python3 -m py_compile forge/runtime_session.py forge/__main__.py
git diff --check
```

Review decision: no new independent Claude review was run for this follow-up. The change is a narrow Runtime Session manager regression fix with focused TDD coverage, the earlier 0.4 review already covered this module, and the fix is documented in this disposition and progress history.

## Follow-up Usability Patch: Target Project `--here`

After discussing new project development UX, the design changed from "always run in Forge workspace" to "Forge remains control plane; target project owns cwd and local context." This addresses the risk that an external project task would be polluted by Forge's `AGENTS.md` / `progress.md` context.

Disposition update:

| Finding | Decision | Action |
| --- | --- | --- |
| B5 Forge cwd polluted target project development | Accepted | Added `--here` and `--project-root`; RuntimeSession metadata now records `control_plane_root` and `target_project_root`, and tmux starts Hermes with `-c <target_project_root>`. |
| B6 launch prompt over-emphasized Forge project context | Accepted | Launch prompt now states the control plane / target project boundary and tells Hermes to prioritize target project local rules instead of treating Forge `AGENTS.md` / `progress.md` as target project rules. |
| B7 CLI unusable outside Forge checkout without packaging metadata | Accepted | Added `pyproject.toml` and packaging test for local development packaging metadata. |
| B8 Debian / Ubuntu system Python rejects direct editable install with PEP 668 `externally-managed-environment` | Accepted | Added `scripts/setup-forge-dev-env.py`, which creates a Forge-local source-linked venv without writing into system Python; updated README/runbook/requirements/tests to use `.venv/bin/python -m forge run software-rd --here`. |

Additional validation passed:

```bash
python3 scripts/setup-forge-dev-env.py
.venv/bin/python -m forge --help
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m forge run software-rd --workspace forge --dry-run --no-attach --skip-validation
(cd /tmp/forge-pep668-smoke.* && /home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --dry-run --no-attach --skip-validation)
python3 -m py_compile forge/runtime_session.py forge/__main__.py scripts/run-hermes-0.3-instance.py scripts/setup-forge-dev-env.py
git diff --check
```

Review decision: this follow-up changes Runtime Session manager behavior and packaging, so it remains in the risk-based review scope. No new Claude Code review has been run yet because this is an in-draft 0.4 usability patch with focused TDD coverage; run a fresh independent review before final 0.4 release gate or before committing as a verified release change.

## Follow-up Bug Fix: Tmux Readiness After Hermes Startup

Human reported that external `--here` launch could fail after `tmux new-session` with `can't find pane: software-rd-for-dev-workflow-skills2` during `tmux send-keys`. The failure path means the tmux session no longer existed by the time Forge tried to send the bootstrap message, usually because the Hermes process exited immediately.

Disposition update:

| Finding | Decision | Action |
| --- | --- | --- |
| B9 `send-keys` ran without confirming the newly created tmux session was still alive | Accepted | Added a post-`new-session` `tmux_session_exists()` check. If the session disappeared, Forge returns non-zero, skips `send-keys`, and prints the hermes startup command for diagnosis. |

Additional validation passed:

```bash
python3 -m unittest tests.test_forge_run -v
python3 -m unittest tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
(cd /home/cgs/github_projects/dev-workflow-skills2 && /home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --skip-validation --no-attach)
python3 -m py_compile forge/runtime_session.py forge/__main__.py scripts/run-hermes-0.3-instance.py scripts/setup-forge-dev-env.py
git diff --check
```

Review decision: no fresh independent review was run for this narrow RuntimeSession tmux readiness bug fix. It is covered by focused TDD and full deterministic validation; run a fresh independent review before final 0.4 release gate.

## Follow-up Bug Fix: Post-Startup Tmux Readiness Race

Human then reported that Forge `--here` could hit the new diagnostic immediately after `tmux new-session` even though Hermes starts correctly when inspected manually. This showed a race between `tmux new-session` returning and `tmux has-session` observing the session.

Disposition update:

| Finding | Decision | Action |
| --- | --- | --- |
| B10 Post-`new-session` readiness check could run before tmux session became visible | Accepted | Added `wait_for_tmux_session()` with short retry/backoff before sending the bootstrap message. |

Additional validation passed:

```bash
python3 -m unittest tests.test_forge_run.ForgeRunCommandTests.test_launch_waits_for_tmux_session_to_become_visible_before_bootstrap -v
(cd /home/cgs/github_projects/forge && /home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --skip-validation --no-attach)
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m py_compile forge/runtime_session.py forge/__main__.py scripts/run-hermes-0.3-instance.py scripts/setup-forge-dev-env.py
git diff --check
```

Review decision: no fresh independent review was run for this narrow tmux readiness race fix. It is covered by focused TDD, real tmux smoke, and full deterministic validation; run a fresh independent review before final 0.4 release gate.

## Follow-up Bug Fix: External `--here` Readiness Window

Human then reported the same readiness diagnostic in `/home/cgs/github_projects/dev-workflow-skills2`. Manual tmux inspection showed Hermes can start normally in that target project, so the remaining issue was the short 2.5s readiness window being too aggressive for real external startup variance.

Disposition update:

| Finding | Decision | Action |
| --- | --- | --- |
| B11 External Hermes startup can exceed the 2.5s readiness window | Accepted | Increased `TMUX_READY_ATTEMPTS` from 10 to 40, keeping the 0.25s delay and clear failure diagnostic. |

Additional validation passed:

```bash
python3 -m unittest tests.test_forge_run.ForgeRunCommandTests.test_tmux_readiness_window_allows_slow_external_hermes_startup -v
(cd /home/cgs/github_projects/dev-workflow-skills2 && /home/cgs/github_projects/forge/.venv/bin/python -m forge run software-rd --here --no-attach)
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_instance_handoff tests.test_runtime_result_ingestion tests.test_run_hermes_0_3_instance tests.test_forge_run tests.test_packaging tests.test_project_workflow_skill -v
python3 -m py_compile forge/runtime_session.py forge/__main__.py scripts/run-hermes-0.3-instance.py scripts/setup-forge-dev-env.py
git diff --check
```

Review decision: no fresh independent review was run for this narrow readiness tuning. It is covered by focused TDD, real external tmux smoke, and full deterministic validation; run a fresh independent review before final 0.4 release gate.

## Remaining Risks

- Successful Claude review used a narrowed no-tools prompt and did not inspect untracked files independently.
- RuntimeSession state remains `planned`; automatic `running` / `stopped` write-back is carryover.
- Real Hermes interactive startup is now guarded against duplicate tmux sessions, but a full interactive task smoke remains pending.
- `--here` can develop external projects but does not automatically register them as Forge canonical Workspace / ContextPack assets.
