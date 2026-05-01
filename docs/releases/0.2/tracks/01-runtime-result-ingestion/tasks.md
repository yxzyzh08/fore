# Track 01 Tasks

- [ ] 定义 Runtime Result Ingestion concept：`docs/concepts/runtime-result-ingestion.md`。
- [ ] 定义最小 `RunRecord` schema：`schemas/run-record.schema.json`。
- [ ] 增加 `research-dev` sample runtime result：`examples/runtime-results/hermes/research-dev/run-record.json`。
- [ ] 实现 `forge/result_ingestion.py` library 与本地 deterministic validation entry：`python3 -m forge validate-result <path>`。
- [ ] 增加 happy path 和 error path tests：`tests/test_runtime_result_ingestion.py`。
- [ ] 增加 Runtime result 到 proposal / disposition 的示例。
- [ ] 捕获 validation run：`examples/validation-runs/<date>-runtime-result-ingestion.txt`。
- [ ] 运行 Runtime Result Ingestion implementation review / disposition。
- [ ] 更新 acceptance evidence、progress 和 scaffold validator。
