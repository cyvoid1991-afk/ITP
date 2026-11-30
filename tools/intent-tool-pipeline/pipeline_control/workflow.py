"""Workflow B intake and consumed input identities."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .io_utils import InputError, normalize_repository_reference, parse_structured_bytes, read_structured, require_mapping, resolve_within, sha256_bytes, sha256_file
from .result import Diagnostic


def _intake(project_root: Path, run_dir: Path, state: Any) -> tuple[dict | None, list[Diagnostic]]:
    """Read the canonical request and verify it against the registered identity."""
    if not isinstance(state, dict):
        return None, []
    active = state.get("active_artifacts")
    entry = active.get("build_request") if isinstance(active, dict) else None
    canonical = (run_dir / "00_intake/build_request.yaml").resolve()
    if entry is None and not canonical.exists():
        return None, []  # Standalone evidence commands can run without a request.
    try:
        entry = require_mapping(entry, "active build request")
        raw = entry.get("path")
        if not isinstance(raw, str) or not canonical.is_relative_to(run_dir.resolve()):
            raise InputError("active request must identify the canonical intake inside the run")
        reference = normalize_repository_reference(raw)
        candidates = {(project_root / reference).resolve(), (run_dir / reference).resolve()}
        payload = canonical.read_bytes()
        if canonical not in candidates or sha256_bytes(payload) != entry.get("content_sha256"):
            raise InputError("active request path or SHA-256 differs from the canonical intake")
        request = require_mapping(parse_structured_bytes(payload, canonical), "canonical build request")
    except (InputError, OSError) as exc:
        return None, [Diagnostic("INTAKE_IDENTITY", "active_artifacts.build_request", str(exc))]
    handoff = request.get("handoff")
    if not isinstance(handoff, dict) or handoff.get("next_stage") != "contract":
        return None, [Diagnostic("INTAKE_ROUTE", "$.handoff.next_stage", "must equal 'contract'")]
    return request, []


def intake_identity_diagnostics(project_root: Path, run_dir: Path, state: Any) -> list[Diagnostic]:
    return _intake(project_root, run_dir, state)[1]


def validate_run_state_context(project_root: Path, run_dir: Path, state: Any) -> list[Diagnostic]:
    """Validate the current state shape and authenticate its retained inputs."""
    from .validation import is_agent_artifact_run, validate_run_state_data

    diagnostics = intake_identity_diagnostics(project_root, run_dir, state) + validate_run_state_data(state)
    if not diagnostics and is_agent_artifact_run(state):
        from .rounds import validate_round_context
        from .continuation import validate_continuation_history
        from .procedures import active_procedure_diagnostics

        diagnostics = (
            validate_round_context(project_root, run_dir, state)
            or validate_continuation_history(project_root, run_dir, state)
            or active_procedure_diagnostics(project_root, run_dir, state)
        )
    return diagnostics


def validate_contract_sources(
    project_root: Path, run_dir: Path, state: dict[str, Any], contract: Any = None
) -> list[Diagnostic]:
    """Check consumed versions and hashes when a contract is adopted or used."""
    request, diagnostics = _intake(project_root, run_dir, state)
    if request is None:
        return diagnostics
    contexts = request.get("source_context")
    for source in contexts if isinstance(contexts, list) else ():
        if not isinstance(source, dict) or "content_sha256" not in source:
            continue
        from .validation import SHA256_PATTERN

        try:
            digest = source["content_sha256"]
            if not isinstance(digest, str) or SHA256_PATTERN.fullmatch(digest) is None:
                raise InputError("snapshot must declare a lowercase SHA-256")
            path = resolve_within(project_root, source.get("path"), must_exist=True)
            if not path.is_file() or sha256_file(path) != digest:
                raise InputError("referenced intent/delegation snapshot differs from its declared identity")
        except (InputError, OSError, TypeError) as exc:
            diagnostics.append(Diagnostic("HANDOFF_SOURCE_IDENTITY", str(source.get("source_id", "source_context")), str(exc)))
    if contract is None:
        try:
            contract = read_structured(run_dir / "20_contract/product_contract.yaml")
        except InputError as exc:
            return diagnostics + [Diagnostic("CONTRACT_SOURCE_IDENTITY", "product_contract", str(exc))]
    sources = contract.get("source_artifacts") if isinstance(contract, dict) else None
    if not isinstance(sources, list):
        return diagnostics + [Diagnostic("CONTRACT_SOURCE_IDENTITY", "source_artifacts", "must list the current consumed input identities")]
    entry = state["active_artifacts"]["build_request"]
    matches = [source for source in sources if isinstance(source, dict) and source.get("artifact_id") == "build-request"]
    if len(matches) != 1:
        diagnostics.append(Diagnostic("CONTRACT_SOURCE_IDENTITY", "source_artifacts.build-request", "must identify the active input exactly once"))
    else:
        source = matches[0]
        version = source.get("version")
        if type(version) is not int or version < 1 or version != entry.get("version") or source.get("content_sha256") != entry["content_sha256"]:
            diagnostics.append(Diagnostic("CONTRACT_SOURCE_IDENTITY", "source_artifacts.build-request", "consumed version/SHA-256 must match the active input"))
    return diagnostics
