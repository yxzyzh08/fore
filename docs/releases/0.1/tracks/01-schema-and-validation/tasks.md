# Track 01 Tasks

## Schema Coverage

- [x] 补全 LifeformSpec schema 核心必填字段。
- [x] 补全 WorkflowSpec schema 对 start/end node 和 actor reference 的结构表达。
- [x] 补全 SkillSpec schema 最小字段。
- [x] 补全 ContextPack schema 对 workspace/lifeform 关联的结构表达。

## Semantic Validation

- [x] 新增 canonical asset validation 命令：`python3 -m forge validate research-dev --workspace forge`。
- [x] 检查 `workflow_spec.start_node` 存在于 `nodes`。
- [x] 检查 `workflow_spec.end_nodes` 至少有一个，并且每个 end node 可被节点跳转引用或作为终止状态出现。
- [x] 检查每个 node 的 `actor` 存在于 `workflow_spec.actors`。
- [x] 检查 node `next` / rules `then` 指向存在的 node 或 end node。
- [x] 检查 Workspace attachment 与 ContextPack 的 `workspace_id`、`lifeform_id` 互相一致。
- [x] 检查 `service_workflow` 的 `standby_node` 与 trigger `routes_to` 引用。
- [x] 失败时输出文件路径、字段或语义关系，以及失败原因；CLI failure 输出到 stderr。

## Scaffold Boundary

- [x] 保留 `scripts/validate_scaffold.py` 作为文档脚手架完整性验证。
- [x] 不再把 `scripts/validate_scaffold.py` 当作 `F0.1-REQ-6` 的唯一 release gate 证据。
