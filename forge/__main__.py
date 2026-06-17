from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .projection import compile_hermes_projection, validate_hermes_projection
from .result_ingestion import validate_runtime_result
from .runtime_instance import validate_runtime_instance_handoff
from .runtime_session import (
    DEFAULT_MAX_TURNS,
    DEFAULT_TOOLSETS,
    ROOT,
    attach_runtime_session,
    build_runtime_session_plan,
    default_runtime_session_dir,
    format_runtime_session_status,
    launch_runtime_session,
    stop_runtime_session,
    validate_runtime_session_inputs,
)
from .validation import validate_canonical_assets


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="forge")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="Validate canonical Forge assets")
    validate_parser.add_argument("lifeform_id")
    validate_parser.add_argument("--workspace", required=True, dest="workspace_id")

    compile_parser = subparsers.add_parser("compile", help="Compile canonical assets into runtime projections")
    compile_parser.add_argument("runtime", choices=("hermes",))
    compile_parser.add_argument("lifeform_id")
    compile_parser.add_argument("--workspace", required=True, dest="workspace_id")
    compile_parser.add_argument("--output", type=Path, help="Projection output directory")
    compile_parser.add_argument("--force", action="store_true", help="Overwrite an existing projection after drift review")

    projection_parser = subparsers.add_parser("validate-projection", help="Validate generated runtime projections")
    projection_parser.add_argument("runtime", choices=("hermes",))
    projection_parser.add_argument("output_dir", type=Path)

    result_parser = subparsers.add_parser("validate-result", help="Validate a governed runtime result record")
    result_parser.add_argument("path", type=Path)

    runtime_instance_parser = subparsers.add_parser("validate-runtime-instance", help="Validate a Runtime Instance handoff")
    runtime_instance_parser.add_argument("runtime", choices=("hermes",))
    runtime_instance_parser.add_argument("path", type=Path)

    run_parser = subparsers.add_parser("run", help="Start or plan a local Runtime Session")
    run_parser.add_argument("lifeform_id")
    run_parser.add_argument("--workspace", dest="workspace_id")
    run_parser.add_argument("--here", action="store_true", help="Use the current directory as the target project root")
    run_parser.add_argument("--project-root", type=Path, help="Target project root for this Runtime Session")
    run_parser.add_argument("--runtime", choices=("hermes",), default="hermes")
    run_parser.add_argument("--session-dir", type=Path, help="Runtime session metadata directory")
    run_parser.add_argument("--session-name", help="tmux session name override")
    run_parser.add_argument("--query", help="Run Hermes once with this user task instead of starting an interactive tmux session")
    run_parser.add_argument("--dry-run", action="store_true", help="Print launch commands without executing Hermes/tmux")
    run_parser.add_argument("--skip-validation", action="store_true", help="Skip canonical/projection/handoff validation before launch")
    run_parser.add_argument("--hermes-bin", default="hermes", help="Hermes executable path. Default: hermes")
    run_parser.add_argument("--toolsets", default=DEFAULT_TOOLSETS, help=f"Hermes toolsets. Default: {DEFAULT_TOOLSETS}")
    run_parser.add_argument("--max-turns", type=int, default=DEFAULT_MAX_TURNS, help=f"Hermes max tool-calling turns. Default: {DEFAULT_MAX_TURNS}")
    run_parser.add_argument("--provider", help="Optional Hermes provider override")
    run_parser.add_argument("--model", help="Optional Hermes model override")
    run_parser.add_argument("--attach", dest="attach", action="store_true", default=True, help="Attach to tmux after launch. Default: true")
    run_parser.add_argument("--no-attach", dest="attach", action="store_false", help="Start tmux session without attaching")
    run_parser.add_argument("--quiet", action="store_true", help="Pass --quiet in one-shot query mode")

    status_parser = subparsers.add_parser("status", help="Show local Runtime Session metadata")
    status_parser.add_argument("--session-dir", type=Path, help="Runtime session metadata directory")

    attach_parser = subparsers.add_parser("attach", help="Attach to a local Runtime Session tmux session")
    attach_parser.add_argument("--session-dir", type=Path, help="Runtime session metadata directory")
    attach_parser.add_argument("--dry-run", action="store_true")

    stop_parser = subparsers.add_parser("stop", help="Stop a local Runtime Session tmux session")
    stop_parser.add_argument("--session-dir", type=Path, help="Runtime session metadata directory")
    stop_parser.add_argument("--dry-run", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "validate":
        result = validate_canonical_assets(args.lifeform_id, args.workspace_id)
        stream = sys.stdout if result.ok else sys.stderr
        print(result.format(), file=stream)
        return 0 if result.ok else 1
    if args.command == "compile":
        result = compile_hermes_projection(args.lifeform_id, args.workspace_id, output_dir=args.output, force=args.force)
        stream = sys.stdout if result.ok else sys.stderr
        print(result.format(), file=stream)
        return 0 if result.ok else 1
    if args.command == "validate-projection":
        result = validate_hermes_projection(args.output_dir)
        stream = sys.stdout if result.ok else sys.stderr
        print(result.format(), file=stream)
        return 0 if result.ok else 1
    if args.command == "validate-result":
        result = validate_runtime_result(args.path)
        stream = sys.stdout if result.ok else sys.stderr
        print(result.format(), file=stream)
        return 0 if result.ok else 1
    if args.command == "validate-runtime-instance":
        result = validate_runtime_instance_handoff(args.runtime, args.path)
        stream = sys.stdout if result.ok else sys.stderr
        print(result.format(), file=stream)
        return 0 if result.ok else 1
    if args.command == "run":
        if args.here and args.workspace_id:
            print("--here cannot be combined with --workspace", file=sys.stderr)
            return 2
        if args.here and args.project_root:
            print("--here cannot be combined with --project-root", file=sys.stderr)
            return 2
        target_project_root = Path.cwd().resolve() if args.here else (args.project_root.resolve() if args.project_root else ROOT)
        workspace_id = args.workspace_id or (target_project_root.name if target_project_root != ROOT else "forge")
        if not args.skip_validation and target_project_root == ROOT:
            for result in validate_runtime_session_inputs(args.lifeform_id, workspace_id, args.runtime):
                stream = sys.stdout if result.ok else sys.stderr
                print(result.format(), file=stream)
                if not result.ok:
                    return 1
        elif not args.skip_validation:
            for result in validate_runtime_session_inputs(args.lifeform_id, "forge", args.runtime):
                stream = sys.stdout if result.ok else sys.stderr
                print(result.format(), file=stream)
                if not result.ok:
                    return 1
        plan = build_runtime_session_plan(
            args.lifeform_id,
            workspace_id,
            runtime=args.runtime,
            session_dir=args.session_dir,
            session_name=args.session_name,
            user_query=args.query,
            toolsets=args.toolsets,
            target_project_root=target_project_root,
        )
        return launch_runtime_session(
            plan,
            hermes_bin=args.hermes_bin,
            toolsets=args.toolsets,
            max_turns=args.max_turns,
            provider=args.provider,
            model=args.model,
            query=args.query is not None,
            attach=args.attach,
            dry_run=args.dry_run,
            quiet=args.quiet,
        )
    if args.command == "status":
        session_dir = args.session_dir or default_runtime_session_dir(ROOT, "hermes", "software-rd", "forge")
        print(format_runtime_session_status(session_dir))
        return 0
    if args.command == "attach":
        session_dir = args.session_dir or default_runtime_session_dir(ROOT, "hermes", "software-rd", "forge")
        return attach_runtime_session(session_dir, dry_run=args.dry_run)
    if args.command == "stop":
        session_dir = args.session_dir or default_runtime_session_dir(ROOT, "hermes", "software-rd", "forge")
        return stop_runtime_session(session_dir, dry_run=args.dry_run)
    raise AssertionError(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
