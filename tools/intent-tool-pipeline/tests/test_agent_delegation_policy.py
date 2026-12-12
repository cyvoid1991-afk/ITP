from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest

from test_agent_role_procedures import ADAPTER_ROOT, SKILL_ROOT, _instructions, _local_links, _section, _subsection


ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parents[1]
CUSTOM_AGENT_FILES = (
    "collaborative_intent_shaping_agent.toml",
    "product_contract_agent.toml",
    "independent_verifier.toml",
)


def _load_toml(path: Path) -> dict:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def _normalized(text: str) -> str:
    return " ".join(text.split())


def test_role_presets_are_editable_and_packaged() -> None:
    presets = json.loads((REPO_ROOT / "role-presets.json").read_text())
    assert {"codex", "claude-code"} <= presets.keys()
    for roles in presets.values():
        for role in ("contractor", "verifier"):
            for field in ("model", "effort"):
                value = roles[role][field]
                assert isinstance(value, str) and value.strip()
        for role in ("subagent", "worker", "explorer"):
            options = roles[role]
            assert isinstance(options, list) and options
            for option in options:
                assert all(isinstance(option[key], str) and option[key].strip()
                           for key in ("model", "effort"))
    for role in ("subagent", "worker", "explorer"):
        options = presets["codex"][role]
        assert {(option["model"], option["effort"]) for option in options} == {
            ("gpt-6.2-sol", "high"),
            ("gpt-6.3-astra", "medium"),
            ("gpt-6.3-astra", "high"),
        }
    for profile in ("itp", "public"):
        inventory = ROOT / "packaging" / profile / "include-list.json"
        assert "role-presets.json" in json.loads(inventory.read_text())


def test_root_is_enabled_and_semantic_roles_are_disabled() -> None:
    root_config = _load_toml(REPO_ROOT / ".codex" / "config.toml")
    assert root_config["agents"] == {
        "enabled": True,
        "max_concurrent_threads_per_session": 3,
        "default_subagent_model": "gpt-6.2-sol",
        "default_subagent_reasoning_effort": "high",
    }

    for filename in CUSTOM_AGENT_FILES:
        agent_config = _load_toml(REPO_ROOT / ".codex" / "agents" / filename)
        assert agent_config["agents"]["enabled"] is False
        instruction = _instructions(Path(filename).stem)
        assert "Delegation: prohibited" in instruction
        assert "Do not spawn" in instruction


@pytest.mark.parametrize(
    ("agent", "preset", "effort"),
    [
        ("collaborative_intent_shaping_agent", None, "high"),
        ("product_contract_agent", "contractor", "high"),
        ("independent_verifier", "verifier", "medium"),
    ],
)
def test_custom_agent_settings_and_dispatch_presets(
    agent: str, preset: str | None, effort: str
) -> None:
    config = _load_toml(REPO_ROOT / ".codex" / "agents" / f"{agent}.toml")
    assert config["model"] == "gpt-6.3-astra"
    assert config["model_reasoning_effort"] == effort
    if preset is not None:
        codex = json.loads((REPO_ROOT / "role-presets.json").read_text())["codex"]
        assert codex[preset] == {"model": config["model"], "effort": effort}


def test_root_controlled_delegation_policy_is_explicit() -> None:
    repository = ROOT / "AGENTS.md"
    policy = REPO_ROOT / ".agents/delegation-policy.md"
    skill = ADAPTER_ROOT.parent / "SKILL.md"
    repository_rules = repository.read_text(encoding="utf-8")
    shared_policy = policy.read_text(encoding="utf-8")
    pipeline_skill = skill.read_text(encoding="utf-8")

    assert "Root Codex owns top-level delegation" in repository_rules
    assert (policy, "") in _local_links(repository, repository_rules)
    ownership = _normalized(_section(pipeline_skill, "Own decisions and protect independence"))
    assert "Root owns" in ownership and "top-level delegation" in ownership
    assert "Semantic executors may never delegate" in ownership
    assert "Built-in workers and explorers retain the host's delegation authority" in ownership
    implementation = _section(pipeline_skill, "Repository analysis and implementation")
    assert (policy, "governed-implementation") in _local_links(skill, implementation)

    workers = _normalized(_section(shared_policy, "Built-in Workers"))
    assert "role-presets.json" in workers
    assert "without requesting approval" in workers
    assert 'fork_turns="none"' in workers and "exclusive file ownership" in workers
    delegation = _normalized(_section(shared_policy, "Governed Implementation"))
    for requirement in (
        "After contract readiness and before product edits",
        "live agent inventory",
        "exclusive files and isolated workspace",
        "observable integration result",
        "Continue the complementary Root task while the worker is active",
    ):
        assert requirement in delegation


def test_obsolete_role_and_skill_files_are_absent() -> None:
    for role in ("collaborative_intent_framing_agent", "intent_realizer", "problem_framer",
                 "product_intake_consultant", "theoretical_analysis_agent"):
        assert not (REPO_ROOT / ".codex/agents" / f"{role}.toml").exists()
        assert not (REPO_ROOT / ".codex/retired" / f"{role}.toml").exists()
    assert not (REPO_ROOT / ".codex/retired/manifest.json").exists()
    assert not (REPO_ROOT / ".agents/skills/intent-realization/SKILL.md").exists()
    assert not (REPO_ROOT / ".agents/retired/intent-realization/SKILL.md").exists()
    assert not (ADAPTER_ROOT / "framing-adapter.md").exists()


def test_problem_framing_skill_is_absent() -> None:
    for directory in (".agents", ".claude"):
        assert not (REPO_ROOT / directory / "skills/problem-framing").exists()


def test_product_contract_adapter_preserves_exact_revision_rules() -> None:
    contract = (ADAPTER_ROOT / "contract-adapter.md").read_text(encoding="utf-8")
    revision = _normalized(_section(contract, "Exact Bounded-Revision Control")).replace("`", "")
    for rule in (
        "complete current contract",
        "revision_control",
        "mode: DELTA",
        "baseline_bundle_sha256",
        "full requirement",
        "full linked acceptance",
        "shared acceptance",
        "impact_map",
        "ALL_APPLICABLE_REQUIREMENTS",
        "FRESH_REQUIRED",
    ):
        assert rule in revision


def test_independent_verifier_scopes_legacy_body_and_selected_file_transport() -> None:
    instructions = (ADAPTER_ROOT / 'verification-adapter.md').read_text(encoding='utf-8')
    product = _normalized(_section(instructions, "Product verification")).replace("`", "")

    for required_input in (
        "product_contract.yaml",
        "release manifest",
        "package inspection",
        "release archive",
        "verifier-harness attempt",
        "cleanup evidence",
    ):
        assert required_input in product
    legacy = _normalized(_subsection(instructions, "Legacy full-body return")).replace("`", "")
    selected = _normalized(_subsection(instructions, "Selected compact return")).replace("`", "")
    assert "returns the complete report body even for NOT_READY or UNVERIFIED" in legacy
    assert "Do not write the canonical report" in legacy
    assert "complete the assigned report even for NOT_READY or UNVERIFIED" in selected
    assert "actual path, artifact ID/version, content SHA-256, invocation" in selected
    assert "Root registers those bytes without changing the verdict" in selected
    assert "Root owns registration, canonical activation and state transitions" in product
    assert "canonical report, framework and run state read-only" in product
    assert "execute existing tests without editing them" in product
    assert "exact assigned report" in product
    assert "40_verification/probes/<audit-id>/" in product
    assert "Judge each requirement independently" in product
    assert "implementation team applies repairs" in product


@pytest.mark.parametrize('filename', CUSTOM_AGENT_FILES)
def test_reusable_role_has_no_fixed_pipeline_dependency(filename: str) -> None:
    """Static policy guard; behavioral evaluations are recorded separately."""
    config = _load_toml(REPO_ROOT / '.codex' / 'agents' / filename)
    instruction = _instructions(Path(filename).stem)
    for pipeline_marker in (
        'Native Runtime Procedure', 'Required workflow skill', 'Workflow A',
        'Workflow B', 'build_request.yaml', 'problem_frame.md',
        'product_contract.yaml', 'verification_report.md', 'FRESH_REQUIRED',
        '40_verification/', 'workspace/build_runs/', 'baseline_bundle_sha256',
    ):
        assert pipeline_marker not in instruction
    assert 'No particular workflow is mandatory solely because this role was selected.' in instruction
    assert 'do not silently switch to ordinary mode' in instruction
    assert 'parent owns canonical persistence' in instruction
    assert config['name'] == Path(filename).stem
    assert config['sandbox_mode'] == ('workspace-write' if filename == 'independent_verifier.toml' else 'read-only')


@pytest.mark.parametrize('skill,adapter', [
    ('author-product-contract', 'contract-adapter.md'),
    ('independent-verification', 'verification-adapter.md'),
])
def test_generic_skill_routes_to_existing_adapter_without_owning_its_schema(skill: str, adapter: str) -> None:
    path = REPO_ROOT / '.agents' / 'skills' / skill / 'SKILL.md'
    body = path.read_text(encoding='utf-8')
    routes = _local_links(path, _section(body, "Repository integration"))
    assert (ADAPTER_ROOT / "assignment-entry.md", "") in routes
    assert (ADAPTER_ROOT / adapter, "") in routes
    assert all(target.is_file() for target, _ in routes)
    for marker in ('baseline_bundle_sha256', '40_verification/probes/', 'FRESH_REQUIRED', 'revision_control'):
        assert marker not in body


def test_governed_invocation_routes_are_loadable_and_explicit() -> None:
    invocation = ADAPTER_ROOT / 'invocation.md'
    body = invocation.read_text(encoding='utf-8')
    targets = _local_links(invocation, body)
    assert all(target.is_file() for target, _ in targets)
    assignments = _section(body, "Select the assignment")
    assignment_routes = {
        "Contract": (
            "product_contract_agent",
            {(SKILL_ROOT / "author-product-contract/SKILL.md", ""), (ADAPTER_ROOT / "contract-adapter.md", "")},
        ),
        "Verification or revalidation": (
            "independent_verifier",
            {(SKILL_ROOT / "independent-verification/SKILL.md", ""), (ADAPTER_ROOT / "verification-adapter.md", "")},
        ),
        "Threshold process review": (
            "independent_verifier",
            {(ADAPTER_ROOT / "verification-adapter.md", "selected-threshold-process-review")},
        ),
    }
    for assignment, (role, routes) in assignment_routes.items():
        row = next(line for line in assignments.splitlines() if line.startswith(f"| {assignment} |"))
        assert f"| `{role}` |" in row
        assert _local_links(invocation, row) == routes

    dispatch = _normalized(_section(body, "Select semantic executors"))
    for term in (
        "Root selects each role independently",
        "registered Contractor uses `gpt-6.3-astra` with `high` reasoning",
        "registered Verifier uses `gpt-6.3-astra` with `medium` reasoning",
        "`general-purpose` type for that role on a dispatch-bound run",
        "role-presets.json",
        'explicitly pass the selected `model`, `reasoning_effort` and `fork_turns="none"`',
        "Mark unobservable values unverified",
        "distinct host agent identities",
        "implemented, integrated or repaired",
        "--dispatch-root-id",
        "record-participant",
        "--dispatch-ref",
        "--return-ref",
        "contract_sha256",
        "candidate_sha256",
    ):
        assert term.lower() in dispatch.lower()
    for adapter in ('contract-adapter.md', 'verification-adapter.md'):
        path = ADAPTER_ROOT / adapter
        assert (path, "") in targets
        assert (invocation, "") in _local_links(path, path.read_text(encoding="utf-8"))
    for path in (ADAPTER_ROOT.parent / "SKILL.md", ADAPTER_ROOT / "gate-map.md"):
        assert (invocation, "select-semantic-executors") in _local_links(path, path.read_text(encoding="utf-8"))


def test_verifier_generic_boundary_does_not_grant_ambient_write_access() -> None:
    normalized = _normalized(_instructions('independent_verifier'))
    for rule in (
        'Without such a directory, perform read-only review',
        'Do not modify the verification target',
        'existing evidence, canonical report, orchestration state, or governing instructions',
        'symlink, junction or hard-link aliases',
        'as a boundary failure',
    ):
        assert rule in normalized
