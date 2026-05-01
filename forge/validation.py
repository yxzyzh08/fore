from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class ValidationError:
    path: str
    field: str
    reason: str

    def format(self) -> str:
        return f"{self.path}: {self.field}: {self.reason}"


@dataclass(frozen=True)
class ValidationResult:
    errors: tuple[ValidationError, ...]

    @property
    def ok(self) -> bool:
        return not self.errors

    def format(self) -> str:
        if self.ok:
            return "Canonical asset validation passed."
        lines = ["Canonical asset validation failed:"]
        lines.extend(f"- {error.format()}" for error in self.errors)
        return "\n".join(lines)


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _jsonschema_errors(instance: Any, schema: Any, path: str) -> list[ValidationError]:
    validator = jsonschema.Draft202012Validator(schema)
    errors: list[ValidationError] = []
    for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
        field = ".".join(str(part) for part in error.path) or "$"
        errors.append(ValidationError(path, field, error.message))
    return errors


def _missing_asset_errors(root: Path, paths: list[Path]) -> list[ValidationError]:
    errors: list[ValidationError] = []
    for path in paths:
        if not (root / path).is_file():
            errors.append(ValidationError(str(path), "file", "missing canonical asset"))
    return errors


def _normalize_relative_path(path: Path) -> str:
    return os.path.normpath(path.as_posix())


def validate_workflow_semantics(workflow: dict[str, Any], path: str) -> list[ValidationError]:
    errors: list[ValidationError] = []
    mode = workflow.get("mode")
    nodes = workflow.get("nodes") or {}
    actors = workflow.get("actors") or {}
    end_nodes = workflow.get("end_nodes") or []
    node_ids = set(nodes)
    terminal_ids = set(end_nodes)
    valid_targets = node_ids | terminal_ids

    start_node = workflow.get("start_node")
    if start_node not in node_ids:
        errors.append(
            ValidationError(
                path,
                "workflow.start_node",
                f"references {start_node!r}, but it is not defined in workflow.nodes",
            )
        )

    if mode == "task_workflow" and not end_nodes:
        errors.append(ValidationError(path, "workflow.end_nodes", "must define at least one end node"))

    duplicate_end_nodes = sorted(node_ids & terminal_ids)
    if duplicate_end_nodes:
        errors.append(
            ValidationError(
                path,
                "workflow.end_nodes",
                f"{duplicate_end_nodes!r} must not also be defined in workflow.nodes",
            )
        )

    for end_node in end_nodes:
        if not isinstance(end_node, str):
            errors.append(ValidationError(path, "workflow.end_nodes", "each end node must be a string"))

    if mode == "service_workflow":
        standby_node = workflow.get("standby_node")
        if standby_node not in node_ids:
            errors.append(
                ValidationError(
                    path,
                    "workflow.standby_node",
                    f"references {standby_node!r}, but it is not defined in workflow.nodes",
                )
            )

        triggers = workflow.get("triggers") or {}
        for trigger_id, trigger in triggers.items():
            route_target = trigger.get("routes_to") if isinstance(trigger, dict) else None
            if route_target and route_target not in node_ids:
                errors.append(
                    ValidationError(
                        path,
                        f"workflow.triggers.{trigger_id}.routes_to",
                        f"references {route_target!r}, but it is not defined in workflow.nodes",
                    )
                )

    for node_id, node in nodes.items():
        actor = node.get("actor")
        if actor and actor not in actors:
            errors.append(
                ValidationError(
                    path,
                    f"workflow.nodes.{node_id}.actor",
                    f"references {actor!r}, but it is not defined in workflow.actors",
                )
            )

        next_target = node.get("next")
        if next_target and next_target not in valid_targets:
            errors.append(
                ValidationError(
                    path,
                    f"workflow.nodes.{node_id}.next",
                    f"references {next_target!r}, but it is not a node or end node",
                )
            )

        for rule_index, rule in enumerate(node.get("rules") or []):
            then_target = rule.get("then")
            if then_target and then_target not in valid_targets:
                errors.append(
                    ValidationError(
                        path,
                        f"workflow.nodes.{node_id}.rules.{rule_index}.then",
                        f"references {then_target!r}, but it is not a node or end node",
                    )
                )

    return errors


def validate_workspace_links(
    lifeform: dict[str, Any],
    workspace: dict[str, Any],
    context_pack: dict[str, Any],
    *,
    workspace_path: Path,
    context_pack_path: Path,
) -> list[ValidationError]:
    errors: list[ValidationError] = []
    lifeform_id = lifeform.get("id")
    workspace_id = workspace.get("id")
    workspace_lifeform_ids = workspace.get("lifeform_ids") if isinstance(workspace.get("lifeform_ids"), list) else []
    declared_lifeform_ids = [workspace.get("lifeform_id"), *workspace_lifeform_ids]

    if lifeform_id not in declared_lifeform_ids:
        errors.append(
            ValidationError(
                str(workspace_path),
                "workspace.lifeform_id",
                f"must include lifeform id {lifeform_id!r}",
            )
        )
    context_pack_refs = workspace.get("context_packs") if isinstance(workspace.get("context_packs"), dict) else {}
    context_pack_ref = context_pack_refs.get(lifeform_id, workspace.get("context_pack", ""))
    expected_context_pack_path = workspace_path.parent / str(context_pack_ref)
    if _normalize_relative_path(expected_context_pack_path) != _normalize_relative_path(context_pack_path):
        errors.append(
            ValidationError(
                str(workspace_path),
                "workspace.context_pack",
                f"must point to {context_pack_path.name!r}",
            )
        )


    if context_pack.get("lifeform_id") != lifeform_id:
        errors.append(
            ValidationError(
                str(context_pack_path),
                "context_pack.lifeform_id",
                f"must match lifeform id {lifeform_id!r}",
            )
        )

    if context_pack.get("workspace_id") != workspace_id:
        errors.append(
            ValidationError(
                str(context_pack_path),
                "context_pack.workspace_id",
                f"must match workspace id {workspace_id!r}",
            )
        )

    return errors


def validate_canonical_assets(
    lifeform_id: str,
    workspace_id: str,
    *,
    root: Path = ROOT,
) -> ValidationResult:
    lifeform_path = Path("lifeforms") / lifeform_id / "lifeform.yaml"
    workspace_path = Path("workspaces/software") / workspace_id / "workspace.yaml"
    # Validate the default context-pack path first; per-lifeform workspace attachments
    # can declare overrides through workspace.context_packs.<lifeform_id>.
    default_context_pack_path = workspace_path.parent / "context-pack.yaml"
    workspace_file = root / workspace_path
    if workspace_file.is_file():
        try:
            workspace_for_context = load_yaml(workspace_file) or {}
        except Exception:
            workspace_for_context = {}
        context_pack_ref = (workspace_for_context.get("context_packs") or {}).get(lifeform_id)
        context_pack_path = workspace_path.parent / str(context_pack_ref) if context_pack_ref else default_context_pack_path
    else:
        context_pack_path = default_context_pack_path

    missing_errors = _missing_asset_errors(root, [lifeform_path, workspace_path, context_pack_path])
    if missing_errors:
        return ValidationResult(tuple(missing_errors))

    lifeform = load_yaml(root / lifeform_path)
    workspace = load_yaml(root / workspace_path)
    context_pack = load_yaml(root / context_pack_path)

    errors: list[ValidationError] = []
    errors.extend(_jsonschema_errors(lifeform, load_json(root / "schemas/lifeform.schema.json"), str(lifeform_path)))
    errors.extend(
        _jsonschema_errors(
            lifeform.get("workflow_spec", {}),
            load_json(root / "schemas/workflow.schema.json"),
            str(lifeform_path),
        )
    )
    errors.extend(
        _jsonschema_errors(
            context_pack,
            load_json(root / "schemas/context-pack.schema.json"),
            str(context_pack_path),
        )
    )
    errors.extend(validate_workflow_semantics(lifeform.get("workflow_spec", {}), str(lifeform_path)))
    errors.extend(
        validate_workspace_links(
            lifeform,
            workspace,
            context_pack,
            workspace_path=workspace_path,
            context_pack_path=context_pack_path,
        )
    )
    return ValidationResult(tuple(errors))
