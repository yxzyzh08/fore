# Forge 0.2 Draft Open Questions

## Resolved Scope Confirmation Questions

1. 0.2 primary slice 已选择 Runtime Result Ingestion Sample。
2. OpenClaw Adapter prototype、`forge design <lifeform>` minimal CLI 和 Hermes runtime execution bridge 均进入 carryover，不作为 0.2 release gate。

## Remaining Baseline Questions

1. Runtime Result Ingestion 的 0.2 最小 record 是只做 `RunRecord`，还是同时定义 `CaseRecord`？
2. 是否新增 CLI 命令 `forge ingest-result <path>`，还是先以 library + validation command 证明？
3. Runtime result 样例是否使用模拟 Hermes run output，还是必须来自真实 Hermes execution？
4. Runtime result 到 Memory / Skill / ContextPack proposal 的最小 disposition 字段是否复用 0.1 approval disposition，还是新增 record-specific disposition？

## Current Minimum Answers Proposed By Codex

- Primary slice：Runtime Result Ingestion Sample。
- Record depth：先做 `RunRecord`，在 concept 中说明 `CaseRecord` 用于 service_workflow / standby lifeform，作为 optional 或 carryover。
- CLI：提供 `python3 -m forge validate-result <path>` 或 `ingest-result --dry-run` 的 deterministic local entry。
- Example：使用模拟 Hermes run output，明确 sample artifact 不代表真实 Runtime integration。
- Governance：复用 0.1 approval disposition 字段，并增加 runtime result provenance refs。