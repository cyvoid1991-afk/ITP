---
name: intent-tool-pipeline
description: Route local tool work to governed delivery, bounded minor revisions, documentation upkeep, or ordinary problem framing. Use for a local tool request or an existing run. General analysis and framework maintenance stay outside this router.
---

# Intent-to-Tool Pipeline Router

## Repository integration

For pipeline work, first read [the tool rules](../../../tools/intent-tool-pipeline/AGENTS.md).
The pipeline project root is `tools/intent-tool-pipeline/`, not the Nexus_AI root.
Paths such as `docs/`, `codex_workspace/`, `workspace/`, `intent_deliver/`,
`test_workspace/` and `deliverables/` in this workflow are relative to that tool root.
Shared `.agents/` and `.codex/` paths are relative to the Nexus_AI root.
Run workflow command examples from the tool directory; use the root virtual environment.
General research and standalone role use stay outside governed delivery.


Select the smallest authorized route that fulfills the request. This skill adds no artifact state, gate, role, or permission. The selected sibling skill and its adapter own the procedure; Root retains run state, product source, and release ownership. Read the nearest `AGENTS.md` and preserve unrelated work.

| Situation | Route |
| --- | --- |
| Only intent or problem framing is requested | Use ordinary discussion or `$problem-framing` when structured framing helps. |
| Approved new or materially changed local tool | Use `$build-tool-pipeline`. Set `handoff.next_stage: contract` and bind any supplied handoff as source context. |
| An existing governed run | Resume through `$build-tool-pipeline` if the current installation supports its recorded state. Use a compatible archived installation for an older layout. A failed gate remains stopped. |
| Small compatible change to one existing authoritative tool, or local patch/full delivery with current evidence, without formal verified release or independent verification | Assess `$minor-tool-revision` qualification and its local-delivery reference. Package-only delivery is allowed; qualification failure requires the appropriate development route. |
| Requested rework of an existing product's operator documentation | Use `$rework-product-docs`. Use the build pipeline when the user requests a verified release. |

At governed intake or resume, read the selected skill and the Root authority, delegation, and template documents in `docs/governance/`. Bind governed role invocations through [invocation.md](../build-tool-pipeline/references/invocation.md). The control plane owns deterministic transitions and rejects unsupported advances.

Distinguish `NEW_PRODUCT` from exact-baseline `REVISION` using the build skill's intake rules. Collect marked minor history and linked delivery records as cumulative delta evidence. Preserve historical run evidence and hashes. Local delivery grants no eligibility as a verified baseline or authority to bypass a failed gate.

After implementation and before packaging, use [optional-workflows.md](references/optional-workflows.md) to assess whether operator documentation needs work. Read it when considering a documentation pass or an after-release documentation change. Do not add a documentation stage to the control-plane schema.
