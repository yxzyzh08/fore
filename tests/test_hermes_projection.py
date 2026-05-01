from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from forge.projection import (
    GENERATED_MARKER,
    ROOT,
    compile_hermes_projection,
    compute_projection_baseline_hash,
    default_hermes_output_dir,
    validate_hermes_projection,
)


class HermesProjectionTests(unittest.TestCase):
    def test_compile_writes_required_projection_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"

            result = compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)

            self.assertTrue(result.ok, result.format())
            expected_files = [
                "profile.yaml",
                "system_prompt.md",
                "skills/index.md",
                "memory_seed.md",
                "runtime_notes.md",
                ".forge/manifest.json",
            ]
            for relative_path in expected_files:
                self.assertTrue((output_dir / relative_path).is_file(), relative_path)

    def test_readable_projection_files_include_generated_marker(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)

            for relative_path in ["profile.yaml", "system_prompt.md", "skills/index.md", "memory_seed.md", "runtime_notes.md"]:
                content = (output_dir / relative_path).read_text(encoding="utf-8")
                self.assertIn(GENERATED_MARKER, content, relative_path)
                self.assertIn("Source manifest: .forge/manifest.json", content, relative_path)

    def test_software_rd_projection_uses_per_project_session_surface(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "software-rd"

            result = compile_hermes_projection("software-rd", "forge", output_dir=output_dir, root=ROOT)

            self.assertTrue(result.ok, result.format())
            profile = (output_dir / "profile.yaml").read_text(encoding="utf-8")
            runtime_notes = (output_dir / "runtime_notes.md").read_text(encoding="utf-8")
            manifest = json.loads((output_dir / ".forge/manifest.json").read_text(encoding="utf-8"))
            self.assertIn("runtime_instance_scope: per_project_session", profile)
            self.assertIn("session_surface: per-project", runtime_notes)
            self.assertEqual("software-rd", manifest["lifeform"]["id"])
            self.assertEqual("forge", manifest["workspace"]["id"])

    def test_manifest_contains_required_runtime_and_source_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)

            manifest = json.loads((output_dir / ".forge/manifest.json").read_text(encoding="utf-8"))

            self.assertEqual(1, manifest["manifest_version"])
            self.assertEqual("hermes-research-dev-0.1", manifest["projection_id"])
            self.assertEqual("hermes", manifest["runtime"]["target"])
            self.assertEqual("0.1.0", manifest["runtime"]["adapter_version"])
            self.assertEqual("research-dev", manifest["lifeform"]["id"])
            self.assertEqual("forge", manifest["workspace"]["id"])
            self.assertEqual("forge", manifest["generator"]["name"])
            self.assertEqual("0.1.0", manifest["generator"]["version"])
            self.assertEqual("2026-05-01T00:00:00Z", manifest["generated_at"])
            self.assertTrue(manifest["drift"]["baseline_hash"].startswith("sha256:"))
            source_paths = {source["path"] for source in manifest["sources"]}
            self.assertEqual(
                {
                    "lifeforms/research-dev/lifeform.yaml",
                    "workspaces/software/forge/workspace.yaml",
                    "workspaces/software/forge/context-pack.yaml",
                },
                source_paths,
            )
            for source in manifest["sources"]:
                self.assertRegex(source["checksum"], r"^sha256:[0-9a-f]{64}$")

    def test_projection_validation_passes_for_fresh_compile(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)

            result = validate_hermes_projection(output_dir, root=ROOT)

            self.assertTrue(result.ok, result.format())
            self.assertIn("Hermes projection validation passed", result.format())

    def test_projection_validation_detects_missing_generated_marker(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            profile_path = output_dir / "profile.yaml"
            profile_path.write_text(profile_path.read_text(encoding="utf-8").replace(GENERATED_MARKER, ""), encoding="utf-8")

            result = validate_hermes_projection(output_dir, root=ROOT)

            self.assertFalse(result.ok)
            self.assertTrue(any(error.field == "generated_marker" for error in result.errors))

    def test_projection_validation_detects_source_checksum_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root_copy = Path(temp_dir) / "root"
            shutil.copytree(ROOT, root_copy, ignore=shutil.ignore_patterns("__pycache__"))
            output_dir = root_copy / "build" / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=root_copy)
            lifeform_path = root_copy / "lifeforms/research-dev/lifeform.yaml"
            lifeform_path.write_text(lifeform_path.read_text(encoding="utf-8") + "\n# drift\n", encoding="utf-8")

            result = validate_hermes_projection(output_dir, root=root_copy)

            self.assertFalse(result.ok)
            self.assertTrue(any(error.field.startswith("manifest.sources") for error in result.errors))

    def test_projection_validation_detects_output_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            notes_path = output_dir / "runtime_notes.md"
            notes_path.write_text(notes_path.read_text(encoding="utf-8") + "\nmanual edit\n", encoding="utf-8")

            result = validate_hermes_projection(output_dir, root=ROOT)

            self.assertFalse(result.ok)
            self.assertTrue(any(error.field == "drift.baseline_hash" for error in result.errors))

    def test_baseline_hash_ignores_manifest_baseline_field(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            manifest_path = output_dir / ".forge/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            baseline_hash = compute_projection_baseline_hash(output_dir)
            manifest["drift"]["baseline_hash"] = "sha256:" + "0" * 64
            manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

            self.assertEqual(baseline_hash, compute_projection_baseline_hash(output_dir))

    def test_compile_rejects_overwriting_drifted_projection_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            first_result = compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            self.assertTrue(first_result.ok, first_result.format())
            notes_path = output_dir / "runtime_notes.md"
            notes_path.write_text(notes_path.read_text(encoding="utf-8") + "\nmanual edit\n", encoding="utf-8")

            second_result = compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)

            self.assertFalse(second_result.ok)
            self.assertTrue(any(error.field == "drift.baseline_hash" for error in second_result.errors))
            self.assertIn("manual edit", notes_path.read_text(encoding="utf-8"))

    def test_compile_force_allows_overwriting_drifted_projection(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            first_result = compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            self.assertTrue(first_result.ok, first_result.format())
            notes_path = output_dir / "runtime_notes.md"
            notes_path.write_text(notes_path.read_text(encoding="utf-8") + "\nmanual edit\n", encoding="utf-8")

            second_result = compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT, force=True)

            self.assertTrue(second_result.ok, second_result.format())
            self.assertNotIn("manual edit", notes_path.read_text(encoding="utf-8"))

    def test_default_output_dir_points_to_build_tree(self) -> None:
        self.assertEqual(ROOT / "build" / "hermes" / "research-dev", default_hermes_output_dir(ROOT, "research-dev"))

    def test_cli_compile_projection_writes_requested_output(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "forge",
                    "compile",
                    "hermes",
                    "research-dev",
                    "--workspace",
                    "forge",
                    "--output",
                    str(output_dir),
                ],
                cwd=ROOT,
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
            self.assertIn("Hermes projection compiled", completed.stdout)
            self.assertTrue((output_dir / ".forge/manifest.json").is_file())

    def test_projection_validation_rejects_malformed_manifest_json(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            (output_dir / ".forge/manifest.json").write_text("{not-json", encoding="utf-8")

            result = validate_hermes_projection(output_dir, root=ROOT)

            self.assertFalse(result.ok)
            self.assertTrue(any(error.field == "json" for error in result.errors))

    def test_projection_validation_rejects_wrong_runtime_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "research-dev"
            compile_hermes_projection("research-dev", "forge", output_dir=output_dir, root=ROOT)
            manifest_path = output_dir / ".forge/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["runtime"]["target"] = "openclaw"
            manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

            result = validate_hermes_projection(output_dir, root=ROOT)

            self.assertFalse(result.ok)
            self.assertTrue(any(error.field == "runtime.target" for error in result.errors))

    def test_compile_returns_canonical_validation_failure(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "hermes" / "missing-lifeform"

            result = compile_hermes_projection("missing-lifeform", "forge", output_dir=output_dir, root=ROOT)

            self.assertFalse(result.ok)
            self.assertTrue(any("missing-lifeform" in error.path for error in result.errors))

    def test_cli_validate_projection_rejects_missing_output(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            completed = subprocess.run(
                [sys.executable, "-m", "forge", "validate-projection", "hermes", str(Path(temp_dir) / "missing")],
                cwd=ROOT,
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(1, completed.returncode)
            self.assertEqual("", completed.stdout)
            self.assertIn("Hermes projection validation failed", completed.stderr)


if __name__ == "__main__":
    unittest.main()
