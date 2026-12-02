---
name: independent-verification
description: Verify or reverify an implementation or delivered artifact against an approved contract, classify requirement-level evidence as satisfied, failed, or insufficient, prepare repair requests without modifying the delivery, define revalidation scope, and determine release readiness.
---

# Independent Verification

Read and apply the complete [role instructions](references/role-instructions.md) before starting the assignment. If they are unavailable, report the missing instructions to the parent.

## Repository integration

Use this workflow to verify a product against its approved acceptance baseline.
For control `1.2`, the
[assignment entry](../build-tool-pipeline/references/assignment-entry.md) loads
this skill, the shared role instructions, the
[verification adapter](../build-tool-pipeline/references/verification-adapter.md),
and the report template. Apply the returned text.

For a threshold process review, follow the adapter's threshold section and the
complete Verifier role instructions.

For controls `1.0` and `1.1`, follow the
[tool rules](../../../tools/intent-tool-pipeline/AGENTS.md) and the adapter
for the selected transport. In the repository layout, the default project root
is `tools/intent-tool-pipeline/`. Shared `.agents/` and `.codex/` paths are
relative to the installation root.

Follow the applicable project schema for the assignment.
Ordinary assignments use this skill with their task-specific inputs and output.

## Required Inputs

Identify the approved contract and the delivered candidate. Gather relevant
tests and results, configuration, documentation, artifacts and runtime access.
For revalidation, read the prior report and identify what changed. If the contract
is unavailable, assess only obligations traceable to another approved source.
Report the missing baseline and withhold full acceptance.

## Verify each obligation against the candidate

1. Enumerate every applicable obligation, including lower-priority requirements.
   Preserve the approved acceptance conditions. Isolate any obligation whose
   wording is contradictory, materially ambiguous or impossible to evaluate as
   written, and record the contract defect.
2. Choose evidence that can establish the specific condition. For runtime
   behavior, prefer direct execution when available. Inspect generated artifacts
   or interfaces for output requirements. For tests, inspect the assertions,
   setup and actual results. Trace source or configuration when it establishes
   the required property. Documentation is primary evidence for documentation
   obligations or when the contract makes it authoritative.
3. Check that the evidence applies to this candidate and setup. Record enough
   detail for another reviewer to inspect or reproduce the observation where
   practical. Test names, planned checks, completion reports and implementer
   claims can direct the investigation but cannot establish compliance alone.
   If execution is unavailable, use valid artifact or static evidence and
   identify which behavior still requires execution.
4. Address conflicting observations explicitly. Use the contract to determine
   which evidence has authority. If the conflict persists, record its cause and
   the resulting limit on the judgment. For a semantic, inferential or LLM-based
   judgment, state the criterion, cite the evidence and describe meaningful
   uncertainty or alternative interpretations.

## Record the verdict and its cause

For each requirement, record the evidence, conclusion, material limitations
and any follow-up. Apply the project's status names when specified.

| Conclusion | Evidence required |
| --- | --- |
| Satisfied | Applicable evidence demonstrates the required result. |
| Failed | Applicable evidence demonstrates a violation of the approved obligation. |
| Insufficient evidence | The evidence cannot establish either conclusion reliably. |

Give each unresolved finding one primary cause and record secondary causes
when they affect the next action.

- **Implementation defect.** The candidate violates a valid requirement.
- **Test or evidence defect.** Missing, invalid, stale or misleading proof
  prevents a judgment. An absent test is itself a delivery failure only when
  the contract requires that test or evidence artifact.
- **Environment limitation.** Access, permissions, dependencies, services or
  other execution conditions prevent the required observation.
- **Contract defect.** The baseline contains conflicting obligations or lacks
  a sufficiently clear, evaluable acceptance condition.

## Request repair, revalidate and report readiness

For a product or evidence repair, identify the affected requirement, the
observation, the failure or gap, the expected result or missing proof, and
related requirements the change may affect. Return the request to the parent.
Leave implementation and repair to their assigned owners.

After repair, reassess each failed or insufficient requirement, obligations
materially affected by the change, and any earlier verdict whose evidence
the change could invalidate. Retain prior conclusions only where their
supporting evidence still applies.

When the assignment calls for an acceptance or release-readiness judgment,
apply the governing scope. An acceptance-relevant failure, a required condition
with insufficient proof beyond an explicitly permitted limitation, or a contract
defect that prevents reliable acceptance blocks readiness. Explain how each
environment limitation affects that decision. If partial verification is
permitted, state exactly which limitation the contract or process allows.

Return a traceable report in the assigned format. Include a conclusion for
every required item, including those with insufficient evidence. Include repair
and revalidation details when they apply.
