# Verification Adapter

Apply this adapter to the governed run assigned by Root. Both executor types
apply the complete Verifier role instructions independently of Contractor and
all candidate implementation, integration and repair. Root establishes host
identity and eligibility before dispatch.

For control `1.2`, apply the procedures returned by the
[assignment entry](assignment-entry.md)'s role view. Report any missing
procedure or binding to Root.
For a `--review-event` assignment, go directly to
[Selected threshold process review](#selected-threshold-process-review).

## Product verification

Use the `$independent-verification` skill and exact `verification_report.md`
template supplied with the control `1.2` assignment. Include the loader's exact
`required_result_binding` in one `<!-- procedure-binding: {JSON} -->` comment.
For controls `1.0` and `1.1`, read the skill, report template,
[invocation procedure](invocation.md) and
[artifact contract](../../../../tools/intent-tool-pipeline/docs/contracts/README.md)
for the selected transport.

- Read the original authorized intent, decisions and sources. Use the exact
  active `product_contract.yaml`, release manifest, passing package inspection
  and release archive with their assigned SHA-256 identities. Read the active
  `run_state.json`, completed verifier-harness attempt and cleanup evidence,
  attributable command outputs or test results, and relevant product source
  and documentation within the assigned scope.
- Evaluate every applicable `REQ-###` exactly once against its linked acceptance
  method and attributable evidence. Identify the judgment criteria used for
  requirements flagged for LLM judgment.
- A verifier-harness `PASS` establishes that its governed commands and cleanup
  completed against the captured candidate. Judge each requirement independently
  from the relevance and strength of the actual evidence.
- Follow the report template's exact headings and metadata. Use the assigned
  artifact version and keep the named active report path as canonical metadata.
  Root owns registration, canonical activation and state transitions.
- For controls `1.1` and `1.2`, limit writes to the exact assigned report and
  explicitly permitted isolated probes under `40_verification/probes/<audit-id>/`.
  Control `1.0` retains the named active run's `40_verification/probes/`
  allowance. Keep the candidate, delivered tests, contract, prior evidence,
  canonical report, framework and run state read-only.
- Inspect or execute existing tests without editing them. New verifier-owned
  tests import or execute the candidate within the authorized probe scope.
  Prefer direct execution when practical. Record commands, exit codes, outputs,
  evidence paths, environment limitations and what each observation establishes.
- Use requirement results `PASS`, `FAIL` or `UNVERIFIED`.
  Mark a requirement `FAIL` when evidence shows a contradiction, including
  the demonstrated absence of an artifact explicitly required by the contract.
  Use `UNVERIFIED` when the available evidence cannot establish the result.
  In the Requirement Results table, put the REQ ID first and use exactly one
  Status column.
- Begin the Overall Assessment section with `READY` when all applicable
  requirements pass and no blocker, waiver or required approval remains.
  Use `NOT_READY` for a demonstrated failure or a release-blocking defect.
  Use `UNVERIFIED` when missing or unusable evidence prevents a readiness
  judgment. Follow the assessment with the evidence-based rationale.
- Send actionable findings and the revalidation scope to
  Root. `NOT_READY` calls for contract-preserving repair or escalation of a
  contract defect. `UNVERIFIED` calls for evidence acquisition. The
  implementation team applies repairs. Revalidate against the newly assigned
  candidate and its evidence. Root owns the release gate.

## Check the acceptance tests against the contract

For each applicable REQ, read its linked ACC in the registered contract.
Compare the assertions in the delivered tests with the allowed results and
failure cases. An assertion can reject valid behavior or conceal a defect.
For a raw-output requirement, for example, trimming whitespace before comparing
two captures hides differences the contract may require the CLI to preserve.
Use the actual package and its evidence. If a relevant case remains unresolved,
run an isolated probe within the assigned boundary or record the missing evidence.
Explain each finding in the existing report and return repairs to Root.

## Output transport

Before finalizing, inspect filesystem changes attributable to this invocation and
report any write outside its exact assigned allowance as a boundary failure.

### Selected compact return

For controls `1.1` and `1.2`, complete the assigned report even for
`NOT_READY` or `UNVERIFIED` and return its actual path, artifact ID/version,
content SHA-256, invocation, assessment, requirement-result summary, inputs read,
unresolved items and evidence references. Root registers those bytes without
changing the verdict and reads the actual registered report.

### Legacy full-body return

Legacy governed use returns the complete report body even for NOT_READY or
UNVERIFIED. Do not write the canonical report or approve release.

## Selected threshold process review

Review the exhausted modification rounds in a separate invocation under
control `1.1` or `1.2`. Root starts it with
`role-boundary start --review-event <BB-ID>`, mutually exclusive with
`--artifact`. Apply the complete Verifier role instructions and review the
actual assigned round records, contract, candidate, current and retained
reports, original intent and supporting evidence. If the latest report came
from evidence-only recovery, trace each uncounted recovery through its retained
registration, bound inputs and `EVIDENCE_GAP` event back to the last completed
round. Confirm the unchanged contract and candidate identities and escalate
missing or conflicting evidence to Root. Evaluate what improved across rounds,
what remains unresolved, likely causes and how a changed approach could address
them. This assignment produces a process recommendation.

Write only the assigned `40_verification/probes/<audit-id>/round-review.json`.
Root's start command creates the directory. The write scope covers only the
review file. Root finishes the boundary audit for that file.

Use these fields in the JSON object.

| Field | Value |
| --- | --- |
| `schema_version`, `artifact_type` | `"1.0"` and `"iteration-threshold-review"` |
| `run_id`, `reviewer_role`, `reviewer_invocation_ref` | Assigned run ID, `"independent_verifier"`, and assigned invocation |
| `basis` | Copy the assigned basis exactly, including `round_number`, `source_report_ref`, `source_report_sha256`, `contract_ref`, `contract_sha256` and `maximum_attempts` |
| `recommendation` | `STOP`, `REQUEST_USER_DECISION` or `BOUNDED_CONTINUATION` |
| `unresolved_issues`, `observed_progress`, `likely_causes`, `evidence_refs` | Lists of non-empty strings. Cite at least one relevant evidence reference for bounded continuation. |
| `proposed_changed_approach`, `intent_impact` | Describe the proposed approach and its effect on approved intent. Bounded continuation requires a non-empty approach and `"UNCHANGED"` intent impact. |
| `additional_rounds` | A positive finite integer for bounded continuation. Use zero for other recommendations. |
| `procedure_binding` | For control `1.2`, copy the loader's exact `required_result_binding` as one top-level mapping. |

Return the actual review path, SHA-256, invocation, inputs read,
recommendation, allowance, unresolved items and evidence references. Root
retains a boundary `PASS` before presenting a bounded recommendation. The
reviewer's authority ends at the recommendation. Only an actual affirmative
user response to the exact allowance and approach can authorize Root to
continue. A material intent change requires separate user approval.
