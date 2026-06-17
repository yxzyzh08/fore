from __future__ import annotations

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "lifeforms/software-rd/skills/project-workflow.md"


class ProjectWorkflowSkillTests(unittest.TestCase):
    def test_project_workflow_skill_is_canonical_skill_spec_projection_source(self) -> None:
        self.assertTrue(SKILL_PATH.is_file())
        content = SKILL_PATH.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        frontmatter = yaml.safe_load(content.split("---", 2)[1])

        self.assertEqual("software-rd-project-workflow", frontmatter["id"])
        self.assertEqual("governance", frontmatter["category"])
        self.assertEqual("0.4.0-draft", frontmatter["version"])
        self.assertIn("skill-driven", frontmatter["purpose"])
        self.assertTrue(frontmatter["governance"]["change_requires_approval"])

        self.assertIn("## Review Policy", content)
        self.assertIn("不是每个任务都默认触发 Claude Code review", content)
        self.assertIn("risk_based_review", content)
        self.assertIn("Task Contract", content)
