# Getting started

**Install from a fresh short extraction, verify integrity first, then create the
root Python environment.** The complete PowerShell and POSIX setup, CLI, test,
role-loading and rebuilding commands are in the [public README](../../../README.md).
Read [root rules](../../../AGENTS.md) and [tool rules](../AGENTS.md) before use.

The runtime project root is `tools/intent-tool-pipeline/`; shared skills and
project role configuration remain at the repository root. Use Python 3.11+ and
the root `.venv/` with this tool's `requirements-dev.txt`. CLI defaults are
independent of the current working directory; explicit `--project-root` wins.
Run skill examples from this tool directory. Read [workflow selection](workflows.md),
the selected skill and its invocation adapter before governed work.

The initializer defaults to `1.2` and accepts explicit `1.1` or `1.0`. Read the
[setup and recovery instructions](contracts/agent-rollout.md) for the selected control.

Open a fresh Codex session at the repository root and check live callable types,
capacity, effective instructions and assigned-file permissions. The
[semantic executor procedure](../../../.agents/skills/build-tool-pipeline/references/invocation.md#select-semantic-executors)
explains how to use a host's general-purpose type when a registered type is unavailable.
Static configuration checks and CLI tests do not establish live dispatch.

Once the request is ready and the user has authorized delivery, set
`handoff.next_stage: contract` in the build request. Record supplied handoffs
under `source_context` with their authority and exact local path and SHA-256.
See [workflow selection](workflows.md).
Run state belongs in `workspace/build_runs/`, product source in
`codex_workspace/<tool_name>/` and governed archives in `deliverables/`.

The root manifest verifies this public seed before environments/caches are
created. The nested component manifest is retained original 0.2.0 evidence.
Read [source identity](../../../SOURCE_IDENTITY.md) and the
[publication boundary](distribution.md) for exact provenance and absent historical
references. Integrity verification, test results and live operation are distinct.
