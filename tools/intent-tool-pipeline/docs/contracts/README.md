# Minimal Artifact Contract

## Purpose and versions

These artifacts carry authority, requirements, decisions, evidence and gate
results through governed delivery. The [control plane](../../pipeline_control/README.md)
validates structure, identity and transitions. Contractor and Verifier supply
the semantic judgments.

Semantic artifacts use schema `1.0`. Initialized run state uses schema `1.1`.
The boundary control selector is independent of schema version. The initializer
defaults to `1.2` with [procedure binding](procedure-binding.md), and accepts
explicit `1.1` or `1.0`. See the [artifact protocol](agent-artifact-protocol.md)
and [run setup and recovery procedure](agent-rollout.md). Preserve recorded
selectors, receipts and round history. When a downstream stage has consumed
an artifact, change it through its owner and record the new version and
applicable decision or deviation.

## Fixed Run Layout

The framework owns the run hierarchy. YAML does not relocate these stage directories.

```text
workspace/build_runs/<project_id>/
  00_intake/build_request.yaml
  20_contract/product_contract.yaml
  30_execution/run_state.json
  30_execution/test_results.json
  30_execution/test_attempts/<attempt-id>/test_results.json
  30_execution/role_boundary/
  30_execution/semantic_finalize/
  40_verification/verification_report.md
  40_verification/probes/
  40_verification/harness/attempts/
  40_verification/harness/cleanup/
  40_verification/harness/latest.json
  50_release/
```

Use the [build request template](templates/build_request.yaml) for new intake.
See the [filename normalizer examples](#filename-normalizer-examples) for the initialized state and sample semantic bodies.

## Intake and source identity

Set `build_request.handoff.next_stage: contract` for direct requests and
supplied handoffs. Root and Contractor read the request and its authorized
sources. Record the authority, path and SHA-256 of local snapshots in
`source_context`. Initialization binds the build request bytes in its active
reference. The contract's `source_artifacts` identifies the active build
request by ID, version and SHA-256. Cite relevant source IDs in individual
requirements.

When a referenced input changes, the affected owners update the consumed
artifacts before downstream progression. A recorded bounce-back tied to the
exact report may reopen verification before release completes. Release then
requires a current PASS for the exact candidate. Contract or candidate changes
follow the applicable repair allowance and
[repair procedure](../../../../.agents/skills/build-tool-pipeline/references/gate-map.md#repair-an-eligible-failure).

## Artifact ownership

| Artifact | Semantic owner | Persistence owner | Primary consumers | Owner may change content? |
| --- | --- | --- | --- | --- |
| `build_request.yaml` | User for requested behavior; Root Codex for faithful intake structure | Root Codex | Contractor, Root | Root preserves user intent when normalizing the request. |
| `product_contract.yaml` | Product Contract Agent | Root Codex | Implementer, Independent Verifier, Root | Contract owner may formalize intent but may not silently redesign approved behavior. |
| `run_state.json` | Root Codex and the control plane for approved transitions | Root Codex/control plane | Every stage | Only the orchestration owner or approved control plane changes state. |
| `verification_report.md` | Independent Verifier | Root Codex | Root, repair owner, user | Verifier owns conclusions; Root may persist but may not convert failed or unverified results to passing. |

Each artifact has one semantic owner and one persistence owner. Root registers
complete, unchanged bytes and consumers read the registered artifact. Under
controls `1.1` and `1.2`, Contractor and Verifier write only their exact assigned
noncanonical submission, with invocation-scoped probes where permitted. Under
`1.0`, Root receives and registers the complete body. The
[invocation procedure](../../../../.agents/skills/build-tool-pipeline/references/invocation.md)
sets the scope of each assignment. A procedure change requires fresh assignments
before forward use and compatible recovery for interrupted work.

## Common Provenance Rules

Structured artifacts use these common concepts:

- `schema_version`: the artifact schema major/minor version.
- `artifact_id`: stable identifier within the run.
- `version`: positive integer incremented when the artifact changes after first persistence.
- `lifecycle_status`: `DRAFT`, `ACTIVE`, or `SUPERSEDED`.
- `owner_role`: semantic owner role.
- `source_artifacts`: artifact IDs and versions used to create the artifact.
- timestamps: ISO 8601 values with an explicit timezone; `null` is permitted in an uninstantiated template only.

Markdown artifacts express the same information in their `Contract Metadata` section.

`ACTIVE` means the current version is the one downstream consumers should read. It does not mean that its semantic gate passed. Gate and readiness results use separate fields.

### Run-state 1.1 boundary-control extension

Run-state 1.1 records deterministic persistence provenance for active `product_contract` and `verification_report` references:

- artifact version and canonical path;
- SHA-256 of the exact Root-persisted bytes;
- semantic owner and `root_codex` persistence owner;
- source invocation reference;
- matching role-boundary PASS evidence reference.

Use `finalize-semantic-return` to complete the audit, validate the supplied
body, retain the prior version and activate the exact bytes. On failure, the
operation restores recognized prior bytes. Control `1.0` also supports
`role-boundary finish` followed by `persist-artifact`. A read-only explorer
receives no write scope. The assigned Verifier may write only in its permitted
probe directory. A threshold reviewer receives an exact review-file assignment.

`control.verification_validation_identity` is null until verification passes.
At PASS it captures the report ID, version, path, hash and validation timestamp.
The `candidate_binding` captures the exact active contract, manifest, inspection
and archive paths and hashes. Release reconciles the current bytes against these
identities.

## Status Vocabulary

Status values are namespace-specific. Consumers must not infer one namespace from another.

### Artifact lifecycle

- `DRAFT`: incomplete or not yet accepted by its stage gate.
- `ACTIVE`: current authoritative version for the run.
- `SUPERSEDED`: retained for history but not the current version.

### Intake and contract readiness

- `PASS`: ready for the next stage without behavior-changing assumptions.
- `PASS_WITH_ASSUMPTIONS`: ready only if listed non-blocking assumptions are carried forward.
- `BLOCKED`: a material ambiguity or contradiction prevents reliable handoff.

### Stage and gate state

- `PENDING`: not started or not evaluated.
- `IN_PROGRESS`: active work is occurring.
- `PASSED`: the defined gate succeeded.
- `FAILED`: evaluated evidence did not satisfy the gate.
- `BLOCKED`: progress requires a material decision, permission, or external change.

### Requirement verification

- `PASS`: attributable evidence satisfies the requirement.
- `FAIL`: evidence demonstrates that the requirement is not satisfied.
- `UNVERIFIED`: available evidence cannot establish pass or fail.

### Overall verification assessment

- `READY`: all contractually applicable requirements pass and no blocker, waiver, or required approval remains.
- `NOT_READY`: at least one contractually applicable requirement fails or a release-blocking defect exists.
- `UNVERIFIED`: required evidence is missing or unusable, so readiness cannot be established.

This vocabulary adopts the meaning of the repository bounce-back policy. `NOT_READY` starts contract-preserving repair; `UNVERIFIED` starts evidence acquisition. Only Root evaluates the release gate.

### Decision status

- `APPROVED`
- `AGENT_DECIDED`
- `REJECTED`
- `DEFERRED`
- `SUPERSEDED`

`AGENT_DECIDED` is limited to reversible implementation-level choices that preserve approved behavior and phase scope.

### Issue status

- `OPEN`
- `RESOLVED`
- `ACCEPTED`
- `DEFERRED`

Every issue separately declares `blocking: true` or `blocking: false`. A blocking issue with `OPEN` status prevents a readiness `PASS` or a stage gate `PASSED`.

## Assumptions, Blockers, and Decisions

An assumption record must identify:

- a stable ID such as `ASM-001`
- the statement
- its source or owner
- whether it changes observable behavior if wrong
- whether user confirmation is required
- its status

A blocker record must identify:

- a stable ID such as `BLK-001`
- the blocking condition
- its owner or decision authority
- affected stage or requirements
- the resolution needed
- its status

A decision record must identify:

- a stable ID such as `DEC-001`
- the decision and rationale
- decision owner
- decision status
- source reference where available
- impact on behavior, scope, validation, or later stages

Empty lists must be present when no assumptions, blockers, or decisions exist. Omission is not equivalent to none.

## Requirement ID and Acceptance Rule

- Product requirements use `REQ-001`, `REQ-002`, and so on.
- IDs are unique within one product contract and are not reused.
- Once an approved contract is consumed downstream, existing IDs remain stable; new requirements receive new IDs.
- Requirement category is stored separately as `FUNCTIONAL`, `NON_FUNCTIONAL`, `DOCUMENTATION`, or `COMPATIBILITY`; it is not encoded in the ID.
- Every requirement present in the active contract is contractually applicable and belongs to verification scope. A non-applicable item belongs in exclusions or a decision record, not in the active requirement list.
- Conditional requirements remain applicable and state their triggering condition in the requirement statement.
- Importance, criticality, or business priority is not the primary verification classification and is not required on each requirement.
- Acceptance methods use `ACC-001`, `ACC-002`, and so on.
- Every contractually applicable requirement references at least one acceptance method.
- Every acceptance method references at least one existing requirement.
- One acceptance method may cover multiple requirements when one procedure produces attributable evidence for each.
- Acceptance methods state evidence method, procedure, expected result, and required evidence.
- Verification results reference requirement and acceptance IDs from the approved contract.
- The mapping remains inside `product_contract.yaml`; no separate trace file is part of the minimal contract.

## Verification Nature and Scope

The contract classifies requirements by how conformance can be demonstrated, not by how important the requirement is.

- Verification scope is `ALL_APPLICABLE_REQUIREMENTS`.
- Deterministic verification is the default and requires no exceptional requirement tag.
- Requirements needing semantic interpretation are listed explicitly in `verification_policy.llm_judgment_requirements`.
- A listed LLM-judgment requirement remains subject to evidence and explicit judgment criteria; it is not exempt from verification.
- An LLM judgment flag does not imply greater product importance or allow the verifier to change the contract.
- A requirement may combine deterministic evidence with LLM judgment. The acceptance methods define the evidence, and the flagged requirement list identifies the additional judgment need.
- The verifier reports `PASS`, `FAIL`, or `UNVERIFIED` for every applicable requirement, regardless of verification nature.

For every requirement listed in `llm_judgment_requirements`, at least one linked acceptance method must include `judgment_criteria`. Requirements not listed there must be decidable from the stated procedure, expected result, and attributable evidence without open-ended semantic judgment.

## Artifact-Specific Contract

### `build_request.yaml`

Required content:

- project identity and request kind
- requested outcome
- source-context references and their authority
- target repository and output path
- selected build profile
- user decisions, assumptions, blockers, and constraints known at intake
- handoff readiness and `handoff.next_stage: contract`

The YAML template documents the editable fields. Local paths are relative to the
pipeline project root unless marked otherwise.

This example selects contract entry and records the source of a direct request.

```yaml
source_context:
  - source_id: SRC-001
    type: DISCUSSION
    path: null
    authority: USER_PROVIDED
    description: The user's request specifies the required behavior and constraints.
handoff:
  readiness: PASS
  next_stage: contract
  required_inputs: [build-request]
  rationale: The supplied request gives Contractor enough information to define acceptance.
```

For a prepared input, keep the same `handoff.next_stage` and include the supplied
material. Use its actual authority and replace the example digest with the
SHA-256 of the exact local file.

```yaml
source_context:
  - source_id: SRC-001
    type: HANDOFF
    path: intent_deliver/filename-normalizer.md
    content_sha256: "<lowercase SHA-256>"
    authority: USER_PROVIDED
    description: The supplied requirements and decisions for filename normalization.
```

A bounded delta request sets `project.request_kind: REVISION` and supplies both of these mappings:

```yaml
revision_of:
  run_id: <completed-run-id>
  archive_sha256: <sha256>
  product_contract_ref: product-contract@<version>
  product_contract_sha256: <sha256>
  verification_report_ref: verification-report@<version>
  verification_report_sha256: <sha256>
delta_request:
  scope_classification: BOUNDED
  requested_changes: [{id: DELTA-001, statement: ...}]
  explicit_non_changes: [{id: NONCHANGE-001, statement: ...}]
  feedback_evidence: [{id: FEEDBACK-001, source_ref: ..., summary: ...}]
```

The two mappings are required together and forbidden for other request kinds. Initialization re-resolves one release-passed, independently verified candidate with an exact contract/report/manifest/inspection/archive binding and the same target repository. An ineligible, broad, incompatible, ambiguous, missing, or hash-drifted baseline returns `FRESH_REQUIRED` before creating a run. Start an explicitly authorized non-revision request at contract if fresh intake is needed.

### `product_contract.yaml`

Required content:

- provenance and contract readiness
- product objective and observable interface
- scope and exclusions
- decisions, assumptions, and blockers
- atomic requirements with source references
- verification scope and the explicit list of requirements needing LLM judgment
- Contractor-owned acceptance procedures with representative passing and failing cases, expected results and attributable evidence
- requirement-to-acceptance references in the same file
- downstream handoff status

Internal architecture is included only when it is required by observable behavior, feasibility, compatibility, or acceptance.

A revision contract remains a complete current contract. Its optional `revision_control` is required for a `REVISION` run and contains:

- `mode: DELTA` and the six exact `revision_of` identities;
- every exact unchanged requirement as `requirement_ref` plus `baseline_bundle_sha256`, where the bundle hashes the full requirement record and every linked acceptance record;
- one `impact_map` entry for every `DELTA-*` and `NONCHANGE-*` item, with disposition, baseline/current requirement references, source/test/documentation/packaging references, migration impact, and `reverification_scope: ALL_APPLICABLE_REQUIREMENTS`.

Every baseline and current requirement must be classified exactly once as unchanged or impacted. Requirements may not disappear, and changing one shared acceptance record impacts every linked requirement.

### `run_state.json`

Required content:

- project and run identity
- current pipeline stage
- one status entry for every defined stage
- gate outcomes and evidence references
- active artifact versions and paths; new run-state `1.1` semantic references also require content hash, owners, source invocation, and boundary evidence
- active repair attempt and the maximum permitted attempts
- blockers and required approvals
- bounce-back events, their assignment, resolution state, and retry basis
- next allowed action
- semantic-role boundary control revision and the verification identity captured for release reconciliation
- for a revision only, `control.revision_baseline` with the resolved baseline run, target, contract, report, manifest, inspection, archive identities, and resolution time

`run_state.json` is generated state, not user configuration. JSON comments are not supported; field guidance is maintained here and in the template example values.

Allowed stage IDs are:

```text
intake
contract
repository_analysis
implementation
verification
repair
release
```

After intake passes, proceed to contract. Verification may enter repair and then return to verification. Control `1.0` permits two attempts. Controls `1.1` and `1.2` use the [round procedure](agent-rollout.md). The `pipeline_ops.py update-state` command enforces these transitions.

`validate-run` re-resolves a recorded revision baseline on every check. Removing a baseline run or changing any bound bytes deterministically blocks the revision. The record imports only the immediate verified candidate identity, never recursive lineage.

### Bounce-back trace

Every returned result that pauses or redirects a stage, requires Root or user action, starts repair or evidence acquisition, or will cause an agent to be called again must create a compact entry in `run_state.json.bounce_back_events`.

The semantic detail remains in the originating artifact:

- contract contradictions, assumptions, blockers, and decisions in `product_contract.yaml`;
- failed requirements, missing evidence, risks, and repair requests in `verification_report.md`.

The run-state event is the coordination trace and must contain:

- unique `BB-###` ID and timestamp;
- origin role, invocation reference, result artifact reference, and returned result;
- assignee (`root_codex`, `user`, or another authorized role);
- classification, summary, affected stages, and affected requirement/acceptance references;
- required resolution and `OPEN`, `RESOLVED`, or `SUPERSEDED` status;
- resolution details when resolved, including resolver, resolution type, changed inputs/artifacts, decision references, and evidence references;
- retry target and whether retry is allowed;
- retry change basis proving that input, evidence, implementation, or decision state changed.

Allowed bounce-back classifications are:

```text
DISCOVERABLE_CONTEXT
NON_MATERIAL_CHOICE
IMPLEMENTATION_DEFECT
EVIDENCE_GAP
CONTRACT_CONTRADICTION
MATERIAL_AMBIGUITY
PERMISSION_OR_EXTERNAL_AUTHORITY
UNACCEPTABLE_RISK
REPAIR_LIMIT_EXHAUSTED
```

Allowed resolution types are:

```text
ROOT_ANSWERED
USER_DECIDED
CONTEXT_ADDED
IMPLEMENTATION_REPAIRED
EVIDENCE_ADDED
CONTRACT_REVISED
WAIVER_APPROVED
CANCELLED
```

An open event may block only its named affected stages; it does not automatically block safe earlier work. A resolved event may permit retry only when `change_basis` contains at least one of `INPUT_CHANGED`, `EVIDENCE_CHANGED`, `IMPLEMENTATION_CHANGED`, or `DECISION_CHANGED`. Root must not repeat an unchanged agent invocation.

A transient tool error recovered within the same agent execution, or an informational suggestion that changes no stage, gate, artifact, decision, evidence, or follow-up action, does not require a bounce-back event.

Root records bounce-backs in run state through `update-bounce-back`.

### `verification_report.md`

Required sections:

- Contract Metadata
- Overall Assessment
- Inputs and Evidence Reviewed
- LLM Judgment Scope
- Requirement Results
- Missing or Unusable Evidence
- Contract, Interface, and Documentation Drift
- Repair Requests
- Risks, Waivers, and Blockers
- Revalidation Needs
- Root Return

Begin Overall Assessment with `READY`, `NOT_READY`, or `UNVERIFIED`. Optional backticks may surround the value. Put the rationale after a spaced dash, after a colon and space, or on the next line. In Requirement Results, use one table with the requirement ID first and exactly one Status column. Put the verdict in that column and escape literal pipes inside cells.

Every contractually applicable requirement receives `PASS`, `FAIL`, or `UNVERIFIED` with evidence. Requirements flagged for LLM judgment must cite the applied judgment criteria. The inputs section identifies the exact contract, manifest, passing inspection, archive SHA-256, verifier-harness attempt and cleanup evidence, and any additional probes. A harness PASS is not semantic judgment. A polished summary cannot substitute for requirement-level results.

## Handoff Readiness Rules

A downstream stage may proceed only when:

1. every required upstream artifact exists at the active version;
2. structural validation succeeds;
3. the semantic readiness or gate result permits progression;
4. no open blocking issue affects the downstream work;
5. required assumptions are explicitly carried forward;
6. the current state permits the transition; and
7. no required user approval is outstanding.

The full transcript is not a required pipeline input. A source discussion may remain referenced for audit, but downstream execution must be possible from the active artifacts and named repository context.

## Structural validation

The control plane checks artifact identity and ownership, exact source bytes,
status vocabulary, readiness, all-applicable requirement coverage, bidirectional
requirement-to-acceptance references and the completeness of any revision impact
map. It validates bounce-back state and retry basis, immutable test attempts,
semantic registration receipts, the exact inspected package, and verification
harness identity and cleanup. Failed readiness, mutation, identity or release
reconciliation blocks the affected gate. See the
[command and evidence reference](../../pipeline_control/README.md).

## Filename normalizer examples

The [build request](examples/filename_normalizer/build_request.yaml) is a direct
intake example. The [run state](examples/filename_normalizer/run_state.json)
shows its freshly initialized layout with only the build request active. The
[product contract](examples/filename_normalizer/product_contract.yaml) and
[verification report](examples/filename_normalizer/verification_report.md)
illustrate semantic content separately. The sample report shows which evidence
would still be needed to judge the product. Use the initializer and normal
registration commands to create evidence for an actual run.

The filesystem audit detects protected changes and gates progression. Host
permissions and process isolation must still enforce each executor's write scope.
