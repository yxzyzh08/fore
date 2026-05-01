# Forge 0.2 Requirements Baseline Review

## Verdict

- **Ready with changes**
- 0.2 requirements baseline 已稳定固定 Option A `Runtime Result Ingestion Sample`，`F0.2-*` IDs 粒度合适、可验收、与 acceptance / evidence 一致，没有阻塞 implementation 的内容缺陷；剩余只是少量措辞与同步性的非阻塞改动，可以在 disposition 中处理后进入 Runtime Result Ingestion implementation。

## Blocking Findings

无。

## Non-Blocking Findings

### NB-1 `progress.md` 当前状态滞后于 release package

- 文件：`progress.md` frontmatter `current_stage: requirements-baseline-prep`、`0.2 当前状态` 表中 `Scope confirmation` 状态仍为 `human-scope-confirmed-pending-requirements-baseline`、`Requirements baseline | next | 下一步把 ... 从 draft 收敛为 stable F0.2-*`。
- 问题：`docs/releases/0.2/scope/requirements.md` 已不再标记为 draft，且 `F0.2-*` IDs 已稳定；README.md 已使用 `requirements-baseline-stable-pending-requirements-review`。`progress.md` 仍按 baseline 收敛前的语义描述。
- 影响：进入 implementation 时，仪表盘上的当前阶段会与 release package 状态相互冲突；后续 reviewer 可能误以为 baseline 仍是 draft。
- 建议修改：在本 review / disposition 完成后同步更新 `current_stage` 与 `Scope confirmation` / `Requirements baseline` 行，使其反映 `requirements-baseline-stable-pending-requirements-review` 与本 review 结论；同时按 AGENTS.md 在 `progress-history.md` 追加一条记录。属于 review 后同步项，不归属 baseline 自身。

### NB-2 `F0.2-XREQ-2` 措辞反向

- 文件：`docs/releases/0.2/scope/requirements.md`，章节 `F0.2-XREQ-2 Approval-Gated Learning`，第三条最低要求：「自动固化长期资产必须保持 `F0.2-WONT-7` 范围外，并进入未来 proposal / approval flow。」
- 问题：`F0.2-WONT-7` 本身就是「不允许无审批固化长期资产」。「保持 F0.2-WONT-7 范围外」按字面读会被理解为「自动固化必须不属于 WONT-7」，与意图相反。
- 影响：在 implementation 与 review 中可能导致语义误读；XREQ-2 的边界含义虽然能由前两条条目兜住，但单独看这一句话不准确。
- 建议修改：改写为「自动固化长期资产属于 `F0.2-WONT-7` 范围；任何此类需求必须改写为 proposal / approval flow」或类似清晰版本。

### NB-3 `F0.2-REQ-3` 把 proposal gate negative case 测试塞入 validation 入口

- 文件：`docs/releases/0.2/scope/requirements.md`，`F0.2-REQ-3 Local Validate-Result Entry`，最后一条：「Tests 必须覆盖 ... 和 approval/proposal gate negative case 的代表性分支。」
- 问题：proposal / disposition 行为是 `F0.2-REQ-4` 与 `F0.2-XREQ-2` 的语义；把它的 negative case 完全要求挂在 `validate-result` CLI 测试上，会让 REQ-3 测试范围被迫覆盖 proposal flow 的语义边界。
- 影响：testimplementation 期间会出现「这个 negative test 到底归 REQ-3 还是 REQ-4」的归属模糊；evidence 索引可能重复挂同一份测试。
- 建议修改：把 REQ-3 测试聚焦在 schema / refs / provenance 层面，把「不写入 canonical assets」与「不固化长期资产」的 negative case 显式归到 REQ-4 / XREQ-2 acceptance；如果要在 REQ-3 中保留「validate-result 不会写入 canonical 路径」的测试要求，措辞改为 side-effect 检查而不是 proposal gate 测试。

### NB-4 `F0.2-REQ-4` 的「复用 0.1 approval / disposition 语义」未指明源

- 文件：`docs/releases/0.2/scope/requirements.md`，`F0.2-REQ-4 Approval-Gated Evolution Proposal Example`：「Proposal / disposition 可以复用 0.1 approval / disposition 语义……」。
- 问题：未引用具体 0.1 doc / 例子（例如 `docs/concepts/learning-and-evolution.md`、`examples/design-sessions/research-dev-bootstrap/approvals/...`、0.1 disposition 文件命名规则）。
- 影响：implementation 时容易引入风格不统一的 proposal / disposition 模板；review 也难以快速判定一致性。
- 建议修改：在 REQ-4 增加一条小注，指明对齐到 `docs/concepts/learning-and-evolution.md` 的 approval gate 语义和 0.1 disposition 命名约定，并允许在 implementation review 中校准。

### NB-5 `acceptance/checklist.md` 中 `F0.2-REQ-5` 状态可读性

- 文件：`docs/releases/0.2/acceptance/checklist.md`，`F0.2-REQ-5` 行状态为 `[~]`，evidence 列写「Baseline docs pending requirements review; implementation evidence pending」。
- 问题：与 `Baseline Gate` 第三行「Requirements review / disposition：`[ ]` Pending」存在事实重叠，但状态符号不同（`[~]` vs `[ ]`）。
- 影响：在评审尚未保存的当下，两处对同一 gate 的状态表达不完全一致；不会阻塞 implementation，但会让人不确定「baseline complete」的判定线。
- 建议修改：disposition 中明确 `[~]` = baseline 已定义、review/impl pending；或在 REQ-5 行补一句「Requirements review pending: see Baseline Gate row」以避免误解。

### NB-6 `brief.md` Milestone 2 措辞

- 文件：`docs/releases/0.2/brief.md`，`Milestones` 第 2 条：「将 `scope/requirements.md` 从 draft 收敛为 stable `F0.2-*` baseline：completed，待 requirements review / disposition 确认。」
- 问题：「completed」与「待…确认」并列。本意是「内容已收敛，但审议尚未完成」，措辞容易被误读为「整体 milestone 已 completed」。
- 影响：minor；不会阻塞 implementation。
- 建议修改：改为「已收敛为 stable baseline，等待 Claude Code requirements review / disposition」之类不带「completed」的状态描述，或显式标记 `status: in-review`。

### NB-7 README 把 Tracks 02 / 03 称为 “carryover alternative”

- 文件：`docs/releases/0.2/README.md`，`Navigation` 列出 `tracks/02-openclaw-adapter-prototype/` 和 `tracks/03-forge-design-cli/` 时仍使用「carryover alternative」。
- 问题：在 human 已确认 Option A、`F0.2-WONT-1` / `F0.2-WONT-2` 已写入 baseline 之后，这两个 track 不再是 alternative，而是显式 carryover。
- 影响：minor；可能让外部读者以为 0.2 仍在权衡多条主线。
- 建议修改：改为「carryover scaffold（不在 0.2 release gate 内）」或类似表述；track 02 / 03 的 brief.md 也可同步明确「Decision: carryover」而不是「Candidate alternative」。

### NB-8 `tracks/01-runtime-result-ingestion/tasks.md` 拆分粒度

- 文件：`docs/releases/0.2/tracks/01-runtime-result-ingestion/tasks.md`。
- 问题：「增加本地 deterministic validation entry」和「增加 implementation module：`forge/result_ingestion.py`」事实上是同一交付的两面（CLI + library），但在 tasks 列表里被拆成两条不同任务，又没有标注先后依赖。
- 影响：minor；可能在 implementation 时让 progress 变成两次勾选同一件事。
- 建议修改：合并为「实现 `forge/result_ingestion.py` library 与 `python3 -m forge validate-result <path>` CLI」，或在任务后面加 `depends-on` 注释。

### NB-9 `F0.2-XREQ-3` 中 0.2 新增命令与 0.1 baseline 命令未分组

- 文件：`docs/releases/0.2/scope/requirements.md`，`F0.2-XREQ-3 Deterministic Local Validation` 列出四条命令，未显式区分「0.1 已存在 baseline」与「0.2 新增 release-gate command」。
- 问题：从 release-gate 视角看，`F0.2-XREQ-3` 真正新增的只有 `validate-result`；其余三条只是延续 0.1 evidence。
- 影响：minor；reviewer / implementer 需要回到 0.1 release docs 才能识别归属。
- 建议修改：在 XREQ-3 用一行小标题 / 标签（例如 `(0.1 baseline)` / `(0.2 new)`）显式区分，使 acceptance / evidence 索引更直观。

### NB-10 `validate_scaffold.py` 期望 review report 文件而文件本次才生成

- 文件：`scripts/validate_scaffold.py`，`EXPECTED_FILES` 第 53–56 行已包含 `docs/reviews/release/0.2-requirements/2026-05-01-claude-opus-4.7-review.md`。
- 问题：在本 review report 由 orchestrator 保存之前，scaffold 验证会因缺少 review.md 而失败。
- 影响：属于 review 完成后的同步项，不属于 requirements baseline 缺陷。
- 建议修改：orchestrator 在保存本 review 后再运行 `python3 scripts/validate_scaffold.py`；本次不需要预先调整 `EXPECTED_FILES`。

## Requirement ID Review

- `F0.2-REQ-1` Runtime Result Ingestion Concept：保留。粒度合适，明确 `RunRecord` 是 0.2 唯一 canonical runtime-result record，并把 `CaseRecord` 限制为 future direction，与 brief / non-goals / open-questions 一致。
- `F0.2-REQ-2` RunRecord Schema And Research-Dev Example：保留。schema + example + 可校验路径已写清；与 evidence index pending paths 一致。
- `F0.2-REQ-3` Local Validate-Result Entry：保留，但建议结合 NB-3 将 negative case 范围聚焦在 schema / refs / provenance 层；CLI 命名 `python3 -m forge validate-result <path>` 与 evidence-index、release-notes-draft、brief 保持一致。
- `F0.2-REQ-4` Approval-Gated Evolution Proposal Example：保留，建议结合 NB-4 增加对 0.1 approval / disposition 模板的指针；不需要拆分。
- `F0.2-REQ-5` Evidence Capture And Release Lifecycle：保留。`F0.2-REQ-5` 与 `F0.2-XREQ-4` 之间确实有重叠（lifecycle vs review/progress discipline），但已通过 acceptance checklist 区分清晰，不需要合并；可在 disposition 中再次确认归属边界。
- `F0.2-XREQ-1` Runtime Boundary Preservation：保留。Forge / Hermes / OpenClaw / Claude Code / Codex 边界一致，且明确「`RunRecord` ≠ generated projection ≠ canonical source」。
- `F0.2-XREQ-2` Approval-Gated Learning：保留，但需修复 NB-2 措辞。
- `F0.2-XREQ-3` Deterministic Local Validation：保留，建议按 NB-9 区分 0.1 baseline 与 0.2 新增。
- `F0.2-XREQ-4` Review, Progress, And Evidence Discipline：保留。`docs/reviews/release/0.2-requirements/`、`docs/reviews/release/0.2-runtime-result-ingestion/` 路径与 release governance 一致。
- `F0.2-SHOULD-1 / -2 / -3`：保留。三条都对应 0.1 carryover 或合理的 future direction，未模糊 Must Have 边界。
- `F0.2-WONT-1` … `F0.2-WONT-8`：保留。覆盖 OpenClaw、`forge design` CLI、真实 Hermes Runtime bridge、event sourcing、Web/TUI、cloud service、自动固化长期资产、Executor as Runtime；与 non-goals.md / carryover.md 一致。

无需新增、合并、降级或升级；建议仅在 disposition 层做措辞修复（NB-2、NB-3、NB-4、NB-9）。

## Acceptance And Evidence Review

足够好的部分：

- `Baseline Gate` 三行（human scope confirmation `[x]`、stable requirements baseline `[x]`、requirements review / disposition `[ ]`）准确表达了当前阶段，且把 review / disposition 单列出来便于追踪。
- `Requirement-Traceable Acceptance` 表覆盖了所有 `F0.2-REQ-*` / `F0.2-XREQ-*`，并使用 `[~]` 区分「baseline 已定义、implementation pending」。
- Evidence index 用「Baseline Evidence vs Implementation Evidence」两列严格区分了已存在产物和 pending 产物，不伪造未完成证据；`Pending Implementation Evidence` 列表与 Track 01 tasks.md 一致。
- Track 00 acceptance.md 用 `[x]` / `[ ]` 准确反映了 scope confirmation 已完成、requirements review 尚未完成。
- Track 01 acceptance.md 全部 `[ ]`，与 implementation 尚未开始一致。

不可验证或证据不足、需要补强的部分：

- 对 `F0.2-REQ-5` / `F0.2-XREQ-4` 的「Baseline Partial」状态，需要 disposition 明确 baseline complete 的判定边界（是否包含本次 requirements review）。结合 NB-5。
- 对 `F0.2-REQ-4` 的验收条件「Runtime result 到 evolution proposal 的 proposal / disposition 示例存在，且不会自动固化长期资产」，目前 verification method 写「文件审阅 + validation negative tests」。validation negative tests 的样本需要在 implementation track 显式列出（例如「`validate-result` 不会写入 `lifeforms/`、`workspaces/`、`schemas/`」），否则只能靠人工 review 判定。
- evidence-index 中 `F0.2-XREQ-2` baseline complete 但 implementation evidence pending；可在 implementation 阶段补「`tests/test_runtime_result_ingestion.py` 中的 proposal-gate side-effect 测试」作为 evidence anchor。

应新增（在 implementation 阶段加入）的证据：

- `examples/runtime-results/hermes/research-dev/run-record.json` 的 schema validation pass 输出。
- proposal / disposition example 的 schema 或结构 validation。
- `validate-result` CLI 在 missing reference / schema failure / provenance mismatch 三类 negative case 下的 stderr 片段，作为 captured run。
- 0.2-runtime-result-ingestion review 与 disposition artifacts。

## Scope Recommendation

Keep in 0.2:

- Runtime Result Ingestion concept（`docs/concepts/runtime-result-ingestion.md`）。
- 最小 `RunRecord` schema（`schemas/run-record.schema.json`）。
- `research-dev` 模拟 Hermes 样例（`examples/runtime-results/hermes/research-dev/run-record.json`）。
- `python3 -m forge validate-result <path>` deterministic local validation entry。
- 至少一份 proposal + disposition 示例。
- Tests + captured validation run + implementation review / disposition + progress / scaffold 同步。

Move to Should / Carryover：维持现状。

- `CaseRecord` schema / validation → `F0.2-SHOULD-1` direction，进入 carryover。
- Runtime result store / batch ingestion / audit trail → `F0.2-SHOULD-2` direction，进入 carryover。
- Workspace root portable token、`generated_at` provenance、richer source checksum → `F0.2-SHOULD-3` direction，carryover。

Add to 0.2：无。当前 baseline 已经覆盖最小可验收纵切，不应再添加 Must Have。

Explicitly keep out of 0.2：

- OpenClaw Adapter prototype（`F0.2-WONT-1`）。
- 交互式 `forge design <lifeform>` minimal CLI（`F0.2-WONT-2`）。
- 真实 Hermes Runtime bridge / production logs / 真实 credentials（`F0.2-WONT-3`）。
- 完整 event sourcing / multi-run audit / 权限 UI（`F0.2-WONT-4`）。
- Web / TUI 产品界面、多用户 cloud service（`F0.2-WONT-5` / `F0.2-WONT-6`）。
- 无审批长期资产固化（`F0.2-WONT-7`）。
- 把 Claude Code / Codex 视作一等 Runtime（`F0.2-WONT-8`）。

## Final Recommendation

进入 Runtime Result Ingestion implementation 之前的最小修改清单（按优先级排序）：

1. 修复 `F0.2-XREQ-2` 第三条最低要求关于 `F0.2-WONT-7` 的反向措辞（NB-2）。
2. 在 `F0.2-REQ-3` 中把 proposal gate negative case 测试归属调整为 side-effect 检查或迁移到 `F0.2-REQ-4` / `F0.2-XREQ-2` acceptance（NB-3）。
3. 在 `F0.2-REQ-4` 中显式指明对齐 `docs/concepts/learning-and-evolution.md` 的 approval gate 语义与 0.1 disposition 模板（NB-4）。
4. 同步更新 `progress.md`：`current_stage` 与 0.2 表中的 Scope confirmation / Requirements baseline 状态对齐到 `requirements-baseline-stable-pending-requirements-review`，并在 `progress-history.md` 追加本次 review 记录（NB-1）。本项属于 review 完成后的 disposition 同步，不阻塞 baseline。
5. 修正 `brief.md` Milestone 2 与 `README.md` 中 Tracks 02 / 03 的措辞（NB-6、NB-7），避免「completed」「carryover alternative」误读。
6. （可选）在 `F0.2-XREQ-3` 区分 0.1 baseline / 0.2 新增命令（NB-9），并合并 Track 01 tasks 中重复粒度的两条任务（NB-8）。
7. 由 orchestrator 保存本 review report 与 disposition 后，再执行 `python3 scripts/validate_scaffold.py` 与既有 0.1 验证链，确认 scaffold validator 通过、两份 progress 文件已同步（NB-10）。

完成上述修改并保存对应 disposition 后，0.2 requirements baseline 即可作为 Runtime Result Ingestion implementation 的稳定输入。


## STDERR

```text
bash: cannot set terminal process group (340825): Inappropriate ioctl for device
bash: no job control in this shell

```
