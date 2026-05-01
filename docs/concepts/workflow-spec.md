# WorkflowSpec

`WorkflowSpec` 是 Lifeform 的节点式工作流定义。它表达任务或事件如何进入、由谁处理、如何跳转、如何 Review、如何记录结果，以及何时结束或回到 standby。

## Design Principles

- `WorkflowSpec` 是节点图，不是线性 phase list。
- 流程拓扑、触发器、节点顺序、actor、分支、循环、并行、gate 和 standby 放进 `workflow_spec`。
- 多节点共享的治理约束放进顶层 policy，并由节点通过 `uses` 引用。
- 节点执行方法、沟通方式、检查清单和产物格式优先放进节点引用的 Skill。
- 单节点特殊要求放进节点自己的 `config`、`rules`、`result_contract`、`communication` 或 `overrides`。
- Executor 可用性、审批、输出限制和 Review 规则放进 `workflow_spec.actors` 和 Executor 节点，不另设顶层 `delegation_policy`。

## Workflow Modes

| 模式 | 含义 | 示例 |
| --- | --- | --- |
| `task_workflow` | 一次性任务工作流，执行完进入 end node。 | 软件开发、文档修改、代码审查。 |
| `service_workflow` | 长期待命工作流，等待事件触发，处理完回到 standby。 | 客服、告警处理、销售线索跟进。 |

`service_workflow` 中，整个 Lifeform 不被视为一个永不结束的任务。每次事件处理产生独立 `RunRecord` 或特化的 `CaseRecord`，处理结束后回到 `standby_node`。

## Minimal Node Structure

```yaml
node:
  id: code-review
  type: review
  actor: codex_executor
  prompt: code-review.md
  skills:
    - code-review-skill
    - concise-risk-reporting
  inputs:
    - task_contract
    - workspace_context
  outputs:
    - review_report
  rules:
    - when: result == "pass"
      then: deliver
    - when: result == "not_pass"
      then: execute
```

`actor` 不表示 Forge 直接启动 Executor。它只说明节点期望由谁执行；Runtime Adapter 会把 actor 编译成目标 Runtime 能理解的提示、Skill、approval gate、task state 或 Executor binding。

## Actors

```yaml
actors:
  primary_runtime_instance:
    type: runtime_instance
  human:
    type: human
  codex_executor:
    type: executor
    binding: runtime_bindings.*.executor_notes.codex
    requires_task_contract: true
    allowed_node_types:
      - executor_task
      - code_generation
      - refactor
      - test_writing
    approval:
      required_for:
        - destructive_file_changes
        - external_publish
    result_contract:
      required_outputs:
        - summary
        - changed_files
        - verification
    review:
      required: true
      reviewer: primary_runtime_instance
  claude_code_executor:
    type: executor
    binding: runtime_bindings.*.executor_notes.claude_code
    requires_task_contract: true
    allowed_node_types:
      - architecture_review
      - difficult_debugging
      - code_review
    review:
      required: true
      reviewer: primary_runtime_instance
```

Actor 定义表达执行者、可用条件、审批要求、输出契约和 review 要求。Runtime 是否真的能调用某个 Executor，由 Runtime Adapter 编译后的 Runtime Projection 与目标 Runtime 自身能力共同决定。

## Task Workflow Example

```yaml
workflow_spec:
  id: software_task_graph_v1
  mode: task_workflow
  start_node: intake
  end_nodes:
    - delivered
    - cancelled
  actors:
    primary_runtime_instance:
      type: runtime_instance
    human:
      type: human
    codex_executor:
      type: executor
      binding: runtime_bindings.*.executor_notes.codex
      requires_task_contract: true
      review:
        required: true
        reviewer: primary_runtime_instance
  nodes:
    intake:
      type: task_intake
      actor: primary_runtime_instance
      next: contract
    contract:
      type: contract
      actor: primary_runtime_instance
      uses:
        - task_contract_policy
        - context_policy
      rules:
        - when: contract_approved == true
          then: execute
        - when: clarification_needed == true
          then: contract
    execute:
      type: execution
      actor: primary_runtime_instance
      uses:
        - tool_policy
        - skill_policy
      rules:
        - when: needs_code_generation == true and actor_available("codex_executor") == true
          then: codex-exec
        - when: execution_done == true
          then: review
    codex-exec:
      type: executor_task
      actor: codex_executor
      next: review
    review:
      type: review
      actor: primary_runtime_instance
      rules:
        - when: result == "pass"
          then: delivery-gate
        - when: result == "not_pass"
          then: execute
    delivery-gate:
      type: gate
      actor: human
      gate: human_approval
      rules:
        - when: gate_result == "approved"
          then: deliver
        - when: gate_result == "rejected"
          then: execute
    deliver:
      type: delivery
      actor: primary_runtime_instance
      skills:
        - user-facing-delivery
      next: reflect
    reflect:
      type: reflection
      actor: primary_runtime_instance
      uses:
        - learning_policy
      next: delivered
```

## Service Workflow Example

```yaml
workflow_spec:
  id: customer_support_service_v1
  mode: service_workflow
  start_node: standby
  standby_node: standby
  end_nodes:
    - retired
  triggers:
    customer_message:
      source: gateway
      platforms:
        - wechat
        - web_chat
        - email
      event_types:
        - message.received
      routes_to: classify-message
    complaint_created:
      source: ticket_system
      event_types:
        - complaint.created
      routes_to: classify-complaint
  nodes:
    standby:
      type: standby
      actor: primary_runtime_instance
      state: waiting_for_event
    classify-message:
      type: event_classification
      actor: primary_runtime_instance
      skills:
        - customer-message-classification
      rules:
        - when: event.intent == "complaint"
          then: intake-complaint
        - when: event.intent == "faq"
          then: answer-faq
        - when: event.intent == "unknown"
          then: human-triage
    intake-complaint:
      type: case_intake
      actor: primary_runtime_instance
      skills:
        - complaint-intake
        - empathetic-support-reply
      outputs:
        - case_record
      next: resolve-or-escalate
    resolve-or-escalate:
      type: decision
      actor: primary_runtime_instance
      rules:
        - when: severity in ["critical", "legal", "refund_dispute"]
          then: human-escalation
        - when: can_resolve_with_policy == true
          then: draft-resolution
    draft-resolution:
      type: response_draft
      actor: primary_runtime_instance
      skills:
        - support-resolution-drafting
      next: send-response
    send-response:
      type: external_response
      actor: primary_runtime_instance
      gate: policy_check
      next: case-reflection
    human-escalation:
      type: gate
      actor: human
      gate: human_takeover
      next: case-reflection
    case-reflection:
      type: reflection
      actor: primary_runtime_instance
      uses:
        - learning_policy
      next: standby
    answer-faq:
      type: response
      actor: primary_runtime_instance
      skills:
        - faq-answering
      next: standby
    human-triage:
      type: gate
      actor: human
      gate: human_triage
      next: standby
```

## Validation Expectations

WorkflowSpec validation 至少应检查：

- `mode` 必须是 `task_workflow` 或 `service_workflow`。
- `start_node` 必须存在于 `nodes`。
- `end_nodes` 中的节点必须存在，且 task workflow 至少有一个 end node。
- `service_workflow` 必须声明 `standby_node`，且触发器必须能 route 到存在的节点。
- 每个节点的 `actor` 必须存在于 `actors`。
- `rules.then` 和 `next` 指向的节点必须存在，或指向合法 end node。
- Executor actor 节点必须声明 result contract 或继承 actor 级 result contract。
- 人工 gate、高风险工具和长期资产变更必须可追踪。
