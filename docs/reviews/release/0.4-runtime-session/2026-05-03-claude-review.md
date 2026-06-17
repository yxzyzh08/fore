# Claude Code Review: 0.4 Runtime Session

Verdict: `CHANGES_REQUESTED`

## Review Attempts

First attempt:

```bash
{ prompt; cat /tmp/forge-0.4-runtime-session.diff; } | env -u ANTHROPIC_AUTH_TOKEN bash -ic 'claude -p --model opus --effort max --allowedTools Read --max-turns 5'
```

Result: failed with `Error: Reached max turns (5)`.

Second attempt used a narrower no-tools read-only prompt:

```bash
{ prompt; cat /tmp/forge-0.4-runtime-session.diff; } | env -u ANTHROPIC_AUTH_TOKEN bash -ic 'claude -p --model sonnet --effort high --allowedTools "" --max-turns 1'
```

Result: completed and returned findings below.

## Findings

### B1: Eager default evaluation may affect unrelated CLI subcommands

`forge/__main__.py` originally evaluated `default_runtime_session_dir(ROOT, "hermes", "software-rd", "forge")` inside `build_parser()` for `status`, `attach` and `stop` defaults.

Risk: if default path construction becomes non-trivial or raises later, parser construction could fail before unrelated commands run.

Recommended fix: use `default=None` in argparse and resolve the default inside the command handler.

### B2: `launch_runtime_session` return type was not reviewable from partial diff

The reviewer could not inspect `forge/runtime_session.py` because the review diff captured only tracked files and omitted untracked new files.

Risk: if `launch_runtime_session` returned `None`, `main()` could silently exit 0 after failures.

Recommended fix: ensure `launch_runtime_session` returns int and include new files in future review prompts.

## Advisory

### A1: `toolsets` is passed to both plan and launcher

`toolsets` appears both in RuntimeSession metadata and the launch call. This is acceptable in the current callsite but should remain synchronized.

## Residual Risks

- The useful review was limited by the initial diff packaging omission: untracked new files were not included in `/tmp/forge-0.4-runtime-session.diff`.
- Review ran with no tools in the successful attempt, so it did not independently read the filesystem.
