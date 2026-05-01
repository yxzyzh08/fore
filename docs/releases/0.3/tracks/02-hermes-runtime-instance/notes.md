# Track 02 Notes

0.1 generated Hermes projections, but did not define a running instance handoff. 0.3 should close that gap enough for humans to run or resume the lifeform in Hermes while keeping Forge as control plane.


## 2026-05-01 Software-rd Handoff

Human 选择 Hermes runtime surface 方案 2：`per-project session`。Forge workspace 的 sample Runtime Instance id 为 `software-rd-for-forge`。

0.3 implementation 产物：

- Hermes projection：`examples/projections/hermes/software-rd/`。
- Runtime Instance handoff：`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`。
- Validation CLI：`python3 -m forge validate-runtime-instance hermes examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`。

Release gate 只验证文件和 provenance，不启动、连接或监控真实 Hermes 进程。
