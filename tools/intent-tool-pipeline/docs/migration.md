# Repository integration

Keep shared Codex discovery in the repository-root `.agents/` and `.codex/`.
The runtime project root is `tools/intent-tool-pipeline/`. Both `pipeline_ops.py`
and the initializer use that directory by default and accept an explicit
`--project-root`. Use the repository-root `.venv/` for runtime commands and
checks. See [setup](getting-started.md).

| Item | Location |
| --- | --- |
| Role configuration and skills | Repository-root `.codex/` and `.agents/` |
| Runtime, control plane and tests | `tools/intent-tool-pipeline/` |
| Product source, supplied intent, run evidence and governed archives | Tool-local `codex_workspace/`, `intent_deliver/`, `workspace/` and `deliverables/` |

When incorporating an existing tool, identify its authoritative source and review
its tests, operator documentation, license, dependencies and revision history.
Preserve user data and generated results in their assigned locations. Review
existing repository instructions and role definitions before using the pipeline.

Keep initialized run paths, state keys, artifact versions and recorded identities
intact. Keep a compatible installation available for interrupted registrations.
Use the [run setup and recovery procedure](contracts/agent-rollout.md) for exact
replay and procedure changes. A `REVISION` requires an eligible inspected
baseline with complete candidate evidence. An incomplete basis returns
`FRESH_REQUIRED`.

Use the [source provenance](provenance.md) and [publication boundary](distribution.md)
when preparing a framework distribution. Build bundles with the repository-shaped
layout and verify them in a fresh extraction.
