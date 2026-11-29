"""Capture the product files and archive assigned to a governed executor."""

from __future__ import annotations

import json
import os
import stat
from pathlib import Path
from typing import Any

from .io_utils import (
    InputError,
    normalize_repository_reference,
    parse_structured_bytes,
    read_structured,
    require_mapping,
    sha256_bytes,
    sha256_file,
)
from .submissions import assert_plain_path


def _reference(raw: Any, label: str) -> str:
    if not isinstance(raw, str):
        raise InputError(f"{label} must be a repository-relative path")
    normalized = normalize_repository_reference(raw)
    if raw.replace("\\", "/") != normalized:
        raise InputError(f"{label} uses an alternate path spelling: {raw}")
    return normalized


def _run_file(root: Path, run: Path, raw: Any, label: str) -> Path:
    reference = _reference(raw, label)
    project_path = root / reference
    path = project_path if project_path.is_relative_to(run) else run / reference
    if path != project_path and os.path.lexists(project_path):
        raise InputError(f"{label} has an ambiguous run-relative reference: {raw}")
    assert_plain_path(root, path, require_file=True)
    return path


def _active_entry(state: dict[str, Any], key: str) -> Any:
    return require_mapping(state.get("active_artifacts"), "active artifacts").get(key)


def _request_source(root: Path, run: Path, state: dict[str, Any]) -> str | None:
    entry = _active_entry(state, "build_request")
    if entry is None:
        return None
    entry = require_mapping(entry, "active build request")
    path = _run_file(root, run, entry.get("path"), "active build request")
    payload = path.read_bytes()
    if sha256_bytes(payload) != entry.get("content_sha256"):
        raise InputError("active build request bytes differ from their registered identity")
    request = require_mapping(parse_structured_bytes(payload, path), "active build request")
    target = request.get("target")
    if target is None:
        return None
    raw = require_mapping(target, "build request target").get("repository_path")
    return _reference(raw, "build request source root") if raw is not None else None


def _package_evidence(root: Path, run: Path) -> tuple[dict[str, Any], dict[str, Any] | None]:
    inspection_path = run / "50_release/package_inspection.json"
    manifest_path = run / "50_release/release_manifest.json"
    inspection = None
    assert_plain_path(root, inspection_path)
    if os.path.lexists(inspection_path):
        assert_plain_path(root, inspection_path, require_file=True)
        inspection = require_mapping(read_structured(inspection_path), "package inspection")
        if inspection.get("artifact_type") != "package-inspection":
            raise InputError("package inspection evidence must be a package-inspection object")
        manifest_path = _run_file(root, run, inspection.get("manifest_path"), "inspection manifest")
    assert_plain_path(root, manifest_path)
    if not os.path.lexists(manifest_path):
        return {}, inspection
    assert_plain_path(root, manifest_path, require_file=True)
    manifest = require_mapping(read_structured(manifest_path), "release manifest")
    if manifest.get("artifact_type") != "release-manifest":
        raise InputError("candidate manifest must be a release-manifest object")
    return manifest, inspection


def _stat_identity(metadata: os.stat_result) -> tuple[int, ...]:
    return (
        metadata.st_dev, metadata.st_ino, metadata.st_mode, metadata.st_nlink,
        metadata.st_size, metadata.st_mtime_ns, metadata.st_ctime_ns,
    )


def _tree_digest(source: Path) -> str:
    records: list[tuple[str, str, int, str | None]] = []
    pending = [source]
    while pending:
        path = pending.pop()
        relative = path.relative_to(source).as_posix()
        metadata = path.lstat()
        mode = metadata.st_mode
        reparse = getattr(metadata, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
        if stat.S_ISLNK(mode) or reparse or (stat.S_ISREG(mode) and metadata.st_nlink != 1):
            raise InputError(f"product source contains a filesystem alias: {path}")
        if stat.S_ISDIR(mode):
            pending.extend(path.iterdir())
            kind, digest = "directory", None
        elif stat.S_ISREG(mode):
            kind, digest = "file", sha256_file(path)
        else:
            raise InputError(f"product source contains a special file: {path}")
        if _stat_identity(path.lstat()) != _stat_identity(metadata):
            raise InputError(f"product source changed during capture: {path}")
        records.append((relative, kind, stat.S_IMODE(mode), digest))
    return sha256_bytes(json.dumps(sorted(records), separators=(",", ":")).encode("utf-8"))


def _snapshot(root: Path, run: Path, reference: str | None) -> dict[str, str | None]:
    digest = None
    if reference is not None:
        source = root / reference
        if source.is_relative_to(run) or run.is_relative_to(source):
            raise InputError("product source and run evidence must occupy separate directories")
        assert_plain_path(root, source)
        if os.path.lexists(source):
            if not source.is_dir():
                raise InputError(f"product source must be a directory: {reference}")
            digest = _tree_digest(source)
    return {"source_root": reference, "source_sha256": digest}


def source_snapshot(root: Path, run: Path, state: dict[str, Any]) -> dict[str, str | None]:
    """Capture the request's product tree, including a declared root awaiting creation."""
    root, run = root.absolute(), run.absolute()
    assert_plain_path(root, run)
    reference = _request_source(root, run, state)
    if reference is None:
        manifest, _ = _package_evidence(root, run)
        if manifest:
            reference = _reference(manifest.get("source_root"), "manifest source root")
    return _snapshot(root, run, reference)


def verifier_subject(root: Path, run: Path, state: dict[str, Any]) -> dict[str, str]:
    """Bind a verdict to live contract, archive, and complete product tree identities."""
    root, run = root.absolute(), run.absolute()
    assert_plain_path(root, run)
    entry = require_mapping(_active_entry(state, "product_contract"), "registered product contract")
    contract = _run_file(root, run, entry.get("path"), "registered product contract")
    contract_digest = sha256_file(contract)
    if contract_digest != entry.get("content_sha256"):
        raise InputError("product contract bytes differ from their registered identity")

    manifest, inspection = _package_evidence(root, run)
    if not manifest:
        raise InputError("verification requires a release manifest identifying the candidate")
    archive_ref = _reference(manifest.get("archive_path"), "manifest archive")
    archive = root / archive_ref
    assert_plain_path(root, archive, require_file=True)
    archive_digest = sha256_file(archive)
    if archive_digest != manifest.get("archive_sha256"):
        raise InputError("candidate archive bytes differ from the manifest identity")
    if inspection is not None and (
        _reference(inspection.get("archive_path"), "inspection archive") != archive_ref
        or inspection.get("archive_sha256") != archive_digest
    ):
        raise InputError("package inspection identifies a different candidate archive")

    source_ref = _reference(manifest.get("source_root"), "manifest source root")
    requested_source = _request_source(root, run, state)
    if requested_source is not None and requested_source != source_ref:
        raise InputError("manifest source root differs from the registered build request")
    source_digest = _snapshot(root, run, source_ref)["source_sha256"]
    if source_digest is None:
        raise InputError(f"manifest product source is missing: {source_ref}")
    return {
        "contract_sha256": contract_digest,
        "candidate_sha256": archive_digest,
        "source_root": source_ref,
        "source_sha256": source_digest,
    }
