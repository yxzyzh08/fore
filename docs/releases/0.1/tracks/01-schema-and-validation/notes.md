# Track 01 Notes

- 0.1 schema coverage is intentionally minimal: JSON Schema enforces core required fields, while `forge/validation.py` handles workflow and workspace semantic relationships. Inner object tightening is deferred until 0.2 schema hardening.
- `SkillSpec` has a parseable schema in `schemas/skill.schema.json`, but `research-dev` 0.1 expresses skills through `skill_policy` and node references rather than a standalone SkillSpec instance. Canonical SkillSpec instance validation is deferred until a concrete SkillSpec asset is introduced.
- `service_workflow` is not part of the `research-dev` happy path, but semantic validation now checks `standby_node` and trigger `routes_to` references to preserve the documented WorkflowSpec contract.
