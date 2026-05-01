from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from forge.result_ingestion import validate_runtime_result
from forge.validation import ROOT

SAMPLE_RECORD = ROOT / "examples/runtime-results/hermes/research-dev/run-record.json"


class RuntimeResultIngestionTests(unittest.TestCase):
    def _load_sample(self) -> dict:
        return json.loads(SAMPLE_RECORD.read_text(encoding="utf-8"))

    def _write_temp_record(self, record: dict, temp_dir: str) -> Path:
        path = Path(temp_dir) / "run-record.json"
        path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return path

    def test_example_run_record_passes_validation(self) -> None:
        result = validate_runtime_result(SAMPLE_RECORD, root=ROOT)

        self.assertTrue(result.ok, result.format())
        self.assertIn("Runtime result validation passed", result.format())

    def test_learning_memory_proposal_must_declare_memory_scope_and_gate(self) -> None:
        record = self._load_sample()
        with tempfile.TemporaryDirectory(dir=ROOT) as temp_dir:
            temp_root = Path(temp_dir)
            proposal_path = temp_root / "proposal.yaml"
            disposition_path = temp_root / "disposition.yaml"
            proposal_ref = proposal_path.relative_to(ROOT).as_posix()
            disposition_ref = disposition_path.relative_to(ROOT).as_posix()
            proposal = {
                "id": "memory-proposal-without-scope",
                "source_run_record_id": record["id"],
                "proposal_type": "MemoryEvolutionProposal",
                "target_asset_type": "WorkspaceMemory",
                "target_asset_ref": "workspaces/software/forge/software-rd-context-pack.yaml",
                "requires_human_approval": True,
                "status": "proposed",
                "proposed_evolution_refs": ["workspaces/software/forge/software-rd-context-pack.yaml"],
            }
            disposition = {
                "id": "memory-disposition-without-scope",
                "related_run_record_id": record["id"],
                "proposal_ref": proposal_ref,
                "status": "deferred",
                "canonical_changes_applied": False,
            }
            proposal_path.write_text(yaml.safe_dump(proposal, sort_keys=False, allow_unicode=True), encoding="utf-8")
            disposition_path.write_text(yaml.safe_dump(disposition, sort_keys=False, allow_unicode=True), encoding="utf-8")
            record["proposed_follow_up"][0]["kind"] = "MemoryEvolutionProposal"
            record["proposed_follow_up"][0]["proposal_ref"] = proposal_ref
            record["governance"]["disposition_ref"] = disposition_ref
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "proposal.memory_scope" for error in result.errors))
        self.assertTrue(any(error.field == "proposal.promotion_gate" for error in result.errors))

    def test_missing_repo_artifact_reference_fails_with_structured_error(self) -> None:
        record = self._load_sample()
        record["result"]["artifacts"][0]["ref"] = "docs/missing-runtime-result-artifact.md"
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "result.artifacts.0.ref" for error in result.errors))
        self.assertTrue(any("does not exist" in error.reason for error in result.errors))

    def test_missing_lifeform_reference_fails_with_structured_error(self) -> None:
        record = self._load_sample()
        record["lifeform"]["id"] = "missing-lifeform"
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "lifeform.id" for error in result.errors))

    def test_repo_local_refs_must_stay_under_root(self) -> None:
        record = self._load_sample()
        record["result"]["artifacts"][0]["ref"] = "/etc/passwd"
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "result.artifacts.0.ref" and "repository root" in error.reason for error in result.errors))

    def test_schema_failure_reports_missing_required_field(self) -> None:
        record = self._load_sample()
        del record["record_type"]
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "$" and "record_type" in error.reason for error in result.errors))

    def test_schema_requires_source_kind_and_date_time(self) -> None:
        record = self._load_sample()
        del record["source_kind"]
        record["created_at"] = "not-a-date-time"
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "$" and "source_kind" in error.reason for error in result.errors))
        self.assertTrue(any(error.field == "created_at" and "date-time" in error.reason for error in result.errors))

    def test_projection_source_provenance_mismatch_fails(self) -> None:
        record = self._load_sample()
        record["projection"]["source_provenance"][0]["checksum"] = "sha256:" + "0" * 64
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "projection.source_provenance.0.checksum" for error in result.errors))

    def test_proposal_without_human_approval_gate_fails(self) -> None:
        record = self._load_sample()
        with tempfile.TemporaryDirectory() as temp_dir:
            proposal_path = Path(temp_dir) / "proposal.yaml"
            disposition_path = Path(temp_dir) / "disposition.yaml"
            proposal = {
                "id": "proposal-without-human-gate",
                "source_run_record_id": record["id"],
                "proposal_type": "ContextPackEvolutionProposal",
                "target_asset_type": "ContextPack",
                "target_asset_ref": "workspaces/software/forge/context-pack.yaml",
                "requires_human_approval": False,
                "status": "proposed",
                "proposed_evolution_refs": ["workspaces/software/forge/context-pack.yaml"],
            }
            disposition = {
                "id": "disposition-without-human-gate",
                "related_run_record_id": record["id"],
                "proposal_ref": str(proposal_path),
                "status": "deferred",
                "canonical_changes_applied": False,
            }
            proposal_path.write_text(yaml.safe_dump(proposal, sort_keys=False, allow_unicode=True), encoding="utf-8")
            disposition_path.write_text(yaml.safe_dump(disposition, sort_keys=False, allow_unicode=True), encoding="utf-8")
            record["proposed_follow_up"][0]["proposal_ref"] = str(proposal_path)
            record["governance"]["disposition_ref"] = str(disposition_path)
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "proposal.requires_human_approval" for error in result.errors))

    def test_missing_proposed_evolution_ref_fails(self) -> None:
        record = self._load_sample()
        with tempfile.TemporaryDirectory() as temp_dir:
            proposal_path = Path(temp_dir) / "proposal.yaml"
            disposition_path = Path(temp_dir) / "disposition.yaml"
            proposal = {
                "id": "proposal-with-missing-evolution-ref",
                "source_run_record_id": record["id"],
                "proposal_type": "ContextPackEvolutionProposal",
                "target_asset_type": "ContextPack",
                "target_asset_ref": "workspaces/software/forge/context-pack.yaml",
                "requires_human_approval": True,
                "status": "proposed",
                "proposed_evolution_refs": ["workspaces/software/forge/missing-context-pack.yaml"],
            }
            disposition = {
                "id": "disposition-with-missing-evolution-ref",
                "related_run_record_id": record["id"],
                "proposal_ref": str(proposal_path),
                "status": "deferred",
                "canonical_changes_applied": False,
            }
            proposal_path.write_text(yaml.safe_dump(proposal, sort_keys=False, allow_unicode=True), encoding="utf-8")
            disposition_path.write_text(yaml.safe_dump(disposition, sort_keys=False, allow_unicode=True), encoding="utf-8")
            record["proposed_follow_up"][0]["proposal_ref"] = str(proposal_path)
            record["governance"]["disposition_ref"] = str(disposition_path)
            path = self._write_temp_record(record, temp_dir)

            result = validate_runtime_result(path, root=ROOT)

        self.assertFalse(result.ok)
        self.assertTrue(any(error.field == "proposal.proposed_evolution_refs.0" for error in result.errors))

    def test_cli_validate_result_writes_failures_to_stderr(self) -> None:
        record = self._load_sample()
        record["workspace"]["id"] = "wrong-workspace"
        with tempfile.TemporaryDirectory() as temp_dir:
            path = self._write_temp_record(record, temp_dir)
            completed = subprocess.run(
                [sys.executable, "-m", "forge", "validate-result", str(path)],
                cwd=ROOT,
                check=False,
                text=True,
                capture_output=True,
            )

        self.assertEqual(1, completed.returncode)
        self.assertEqual("", completed.stdout)
        self.assertIn("workspace.id", completed.stderr)

    def test_cli_validate_result_does_not_write_canonical_assets(self) -> None:
        protected_paths = [
            ROOT / "lifeforms/research-dev/lifeform.yaml",
            ROOT / "workspaces/software/forge/context-pack.yaml",
            ROOT / "schemas/lifeform.schema.json",
        ]
        before = {path: path.read_text(encoding="utf-8") for path in protected_paths}

        completed = subprocess.run(
            [sys.executable, "-m", "forge", "validate-result", str(SAMPLE_RECORD)],
            cwd=ROOT,
            check=False,
            text=True,
            capture_output=True,
        )

        after = {path: path.read_text(encoding="utf-8") for path in protected_paths}
        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
