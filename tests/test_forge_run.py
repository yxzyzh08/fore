from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge.runtime_session import (
    ROOT,
    TMUX_READY_ATTEMPTS,
    TMUX_READY_DELAY_SECONDS,
    build_runtime_session_plan,
    launch_runtime_session,
)


class ForgeRunCommandTests(unittest.TestCase):
    def run_forge(self, *args: str, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "forge", *args],
            cwd=cwd,
            check=False,
            text=True,
            capture_output=True,
        )

    def test_plan_contains_runtime_session_metadata_and_launch_prompt(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            session_dir = Path(temp_dir) / "session"

            plan = build_runtime_session_plan(
                "software-rd",
                "forge",
                runtime="hermes",
                session_dir=session_dir,
                user_query="查看当前项目状态",
                root=ROOT,
            )

            self.assertEqual("hermes", plan.runtime)
            self.assertEqual("software-rd", plan.lifeform_id)
            self.assertEqual("forge", plan.workspace_id)
            self.assertEqual("software-rd-for-forge", plan.session_name)
            self.assertEqual(session_dir / "runtime-session.json", plan.metadata_path)
            self.assertEqual(session_dir / "launch-prompt.md", plan.launch_prompt_path)
            self.assertIn("Forge 0.4 Runtime Session Launch Contract", plan.launch_prompt)
            self.assertIn("project_workflow_skill_ref", plan.launch_prompt)
            self.assertIn("lifeforms/software-rd/skills/project-workflow.md", plan.launch_prompt)
            self.assertIn("查看当前项目状态", plan.launch_prompt)

    def test_forge_run_dry_run_writes_metadata_and_prints_tmux_commands(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            session_dir = Path(temp_dir) / "session"

            completed = self.run_forge(
                "run",
                "software-rd",
                "--workspace",
                "forge",
                "--session-dir",
                str(session_dir),
                "--dry-run",
                "--no-attach",
                "--skip-validation",
            )

            self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
            self.assertIn("Forge runtime session plan written", completed.stdout)
            self.assertIn("$ tmux has-session -t software-rd-for-forge", completed.stdout)
            self.assertIn("$ tmux new-session -d -s software-rd-for-forge", completed.stdout)
            self.assertIn("$ tmux send-keys -t software-rd-for-forge", completed.stdout)
            self.assertIn("launch-prompt.md", completed.stdout)
            self.assertNotIn("$ tmux load-buffer", completed.stdout)
            self.assertNotIn("$ tmux paste-buffer", completed.stdout)
            self.assertIn("tmux attach -t software-rd-for-forge", completed.stdout)
            self.assertTrue((session_dir / "runtime-session.json").is_file())
            self.assertTrue((session_dir / "launch-prompt.md").is_file())

            metadata = json.loads((session_dir / "runtime-session.json").read_text(encoding="utf-8"))
            self.assertEqual("runtime_session", metadata["record_type"])
            self.assertEqual("0.4-draft", metadata["release"])
            self.assertEqual("software-rd-for-forge", metadata["session_name"])
            self.assertEqual("planned", metadata["state"])
            self.assertEqual("lifeforms/software-rd/skills/project-workflow.md", metadata["project_workflow_skill_ref"])

    def test_launch_reuses_existing_tmux_session_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            plan = build_runtime_session_plan(
                "software-rd",
                "forge",
                session_dir=Path(temp_dir) / "session",
                root=ROOT,
            )
            commands: list[list[str]] = []

            def fake_run(command: list[str], *, cwd: Path = ROOT) -> int:
                commands.append(command)
                return 0

            stdout = io.StringIO()
            with patch("forge.runtime_session.tmux_session_exists", return_value=True):
                with patch("forge.runtime_session._run_command", side_effect=fake_run):
                    with contextlib.redirect_stdout(stdout):
                        return_code = launch_runtime_session(plan, attach=False)

            self.assertEqual(0, return_code)
            self.assertEqual([], commands)
            self.assertIn("tmux session already exists", stdout.getvalue())
            self.assertIn("Attach with: tmux attach -t software-rd-for-forge", stdout.getvalue())

    def test_launch_new_tmux_session_uses_single_line_bootstrap_message(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            plan = build_runtime_session_plan(
                "software-rd",
                "forge",
                session_dir=Path(temp_dir) / "session",
                root=ROOT,
            )
            commands: list[list[str]] = []

            def fake_run(command: list[str], *, cwd: Path = ROOT) -> int:
                commands.append(command)
                return 0

            stdout = io.StringIO()
            with patch("forge.runtime_session.tmux_session_exists", side_effect=[False, True]):
                with patch("forge.runtime_session._run_command", side_effect=fake_run):
                    with patch("forge.runtime_session.time.sleep", return_value=None):
                        with contextlib.redirect_stdout(stdout):
                            return_code = launch_runtime_session(plan, attach=False)

            self.assertEqual(0, return_code)
            self.assertEqual("tmux", commands[0][0])
            self.assertEqual("new-session", commands[0][1])
            self.assertEqual(["tmux", "send-keys", "-t"], commands[1][:3])
            self.assertIn("launch-prompt.md", commands[1][4])
            self.assertNotIn("\n", commands[1][4])
            self.assertNotIn("load-buffer", stdout.getvalue())
            self.assertNotIn("paste-buffer", stdout.getvalue())

    def test_launch_waits_for_tmux_session_to_become_visible_before_bootstrap(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            plan = build_runtime_session_plan(
                "software-rd",
                "forge",
                session_dir=Path(temp_dir) / "session",
                root=ROOT,
            )
            commands: list[list[str]] = []

            def fake_run(command: list[str], *, cwd: Path = ROOT) -> int:
                commands.append(command)
                return 0

            with patch("forge.runtime_session.tmux_session_exists", side_effect=[False, False, True]):
                with patch("forge.runtime_session._run_command", side_effect=fake_run):
                    with patch("forge.runtime_session.time.sleep", return_value=None) as sleep_mock:
                        return_code = launch_runtime_session(plan, attach=False)

            self.assertEqual(0, return_code)
            self.assertEqual(["tmux", "send-keys", "-t"], commands[1][:3])
            self.assertGreaterEqual(sleep_mock.call_count, 1)

    def test_tmux_readiness_window_allows_slow_external_hermes_startup(self) -> None:
        self.assertGreaterEqual(TMUX_READY_ATTEMPTS * TMUX_READY_DELAY_SECONDS, 10)

    def test_launch_reports_clear_error_when_hermes_exits_before_bootstrap(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            plan = build_runtime_session_plan(
                "software-rd",
                "forge",
                session_dir=Path(temp_dir) / "session",
                root=ROOT,
            )
            commands: list[list[str]] = []

            def fake_run(command: list[str], *, cwd: Path = ROOT) -> int:
                commands.append(command)
                return 0

            stdout = io.StringIO()
            stderr = io.StringIO()
            with patch("forge.runtime_session.tmux_session_exists", side_effect=[False] * (TMUX_READY_ATTEMPTS + 1)):
                with patch("forge.runtime_session._run_command", side_effect=fake_run):
                    with patch("forge.runtime_session.time.sleep", return_value=None):
                        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                            return_code = launch_runtime_session(plan, attach=False)

            self.assertEqual(1, return_code)
            self.assertEqual(1, len(commands))
            self.assertEqual("new-session", commands[0][1])
            self.assertNotIn("send-keys", stdout.getvalue())
            self.assertIn("Hermes tmux session was not ready before Forge could send the bootstrap message", stderr.getvalue())
            self.assertIn("hermes chat", stderr.getvalue())

    def test_forge_run_query_dry_run_builds_one_shot_hermes_command(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            completed = self.run_forge(
                "run",
                "software-rd",
                "--workspace",
                "forge",
                "--session-dir",
                str(Path(temp_dir) / "session"),
                "--dry-run",
                "--skip-validation",
                "--query",
                "创建一个新项目",
            )

            self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
            self.assertIn("$ hermes chat", completed.stdout)
            self.assertIn("--source forge-runtime-session", completed.stdout)
            self.assertIn("-t file,terminal,search,todo", completed.stdout)
            self.assertIn("创建一个新项目", completed.stdout)

    def test_plan_for_here_mode_keeps_forge_as_control_plane_and_targets_project_root(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir) / "target-project"
            project_root.mkdir()
            (project_root / "AGENTS.md").write_text("# Target Project Rules\n", encoding="utf-8")
            session_dir = project_root / ".forge" / "runtime-sessions" / "software-rd"

            plan = build_runtime_session_plan(
                "software-rd",
                "target-project",
                runtime="hermes",
                session_dir=session_dir,
                session_name="software-rd-for-target-project",
                target_project_root=project_root,
                root=ROOT,
            )

            metadata = plan.metadata
            self.assertEqual("forge", metadata["control_plane_id"])
            self.assertEqual(str(ROOT), metadata["control_plane_root"])
            self.assertEqual("target-project", metadata["workspace_id"])
            self.assertEqual(str(project_root.resolve()), metadata["target_project_root"])
            self.assertEqual(".forge/runtime-sessions/software-rd/runtime-session.json", metadata["metadata_ref"])
            self.assertEqual(".forge/runtime-sessions/software-rd", metadata["session_dir"])
            self.assertIn("目标项目", plan.launch_prompt)
            self.assertIn(str(project_root.resolve()), plan.launch_prompt)
            self.assertIn("优先读取目标项目本地规则", plan.launch_prompt)
            self.assertIn("不要把 Forge 仓库当作目标项目", plan.launch_prompt)

    def test_forge_run_here_dry_run_uses_current_directory_as_target_project(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir) / "new-product"
            project_root.mkdir()
            env = dict(os.environ)
            env["PYTHONPATH"] = str(ROOT)
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forge",
                    "run",
                    "software-rd",
                    "--here",
                    "--dry-run",
                    "--no-attach",
                    "--skip-validation",
                ],
                cwd=project_root,
                env=env,
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
            metadata_path = project_root / ".forge/runtime-sessions/software-rd/runtime-session.json"
            prompt_path = project_root / ".forge/runtime-sessions/software-rd/launch-prompt.md"
            self.assertTrue(metadata_path.is_file())
            self.assertTrue(prompt_path.is_file())
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            self.assertEqual("new-product", metadata["workspace_id"])
            self.assertEqual(str(project_root.resolve()), metadata["target_project_root"])
            self.assertEqual(str(ROOT), metadata["control_plane_root"])
            self.assertIn(f"-c {project_root.resolve()}", completed.stdout)
            self.assertIn("software-rd-for-new-product", completed.stdout)

    def test_forge_run_here_rejects_explicit_workspace(self) -> None:
        completed = self.run_forge(
            "run",
            "software-rd",
            "--workspace",
            "forge",
            "--here",
            "--dry-run",
            "--skip-validation",
        )

        self.assertEqual(2, completed.returncode)
        self.assertIn("--here cannot be combined with --workspace", completed.stderr)

    def test_forge_status_reports_runtime_session_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            session_dir = Path(temp_dir) / "session"
            run_completed = self.run_forge(
                "run",
                "software-rd",
                "--workspace",
                "forge",
                "--session-dir",
                str(session_dir),
                "--dry-run",
                "--skip-validation",
            )
            self.assertEqual(0, run_completed.returncode, run_completed.stdout + run_completed.stderr)

            status_completed = self.run_forge("status", "--session-dir", str(session_dir))

            self.assertEqual(0, status_completed.returncode, status_completed.stdout + status_completed.stderr)
            self.assertIn("Runtime session: software-rd-for-forge", status_completed.stdout)
            self.assertIn("state: planned", status_completed.stdout)
            self.assertIn("lifeform: software-rd", status_completed.stdout)

    def test_forge_run_rejects_non_hermes_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            completed = self.run_forge(
                "run",
                "software-rd",
                "--workspace",
                "forge",
                "--runtime",
                "openclaw",
                "--session-dir",
                str(Path(temp_dir) / "session"),
                "--dry-run",
                "--skip-validation",
            )

            self.assertEqual(2, completed.returncode)
            self.assertIn("invalid choice", completed.stderr)


if __name__ == "__main__":
    unittest.main()
