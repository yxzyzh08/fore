from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import jsonschema

from .validation import ROOT, ValidationError, ValidationResult, load_yaml


@dataclass(frozen=True)
class RuntimeInstanceValidationResult(ValidationResult):
    def format(self) -> str:
        if self.ok:
            return "Runtime instance handoff validation passed."
        lines = ["Runtime instance handoff validation failed:"]
        lines.extend(f"- {error.format()}" for error in self.errors)
        return "\n".join(lines)


def _display_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def _resolve_ref(ref: str, root: Path) -> Path:
    return (root / ref).resolve()


def _repo_local_error(ref: str, field: str, *, handoff_path: str, root: Path) -> ValidationError | None:
    resolved = _resolve_ref(ref, root)
    try:
        resolved.relative_to(root.resolve())
    except ValueError:
        return ValidationError(handoff_path, field, f"referenced path {ref!r} must resolve under repository root")
    return None


def _load_yaml_or_error(path: Path, root: Path, field: str) -> tuple[Any | None, list[ValidationError]]:
    if not path.is_file():
        return None, [ValidationError(_display_path(path, root), field, "referenced file does not exist")]
    try:
        return load_yaml(path), []
    except Exception as error:
        return None, [ValidationError(_display_path(path, root), field, str(error))]


def _load_json_or_error(path: Path, root: Path, field: str) -> tuple[Any | None, list[ValidationError]]:
    if not path.is_file():
        return None, [ValidationError(_display_path(path, root), field, "referenced file does not exist")]
    try:
        return json.loads(path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as error:
        return None, [ValidationError(_display_path(path, root), field, error.msg)]


def _schema_errors(handoff: dict[str, Any], path: str) -> list[ValidationError]:
    schema = {
        "type": "object",
        "required": [
            "id",
            "runtime",
            "lifeform",
            "workspace",
            "projection",
            "profile",
            "memory",
            "toolsets",
            "approval_boundaries",
            "resume_rules",
            "result_ingestion",
            "governance",
        ],
        "properties": {
            "runtime": {"type": "object", "required": ["target", "instance_id", "session_surface"]},
            "lifeform": {"type": "object", "required": ["id", "version"]},
            "workspace": {"type": "object", "required": ["id", "root"]},
            "projection": {"type": "object", "required": ["path", "manifest_ref", "projection_id"]},
            "profile": {"type": "object", "required": ["profile_ref", "system_prompt_ref", "runtime_notes_ref"]},
            "memory": {"type": "object", "required": ["memory_seed_ref", "scope"]},
            "governance": {
                "type": "object",
                "required": ["canonical_source", "generated_files_are_projection", "canonical_changes_require_approval"],
            },
        },
        "additionalProperties": True,
    }
    validator = jsonschema.Draft202012Validator(schema)
    return [
        ValidationError(path, ".".join(str(part) for part in error.path) or "$", error.message)
        for error in sorted(validator.iter_errors(handoff), key=lambda item: list(item.path))
    ]


def _ref_errors(handoff: dict[str, Any], *, handoff_path: str, root: Path) -> list[ValidationError]:
    refs = [
        (handoff["projection"]["manifest_ref"], "projection.manifest_ref"),
        (handoff["profile"]["profile_ref"], "profile.profile_ref"),
        (handoff["profile"]["system_prompt_ref"], "profile.system_prompt_ref"),
        (handoff["profile"]["runtime_notes_ref"], "profile.runtime_notes_ref"),
        (handoff["memory"]["memory_seed_ref"], "memory.memory_seed_ref"),
        (handoff.get("skills", {}).get("index_ref"), "skills.index_ref"),
    ]
    errors: list[ValidationError] = []
    for ref, field in refs:
        if not ref:
            continue
        repo_error = _repo_local_error(str(ref), field, handoff_path=handoff_path, root=root)
        if repo_error:
            errors.append(repo_error)
            continue
        if not _resolve_ref(str(ref), root).is_file():
            errors.append(ValidationError(handoff_path, field, f"referenced path {ref!r} does not exist"))
    return errors


def _semantic_errors(handoff: dict[str, Any], *, handoff_path: str, root: Path, runtime: str) -> list[ValidationError]:
    errors: list[ValidationError] = []
    if runtime != "hermes":
        errors.append(ValidationError(handoff_path, "runtime", "only 'hermes' is supported in 0.3"))
    if handoff["runtime"].get("target") != runtime:
        errors.append(ValidationError(handoff_path, "runtime.target", f"must be {runtime!r}"))
    if handoff["runtime"].get("session_surface") != "per_project_session":
        errors.append(ValidationError(handoff_path, "runtime.session_surface", "must be 'per_project_session' for software-rd 0.3 handoff"))
    governance = handoff.get("governance") or {}
    if governance.get("canonical_source") != "Forge canonical assets":
        errors.append(ValidationError(handoff_path, "governance.canonical_source", "must be Forge canonical assets"))
    if governance.get("generated_files_are_projection") is not True:
        errors.append(ValidationError(handoff_path, "governance.generated_files_are_projection", "must be true"))
    if governance.get("canonical_changes_require_approval") is not True:
        errors.append(ValidationError(handoff_path, "governance.canonical_changes_require_approval", "must be true"))

    manifest_path = _resolve_ref(str(handoff["projection"]["manifest_ref"]), root)
    manifest, manifest_errors = _load_json_or_error(manifest_path, root, "projection.manifest_ref")
    errors.extend(manifest_errors)
    if not manifest_errors and isinstance(manifest, dict):
        if manifest.get("runtime", {}).get("target") != runtime:
            errors.append(ValidationError(handoff_path, "projection.manifest_ref", "manifest runtime target does not match handoff runtime"))
        if manifest.get("lifeform", {}).get("id") != handoff["lifeform"].get("id"):
            errors.append(ValidationError(handoff_path, "lifeform.id", "does not match projection manifest"))
        if manifest.get("lifeform", {}).get("version") != handoff["lifeform"].get("version"):
            errors.append(ValidationError(handoff_path, "lifeform.version", "does not match projection manifest"))
        if manifest.get("workspace", {}).get("id") != handoff["workspace"].get("id"):
            errors.append(ValidationError(handoff_path, "workspace.id", "does not match projection manifest"))
        if manifest.get("projection_id") != handoff["projection"].get("projection_id"):
            errors.append(ValidationError(handoff_path, "projection.projection_id", "does not match projection manifest"))
    return errors


def validate_runtime_instance_handoff(runtime: str, path: Path, *, root: Path = ROOT) -> RuntimeInstanceValidationResult:
    root = root.resolve()
    handoff_file = path if path.is_absolute() else root / path
    handoff_path = _display_path(handoff_file, root)
    handoff, load_errors = _load_yaml_or_error(handoff_file, root, "file")
    if load_errors:
        return RuntimeInstanceValidationResult(tuple(load_errors))
    if not isinstance(handoff, dict):
        return RuntimeInstanceValidationResult((ValidationError(handoff_path, "$", "must be a mapping"),))

    errors = _schema_errors(handoff, handoff_path)
    if errors:
        return RuntimeInstanceValidationResult(tuple(errors))
    errors.extend(_ref_errors(handoff, handoff_path=handoff_path, root=root))
    if errors:
        return RuntimeInstanceValidationResult(tuple(errors))
    errors.extend(_semantic_errors(handoff, handoff_path=handoff_path, root=root, runtime=runtime))
    return RuntimeInstanceValidationResult(tuple(errors))
