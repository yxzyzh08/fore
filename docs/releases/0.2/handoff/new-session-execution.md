# Forge 0.2 新会话执行交接

## 状态

- Handoff time：2026-05-01T13:37 CST。
- Human decision：已确认采用 Option A `Runtime Result Ingestion Sample` 作为 Forge 0.2 primary slice。
- Current repo：`/home/cgs/github_projects/forge`。
- Current branch：`main`。
- Pre-handoff base commit：`42f9b01 docs: add self-bootstrap runbook and 0.2 scope draft`。如果本 handoff commit 已存在，应以最新 `main` commit 为实际起点。
- 0.1 状态：release gate 已完成，可作为最小可验证控制平面和自举开发流程使用。

## 新 session 的首要目标

新 session 不应直接扩大到 OpenClaw、交互式 design CLI 或真实 Hermes runtime bridge。首要目标是把 0.2 从 `scope-confirmed` 推进到可执行的 stable requirements baseline，然后再开始 Runtime Result Ingestion 的实现纵切。

建议新 session 第一阶段只完成：

1. 将 `docs/releases/0.2/scope/requirements.md` 从 draft 改成 stable baseline。
2. 关闭或改写 `docs/releases/0.2/scope/open-questions.md` 中已由 human decision 解决的问题。
3. 将 `docs/releases/0.2/acceptance/checklist.md` 和 `docs/releases/0.2/acceptance/evidence-index.md` 对齐到 stable `F0.2-*` IDs。
4. 创建 `docs/reviews/release/0.2-requirements/`，运行 Claude Code read-only requirements review，并写 disposition。
5. 更新 `progress.md`、`progress-history.md`、`scripts/validate_scaffold.py`，跑完整验证链并提交。

完成 requirements baseline 后，再开始第二阶段 Runtime Result Ingestion implementation。

## 已确认的 0.2 primary slice

Primary slice：Runtime Result Ingestion Sample。

目标：让 Forge 能读取 Runtime session / trajectory / task result 的最小样例，将其归一化为 Forge-governed runtime result record，并通过本地 deterministic validation 证明 record 与 lifeform、workspace、runtime projection provenance 的关系正确。

必须保持的边界：

- Forge 是 canonical source / governance layer，不是 Runtime。
- Hermes / OpenClaw 是 Runtime Engine。
- Claude Code / Codex 是 Executor，不是 Forge 的一等 Runtime。
- Runtime result record 是 Runtime output 的受治理记录，不是 canonical LifeformSpec。
- Runtime result 只能提出 Memory / Skill / ContextPack / template evolution proposal，不能自动固化长期资产。
- 0.2 不连接真实 production logs，不依赖外部凭据，不做完整 event sourcing / audit system。

## 建议采用的默认 scope 答案

除非 human 在新 session 中明确修改，建议按以下最小答案推进 requirements baseline：

- Record depth：0.2 Must Have 只实现 `RunRecord`；`CaseRecord` 在 concept 中解释为 `service_workflow` / standby lifeform 的后续方向或 optional/carryover。
- CLI entry：提供 deterministic local entry，例如 `python3 -m forge validate-result <path>`；如果命名为 `ingest-result --dry-run`，必须明确不会写入 canonical assets。
- Example source：使用模拟 Hermes run output；明确样例 artifact 不代表真实 Hermes Runtime integration。
- Governance bridge：复用 0.1 approval / disposition 语义，增加 runtime result provenance refs 和 proposed evolution refs。
- Review gate：requirements baseline 和 implementation 完成后都应有 Claude Code read-only review + disposition。

## 新 session 启动提示词

可直接复制下面这段作为新 session 的第一条消息：

```text
我们继续开发 /home/cgs/github_projects/forge。请先读取 AGENTS.md、progress.md、progress-history.md、docs/runbooks/forge-0.1-self-bootstrap.md、docs/releases/0.2/handoff/new-session-execution.md。Human 已确认 Forge 0.2 primary slice 采用 Option A：Runtime Result Ingestion Sample。请不要扩大到 OpenClaw Adapter、forge design CLI 或真实 Hermes Runtime bridge。第一阶段目标是把 docs/releases/0.2/scope/requirements.md 从 draft 收敛为 stable F0.2-* baseline，并同步 open questions、acceptance checklist、evidence index、Track 00 tasks、review/disposition、progress files、scaffold validator，最后运行验证链并提交。请全程遵守 Forge 的 git、review、progress 和 evidence discipline。
```

## 第一阶段执行清单：requirements baseline

### 1. 进入仓库并检查状态

```bash
cd /home/cgs/github_projects/forge
git status --short --branch
git log --oneline -3
```

如果工作区不是干净状态，先判断是否是 human 改动；不要覆盖或回滚未确认的改动。

### 2. 读取必须上下文

- `AGENTS.md`
- `CLAUDE.md`
- `progress.md`
- `progress-history.md`
- `docs/runbooks/forge-0.1-self-bootstrap.md`
- `docs/releases/0.2/README.md`
- `docs/releases/0.2/scope/options.md`
- `docs/releases/0.2/scope/requirements.md`
- `docs/releases/0.2/scope/open-questions.md`
- `docs/releases/0.2/acceptance/checklist.md`
- `docs/releases/0.2/acceptance/evidence-index.md`
- `docs/releases/0.2/tracks/00-scope-confirmation/tasks.md`
- `docs/releases/0.2/tracks/01-runtime-result-ingestion/*`

### 3. 收敛 requirements baseline

修改 `docs/releases/0.2/scope/requirements.md`：

- 将 status 从 draft 改为 stable baseline。
- 保留 `F0.2-REQ-*`、`F0.2-XREQ-*`、`F0.2-SHOULD-*`、`F0.2-WONT-*` ID scheme。
- 固定 Option A 为 primary slice。
- 将 Must Have 需求改成可验收条目：concept、schema、example、local validation entry、governance proposal / disposition、evidence / review loop。
- 明确 CLI entry 名称；建议 `python3 -m forge validate-result <path>`。
- 明确 0.2 Must Have 只做 `RunRecord`，`CaseRecord` 进入 concept explanation 或 carryover。

### 4. 同步 scope / track 文件

- `docs/releases/0.2/README.md`：当前状态使用 `human-scope-confirmed-pending-requirements-baseline`；requirements baseline 完成后再更新到对应状态。
- `docs/releases/0.2/scope/open-questions.md`：把已解决的问题移到 resolved section，保留真正未决且不阻塞 implementation 的问题。
- `docs/releases/0.2/scope/prd-delta.md`：记录 0.2 已选择 Runtime Result Ingestion，不选择的候选进入 carryover。
- `docs/releases/0.2/scope/non-goals.md`：确认 OpenClaw Adapter、forge design CLI、Hermes runtime bridge、自动长期记忆/技能固化都不是 0.2 Must Have。
- `docs/releases/0.2/tracks/00-scope-confirmation/tasks.md`：勾选 human 确认 primary slice；requirements review 完成前不要提前勾选 review/disposition。
- `docs/releases/0.2/tracks/00-scope-confirmation/acceptance.md`：按实际状态更新。
- `docs/releases/0.2/tracks/01-runtime-result-ingestion/tasks.md`：当前仍是 implementation draft；如 requirements baseline 明确了命名或文件路径，补齐任务。
- `docs/releases/0.2/handoff/carryover.md`：明确未选主线全部 carryover。

### 5. 同步 acceptance / evidence

- `docs/releases/0.2/acceptance/checklist.md` 应按 `F0.2-*` ID 列出验收条件、验证方法、证据路径和状态。
- `docs/releases/0.2/acceptance/evidence-index.md` 应按 `F0.2-*` ID 映射 concept、schema、example、CLI validation、unit tests、captured validation run、Claude review report、disposition。
- 对尚未实现的证据标记 `Pending`，不要伪造完成状态。

### 6. 创建 requirements review gate

建议新建：

- `docs/reviews/release/0.2-requirements/README.md`
- `docs/reviews/release/0.2-requirements/YYYY-MM-DD-claude-opus-4.7-review.prompt.md`
- `docs/reviews/release/0.2-requirements/YYYY-MM-DD-claude-opus-4.7-review.md`
- `docs/reviews/release/0.2-requirements/YYYY-MM-DD-disposition.md`

Read-only review prompt 应要求 Claude Code 检查：

- requirements 是否不再是 draft。
- Requirement IDs 是否稳定且 acceptance/evidence 可追踪。
- Runtime / Forge / Executor 边界是否被破坏。
- Runtime result 是否不会自动固化 Memory / Skill / ContextPack / template。
- Open questions 是否不再阻塞 implementation。
- scaffold validator、progress files、release package navigation 是否一致。

如需运行 Claude Code，可参考历史可用模式，注意不要输出任何 token 值：

```bash
env -u ANTHROPIC_AUTH_TOKEN bash -ic 'claude -p "<review prompt>" --model opus --effort max --allowedTools Read,Bash --max-turns 24 --output-format text'
```

## 第二阶段执行清单：Runtime Result Ingestion implementation

在 stable requirements baseline review/disposition 完成后，再执行实现。建议最小文件路径：

- `docs/concepts/runtime-result-ingestion.md`：概念、边界、record lifecycle、RunRecord / CaseRecord 关系、governance proposal 规则。
- `schemas/run-record.schema.json`：最小 JSON Schema。
- `examples/runtime-results/hermes/research-dev/run-record.json`：模拟 Hermes output 的 `research-dev` 样例。
- `examples/runtime-results/hermes/research-dev/proposals/context-pack-evolution-proposal.yaml` 或等价 proposal 示例。
- `examples/runtime-results/hermes/research-dev/dispositions/approve-or-defer-example.yaml` 或等价 disposition 示例。
- `forge/result_ingestion.py`：本地 validation/library entry。
- `forge/__main__.py`：新增 CLI，例如 `validate-result <path>`。
- `tests/test_runtime_result_ingestion.py`：happy path、missing refs、schema failure、provenance mismatch、proposal gate negative cases。
- `examples/validation-runs/<YYYY-MM-DD>-runtime-result-ingestion.txt`：captured validation run，日期使用实际执行日。

注意：具体路径以 requirements baseline / review disposition 为准；如果 review 要求路径调整，应先处理 disposition 再实现。

## 验证链

每个阶段完成前至少运行：

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
```

第二阶段实现后还应加入 runtime result 相关测试和 CLI 验证，例如：

```bash
python3 -m unittest tests.test_runtime_result_ingestion -v
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
```

最终验证应更新到：

- `progress.md`
- `progress-history.md`
- `docs/releases/0.2/acceptance/checklist.md`
- `docs/releases/0.2/acceptance/evidence-index.md`
- 对应 review disposition

## 提交规则

每完成一个清晰阶段就提交一次。建议第一阶段提交信息：

```bash
git add <changed files>
git commit -m "docs: confirm Forge 0.2 runtime result ingestion scope"
```

第二阶段实现提交信息可用：

```bash
git add <changed files>
git commit -m "feat: add runtime result ingestion validation"
```

## 不要做

- 不要把 `temp.md` 加入 git；它是 human 临时文件并已被 `.gitignore` 排除。
- 不要使用 `docs/iterations/`、`v0.2`、`iteration-*` 作为 release package 路径或版本名。
- 不要在 `docs/releases/0.2/` 下创建 nested `reviews/`；review artifacts 统一放在 `docs/reviews/`。
- 不要把 Runtime output 直接写成 canonical LifeformSpec / SkillSpec / ContextPack。
- 不要自动更新长期 Memory / Skill / template；必须走 proposal + human approval gate。
- 不要依赖网络、API key、真实 Hermes production logs 或真实 Runtime credentials 来通过 0.2 release gate。

## 新 session 的完成定义

第一阶段完成定义：

- 0.2 Option A 决策已写入 release package。
- `scope/requirements.md` 是 stable baseline，不再是 draft。
- `open-questions.md` 无 implementation blocker。
- acceptance checklist / evidence index 已按 `F0.2-*` 对齐。
- requirements review report / disposition 存在并已处理。
- scaffold validator 纳入新增 review artifacts。
- validation chain 通过。
- `progress.md` / `progress-history.md` 已更新。
- git commit 完成且工作区干净。

第二阶段完成定义：

- Runtime Result Ingestion concept、schema、example、proposal/disposition example、CLI/library validation 和 tests 存在。
- validation run captured 并进入 evidence index。
- implementation review report / disposition 存在并已处理。
- validation chain 和 runtime result tests 通过。
- progress 文件更新，git commit 完成，工作区干净。
