from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forge.runtime_instance import ROOT, validate_runtime_instance_handoff


class RuntimeInstanceHandoffTests(unittest.TestCase):
    def test_software_rd_handoff_passes_validation(self) -> None:
        result = validate_runtime_instance_handoff(
            "hermes",
            ROOT / "examples/runtime-instances/hermes/software-rd/instance-handoff.yaml",
            root=ROOT,
        )

        self.assertTrue(result.ok, result.format())
        self.assertIn("Runtime instance handoff validation passed", result.format())

    def test_cli_validate_runtime_instance_passes(self) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "forge",
                "validate-runtime-instance",
                "hermes",
                "examples/runtime-instances/hermes/software-rd/instance-handoff.yaml",
            ],
            cwd=ROOT,
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("Runtime instance handoff validation passed", completed.stdout)

    def test_handoff_rejects_projection_manifest_mismatch(self) -> None:
        handoff_path = ROOT / "examples/runtime-instances/hermes/software-rd/instance-handoff.yaml"
        result = validate_runtime_instance_handoff("hermes", handoff_path, root=ROOT)
        self.assertTrue(result.ok, result.format())

        # The committed handoff points at the software-rd projection; mutating the
        # projection id proves validation compares handoff and manifest provenance.
        handoff = handoff_path.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_handoff = Path(temp_dir) / "instance-handoff.yaml"
            temp_handoff.write_text(handoff.replace("hermes-software-rd-0.1", "wrong-projection"), encoding="utf-8")
            mismatch = validate_runtime_instance_handoff("hermes", temp_handoff, root=ROOT)

        self.assertFalse(mismatch.ok)
        self.assertTrue(any(error.field == "projection.projection_id" for error in mismatch.errors))


if __name__ == "__main__":
    unittest.main()
