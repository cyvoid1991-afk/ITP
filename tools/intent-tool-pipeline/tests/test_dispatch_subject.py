from __future__ import annotations

import os
from pathlib import Path

import pytest

from pipeline_control.dispatch_subject import source_snapshot, verifier_subject
from pipeline_control.io_utils import InputError, atomic_write_json, sha256_file


def _request(run: Path, source: str) -> dict:
    path = run / "00_intake/build_request.json"
    atomic_write_json(path, {"target": {"repository_path": source}})
    return {"path": "00_intake/build_request.json", "content_sha256": sha256_file(path)}


def _candidate(root: Path) -> tuple[Path, dict]:
    run = root / "run"
    (run / "20_contract").mkdir(parents=True)
    contract = run / "20_contract/product_contract.yaml"
    contract.write_text("contract identity\n", encoding="utf-8")
    source = root / "source"
    source.mkdir()
    (source / "main.py").write_text("product source\n", encoding="utf-8")
    archive = root / "candidate.zip"
    # A failed package can have a known subject without being a readable ZIP.
    archive.write_bytes(b"known broken package")
    manifest = run / "50_release/release_manifest.json"
    identity = {"archive_path": archive.name, "archive_sha256": sha256_file(archive)}
    atomic_write_json(manifest, {"artifact_type": "release-manifest", "source_root": "source", **identity})
    atomic_write_json(run / "50_release/package_inspection.json", {
        "artifact_type": "package-inspection", "status": "FAIL",
        "manifest_path": manifest.relative_to(root).as_posix(), **identity,
    })
    return run, {"active_artifacts": {
        "build_request": _request(run, "source"),
        "product_contract": {"path": "20_contract/product_contract.yaml", "content_sha256": sha256_file(contract)},
    }}


def test_failing_candidate_binds_contract_archive_and_entire_source(tmp_path: Path) -> None:
    run, state = _candidate(tmp_path)
    original = verifier_subject(tmp_path, run, state)
    assert original["contract_sha256"] == state["active_artifacts"]["product_contract"]["content_sha256"]
    assert original["candidate_sha256"] == sha256_file(tmp_path / "candidate.zip")
    assert original["source_root"] == "source"
    unlisted = tmp_path / "source/unlisted.py"
    unlisted.write_bytes(b"outside package inventory")
    changed = verifier_subject(tmp_path, run, state)
    assert changed["source_sha256"] != original["source_sha256"]
    assert changed["candidate_sha256"] == original["candidate_sha256"]
    unlisted.unlink()
    assert verifier_subject(tmp_path, run, state) == original


def test_manifest_identifies_candidate_when_inspection_is_missing(tmp_path: Path) -> None:
    run, state = _candidate(tmp_path)
    original = verifier_subject(tmp_path, run, state)
    (run / "50_release/package_inspection.json").unlink()
    assert verifier_subject(tmp_path, run, state) == original


@pytest.mark.parametrize("path, diagnostic", [
    ("candidate.zip", "candidate archive bytes"),
    ("run/20_contract/product_contract.yaml", "product contract bytes"),
])
def test_verifier_subject_rejects_changed_registered_bytes(tmp_path: Path, path: str, diagnostic: str) -> None:
    run, state = _candidate(tmp_path)
    (tmp_path / path).write_bytes(b"substituted bytes")
    with pytest.raises(InputError, match=diagnostic):
        verifier_subject(tmp_path, run, state)


def test_request_source_snapshot_distinguishes_missing_and_empty(tmp_path: Path) -> None:
    run = tmp_path / "run"
    state = {"active_artifacts": {"build_request": _request(run, "source")}}
    assert source_snapshot(tmp_path, run, state) == {"source_root": "source", "source_sha256": None}
    (tmp_path / "source").mkdir()
    assert source_snapshot(tmp_path, run, state)["source_sha256"] is not None


def test_verifier_subject_rejects_source_mismatch_and_lexical_alias(tmp_path: Path) -> None:
    run, state = _candidate(tmp_path)
    for raw, diagnostic in (("other", "differs from the registered build request"), ("other/../source", "alternate path spelling")):
        state["active_artifacts"]["build_request"] = _request(run, raw)
        with pytest.raises(InputError, match=diagnostic):
            verifier_subject(tmp_path, run, state)


def test_verifier_subject_rejects_hard_links_inside_source(tmp_path: Path) -> None:
    run, state = _candidate(tmp_path)
    try:
        os.link(tmp_path / "source/main.py", tmp_path / "source/alias.py")
    except OSError as exc:
        pytest.skip(f"hard links are unavailable: {exc}")
    with pytest.raises(InputError, match="filesystem alias"):
        verifier_subject(tmp_path, run, state)
