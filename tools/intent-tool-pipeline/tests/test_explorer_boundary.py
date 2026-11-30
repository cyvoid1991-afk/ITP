"""Public CLI coverage for read-only explorer audits on control 1.2."""

import json

import pytest
import yaml

from pipeline_control.io_utils import sha256_file
from test_agent_control import _request_source
from test_agent_rollout import INITIALIZER, REPO, _cli, _json_process
from test_pipeline_gates import _current_contract


@pytest.fixture
def project_run(tmp_path_factory):
    project = tmp_path_factory.mktemp("expl")
    initialized = _json_process([
        REPO / INITIALIZER, "--project-root", project, "--request", _request_source(project),
        "--control-revision", "1.2", "--format", "json",
    ], cwd=project)
    assert initialized["data"]["control_revision"] == "1.2"
    return project, project / initialized["data"]["run_dir"]


def _boundary(project, run, action, role, *options, ok=True):
    return _cli(REPO, project, "role-boundary", action, "--run-dir", run,
                "--role", role, "--invocation-ref", "cli-check", *options, ok=ok)


def test_explorer_starts_and_finishes_without_an_assignment(project_run):
    project, run = project_run
    started = _boundary(project, run, "start", "explorer")["data"]
    baseline = json.loads((project / started["baseline_path"]).read_bytes())
    assert baseline["control_revision"] == "1.2"
    assert {"submission", "round_review", "procedure_binding"}.isdisjoint(baseline)
    assert started["allowed_write_roots"] == []
    assert started["path_policy"]["allowed_durable_files"] == []

    load = _cli(REPO, project, "load-role-assignment", "--run-dir", run, "--role", "explorer",
                "--invocation-ref", "cli-check", "--baseline-sha256", started["baseline_sha256"], ok=False)
    assert [item["code"] for item in load["diagnostics"]] == ["PROCEDURE_ASSIGNMENT"]
    finished = _boundary(project, run, "finish", "explorer",
                         "--baseline-sha256", started["baseline_sha256"])["data"]
    assert finished["status"] == "PASS"
    assert finished["unauthorized_mutation_count"] == 0
    evidence = json.loads((project / finished["evidence_ref"]).read_bytes())
    assert evidence["baseline_sha256"] == started["baseline_sha256"]
    assert evidence["mutations"] == []


def test_explorer_audit_rejects_protected_state_edit(project_run):
    project, run = project_run
    started = _boundary(project, run, "start", "explorer")["data"]
    state = run / "30_execution/run_state.json"
    prior = state.read_bytes()
    state.write_bytes(prior + b"\n")

    finished = _boundary(project, run, "finish", "explorer",
                         "--baseline-sha256", started["baseline_sha256"], ok=False)
    assert [item["code"] for item in finished["diagnostics"]] == ["BOUNDARY_VIOLATION"]
    assert finished["data"]["status"] == "BOUNDARY_VIOLATION"
    assert finished["data"]["run_state_restored"] is True
    evidence = json.loads((project / finished["data"]["evidence_ref"]).read_bytes())
    assert [(item["path"], item["operation"]) for item in evidence["unauthorized_mutations"]] == [
        ("30_execution/run_state.json", "modify"),
    ]
    assert state.read_bytes() == prior


@pytest.mark.parametrize("options", [
    ("--artifact", "product_contract"),
    ("--review-event", "threshold"),
    ("--input-ref", "request.yaml"),
])
def test_explorer_rejects_assignment_options_without_allocation(project_run, options):
    project, run = project_run
    before = set(run.rglob("*"))
    rejected = _boundary(project, run, "start", "explorer", *options, ok=False)
    assert [item["code"] for item in rejected["diagnostics"]] == ["BOUNDARY_START"]
    assert "explorer" in rejected["diagnostics"][0]["message"]
    assert set(run.rglob("*")) == before


def test_governed_contract_keeps_exact_owner_and_result_binding(project_run):
    project, run = project_run
    owner = "product_contract_agent"
    artifact = ("--artifact", "product_contract")
    assert _boundary(project, run, "start", owner, ok=False)["data"] == {}
    wrong_owner = _boundary(project, run, "start", "independent_verifier", *artifact, ok=False)
    assert [item["code"] for item in wrong_owner["diagnostics"]] == ["BOUNDARY_START"]
    assert "role/control differs from the workflow registry" in wrong_owner["diagnostics"][0]["message"]

    started = _boundary(project, run, "start", owner, *artifact)["data"]
    identity = ("--run-dir", run, "--role", owner, "--invocation-ref", "cli-check",
                "--baseline-sha256", started["baseline_sha256"])
    assignment = _cli(REPO, project, "load-role-assignment", *identity)["data"]
    assert assignment["procedure_binding"]["workflow"] == "B"
    required = assignment["required_result_binding"]
    assert required["control_revision"] == "1.2"
    assert required["assignment_sha256"] == started["baseline_sha256"]

    source = project / started["submission_path"]
    contract = _current_contract(run)
    source.write_text(yaml.safe_dump(contract), encoding="utf-8")
    finalize = ("finalize-semantic-return", *identity, *artifact, "--source", source)
    rejected = _cli(REPO, project, *finalize, "--expected-source-sha256", sha256_file(source), ok=False)
    assert "result procedure_binding is missing" in rejected["diagnostics"][0]["message"]
    assert not (run / "20_contract/product_contract.yaml").exists()

    contract["procedure_binding"] = required
    source.write_text(yaml.safe_dump(contract), encoding="utf-8")
    accepted = _cli(REPO, project, *finalize, "--expected-source-sha256", sha256_file(source))
    assert accepted["data"]["receipt"]["procedure_binding"] == required
