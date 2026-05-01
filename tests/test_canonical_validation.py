from __future__ import annotations

import copy
import subprocess
import sys
import unittest
from pathlib import Path

from forge.validation import (
    ROOT,
    load_yaml,
    validate_canonical_assets,
    validate_workflow_semantics,
    validate_workspace_links,
)


class CanonicalValidationTests(unittest.TestCase):
    def _workflow(self) -> dict:
        lifeform = load_yaml(ROOT / "lifeforms/research-dev/lifeform.yaml")
        return copy.deepcopy(lifeform["workflow_spec"])

    def _workspace_fixture(self) -> tuple[dict, dict, dict]:
        lifeform = load_yaml(ROOT / "lifeforms/research-dev/lifeform.yaml")
        workspace = load_yaml(ROOT / "workspaces/software/forge/workspace.yaml")
        context_pack = load_yaml(ROOT / "workspaces/software/forge/context-pack.yaml")
        return copy.deepcopy(lifeform), copy.deepcopy(workspace), copy.deepcopy(context_pack)

    def test_research_dev_assets_pass_validation(self) -> None:
        result = validate_canonical_assets("research-dev", "forge", root=ROOT)

        self.assertTrue(result.ok, result.format())
        self.assertIn("Canonical asset validation passed", result.format())

    def test_software_rd_assets_pass_validation(self) -> None:
        result = validate_canonical_assets("software-rd", "forge", root=ROOT)

        self.assertTrue(result.ok, result.format())
        self.assertIn("Canonical asset validation passed", result.format())

    def test_software_rd_learning_policy_requires_approval_gate(self) -> None:
        lifeform = load_yaml(ROOT / "lifeforms/software-rd/lifeform.yaml")
        policy = lifeform["learning_policy"]

        self.assertEqual("RunRecord", policy["record_type"])
        self.assertEqual("per_project_session", policy["workspace_memory_scope"])
        self.assertEqual("proposal_disposition", policy["workspace_memory_promotion_gate"])
        self.assertTrue(policy["lifeform_memory_requires_human_approval"])
        self.assertTrue(policy["skill_or_template_evolution_requires_proposal"])
        self.assertEqual("append_only_with_evidence", policy["memory_update_mode"])

    def test_missing_lifeform_returns_structured_error(self) -> None:
        result = validate_canonical_assets("missing-lifeform", "forge", root=ROOT)

        self.assertFalse(result.ok)
        self.assertEqual("lifeforms/missing-lifeform/lifeform.yaml", result.errors[0].path)
        self.assertEqual("file", result.errors[0].field)
        self.assertIn("missing canonical asset", result.errors[0].reason)

    def test_workflow_start_node_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["start_node"] = "missing-start"

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.start_node", errors[0].field)
        self.assertIn("missing-start", errors[0].reason)

    def test_task_workflow_must_define_end_nodes(self) -> None:
        workflow = self._workflow()
        workflow["end_nodes"] = []

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertTrue(any(error.field == "workflow.end_nodes" for error in errors))

    def test_end_nodes_must_not_duplicate_node_ids(self) -> None:
        workflow = self._workflow()
        workflow["end_nodes"] = ["contract", "delivered"]

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.end_nodes", errors[0].field)
        self.assertIn("must not also be defined", errors[0].reason)

    def test_next_target_can_reference_end_node(self) -> None:
        workflow = self._workflow()
        workflow["nodes"]["reflect"]["next"] = "delivered"

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertFalse(errors, [error.format() for error in errors])

    def test_workflow_node_actor_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["nodes"]["intake"]["actor"] = "missing_actor"

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.nodes.intake.actor", errors[0].field)
        self.assertIn("missing_actor", errors[0].reason)

    def test_workflow_next_target_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["nodes"]["contract"]["next"] = "missing-target"

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.nodes.contract.next", errors[0].field)
        self.assertIn("missing-target", errors[0].reason)

    def test_workflow_rule_then_target_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["nodes"]["contract"]["rules"] = [{"when": "needs_research", "then": "missing-rule-target"}]

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.nodes.contract.rules.0.then", errors[0].field)
        self.assertIn("missing-rule-target", errors[0].reason)

    def test_service_workflow_standby_node_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["mode"] = "service_workflow"
        workflow["start_node"] = "intake"
        workflow["standby_node"] = "missing-standby"
        workflow["triggers"] = {}

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.standby_node", errors[0].field)

    def test_service_workflow_trigger_target_must_exist(self) -> None:
        workflow = self._workflow()
        workflow["mode"] = "service_workflow"
        workflow["start_node"] = "intake"
        workflow["standby_node"] = "intake"
        workflow["triggers"] = {"ticket_created": {"routes_to": "missing-target"}}

        errors = validate_workflow_semantics(workflow, "lifeforms/research-dev/lifeform.yaml")

        self.assertEqual(1, len(errors))
        self.assertEqual("workflow.triggers.ticket_created.routes_to", errors[0].field)

    def test_workspace_context_pack_path_allows_dot_relative_notation(self) -> None:
        lifeform, workspace, context_pack = self._workspace_fixture()
        workspace["context_pack"] = "./context-pack.yaml"

        errors = validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=Path("workspaces/software/forge/workspace.yaml"),
            context_pack_path=Path("workspaces/software/forge/context-pack.yaml"),
        )

        self.assertFalse(errors, [error.format() for error in errors])

    def test_workspace_lifeform_link_must_match(self) -> None:
        lifeform, workspace, context_pack = self._workspace_fixture()
        workspace["lifeform_id"] = "other-lifeform"
        workspace["lifeform_ids"] = []

        errors = validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=Path("workspaces/software/forge/workspace.yaml"),
            context_pack_path=Path("workspaces/software/forge/context-pack.yaml"),
        )

        self.assertEqual(1, len(errors))
        self.assertEqual("workspace.lifeform_id", errors[0].field)
        self.assertIn("research-dev", errors[0].reason)

    def test_workspace_context_pack_declared_path_must_match(self) -> None:
        lifeform, workspace, context_pack = self._workspace_fixture()
        workspace["context_pack"] = "other-context-pack.yaml"
        workspace["context_packs"] = {}

        errors = validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=Path("workspaces/software/forge/workspace.yaml"),
            context_pack_path=Path("workspaces/software/forge/context-pack.yaml"),
        )

        self.assertEqual(1, len(errors))
        self.assertEqual("workspace.context_pack", errors[0].field)

    def test_workspace_context_pack_lifeform_link_must_match(self) -> None:
        lifeform, workspace, context_pack = self._workspace_fixture()
        context_pack["lifeform_id"] = "other-lifeform"

        errors = validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=Path("workspaces/software/forge/workspace.yaml"),
            context_pack_path=Path("workspaces/software/forge/context-pack.yaml"),
        )

        self.assertEqual(1, len(errors))
        self.assertEqual("context_pack.lifeform_id", errors[0].field)
        self.assertIn("research-dev", errors[0].reason)

    def test_workspace_context_pack_workspace_link_must_match(self) -> None:
        lifeform, workspace, context_pack = self._workspace_fixture()
        context_pack["workspace_id"] = "other-workspace"

        errors = validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=Path("workspaces/software/forge/workspace.yaml"),
            context_pack_path=Path("workspaces/software/forge/context-pack.yaml"),
        )

        self.assertEqual(1, len(errors))
        self.assertEqual("context_pack.workspace_id", errors[0].field)
        self.assertIn("forge", errors[0].reason)

    def test_cli_validate_command_passes(self) -> None:
        completed = subprocess.run(
            [sys.executable, "-m", "forge", "validate", "research-dev", "--workspace", "forge"],
            cwd=ROOT,
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("Canonical asset validation passed", completed.stdout)

    def test_cli_validate_command_writes_failures_to_stderr(self) -> None:
        completed = subprocess.run(
            [sys.executable, "-m", "forge", "validate", "missing-lifeform", "--workspace", "forge"],
            cwd=ROOT,
            check=False,
            text=True,
            capture_output=True,
        )

        self.assertEqual(1, completed.returncode)
        self.assertEqual("", completed.stdout)
        self.assertIn("lifeforms/missing-lifeform/lifeform.yaml: file:", completed.stderr)


if __name__ == "__main__":
    unittest.main()
