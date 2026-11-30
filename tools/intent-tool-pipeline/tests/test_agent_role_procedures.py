"""Static checks for role instructions and result transport."""

from __future__ import annotations

import hashlib
import re
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

from pipeline_control.submissions import SUBMISSION_FILES


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_ROOT = REPO_ROOT / ".agents/skills"
ADAPTER_ROOT = SKILL_ROOT / "build-tool-pipeline/references"
ROLES = {
    "product_contract_agent": ("# Product Contract Agent", "40065d57d30718c4f90e4faa2b0704634411747c65ca4bd13527f0565200e6a7"),
    "independent_verifier": ("# Independent Verifier", "4760be163e75ba52b4df3851f196fcb1ac276b6917781955cc9502e7c88d9174"),
}
SHARED_ROLE_SKILLS = {
    "product_contract_agent": "author-product-contract",
    "independent_verifier": "independent-verification",
}


def _role_config(role: str) -> dict:
    return tomllib.loads((REPO_ROOT / ".codex/agents" / f"{role}.toml").read_text(encoding="utf-8"))


def _shared_instructions_ref(role: str) -> Path:
    return Path(".agents/skills") / SHARED_ROLE_SKILLS[role] / "references/role-instructions.md"


def _instructions(role: str) -> str:
    if role in SHARED_ROLE_SKILLS:
        return (REPO_ROOT / _shared_instructions_ref(role)).read_text(encoding="utf-8")
    return _role_config(role)["developer_instructions"]


def _local_links(source: Path, body: str) -> set[tuple[Path, str]]:
    links: set[tuple[Path, str]] = set()
    for link in re.findall(r"\]\(([^)\n]+)\)", body):
        parsed = urlsplit(link)
        if not parsed.scheme and not parsed.netloc:
            target = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source
            links.add((target, unquote(parsed.fragment)))
    return links


@pytest.mark.parametrize("role", SHARED_ROLE_SKILLS)
def test_registered_role_loads_shared_instructions_before_work(role: str) -> None:
    bootstrap = _role_config(role)["developer_instructions"]
    reference = _shared_instructions_ref(role).as_posix()
    normalized = " ".join(bootstrap.split())
    assert (REPO_ROOT / reference).is_file()
    assert reference in normalized
    assert "load-role-assignment --view role" in normalized
    assert "complete" in normalized and "before" in normalized
    assert "ordinary use" in normalized and "relative to the ITP installation root" in normalized
    assert "unavailable" in normalized
    assert "stop" in normalized and "report" in normalized and "parent" in normalized

    shared = _instructions(role)
    paragraphs = [" ".join(paragraph.split()) for paragraph in shared.split("\n\n") if paragraph.strip()]
    assert all(paragraph not in normalized for paragraph in paragraphs)
    assert not re.search(r"^#{1,6} ", bootstrap, flags=re.MULTILINE)


@pytest.mark.parametrize("role", SHARED_ROLE_SKILLS)
def test_role_skill_requires_the_same_shared_instructions_before_work(role: str) -> None:
    shared = REPO_ROOT / _shared_instructions_ref(role)
    skill = shared.parent.parent / "SKILL.md"
    intro = skill.read_text(encoding="utf-8").split("\n## ", 1)[0]
    assert (shared, "") in _local_links(skill, intro)
    assert re.search(r"read and apply .* before", " ".join(intro.split()), re.IGNORECASE)
    assert re.search(r"report .* to the parent", " ".join(intro.split()), re.IGNORECASE)
    assert shared.is_file()


def _section(text: str, heading: str) -> str:
    marker = f"## {heading}\n"
    assert text.count(marker) == 1, f"missing or duplicate procedure section: {heading}"
    return text.split(marker, 1)[1].split("\n## ", 1)[0].strip()


def _subsection(text: str, heading: str) -> str:
    marker = f"### {heading}\n"
    assert text.count(marker) == 1, f"missing or duplicate output branch: {heading}"
    return re.split(r"\n#{1,3} ", text.split(marker, 1)[1], maxsplit=1)[0].strip()


@pytest.mark.parametrize("role", ROLES)
def test_role_semantics_stay_pipeline_independent(role: str) -> None:
    title, expected_digest = ROLES[role]
    instructions = _instructions(role)
    semantic = instructions.split("## Task procedure and return", 1)[0]
    semantic = semantic[semantic.index(title):].strip()
    assert hashlib.sha256(semantic.encode("utf-8")).hexdigest() == expected_digest
    assert not re.search(r"\bpipeline\b|Workflow [AB]|\.agents/|\.codex/|semantic_role_boundary|role-boundary|workspace/", semantic)


@pytest.mark.parametrize("role", ROLES)
def test_exact_result_file_exception_requires_explicit_binding_and_runtime_permission(role: str) -> None:
    instructions = _instructions(role)
    runtime = " ".join(_section(instructions, "Runtime boundary").split())
    assert "one exact new noncanonical file assigned by the parent" in runtime
    assert "procedure identity, current input identities, exact output path and completion conditions" in runtime
    assert "actual runtime permission for that path" in runtime
    assert "An output filename alone or ordinary role selection does not grant write authority" in runtime
    assert "Ordinary/unbound work remains read-only" in runtime
    assert re.search(r"If a binding is missing.*?report the affected work as blocked", runtime)
    assert "silently substitute a body return for a required file submission" in runtime
    assert "Never write canonical artifacts, orchestration state, another role's output, prior submissions, input snapshots" in runtime
    assert "symlink, junction or hard-link aliases" in runtime
    assert "parent owns registration and state changes" in runtime
    assert "permissions are inherited from the parent" in runtime
    assert "do not create a separate operating-system sandbox" in runtime
    procedure = " ".join(_section(instructions, "Task procedure and return").split())
    assert "Ordinary assignments use a task-appropriate response" in procedure
    assert "complete file and a compact reference return" in procedure
    assert "output transport does not alter the semantic judgment" in procedure


def test_result_file_exception_does_not_expand_verifier_evidence_authority() -> None:
    runtime = " ".join(_section(_instructions("independent_verifier"), "Runtime boundary").split())
    assert "Independent evidence exception" in runtime
    assert "evidence directory explicitly authorized by the parent for this task" in runtime
    assert "Without such a directory, perform read-only review unless the exact result-file exception above applies" in runtime
    assert "Do not modify the verification target, its delivered tests, acceptance baseline, existing evidence, canonical report, orchestration state, or governing instructions" in runtime
    assert "Keep generated execution output inside the authorized evidence boundary" in runtime
    assert "restrict evidence writes further, including to one exact file" in runtime


@pytest.mark.parametrize("skill,expected_digest", [
    ("author-product-contract", "45998586a67f876f6260e6cd0c6a734fe15b7cadfc4e7aa963e446bb0e3d02b6"),
    ("independent-verification", "a611ff92c915838f31b684d3fc0261adf5712d9e46495165008740a9daf8654c"),
])
def test_generic_skills_preserve_their_semantic_procedures(skill: str, expected_digest: str) -> None:
    body = (REPO_ROOT / ".agents/skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    semantic = "## Required Inputs" + body.split("## Required Inputs", 1)[1].rstrip()
    assert hashlib.sha256(semantic.encode("utf-8")).hexdigest() == expected_digest


def test_invocation_selects_transport_explicitly_and_consumers_read_registered_bodies() -> None:
    body = (REPO_ROOT / ".agents/skills/build-tool-pipeline/references/invocation.md").read_text(encoding="utf-8")
    selection = " ".join(_section(body, "Select the governed transport").split())
    assert 'Normal initialization selects "1.2"' in selection
    assert 'Control.semantic_role_boundary: "1.1" or "1.2" selects' in selection
    assert 'Explicit `--control-revision 1.0` selects a new legacy run' in selection
    assert "Never infer selection from a role name" in selection
    assert "Do not upgrade an existing run or strip its marker for rollback" in selection
    rows = [line for line in _section(body, "Select the governed transport").splitlines() if line.startswith("| ")]
    ordinary = next(row for row in rows if "Ordinary reusable role" in row)
    legacy = next(row for row in rows if "Governed legacy control" in row)
    selected = next(row for row in rows if "Selected artifact invocation" in row)
    assert "Calling task's useful return format" in ordinary
    assert "Complete semantic body returned to Root" in legacy
    assert "exact start-result submission_path" in selected and "expected digest" in selected
    binding = " ".join(_section(body, "Bind the current task").split())
    for field in ("submission_path", "round_number", "baseline_sha256", "--expected-source-sha256"):
        assert field in binding
    assert "each role reads the authorized original sources and registered upstream bodies" in binding
    assert "downstream consumers read the registered body and its original sources rather than only the compact message" in binding
    assert "Do not routinely re-author or duplicate the specialist judgment" in binding
    ordinary_scope = " ".join(_section(body, "Ordinary work and other procedures").split())
    assert "No build request, run state, REQ/ACC vocabulary, release package or repository adapter is required solely" in ordinary_scope


@pytest.mark.parametrize("adapter", ["contract-adapter.md", "verification-adapter.md"])
def test_output_adapters_preserve_legacy_complete_body_and_selected_compact_identity(adapter: str) -> None:
    path = ADAPTER_ROOT / adapter
    text = path.read_text(encoding="utf-8")
    selected = " ".join(_subsection(text, "Selected compact return").split()).replace("`", "")
    legacy = " ".join(_subsection(text, "Legacy full-body return").split()).replace("`", "")
    assert "1.1" in selected and "1.2" in selected
    assert all(field in selected for field in ("actual", "path", "artifact ID/version", "SHA-256", "invocation", "inputs read", "evidence references"))
    assert "complete" in legacy and "body" in legacy
    if adapter == "contract-adapter.md":
        assert "complete YAML body" in legacy
        assert "reads the registered contract before implementing it" in selected
    else:
        assert "UNVERIFIED" in legacy
    assert "canonical" in legacy and ("do not claim" in legacy.lower() or "do not write" in legacy.lower())
    assert (ADAPTER_ROOT / "invocation.md", "") in _local_links(path, text)


def test_selected_gate_recipe_matches_runtime_assignment_and_expected_digest_interface() -> None:
    text = (REPO_ROOT / ".agents/skills/build-tool-pipeline/references/gate-map.md").read_text(encoding="utf-8")
    selected = _section(text, "Selected artifact submission and registration")
    rows = {}
    for line in selected.splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 2 and cells[0] in SUBMISSION_FILES:
            rows[cells[0]] = cells[1]
    assert rows == {key: f"30_execution/sub/<audit-id>/{filename}" for key, filename in SUBMISSION_FILES.items()}
    start = next(line for line in selected.splitlines() if "pipeline_ops.py" in line and "role-boundary start" in line)
    finalize = next(line for line in selected.splitlines() if "pipeline_ops.py" in line and "finalize-semantic-return" in line)
    assert all(flag in start for flag in ("--artifact", "--input-ref", "--invocation-ref"))
    assert all(flag in finalize for flag in ("--baseline-sha256", "--source <exact-start-result-submission-path>", "--expected-source-sha256"))
    normalized = " ".join(selected.split())
    assert "A TOML edit or earlier agent does not prove reload" in normalized
    assert "same selected procedure for both executor types" in normalized
    assert "`--dispatch-ref` at start and `--return-ref` at finalization" in normalized
    assert "actual registered contract or report and original sources" in normalized
    assert "Historical replay may return is_current false; never reactivate old bytes" in normalized


def test_contractor_evaluates_supplied_handoffs_against_original_sources() -> None:
    principles = " ".join(_section(_instructions("product_contract_agent"), "Contract Principles").split())
    assert "Compare material proposals in a supplied handoff with the original authorized sources" in principles
    assert "pass the proposed checks while failing to meet the user's goal" in principles
    assert "You own binding behavioral requirements and checkable acceptance" in principles
    assert "Root coordinates missing evidence and user decisions" in principles


def test_threshold_review_is_exact_process_evidence_and_cannot_authorize_itself() -> None:
    text = (ADAPTER_ROOT / "verification-adapter.md").read_text(encoding="utf-8")
    threshold = _section(text, "Selected threshold process review")
    review = " ".join(threshold.split()).replace("`", "")
    assert "--review-event <BB-ID>, mutually exclusive with --artifact" in review
    assert "40_verification/probes/<audit-id>/round-review.json" in review
    assert "write scope covers only the review file" in review
    assert "finishes the boundary audit" in review
    assert all(recommendation in review for recommendation in ("STOP", "REQUEST_USER_DECISION", "BOUNDED_CONTINUATION"))
    allowance = next(line for line in threshold.splitlines() if line.startswith("| `additional_rounds` |"))
    assert "positive finite integer" in allowance
    assert "boundary PASS before presenting" in review
    assert "reviewer's authority ends at the recommendation" in review
    assert "actual affirmative user response to the exact allowance and approach" in review
