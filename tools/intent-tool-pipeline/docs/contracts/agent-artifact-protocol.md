# Agent-owned artifact protocol

Controls `1.1` and `1.2` use exact specialist submissions, SHA-256-bound
registration, receipts and a Root-owned repair ledger. `1.2` is the initializer
default and adds [procedure binding](procedure-binding.md). Control `1.0` uses
complete-body transport and a two-attempt repair limit. The run-state schema is
`1.1` for each selector. See [run setup and recovery](agent-rollout.md).

Run-mutating commands check the recorded control selector and unfinished
registration transactions before writing. Preserve selectors, registered
bytes, audit records and round history.

## Assignment, inputs and exact write scope

Use `role-boundary start --artifact KEY` with repeatable `--input-ref FILE` as needed. The artifact key is `product_contract` or `verification_report`. The next version is derived from active state.

The 24-character audit ID is derived from the role and invocation. The command rejects a collision with different full identities, creates the parent before snapshotting and returns the assigned path.

| Artifact key | Exact run-relative submission |
| --- | --- |
| `product_contract` | `30_execution/sub/<audit-id>/contract.yaml` |
| `verification_report` | `30_execution/sub/<audit-id>/report.md` |

Preflight the actual absolute parent (<180 characters), directory segments (<=32) and filename (<=64); reject before allocation if over budget. Choose a shorter new project ID if necessary. Keep existing canonical paths fixed.

The hash-bound baseline retains role, invocation, run path, original state backup, snapshot, control revision and submission assignment.

```json
{
  "submission": {
    "artifact_key": "product_contract",
    "artifact_id": "product-contract",
    "artifact_version": 1,
    "path": "30_execution/sub/<audit-id>/contract.yaml",
    "inputs": [],
    "round_number": null
  }
}
```

Each present input is `{path, content_sha256}` plus `artifact_id, version` for semantic artifacts. Paths are normalized project-relative paths. Mandatory missing verification evidence uses `{path, availability: "MISSING"}`; it cannot be represented as a valid digest. Present entries have `availability: "PRESENT"`. `round_number` is the current in-progress round number or null; it is linkage, not a counter.

Mandatory inputs are collected from existing state and fixed evidence interfaces, not omitted by leaving `--input-ref` empty:

- Contractor: the active request and locally bound source-context files, including any supplied handoff.
- Verifier: active contract, the bound build request and source context, current candidate manifest/inspection/archive and harness attempt/cleanup references. Capture what is actually supplied, not the previous verification-PASS candidate. Explicit missing/unusable evidence permits an attributable UNVERIFIED report, never a passing gate.
- `--input-ref` adds other local files supplied to the role. Non-local context remains attributed in the semantic artifact and cannot be claimed as locally hash-verified.

Reconcile the assignment with active input versions and file hashes at admission. Appearance/disappearance/change of a declared input invalidates the assignment: finish/account for the old invocation and issue a new one. Actual downstream reading remains a role duty and requires live evidence; input hashes alone do not prove reading.

The boundary policy records the exact allowed files in `allowed_durable_files`. Exact-file matching is separate from existing prefix-based directory roots. A directory, descendant, symlink/reparse point, hard-link alias or alternate spelling that resolves to a protected file is not an allowed submission. Check both before and after execution. Protect canonical files, state, prior submissions and histories. Do not place submissions beneath the audit-excluded `semantic_finalize` tree.

For controls `1.1` and `1.2`, Verifier may write probes only under the assigned `40_verification/probes/<audit-id>/`. Host permissions and role instructions must enforce the write scope alongside the audit.

## Admission and recoverable receipts

Pass `--expected-source-sha256 SHA256` to `finalize-semantic-return`. Controls `1.1` and `1.2` require it. Control `1.0` verifies it when supplied. The digest must match the bytes used for validation and registration. The supplied source must equal the exact assignment, and role/run/invocation/artifact/version/input/round bindings must agree.

Preserve current body validation, ownership, version sequence, source prerequisites, boundary PASS, history and rollback. Reject selected `persist-artifact` before mutation with an instruction to use finalization; it cannot bypass assignment, digest or receipt checks.

`control.semantic_registrations` starts empty and keys immutable receipts by audit ID. Registration stores a receipt and its active reference in one state update.

| Receipt field | Value |
| --- | --- |
| `artifact_key`, `artifact_ref`, `path`, `content_sha256` | Registered canonical identity |
| `producer_role`, `submission_path`, `source_invocation_ref` | Original producer and assigned source |
| `baseline_sha256`, `boundary_evidence_ref` | Exact assignment and invocation audit |
| `registered_at`, `run_state_version` | Commit timestamp and resulting state version |
| `round_number` | Bound in-progress round, or null |

Existing active-reference `semantic_owner` and `persistence_owner: root_codex` keep their meanings. The receipt is control provenance, not another product artifact. It refers to the hash-bound input baseline; do not duplicate complete semantic bodies in state or hash the containing state into its own receipt.

### Transaction and interruption table

The finalizer writes an exact-recovery record at `30_execution/semantic_finalize/tx/<audit-id>.json`. Before any canonical/history mutation, atomically store the request identity, exact prior state/artifact bytes (base64, nullable artifact), prior digests, intended state bytes/digest, submitted digest, history action and status `PREPARED`. Record version and run identity; validate backups against recorded hashes before use.

| Observed durable state | Required recovery |
| --- | --- |
| Preparation write never completed | No canonical mutation is permitted; restart preflight |
| Prior state still active, canonical/history partially changed | Restore exact prior canonical/state bytes; retain journal and consistent history; mark `ROLLED_BACK` |
| Intended state installed, canonical digest agrees | Re-run post-validation, confirm embedded receipt, mark `COMMITTED`; recover the original result |
| Intended state installed but post-validation fails | Restore prior bytes only when current state/target are recognized transaction states; retain failure evidence |
| State/target differs from both recognized prior and intended identities | Block as recovery conflict; never overwrite unrelated later work |
| Journal marked `COMMITTED` | Read immutable receipt; no canonical or state mutation on replay |

A `PREPARED` journal blocks unrelated writers. Internal recovery may read/validate it without being blocked by its own guard. Retain terminal journals and existing failure records; do not create a second generic persistence engine. A terminal `ROLLED_BACK` record is first read without restoring its old backups again. A reissued matching finalization requests a new attempt: revalidate the original assignment, current inputs and next artifact version; capture fresh current before-images and intended state; then atomically append the new `PREPARED` attempt while preserving the old outcome. Never reuse old before/after snapshots across attempts. Reject if intervening work invalidates the assignment. A conflicting digest/binding under the same invocation rejects. Fresh producer corrections require a new invocation.

Use the same finalization command for recovery; no new recovery command. Consult receipt/journal before ordinary live-input and next-version validation. A matching committed replay validates retained provenance and returns `replayed: true`, the original receipt, and `is_current` determined from current active identity. Historical replay may return `is_current: false`; it never reactivates old bytes and need not match today's inputs/latest-role index. Missing or altered retained provenance rejects recovery. Consumers separately validate the current active artifact before progressing.

Registration is admission, not semantic readiness. If a new blocked contract cannot coexist with the current PASSED contract gate, retain its rejected submission and bounce-back evidence while the previous active contract stays identifiable. Block affected work; do not falsely approve the replacement or weaken global readiness validation. A ready replacement can use the still-available next version in a fresh invocation within the same round.

## Root-owned repair rounds

Initialize selected runs with existing `repair.active_attempt: 0`, `repair.maximum_attempts: 4`, `repair.last_failure_ref: null`, plus `repair.rounds: []` and `control.latest_verification_result: null`. Control `1.0` initializes the limit at two. `active_attempt` is the only authoritative count of **rounds started**; the ledger substantiates it.

Each ledger record contains `number`, `started_at`, `request_refs` (existing bounce-back IDs), `source_verification`, `status` (`IN_PROGRESS` or `COMPLETED`) and nullable `result_verification`. Numbers are consecutive; count equals ledger length; at most the last record is in progress. No independent completed/in-progress counters are added.

A terminal verification snapshot contains `report_ref`, `report_path`, `report_sha256`, `source_invocation_ref`, `boundary_evidence_ref`, `stage_status`, `recorded_at`, `candidate_binding` and `harness_attempt`. Use the existing candidate-binding field names for contract/manifest/inspection/archive identities. A present harness attempt uses `{path, content_sha256, cleanup_path, cleanup_sha256}`; unavailable data is explicitly null and explained in the report. Capture authoritative supplied identities from the report's audited input baseline, not newly changed files after the invocation. PASSED requires all existing complete evidence; FAILED/BLOCKED may retain an incomplete candidate, with known contract identity and null missing members.

Capture all three terminal states (`PASSED`, `FAILED`, `BLOCKED`) in `control.latest_verification_result`. Keep `control.verification_validation_identity` PASS-only and unchanged as release authority. Historical ledger identities resolve through retained semantic versions, baselines and immutable harness/manifest evidence; do not compare an old report with a legitimately overwritten current archive. No second archive copy is required solely for this ledger.

| Event through existing `update-state` | Atomic effect |
| --- | --- |
| First terminal verification | Record latest result; count stays zero |
| Enter `repair` after a result | Require exact latest report through existing `--failure-ref` and existing modification-event IDs through `--evidence-ref`; reserve one slot and append IN_PROGRESS record before modifications |
| Same round continues/resumes | Keep slot/number; ordinary repair status updates do not start another round |
| `repair` returns to verification | Existing changed-basis, contract, test/candidate and verification prerequisites remain; require in-progress record |
| Fresh terminal result | Atomically record new result and complete the matching round; no increment |
| Replayed start/result | Resolve matching recorded identity without mutation; conflicting source/request/result rejects |

`--failure-ref` identifies the source Verifier report, including a previous PASS under `1.1` or `1.2`. No new counter command is needed. Repeated status calls must not overwrite a terminal snapshot or consume another slot.

Selected-policy routing must additionally allow verification PASSED, or incomplete release, to enter existing `repair` on a recorded authorized modification request. Preserve the actual verdict. Atomically invalidate release authority, set verification stage/gate IN_PROGRESS and incomplete release stage/gate PENDING. Completed releases stay immutable. Control `1.0` allows only a FAILED or BLOCKED verification to enter repair.

Contract owner work can occur while `repair` remains current; no new backward stage graph is needed. Several items, combined contract/code changes and agent changes stay in the reserved round. Existing retry qualification must accept an attributable authorized change under an existing classification rather than inventing a failed defect; changed-basis evidence remains mandatory.

## Recovery boundary

| Situation | Treatment |
| --- | --- |
| Initial intent/contract discussion, first verification | No round |
| Post-verification implementation/contract modification or request | Start one round before subject modification |
| Interrupted work, tests, invocation, finalization reply loss | Resume the reserved round; no reset/refund |
| Missing evidence/environment recovery with unchanged contract and candidate | Existing uncounted recovery route and bounce-back rules |
| Evidence recovery shows subject changes are needed | Enter counted route before changing it |
| Contract/source/archive drift during claimed evidence-only recovery | Reject uncounted progression; do not retroactively hide the drift |
| Fourth result passes | Ordinary gates may advance |
| Further modification after the current allowance | Stop before reserving another slot; the independent review and user approval procedure applies |

Evidence-only recovery must demonstrate unchanged subject through existing contract/manifest source hashes and archive identity. Rebuilding metadata/evidence may change its own hashes while the subject stays identical. If a failed report had no usable subject identity, do not assert equality from two null values: recover attributable pre-existing identity first or escalate the uncertainty. Do not invent a general retry counter or automatically charge environment operations as repair.

No replacement run is an automatic fresh allowance for continuing the same unfinished work. Root must resume the original ledger; independently authorized new scope follows ordinary intake. Automated detection of unrelated arbitrary replacement directories is not promised by this trusted local protocol.

## Independent review and user approval

The user may approve a finite continuation allowance after a separate independent process review. A material intent change requires its own approval.

At exhaustion, Root creates an existing `REPAIR_LIMIT_EXHAUSTED` bounce-back event before further modification. Eligibility requires `active_attempt == maximum_attempts`, no IN_PROGRESS round, and the exact latest terminal result. The result must be the last completed round's result or have [authenticated unchanged-subject recovery lineage](round-recovery-clarification.md). An in-progress fourth round can finish without threshold review. Reuse `update-bounce-back create/resolve`; add no stage/gate or permanent reviewer role. Invoke the existing `independent_verifier` separately as a process reviewer, distinct from the correction performer and from product-verification judgment. It cannot implement changes or approve its own recommendation.

A threshold event records `round_review_basis` with `{round_number, source_report_ref, source_report_sha256, contract_ref, contract_sha256, maximum_attempts}`. Existing event origin identifies the triggering result. Root supplies retained round, candidate, report and original-intent references; no full-body reconstruction is required.

Start a process review with `role-boundary start --review-event BB-ID`. The review event and `--artifact` options are mutually exclusive. Require the independent_verifier role and a matching eligible threshold event. Bind that event's basis and input identities in baseline `round_review`, derive the same audit ID from role/invocation, and precreate its parent before snapshot. No product-report assignment, version reservation or semantic registration receipt is created. The only allowed durable output is `40_verification/probes/<audit-id>/round-review.json`; do not also grant its parent as an ephemeral write root. Finish the audit and retain PASS evidence before the recommendation is submitted for user approval. Other writes remain prohibited. The process review contains the following fields.

- `schema_version: "1.0"`, `artifact_type: "iteration-threshold-review"`, run ID, reviewer role/invocation and exact `basis` matching the event;
- `recommendation`: `STOP`, `REQUEST_USER_DECISION`, or `BOUNDED_CONTINUATION`;
- unresolved issues, observed progress, likely causes, proposed changed approach, intent impact and evidence references;
- `additional_rounds`: a positive finite integer only for bounded continuation, otherwise zero.

Only after an affirmative user response may Root resolve the threshold event with existing `resolution_type: USER_DECIDED`, attributed `resolved_by: user`, decision/evidence references and changed decision basis. The resolution records `resolution.continuation` with `{review_path, review_sha256, review_invocation_ref, boundary_evidence_ref, approval_path, approval_sha256, additional_rounds, new_maximum_attempts}`. Approval evidence retains the user's actual response, exact review/basis reference, explicit finite allowance and timestamp; a Root paraphrase or silence is not approval. This is attribution in the trusted local model, not cryptographic authentication of the human.

The existing resolve operation validates reviewer ownership/boundary, bound review, user decision evidence, positive allowance, unchanged basis and that the threshold event was not already used. Unchanged basis includes current contract/candidate/source-hash reconciliation against the triggering result and review inputs, not merely matching numeric/report fields. Unknown subject identity must be resolved before approving continued modification. Atomically resolve the event and set `maximum_attempts` to the previous ceiling plus approved allowance. Validate the ceiling as four plus all valid resolved continuation increments; these are allowances, not another round count. Keep all prior rounds. Duplicate identical resolution returns the original outcome, never adds twice. Different, missing, stale or unsupported authorization rejects.

The reviewer must recommend bounded continuation and the user must approve the specific allowance and approach; Root may not infer a larger allowance. A change to intent returns to the user under existing intent rules before implementation and cannot be hidden in a threshold approval. At each later exhaustion, repeat independent review and explicit user approval. Denial/defer/STOP leaves the ceiling unchanged. Approval does not waive quality, candidate-binding or release gates.
