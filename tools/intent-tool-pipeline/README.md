# Intent-to-Tool Pipeline

**Govern local tool delivery from intake and contract through implementation, independent verification, and release.**
Use ITP for a sufficiently clear direct request or a supplied handoff when delivery calls for a contract, staged evidence and independent verification. Both intake paths proceed to contract.

## Execution Locations

| Component | Location |
| --- | --- |
| Shared repository policy and configuration | [Root AGENTS.md](../../AGENTS.md), [skills](../../.agents/skills/intent-tool-pipeline/SKILL.md), [Codex configuration](../../.codex/config.toml) |
| Pipeline policy and runtime project root | [This directory](AGENTS.md): `tools/intent-tool-pipeline/` |
| Python environment | Repository-root `.venv/` |
| Authoritative tool source | `codex_workspace/<tool_name>/` |
| Intent inputs, run evidence, and releases | `intent_deliver/`, `workspace/build_runs/`, `deliverables/` |

The CLI uses this tool directory as its default project root, regardless of the caller's working directory.
An explicit `--project-root <path>` takes precedence. Run skill examples from this directory.

## Getting Started

Prepare a Python 3.11+ `.venv` at the repository root and install the tool's `requirements-dev.txt` dependencies.
See the [root quick start](../../README.md). The PowerShell commands below run from the **tool directory** after the initial directory change:

```powershell
Set-Location tools/intent-tool-pipeline
../../.venv/Scripts/python.exe pipeline_ops.py -h
../../.venv/Scripts/python.exe -m pytest tests -q --basetemp=../../.tmp/itp
../../.venv/Scripts/python.exe ../../.agents/skills/build-tool-pipeline/scripts/initialize_run.py -h
```

Omit `Set-Location` if already in the tool directory.
On POSIX, use `../../.venv/bin/python`.
Before execution, read the [tool instructions](AGENTS.md), [getting-started guide](docs/getting-started.md),
[workflow selection guide](docs/workflows.md), and the selected skill and adapter.

See the [routing criteria](docs/workflows.md) for simple fixes and general research.
Missing required roles or dependencies, failed control gates, and ineligible baselines block progress.

Follow the [run setup and recovery procedure](docs/contracts/agent-rollout.md).
The initializer defaults to `1.2` for procedure-bound assignments and accepts
explicit `1.1` or `1.0`. Keep each run's selector, receipts and round history.

For small compatible revisions, the [minor revision skill](../../.agents/skills/minor-tool-revision/SKILL.md)
also supports local patch and full packages with source tests, package checks,
hash-bound delivery records and future intake linkage. The [local delivery contract](../../.agents/skills/minor-tool-revision/references/local-delivery.md)
defines `minor_delivery.py` commands. These packages remain cumulative local
deltas, not pipeline-verified releases or eligible baselines.

## Maintenance and Provenance

See the [framework map](docs/current-framework.md), [maintenance guide](docs/maintenance.md),
and [repository integration guide](docs/migration.md).
`SOURCE_MANIFEST.json` and the [provenance map](docs/source-import.json) are evidence for the original 0.2.0 distribution.
Do not treat them as current verification of the restructured working tree or update them merely to force a pass.
Preserve [released history](CHANGELOG.md); new bundles use a repository layout containing root configuration and `tools/intent-tool-pipeline/`.
No license has been selected, and this document does not grant permission to redistribute third-party material.
