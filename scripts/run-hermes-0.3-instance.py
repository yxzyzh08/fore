#!/usr/bin/env python3
"""Launch the Forge 0.3 software-rd Hermes handoff as a Hermes session."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIFEFORM_ID = "software-rd"
WORKSPACE_ID = "forge"
RUNTIME_TARGET = "hermes"
INSTANCE_ID = "software-rd-for-forge"
SESSION_SOURCE = "forge-0.3-software-rd"
DEFAULT_TOOLSETS = "file,terminal,search,todo"

PROJECTION_DIR = ROOT / "examples/projections/hermes/software-rd"
HANDOFF_PATH = ROOT / "examples/runtime-instances/hermes/software-rd/instance-handoff.yaml"
SYSTEM_PROMPT_PATH = PROJECTION_DIR / "system_prompt.md"
PROFILE_PATH = PROJECTION_DIR / "profile.yaml"
SKILL_INDEX_PATH = PROJECTION_DIR / "skills/index.md"
MEMORY_SEED_PATH = PROJECTION_DIR / "memory_seed.md"
RUNTIME_NOTES_PATH = PROJECTION_DIR / "runtime_notes.md"
SESSION_DIR = ROOT / "build/hermes/software-rd/runtime-session"
LAUNCH_PROMPT_PATH = SESSION_DIR / "launch-prompt.md"


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def run_command(command: list[str]) -> None:
    completed = subprocess.run(command, cwd=ROOT, text=True, check=False)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def validate_handoff() -> None:
    commands = [
        [sys.executable, "-m", "forge", "validate", LIFEFORM_ID, "--workspace", WORKSPACE_ID],
        [sys.executable, "-m", "forge", "validate-projection", RUNTIME_TARGET, rel(PROJECTION_DIR)],
        [sys.executable, "-m", "forge", "validate-runtime-instance", RUNTIME_TARGET, rel(HANDOFF_PATH)],
    ]
    for command in commands:
        print("$ " + " ".join(command))
        run_command(command)


def build_launch_prompt(user_query: str | None) -> str:
    task_text = user_query or "请先接管 Forge 0.3 software-rd Runtime Instance，读取项目状态，然后询问我下一个研发任务。"
    return f"""# Forge 0.3 Hermes Runtime Instance Launch Contract

你现在运行的是 Forge 0.3 sample Hermes Runtime Instance。

Runtime Instance:
- instance_id: {INSTANCE_ID}
- runtime: hermes
- lifeform_id: {LIFEFORM_ID}
- workspace_id: {WORKSPACE_ID}
- session_surface: per_project_session

Canonical / projection references:
- profile: {rel(PROFILE_PATH)}
- system_prompt: {rel(SYSTEM_PROMPT_PATH)}
- skill_index: {rel(SKILL_INDEX_PATH)}
- memory_seed: {rel(MEMORY_SEED_PATH)}
- runtime_notes: {rel(RUNTIME_NOTES_PATH)}
- handoff: {rel(HANDOFF_PATH)}

Required startup behavior:
1. 使用中文与用户沟通，文件名、命令和 schema 字段可保留 English。
2. 先读取并遵守 `AGENTS.md`、`progress.md`、`progress-history.md` 和下方投影内容。
3. 接管 `software-rd` 的任务流程：intake -> requirements-confirmation -> execute -> verify -> deliver -> reflect。
4. 不要执行项目变更直到需求确认完成；小型只读检查可以直接执行。
5. 对 Forge 仓库内 owned project 变更默认有完整研发权限，但高风险、破坏性、外部发布、credential/provider 修改必须有明确用户请求。
6. 不要把 Runtime output 或 Executor output 直接写成长期 canonical assets；长期 memory / SkillSpec / template 变化必须走 proposal / disposition。
7. 每次修改 Forge 仓库文件后，按 `AGENTS.md` 更新 `progress.md` 并追加 `progress-history.md`；重要完成任务应做 read-only review / disposition。

User task:
{task_text}

---

## Projected System Prompt

{read_text(SYSTEM_PROMPT_PATH)}

---

## Runtime Notes

{read_text(RUNTIME_NOTES_PATH)}

---

## Memory Seed

{read_text(MEMORY_SEED_PATH)}

---

## Skill Projection Index

{read_text(SKILL_INDEX_PATH)}

---

## Runtime Instance Handoff

```yaml
{read_text(HANDOFF_PATH)}
```
"""


def hermes_query_command(prompt: str, args: argparse.Namespace) -> list[str]:
    command = [
        args.hermes_bin,
        "chat",
        "--source",
        SESSION_SOURCE,
        "-t",
        args.toolsets,
        "--max-turns",
        str(args.max_turns),
    ]
    if args.provider:
        command.extend(["--provider", args.provider])
    if args.model:
        command.extend(["-m", args.model])
    if args.quiet:
        command.append("--quiet")
    command.extend(["-q", prompt])
    return command


def print_shell_command(command: list[str]) -> None:
    print("$ " + " ".join(subprocess.list2cmdline([part]) for part in command))


def launch_query(prompt: str, args: argparse.Namespace) -> None:
    command = hermes_query_command(prompt, args)
    print_shell_command(command)
    if not args.dry_run:
        run_command(command)


def tmux_commands(args: argparse.Namespace) -> list[list[str]]:
    session_name = args.session_name
    hermes_command = [
        args.hermes_bin,
        "chat",
        "--source",
        SESSION_SOURCE,
        "-t",
        args.toolsets,
        "--max-turns",
        str(args.max_turns),
    ]
    if args.provider:
        hermes_command.extend(["--provider", args.provider])
    if args.model:
        hermes_command.extend(["-m", args.model])
    shell_hermes_command = subprocess.list2cmdline(hermes_command)
    commands = [
        ["tmux", "new-session", "-d", "-s", session_name, "-c", str(ROOT), shell_hermes_command],
        ["tmux", "load-buffer", "-b", f"{session_name}-launch", str(LAUNCH_PROMPT_PATH)],
        ["tmux", "paste-buffer", "-t", session_name, "-b", f"{session_name}-launch"],
        ["tmux", "send-keys", "-t", session_name, "Enter"],
    ]
    if args.attach:
        commands.append(["tmux", "attach", "-t", session_name])
    return commands


def launch_interactive(prompt: str, args: argparse.Namespace) -> None:
    if shutil.which("tmux") is None:
        raise SystemExit("tmux is required for interactive Hermes launch. Use --query for one-shot mode.")
    if args.dry_run:
        print(f"Would write launch prompt: {rel(LAUNCH_PROMPT_PATH)}")
    else:
        SESSION_DIR.mkdir(parents=True, exist_ok=True)
        LAUNCH_PROMPT_PATH.write_text(prompt, encoding="utf-8")
        print(f"Wrote launch prompt: {rel(LAUNCH_PROMPT_PATH)}")
    for command in tmux_commands(args):
        print_shell_command(command)
        if not args.dry_run:
            run_command(command)
    if not args.attach:
        print(f"Attach with: tmux attach -t {args.session_name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the Forge 0.3 software-rd Hermes Runtime Instance handoff.")
    parser.add_argument("--query", help="Run Hermes once with this user task instead of starting an interactive tmux session.")
    parser.add_argument("--print-launch-prompt", action="store_true", help="Print the generated launch prompt and exit.")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without launching Hermes.")
    parser.add_argument("--skip-validation", action="store_true", help="Skip Forge canonical/projection/handoff validation before launch.")
    parser.add_argument("--hermes-bin", default="hermes", help="Hermes executable path. Default: hermes.")
    parser.add_argument("--toolsets", default=DEFAULT_TOOLSETS, help=f"Hermes toolsets. Default: {DEFAULT_TOOLSETS}.")
    parser.add_argument("--model", help="Optional Hermes model override.")
    parser.add_argument("--provider", help="Optional Hermes provider override.")
    parser.add_argument("--max-turns", type=int, default=30, help="Hermes max tool-calling turns. Default: 30.")
    parser.add_argument("--session-name", default=INSTANCE_ID, help=f"tmux session name. Default: {INSTANCE_ID}.")
    parser.add_argument("--attach", dest="attach", action="store_true", default=True, help="Attach to tmux after launch. Default: true.")
    parser.add_argument("--no-attach", dest="attach", action="store_false", help="Start tmux session without attaching.")
    parser.add_argument("--quiet", action="store_true", help="Pass --quiet in one-shot query mode.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if not args.skip_validation:
        validate_handoff()
    prompt = build_launch_prompt(args.query)
    if args.print_launch_prompt:
        print(prompt)
        return 0
    if args.query:
        launch_query(prompt, args)
        return 0
    launch_interactive(prompt, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
