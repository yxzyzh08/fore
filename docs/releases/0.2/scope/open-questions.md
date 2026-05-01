# Forge 0.2 Open Questions

## Resolved For Stable Baseline

1. 0.2 primary slice 已选择 Runtime Result Ingestion Sample。
2. OpenClaw Adapter prototype、`forge design <lifeform>` minimal CLI 和 Hermes runtime execution bridge 均进入 carryover，不作为 0.2 release gate。
3. Record depth：0.2 Must Have 只实现 `RunRecord`；`CaseRecord` 只在 concept 中说明为 `service_workflow` / standby lifeform 的后续方向或 carryover。
4. CLI entry：0.2 固定使用 deterministic validation command `python3 -m forge validate-result <path>`；该命令不写入 canonical assets。
5. Runtime result example：使用模拟 Hermes run output；样例 artifact 不代表真实 Hermes Runtime integration。
6. Governance bridge：复用 0.1 approval / disposition 语义，并增加 runtime result provenance refs 和 proposed evolution refs。

## Remaining Non-Blocking Questions

1. `CaseRecord` 在 future `service_workflow` 中是否应与 `RunRecord` 一对多、还是作为 standby case lifecycle 的上层聚合？
   - 0.2 处理：只在 concept 中记录方向，不实现 schema / validation。
2. 未来是否需要 `forge ingest-result --dry-run` 或 result store 命令来保存多个 records？
   - 0.2 处理：只提供 `validate-result`，不实现 store / audit trail。
3. Projection `generated_at` provenance、portable workspace root token 和 runtime result source checksum 是否需要统一模型？
   - 0.2 处理：保留为 richer provenance carryover，不阻塞 sample slice。
4. Runtime result proposal 未来是否需要独立 ProposalSpec？
   - 0.2 处理：复用 0.1 approval / disposition 语义，等多类 proposal 出现后再抽象。

## Implementation Gate

以上 remaining questions 不阻塞 0.2 Runtime Result Ingestion implementation。若 implementation 中发现它们影响 `RunRecord` sample validation，应新增 requirement ID 或记录 review disposition，不要静默改变现有 `F0.2-*` ID 语义。
