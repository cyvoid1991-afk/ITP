"""Root-held host observations for explicitly selected Workflow B assignments."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .io_utils import InputError, atomic_write_json, normalize_repository_reference, read_structured, sha256_file
from .result import CommandResult
from .submissions import assert_plain_path

PROTOCOL = "itp-host-dispatch/1"
CONTRACTOR = "product_contract_agent"
VERIFIER = "independent_verifier"
ROLES = (CONTRACTOR, VERIFIER)
ACTIVITIES = ("implement", "integrate", "repair")
FIELDS = ("run_id", "role", "invocation_ref", "agent_id", "executor_type")


def _identifier(value):
    return isinstance(value, str) and bool(value) and value == value.strip()


def validate_profile(state):
    control = state["control"]
    if "host_dispatch" not in control:
        return
    profile = control["host_dispatch"]
    if (control.get("semantic_role_boundary") != "1.2" or not isinstance(profile, dict)
            or profile.get("protocol") != PROTOCOL or not _identifier(profile.get("root_id"))):
        raise InputError("unsupported host dispatch profile or missing Root identity")
    participants = profile.get("participants")
    if not isinstance(participants, dict):
        raise InputError("implementation participants must be an identity-to-activities mapping")
    for identifier, activities in participants.items():
        if (not _identifier(identifier) or not isinstance(activities, list) or not activities
                or any(activity not in ACTIVITIES for activity in activities)):
            raise InputError("invalid implementation participant record")


def enabled(state, role):
    return role in ROLES and "host_dispatch" in state.get("control", {})


def validate_actor(state, dispatch, role, invocation):
    if not isinstance(dispatch, dict) or not _identifier(dispatch.get("agent_id")):
        raise InputError("assignment needs an identifiable host executor")
    if (dispatch.get("run_id") != state["run"]["run_id"] or dispatch.get("role") != role
            or dispatch.get("invocation_ref") != invocation or dispatch.get("executor_type") not in (role, "general-purpose")):
        raise InputError("host dispatch run, role, invocation or executor type differs from the assignment")
    profile = state["control"]["host_dispatch"]
    agent = dispatch["agent_id"]
    if agent == profile["root_id"]:
        raise InputError("Root cannot serve as the assigned specialist")
    if role == VERIFIER:
        if not profile["participants"]:
            raise InputError("record the implementation participants before assigning the Verifier")
        if agent in profile["participants"]:
            raise InputError("Verifier participated in implementation, integration or repair")


def _observed(root, run, ref, source_root):
    if ref is None:
        raise InputError("Root must supply host dispatch or return evidence")
    path = root / normalize_repository_reference(ref)
    if path.is_relative_to(run) or (source_root and path.is_relative_to(root / source_root)):
        raise InputError("Root must retain host observations outside run and product directories")
    assert_plain_path(root, path, require_file=True)
    from .procedures import _unique_pairs
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_pairs)
    except (ValueError, UnicodeError) as exc:
        raise InputError("host observation must be a JSON object with unique fields") from exc
    if not isinstance(value, dict):
        raise InputError("host observation must be an object")
    return value


def _prior_agents(run, role):
    # Include unsuccessful and unfinished assignments as well as registered work.
    directory = run / "30_execution/role_boundary/baselines"
    for path in directory.glob("*.json"):
        baseline = read_structured(path)
        if baseline.get("role") == role and isinstance(baseline.get("dispatch"), dict):
            yield baseline["dispatch"]["agent_id"]


def start_dispatch(root, run, state, role, invocation, ref):
    if not enabled(state, role):
        if ref is not None:
            raise InputError("host dispatch requires a selected Workflow B assignment")
        return None
    from .dispatch_subject import source_snapshot, verifier_subject

    snapshot = verifier_subject if role == VERIFIER else source_snapshot
    subject = snapshot(root, run, state)
    dispatch = _observed(root, run, ref, subject["source_root"])
    if set(dispatch) != set(FIELDS):
        raise InputError("host dispatch observation fields differ from the required envelope")
    validate_actor(state, dispatch, role, invocation)
    opposite = CONTRACTOR if role == VERIFIER else VERIFIER
    if dispatch["agent_id"] in _prior_agents(run, opposite):
        raise InputError("Contractor and Verifier must use separate host instances")
    dispatch.update(subject)
    return dispatch


def validate_subject(root, run, state, dispatch):
    if dispatch:
        from .dispatch_subject import source_snapshot, verifier_subject
        snapshot = verifier_subject if dispatch["role"] == VERIFIER else source_snapshot
        current = snapshot(root, run, state)
        if any(dispatch.get(k) != v for k, v in current.items()):
            raise InputError("assigned contract, candidate or product source changed")


def check_return(dispatch, observation, content_sha256):
    if not dispatch:
        if observation is not None:
            raise InputError("unexpected return evidence on an unmarked assignment")
        return
    expected = {k: dispatch[k] for k in FIELDS}
    expected["content_sha256"] = content_sha256
    if observation != expected:
        raise InputError("host return identity, invocation or content digest differs from its assignment")


def return_observation(root, run, baseline, ref, existing=None):
    dispatch = baseline.get("dispatch")
    if not dispatch and ref is None:
        return None
    observation = _observed(root, run, ref, (dispatch or {}).get("source_root")) if ref is not None else existing
    assignment = baseline.get("submission") or baseline.get("round_review")
    if not assignment:
        raise InputError("host return evidence requires a governed output")
    path = run / assignment["path"]
    assert_plain_path(root, path, require_file=True)
    check_return(dispatch, observation, sha256_file(path))
    return observation


def check_receipt(state, record):
    role = record.get("producer_role")
    if not enabled(state, role):
        if "dispatch" in record:
            raise InputError("dispatch receipt requires the selected host protocol")
        return
    dispatch = record.get("dispatch")
    validate_actor(state, dispatch, role, record.get("source_invocation_ref"))
    if role == VERIFIER:
        for field in ("candidate_sha256", "contract_sha256", "source_sha256"):
            if not isinstance(dispatch.get(field), str) or not re.fullmatch("[0-9a-f]{64}", dispatch[field]):
                raise InputError(f"verifier receipt has an invalid {field}")


def record_participant(root, run, agent_id, activity):
    from .mutation_guard import run_mutation_diagnostics
    from .workflow import validate_run_state_context, workflow_b_intake_diagnostics

    result = CommandResult(command="record-participant")
    result.extend(run_mutation_diagnostics(run))
    if not result.ok:
        return result
    path = run / "30_execution/run_state.json"
    try:
        state = read_structured(path)
        result.extend(validate_run_state_context(root, run, state))
        result.extend(workflow_b_intake_diagnostics(root, run, state))
        if not result.ok:
            return result
        if not enabled(state, VERIFIER) or not _identifier(agent_id) or activity not in ACTIVITIES:
            raise InputError("record-participant requires a selected run, host identity and implementation activity")
        if agent_id in _prior_agents(run, VERIFIER):
            raise InputError("a Verifier instance cannot join implementation or repair")
        participants = state["control"]["host_dispatch"]["participants"]
        activities = participants.setdefault(agent_id, [])
        if activity not in activities:
            activities.append(activity)
            state["artifact"]["version"] += 1
            state["artifact"]["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            state["active_artifacts"]["run_state"]["version"] = state["artifact"]["version"]
            atomic_write_json(path, state)
        result.data = {"participants": participants}
    except (InputError, OSError, ValueError) as exc:
        result.add("DISPATCH_PARTICIPANT", str(path), str(exc))
    return result
