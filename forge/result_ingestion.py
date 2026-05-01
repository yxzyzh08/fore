from __future__ import annotations

import datetime as dt
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import jsonschema

from .validation import ROOT, ValidationError, ValidationResult, load_json, load_yaml


@dataclass(frozen=True)
class RuntimeResultValidationResult(ValidationResult):
    def format(self) -> str:
        if self.ok:
            return "Runtime result validation passed."
        lines = ["Runtime result validation failed:"]
        lines.extend(f"- {error.format()}" for error in self.errors)
        return "\n".join(lines)


def _display_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def _resolve_ref(ref: str, root: Path) -> Path:
    return (root / ref).resolve()


def _repo_local_ref_error(ref: str, field: str, *, record_path: str, root: Path) -> ValidationError | None:
    resolved = _resolve_ref(ref, root)
    try:
        resolved.relative_to(root.resolve())
    except ValueError:
        return ValidationError(record_path, field, f"referenced path {ref!r} must resolve under repository root")
    return None


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return "sha256:" + digest.hexdigest()


def _validate_iso_datetime(value: str) -> bool:
    try:
        dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return True


def _jsonschema_errors(instance: Any, schema: Any, path: str) -> list[ValidationError]:
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    errors: list[ValidationError] = []
    for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
        field = ".".join(str(part) for part in error.path) or "$"
        errors.append(ValidationError(path, field, error.message))
    if isinstance(instance, dict) and isinstance(instance.get("created_at"), str) and not _validate_iso_datetime(instance["created_at"]):
        errors.append(ValidationError(path, "created_at", "must be ISO 8601 date-time"))
    return errors


def _load_json_or_error(path: Path, root: Path, field: str) -> tuple[Any | None, list[ValidationError]]:
    if not path.is_file():
        return None, [ValidationError(_display_path(path, root), field, "referenced file does not exist")]
    try:
        return load_json(path), []
    except json.JSONDecodeError as error:
        return None, [ValidationError(_display_path(path, root), field, error.msg)]


def _load_yaml_or_error(path: Path, root: Path, field: str) -> tuple[Any | None, list[ValidationError]]:
    if not path.is_file():
        return None, [ValidationError(_display_path(path, root), field, "referenced file does not exist")]
    try:
        return load_yaml(path), []
    except Exception as error:  # PyYAML raises several parser/scanner subclasses.
        return None, [ValidationError(_display_path(path, root), field, str(error))]


def _reference_exists_errors(
    refs: list[tuple[str, str, bool]],
    *,
    record_path: str,
    root: Path,
) -> list[ValidationError]:
    errors: list[ValidationError] = []
    for ref, field, intentionally_external in refs:
        if intentionally_external:
            continue
        repo_error = _repo_local_ref_error(ref, field, record_path=record_path, root=root)
        if repo_error:
            errors.append(repo_error)
            continue
        if not _resolve_ref(ref, root).is_file():
            errors.append(ValidationError(record_path, field, f"referenced path {ref!r} does not exist"))
    return errors


def _validate_canonical_refs(record: dict[str, Any], *, record_path: str, root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    lifeform_id = record["lifeform"]["id"]
    workspace_id = record["workspace"]["id"]
    lifeform_path = root / "lifeforms" / lifeform_id / "lifeform.yaml"
    workspace_path = root / "workspaces/software" / workspace_id / "workspace.yaml"

    if not lifeform_path.is_file():
        errors.append(ValidationError(record_path, "lifeform.id", f"lifeform {lifeform_id!r} does not exist"))
    else:
        lifeform = load_yaml(lifeform_path)
        if lifeform.get("id") != lifeform_id:
            errors.append(ValidationError(record_path, "lifeform.id", "does not match canonical lifeform id"))
        if record["lifeform"].get("version") and lifeform.get("version") != record["lifeform"].get("version"):
            errors.append(ValidationError(record_path, "lifeform.version", "does not match canonical lifeform version"))

    if not workspace_path.is_file():
        errors.append(ValidationError(record_path, "workspace.id", f"workspace {workspace_id!r} does not exist"))
    else:
        workspace = load_yaml(workspace_path)
        if workspace.get("id") != workspace_id:
            errors.append(ValidationError(record_path, "workspace.id", "does not match canonical workspace id"))
        if workspace.get("lifeform_id") != lifeform_id:
            errors.append(ValidationError(record_path, "workspace.lifeform_id", "does not match record lifeform id"))
        if record["workspace"].get("root") and workspace.get("root") != record["workspace"].get("root"):
            errors.append(ValidationError(record_path, "workspace.root", "does not match canonical workspace root"))

    return errors


def _validate_projection_provenance(record: dict[str, Any], *, record_path: str, root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    projection = record["projection"]
    manifest_ref = projection["manifest_ref"]
    repo_error = _repo_local_ref_error(manifest_ref, "projection.manifest_ref", record_path=record_path, root=root)
    if repo_error:
        return [repo_error]
    manifest_path = _resolve_ref(manifest_ref, root)
    manifest, manifest_errors = _load_json_or_error(manifest_path, root, "projection.manifest_ref")
    if manifest_errors:
        return manifest_errors

    runtime_target = record["runtime"]["target"]
    if manifest.get("runtime", {}).get("target") != runtime_target:
        errors.append(ValidationError(record_path, "projection.manifest_ref", "manifest runtime target does not match record runtime target"))
    if manifest.get("lifeform", {}).get("id") != record["lifeform"]["id"]:
        errors.append(ValidationError(record_path, "projection.manifest_ref", "manifest lifeform id does not match record lifeform id"))
    if manifest.get("workspace", {}).get("id") != record["workspace"]["id"]:
        errors.append(ValidationError(record_path, "projection.manifest_ref", "manifest workspace id does not match record workspace id"))
    if manifest.get("projection_id") != projection.get("projection_id"):
        errors.append(ValidationError(record_path, "projection.projection_id", "does not match projection manifest"))

    manifest_sources = {source.get("path"): source.get("checksum") for source in manifest.get("sources") or []}
    record_sources = projection.get("source_provenance") or []
    record_source_paths = {source.get("path") for source in record_sources}
    if set(manifest_sources) != record_source_paths:
        errors.append(ValidationError(record_path, "projection.source_provenance", "must match manifest sources exactly"))

    for index, source in enumerate(record_sources):
        source_path = source.get("path")
        checksum = source.get("checksum")
        field_prefix = f"projection.source_provenance.{index}"
        if source_path not in manifest_sources:
            errors.append(ValidationError(record_path, f"{field_prefix}.path", "is not present in projection manifest sources"))
            continue
        if manifest_sources[source_path] != checksum:
            errors.append(ValidationError(record_path, f"{field_prefix}.checksum", "does not match projection manifest checksum"))
            continue
        repo_error = _repo_local_ref_error(source_path, f"{field_prefix}.path", record_path=record_path, root=root)
        if repo_error:
            errors.append(repo_error)
            continue
        absolute_source = _resolve_ref(source_path, root)
        if not absolute_source.is_file():
            errors.append(ValidationError(record_path, f"{field_prefix}.path", "canonical source file does not exist"))
            continue
        if _sha256_file(absolute_source) != checksum:
            errors.append(ValidationError(record_path, f"{field_prefix}.checksum", "canonical source file drifted from recorded checksum"))

    return errors


def _proposal_refs(record: dict[str, Any]) -> list[tuple[str, str]]:
    refs: list[tuple[str, str]] = []
    for index, follow_up in enumerate(record.get("proposed_follow_up") or []):
        proposal_ref = follow_up.get("proposal_ref")
        if proposal_ref:
            refs.append((proposal_ref, f"proposed_follow_up.{index}.proposal_ref"))
    return refs


def _validate_proposal_and_disposition(record: dict[str, Any], *, record_path: str, root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    record_id = record["id"]

    if not record["governance"].get("approval_required_for_long_term_assets"):
        errors.append(ValidationError(record_path, "governance.approval_required_for_long_term_assets", "must be true"))
    if record["governance"].get("canonical_changes_applied"):
        errors.append(ValidationError(record_path, "governance.canonical_changes_applied", "must be false for 0.2 validation-only ingestion"))

    proposal_refs = _proposal_refs(record)
    for proposal_ref, proposal_field in proposal_refs:
        proposal_path = _resolve_ref(proposal_ref, root)
        proposal, load_errors = _load_yaml_or_error(proposal_path, root, proposal_field)
        errors.extend(load_errors)
        if load_errors or not isinstance(proposal, dict):
            continue
        if proposal.get("source_run_record_id") != record_id:
            errors.append(ValidationError(_display_path(proposal_path, root), "proposal.source_run_record_id", "must match RunRecord id"))
        if proposal.get("requires_human_approval") is not True:
            errors.append(ValidationError(_display_path(proposal_path, root), "proposal.requires_human_approval", "must be true"))
        if not proposal.get("proposed_evolution_refs"):
            errors.append(ValidationError(_display_path(proposal_path, root), "proposal.proposed_evolution_refs", "must list proposed long-term asset refs"))
        if proposal.get("proposal_type") == "MemoryEvolutionProposal":
            if proposal.get("memory_scope") not in {"workspace_session", "workspace", "lifeform", "cross_workspace"}:
                errors.append(ValidationError(_display_path(proposal_path, root), "proposal.memory_scope", "must declare workspace_session, workspace, lifeform or cross_workspace"))
            if proposal.get("promotion_gate") != "proposal_disposition":
                errors.append(ValidationError(_display_path(proposal_path, root), "proposal.promotion_gate", "must be proposal_disposition"))
        target_asset_ref = proposal.get("target_asset_ref")
        if target_asset_ref:
            field_path = _display_path(proposal_path, root)
            repo_error = _repo_local_ref_error(str(target_asset_ref), "proposal.target_asset_ref", record_path=field_path, root=root)
            if repo_error:
                errors.append(repo_error)
            elif not _resolve_ref(str(target_asset_ref), root).is_file():
                errors.append(ValidationError(field_path, "proposal.target_asset_ref", "target asset ref does not exist"))
        for index, evolution_ref in enumerate(proposal.get("proposed_evolution_refs") or []):
            field_path = _display_path(proposal_path, root)
            field = f"proposal.proposed_evolution_refs.{index}"
            repo_error = _repo_local_ref_error(str(evolution_ref), field, record_path=field_path, root=root)
            if repo_error:
                errors.append(repo_error)
            elif not _resolve_ref(str(evolution_ref), root).is_file():
                errors.append(ValidationError(field_path, field, "proposed evolution ref does not exist"))

    disposition_ref = record["governance"].get("disposition_ref")
    if disposition_ref:
        disposition_path = _resolve_ref(disposition_ref, root)
        disposition, load_errors = _load_yaml_or_error(disposition_path, root, "governance.disposition_ref")
        errors.extend(load_errors)
        if not load_errors and isinstance(disposition, dict):
            if disposition.get("related_run_record_id") != record_id:
                errors.append(ValidationError(_display_path(disposition_path, root), "disposition.related_run_record_id", "must match RunRecord id"))
            if disposition.get("canonical_changes_applied"):
                errors.append(ValidationError(_display_path(disposition_path, root), "disposition.canonical_changes_applied", "must be false unless a separate approved canonical change is recorded"))
            if proposal_refs and disposition.get("proposal_ref"):
                expected_refs = {_resolve_ref(ref, root).resolve() for ref, _field in proposal_refs}
                actual = _resolve_ref(str(disposition.get("proposal_ref")), root).resolve()
                if actual not in expected_refs:
                    errors.append(ValidationError(_display_path(disposition_path, root), "disposition.proposal_ref", "must reference a proposal linked by the RunRecord"))
    else:
        errors.append(ValidationError(record_path, "governance.disposition_ref", "is required for approval-gated follow-up"))

    return errors


def _semantic_errors(record: dict[str, Any], *, record_path: str, root: Path) -> list[ValidationError]:
    errors: list[ValidationError] = []
    errors.extend(_validate_canonical_refs(record, record_path=record_path, root=root))
    errors.extend(_validate_projection_provenance(record, record_path=record_path, root=root))

    refs: list[tuple[str, str, bool]] = []
    for index, artifact in enumerate(record["result"].get("artifacts") or []):
        refs.append((artifact["ref"], f"result.artifacts.{index}.ref", bool(artifact.get("intentionally_external"))))
    for proposal_ref, field in _proposal_refs(record):
        refs.append((proposal_ref, field, False))
    disposition_ref = record["governance"].get("disposition_ref")
    if disposition_ref:
        refs.append((disposition_ref, "governance.disposition_ref", False))
    errors.extend(_reference_exists_errors(refs, record_path=record_path, root=root))
    errors.extend(_validate_proposal_and_disposition(record, record_path=record_path, root=root))
    return errors


def validate_runtime_result(path: Path, *, root: Path = ROOT) -> RuntimeResultValidationResult:
    root = root.resolve()
    requested_path = Path(path)
    record_file = requested_path if requested_path.is_absolute() else root / requested_path
    record_path = _display_path(record_file, root)
    if not record_file.is_file():
        return RuntimeResultValidationResult((ValidationError(record_path, "file", "missing runtime result record"),))

    try:
        record = load_json(record_file)
    except json.JSONDecodeError as error:
        return RuntimeResultValidationResult((ValidationError(record_path, "json", error.msg),))

    schema_path = root / "schemas/run-record.schema.json"
    schema, schema_load_errors = _load_json_or_error(schema_path, root, "schema")
    if schema_load_errors:
        return RuntimeResultValidationResult(tuple(schema_load_errors))

    errors = _jsonschema_errors(record, schema, record_path)
    if errors:
        return RuntimeResultValidationResult(tuple(errors))

    errors.extend(_semantic_errors(record, record_path=record_path, root=root))
    return RuntimeResultValidationResult(tuple(errors))
