# Track 02 Tasks

- [x] Define Hermes Runtime Instance handoff fields for the human-approved sample Lifeform, not for Factory Architect as an independent Lifeform。
- [x] Decide whether handoff needs its own schema in 0.3：0.3 使用 lightweight validator 而非独立 JSON Schema；schema 可作为后续长期 RuntimeInstanceSpec。
- [x] Add handoff example for the first 0.3 sample Lifeform：`examples/runtime-instances/hermes/software-rd/instance-handoff.yaml`。
- [x] Add `python3 -m forge validate-runtime-instance hermes <path>` validation for handoff refs to Hermes projection manifest, profile, skills, memory seed and runtime notes。
- [x] Document Hermes handoff semantics without making real Hermes CLI / credentials a release dependency。
- [x] Preserve Forge / Runtime / Executor boundary in docs and tests。
