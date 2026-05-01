from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .projection import compile_hermes_projection, validate_hermes_projection
from .result_ingestion import validate_runtime_result
from .runtime_instance import validate_runtime_instance_handoff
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
    raise AssertionError(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
