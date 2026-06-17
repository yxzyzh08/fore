# Track 02 Project Workflow Skill Brief

## Goal

将 `software-rd` 的任务执行流程和 review policy 固化为 project-local workflow skill。

## Deliverables

- `lifeforms/software-rd/skills/project-workflow.md`。
- `tests/test_project_workflow_skill.py`。
- RuntimeSession launch prompt 引用该 skill。

## Acceptance

- Skill frontmatter 满足 SkillSpec 基本字段。
- Skill body 定义 Task Contract / Execution Flow / Review Policy。
- Review policy 使用 `risk_based_review`。
