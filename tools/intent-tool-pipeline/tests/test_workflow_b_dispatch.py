"""Workflow B CLI integration with fixture-simulated host dispatch and returns."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import pytest
import yaml

from pipeline_control.io_utils import sha256_file
from test_agent_rounds import load, request_change, resolve
from test_agent_rollout import REPO, INITIALIZER, _cli as _pipeline_cli, _json_process
from test_pipeline_control import _contract, _verification_report, _write_package_fixture_assets
from test_procedure_binding import CONTRACTOR_INSTRUCTIONS, VERIFIER_INSTRUCTIONS, assert_role_instructions, snapshot
from test_semantic_finalize import FINALIZED_AT, STARTED_AT, _build_request
from test_verifier_harness import _commands, _write_plan


GENERIC = "general-purpose"
ROOT = "host-root"
CONTRACTOR = "product_contract_agent"
VERIFIER = "independent_verifier"
ARCHIVE = "deliverables/fixture_tool.zip"
CONTRACT = "20_contract/product_contract.yaml"
REPORT = "40_verification/verification_report.md"
HANDOFF = "handoff.md"
ROLES = {"product_contract": CONTRACTOR, "verification_report": VERIFIER}
PACKAGED_TEST = r'''import subprocess
import sys
import unittest
from pathlib import Path


class ToolTest(unittest.TestCase):
    def test_successive_invocations_emit_identical_ok_bytes(self):
        root = Path(__file__).resolve().parents[1]
        command = [sys.executable, "tool.py"]
        first = subprocess.run(command, cwd=root, capture_output=True, timeout=10)
        second = subprocess.run(command, cwd=root, capture_output=True, timeout=10)

        for index, result in enumerate((first, second), start=1):
            with self.subTest(invocation=index):
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(result.stdout, (b"ok", b"ok\n", b"ok\r\n"))
        self.assertEqual(first.stdout, second.stdout)
'''


@pytest.fixture
def project(tmp_path_factory):
    return tmp_path_factory.mktemp("bd")


def _cli(root, run, *args, ok=True):
    return _pipeline_cli(REPO, root, *args, "--run-dir", run, ok=ok)


def _transition(root, run, stage, status="IN_PROGRESS", *, ok=True, evidence_ref="fixture", failure_ref=None):
    mode = ["--from-verifier"] if status is None else ["--stage-status", status, "--gate-status", status]
    failure = ["--failure-ref", failure_ref] if failure_ref is not None else []
    return _cli(root, run, "update-state", "--to-stage", stage, *mode, "--evidence-ref", evidence_ref,
                "--rationale", "Workflow B dispatch fixture.", "--next-action", "Evaluate the next gate.",
                "--timestamp", FINALIZED_AT, *failure, ok=ok)


def _new_run(root, *, prepared=False, root_id=ROOT):
    """Initialize a fresh run and enter the contract stage via the chosen intake."""
    request = _build_request()
    request["project"]["project_id"] = "bd"
    request["requested_outcome"] = {
        "objective": "Provide a local CLI that prints ok.",
        "deliverables": ["tool.py", "README.md", "tests/test_tool.py", "examples/README.md"],
        "success_summary": "Two successful invocations of tool.py emit identical bytes containing ok and at most one line ending.",
    }
    request["user_decisions"] = [{
        "id": "DEC-001", "status": "APPROVED", "owner": "user",
        "statement": "Package tool.py, README.md, tests/test_tool.py and examples/README.md in fixture_tool.zip.",
        "rationale": "The fixture needs a runnable, documented candidate with a test and example.",
    }]
    request["target"]["output_path"] = ARCHIVE
    request["handoff"]["next_stage"] = "contract"
    intent = root / "intent.md"
    intent.write_text(
        "Run the CLI twice. Both invocations must succeed and emit identical raw stdout containing only `ok` "
        "with an optional single LF or CRLF.\n",
        encoding="utf-8",
    )
    request["source_context"] = [{
        "source_id": "SRC-001", "type": "FILE", "path": "intent.md", "authority": "USER_PROVIDED",
        "description": "Original fixture intent.", "content_sha256": sha256_file(intent),
    }]
    if prepared:
        handoff = root / HANDOFF
        handoff.write_text("# Prepared handoff\n\nThe approved local CLI must emit identical `ok` output on two successful runs.\n",
                           encoding="utf-8")
        request["source_context"].append({
            "source_id": "SRC-002", "type": "FILE", "path": HANDOFF, "authority": "USER_PROVIDED",
            "description": "Supplied prepared handoff for Workflow B.", "content_sha256": sha256_file(handoff),
        })
    path = root / "request.yaml"
    path.write_text(yaml.safe_dump(request), encoding="utf-8")
    opt_in = ["--dispatch-root-id", root_id] if root_id is not None else []
    result = _json_process([REPO / INITIALIZER, "--project-root", root, "--request", path, "--format", "json",
                            "--timestamp", STARTED_AT, "--control-revision", "1.2", *opt_in], cwd=root)
    run = root / result["data"]["run_dir"]
    _transition(root, run, "intake", "PASSED")
    _transition(root, run, "contract")
    return run


def _host_observation(root, invocation, event, fields):
    path = root / "host" / f"{invocation}-{event}.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(fields), encoding="utf-8")
    return path.relative_to(root).as_posix()


def _start_assignment(root, run, artifact, invocation, *, executor_type=None, agent_id=None, ok=True):
    role = ROLES[artifact]
    opts = []
    if executor_type is not None:
        dispatch = {"run_id": load(run)["run"]["run_id"], "role": role, "invocation_ref": invocation,
                    "agent_id": agent_id, "executor_type": executor_type}
        opts = ["--dispatch-ref", _host_observation(root, invocation, "dispatch", dispatch)]
    result = _cli(root, run, "role-boundary", "start", "--role", role, "--invocation-ref", invocation,
                  "--artifact", artifact, "--timestamp", STARTED_AT, *opts, ok=ok)
    if not ok:
        return result
    baseline = result["data"]["baseline_sha256"]
    loaded = _cli(root, run, "load-role-assignment", "--role", role, "--invocation-ref", invocation,
                  "--baseline-sha256", baseline)["data"]
    if executor_type is not None:
        assert all(loaded["dispatch"][key] == value for key, value in dispatch.items())
        assert loaded["dispatch"] == result["data"]["dispatch"]
    return loaded


def _finalize(root, run, loaded, *, return_override=None, ok=True):
    procedure = loaded["procedure_binding"]
    role, invocation = procedure["role"], procedure["invocation_ref"]
    path = Path(loaded["output_path"])
    digest = sha256_file(path)
    opts = []
    if loaded.get("dispatch") is not None:
        fields = ("run_id", "role", "invocation_ref", "agent_id", "executor_type")
        returned = {key: loaded["dispatch"][key] for key in fields}
        returned.update(content_sha256=digest)
        returned.update(return_override or {})
        opts = ["--return-ref", _host_observation(root, invocation, "return", returned)]
    result = _cli(root, run, "finalize-semantic-return", "--artifact", loaded["assignment"]["artifact_key"], "--role", role,
                  "--invocation-ref", invocation, "--baseline-sha256", loaded["baseline_sha256"], "--source", path,
                  "--expected-source-sha256", digest, "--timestamp", FINALIZED_AT, *opts, ok=ok)
    if ok:
        assert result["data"]["receipt"]["content_sha256"] == digest
    return result


def _submit(root, run, loaded, body, *, binding=None, return_override=None, ok=True):
    binding = loaded["required_result_binding"] if binding is None else binding
    if isinstance(body, dict):
        body = yaml.safe_dump({**body, "procedure_binding": binding})
    else:
        body += "\n<!-- procedure-binding: " + json.dumps(binding) + " -->\n"
    Path(loaded["output_path"]).write_text(body, encoding="utf-8", newline="\n")
    return _finalize(root, run, loaded, return_override=return_override, ok=ok)


def _contract_body(run):
    """Describe the requirement supplied in the fixture's original intent."""
    contract = _contract()
    active = load(run)["active_artifacts"]
    contract["source_artifacts"] = [
        {k: active[key][k] for k in ("artifact_id", "version", "content_sha256")}
        for key in ("build_request", "problem_frame") if active[key] is not None
    ]
    sources = ["build-request@1", "SRC-001"]
    request = yaml.safe_load((run / "00_intake/build_request.yaml").read_bytes())
    if any(source["path"] == HANDOFF for source in request["source_context"]):
        sources.append("SRC-002")
    contract["requirements"][0].update(
        title="Exact, repeatable CLI output",
        statement="Two independent invocations of tool.py must succeed and emit identical bytes containing `ok` with an optional LF or CRLF.",
        source_refs=sources,
    )
    contract["acceptance_methods"][0].update(
        procedure="From the extracted package root, run `python tool.py` twice as separate processes. Record each exit status and compare the raw stdout bytes.",
        expected_result=(
            "Both invocations exit 0 and stdout is byte-identical. "
            r"Pairs of b'ok', b'ok\n', or b'ok\r\n' each pass when both outputs match. "
            r"A pair of b'ok\n' and b'ok\r\n' fails. A pair of b'ok\n\n' also fails, as does any nonzero exit."
        ),
        evidence_required=["Command and exit status for each invocation", "Both raw stdout captures with line endings preserved"],
    )
    return contract


def _participant(root, run, agent_id, activity):
    return _cli(root, run, "record-participant", "--agent-id", agent_id, "--activity", activity)


def _candidate(root, run, stdout, attempt):
    """Package the live source and capture the CLI output from the extracted candidate."""
    source = root / "source/tool.py"
    spec_path = root / "package_spec.yaml"
    if not spec_path.exists():
        _write_package_fixture_assets(root)
        (root / "source/tests/test_tool.py").write_text(PACKAGED_TEST, encoding="utf-8")
        spec = yaml.safe_load(spec_path.read_bytes())
        spec["manifest_path"] = (run / "50_release/release_manifest.json").relative_to(root).as_posix()
        spec_path.write_text(yaml.safe_dump(spec), encoding="utf-8")
    source.write_text(f"import sys\nsys.stdout.buffer.write({stdout!r})\n", encoding="utf-8")
    test_plan = root / "tests.json"
    test_plan.write_text(json.dumps({"schema_version": "1.0", "commands": [{
        "id": "syntax", "argv": [sys.executable, "-c", "compile(open('tool.py').read(), 'tool.py', 'exec')"],
        "cwd": "source", "timeout_seconds": 30, "expected_exit_codes": [0], "artifact_paths": [],
    }]}), encoding="utf-8")
    _cli(root, run, "run-tests", "--plan", test_plan, "--attempt-id", attempt)
    if load(run)["run"]["current_stage"] == "implementation":
        _transition(root, run, "implementation", "PASSED")
    _cli(root, run, "package", "--spec", spec_path, "--inspect")
    commands = _commands()
    for cmd in commands:
        if cmd["scenario"] in {"cli", "legacy_or_open_result"}:
            cmd["argv"] = [sys.executable, "tool.py"]
    plan = _write_plan(root, run, commands=commands)
    harness = _cli(root, run, "prepare-verification", "--plan", plan, "--scratch-root", root / "s", "--attempt-id", attempt)
    assert harness["data"]["cleanup_status"] == "PASS"
    return Path(harness["data"]["summary_path"])


def _advance_to_verification(root, run, *, stdout=b"ok\n", participants=(("host-implementer", "implement"), (ROOT, "integrate"))):
    """Complete implementation and prepare the candidate's isolated evidence."""
    _transition(root, run, "contract", "PASSED")
    _transition(root, run, "repository_analysis", "PASSED")
    _transition(root, run, "implementation")
    for agent_id, activity in participants:
        _participant(root, run, agent_id, activity)
    evidence = _candidate(root, run, stdout, "first")
    _transition(root, run, "verification")
    return evidence


def _verdict(summary, *, version=1):
    evidence = json.loads(summary.read_bytes())
    results = [cmd for cmd in evidence["commands"] if cmd["id"] in {"cli", "legacy-or-open-result"}]
    assert len(results) == 2
    first, second = [(summary.parent / cmd["stdout"]["path"]).read_bytes() for cmd in results]
    exit_codes = [cmd["return_code"] for cmd in results]
    accepted = exit_codes == [0, 0] and first == second and first in {b"ok", b"ok\n", b"ok\r\n"}
    body = _verification_report().replace("- Version: `1`", f"- Version: `{version}`")
    finding = f"Exit statuses {exit_codes}. Raw stdout `({first!r}, {second!r})`."
    body = body.replace("Stable captured output.", finding)
    if not accepted:
        body = body.replace("READY — All applicable requirements pass.", "NOT_READY — The CLI output differs from the contract.")
        body = body.replace("| PASS |", "| FAIL |")
        body = body.replace("- Overall assessment: `READY`", "- Overall assessment: `NOT_READY`")
    return body


def _register_contract(root, run, executor_type):
    assignment = _start_assignment(root, run, "product_contract", "contract", executor_type=executor_type,
                                   agent_id="host-contractor")
    inputs = {item["path"]: item for item in assignment["inputs"]}
    assert inputs["intent.md"]["content_sha256"] == sha256_file(root / "intent.md")
    assert assignment["procedure_binding"]["step"] == "product_contract"
    registered = _submit(root, run, assignment, _contract_body(run))["data"]["receipt"]
    assert registered["producer_role"] == CONTRACTOR
    assert (run / CONTRACT).read_bytes() == Path(assignment["output_path"]).read_bytes()
    expected = yaml.safe_load((run / CONTRACT).read_bytes())["acceptance_methods"][0]["expected_result"]
    assert r"b'ok\n' and b'ok\r\n' fails" in expected
    return registered, inputs


def _check_verifier_inputs(root, run, assignment):
    paths = {item["path"]: item for item in assignment["inputs"]}
    required_paths = [root / "intent.md", run / CONTRACT, root / ARCHIVE]
    if (root / HANDOFF).is_file():
        required_paths.append(root / HANDOFF)
    for path in required_paths:
        assert paths[path.relative_to(root).as_posix()]["content_sha256"] == sha256_file(path)


@pytest.mark.parametrize(("prepared", "contractor_type", "verifier_type"), [
    (False, GENERIC, GENERIC),
    (True, GENERIC, GENERIC),
    (False, CONTRACTOR, VERIFIER),
    (True, CONTRACTOR, GENERIC),
    (False, GENERIC, VERIFIER),
], ids=["direct-generic", "prepared-generic", "custom", "custom-contractor", "custom-verifier"])
def test_role_dispatch_reaches_verification_gate(project, prepared, contractor_type, verifier_type):
    run = _new_run(project, prepared=prepared)
    contract, inputs = _register_contract(project, run, contractor_type)
    assert (HANDOFF in inputs) is prepared
    if prepared:
        assert inputs[HANDOFF]["content_sha256"] == sha256_file(project / HANDOFF)
    state = load(run)
    assert state["active_artifacts"]["problem_frame"] is None
    assert next(stage for stage in state["stages"] if stage["id"] == "framing")["status"] == "PENDING"
    evidence = _advance_to_verification(project, run)
    assignment = _start_assignment(project, run, "verification_report", "verdict", executor_type=verifier_type,
                                   agent_id="host-verifier")
    _check_verifier_inputs(project, run, assignment)
    receipt = _submit(project, run, assignment, _verdict(evidence))["data"]["receipt"]
    assert (run / REPORT).read_bytes() == Path(assignment["output_path"]).read_bytes()
    assert contract["dispatch"]["executor_type"] == contractor_type
    assert receipt["producer_role"] == VERIFIER
    assert receipt["dispatch"]["executor_type"] == verifier_type
    assert receipt["dispatch"]["agent_id"] != contract["dispatch"]["agent_id"]
    assert load(run)["control"]["host_dispatch"]["participants"] == {
        ROOT: ["integrate"], "host-implementer": ["implement"],
    }
    assert receipt["dispatch"]["contract_sha256"] == sha256_file(run / CONTRACT)
    assert receipt["dispatch"]["candidate_sha256"] == sha256_file(project / ARCHIVE)
    gate = _transition(project, run, "verification", None)["data"]
    assert gate["stage_status"] == gate["gate_status"] == "PASSED"
    latest = load(run)["control"]["latest_verification_result"]
    assert latest["candidate_binding"]["archive_sha256"] == receipt["dispatch"]["candidate_sha256"]
    _transition(project, run, "release")
    _transition(project, run, "release", "PASSED")
    _cli(project, run, "validate-run")


def test_unmarked_custom_role_receipts_keep_the_existing_protocol(project):
    run = _new_run(project, root_id=None)
    contract, _ = _register_contract(project, run, None)
    evidence = _advance_to_verification(project, run, participants=())
    verifier = _start_assignment(project, run, "verification_report", "verdict")
    receipt = _submit(project, run, verifier, _verdict(evidence))["data"]["receipt"]
    assert_role_instructions(verifier, VERIFIER_INSTRUCTIONS)
    assert all("dispatch" not in value for value in (contract, receipt))
    assert all("procedure_binding" in value for value in (contract, receipt))
    _transition(project, run, "verification", None)
    _cli(project, run, "validate-run")


def test_custom_and_generic_executors_load_identical_role_instructions(project):
    run = _new_run(project)
    contractor = _start_assignment(project, run, "product_contract", "custom-contract", executor_type=CONTRACTOR,
                                   agent_id="custom-contractor")
    generic_contractor = _start_assignment(project, run, "product_contract", "generic-contract", executor_type=GENERIC,
                                           agent_id="generic-contractor")
    assert_role_instructions(contractor, CONTRACTOR_INSTRUCTIONS)
    assert generic_contractor["procedures"] == contractor["procedures"]
    _submit(project, run, generic_contractor, _contract_body(run))

    _advance_to_verification(project, run)
    verifier = _start_assignment(project, run, "verification_report", "custom-verdict", executor_type=VERIFIER,
                                 agent_id="custom-verifier")
    generic_verifier = _start_assignment(project, run, "verification_report", "generic-verdict", executor_type=GENERIC,
                                         agent_id="generic-verifier")
    assert_role_instructions(verifier, VERIFIER_INSTRUCTIONS)
    assert generic_verifier["procedures"] == verifier["procedures"]


def test_packaged_acceptance_and_verifier_distinguish_raw_cli_outputs(project):
    run = _new_run(project)
    _register_contract(project, run, GENERIC)
    _advance_to_verification(project, run)
    cases = [
        ("bare", (b"ok", b"ok"), (0, 0), True),
        ("lf", (b"ok\n", b"ok\n"), (0, 0), True),
        ("crlf", (b"ok\r\n", b"ok\r\n"), (0, 0), True),
        ("mixed", (b"ok\n", b"ok\r\n"), (0, 0), False),
        ("extra", (b"ok\n\n", b"ok\n\n"), (0, 0), False),
        ("spaces", (b" ok ", b" ok "), (0, 0), False),
        ("nonzero", (b"ok", b"ok"), (0, 1), False),
    ]
    with ZipFile(project / ARCHIVE) as archive:
        for name, outputs, exit_codes, accepted in cases:
            case = project / "cases" / name
            archive.extractall(case)
            package = case / "fixture_tool"
            (package / "tool.py").write_text(
                "from pathlib import Path\n"
                "import sys\n"
                "calls = Path('.fixture-invocation')\n"
                "index = int(calls.read_text(encoding='utf-8')) if calls.exists() else 0\n"
                "calls.write_text(str(index + 1), encoding='utf-8')\n"
                f"sys.stdout.buffer.write({outputs!r}[index % 2])\n"
                f"sys.exit({exit_codes!r}[index % 2])\n",
                encoding="utf-8",
            )
            tested = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                                    cwd=package, capture_output=True, timeout=30)
            assert tested.returncode == (0 if accepted else 1), (name, tested.stderr)
            assert (package / ".fixture-invocation").read_text(encoding="utf-8") == "2"

            captures = []
            for identifier, output, exit_code in zip(("cli", "legacy-or-open-result"), outputs, exit_codes, strict=True):
                probe = subprocess.run([sys.executable, "tool.py"], cwd=package, capture_output=True, timeout=10)
                assert (probe.stdout, probe.returncode) == (output, exit_code), name
                path = case / f"{identifier}.bin"
                path.write_bytes(probe.stdout)
                captures.append({"id": identifier, "return_code": probe.returncode, "stdout": {"path": path.name}})
            summary = case / "summary.json"
            summary.write_text(json.dumps({"commands": captures}), encoding="utf-8")
            status = "READY" if accepted else "NOT_READY"
            assert f"- Overall assessment: `{status}`" in _verdict(summary), name


def test_ineligible_and_unidentified_verifiers_leave_the_gate_pending(project):
    run = _new_run(project)
    _register_contract(project, run, GENERIC)
    _advance_to_verification(project, run)
    before = snapshot(run)
    for agent_id, invocation, message in [
        (ROOT, "root-reprompt", "Root cannot"),
        ("host-implementer", "new-invocation", "participated"),
        ("host-contractor", "contractor-reuse", "separate host instances"),
        (None, "no-host-identity", "identifiable host executor"),
    ]:
        rejected = _start_assignment(project, run, "verification_report", invocation, executor_type=GENERIC,
                                     agent_id=agent_id, ok=False)
        assert any(message in diagnostic["message"] for diagnostic in rejected["diagnostics"])
    _start_assignment(project, run, "verification_report", "no-dispatch", ok=False)
    assert snapshot(run) == before
    note = run / "30_execution/implementation_notes.md"
    note.write_text("Independent verification pending. The host has no eligible verifier identity.\n", encoding="utf-8")
    assert load(run)["active_artifacts"]["verification_report"] is None
    assert load(run)["control"]["latest_verification_result"] is None
    _transition(project, run, "verification", None, ok=False)
    _transition(project, run, "release", ok=False)
    gates = {gate["id"]: gate["status"] for gate in load(run)["gates"]}
    assert gates["GATE-VERIFICATION"] == "IN_PROGRESS"
    assert gates["GATE-RELEASE"] == "PENDING"


def test_mismatching_return_and_product_write_cannot_activate_report(project):
    run = _new_run(project)
    _register_contract(project, run, GENERIC)
    evidence = _advance_to_verification(project, run)
    body = _verdict(evidence)
    state_path = run / "30_execution/run_state.json"
    before = state_path.read_bytes()
    for field, value in [("agent_id", "other-thread"), ("executor_type", VERIFIER), ("content_sha256", "a" * 64)]:
        assignment = _start_assignment(project, run, "verification_report", field, executor_type=GENERIC,
                                       agent_id="host-verifier")
        rejected = _submit(project, run, assignment, body, return_override={field: value}, ok=False)
        assert any("host return identity" in diagnostic["message"] for diagnostic in rejected["diagnostics"])
        assert state_path.read_bytes() == before
        assert not (run / REPORT).exists()
    assignment = _start_assignment(project, run, "verification_report", "product-edit", executor_type=GENERIC,
                                   agent_id="host-verifier")
    (project / "source/tool.py").write_text("print('unauthorized change')\n", encoding="utf-8")
    rejected = _submit(project, run, assignment, body, ok=False)
    assert "BOUNDARY_VIOLATION" in {item["code"] for item in rejected["diagnostics"]}
    assert state_path.read_bytes() == before
    assert not (run / REPORT).exists()


def test_failed_candidate_is_repaired_and_revalidated_at_new_digest(project):
    run = _new_run(project)
    _register_contract(project, run, GENERIC)
    first_evidence = _advance_to_verification(project, run, stdout=b"ok\n\n")
    first = _start_assignment(project, run, "verification_report", "first-verdict", executor_type=GENERIC,
                              agent_id="host-verifier")
    failed = _submit(project, run, first, _verdict(first_evidence))["data"]["receipt"]
    result = _transition(project, run, "verification", None)["data"]
    assert result["stage_status"] == result["gate_status"] == "FAILED"
    latest = load(run)["control"]["latest_verification_result"]
    assert latest["candidate_binding"]["archive_sha256"] == failed["dispatch"]["candidate_sha256"]
    _transition(project, run, "release", ok=False)

    change = request_change(project, run)
    _transition(project, run, "repair", evidence_ref=change, failure_ref="verification-report@1")
    _participant(project, run, "host-repairer", "repair")
    second_evidence = _candidate(project, run, b"ok\n", "repaired")
    resolve(project, run, change)
    _transition(project, run, "repair", "PASSED")
    _transition(project, run, "verification")

    rejected = _start_assignment(project, run, "verification_report", "repairer-new-invocation", executor_type=GENERIC,
                                 agent_id="host-repairer", ok=False)
    assert any("participated" in diagnostic["message"] for diagnostic in rejected["diagnostics"])
    stale = _start_assignment(project, run, "verification_report", "wrong-candidate", executor_type=GENERIC,
                              agent_id="host-verifier")
    rejected = _submit(project, run, stale, _verdict(first_evidence, version=2), binding=first["required_result_binding"], ok=False)
    assert any("differs from its assignment" in diagnostic["message"] for diagnostic in rejected["diagnostics"])
    assert load(run)["active_artifacts"]["verification_report"]["version"] == 1
    fresh = _start_assignment(project, run, "verification_report", "fresh-verdict", executor_type=GENERIC,
                              agent_id="host-verifier")
    passed = _submit(project, run, fresh, _verdict(second_evidence, version=2))["data"]["receipt"]
    result = _transition(project, run, "verification", None)["data"]
    assert result["stage_status"] == result["gate_status"] == "PASSED"
    assert passed["dispatch"]["candidate_sha256"] == sha256_file(project / ARCHIVE)
    assert passed["dispatch"]["candidate_sha256"] != failed["dispatch"]["candidate_sha256"]
    assert passed["dispatch"]["contract_sha256"] == failed["dispatch"]["contract_sha256"]
    assert load(run)["control"]["host_dispatch"]["participants"]["host-repairer"] == ["repair"]
    round_record, = load(run)["repair"]["rounds"]
    assert round_record["status"] == "COMPLETED"
    assert round_record["result_verification"]["candidate_binding"]["archive_sha256"] == passed["dispatch"]["candidate_sha256"]
    _cli(project, run, "validate-run")


def test_registered_verdict_requires_the_same_product_at_gate(project):
    run = _new_run(project)
    _register_contract(project, run, GENERIC)
    evidence = _advance_to_verification(project, run)
    assignment = _start_assignment(project, run, "verification_report", "verdict", executor_type=GENERIC,
                                   agent_id="host-verifier")
    _submit(project, run, assignment, _verdict(evidence))
    # This excluded file changes the source tree while leaving the inspected ZIP valid.
    source = project / "source/__pycache__/ignored.pyc"
    original = source.read_bytes()
    source.write_bytes(b"changed")
    denied = _transition(project, run, "verification", None, ok=False)
    assert "DISPATCH_CANDIDATE" in {d["code"] for d in denied["diagnostics"]}
    source.write_bytes(original)
    assert _transition(project, run, "verification", None)["data"]["gate_status"] == "PASSED"


def test_product_files_cannot_supply_host_identity(project):
    run = _new_run(project)
    source = project / "source"
    source.mkdir()
    envelope = source / "self-report.json"
    envelope.write_text(json.dumps({
        "run_id": "bd", "role": CONTRACTOR, "invocation_ref": "contract",
        "agent_id": "thread1", "executor_type": GENERIC,
    }), encoding="utf-8")
    rejected = _cli(project, run, "role-boundary", "start", "--role", CONTRACTOR,
                    "--invocation-ref", "contract", "--artifact", "product_contract",
                    "--dispatch-ref", "source/self-report.json", ok=False)
    assert "outside run and product directories" in rejected["diagnostics"][0]["message"]
    assert not (run / "30_execution/sub").exists()
