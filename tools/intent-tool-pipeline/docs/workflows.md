# Choose a workflow

All runtime paths below are relative to `tools/intent-tool-pipeline/`. Research and experiments do not automatically enter these workflows.

The [router skill](../../../.agents/skills/intent-tool-pipeline/SKILL.md) selects a procedure; the sibling skills contain the actual gates and artifact requirements. This table is a starting decision aid, not a replacement for those skills.

| Request | Path | Completion boundary |
| --- | --- | --- |
| Build a new tool or make a material behavioral revision | Workflow B, `$build-tool-pipeline` | Contract, implementation, tests, independent verification, inspected release candidate. |
| Build from existing prepared intent | Workflow B with the supplied material in `source_context` | Same delivery gates as a direct request. |
| Continue an existing run with a valid completed frame | Resume in Workflow B | Validate the retained frame, sources and gates before advancing. |
| Inspect retained Workflow A records | `validate-run` | Read-only validation. |
| Resume an in-progress B run | B resume | Validate current state, active artifacts, role capacity, and gates before advancing. |
| Small compatible change to one existing authoritative tool, or package-only local delivery | `$minor-tool-revision`, if every qualification holds | Source evidence and optional local patch/full package with distinct package checks, history and carry-forward record; no eligible pipeline baseline. |
| Improve an existing product's operator documentation | `$rework-product-docs` | Evidence-based documentation changes and review, within authorized scope. |

Root and Contractor begin all new runs at `handoff.next_stage: contract`. Add
existing prepared material to `source_context` with its authority and, for local
snapshots, its path and SHA-256. New runs leave the framing stage pending and the
active problem frame null. Follow the delegation and bounce-back procedure if a
material decision remains open. Workflow A is retired.

When starting or resuming Workflow B, read the authority, delegation and contract
documents named in the tool’s [instructions](../AGENTS.md). For role assignments
and gates, follow the [invocation procedure](../../../.agents/skills/build-tool-pipeline/references/invocation.md).
The `pipeline_ops.py` CLI validates stage transitions and release evidence. A
nonzero result stops the affected gate. On Windows, run
`../../.venv/Scripts/python.exe pipeline_ops.py -h` from the tool directory for
command syntax.

A `REVISION` needs the build skill's exact eligible baseline. A minor revision after that baseline must be carried forward into the next request and current contract. If baseline proof fails, follow the build skill's `FRESH_REQUIRED` outcome without editing historical evidence. Documentation adequacy is assessed after implementation and before packaging; [optional documentation guidance](../../../.agents/skills/intent-tool-pipeline/references/optional-workflows.md) explains when to rework it.

Local patch/full delivery uses the tool's existing declared authoritative source without moving or copying it to qualify. Its archives and linked manifest/evidence belong in **repository-root** `deliverables/`; formal ITP release archives remain in tool-root `deliverables/`. See the minor skill's [local-delivery reference](../../../.agents/skills/minor-tool-revision/references/local-delivery.md) for coherent patch states, hash checks, recovery and clean-extraction checks. The checker validates records and preflights target state; it does not assemble or apply packages. A locally known patch base need not be an eligible B baseline. B still consumes all marked history and linked delivery records as cumulative delta and stops at any failed gate.
