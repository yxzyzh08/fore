已完成 read-only review。下面按 prompt 要求按 severity 排序输出 findings，所有发现均未修改任何文件。

# Findings

## Blocking

### B1 — `scripts/validate_scaffold.py` 引入了不存在的 expected file，验证脚本当前直接失败

- 文件：`scripts/validate_scaffold.py:65-68` 新增 4 条 `docs/reviews/release/0.3-software-rd-design-session-draft/*` 期望文件。
- 现状：
  - `README.md` ✓ 存在 (943 B)
  - `2026-05-01-claude-opus-4.7-review.prompt.md` ✓ 存在
  - `2026-05-01-claude-opus-4.7-review.md` 存在但为 0 字节占位
  - `2026-05-01-disposition.md` ✗ 不存在
- 当前实际行为：
  ```
  $ python3 scripts/validate_scaffold.py
  Missing expected files:
  - docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-disposition.md
  exit=1
  ```
- 为什么严重：`AGENTS.md` 与 0.3 `F0.3-XREQ-4`（Deterministic Local Validation）将 `validate_scaffold.py` 视为本地确定性 release gate；脚本 fail 意味着 0.3 的 deterministic validation 链条目前是 broken state；下一次实现 / review 都不能合理声称通过。
- 建议修复：把 `2026-05-01-claude-opus-4.7-review.md` 与 `2026-05-01-disposition.md` 这两个条目延迟到 review/disposition 真实写完后再加入 `EXPECTED_FILES`。本提交只保留 `README.md` 与 `*.prompt.md` 两条；review report 与 disposition 在下一个 commit 内同步加进 validator。或者反过来：在本次提交内同步把 review.md 写实、disposition.md 创建后再合并；不要让 placeholder 状态进入 main。

### B2 — `progress.md` / `progress-history.md` 声称 deterministic validation 通过，与当前 repo 状态相矛盾

- 文件：
  - `progress.md:79`：`` `python3 scripts/validate_scaffold.py` 通过于 2026-05-01T15:37 复跑，检查 188 个 expected files 和 JSON schema syntax。``
  - `progress-history.md:6`：`完整验证链通过（188 expected files，45 tests OK，canonical/projection/result validation passed，research-dev 与 software-rd design sessions schema passed）。`
- 现状两处都不成立：
  - `EXPECTED_FILES` 当前实际包含 192 条（不是 188）。
  - `validate_scaffold.py` 当前 exit code 1。
- 为什么严重：违反 `AGENTS.md` Self-Verify + Progress 纪律（“每条记录应写清验证命令结果”），并把不真实的 release-gate 通过状态写入 append-only history。后续任何实现都会读到错误的 baseline。
- 建议修复：与 B1 一起处理 —— 要么补齐缺失文件让验证真正通过、并把数字改成 192；要么同步缩减 validator 期望和 progress 声明，使 progress 中的命令结果与本地复跑一致。`progress-history.md` 已经是 append-only，需要再追加一条 correction 条目，而不是改写 15:37 历史条目。

## Minor

### M1 — `examples/design-sessions/software-rd-bootstrap/session.yaml` 同时使用 `question_backlog`（自定义扩展）与 `open_questions`（schema 字段），存在双源风险

- 文件：`session.yaml:109-139`（`question_backlog`）+ `session.yaml:183-207`（`open_questions`）。
- 内容上 `q-confirm-id ↔ oq1`、`q-workspace-scope ↔ oq2` 等高度重复，但字段命名 / 状态字段（`status: pending_human` vs `blocking: true`）不一致，易让人类或 validator 读出两个不同事实源。
- 建议修复：在 0.3 schema 升级前明确 `question_backlog` 是 `open_questions` 的扩展形式；或将 `open_questions` 简化为指向 backlog 的引用列表，避免双写漂移。可在 Track 01 schema 升级 task 中显式记下。

### M2 — `conversation_state.next_questions` 漏了 `q-learning-memory`

- 文件：`session.yaml:32-37` next_questions 列出 5 个 must-priority 问题；`session.yaml:135` 仍把 `q-learning-memory` 标 `priority: should`，但放在 `question_backlog`。
- 现象：human 读 next_questions 时不会看到 memory/learning 这一项，恢复对话时容易忽略。
- 建议修复：在 `human_facing_summary` 或 next_questions 注释中明确 next_questions 仅含 must-priority 问题；或在 `resume_prompt` 中追加“以及 should-priority 的 memory/learning gate 待回答”。

### M3 — `assumptions.a3` 把已被 0.3 release scope 决策处理过的事项重复列为 `pending_human`

- 文件：`session.yaml:150-152`：`0.3 release gate 不连接真实 Hermes，只验证 projection / handoff 文件。`
- 该判断已在 `docs/releases/0.3/scope/open-questions.md` Resolved For Draft Baseline #1 中给过 disposition；不应再回到 `pending_human`，否则 human 会误以为这条还能在样例层面被推翻。
- 建议修复：把 a3 状态改为 `inherited_from_release_disposition`（或类似），并在 rationale 中引用 scope/open-questions。当前 schema `additionalProperties: true` 容许该扩展。

### M4 — `decisions.d4` 把 transcript.md 当作自身决策的 evidence_ref，引用循环

- 文件：`session.yaml:178-182`，`evidence_refs: - examples/design-sessions/software-rd-bootstrap/transcript.md`。
- transcript 是同一会话副产物，作为 d4 的 evidence 等于自证，缺乏外部依据。
- 建议修复：把 d4 的 evidence_refs 改为指向具体外部参考（例如 `../dev-workflow-skills/AGENT.md` 中关于 stage-based delivery 的章节，或 0.3 requirements 中 workflow depth 相关条目）。transcript 仍可作为补充记录，但不应作为唯一依据。

### M5 — `created_at` / `updated_at` 时区与 0.1 archival session 不一致

- 文件：`session.yaml:5-6`：`+08:00`；`examples/design-sessions/research-dev-bootstrap/session.yaml:5-6` 用 `Z`。
- schema 允许任意 string，但跨样例时区不一致会让未来 validator/排序逻辑容易出错。
- 建议修复：约定 design-session 时间字段使用 `Z` UTC（与 status_history 保持一致），或在 0.3 schema 升级时显式约束格式。

### M6 — `draft_asset_plan` 中 ContextPack 路径与现存 workspace context-pack 命名冲突

- 文件：`session.yaml:218-221`：`workspaces/software/forge/software-rd-context-pack.yaml`。
- 仓库已有 `workspaces/software/forge/context-pack.yaml`（research-dev 使用）。规划中的 lifeform-scoped context-pack 与 workspace-scoped context-pack 是否并存、是否覆盖、是否需要 lifeform 子目录尚未在任何 spec 中说明。
- 建议修复：把命名 / 多 lifeform 共存这点显式加入 `q-workspace-scope` 或新增一项 question backlog（例如 `q-context-pack-shape`），避免下一轮直接落到一个未达成共识的路径。

### M7 — Track 01 acceptance 标 `[x]` 的项与对应 evidence 未由 validator 检查

- 文件：`docs/releases/0.3/tracks/01-conversational-design-session/acceptance.md:3-5`。
- 三个已勾项的 evidence（`conversation_state` / `turn_log` / `assumptions:pending_human`）目前只能由人眼在 session.yaml 中确认；尚无 schema/CLI 校验。
- 建议修复：保留勾选不放回，但在条目末尾标注 “evidence 由人工对照 yaml 确认；formal validator 待 `validate-design-session` CLI”。这样未来 CLI 上线时可以一次性把这三条转成机械证据。

### M8 — `evidence-index.md` 把 `F0.3-XREQ-1` 的 implementation evidence 算作“Draft sample captured”，但 baseline evidence 和 implementation evidence 描述偏弱

- 文件：`docs/releases/0.3/acceptance/evidence-index.md:14`。
- F0.3-XREQ-1 强调“Conversation-First, Not One-Shot Generation”，当前 implementation evidence 只是 “保留 question backlog 和 pending assumptions，不生成 canonical assets”。这条对“没有一键生成”是侧证；更直接的证据应当是 README / runbook / handoff 中保留 conversation-first 措辞，以及 sample session 没有越权落 canonical assets。
- 建议修复：在该单元格补一条指向 `docs/releases/0.3/README.md` Rule 段落或 `handoff/release-notes-draft.md` “不是一键生成” 文案，作为 conversation-first 的语言层证据；保留现有 sample 证据。

# 开放问题 / 假设

- 假设 `../dev-workflow-skills/` 仓库被同一开发者在评审时仍位于同一相对路径（已经在本地核对过该仓库与列举的 SKILL.md 路径存在）。如果该 repo 在 release artifact 中被外部用户使用，相对路径 `../dev-workflow-skills/` 不可达；建议在 session.yaml `reference_sources[*].ref` 中允许同时记录 commit/tag 或绝对源标识，否则 long-term reproducibility 无法保证。属于建议，不阻塞本次验收。
- 是否在本次提交内完成 review.md / disposition.md 写实，由 codex 决定；如果选择延迟到下一个 commit，必须先撤销 `validate_scaffold.py` 中对应两条期望，才能保持 deterministic validation 通过。
- session.yaml 中 `schema_version: "0.3-draft"` 仅做声明，目前 schema/validator 都不区分 0.1 vs 0.3 形态；这个 gap 在 Track 01 任务列表中已显式标记为 pending，不在本次评审阻塞范围内。

# Verification Run Summary

只读运行了以下命令并保留输出：

- `git diff --stat` —— 9 个 modified 文件 + 3 个 untracked（含 review 目录与示例 session、validation run）。
- `git diff -- <reviewed files>` —— 与 prompt 中范围一致；未发现 schema 字段违反 schema。
- `python3 scripts/validate_scaffold.py` —— **失败**，exit=1，提示 `docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-disposition.md` 缺失（见 B1）。
- 自定义 schema 校验（jsonschema Draft202012Validator + PyYAML，仅读取，不写文件）：
  - `examples/design-sessions/software-rd-bootstrap/session.yaml` —— OK
  - `examples/design-sessions/research-dev-bootstrap/session.yaml` —— OK
- `python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion` —— 45 tests OK。
- 文件存在性：`lifeforms/software-rd/`、`workspaces/software/forge/software-rd-*` 均不存在，确认未越权创建 canonical assets。
- `../dev-workflow-skills/skills/{workflow-protocol,workflow-router,developer,delivery-qa}/SKILL.md` 均存在，session.yaml `reference_sources` 路径解析正确。

# Overall Verdict

`READY_WITH_CHANGES`

设计会话本身严格遵守了 conversation-first / 未越权创建 canonical assets / 保留 open questions 等 0.3 scope 要求，YAML 与 schema 校验通过，未泄露 secrets，且对 `../dev-workflow-skills/` 的 “参考而非导入” 立场表达清晰。但是 `scripts/validate_scaffold.py` 与 `progress.md` / `progress-history.md` 之间的状态不自洽（B1、B2）打破了 deterministic validation gate；这两点必须在合并前修复（要么补齐 review.md / disposition.md，要么把它们从 EXPECTED_FILES 中暂时移除并修订 progress 的命令复跑结果）。Minor 项可在下一轮 disposition / schema 升级时合并处理。

依据 `CLAUDE.md` Read-Only Review Role 与 Progress & Status 规则，本次评审未修改任何被评审文件，未触动 `progress.md` / `progress-history.md`；如需根据本评审结论同步进度，请在采纳本 review 的 disposition commit 中由 codex 完成 progress 同步。
