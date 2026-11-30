from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

from pipeline_control.validation import validate_run_directory
from test_agent_role_procedures import _local_links, _section, _subsection


ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parents[1]
SKILL_ROOT = REPO_ROOT / ".agents" / "skills" / "build-tool-pipeline"
MINOR_SKILL_ROOT = REPO_ROOT / ".agents" / "skills" / "minor-tool-revision"
INITIALIZER = SKILL_ROOT / "scripts" / "initialize_run.py"


def _request(timestamp: str = "2026-08-17T00:00:00+09:00") -> dict:
    return {
        "schema_version": "1.0",
        "artifact": {
            "artifact_id": "build-request",
            "version": 1,
            "lifecycle_status": "ACTIVE",
            "owner_role": "root_codex",
            "created_at": timestamp,
            "updated_at": timestamp,
        },
        "project": {
            "project_id": "phase5-skill-test",
            "name": "Phase 5 Skill Test",
            "request_kind": "NEW_PRODUCT",
            "summary": "Exercise the orchestration skill initializer and gate stop behavior.",
        },
        "requested_outcome": {
            "objective": "Create an isolated deterministic workflow fixture.",
            "deliverables": ["source", "tests", "README", "example", "release package"],
            "success_summary": "The fixed run is valid and invalid advancement is rejected.",
        },
        "source_context": [
            {
                "source_id": "SRC-001",
                "type": "FILE",
                "path": "request.yaml",
                "authority": "USER_PROVIDED",
                "description": "Controlled Phase 5 integration fixture.",
            }
        ],
        "build_profile": {
            "profile_id": "default_tool_profile",
            "path": "workspace/build_profiles/default_tool_profile.yaml",
        },
        "target": {
            "repository_path": "codex_workspace/phase5-skill-test",
            "output_path": "deliverables/phase5-skill-test.zip",
        },
        "constraints": ["Do not modify framework implementation files."],
        "user_decisions": [
            {
                "id": "DEC-001",
                "statement": "Use an isolated fixture.",
                "rationale": "Keep the test reversible.",
                "owner": "user",
                "status": "APPROVED",
                "source_ref": "SRC-001",
                "impact": "Constrains test paths.",
            }
        ],
        "assumptions": [],
        "blockers": [],
        "handoff": {
            "readiness": "PASS",
            "next_stage": "contract",
            "required_inputs": ["build-request"],
            "rationale": "The fixture is explicit enough for deterministic initialization.",
        },
    }


def test_skill_routes_each_stage_to_its_procedure() -> None:
    skill_path = SKILL_ROOT / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8")
    gate = SKILL_ROOT / "references/gate-map.md"
    references = gate.parent
    metadata = yaml.safe_load((SKILL_ROOT / "agents/openai.yaml").read_text(encoding="utf-8"))

    assert yaml.safe_load(skill.split("---", 2)[1])["name"] == "build-tool-pipeline"
    assert "$build-tool-pipeline" in metadata["interface"]["default_prompt"]
    assert "TODO" not in skill
    stages = {
        "Start or resume": {(ROOT / "AGENTS.md", ""), (gate, "resume-validation")},
        "Intake": {
            (gate, "select-a-request-mode"),
            (gate, "initialize-and-validate-intake"),
            (gate, "pass-intake-and-enter-contract"),
            (gate, "exact-baseline-revision"),
            (gate, "carry-forward-unverified-local-deltas"),
        },
        "Contract": {
            (references / "contract-adapter.md", ""),
            (gate, "pass-contract-and-enter-repository-analysis"),
        },
        "Repository analysis and implementation": {
            (gate, "pass-repository-analysis-and-enter-implementation"),
            (gate, "run-tests-and-pass-implementation"),
            (gate, "package-and-inspect-the-candidate"),
            (gate, "prepare-verification-evidence"),
        },
        "Verification": {
            (references / "verification-adapter.md", ""),
            (gate, "produce-the-report-then-set-verification-status"),
        },
        "Repair or reassessment": {
            (gate, "reserve-before-modification-complete-after-the-fresh-verdict"),
            (gate, "recover-evidence-with-the-subject-unchanged"),
            (gate, "stop-at-exhaustion-and-review-the-process"),
            (gate, "obtain-and-retain-the-actual-user-decision"),
            (gate, "repair-an-eligible-failure"),
            (gate, "reassess-a-prior-pass-before-completed-release"),
        },
        "Release": {
            (gate, "release-sequence"),
            (references / "completion-report.md", ""),
        },
    }
    positions = [skill.index(f"\n## {heading}\n") for heading in stages]
    assert positions == sorted(positions)
    for heading, targets in stages.items():
        assert targets <= _local_links(skill_path, _section(skill, heading)), heading
    startup_links = _local_links(skill_path, _section(skill, "Start or resume"))
    for stage in list(stages)[1:]:
        assert (skill_path, stage.lower().replace(" ", "-")) in startup_links
    invocation_links = _local_links(skill_path, _subsection(skill, "Invoke a governed role"))
    assert {
        (gate, "semantic-invocation-boundary"),
        (gate, "legacy-semantic-invocation"),
        (gate, "assign-one-complete-artifact"),
        (gate, "register-actual-bytes-and-consume-the-registered-artifact"),
        (references / "assignment-entry.md", ""),
    } <= invocation_links
    for target, fragment in _local_links(skill_path, skill):
        assert target.is_file(), target
        if fragment:
            headings = re.findall(r"^#{1,6} +(.+)$", target.read_text(encoding="utf-8"), re.MULTILINE)
            anchors = {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}
            assert fragment in anchors, f"{target}#{fragment}"


def test_current_stage_guidance_preserves_required_ownership_and_evidence() -> None:
    skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    routing = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    governance = " ".join(_section(skill, "Own decisions and protect independence").split())
    assert all(term in governance for term in ("user-reserved choice", "evidence", "consequences", "blocker"))
    assert "ask the user" in governance
    assert "research and new objectives" in governance
    startup = _section(skill, "Start or resume")
    assert all(term in startup for term in ("run_state.json", "validate-run", "update-state", "required_approvals"))
    assert "stage and gate both pass" in startup

    intake = _section(skill, "Intake")
    assert all(term in intake for term in ("handoff.next_stage: contract", "source_context", "build_request.yaml"))
    contract = _section(skill, "Contract")
    assert all(term in contract for term in ("product_contract_agent", "product_contract.yaml", "validate-contract"))
    implementation = _section(skill, "Repository analysis and implementation")
    assert all(term in implementation for term in ("AGENT_DECIDED", "RED", "GREEN", "cohesive boundaries"))
    verification = _section(skill, "Verification")
    assert all(term in verification for term in ("independent_verifier", "verification_report.md", "READY", "PASS"))

    assert "$build-tool-pipeline" in routing
    module_policy = _subsection(routing, "Module Responsibility and Boundaries")
    assert "three or more independently changing concerns" in " ".join(module_policy.split())
    assert "do not split files solely to satisfy a line-count target" in " ".join(module_policy.split())


def test_gate_map_preserves_candidate_and_registration_order() -> None:
    gate = (SKILL_ROOT / "references/gate-map.md").read_text(encoding="utf-8")
    completion = (SKILL_ROOT / "references/completion-report.md").read_text(encoding="utf-8")
    command_order = (
        "run-tests-and-pass-implementation",
        "package-and-inspect-the-candidate",
        "prepare-verification-evidence",
        "produce-the-report-then-set-verification-status",
    )
    headings = {
        re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-"): heading
        for heading in re.findall(r"^### (.+)$", gate, re.MULTILINE)
    }
    positions = [gate.index(f"### {headings[anchor]}\n") for anchor in command_order]
    assert positions == sorted(positions)
    run_tests, package, prepare, verdict = [_subsection(gate, headings[anchor]) for anchor in command_order]
    assert "run-tests" in run_tests and "--attempt-id" in run_tests
    assert all(term in package for term in ("package", "--inspect", "inspect-package", "PENDING"))
    assert "prepare-verification" in prepare
    assert all(term in verdict for term in ("--to-stage verification", "--from-verifier", "IN_PROGRESS"))
    assert "--stage-status IN_PROGRESS" in verdict
    assert verdict.index("--stage-status IN_PROGRESS") < verdict.index("finalize-semantic-return")
    assert verdict.index("finalize-semantic-return") < verdict.index("--from-verifier")
    assert gate.index("pipeline_ops.py --format json role-boundary start") < gate.index(
        "pipeline_ops.py --format json finalize-semantic-return"
    )
    assert "persist-artifact" in gate and "role-boundary finish" in gate
    contract = _subsection(gate, "Pass contract and enter repository analysis")
    assert "validate-contract" in contract
    assert "current verifier report or a future final release-gate decision" in " ".join(contract.split())
    assert "without rebuilding the archive" in _section(gate, "Release Sequence")
    assert "DELIVERED_AWAITING_USER_APPROVAL" in completion
    assert "## User Approval" in completion


def test_active_delivery_guidance_contains_only_current_procedures() -> None:
    current_skills = [
        SKILL_ROOT / "SKILL.md",
        SKILL_ROOT.parent / "author-product-contract/SKILL.md",
        SKILL_ROOT.parent / "independent-verification/SKILL.md",
        SKILL_ROOT.parent / "intent-tool-pipeline/SKILL.md",
    ]
    delivery_guidance = [*current_skills, *sorted((SKILL_ROOT / "references").glob("*.md"))]
    obsolete = re.compile(r"\b(?:workflow [ab]|a/b|intent.realization|problem[-_]frame)\b", re.IGNORECASE)
    for path in delivery_guidance:
        body = path.read_text(encoding="utf-8")
        assert not obsolete.search(body), path
        assert "## Revision History" not in body, path


def test_intake_guidance_preserves_exact_revision_eligibility() -> None:
    gate = (SKILL_ROOT / "references/gate-map.md").read_text(encoding="utf-8")
    request_mode = _subsection(gate, "Select a request mode")
    baseline = _subsection(gate, "Exact-baseline revision")
    contract = _subsection(gate, "Pass contract and enter repository analysis")
    resume = _section(gate, "Resume Validation")
    assert "project.request_kind: NEW_PRODUCT" in request_mode
    assert "SUPERSEDED_CONTEXT" in request_mode and "prose migration" in request_mode
    for identity in (
        "project.request_kind: REVISION",
        "revision_of",
        "archive_sha256",
        "product_contract_ref",
        "product_contract_sha256",
        "verification_report_ref",
        "verification_report_sha256",
        "delta_request",
        "scope_classification: BOUNDED",
        "requested_changes",
        "explicit_non_changes",
        "feedback_evidence",
        "FRESH_REQUIRED",
        "READY",
        "PASS",
    ):
        assert identity in baseline
    assert "complete captured candidate binding" in " ".join(baseline.split())
    assert "revision_control" in contract
    assert "REVISION_BASELINE_DRIFT" in resume


def test_candidate_evidence_guidance_distinguishes_harness_from_verifier_judgment() -> None:
    gate = (SKILL_ROOT / "references/gate-map.md").read_text(encoding="utf-8")
    completion = (SKILL_ROOT / "references/completion-report.md").read_text(encoding="utf-8")
    prepare = _subsection(gate, "Prepare verification evidence")
    verifier = " ".join(_subsection(gate, "Produce the report, then set verification status").split())

    assert "30_execution/test_attempts/<attempt-id>/test_results.json" in _section(gate, "Global Rules")
    for term in (
        "--contract",
        "--manifest",
        "--inspection",
        "--archive",
        "--attempt-id",
        "data.extraction_count: 1",
        "data.cleanup_status: PASS",
        "python_audit_status: PASS",
        "independent_verifier_judgment: NOT_PERFORMED",
        "null current verification report",
        "already active verification report",
    ):
        assert term in prepare
    assert "repeat every required command" in " ".join(prepare.split())
    assert "Verifier supplies independent judgment" in prepare
    assert "Legacy verification permits focused probes under `40_verification/probes/**`" in verifier
    assert "its assigned `40_verification/probes/<audit-id>/` directory" in verifier
    assert "validate-run` while verification remains `IN_PROGRESS`" in verifier
    assert "active_artifacts.verification_report` is null or points to a missing file" in verifier
    assert "exact `candidate_binding`" in _section(gate, "Release Sequence")
    assert "role-boundary finish` plus `persist-artifact` remains available only for migration-compatible" in gate

    for evidence in (
        "verification-harness plan/attempt/summary paths and hashes",
        "cleanup path/status and retained-scratch flag",
        "independent_verifier_judgment: NOT_PERFORMED",
        "additional verifier-owned probe locations",
        "exact release candidate binding captured at verification PASS",
        "not an OS sandbox",
        "requires `FRESH_REQUIRED` handling",
    ):
        assert evidence in completion


def test_selected_round_procedure_preserves_legacy_limit_and_requires_audited_user_continuation() -> None:
    skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    gate = (SKILL_ROOT / "references/gate-map.md").read_text(encoding="utf-8")
    repair = _section(skill, "Repair or reassessment")
    assert "REPAIR_LIMIT_EXHAUSTED" in repair
    assert "maximum is `2`" in _subsection(gate, "Repair an eligible failure")
    selected = _section(gate, "Selected four-round modification and threshold review")
    normalized = " ".join(selected.split())
    assert "repair.active_attempt counts rounds started" in normalized
    assert "initial allowance is four" in normalized
    assert "Initial terminal verification records latest_verification_result with count zero" in normalized
    assert "in-progress fourth round may finish" in normalized
    assert "before reserving round five" in normalized
    reservation = _subsection(gate, "Reserve before modification; complete after the fresh verdict")
    reserve = next(line for line in reservation.splitlines() if "pipeline_ops.py" in line and "update-state" in line)
    assert all(flag in reserve for flag in ("--to-stage repair", "--failure-ref verification-report@", "--evidence-ref <BB-ID>"))
    assert "fresh round-bound terminal report" in normalized
    recovery = " ".join(_subsection(gate, "Recover evidence with the subject unchanged").split())
    for term in (
        "known unchanged contract/archive/source",
        "two null values are not equality",
        "EVIDENCE_GAP",
        "EVIDENCE_ADDED",
        "EVIDENCE_CHANGED",
        "fresh Verifier assignment",
    ):
        assert term in recovery
    # Review completion precedes a decision; a recommendation alone grants no
    # allowance and none of these procedure controls relaxes product gates.
    assert selected.index("--review-event") < selected.index("role-boundary finish") < selected.index("--action resolve")
    assert "actual response" in normalized and "positive finite additional_rounds" in normalized
    assert "recommendation or general approval of framework work is not approval" in normalized
    assert "Exact duplicate resolution returns the original outcome without another increment" in normalized
    assert "No allowance waives requirement coverage, tests, candidate or release gates" in normalized


def test_minor_revision_skill_preserves_future_pipeline_delta_boundary() -> None:
    minor = (MINOR_SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    metadata = (MINOR_SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
    gate = (SKILL_ROOT / "references/gate-map.md").read_text(encoding="utf-8")

    assert "TODO" not in minor
    assert "name: minor-tool-revision" in minor
    assert "PRE_EXISTING_DELTA_NOT_VERIFIED_BASELINE" in minor
    assert "exact baseline archive" in minor
    assert "FRESH_REQUIRED" in minor
    assert "independently verify the combined current behavior" in minor
    assert "$minor-tool-revision" in metadata
    carry_forward = _subsection(gate, "Carry forward unverified local deltas")
    for term in (
        "PRE_EXISTING_DELTA_NOT_VERIFIED_BASELINE",
        "cumulative changes",
        "Local delivery record:",
        "source_context",
        "Only an eligible governed release can supply the baseline",
    ):
        assert term in carry_forward


def test_explicit_legacy_initializer_creates_valid_run_and_refuses_overwrite(tmp_path: Path) -> None:
    request_path = tmp_path / "request.yaml"
    request_path.write_text(yaml.safe_dump(_request(), sort_keys=False), encoding="utf-8")
    command = [
        sys.executable,
        str(INITIALIZER),
        "--project-root",
        str(tmp_path),
        "--request",
        "request.yaml",
        "--control-revision",
        "1.0",
        "--timestamp",
        "2026-08-17T00:00:00+09:00",
        "--format",
        "json",
    ]

    first = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    assert first.returncode == 0, first.stderr or first.stdout
    payload = json.loads(first.stdout)
    assert payload["ok"] is True
    assert payload["data"]["repair_maximum_attempts"] == 2

    run_dir = tmp_path / "workspace" / "build_runs" / "phase5-skill-test"
    assert validate_run_directory(tmp_path, run_dir).ok
    state = json.loads((run_dir / "30_execution" / "run_state.json").read_text(encoding="utf-8"))
    assert state["schema_version"] == "1.1"
    assert state["control"] == {
        "semantic_role_boundary": "1.0",
        "verification_validation_identity": None,
    }
    assert state["run"]["current_stage"] == "intake"
    assert "problem_frame" not in state["active_artifacts"]
    assert all(stage["id"] != "framing" for stage in state["stages"])
    assert not (run_dir / "10_framing").exists()
    assert state["repair"] == {
        "active_attempt": 0,
        "maximum_attempts": 2,
        "last_failure_ref": None,
    }

    state_before = (run_dir / "30_execution" / "run_state.json").read_bytes()
    second = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    assert second.returncode == 1
    assert json.loads(second.stdout)["diagnostics"][0]["code"] == "RUN_EXISTS"
    assert (run_dir / "30_execution" / "run_state.json").read_bytes() == state_before


def test_invalid_gate_advancement_stops_without_state_change(tmp_path: Path) -> None:
    request_path = tmp_path / "request.yaml"
    request_path.write_text(yaml.safe_dump(_request(), sort_keys=False), encoding="utf-8")
    initialized = subprocess.run(
        [
            sys.executable,
            str(INITIALIZER),
            "--project-root",
            str(tmp_path),
            "--request",
            "request.yaml",
            "--format",
            "json",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert initialized.returncode == 0, initialized.stderr or initialized.stdout

    state_path = tmp_path / "workspace" / "build_runs" / "phase5-skill-test" / "30_execution" / "run_state.json"
    before = state_path.read_bytes()
    transition = subprocess.run(
        [
            sys.executable,
            str(ROOT / "pipeline_ops.py"),
            "--project-root",
            str(tmp_path),
            "--format",
            "json",
            "update-state",
            "--run-dir",
            "workspace/build_runs/phase5-skill-test",
            "--to-stage",
            "contract",
            "--stage-status",
            "IN_PROGRESS",
            "--gate-status",
            "IN_PROGRESS",
            "--rationale",
            "Attempt to skip the intake gate.",
            "--next-action",
            "This transition must be rejected.",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert transition.returncode == 1
    payload = json.loads(transition.stdout)
    assert payload["ok"] is False
    assert any(item["code"] == "TRANSITION_PRECONDITION" for item in payload["diagnostics"])
    assert state_path.read_bytes() == before


def test_initializer_help_is_available() -> None:
    result = subprocess.run(
        [sys.executable, str(INITIALIZER), "--help"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0
    assert "--project-root" in result.stdout
    assert "--request" in result.stdout
