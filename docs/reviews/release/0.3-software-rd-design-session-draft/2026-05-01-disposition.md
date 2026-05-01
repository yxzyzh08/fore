# 0.3 software-rd Design Session Draft Review Disposition

## Review

- Prompt：`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-claude-opus-4.7-review.prompt.md`
- Report：`docs/reviews/release/0.3-software-rd-design-session-draft/2026-05-01-claude-opus-4.7-review.md`
- Verdict：`READY_WITH_CHANGES`

## Summary

Claude Code read-only review 确认 `software-rd` design-session draft 符合 0.3 conversation-first 方向：没有越权创建 canonical assets，`../dev-workflow-skills/` 被表达为参考而非直接导入，open questions 和 pending assumptions 得到保留。

Review 阻塞项主要来自 review/disposition artifact 尚未齐备时已加入 scaffold validator，导致 reviewer 当时观察到 `validate_scaffold.py` 失败。该问题通过补齐 review report / disposition 并复跑 validation 解决。

## Disposition

| Finding | Severity | Decision | Action |
| --- | --- | --- | --- |
| B1 scaffold expected file 缺失 | blocking | Accepted | 已创建本 disposition 文件；review report 已由 Claude Code 写实；`scripts/validate_scaffold.py` 保留 review artifacts，并在最终验证中通过。 |
| B2 progress / history 验证声明与当时 repo 状态不一致 | blocking | Accepted | 已在 disposition 后复跑完整验证；`progress.md` / `progress-history.md` 记录最终通过状态和 192 expected files。 |
| M1 `question_backlog` / `open_questions` 双源风险 | minor | Accepted for next schema work | 现阶段保留两者以兼容 0.1 schema；Track 01 schema / validator task 将明确 `question_backlog` 是 0.3 扩展，`open_questions` 是 compatibility summary。 |
| M2 `next_questions` 漏 memory / learning | minor | Accepted | 已把 `q-learning-memory` 加入 `conversation_state.next_questions` 和 resume prompt。 |
| M3 inherited Hermes no-connection decision 不应 pending | minor | Accepted | 已将 `assumptions.a3.status` 改为 `inherited_from_release_disposition`，并引用 `docs/releases/0.3/scope/open-questions.md`。 |
| M4 d4 evidence 自证 | minor | Accepted | 已将 d4 evidence refs 改为 `../dev-workflow-skills/AGENT.md`、`workflow-protocol`、`developer`、`delivery-qa`。 |
| M5 timestamp timezone inconsistency | minor | Accepted | 已将 `created_at`、`updated_at`、`turn_log.at` 和 status history timestamp 改为 UTC `Z`。 |
| M6 ContextPack path / multi-lifeform 共存未明确 | minor | Accepted | 已把 multi-lifeform ContextPack coexistence 加入 `q-workspace-scope` 和 `oq2`。 |
| M7 Track 01 acceptance 勾选项未由 validator 检查 | minor | Accepted | 已在三条已勾 acceptance 后标注当前为人工对照 YAML evidence，formal validator 待 `validate-design-session` CLI。 |
| M8 XREQ-1 evidence 偏弱 | minor | Accepted | 已在 evidence index 补充 `docs/releases/0.3/README.md` Rule 段落和 release notes conversation-first 文案。 |

## Remaining Risks

- `question_backlog`、`conversation_state`、`assumptions` 仍依赖 schema `additionalProperties`，正式 semantic validation 尚未实现；这是 Track 01 后续任务，不阻塞当前 design-session draft。
- 尚未创建 canonical `lifeforms/software-rd/`、ContextPack、approval record 或 Hermes handoff；这是 intentional，因为下一步需要 human 确认 id/name、workspace、autonomy、workflow depth 和 Hermes surface。

## Final Verification

Disposition 后复跑：

```bash
python3 scripts/validate_scaffold.py
python3 -m unittest tests.test_canonical_validation tests.test_hermes_projection tests.test_runtime_result_ingestion -v
python3 -m forge validate research-dev --workspace forge
python3 -m forge validate-projection hermes examples/projections/hermes/research-dev
python3 -m forge validate-result examples/runtime-results/hermes/research-dev/run-record.json
python3 - <<'PY'
from pathlib import Path
import json
import yaml
from jsonschema import Draft202012Validator
root = Path('.')
schema = json.loads((root / 'schemas/lifeform-design-session.schema.json').read_text(encoding='utf-8'))
validator = Draft202012Validator(schema)
for rel in ['examples/design-sessions/research-dev-bootstrap/session.yaml', 'examples/design-sessions/software-rd-bootstrap/session.yaml']:
    path = root / rel
    errors = sorted(validator.iter_errors(yaml.safe_load(path.read_text(encoding='utf-8'))), key=lambda e: list(e.path))
    if errors:
        print(f'{rel}: failed')
        raise SystemExit(1)
    print(f'{rel}: passed')
PY
```

Result：PASS；`python3 scripts/validate_scaffold.py` 检查 192 expected files 和 JSON schema syntax；45 tests OK；canonical / Hermes projection / runtime result validation passed；research-dev 与 software-rd design sessions schema passed。
