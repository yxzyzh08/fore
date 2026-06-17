You are doing a read-only review for Forge repository changes. Do not modify files.

Review the changes for adding scripts/run-hermes-0.3-instance.py, docs/runbooks/run-hermes-0.3-instance.md, tests/test_run_hermes_0_3_instance.py, README/runbook/scaffold updates.

Review goals:
1. Identify bugs, safety issues, or behavioral regressions in the script.
2. Check that it does not overclaim production Hermes bridge capability; it should be a local Hermes CLI handoff launcher.
3. Check tests cover launch prompt, one-shot dry run, and interactive dry run behavior.
4. Check docs are consistent with Forge 0.3 boundary and generated projection semantics.
5. Return findings first, ordered by severity, with file/line refs. If no blocking findings, state that explicitly.

Context:
- Forge 0.3 is conversation-first Lifeform creation. It has a software-rd Hermes projection and Runtime Instance handoff, but no production Hermes bridge.
- Canonical source remains Forge assets; projection files are generated evidence.
- Script should validate canonical assets, projection, and handoff before launch unless --skip-validation.

The review prompt executed by Codex also included the full current diff and numbered new-file contents. A generated copy was staged at `/tmp/forge-run-hermes-0.3-review-prompt.md` during the review attempt.
