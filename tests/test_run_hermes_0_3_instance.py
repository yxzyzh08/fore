from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/run-hermes-0.3-instance.py"


class RunHermes03InstanceScriptTests(unittest.TestCase):
    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=ROOT,
            check=False,
            text=True,
            capture_output=True,
        )

    def test_print_launch_prompt_contains_projection_and_handoff_contract(self) -> None:
        completed = self.run_script("--skip-validation", "--print-launch-prompt")

        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("Forge 0.3 Hermes Runtime Instance Launch Contract", completed.stdout)
        self.assertIn("software-rd-for-forge", completed.stdout)
        self.assertIn("examples/projections/hermes/software-rd/system_prompt.md", completed.stdout)
        self.assertIn("examples/runtime-instances/hermes/software-rd/instance-handoff.yaml", completed.stdout)
        self.assertIn("不要执行项目变更直到需求确认完成", completed.stdout)

    def test_dry_run_query_builds_one_shot_hermes_command_without_calling_hermes(self) -> None:
        completed = self.run_script("--skip-validation", "--dry-run", "--query", "查看当前项目状态")

        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("$ hermes chat", completed.stdout)
        self.assertIn("--source forge-0.3-software-rd", completed.stdout)
        self.assertIn("-t file,terminal,search,todo", completed.stdout)
        self.assertIn("--max-turns 30", completed.stdout)
        self.assertIn("查看当前项目状态", completed.stdout)

    def test_dry_run_interactive_mode_seeds_tmux_session(self) -> None:
        completed = self.run_script("--skip-validation", "--dry-run", "--no-attach")

        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("Would write launch prompt: build/hermes/software-rd/runtime-session/launch-prompt.md", completed.stdout)
        self.assertIn("$ tmux new-session -d -s software-rd-for-forge", completed.stdout)
        self.assertIn("$ tmux load-buffer", completed.stdout)
        self.assertIn("$ tmux paste-buffer", completed.stdout)
        self.assertIn("tmux attach -t software-rd-for-forge", completed.stdout)


if __name__ == "__main__":
    unittest.main()
