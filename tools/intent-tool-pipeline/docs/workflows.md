# Choose a tool delivery path

Use the table below to choose a procedure. For a proposed build, use the
[intent review skill](../../../.agents/skills/intent-tool-pipeline/SKILL.md)
to assess whether the request is ready for contract authoring. Paths throughout this guide are relative to
`tools/intent-tool-pipeline/` unless stated otherwise.

| Request | Path | Completion boundary |
| --- | --- | --- |
| Build a new tool or make a material behavioral revision | `$build-tool-pipeline` with the direct request or a supplied handoff | Registered contract, tested implementation, independent verdict and inspected release. |
| Resume an initialized delivery | `$build-tool-pipeline` with the existing run directory | Validate the run, active artifacts, current evidence and role capacity before advancing. |
| Make a small compatible change or assemble an approved local package | `$minor-tool-revision`, when the request meets its qualification criteria | Source checks and any local package checks, with a hash-bound delivery record. |
| Improve operator documentation | `$rework-product-docs` | Evidence-based documentation changes and review within the authorized scope. |

## Intake

Before build intake, Root reviews the request, prior decisions and available
evidence. If a choice that affects the outcome still needs the user's decision,
Root explains its effect, asks the user and reassesses the request. If the user
asked only for a review, Root returns the judgment. When the request is ready
and the user has authorized delivery, Root passes the original request, sources
and decisions to `$build-tool-pipeline`.

During build intake, set `handoff.next_stage: contract`
for a direct request or a supplied handoff. Preserve the user's original intent,
decisions, constraints and delegation. Record the authority and exact location
of each source in `source_context`, and include the SHA-256 for each local
snapshot. A prepared handoff gives Contractor input for independent review.
Contractor still decides whether the evidence supports a ready contract.

A sufficiently clear request identifies the expected outcome, observable scope
and material constraints. Technical unknowns can remain for repository analysis
when they do not prevent Contractor from defining acceptance. For an unresolved
material decision, identify the affected work, record the evidence and obtain
any required user decision. Work with a sound independent basis may continue.

## Responsibility and delivery

| Owner | Responsibilities |
| --- | --- |
| User | Supplies the outcome and decisions, approves changes beyond existing authority and accepts the delivery. |
| Root | Assesses whether the request is ready for build intake, preserves sources and delegated authority, coordinates roles, resolves engineering issues, integrates product changes and owns canonical state and release. |
| Contractor | Authors the contract, defines measurable acceptance criteria and judges whether the contract is ready for implementation, and evaluates source-supported contract changes. |
| Verifier | Independently judges each requirement against evidence for the identified candidate and revalidates a repaired candidate. |

The run progresses through `intake`, `contract`, `repository_analysis`,
`implementation`, `verification` and `release`. An attributable modification
request may send verification through `repair` and back to verification. Root
records source and contract changes, preserves completed evidence, and checks
both the immediate change and cumulative behavior against user intent. Each
changed artifact returns to its owner, and changed evidence is revalidated
before the affected gate passes.

Start with the [Root skill](../../../.agents/skills/build-tool-pipeline/SKILL.md).
It links each stage to its commands and identifies when to consult the authority,
delegation and recovery procedures.
`pipeline_ops.py` checks transitions and release evidence. A failed command stops
the affected gate.

A `REVISION` requires an exact eligible release baseline. Carry local changes
forward into the next request and current contract. If baseline proof fails,
follow the build skill's `FRESH_REQUIRED` outcome. Assess operator documentation
after implementation and before packaging. See the
[optional workflow guidance](../../../.agents/skills/intent-tool-pipeline/references/optional-workflows.md).

Local patch or full deliveries use the existing authoritative source and place
archives, manifests and evidence in repository-root `deliverables/`. Governed
archives go in tool-root `deliverables/`. Use the
[local delivery reference](../../../.agents/skills/minor-tool-revision/references/local-delivery.md)
for patch state, hash checks, recovery and clean extraction. Local delivery
records carry cumulative changes forward. An eligible governed revision still
requires complete release and candidate evidence.
