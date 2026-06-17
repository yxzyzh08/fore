# Forge 0.4 Carryover

0.4 deliberately leaves these items for future releases:

- Production Hermes bridge and transcript ingestion.
- Stable Hermes session id capture / export.
- RuntimeSession state write-back from `planned` to `running` / `stopped`.
- Full RuntimeInstanceSpec across multiple runtimes.
- OpenClaw Adapter implementation.
- CaseRecord for service_workflow / standby lifeforms.
- Event sourcing, retention policy, query and audit UI.
- Automatic Forge Workspace / ContextPack registration for newly created software projects; 0.4 `--here` can develop external projects but does not canonicalize them automatically.
