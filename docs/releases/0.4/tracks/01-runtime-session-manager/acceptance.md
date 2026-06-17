# Track 01 Acceptance

| Requirement | Check | Evidence |
| --- | --- | --- |
| `F0.4-REQ-1` | RuntimeSession metadata 包含 projection / handoff / workflow skill refs。 | `tests/test_forge_run.py` |
| `F0.4-REQ-2` | `forge run --dry-run` 写 metadata / prompt 并打印 tmux commands。 | `tests/test_forge_run.py` |
| `F0.4-REQ-3` | `forge status` 能读取 metadata。 | `tests/test_forge_run.py` |
| `F0.4-XREQ-2` | dry-run 可无 provider credentials 运行。 | `python3 -m forge run ... --dry-run --no-attach` |
