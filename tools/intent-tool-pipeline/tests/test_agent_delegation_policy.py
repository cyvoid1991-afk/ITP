from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

from test_agent_role_procedures import _instructions


ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parents[1]
ADAPTER_ROOT = REPO_ROOT / '.agents' / 'skills' / 'build-tool-pipeline' / 'references'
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


def test_custom_agents_use_gpt_6_2_and_high_reasoning() -> None:
    models = {
        "collaborative_intent_shaping_agent.toml": "gpt-6.2-astra",
        "product_intake_consultant.toml": "gpt-6.2-astra",
        "independent_verifier.toml": "gpt-6.2-sol",
        "product_contract_agent.toml": "gpt-6.2-astra",
        "theoretical_analysis_agent.toml": "gpt-6.2-sol",
    }
    for filename, expected in models.items():
        agent_config = _load_toml(REPO_ROOT / ".codex" / "agents" / filename)
        assert agent_config["model"] == expected
        assert agent_config["model_reasoning_effort"] == "high"


def test_root_controlled_delegation_policy_is_explicit() -> None:
    repository_rules = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    shared_policy = (REPO_ROOT / ".agents" / "delegation-policy.md").read_text(encoding="utf-8")
    pipeline_skill = (
        REPO_ROOT / ".agents" / "skills" / "build-tool-pipeline" / "SKILL.md"
    ).read_text(encoding="utf-8")

    assert "Root Codex owns top-level delegation" in repository_rules
    assert "custom semantic roles" in repository_rules
    assert "Built-in workers and" in repository_rules
    for policy in (repository_rules, shared_policy):
        assert '`gpt-6.2-sol` with `medium` or `high` reasoning' in _normalized(policy)
    assert "Keep top-level delegation Root-owned" in pipeline_skill
    assert "Built-in workers and explorers retain" in pipeline_skill
    assert "Semantic role assignments prohibit further delegation for every executor" in pipeline_skill
    delegation = _normalized(shared_policy)
    for requirement in (
        "After contract readiness and before product edits",
        "live agent inventory",
        "exclusive files and isolated workspace",
        "observable integration result",
        "Continue the complementary Root task while the worker is active",
    ):
        assert requirement in delegation


def test_obsolete_role_and_skill_files_are_absent() -> None:
    for role in ("collaborative_intent_framing_agent", "intent_realizer", "problem_framer"):
        assert not (REPO_ROOT / ".codex/agents" / f"{role}.toml").exists()
        assert not (REPO_ROOT / ".codex/retired" / f"{role}.toml").exists()
    assert not (REPO_ROOT / ".codex/retired/manifest.json").exists()
    assert not (REPO_ROOT / ".agents/skills/intent-realization/SKILL.md").exists()
    assert not (REPO_ROOT / ".agents/retired/intent-realization/SKILL.md").exists()
    assert not (ADAPTER_ROOT / "framing-adapter.md").exists()


def test_standalone_problem_framing_stays_available() -> None:
    skill = (REPO_ROOT / ".agents/skills/problem-framing/SKILL.md").read_text(encoding="utf-8")
    assert "collaborative_intent_shaping_agent" in skill
    assert "pipeline run state, fixed artifact format or pipeline gates" in skill
    assert "build-tool-pipeline" not in skill
    assert "framing-adapter" not in skill


def test_product_contract_adapter_preserves_exact_revision_rules() -> None:
    for raw_contract in [(ADAPTER_ROOT / 'contract-adapter.md').read_text(encoding='utf-8')]:
        contract = _normalized(raw_contract)
        assert "complete current contract" in contract
        assert "revision_control" in contract
        assert "baseline_bundle_sha256" in contract
        assert "full requirement" in contract
        assert "full linked acceptance" in contract
        assert "shared acceptance" in contract
        assert "impact_map" in contract
        assert "ALL_APPLICABLE_REQUIREMENTS" in contract
        assert "FRESH_REQUIRED" in contract


def test_independent_verifier_scopes_legacy_body_and_selected_file_transport() -> None:
    instructions = (ADAPTER_ROOT / 'verification-adapter.md').read_text(encoding='utf-8')

    for required_input in (
        "product_contract.yaml",
        "release manifest",
        "package inspection",
        "release archive",
        "verifier-harness attempt",
        "cleanup evidence",
    ):
        assert required_input in instructions
    legacy = _normalized(instructions.split("### Legacy full-body return\n", 1)[1].split("\n## ", 1)[0])
    selected = _normalized(instructions.split("### Selected compact return\n", 1)[1].split("\n### ", 1)[0])
    assert "returns the complete report body even for NOT_READY or UNVERIFIED" in legacy
    assert "Do not write the canonical report" in legacy
    assert "complete the assigned report even for NOT_READY or UNVERIFIED" in selected
    assert "actual path, artifact ID/version, content SHA-256, invocation" in selected
    assert "Root registers those bytes without changing the verdict" in selected
    assert "Root Codex owns registration, canonical activation and state transitions" in instructions
    assert "do not create, edit, replace, or directly write" in instructions
    assert "40_verification/probes/<audit-id>/" in instructions
    assert "operational evidence, not semantic judgment" in instructions
    assert "without patching the delivery to pass" in instructions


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
    targets = [path.parent / link for link in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', body)]
    assert (ADAPTER_ROOT / adapter).resolve() in [target.resolve() for target in targets]
    assert all(target.is_file() for target in targets)
    for marker in ('baseline_bundle_sha256', '40_verification/probes/', 'FRESH_REQUIRED', 'revision_control'):
        assert marker not in body


def test_governed_invocation_routes_are_loadable_and_explicit() -> None:
    invocation = ADAPTER_ROOT / 'invocation.md'
    body = invocation.read_text(encoding='utf-8')
    targets = [invocation.parent / link for link in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', body)]
    assert all(target.is_file() for target in targets)
    dispatch = _normalized(body.split("## Select semantic executors")[1].split("## Select the governed transport")[0])
    for term in (
        "Root selects each role independently",
        "registered Contractor is configured for `gpt-6.2-astra` with `high` reasoning",
        "If either registered type is unavailable, Root may use the host's `general-purpose` type for that role",
        "Root chooses the generic executor's model and reasoning effort within the host's options",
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
        assert adapter in body
        assert 'invocation.md' in (ADAPTER_ROOT / adapter).read_text(encoding='utf-8')
    pipeline = (ADAPTER_ROOT.parent / 'SKILL.md').read_text(encoding='utf-8')
    gate = (ADAPTER_ROOT / 'gate-map.md').read_text(encoding='utf-8')
    assert 'references/invocation.md' in pipeline
    assert 'invocation.md#select-semantic-executors' in gate
    assert 'references/contract-adapter.md' in pipeline
    assert 'references/verification-adapter.md' in pipeline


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
