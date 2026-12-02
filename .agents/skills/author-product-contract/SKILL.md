---
name: author-product-contract
description: Create, finalize, or revise a behavioral and acceptance contract from stable product intent, determine whether context is contract-ready, preserve implementation discretion, map requirements to acceptance evidence, and expose assumptions, contradictions, or blockers without implementing or verifying the product.
---

# Product Contract Authoring

Read and apply the complete [role instructions](references/role-instructions.md) before starting the assignment. If they are unavailable, report the missing instructions to the parent.

## Repository integration

Use this workflow to author a contract. For control `1.2`, the
[assignment entry](../build-tool-pipeline/references/assignment-entry.md)
loads this skill, the shared role instructions, the
[contract adapter](../build-tool-pipeline/references/contract-adapter.md),
and the contract template. Apply the returned text.

For controls `1.0` and `1.1`, follow the
[tool rules](../../../tools/intent-tool-pipeline/AGENTS.md) and the adapter
for the selected transport. In the repository layout, the default project root
is `tools/intent-tool-pipeline/`. Shared `.agents/` and `.codex/` paths are
relative to the installation root.

Follow the applicable project schema for the assignment.
Ordinary assignments use this skill with their task-specific inputs and output.

## Required Inputs

Read the original product intent, approved decisions, scope and constraints.
Identify who uses the product and which interactions or system behaviors matter.
For a revision, read the prior contract or approved baseline and the requested
change. Use available material to draft the parts that already have a sound basis.

## Establish what is binding

Check consequential handoff conditions and defaults against their original
sources. Ask what could pass a proposed check while missing the user's goal.
Use that counterexample to identify a missing obligation or an unsupported
restriction. Cite the source behind each consequential decision, assumption
or blocker.

State what the product must deliver and which plausible expectations fall
outside scope. Distinguish required, optional and deferred behavior when that
distinction affects delivery. For a revision, identify the changed decision,
the obligations it affects, and the consequences for scope, interfaces,
compatibility, dependencies, assumptions and acceptance. Carry forward
unaffected obligations. Use existing behavior as a baseline only to the extent
supported by approved sources.

## Pair each obligation with an acceptance condition

Describe the observable result. Include inputs, triggers, outputs, state changes,
side effects, failure behavior, edge cases and constraints where they affect
the requirement. Describe enough of the user or operator flow for the builder
and Verifier to agree on the expected result. Split obligations that need
separate acceptance checks or change tracking.

For each required obligation, specify what would demonstrate satisfaction and
what evidence could establish it. State any limitation that affects interpretation.
For qualitative behavior, give the most concrete judgment criterion supported
by the intent. If the criterion still requires a material guess, identify the
acceptance blocker. Leave architecture, libraries, data structures, algorithms
and test frameworks to the implementer unless behavior, feasibility,
compatibility, risk or acceptance depends on the choice.

## Resolve uncertainty and judge readiness

Use approved decisions to resolve competing interpretations. Make a narrow
assumption explicit when it permits progress without materially changing
behavior. Record an open issue when work can continue, a blocker when a material
guess would be necessary, and a contradiction when authoritative obligations
cannot all hold. Keep reversible implementation choices with the implementer.

Tell Root which obligation each unresolved technical question affects, what
decision it requires and what turns on the answer. Root can settle bounded
choices within its authority or obtain a user decision. If the underlying
product intent is unstable, identify what still needs framing, retain stable
sections and stop finalization.

Return a concise, self-contained contract with its scope, obligations, acceptance
basis, material uncertainties, revision notes where applicable, and readiness
judgment. Check that each required obligation has an acceptance basis or an
explicit blocker. Apply the governing procedure's schema, identifiers and
readiness states when specified. If required procedural information is missing,
report the dependency and preserve the generic contract content that is valid.

| Default readiness | When to use it |
| --- | --- |
| Contract-ready | Implementation and verification can proceed without material guessing. |
| Conditionally ready | Explicit assumptions or limited open issues permit both to proceed. |
| Materially blocked | A material decision about behavior, scope, compatibility, risk or acceptance is still needed. |
