# Forge 0.2 Draft Acceptance Checklist

## Status

本清单等待 human scope confirmation。确认 primary slice 后，应按稳定 `F0.2-*` requirement ID 重写或收敛。

## Draft Acceptance Model

| Status | Requirement | Acceptance condition | Verification method | Evidence |
| --- | --- | --- | --- | --- |
| [ ] | `F0.2-REQ-1` | Runtime Result Record concept 已定义，边界清楚。 | 文件审阅 + review disposition | Pending |
| [ ] | `F0.2-REQ-2` | Runtime result schema 和 `research-dev` example 存在且可解析。 | Schema parse + example validation | Pending |
| [ ] | `F0.2-REQ-3` | 本地 ingestion validation entry 可运行且失败信息可审阅。 | CLI/test output | Pending |
| [ ] | `F0.2-REQ-4` | Runtime result 到 evolution proposal 的 approval gate 有示例。 | 文件审阅 + disposition example | Pending |
| [ ] | `F0.2-REQ-5` | 0.2 review / evidence / progress loop 完整。 | Scaffold validation + review artifacts | Pending |

## Gate Rule

- Human 确认 scope 前，以上条目都是 draft。
- 0.2 release gate 只允许一个 primary slice 作为 must-have 主线。
- 未选入 primary slice 的候选能力必须进入 `handoff/carryover.md`。