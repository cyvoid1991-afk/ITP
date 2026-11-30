"""Pipeline gate checks for direct intake and supplied handoffs."""

from __future__ import annotations

import importlib.util
import json
import sys
from copy import deepcopy
from pathlib import Path

import pytest
import yaml

from pipeline_control.artifacts import finalize_semantic_return
from pipeline_control.boundary import start_role_boundary
from pipeline_control.io_utils import sha256_file
from pipeline_control.packaging import create_package, inspect_package
from pipeline_control.revision import resolve_revision_baseline
from pipeline_control.state import update_bounce_back, update_state
from pipeline_control.test_runner import run_test_plan
from pipeline_control.verifier_harness import prepare_verification
from pipeline_control.validation import validate_run_directory, validate_run_state_data
from pipeline_control.workflow import validate_contract_sources, validate_run_state_context
from test_build_tool_pipeline_skill import INITIALIZER, _request
from test_semantic_finalize import _contract
from test_pipeline_control import (
    _contract as _package_contract,
    _verification_report,
    _write_package_fixture_assets,
    _write_test_plan,
)
from test_verifier_harness import _commands, _write_plan


STAMP = "2026-09-13T00:00:00+09:00"
spec = importlib.util.spec_from_file_location("gate_init", INITIALIZER)
initializer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(initializer)


def _state(run: Path) -> dict:
    return json.loads((run / "30_execution/run_state.json").read_text(encoding="utf-8"))


def _new(root: Path, *, supplied_handoff: bool = False) -> Path:
    request = _request(STAMP)
    request["project"]["project_id"] = "t"
    request["source_context"] = []
    if supplied_handoff:
        handoff = root / "handoff.md"
        handoff.write_text("Approved intent and delegated boundaries.\n", encoding="utf-8")
        request["source_context"] = [{
            "source_id": "SRC-001",
            "type": "HANDOFF",
            "path": "handoff.md",
            "authority": "USER_PROVIDED",
            "description": "Supplied intent handoff.",
            "content_sha256": sha256_file(handoff),
        }]
    request["target"] = {"repository_path": "source", "output_path": "deliverables/fixture_tool.zip"}
    request["handoff"]["next_stage"] = "contract"
    path = root / "request.yaml"
    path.write_text(yaml.safe_dump(request), encoding="utf-8")
    # Exercise complete-body transport and the repair limit under control 1.0.
    result = initializer.initialize(root, path, None, STAMP, control_revision="1.0")
    assert result["ok"], result
    return root / "workspace/build_runs/t"


def _step(root: Path, run: Path, stage: str, status: str = "PASSED", **kwargs):
    return update_state(run, project_root=root, to_stage=stage,
        stage_status=status, gate_status=status, evidence_refs=["fixture-evidence"],
        rationale="Pipeline gate fixture.", next_action="Evaluate the next gate.", **kwargs)


def _activate(root: Path, run: Path, key: str, body: str, invocation: str):
    role = {"product_contract": "product_contract_agent", "verification_report": "independent_verifier"}[key]
    start = start_role_boundary(root, run, role=role, invocation_ref=invocation)
    assert start.ok, start.as_dict()
    source = root / (invocation + (".yaml" if key == "product_contract" else ".md"))
    source.write_text(body, encoding="utf-8", newline="\n")
    return finalize_semantic_return(root, run, artifact_key=key, role=role,
        invocation_ref=invocation, baseline_sha256=start.data["baseline_sha256"], source_path=source)


def _current_contract(run: Path, *, version: int = 1) -> dict:
    body = _contract(version)
    active_request = _state(run)["active_artifacts"]["build_request"]
    request = yaml.safe_load((run / "00_intake/build_request.yaml").read_bytes())
    body["source_artifacts"] = [
        {key: active_request[key] for key in ("artifact_id", "version", "content_sha256")},
    ]
    body["requirements"][0]["source_refs"] = [
        "build-request@1", *(source["source_id"] for source in request["source_context"]),
    ]
    return body


@pytest.mark.parametrize("supplied_handoff", [False, True], ids=["direct", "supplied-handoff"])
def test_intake_paths_preserve_contract_gate_and_semantic_owner(
    tmp_path: Path, supplied_handoff: bool,
) -> None:
    run = _new(tmp_path, supplied_handoff=supplied_handoff)
    state = _state(run)
    canonical = run / "00_intake/build_request.yaml"
    assert state["run"]["current_stage"] == "intake"
    assert {path.name for path in run.iterdir()} == {
        "00_intake", "20_contract", "30_execution", "40_verification", "50_release",
    }
    assert [stage["id"] for stage in state["stages"]] == [
        "intake", "contract", "repository_analysis", "implementation", "verification", "repair", "release",
    ]
    assert [gate["id"] for gate in state["gates"]] == [
        "GATE-INTAKE", "GATE-CONTRACT", "GATE-REPOSITORY", "GATE-IMPLEMENTATION",
        "GATE-VERIFICATION", "GATE-REPAIR", "GATE-RELEASE",
    ]
    assert set(state["active_artifacts"]) == {
        "build_request", "product_contract", "run_state", "verification_report",
    }
    assert set(state["control"]) == {"semantic_role_boundary", "verification_validation_identity"}
    assert state["active_artifacts"]["build_request"]["content_sha256"] == sha256_file(canonical)
    request = yaml.safe_load(canonical.read_bytes())
    assert request["handoff"]["next_stage"] == "contract"
    if supplied_handoff:
        (source,) = request["source_context"]
        assert source["content_sha256"] == sha256_file(tmp_path / source["path"])
    else:
        assert request["source_context"] == []

    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    assert not _step(tmp_path, run, "contract", "IN_PROGRESS").ok
    assert state_path.read_bytes() == before
    assert _step(tmp_path, run, "intake").ok
    assert _step(tmp_path, run, "contract", "IN_PROGRESS").ok
    before = state_path.read_bytes()
    assert not _step(tmp_path, run, "contract").ok
    assert state_path.read_bytes() == before
    result = _activate(tmp_path, run, "product_contract", yaml.safe_dump(_current_contract(run)), "c1")
    assert result.ok, result.as_dict()
    assert _step(tmp_path, run, "contract").ok
    assert _step(tmp_path, run, "repository_analysis", "IN_PROGRESS").ok
    state = _state(run)
    assert state["active_artifacts"]["product_contract"]["semantic_owner"] == "product_contract_agent"
    assert state["repair"]["maximum_attempts"] == 2
    assert validate_run_directory(tmp_path, run).ok


def test_canonical_intake_tampering_fails_without_state_mutation(tmp_path: Path) -> None:
    run = _new(tmp_path)
    request_path = run / "00_intake/build_request.yaml"
    request = yaml.safe_load(request_path.read_bytes())
    request["requested_outcome"]["objective"] = "Change the bound objective."
    request_path.write_text(yaml.safe_dump(request), encoding="utf-8")
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    result = _step(tmp_path, run, "intake")
    assert not result.ok and "INTAKE_IDENTITY" in {d.code for d in result.diagnostics}
    assert state_path.read_bytes() == before


def test_bound_request_cannot_skip_contract_intake(tmp_path: Path) -> None:
    run = _new(tmp_path)
    request_path = run / "00_intake/build_request.yaml"
    request = yaml.safe_load(request_path.read_bytes())
    request["handoff"]["next_stage"] = "implementation"
    request_path.write_text(yaml.safe_dump(request), encoding="utf-8")
    state = _state(run)
    state["active_artifacts"]["build_request"]["content_sha256"] = sha256_file(request_path)
    state_path = run / "30_execution/run_state.json"
    state_path.write_text(json.dumps(state), encoding="utf-8")
    before = state_path.read_bytes()

    result = _step(tmp_path, run, "intake")
    assert not result.ok and "INTAKE_ROUTE" in {d.code for d in result.diagnostics}
    assert state_path.read_bytes() == before


@pytest.mark.parametrize(
    ("key", "value"),
    [("stages", None), ("gates", None), ("run", None), ("active_artifacts", None), ("stages", [{"id": []}])],
)
def test_malformed_run_state_returns_diagnostics(tmp_path: Path, key: str, value) -> None:
    run = _new(tmp_path)
    state = _state(run)
    state[key] = value
    assert validate_run_state_context(tmp_path, run, state)


@pytest.mark.parametrize("version", [True, 1.0, 0, 2])
def test_wrong_source_identity_cannot_activate(tmp_path: Path, version) -> None:
    run = _new(tmp_path)
    contract = _current_contract(run)
    contract["source_artifacts"][0]["version"] = version
    result = _activate(tmp_path, run, "product_contract", yaml.safe_dump(contract), "bad")
    assert not result.ok and "CONTRACT_SOURCE_IDENTITY" in {d.code for d in result.diagnostics}
    assert _state(run)["active_artifacts"]["product_contract"] is None


def test_handoff_drift_blocks_progression_until_source_is_restored(tmp_path: Path) -> None:
    run = _new(tmp_path, supplied_handoff=True)
    assert _step(tmp_path, run, "intake").ok
    assert _activate(tmp_path, run, "product_contract", yaml.safe_dump(_current_contract(run)), "c1").ok
    assert _step(tmp_path, run, "contract").ok
    source = tmp_path / "handoff.md"
    original = source.read_bytes()
    source.write_text("Changed supplied intent.", encoding="utf-8")
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    rejected = _step(tmp_path, run, "repository_analysis", "IN_PROGRESS")
    assert not rejected.ok and "HANDOFF_SOURCE_IDENTITY" in {d.code for d in rejected.diagnostics}
    assert state_path.read_bytes() == before

    source.write_bytes(original)
    contract = _current_contract(run, version=2)
    contract["product"]["objective"] += " Cite the supplied handoff."
    revised = _activate(tmp_path, run, "product_contract", yaml.safe_dump(contract), "c2")
    assert revised.ok, revised.as_dict()
    assert _step(tmp_path, run, "repository_analysis", "IN_PROGRESS").ok
    assert _state(run)["repair"]["active_attempt"] == 0


def test_declared_handoff_snapshot_drift_is_not_current(tmp_path: Path) -> None:
    run = _new(tmp_path, supplied_handoff=True)
    state = _state(run)
    contract = _current_contract(run)
    assert not validate_contract_sources(tmp_path, run, state, contract)
    (tmp_path / "handoff.md").write_text("Changed supplied intent.", encoding="utf-8")
    assert "HANDOFF_SOURCE_IDENTITY" in {d.code for d in validate_contract_sources(tmp_path, run, state, contract)}


def _at_implementation(root: Path, *, supplied_handoff: bool = False) -> Path:
    run = _new(root, supplied_handoff=supplied_handoff)
    assert _step(root, run, "intake").ok
    contract = _package_contract()
    current = _current_contract(run)
    contract["source_artifacts"] = current["source_artifacts"]
    contract["requirements"][0]["source_refs"] = current["requirements"][0]["source_refs"]
    assert _activate(root, run, "product_contract", yaml.safe_dump(contract), "c1").ok
    for stage in ("contract", "repository_analysis"):
        assert _step(root, run, stage).ok
    assert _step(root, run, "implementation", "IN_PROGRESS").ok
    return run


@pytest.mark.parametrize("supplied_handoff", [False, True], ids=["direct", "supplied-handoff"])
@pytest.mark.parametrize("target", ["implementation", "verification"])
@pytest.mark.parametrize(
    ("defect", "message"),
    [("missing", "evidence file is missing"), ("failed", "status must be PASS"), ("changed", "test plan changed")],
)
def test_implementation_gate_requires_current_passing_evidence(
    tmp_path: Path, supplied_handoff: bool, target: str, defect: str, message: str,
) -> None:
    run = _at_implementation(tmp_path, supplied_handoff=supplied_handoff)
    evidence_path = run / "30_execution/test_results.json"
    if target == "verification" or defect == "changed":
        plan = _write_test_plan(tmp_path)
        assert run_test_plan(tmp_path, run, plan, attempt_id="original").ok
    if target == "verification":
        assert _step(tmp_path, run, "implementation").ok

    if defect == "missing" and evidence_path.is_file():
        evidence_path.unlink()
    elif defect == "failed":
        failing = run_test_plan(tmp_path, run, _write_test_plan(tmp_path, 1), attempt_id="failed")
        assert not failing.ok
        assert json.loads(evidence_path.read_bytes())["status"] == "FAIL"
    elif defect == "changed":
        plan.write_bytes(plan.read_bytes() + b"\n")

    status = "PASSED" if target == "implementation" else "IN_PROGRESS"
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    rejected = _step(tmp_path, run, target, status)
    assert not rejected.ok, rejected.as_dict()
    assert any(d.code == "TESTS_NOT_PASSING" and message in d.message for d in rejected.diagnostics), rejected.as_dict()
    assert state_path.read_bytes() == before

    assert run_test_plan(tmp_path, run, _write_test_plan(tmp_path), attempt_id="passing").ok
    passed = _step(tmp_path, run, target, status)
    assert passed.ok, passed.as_dict()


def _at_verification(root: Path, *, supplied_handoff: bool = False) -> Path:
    run = _at_implementation(root, supplied_handoff=supplied_handoff)
    spec_path = _write_package_fixture_assets(root)
    package_spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    package_spec["manifest_path"] = (run / "50_release/release_manifest.json").relative_to(root).as_posix()
    spec_path.write_text(yaml.safe_dump(package_spec), encoding="utf-8")
    (root / "source/tests/test_tool.py").write_text(
        "import contextlib,io,runpy,unittest\n"
        "class Stable(unittest.TestCase):\n"
        " def test_output(self):\n"
        "  for _ in range(2):\n"
        "   out=io.StringIO()\n"
        "   with contextlib.redirect_stdout(out): runpy.run_path('tool.py')\n"
        "   self.assertEqual(out.getvalue(),'ok\\n')\n", encoding="utf-8")
    test_plan = root / "tests.json"
    test_plan.write_text(json.dumps({"schema_version": "1.0", "commands": [{
        "id": "suite", "argv": [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        "cwd": "source", "timeout_seconds": 30, "expected_exit_codes": [0], "artifact_paths": []}]}), encoding="utf-8")
    result = run_test_plan(root, run, test_plan, attempt_id="t1")
    assert result.ok, result.as_dict()
    assert _step(root, run, "implementation").ok
    assert create_package(root, run, spec_path).ok
    inspection = inspect_package(root, run, run / "50_release/release_manifest.json")
    assert inspection.ok, inspection.as_dict()
    commands = _commands()
    for cmd in commands:
        cmd["outputs"] = []
        if cmd["scenario"] == "complete_suite":
            cmd["argv"] = [sys.executable, "-m", "unittest", "discover", "-s", "tests"]
        elif cmd["scenario"] in {"help", "cli", "legacy_or_open_result"}:
            cmd["argv"] = [sys.executable, "tool.py"]
        elif cmd["scenario"] == "import":
            cmd["argv"] = [sys.executable, "-c", "import tool"]
        else:
            cmd["argv"] = [sys.executable, "-c", "from pathlib import Path; assert Path('README.md').is_file()"]
    plan = _write_plan(root, run, commands=commands)
    harness = prepare_verification(root, run, plan, scratch_root=root / "s", attempt_id="v1")
    assert harness.ok, harness.as_dict()
    assert harness.data["extraction_count"] == 1
    assert harness.data["cleanup_status"] == "PASS"
    assert _step(root, run, "verification", "IN_PROGRESS").ok
    return run


def _verified(root: Path, *, supplied_handoff: bool = False) -> Path:
    run = _at_verification(root, supplied_handoff=supplied_handoff)
    verdict = _activate(root, run, "verification_report", _verification_report(), "iv1")
    assert verdict.ok, verdict.as_dict()
    result = _step(root, run, "verification")
    assert result.ok, result.as_dict()
    return run


@pytest.mark.parametrize("deceptive_field", ["assessment", "requirement-status"])
def test_verification_prose_and_evidence_cannot_supply_passing_verdict(
    tmp_path: Path, deceptive_field: str,
) -> None:
    run = _at_verification(tmp_path)
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    report = _verification_report()
    if deceptive_field == "assessment":
        report = report.replace(
            "READY — All applicable requirements pass.",
            "READY requires a completed review.\n\nNOT_READY — The review is incomplete.",
        )
        code = "VERIFICATION_OVERALL"
    else:
        report = report.replace("| Result |", "| Status |").replace(
            "| PASS | Stable captured output. |", "| UNKNOWN | PASS |",
        )
        code = "VERIFICATION_RESULT"
    registration = _activate(tmp_path, run, "verification_report", report, "iv1")
    assert not registration.ok and code in {d.code for d in registration.diagnostics}, registration.as_dict()
    assert _state(run)["active_artifacts"]["verification_report"] is None
    assert not _step(tmp_path, run, "verification").ok
    assert not _step(tmp_path, run, "release", "IN_PROGRESS").ok
    assert state_path.read_bytes() == before


@pytest.mark.parametrize(
    ("original", "replacement", "code"),
    [
        ("READY — All applicable requirements pass.", "READY\n\nNOT_READY", "VERIFICATION_OVERALL"),
        ("| REQ-001 |", "| REQ-999 |", "VERIFICATION_COVERAGE"),
    ],
    ids=["ambiguous", "missing-coverage"],
)
def test_report_derived_transition_rechecks_retained_verification(
    tmp_path: Path, original: str, replacement: str, code: str,
) -> None:
    run = _at_verification(tmp_path)
    report = _verification_report()
    assert _activate(tmp_path, run, "verification_report", report, "iv1").ok
    # Recreate a retained report whose recorded identity matches the bytes.
    report_path = run / "40_verification/verification_report.md"
    report_path.write_text(report.replace(original, replacement), encoding="utf-8")
    state = _state(run)
    state["active_artifacts"]["verification_report"]["content_sha256"] = sha256_file(report_path)
    state_path = run / "30_execution/run_state.json"
    state_path.write_text(json.dumps(state), encoding="utf-8")
    before = state_path.read_bytes()

    result = update_state(
        run, project_root=tmp_path, to_stage="verification", from_verifier=True, evidence_refs=["fixture"],
        rationale="Recorded the verifier result.", next_action="Review the outcome.",
    )
    assert not result.ok and code in {d.code for d in result.diagnostics}, result.as_dict()
    assert state_path.read_bytes() == before


@pytest.mark.parametrize(
    ("overall", "requirement_status", "terminal"),
    [("NOT_READY", "FAIL", "FAILED"), ("UNVERIFIED", "UNVERIFIED", "BLOCKED")],
)
def test_valid_non_ready_verification_registers_without_enabling_release(
    tmp_path: Path, overall: str, requirement_status: str, terminal: str,
) -> None:
    run = _at_verification(tmp_path)
    report = _verification_report().replace(
        "READY — All applicable requirements pass.",
        f"`{overall}` — Evidence required for READY is missing.",
    ).replace("| PASS |", f"| `{requirement_status}` |").replace(
        "- Overall assessment: `READY`", f"- Overall assessment: `{overall}`",
    )
    registration = _activate(tmp_path, run, "verification_report", report, "iv1")
    assert registration.ok, registration.as_dict()
    assert _step(tmp_path, run, "verification", terminal).ok
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    passed = _step(tmp_path, run, "verification")
    assert not passed.ok and "VERIFICATION_VERDICT" in {d.code for d in passed.diagnostics}, passed.as_dict()
    assert not _step(tmp_path, run, "release", "IN_PROGRESS").ok
    assert state_path.read_bytes() == before


@pytest.mark.parametrize("supplied_handoff", [False, True], ids=["direct", "supplied-handoff"])
def test_full_candidate_lifecycle_and_exact_revision_baseline(tmp_path: Path, supplied_handoff: bool) -> None:
    run = _verified(tmp_path, supplied_handoff=supplied_handoff)
    assert _step(tmp_path, run, "release", "IN_PROGRESS").ok
    result = _step(tmp_path, run, "release")
    assert result.ok, result.as_dict()
    assert validate_run_directory(tmp_path, run).ok
    state = _state(run)
    assert not validate_run_state_data(state)
    assert not validate_run_state_context(tmp_path, run, state)
    binding = state["control"]["verification_validation_identity"]["candidate_binding"]
    revision = _request(STAMP)
    revision["project"]["request_kind"] = "REVISION"
    revision["target"]["repository_path"] = "source"
    revision["revision_of"] = {
        "run_id": "t", "archive_sha256": binding["archive_sha256"],
        "product_contract_ref": "product-contract@1", "product_contract_sha256": binding["product_contract_sha256"],
        "verification_report_ref": "verification-report@1",
        "verification_report_sha256": state["active_artifacts"]["verification_report"]["content_sha256"],
    }
    baseline = resolve_revision_baseline(tmp_path, revision)
    assert baseline.ok, baseline.as_dict()
    (tmp_path / "source/tool.py").write_text("print('pending revision')\n", encoding="utf-8")
    baseline = resolve_revision_baseline(tmp_path, revision)
    assert baseline.ok, baseline.as_dict()  # Live delta does not rewrite the released baseline.


def _review_event(root: Path, run: Path, classification: str = "EVIDENCE_GAP"):
    payload = {
        "origin": {"role": "independent_verifier", "result_artifact_ref": "verification-report@1", "invocation_ref": "iv1", "result": "READY"},
        "assigned_to": "root_codex", "classification": classification,
        "summary": "New intent evidence requires independent reassessment.",
        "affected_stages": ["verification", "release"], "affected_refs": ["verification-report@1"],
        "required_resolution": "Obtain a fresh verifier judgment against the current basis.",
        "retry": {"agent_role": "independent_verifier", "prior_invocation_ref": "iv1"},
    }
    result = update_bounce_back(run, project_root=root, action="create", payload=payload)
    assert result.ok, result.as_dict()
    return result.data["event_id"]


@pytest.mark.parametrize("from_release", [False, True])
def test_pass_reopens_only_with_recorded_basis_and_needs_new_verdict(tmp_path: Path, from_release: bool) -> None:
    run = _verified(tmp_path)
    if from_release:
        assert _step(tmp_path, run, "release", "IN_PROGRESS").ok
    before = (run / "30_execution/run_state.json").read_bytes()
    assert not _step(tmp_path, run, "verification", "IN_PROGRESS", failure_ref="verification-report@1").ok
    assert (run / "30_execution/run_state.json").read_bytes() == before
    event_id = _review_event(tmp_path, run)
    result = _step(tmp_path, run, "verification", "IN_PROGRESS", failure_ref="verification-report@1")
    assert result.ok, result.as_dict()
    assert _state(run)["control"]["verification_validation_identity"] is not None
    assert next(s for s in _state(run)["stages"] if s["id"] == "release")["status"] == "PENDING"
    assert _state(run)["repair"]["active_attempt"] == 0
    resolved = update_bounce_back(run, project_root=tmp_path, action="resolve", payload={
        "event_id": event_id, "resolved_by": "root_codex", "resolution_type": "EVIDENCE_ADDED",
        "summary": "Added evidence; independent review is next.", "changed_artifact_refs": [],
        "decision_refs": [], "evidence_refs": ["new-evidence"],
        "retry": {"allowed": True, "change_basis": ["EVIDENCE_CHANGED"]},
    })
    assert resolved.ok, resolved.as_dict()
    refused = _step(tmp_path, run, "verification")
    assert not refused.ok and "UNCHANGED_VERIFIER_RETURN" in {d.code for d in refused.diagnostics}
    report = _verification_report().replace("- Version: `1`", "- Version: `2`")
    assert _activate(tmp_path, run, "verification_report", report, "iv2").ok
    assert _step(tmp_path, run, "verification").ok
    assert _step(tmp_path, run, "release", "IN_PROGRESS").ok
    assert _step(tmp_path, run, "release").ok
    _review_event(tmp_path, run)
    assert not _step(tmp_path, run, "verification", "IN_PROGRESS", failure_ref="verification-report@2").ok


@pytest.mark.parametrize("attempts", [0, 2])
def test_reopened_contract_change_requires_counted_repair(tmp_path: Path, attempts: int) -> None:
    run = _verified(tmp_path)
    state_path = run / "30_execution/run_state.json"
    if attempts:
        state = _state(run)
        state["repair"].update(active_attempt=attempts, last_failure_ref="verification-report@1")
        state_path.write_text(json.dumps(state), encoding="utf-8")
    event_id = _review_event(tmp_path, run, "CONTRACT_CONTRADICTION")
    assert _step(tmp_path, run, "verification", "IN_PROGRESS", failure_ref="verification-report@1").ok
    contract = yaml.safe_load((run / "20_contract/product_contract.yaml").read_text(encoding="utf-8"))
    contract["artifact"]["version"] = 2
    contract["product"]["objective"] += " Source-authorized correction."
    refused = _activate(tmp_path, run, "product_contract", yaml.safe_dump(contract), "c2")
    assert not refused.ok and "REPAIR_REQUIRED" in {d.code for d in refused.diagnostics}
    failure = _verification_report().replace("- Version: `1`", "- Version: `2`").replace("READY", "NOT_READY").replace("| PASS |", "| FAIL |")
    assert _activate(tmp_path, run, "verification_report", failure, "iv2").ok
    assert _step(tmp_path, run, "verification", "FAILED").ok
    before = state_path.read_bytes()
    repair = _step(tmp_path, run, "repair", "IN_PROGRESS", failure_ref="verification-report@2")
    if attempts == 2:
        assert not repair.ok and "REPAIR_LIMIT" in {d.code for d in repair.diagnostics}
        assert state_path.read_bytes() == before
    else:
        assert repair.ok, repair.as_dict()
        assert _state(run)["repair"]["active_attempt"] == 1
        assert _state(run)["control"]["verification_validation_identity"] is None
        adopted = _activate(tmp_path, run, "product_contract", yaml.safe_dump(contract), "c3")
        assert adopted.ok, adopted.as_dict()
        spec_path = tmp_path / "package_spec.yaml"
        spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
        spec["approval"]["contract_ref"] = "product-contract@2"
        spec_path.write_text(yaml.safe_dump(spec), encoding="utf-8")
        assert run_test_plan(tmp_path, run, tmp_path / "tests.json", attempt_id="t2").ok
        assert create_package(tmp_path, run, spec_path).ok
        assert inspect_package(tmp_path, run, run / "50_release/release_manifest.json").ok
        previous = yaml.safe_load((tmp_path / "verifier_plan.yaml").read_text(encoding="utf-8"))
        plan = _write_plan(tmp_path, run, commands=previous["commands"])
        rebound = yaml.safe_load(plan.read_text(encoding="utf-8"))
        rebound["binding"]["contract_ref"] = "product-contract@2"
        plan.write_text(yaml.safe_dump(rebound), encoding="utf-8")
        prepared = prepare_verification(tmp_path, run, plan, scratch_root=tmp_path / "s", attempt_id="v2")
        assert prepared.ok, prepared.as_dict()
        resolved = update_bounce_back(run, project_root=tmp_path, action="resolve", payload={
            "event_id": event_id, "resolved_by": "root_codex", "resolution_type": "CONTRACT_REVISED",
            "summary": "Owner corrected contract; fresh tests and candidate preparation passed.",
            "changed_artifact_refs": ["product-contract@2"], "decision_refs": [], "evidence_refs": ["t2", "v2"],
            "retry": {"allowed": True, "change_basis": ["INPUT_CHANGED", "EVIDENCE_CHANGED"]},
        })
        assert resolved.ok, resolved.as_dict()
        assert _step(tmp_path, run, "repair").ok
        assert _step(tmp_path, run, "verification", "IN_PROGRESS").ok
        report = _verification_report().replace("- Version: `1`", "- Version: `3`")
        assert _activate(tmp_path, run, "verification_report", report, "iv3").ok
        assert _step(tmp_path, run, "verification").ok
        assert _step(tmp_path, run, "release", "IN_PROGRESS").ok
        assert _step(tmp_path, run, "release").ok
        assert _state(run)["repair"]["active_attempt"] == 1


@pytest.mark.parametrize("repackage", [False, True])
def test_reopened_code_and_repackaging_cannot_bypass_repair(tmp_path: Path, repackage: bool) -> None:
    run = _verified(tmp_path)
    event = _review_event(tmp_path, run)
    assert _step(tmp_path, run, "verification", "IN_PROGRESS", failure_ref="verification-report@1").ok
    (tmp_path / "source/tool.py").write_text("print('changed')\n", encoding="utf-8")
    # Even replacing all deterministic candidate evidence cannot authorize the
    # changed candidate as evidence-only review against the previous PASS.
    if repackage:
        spec_path = tmp_path / "package_spec.yaml"
        assert create_package(tmp_path, run, spec_path).ok
        assert inspect_package(tmp_path, run, run / "50_release/release_manifest.json").ok
    resolved = update_bounce_back(run, project_root=tmp_path, action="resolve", payload={
        "event_id": event, "resolved_by": "root_codex", "resolution_type": "EVIDENCE_ADDED",
        "summary": "Attempt to reuse evidence review for a changed candidate.", "changed_artifact_refs": [],
        "decision_refs": [], "evidence_refs": ["changed-candidate"],
        "retry": {"allowed": True, "change_basis": ["EVIDENCE_CHANGED"]},
    })
    assert resolved.ok, resolved.as_dict()
    report = _verification_report().replace("- Version: `1`", "- Version: `2`")
    assert _activate(tmp_path, run, "verification_report", report, "iv2").ok
    blocked = _step(tmp_path, run, "verification")
    assert not blocked.ok and "RELEASE_RECONCILIATION" in {d.code for d in blocked.diagnostics}
    assert _state(run)["repair"]["active_attempt"] == 0


def test_changed_return_file_cannot_replace_captured_contract(tmp_path: Path, monkeypatch) -> None:
    import pipeline_control.artifacts as artifacts

    run = _new(tmp_path)
    original = _current_contract(run)
    saved_validate = artifacts._validate_body

    def mutate_after_capture(path, key, payload, owner):
        if key == "product_contract":
            changed = deepcopy(original)
            changed["source_artifacts"][0]["content_sha256"] = "0" * 64
            path.write_text(yaml.safe_dump(changed), encoding="utf-8")
        return saved_validate(path, key, payload, owner)

    monkeypatch.setattr(artifacts, "_validate_body", mutate_after_capture)
    result = _activate(tmp_path, run, "product_contract", yaml.safe_dump(original), "c1")
    assert result.ok, result.as_dict()
    actual = yaml.safe_load((run / "20_contract/product_contract.yaml").read_text(encoding="utf-8"))
    assert actual == original


def test_declared_source_drift_blocks_actual_adoption(tmp_path: Path) -> None:
    run = _new(tmp_path, supplied_handoff=True)
    (tmp_path / "handoff.md").write_text("Changed source without owner review.", encoding="utf-8")
    result = _activate(tmp_path, run, "product_contract", yaml.safe_dump(_current_contract(run)), "c1")
    assert not result.ok and "HANDOFF_SOURCE_IDENTITY" in {d.code for d in result.diagnostics}
    assert _state(run)["active_artifacts"]["product_contract"] is None


def test_declared_source_drift_blocks_release(tmp_path: Path) -> None:
    run = _verified(tmp_path, supplied_handoff=True)
    (tmp_path / "handoff.md").write_text("Changed source without owner review.", encoding="utf-8")
    before = (run / "30_execution/run_state.json").read_bytes()
    result = _step(tmp_path, run, "release", "IN_PROGRESS")
    assert not result.ok and "HANDOFF_SOURCE_IDENTITY" in {d.code for d in result.diagnostics}
    assert (run / "30_execution/run_state.json").read_bytes() == before
