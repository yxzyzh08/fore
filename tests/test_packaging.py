from __future__ import annotations

import re
import tomllib
import unittest
from pathlib import Path

from forge.runtime_session import ROOT

SETUP_SCRIPT = ROOT / "scripts/setup-forge-dev-env.py"


class ForgePackagingTests(unittest.TestCase):
    def test_pyproject_declares_forge_package_for_editable_install(self) -> None:
        pyproject_path = ROOT / "pyproject.toml"

        self.assertTrue(pyproject_path.is_file())
        data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
        self.assertEqual("forge-control-plane", data["project"]["name"])
        self.assertIn("forge", data["tool"]["setuptools"]["packages"])

    def test_setup_script_provides_pep668_safe_source_linked_venv(self) -> None:
        content = SETUP_SCRIPT.read_text(encoding="utf-8")

        self.assertIn("import venv", content)
        self.assertIn("with_pip=False", content)
        self.assertIn("system_site_packages=True", content)
        self.assertIn('"forge-control-plane.pth"', content)
        self.assertNotIn('"pip", "install", "-e"', content)
        self.assertIn('"--dry-run"', content)
        self.assertIn("run software-rd --here", content)

    def test_external_project_docs_use_pep668_safe_source_linked_venv(self) -> None:
        docs = [
            ROOT / "README.md",
            ROOT / "docs/runbooks/forge-0.4-runtime-session.md",
        ]
        unsafe_command = re.compile(r"(?<!bin/python -m )pip install -e \\.")

        for path in docs:
            content = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertIn("scripts/setup-forge-dev-env.py", content)
                self.assertIn("source-linked venv", content)
                self.assertIn(".venv/bin/python -m forge run software-rd --here", content)
                self.assertNotRegex(content, unsafe_command)


if __name__ == "__main__":
    unittest.main()
