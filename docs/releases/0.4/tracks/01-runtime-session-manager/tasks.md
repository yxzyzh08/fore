# Track 01 Tasks

- [x] 用 TDD 写 `tests/test_forge_run.py`，先观察 `forge.runtime_session` 缺失失败。
- [x] 实现 `forge/runtime_session.py` 的 plan、metadata、launch prompt 和 command builder。
- [x] 扩展 `forge/__main__.py`：`run`、`status`、`attach`、`stop`。
- [x] dry-run 不调用 Hermes / tmux，但写出 metadata 和 launch prompt。
- [x] 完成 Runtime Session manager deterministic validation；release gate 前如需发布再补 captured run 文件。
- [x] 支持 `--here` / `--project-root`，将 Forge control plane root 与目标项目 cwd 分离。
- [x] 新增 `pyproject.toml`，支持 `pip install -e /home/cgs/github_projects/forge` 后在目标项目目录运行 `python3 -m forge run software-rd --here`。
