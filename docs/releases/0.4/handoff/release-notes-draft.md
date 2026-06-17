# Forge 0.4 Release Notes Draft

Forge 0.4 introduces a usable local Hermes Runtime Session path for the `software-rd` Lifeform.

## Highlights

- Added `python3 -m forge run software-rd --workspace forge` as the preferred local Runtime Session launcher for Forge workspace work.
- Added `python3 -m forge run software-rd --here` and `--project-root` so new software projects can use their own cwd while Forge remains the control plane.
- Added RuntimeSession metadata and launch prompt generation under ignored `build/` output for Forge, and under target project `.forge/runtime-sessions/` for external projects.
- Added `forge status`, `forge attach` and `forge stop` for local session lifecycle.
- Added `lifeforms/software-rd/skills/project-workflow.md` so execution workflow and review policy are project-local.
- Added `pyproject.toml` and `scripts/setup-forge-dev-env.py` for PEP 668-safe source-linked local development.
- Kept the 0.3 launcher script as a transitional helper.

## Boundaries

0.4 is not a production Hermes bridge. It does not read Hermes transcripts, export RunRecord automatically, implement OpenClaw, or create production event sourcing.
