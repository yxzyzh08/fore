# Track 01 Runtime Session Manager Brief

## Goal

实现 `forge run` / `status` / `attach` / `stop`，让 Forge 可以管理本地 Hermes Runtime Session plan。

## Deliverables

- `forge/runtime_session.py`。
- `forge/__main__.py` CLI subcommands。
- `tests/test_forge_run.py`。
- `docs/concepts/runtime-session.md`。

## Acceptance

- `forge run --dry-run --no-attach` 写出 metadata 和 launch prompt。
- `forge status` 读取 metadata。
- `forge attach --dry-run` / `forge stop --dry-run` 打印 tmux command。
