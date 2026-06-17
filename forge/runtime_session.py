from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

CONTROL_PLANE_ID = "forge"

from .projection import validate_hermes_projection
from .runtime_instance import validate_runtime_instance_handoff
from .validation import ROOT, ValidationResult, load_yaml, validate_canonical_assets

DEFAULT_TOOLSETS = "file,terminal,search,todo"
DEFAULT_SESSION_SOURCE = "forge-runtime-session"
DEFAULT_RELEASE = "0.4-draft"
DEFAULT_MAX_TURNS = 30
TMUX_READY_ATTEMPTS = 40
TMUX_READY_DELAY_SECONDS = 0.25
PROJECT_WORKFLOW_SKILL = "project-workflow.md"


@dataclass(frozen=True)
class RuntimeSessionPlan:
    runtime: str
    lifeform_id: str
    workspace_id: str
    session_name: str
    session_dir: Path
    metadata_path: Path
    launch_prompt_path: Path
    launch_prompt: str
    metadata: dict[str, Any]


def _display_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def _read_text_if_exists(path: Path, *, display_root: Path = ROOT) -> str:
    if not path.is_file():
        return f"Missing file: {_display_path(path, display_root)}\n"
    return path.read_text(encoding="utf-8")


def _slug_from_path(path: Path) -> str:
    slug = path.resolve().name.strip().lower().replace("_", "-")
    cleaned = "".join(char if char.isalnum() or char == "-" else "-" for char in slug)
    return "-".join(part for part in cleaned.split("-") if part) or "project"


def _load_yaml_if_exists(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    data = load_yaml(path) or {}
    return data if isinstance(data, dict) else {}


def default_runtime_session_dir(root: Path, runtime: str, lifeform_id: str, workspace_id: str) -> Path:
    if workspace_id == "forge":
        return root / "build" / runtime / lifeform_id / "runtime-session"
    return root / "build" / runtime / lifeform_id / "runtime-sessions" / workspace_id


def projection_dir(root: Path, runtime: str, lifeform_id: str) -> Path:
    return root / "examples" / "projections" / runtime / lifeform_id


def handoff_path(root: Path, runtime: str, lifeform_id: str) -> Path:
    return root / "examples" / "runtime-instances" / runtime / lifeform_id / "instance-handoff.yaml"


def project_workflow_skill_path(root: Path, lifeform_id: str) -> Path:
    return root / "lifeforms" / lifeform_id / "skills" / PROJECT_WORKFLOW_SKILL


def _session_name(
    lifeform: dict[str, Any],
    handoff: dict[str, Any],
    lifeform_id: str,
    workspace_id: str,
    *,
    target_project_root: Path,
    control_plane_root: Path,
) -> str:
    if target_project_root.resolve() == control_plane_root.resolve():
        runtime = handoff.get("runtime") or {}
        if runtime.get("instance_id"):
            return str(runtime["instance_id"])
    pattern = ((lifeform.get("runtime_targets") or {}).get("hermes") or {}).get("session_id_pattern")
    if isinstance(pattern, str) and pattern:
        return pattern.format(workspace_id=workspace_id, lifeform_id=lifeform_id)
    return f"{lifeform_id}-for-{workspace_id}"


def _metadata(
    *,
    runtime: str,
    lifeform_id: str,
    workspace_id: str,
    session_name: str,
    session_dir: Path,
    projection: Path,
    handoff: Path,
    workflow_skill: Path,
    toolsets: str,
    release: str,
    root: Path,
    target_project_root: Path,
) -> dict[str, Any]:
    toolset_list = [item.strip() for item in toolsets.split(",") if item.strip()]
    return {
        "record_type": "runtime_session",
        "release": release,
        "state": "planned",
        "runtime": runtime,
        "lifeform_id": lifeform_id,
        "workspace_id": workspace_id,
        "control_plane_id": CONTROL_PLANE_ID,
        "control_plane_root": str(root),
        "target_project_root": str(target_project_root),
        "session_name": session_name,
        "session_source": DEFAULT_SESSION_SOURCE,
        "session_surface": "per_project_session",
        "session_dir": _display_path(session_dir, target_project_root),
        "launch_prompt_ref": _display_path(session_dir / "launch-prompt.md", target_project_root),
        "metadata_ref": _display_path(session_dir / "runtime-session.json", target_project_root),
        "projection_ref": _display_path(projection, root),
        "handoff_ref": _display_path(handoff, root),
        "project_workflow_skill_ref": _display_path(workflow_skill, root),
        "toolsets": toolset_list,
        "governance": {
            "workflow_source": "project-local SkillSpec",
            "review_policy": "risk_based_review",
            "canonical_changes_require_human_approval": True,
            "destructive_actions_require_explicit_user_request": True,
        },
        "commands": {
            "attach": f"tmux attach -t {session_name}",
            "stop": f"tmux kill-session -t {session_name}",
        },
    }


def build_runtime_session_plan(
    lifeform_id: str,
    workspace_id: str,
    *,
    runtime: str = "hermes",
    session_dir: Path | None = None,
    session_name: str | None = None,
    user_query: str | None = None,
    toolsets: str = DEFAULT_TOOLSETS,
    release: str = DEFAULT_RELEASE,
    root: Path = ROOT,
    target_project_root: Path | None = None,
) -> RuntimeSessionPlan:
    if runtime != "hermes":
        raise ValueError("Forge 0.4 runtime sessions support only hermes")
    root = root.resolve()
    resolved_target_root = (target_project_root or root).resolve()
    session_dir = (
        session_dir
        or (
            default_runtime_session_dir(root, runtime, lifeform_id, workspace_id)
            if resolved_target_root == root
            else resolved_target_root / ".forge" / "runtime-sessions" / lifeform_id
        )
    ).resolve()
    proj = projection_dir(root, runtime, lifeform_id)
    handoff = handoff_path(root, runtime, lifeform_id)
    workflow_skill = project_workflow_skill_path(root, lifeform_id)
    lifeform = _load_yaml_if_exists(root / "lifeforms" / lifeform_id / "lifeform.yaml")
    handoff_data = _load_yaml_if_exists(handoff)
    resolved_session_name = session_name or _session_name(
        lifeform,
        handoff_data,
        lifeform_id,
        workspace_id,
        target_project_root=resolved_target_root,
        control_plane_root=root,
    )

    metadata = _metadata(
        runtime=runtime,
        lifeform_id=lifeform_id,
        workspace_id=workspace_id,
        session_name=resolved_session_name,
        session_dir=session_dir,
        projection=proj,
        handoff=handoff,
        workflow_skill=workflow_skill,
        toolsets=toolsets,
        release=release,
        root=root,
        target_project_root=resolved_target_root,
    )
    launch_prompt = build_launch_prompt(
        metadata=metadata,
        user_query=user_query,
        projection=proj,
        handoff=handoff,
        workflow_skill=workflow_skill,
        root=root,
        target_project_root=resolved_target_root,
    )
    return RuntimeSessionPlan(
        runtime=runtime,
        lifeform_id=lifeform_id,
        workspace_id=workspace_id,
        session_name=resolved_session_name,
        session_dir=session_dir,
        metadata_path=session_dir / "runtime-session.json",
        launch_prompt_path=session_dir / "launch-prompt.md",
        launch_prompt=launch_prompt,
        metadata=metadata,
    )


def build_launch_prompt(
    *,
    metadata: dict[str, Any],
    user_query: str | None,
    projection: Path,
    handoff: Path,
    workflow_skill: Path,
    root: Path,
    target_project_root: Path,
) -> str:
    target_is_control_plane = target_project_root.resolve() == root.resolve()
    task_text = user_query or (
        "请接管这个 Forge Runtime Session，读取项目状态，然后询问我下一个研发任务。"
        if target_is_control_plane
        else "请接管目标项目的 Software R&D Runtime Session，先读取目标项目状态，然后询问我要开发的新项目任务。"
    )
    target_rules = ["AGENTS.md", "CLAUDE.md", "README.md", "progress.md", "progress-history.md"]
    target_rule_lines = "\n".join(f"- `{name}`" for name in target_rules)
    forge_progress_rule = (
        "8. 修改 Forge 仓库文件后同步 `progress.md` 与 `progress-history.md`。"
        if target_is_control_plane
        else "8. 不要把 Forge 仓库当作目标项目；只有修改 Forge control plane 资产时才同步 Forge 的 `progress.md` 与 `progress-history.md`。"
    )
    startup_context_rule = (
        "2. 先读取 `AGENTS.md`、`progress.md`、`progress-history.md`、"
        f"`{metadata['project_workflow_skill_ref']}` 和下方 projection / handoff 内容。"
        if target_is_control_plane
        else "2. 先读取目标项目本地上下文；优先读取目标项目本地规则，不要默认读取 Forge 仓库的 `AGENTS.md` / `progress.md` 作为目标项目规则。"
    )
    system_prompt_path = projection / "system_prompt.md"
    runtime_notes_path = projection / "runtime_notes.md"
    memory_seed_path = projection / "memory_seed.md"
    skill_index_path = projection / "skills" / "index.md"
    metadata_json = json.dumps(metadata, indent=2, ensure_ascii=False)
    return f"""# Forge 0.4 Runtime Session Launch Contract

你现在运行的是 Forge 0.4 draft local Runtime Session。Forge 是 control plane；Hermes 是 Runtime；Claude Code / Codex 只是 Runtime 可调用的 Executor。

Runtime session metadata:
```json
{metadata_json}
```

Control plane / target project boundary:
- Forge control plane root: `{root}`
- 目标项目 root: `{target_project_root}`
- Forge 提供 LifeformSpec、projection、handoff 和 project workflow skill。
- 目标项目是本次研发工作的 cwd 和主要上下文；不要把 Forge 仓库当作目标项目。

Target project local context candidates:
{target_rule_lines}

Required startup behavior:
1. 使用中文与用户沟通，文件名、命令、Schema 字段和专业术语可以保留 English。
{startup_context_rule}
3. 执行流程以 project-local workflow skill 为准：Task Contract -> Inspect -> Execute -> Self-Verify -> Risk-Based Review -> Progress -> Deliver -> Reflect。
4. 不要把全局/default skill 当作项目流程事实源；通用 skill 只能作为 project workflow skill 选择后的执行方法。
5. 不是每个任务都默认触发 Claude Code review；按 `risk_based_review` 判断。release gate、canonical schema、LifeformSpec、SkillSpec、ContextPack、Runtime Adapter、外部发布和高风险代码变更需要 independent review / disposition。
6. 不要执行项目变更直到需求确认完成；只读检查可以先执行。
7. 不要把 Runtime output 或 Executor output 直接固化为长期 canonical assets；长期 memory / SkillSpec / template 变化必须走 proposal / disposition。
{forge_progress_rule}

User task:
{task_text}

---

## Project Workflow Skill

{_read_text_if_exists(workflow_skill, display_root=root)}

---

## Projected System Prompt

{_read_text_if_exists(system_prompt_path, display_root=root)}

---

## Runtime Notes

{_read_text_if_exists(runtime_notes_path, display_root=root)}

---

## Memory Seed

{_read_text_if_exists(memory_seed_path, display_root=root)}

---

## Skill Projection Index

{_read_text_if_exists(skill_index_path, display_root=root)}

---

## Runtime Instance Handoff

```yaml
{_read_text_if_exists(handoff, display_root=root)}
```
"""


def validate_runtime_session_inputs(lifeform_id: str, workspace_id: str, runtime: str, *, root: Path = ROOT) -> list[ValidationResult]:
    if runtime != "hermes":
        raise ValueError("Forge 0.4 runtime sessions support only hermes")
    return [
        validate_canonical_assets(lifeform_id, workspace_id, root=root),
        validate_hermes_projection(projection_dir(root, runtime, lifeform_id), root=root),
        validate_runtime_instance_handoff(runtime, handoff_path(root, runtime, lifeform_id), root=root),
    ]


def write_runtime_session_plan(plan: RuntimeSessionPlan) -> None:
    plan.session_dir.mkdir(parents=True, exist_ok=True)
    plan.launch_prompt_path.write_text(plan.launch_prompt, encoding="utf-8")
    plan.metadata_path.write_text(json.dumps(plan.metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _shell_join(command: list[str]) -> str:
    return " ".join(subprocess.list2cmdline([part]) for part in command)


def print_shell_command(command: list[str]) -> None:
    print("$ " + _shell_join(command))


def _run_command(command: list[str], *, cwd: Path = ROOT) -> int:
    completed = subprocess.run(command, cwd=cwd, text=True, check=False)
    return completed.returncode


def _run_command_for_plan(command: list[str], plan: RuntimeSessionPlan) -> int:
    return _run_command(command, cwd=Path(str(plan.metadata["target_project_root"])))


def tmux_session_exists(session_name: str) -> bool:
    completed = subprocess.run(
        ["tmux", "has-session", "-t", session_name],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        text=True,
        check=False,
    )
    return completed.returncode == 0


def wait_for_tmux_session(session_name: str, *, attempts: int = TMUX_READY_ATTEMPTS) -> bool:
    for attempt in range(attempts):
        if tmux_session_exists(session_name):
            return True
        if attempt < attempts - 1:
            time.sleep(TMUX_READY_DELAY_SECONDS)
    return False


def hermes_query_command(
    plan: RuntimeSessionPlan,
    *,
    hermes_bin: str = "hermes",
    toolsets: str = DEFAULT_TOOLSETS,
    max_turns: int = DEFAULT_MAX_TURNS,
    provider: str | None = None,
    model: str | None = None,
    quiet: bool = False,
) -> list[str]:
    command = [
        hermes_bin,
        "chat",
        "--source",
        DEFAULT_SESSION_SOURCE,
        "-t",
        toolsets,
        "--max-turns",
        str(max_turns),
    ]
    if provider:
        command.extend(["--provider", provider])
    if model:
        command.extend(["-m", model])
    if quiet:
        command.append("--quiet")
    command.extend(["-q", plan.launch_prompt])
    return command


def _bootstrap_message(plan: RuntimeSessionPlan) -> str:
    target_root = Path(str(plan.metadata.get("target_project_root", ROOT))).resolve()
    prompt_ref = _display_path(plan.launch_prompt_path, target_root)
    return (
        "请接管这个 Forge Runtime Session。启动契约已写入 "
        f"`{prompt_ref}`；请先读取该文件并按其中 Required startup behavior 执行。"
    )


def tmux_launch_commands(
    plan: RuntimeSessionPlan,
    *,
    hermes_bin: str = "hermes",
    toolsets: str = DEFAULT_TOOLSETS,
    max_turns: int = DEFAULT_MAX_TURNS,
    provider: str | None = None,
    model: str | None = None,
    attach: bool = True,
) -> list[list[str]]:
    hermes_command = [
        hermes_bin,
        "chat",
        "--source",
        DEFAULT_SESSION_SOURCE,
        "-t",
        toolsets,
        "--max-turns",
        str(max_turns),
    ]
    if provider:
        hermes_command.extend(["--provider", provider])
    if model:
        hermes_command.extend(["-m", model])
    commands = [
        ["tmux", "new-session", "-d", "-s", plan.session_name, "-c", str(plan.metadata["target_project_root"]), subprocess.list2cmdline(hermes_command)],
        ["tmux", "send-keys", "-t", plan.session_name, _bootstrap_message(plan), "Enter"],
    ]
    if attach:
        commands.append(["tmux", "attach", "-t", plan.session_name])
    return commands


def launch_runtime_session(
    plan: RuntimeSessionPlan,
    *,
    hermes_bin: str = "hermes",
    toolsets: str = DEFAULT_TOOLSETS,
    max_turns: int = DEFAULT_MAX_TURNS,
    provider: str | None = None,
    model: str | None = None,
    query: bool = False,
    attach: bool = True,
    dry_run: bool = False,
    quiet: bool = False,
) -> int:
    write_runtime_session_plan(plan)
    print(f"Forge runtime session plan written: {_display_path(plan.metadata_path, ROOT)}")
    print(f"Forge runtime launch prompt written: {_display_path(plan.launch_prompt_path, ROOT)}")
    if query:
        command = hermes_query_command(
            plan,
            hermes_bin=hermes_bin,
            toolsets=toolsets,
            max_turns=max_turns,
            provider=provider,
            model=model,
            quiet=quiet,
        )
        print_shell_command(command)
        return 0 if dry_run else _run_command_for_plan(command, plan)

    if shutil.which("tmux") is None and not dry_run:
        print("tmux is required for interactive Hermes launch. Use --query for one-shot mode.", file=sys.stderr)
        return 1

    session_check = ["tmux", "has-session", "-t", plan.session_name]
    print_shell_command(session_check)
    session_exists = False if dry_run else tmux_session_exists(plan.session_name)
    if session_exists:
        print(f"tmux session already exists: {plan.session_name}")
        if attach:
            command = ["tmux", "attach", "-t", plan.session_name]
            print_shell_command(command)
            return _run_command_for_plan(command, plan)
        print(f"Attach with: tmux attach -t {plan.session_name}")
        return 0

    commands = tmux_launch_commands(
        plan,
        hermes_bin=hermes_bin,
        toolsets=toolsets,
        max_turns=max_turns,
        provider=provider,
        model=model,
        attach=attach,
    )
    new_session_command = commands[0]
    print_shell_command(new_session_command)
    if not dry_run:
        return_code = _run_command_for_plan(new_session_command, plan)
        if return_code != 0:
            return return_code
        if not wait_for_tmux_session(plan.session_name):
            print(
                "Hermes tmux session was not ready before Forge could send the bootstrap message. "
                "Run the printed hermes chat command from the target project root to inspect the startup error: "
                f"{new_session_command[-1]}",
                file=sys.stderr,
            )
            return 1

    for command in commands[1:]:
        print_shell_command(command)
        if not dry_run:
            return_code = _run_command_for_plan(command, plan)
            if return_code != 0:
                return return_code
    if not attach:
        print(f"Attach with: tmux attach -t {plan.session_name}")
    return 0


def load_runtime_session_metadata(session_dir: Path) -> dict[str, Any]:
    metadata_path = session_dir / "runtime-session.json"
    return json.loads(metadata_path.read_text(encoding="utf-8"))


def format_runtime_session_status(session_dir: Path) -> str:
    metadata_path = session_dir / "runtime-session.json"
    if not metadata_path.is_file():
        return f"No runtime session metadata found at {metadata_path}"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    target_root = Path(str(metadata.get("target_project_root", ROOT))).resolve()
    lines = [
        f"Runtime session: {metadata.get('session_name')}",
        f"state: {metadata.get('state')}",
        f"runtime: {metadata.get('runtime')}",
        f"lifeform: {metadata.get('lifeform_id')}",
        f"workspace: {metadata.get('workspace_id')}",
        f"control_plane: {metadata.get('control_plane_root')}",
        f"target_project: {metadata.get('target_project_root')}",
        f"metadata: {_display_path(metadata_path, target_root)}",
        f"launch_prompt: {metadata.get('launch_prompt_ref')}",
        f"project_workflow_skill: {metadata.get('project_workflow_skill_ref')}",
        f"attach: {(metadata.get('commands') or {}).get('attach')}",
    ]
    return "\n".join(lines)


def attach_runtime_session(session_dir: Path, *, dry_run: bool = False) -> int:
    metadata = load_runtime_session_metadata(session_dir)
    command = ["tmux", "attach", "-t", str(metadata["session_name"])]
    print_shell_command(command)
    return 0 if dry_run else _run_command(command)


def stop_runtime_session(session_dir: Path, *, dry_run: bool = False) -> int:
    metadata = load_runtime_session_metadata(session_dir)
    command = ["tmux", "kill-session", "-t", str(metadata["session_name"])]
    print_shell_command(command)
    return 0 if dry_run else _run_command(command)
